"""Os documentos do pacote dizem o que o pacote faz, e cada link deles abre.

Lê direto da raiz (sem rede, sem sandbox). Sete grupos:
  Links           — todo link relativo de README*.md, CONTRIBUTING.md e docs/**/*.md aponta para arquivo
                    que existe, e toda #âncora casa com um título pela regra do GitHub;
  Guia            — docs/pt-BR/guia-do-aluno.md cobre as 20 skills, os 7 agentes e a instalação do open,
                    sem as premissas do sdd-starter (npx, 15 skills, sdd/ fora do git…);
  Quickstart      — a regra do método, "valide antes de seguir" por fase, a tabela "onde roda" no passo 4
                    e a atualização pelo doctor + upgrade no passo 5;
  Roadmap         — os temas planejados e "Specs como deltas" em avaliação, sem data;
  Comparison      — "Specs como deltas" continua ❌ em avaliação na coluna do SDD Open;
  ReadmeEAgents   — README e AGENTS.md.tmpl citam as 20 skills, a KB e o OK único;
  PorQueCadaRegra — as 7 skills de fase e as 2 de terreno guardam o motivo das próprias regras.

As frases fixas ficam nas constantes abaixo: mudar a redação de uma delas é mudar a constante de propósito.
"""
from __future__ import annotations

import os
import re
import tempfile
import unicodedata
import unittest
from pathlib import Path

from apoio import RAIZ

SKILLS = sorted(p.name for p in (RAIZ / ".agents/skills").iterdir() if (p / "SKILL.md").is_file())
AGENTES = ("Claude Code", "Codex CLI", "Gemini CLI", "Cursor", "Kimi Code", "Grok Build", "GLM")
PREPARO = ("sdd-checar-ambiente", "sdd-iniciar-repo", "sdd-higiene-dado", "sdd-new-session")
FASE = ("sdd-brainstorm", "sdd-define", "sdd-governanca", "sdd-ux-review", "sdd-design", "sdd-build",
        "sdd-release")
COM_SECAO = FASE + ("sdd-new-session", "sdd-iniciar-repo")

GUIA = RAIZ / "docs/pt-BR/guia-do-aluno.md"
# O que o guia do sdd-starter dizia e no open é falso.
PROIBIDO_NO_GUIA = ("npx skills", "15 skills", "sdd-starter/releases",   # F17b: a ux-review-builder é do Open
                    "sdd/BRAINSTORM_", "sdd/DEFINE_", "sdd/DESIGN_", "sdd/BUILD_REPORT_", "sdd/HANDOFF_",
                    "registra e libera")
# "sdd/ fica fora do git", nas redações do starter e nas variações conhecidas (não vai/entra/sobe, fica fora,
# fora do, não suba/envie, não é enviado/versionado, .gitignore): procurado em cada parágrafo (ou linha de
# tabela) que cita sdd/. O autoteste abaixo guarda cada redação que já apareceu.
FORA_DO_GIT = re.compile(
    r"(não vai|não entra|não sobe|ficam? fora|fora do|não suba|não envie|não (?:é|são) (?:enviad|versionad)\w*)"
    r"[^.|]{0,40}\b(git|github)\b|\.gitignore", re.I)

QUICKSTART = {
    "en": (RAIZ / "docs/quickstart.md",
           "never move on to the next phase with a document you have not read",
           "**Validate before moving on:**",
           "| You want… | Write in the Design | In the Build |"),
    "pt": (RAIZ / "docs/pt-BR/quickstart.md",
           "nunca siga para a próxima fase com um documento que você não leu",
           "**Valide antes de seguir:**",
           "| Você quer… | Escreva no Design | No Build |"),
}

ROADMAP = {
    "en": (RAIZ / "docs/roadmap.md", "[Português](pt-BR/roadmap.md)", "planned", "under evaluation",
           ("reconciliation",)),
    "pt": (RAIZ / "docs/pt-BR/roadmap.md", "[English](../roadmap.md)", "planejado", "em avaliação",
           ("Reconciliação",)),
}
# Hooks (F8), fluxo encadeado (F9), revisão adversarial (F10 + F11) e contexto e governança (F12) saíram do roadmap e ganharam documento próprio, linkado dos dois READMEs.
FLUXO_DOCS = {
    "en": (RAIZ / "docs/chained-flow.md", RAIZ / "README.md", "docs/chained-flow.md"),
    "pt": (RAIZ / "docs/pt-BR/chained-flow.md", RAIZ / "README.pt-BR.md", "docs/pt-BR/chained-flow.md"),
}
HOOKS_DOCS = {
    "en": (RAIZ / "docs/hooks.md", RAIZ / "README.md", "docs/hooks.md"),
    "pt": (RAIZ / "docs/pt-BR/hooks.md", RAIZ / "README.pt-BR.md", "docs/pt-BR/hooks.md"),
}

COMPARISON = {
    "en": (RAIZ / "docs/comparison.md", "| Specs as deltas", "under evaluation"),
    "pt": (RAIZ / "docs/pt-BR/comparison.md", "| Specs como deltas", "em avaliação"),
}

README = {
    "en": (RAIZ / "README.md", "docs/roadmap.md", "single approval", "README.pt-BR.md"),
    "pt": (RAIZ / "README.pt-BR.md", "docs/pt-BR/roadmap.md", "um OK só", "README.md"),
}
AGENTS_TMPL = RAIZ / "AGENTS.md.tmpl"

TITULO_SECAO = re.compile(r"^## Por que cada regra existe( \(não apague sem ler\))?$", re.M)
ITEM_SECAO = re.compile(r"^- \*\*.+?\*\* — ")

CERCA = re.compile(r"^(```|~~~)")
CRASE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\]\(([^)\s]+)\)")
TITULO = re.compile(r"^#+\s+(.*?)\s*#*\s*$")


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def ancora(titulo: str) -> str:
    """A âncora que o GitHub gera para um título: minúsculas, só letra, marca, dígito, conector, espaço e
    hífen, espaço vira hífen. NFC primeiro, para o título em NFD dar a mesma âncora."""
    t = unicodedata.normalize("NFC", titulo.replace("`", "").strip()).lower()
    fica = [c for c in t
            if c in " -" or unicodedata.category(c)[0] in "LM" or unicodedata.category(c) in ("Nd", "Pc")]
    return "".join(fica).replace(" ", "-")


def linhas_fora_de_cerca(p: Path):
    dentro = False
    for n, ln in enumerate(ler(p).splitlines(), 1):
        if CERCA.match(ln.lstrip()):
            dentro = not dentro
            continue
        if not dentro:
            yield n, ln


def ancoras(p: Path) -> set:
    vistas, saida = dict(), set()
    for _, ln in linhas_fora_de_cerca(p):
        m = TITULO.match(ln)
        if m:
            base = ancora(m.group(1))
            k = vistas.get(base, 0)
            vistas[base] = k + 1
            saida.add(base if k == 0 else base + "-" + str(k))
    return saida


def afirma_sdd_fora_do_git(texto: str) -> list:
    achados = []
    for bloco in re.split(r"\n\s*\n", texto):
        partes = bloco.splitlines() if bloco.lstrip().startswith("|") else [bloco]
        achados += [m.group(0) for parte in partes if "sdd/" in parte for m in FORA_DO_GIT.finditer(parte)]
    return achados


def existe(destino: Path, raiz: Path) -> bool:
    """Existe com a caixa exata: no macOS o disco não diferencia maiúsculas, e o GitHub diferencia."""
    destino = Path(os.path.normpath(str(destino)))
    if not destino.exists():
        return False
    try:
        partes = destino.relative_to(raiz).parts
    except ValueError:
        return True  # fora da árvore (não acontece nos docs do pacote): só a existência
    atual = raiz
    for parte in partes:
        if parte not in os.listdir(str(atual)):
            return False
        atual = atual / parte
    return True


def docs() -> list:
    raiz = [RAIZ / n for n in ("README.md", "README.pt-BR.md", "CONTRIBUTING.md")]
    return [p for p in raiz if p.is_file()] + sorted((RAIZ / "docs").rglob("*.md"))


def links_quebrados(p: Path, raiz: Path = RAIZ) -> list:
    saida = []
    for n, ln in linhas_fora_de_cerca(p):
        for alvo in LINK.findall(CRASE.sub("", ln)):
            if alvo.startswith(("http://", "https://", "mailto:")):
                continue
            caminho, _, anc = alvo.partition("#")
            destino = (p.parent / caminho) if caminho else p
            onde = "%s:%d → %s" % (p.relative_to(raiz), n, alvo)
            if not existe(destino, raiz):
                saida.append(onde + " (arquivo não existe)")
            elif anc and destino.suffix == ".md" and anc not in ancoras(destino):
                saida.append(onde + " (âncora não existe)")
    return saida


def trecho(texto: str, de: str) -> str:
    """Do título que começa por `de` até o próximo `## ` (o título de fora)."""
    linhas = texto.splitlines()
    ini = next((i for i, ln in enumerate(linhas) if ln.startswith(de)), None)
    if ini is None:
        return ""
    fim = next((j for j in range(ini + 1, len(linhas)) if linhas[j].startswith("## ")), len(linhas))
    return "\n".join(linhas[ini:fim])


def linhas_de_tabela(texto: str) -> list:
    return [ln for ln in texto.splitlines() if ln.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", ln)]


class Links(unittest.TestCase):
    def test_todo_link_relativo_abre(self):
        quebrados = []
        for p in docs():
            quebrados += links_quebrados(p)
        self.assertEqual(quebrados, [], "\n".join(quebrados))

    def test_ancora_segue_a_regra_do_github(self):
        casos = {
            "1. O que você precisa": "1-o-que-você-precisa",
            "6. Seu primeiro projeto, do zero à publicação": "6-seu-primeiro-projeto-do-zero-à-publicação",
            "A parada ⏸" + chr(0xFE0F): "a-parada-" + chr(0xFE0F),  # o seletor de variação fica
            "`sdd-kb` e o `kb-dominios.py`": "sdd-kb-e-o-kb-dominiospy",
            unicodedata.normalize("NFD", "Glossário"): "glossário",
        }
        for titulo, esperado in casos.items():
            with self.subTest(titulo=titulo):
                self.assertEqual(ancora(titulo), esperado)

    def test_o_teste_acusa_link_quebrado(self):
        with tempfile.TemporaryDirectory() as d:
            raiz = Path(d).resolve()
            (raiz / "c.md").write_text("# C\n", encoding="utf-8")
            p = raiz / "a.md"
            p.write_text("# Título\n\n[ok](#título) [ok](c.md) [falta](b.md) [âncora](#outra) [caixa](C.md)\n"
                         "```\n[dentro de bloco](nao-existe.md)\n```\n", encoding="utf-8")
            achados = [x.split("→", 1)[1].strip() for x in links_quebrados(p, raiz)]
        self.assertEqual(achados, ["b.md (arquivo não existe)", "#outra (âncora não existe)",
                                   "C.md (arquivo não existe)"])


class Guia(unittest.TestCase):
    def setUp(self):
        self.assertTrue(GUIA.is_file(), "falta docs/pt-BR/guia-do-aluno.md")
        self.texto = ler(GUIA)

    def test_dez_blocos_numerados(self):
        for n in range(1, 11):
            with self.subTest(bloco=n):
                self.assertRegex(self.texto, r"(?m)^## %d\. \S" % n)

    def test_uma_ficha_por_skill(self):
        faltam = [s for s in SKILLS if not re.search(r"(?m)^#### %s\s*$" % re.escape(s), self.texto)]
        self.assertEqual(faltam, [], "skills sem ficha no catálogo")
        self.assertEqual(len(SKILLS), 31)  # F103 s2: sdd-irpf-review · F80: sdd-compartilhar · F87: sdd-rtc-review · F79: sdd-nbc-review · F34: sdd-investigar · F33 S2: sdd-roadmap · F18/F20: sdd-seguranca · F17b: ux-review-builder · F27: sdd-desempenho-banco · F28: sdd-configurar-revisores

    def test_os_sete_agentes(self):
        self.assertEqual([a for a in AGENTES if a not in self.texto], [])

    def test_instalacao_e_atualizacao_do_open(self):
        for termo in ("init --vendors", "--yes", "python3", "doctor", "sdd-open/releases/latest"):
            with self.subTest(termo=termo):
                self.assertIn(termo, self.texto)
        # F22: a versão nova chega pelo upgrade (o caminho de apagar a pasta e rodar o init saiu)
        self.assertIn("upgrade --dry-run", self.texto)
        self.assertIn("não commita nada", self.texto)
        self.assertNotIn("rode o `init` de novo com `--yes`: ele copia de volta", self.texto)

    def test_sem_as_premissas_do_starter(self):
        achados = [t for t in PROIBIDO_NO_GUIA if t in self.texto] + afirma_sdd_fora_do_git(self.texto)
        self.assertEqual(achados, [])

    def test_o_teste_acusa_sdd_fora_do_git(self):
        # As 2 frases do guia do sdd-starter e uma 3ª redação; o .env fora do GitHub continua livre.
        ruins = ("Os documentos ficam na pasta `sdd/` do projeto: `BRAINSTORM_NOME.md`, `DEFINE_NOME.md`, "
                 "`DESIGN_NOME.md`. Essa pasta **não vai para o GitHub** — é o seu caderno de trabalho.",
                 "| **`sdd/`** | A pasta do projeto onde ficam os documentos das fases. Não vai para o GitHub. |",
                 "A pasta `sdd/` não entra no git.",
                 "A pasta `sdd/` fica só no seu computador, fora do GitHub.",
                 "A pasta `sdd/` está no `.gitignore`.",
                 "Não suba a pasta `sdd/` para o GitHub.",
                 "Os arquivos de `sdd/` não são enviados ao GitHub.")
        for frase in ruins:
            with self.subTest(frase=frase[:40]):
                self.assertTrue(afirma_sdd_fora_do_git(frase))
        self.assertEqual(afirma_sdd_fora_do_git("O `.env` não vai para o GitHub.\n\nA pasta `sdd/` entra no git."), [])


class Quickstart(unittest.TestCase):
    def test_regra_validacoes_tabela_e_atualizacao(self):
        for lingua, (p, regra, valide, cabecalho) in QUICKSTART.items():
            texto = ler(p)
            passo4, passo5 = trecho(texto, "## 4."), trecho(texto, "## 5.")
            with self.subTest(lingua=lingua):
                self.assertIn(regra, texto)
                n = sum(1 for ln in texto.splitlines() if ln.lstrip("> ").startswith(valide))
                self.assertGreaterEqual(n, 4, "linhas '%s' em %s" % (valide, p.name))
                self.assertIn(cabecalho, passo4)
                self.assertEqual([a for a in AGENTES if a not in passo4], [], "agentes fora do passo 4")
                self.assertIn("doctor", passo5)
                self.assertIn("upgrade --dry-run", passo5)   # F22: a atualização é pelo upgrade
                self.assertNotIn("rm -r .agents/skills", passo5)
                self.assertNotIn("Lovable", texto)


class CuradoriaDoPlaybook(unittest.TestCase):
    """F14 AT-035: o mecanismo vem com o seu documento; o roadmap não muda."""

    def test_doc_nos_2_idiomas_com_o_que_a_pessoa_precisa(self):
        casos = {"en": (RAIZ / "docs/playbook-curation.md", "after** the push", "Decidi sozinho"),
                 "pt": (RAIZ / "docs/pt-BR/playbook-curation.md", "depois** do push", "Decidi sozinho")}
        for lingua, (doc, depois, recibo) in casos.items():
            texto = ler(doc)
            for trecho in (depois, recibo, "--colher", "--aplicar", "--conferir-bloco", "--validar-inv", "--cruzar", "--aplicar-inv",
                           "--selar", "--preparar", "[D3 · muda a regra do método]", "[D1 · não se desfaz]", "sdd/invariants.md",
                           "JA_JULGADO", "estado=ok|auto|humano"):
                with self.subTest(lingua=lingua, trecho=trecho):
                    self.assertIn(trecho, texto)

    def test_o_piso_do_anti_collapse_esta_nos_2_docs_de_hooks(self):
        self.assertIn("a single changed bullet always passes", ler(RAIZ / "docs/hooks.md"))
        self.assertIn("1 bullet alterado sempre passa", ler(RAIZ / "docs/pt-BR/hooks.md"))


class Roadmap(unittest.TestCase):
    def test_temas_status_e_sem_data(self):
        for lingua, (p, cabecalho, planejado, avaliacao, temas) in ROADMAP.items():
            self.assertTrue(p.is_file(), "falta %s" % p.relative_to(RAIZ))
            texto = ler(p)
            linhas = linhas_de_tabela(texto)
            with self.subTest(lingua=lingua):
                self.assertIn(cabecalho, texto.splitlines()[0])
                for tema in temas:
                    achadas = [ln for ln in linhas if tema in ln]
                    self.assertTrue(achadas, "tema '%s' fora da tabela" % tema)
                    self.assertIn(planejado, achadas[0])
                deltas = [ln for ln in linhas if "deltas" in ln]
                self.assertTrue(deltas, "linha de deltas fora da tabela")
                self.assertIn(avaliacao, deltas[0])
                self.assertNotIn(planejado, deltas[0])
                self.assertIsNone(re.search(r"\b20\d\d\b", texto), "o roadmap não leva data")
                # F8 entregou os hooks, a F9 o fluxo encadeado, a F10 + F11 a revisão adversarial e a F12 contexto e
                # governança: as linhas saíram do roadmap (3 temas) e viraram docs/hooks.md, docs/chained-flow.md,
                # docs/adversarial-review.md e docs/context-and-governance.md.
                self.assertEqual(len([ln for ln in linhas if not ln.startswith("| Tema") and not ln.startswith("| Theme")]), 2)
                self.assertFalse([ln for ln in linhas if "sdd-drive" in ln], "o sdd-drive saiu com a F14_DRIVE")
                self.assertFalse([ln for ln in linhas if "overnan" in ln], "contexto e governança saiu com a F12")
                self.assertFalse([ln for ln in linhas if "dversari" in ln], "a revisão adversarial já foi entregue")
                self.assertFalse([ln for ln in linhas if "**Hooks**" in ln], "a linha Hooks saiu com a F8")
                self.assertFalse([ln for ln in linhas if "Chained flow" in ln or "Fluxo encadeado" in ln],
                                 "a linha do fluxo encadeado saiu com a F9")

    def test_hooks_tem_documento_proprio_linkado_do_readme(self):
        for lingua, (doc, readme, link) in HOOKS_DOCS.items():
            with self.subTest(lingua=lingua):
                self.assertTrue(doc.is_file(), "falta %s" % doc.relative_to(RAIZ))
                texto = ler(doc)
                self.assertIn("--no-verify", texto)
                self.assertIn("core.hooksPath", texto)
                for classe in ("H2", "H3", "H4", "H5", "H6"):
                    self.assertIn(classe, texto)
                self.assertIn(link, ler(readme))
                self.assertEqual(links_quebrados(doc), [])


    def test_fluxo_encadeado_tem_documento_proprio_linkado_do_readme(self):
        for lingua, (doc, readme, link) in FLUXO_DOCS.items():
            with self.subTest(lingua=lingua):
                self.assertTrue(doc.is_file(), "falta %s" % doc.relative_to(RAIZ))
                texto = ler(doc)
                for termo in ("flow.autonomous", "[D1 · não se desfaz]", "[auto · de rotina]", "40",
                              "AGUARDANDO_HUMANO", "sdd-fluxo.sh seguir", "Release"):
                    self.assertIn(termo, texto)
                self.assertIn(link, ler(readme))
                self.assertEqual(links_quebrados(doc), [])

    def test_llm_no_codigo_tem_documento_proprio_linkado_do_readme(self):
        # F13 (AT-031): a skill saiu do roadmap e o mecanismo vem com o seu documento.
        casos = {"en": (RAIZ / "docs/llm-in-code.md", RAIZ / "README.md", "docs/llm-in-code.md",
                        RAIZ / "docs/roadmap.md", "truncated on purpose"),
                 "pt": (RAIZ / "docs/pt-BR/llm-in-code.md", RAIZ / "README.pt-BR.md", "docs/pt-BR/llm-in-code.md",
                        RAIZ / "docs/pt-BR/roadmap.md", "truncado de propósito")}
        for lingua, (doc, readme, link, roadmap, truncado) in casos.items():
            with self.subTest(lingua=lingua):
                texto = ler(doc)
                for termo in ("sdd-loop-builder", "LOOP_SPEC", "LLM_PROMPTS_DESIGN.md", "design-lint.py",
                              "prompt-drift-scan.sh", "wrapper_pattern", "contraste.sh", "`0`", "`2`", "`64`", "2.5.8",
                              "3.3.7", "2.4.13", truncado):
                    self.assertIn(termo, texto)
                self.assertIn(link, ler(readme))
                self.assertEqual(links_quebrados(doc), [])
                self.assertNotIn("sdd-loop-builder", ler(roadmap))

    def test_drive_tem_documento_proprio_linkado_do_readme(self):
        # F14_DRIVE (AT-036): saiu do roadmap e o mecanismo vem com o seu documento.
        casos = {"en": (RAIZ / "docs/sdd-drive.md", RAIZ / "README.md", "docs/sdd-drive.md", RAIZ / "docs/roadmap.md"),
                 "pt": (RAIZ / "docs/pt-BR/sdd-drive.md", RAIZ / "README.pt-BR.md", "docs/pt-BR/sdd-drive.md", RAIZ / "docs/pt-BR/roadmap.md")}
        for lingua, (doc, readme, link, roadmap) in casos.items():
            with self.subTest(lingua=lingua):
                for termo in ("sdd-drive.sh", "drive.max_rounds", "deploy-do-sha.sh", "sdd-archive.py", "--fundo", "gate-alterado"):
                    self.assertIn(termo, ler(doc))
                self.assertIn(link, ler(readme))
                self.assertEqual(links_quebrados(doc), [])
                self.assertNotIn("sdd-drive", ler(roadmap))

    def test_contexto_e_governanca_tem_documento_proprio_linkado_do_readme(self):
        # F12 (AT-022): passos 1.5 e 11, o exit 5 depois de atualizar, a linha de dispensa, patterns e os scripts.
        casos = {"en": (RAIZ / "docs/context-and-governance.md", RAIZ / "README.md", "docs/context-and-governance.md"),
                 "pt": (RAIZ / "docs/pt-BR/context-and-governance.md", RAIZ / "README.pt-BR.md",
                        "docs/pt-BR/context-and-governance.md")}
        for lingua, (doc, readme, link) in casos.items():
            with self.subTest(lingua=lingua):
                texto = ler(doc)
                for termo in ("1.5", "11", "GOVERNANÇA NÃO REVISADA", "| **Governança** | dispensada —",
                              "sdd/patterns/dominio.md", "contexto-lint.sh", "patterns-lint.sh",
                              "governanca-fronteira.sh", "governanca-bloco.py", "docs-extract-decisions.sh",
                              "exit 40", "90"):
                    self.assertIn(termo, texto)
                self.assertIn(link, ler(readme))
                self.assertNotIn("/sdd-define → /sdd-governanca", ler(readme))
                self.assertEqual(links_quebrados(doc), [])

    def test_revisao_adversarial_tem_documento_proprio_linkado_do_readme(self):
        # F10 (AT-041): o mecanismo vem com o seu documento; a linha do roadmap fica *planned* até a F11.
        casos = {"en": (RAIZ / "docs/adversarial-review.md", RAIZ / "README.md", "docs/adversarial-review.md",
                        ("Exits and what to do", "Only one engine", "In the release", "Privacy", "Cost")),
                 "pt": (RAIZ / "docs/pt-BR/adversarial-review.md", RAIZ / "README.pt-BR.md",
                        "docs/pt-BR/adversarial-review.md",
                        ("Exits e o que fazer", "Uma engine só", "Na release", "Privacidade", "Custo"))}
        for lingua, (doc, readme, link, secoes) in casos.items():
            with self.subTest(lingua=lingua):
                texto = ler(doc)
                for termo in secoes + ("review.revisor1", "review.auditor", "--um-engine", "--conferir", "--ledger",
                                       "data_collection", "diversidade: nenhuma", "review_externo: dispensado",
                                       "git-common-dir"):
                    self.assertIn(termo, texto)
                for exitc in ("| 0 |", "| 64 |", "| 65 |", "| 66 |", "| 67 |", "| 68 |"):
                    self.assertIn(exitc, texto)
                self.assertIn(link, ler(readme))
                self.assertEqual(links_quebrados(doc), [])
        for guia in (RAIZ / "docs/adaptation-guide.md", RAIZ / "docs/pt-BR/adaptation-guide.md"):
            self.assertIn("sdd/review/registry.tsv", ler(guia))


class Comparison(unittest.TestCase):
    def test_deltas_continua_em_avaliacao_na_coluna_do_open(self):
        for lingua, (p, inicio, status) in COMPARISON.items():
            linhas = [ln for ln in ler(p).splitlines() if ln.startswith(inicio)]
            with self.subTest(lingua=lingua):
                self.assertEqual(len(linhas), 1, "linha '%s' em %s" % (inicio, p.name))
                celula = linhas[0].strip().strip("|").split("|")[-1]
                self.assertIn(status, celula)
                self.assertIn("❌", celula)
                self.assertNotIn("✅", celula)


class ReadmeEAgents(unittest.TestCase):
    def test_readme_cita_as_skills_a_kb_e_o_ok(self):
        for lingua, (p, roadmap, ok, outro) in README.items():
            texto = ler(p)
            with self.subTest(lingua=lingua):
                self.assertEqual([s for s in SKILLS if s not in texto], [])
                for termo in ("kb-dominios.py", "docs/pt-BR/guia-do-aluno.md", roadmap, ok, outro):
                    self.assertIn(termo, texto)

    def test_agents_tmpl(self):
        texto = ler(AGENTS_TMPL)
        for termo in PREPARO + ("sdd-kb", "sdd/bin/kb-dominios.py", "um OK só", "{{VENDORS}}"):
            with self.subTest(termo=termo):
                self.assertIn(termo, texto)


class PorQueCadaRegra(unittest.TestCase):
    def test_secao_com_itens(self):
        for s in COM_SECAO:
            texto = ler(RAIZ / ".agents/skills" / s / "SKILL.md")
            with self.subTest(skill=s):
                titulos = list(TITULO_SECAO.finditer(texto))
                self.assertEqual(len(titulos), 1, "título 'Por que cada regra existe'")
                resto = texto[titulos[0].end():]
                fim = re.search(r"(?m)^## ", resto)
                corpo = resto[:fim.start()] if fim else resto
                itens = [ln for ln in corpo.splitlines() if ITEM_SECAO.match(ln)]
                self.assertGreaterEqual(len(itens), 3, "itens '- **regra** — motivo'")
                if s in FASE:
                    self.assertTrue(fim and resto[fim.start():].startswith("## Encerramento (obrigatório)"),
                                    "a seção vem logo antes de '## Encerramento (obrigatório)'")


if __name__ == "__main__":
    unittest.main()
