"""F88 s2 (SDD_DESIGN_CONFERIDO_s2) — a classe do achado no ledger da revisão e as seções condicionais do DESIGN.

Um método `test_at0NN_*` por AT do DEFINE (`sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md`):
  AT-001, AT-002  ledger-revisao-lint.sh: o cabeçalho de 8 colunas, o de 7 e o misto; a classe na lista fechada
  AT-003          a coluna nova não muda o loop, o seguir design, o revisao-design nem a linha concluída:
  AT-004, AT-005  eval-revisores.sh conta por classe; custo-feature.sh lê 7 ou 8 células e põe o resto fora da conta
  AT-006, AT-007  templates do DESIGN, skills, molde do ledger e contrato
  AT-008          o hash do DESIGN no META da revisão (tirado do patch congelado) e a regra do loop --design
  AT-009          o seguir design mostra as linhas 🛑 do design-lint
  AT-010          o manifest e o Advisor Ledger dentro de cerca não valem (a sem_cerca nas 2 leituras antigas)

Tudo roda os scripts de verdade, por subprocess, em pastas temporárias; nenhum teste chama modelo nem rede (a revisão usa
o adapter simulado de sdd/fixtures/revisao/adapters/stub.sh, como tests/test_revisao.py).
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path

import test_f23_custo as c23
import test_f88_design_conferido as s1
from apoio import BASH, RAIZ, WINDOWS, Sandbox
from test_drive import D as D_DRIVE, PROGRESS as PROGRESS_DRIVE, define as define_drive
from test_revisao import REG_STUB, Base as BaseRevisao, meta

LINT_LEDGER = RAIZ / "sdd/bin/ledger-revisao-lint.sh"
EVAL = RAIZ / "sdd/bin/eval-revisores.sh"
FLUXO = RAIZ / "sdd/bin/sdd-fluxo.sh"
DESIGN_LINT = RAIZ / "sdd/bin/design-lint.py"
FX = RAIZ / "sdd/fixtures/f88s2"
FX_FLUXO = RAIZ / "sdd/fixtures/fluxo"
GUIA = RAIZ / "sdd/review/prompts/v2/reviewer-design.md"
TEMPLATES = (RAIZ / "sdd/templates/DESIGN_TEMPLATE.md", RAIZ / ".agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md")
# A origin/main em que a s2 começou (com a s1 publicada): o código de antes, para as comparações de não regressão.
ANTES = "a03b002b"
PASTA = "EXTERNAL_REVIEW_20261222-000000"
CAB7 = "| achado | sev | veredito | rodada | evidência | dano | revisão |"
SEP7 = "|---|---|---|---|---|---|---|"
NOTA = "> Condicional: preencha quando há quem leia esta seção"


def ler(p) -> str:
    return Path(p).read_text(encoding="utf-8")


def sha(texto: str) -> str:
    return hashlib.sha256(texto.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def classes_do_guia() -> list:
    bloco = re.search(r"<what_to_look_for>(.*?)</what_to_look_for>", ler(GUIA), re.S).group(1)
    return re.findall(r"(?m)^- `([a-z-]+)` —", bloco)


def classes_do_script(p) -> list:
    return re.findall(r'"([a-z-]+)"', re.search(r"^CLASSES = \((.*?)\)", ler(p), re.S | re.M).group(1))


def para_8(texto: str, classe_d: str = "outro") -> str:
    """O mesmo ledger com a coluna `classe` no fim de cada linha de tabela (a classe só nas rodadas D<n>)."""
    saida = []
    for ln in texto.split("\n"):
        if ln.strip() == CAB7:
            ln = ln.rstrip() + " classe |"
        elif ln.strip() == SEP7:
            ln = ln.rstrip() + "---|"
        elif ln.lstrip().startswith("|"):
            c = [x.strip() for x in re.split(r"(?<!\\)\|", ln)][1:-1]
            ln = ln.rstrip() + " %s |" % (classe_d if len(c) > 3 and c[3].startswith("rodada=D") else "—")
        saida.append(ln)
    return "\n".join(saida)


def secao(texto: str, titulo: str) -> str:
    """O corpo de uma seção `## <titulo>` ou `### <titulo>`, até o próximo título do mesmo nível ou acima."""
    m = re.search(r"^(#{2,3}) %s[^\n]*\n(.*?)(?=^#{2,3} |\Z)" % re.escape(titulo), texto, re.M | re.S)
    return m.group(2) if m else ""


class Base(Sandbox):
    def lint(self, *arquivos):
        rc, out, err = self.roda([BASH, LINT_LEDGER, *arquivos], self.tmp)
        return rc, out + err

    def fluxo(self, *args, cwd=None, env=None):
        rc, out, err = self.roda([BASH, FLUXO, *args], cwd or self.tmp, env)
        return rc, out + err


# ── AT-001 e AT-002: o lint do ledger ───────────────────────────────────────────────────────────────────────────
class AT001Lint(Base):
    def test_at001_cabecalho_de_8_e_o_misto_passam(self):
        for nome in ("LEDGER_8.md", "LEDGER_MISTO.md"):
            with self.subTest(ledger=nome):
                rc, out = self.lint(FX / nome)
                self.assertEqual(rc, 0, out)

    def test_at001_os_ledgers_de_7_colunas_do_repositorio_dao_o_exit_de_antes(self):
        antes = self.tmp / "antes"
        shutil.copytree(str(RAIZ / "sdd/bin"), str(antes / "sdd/bin"))
        velho = subprocess.run(["git", "-C", str(RAIZ), "show", ANTES + ":sdd/bin/ledger-revisao-lint.sh"],
                               capture_output=True, check=True).stdout
        (antes / "sdd/bin/ledger-revisao-lint.sh").write_bytes(velho)
        ledgers = sorted(list((RAIZ / "sdd/reviews").glob("LEDGER_REVISAO_*.md"))
                         + list((RAIZ / "sdd/archive").rglob("LEDGER_REVISAO_*.md")))
        conferidos = 0
        for p in ledgers:
            if " classe |" in ler(p):
                continue   # o ledger de 8 colunas é novo: o lint de antes o recusaria de propósito
            conferidos += 1
            with self.subTest(ledger=p.name):
                rc_agora = self.roda([BASH, LINT_LEDGER, p], self.tmp)[0]
                rc_antes = self.roda([BASH, antes / "sdd/bin/ledger-revisao-lint.sh", p], self.tmp)[0]
                self.assertEqual(rc_agora, rc_antes)
        self.assertGreater(conferidos, 10)


class AT002Lint(Base):
    def test_at002_contagem_classe_invalida_e_classe_no_codigo_reprovam_com_arquivo_linha(self):
        casos = {"LEDGER_CONTAGEM_ERRADA.md": ("LEDGER_CONTAGEM_ERRADA.md:5 — a linha tem 8 células e o cabeçalho que "
                                               "vale para ela tem 7",
                                               "LEDGER_CONTAGEM_ERRADA.md:9 — a linha tem 7 célula(s) e o cabeçalho "
                                               "que vale para ela tem 8"),
                 "LEDGER_CLASSE_INVALIDA.md": ("LEDGER_CLASSE_INVALIDA.md:5 — classe `estilo` fora de",),
                 "LEDGER_CLASSE_NO_CODIGO.md": ("LEDGER_CLASSE_NO_CODIGO.md:5 — classe `outro` numa rodada do código",)}
        for nome, trechos in casos.items():
            with self.subTest(ledger=nome):
                rc, out = self.lint(FX / nome)
                self.assertEqual(rc, 2, out)
                for t in trechos:
                    self.assertIn(t, out)

    def test_at002_as_classes_do_lint_e_do_eval_sao_as_do_guia_do_revisor(self):
        guia = classes_do_guia()
        self.assertEqual(len(guia), 7)
        self.assertEqual(guia[-1], "outro")
        for p in (LINT_LEDGER, EVAL):
            with self.subTest(script=p.name):
                self.assertEqual(classes_do_script(p), guia)

    def test_at002_todas_as_classes_do_guia_e_o_travessao_passam(self):
        linhas = "".join("| R%d | MED | APLICADA | rodada=D1 | DESIGN v1.1 | nao | %s | %s |\n" % (i, PASTA, c)
                         for i, c in enumerate(classes_do_guia() + ["—"], 1))
        p = self.escreve(self.tmp, "LEDGER_REVISAO_T.md",
                         "# T\n\n%s classe |\n%s---|\n%s" % (CAB7, SEP7, linhas))
        rc, out = self.lint(p)
        self.assertEqual(rc, 0, out)


# ── AT-003: a coluna nova não muda o que o loop, o seguir e o revisao-design leem ────────────────────────────────
class AT003Equivalencia(s1.Fluxo):
    REVIEWS = ("review-ok", "review-impasse", "review-desempate-procede", "review-desempate-refutado",
               "review-2-revisores", "review-invalida")

    def par(self, nome: str, texto: str):
        """Duas pastas com o mesmo nome relativo do ledger: a de 7 colunas e a de 8."""
        pastas = []
        for k, t in (("sete", texto), ("oito", para_8(texto))):
            d = self.tmp / ("%s-%s" % (nome, k))
            d.mkdir()
            (d / "LEDGER_REVISAO_X.md").write_text(t, encoding="utf-8")
            pastas.append(d)
        return pastas

    def roda_loop(self, d: Path, review: str, rodada: str, com_design: bool):
        shutil.copytree(str(FX_FLUXO / review), str(d / "rev"))
        args = ["loop", "--review", "rev", "--ledger", "LEDGER_REVISAO_X.md", "--rodada", rodada]
        if com_design:
            shutil.copy(str(FX_FLUXO / "DESIGN_ledger_vazio.md"), str(d / "DESIGN_X.md"))
            args += ["--design", "DESIGN_X.md"]
        rc, out = self.fluxo(*args, cwd=d)
        shutil.rmtree(str(d / "rev"))
        conc = re.findall(r"(?m)^concluída:.*$", ler(d / "LEDGER_REVISAO_X.md"))
        return rc, out.replace(str(d), "<d>"), conc

    def test_at003_loop_da_mesma_saida_com_7_e_8_colunas(self):
        ledgers = sorted(FX_FLUXO.glob("ledger-*.md"))
        self.assertGreaterEqual(len(ledgers), 4)
        n = 0
        for led in ledgers:
            for review in self.REVIEWS:
                for rodada, com_design in (("1", False), ("D1", False), ("D1", True), ("3", False)):
                    texto = ler(led)
                    if rodada.startswith("D"):
                        texto = re.sub(r"rodada=1\b", "rodada=D1", texto)
                    n += 1
                    sete, oito = self.par("c%d" % n, texto)
                    with self.subTest(ledger=led.name, review=review, rodada=rodada, design=com_design):
                        self.assertEqual(self.roda_loop(sete, review, rodada, com_design),
                                         self.roda_loop(oito, review, rodada, com_design))

    def test_at003_seguir_e_revisao_design_iguais_com_7_e_8_colunas(self):
        for rodada_hash in ("atual", "outro"):
            saidas = []
            for oito in (False, True):
                r = self.repo_fluxo()
                texto = ler(r / "sdd/features/DESIGN_V.md")
                h = sha(texto) if rodada_hash == "atual" else "0" * 64
                self.conclusao(r, h, self.linha("R1"), self.linha("R2", sev="MED", ver="APLICADA"))
                led = r / "sdd/reviews/LEDGER_REVISAO_V.md"
                if oito:
                    led.write_text(para_8(ler(led)), encoding="utf-8")
                seg = self.fluxo("seguir", "design", "sdd/features/DEFINE_V.md", "build", cwd=r)
                rd = self.fluxo("revisao-design", "sdd/features/DEFINE_V.md", cwd=r)
                saidas.append((seg[0], seg[1].replace(str(r), "<r>"), rd[0], rd[1].replace(str(r), "<r>")))
            with self.subTest(hash=rodada_hash):
                self.assertEqual(saidas[0], saidas[1])
                self.assertEqual(saidas[0][0], 0 if rodada_hash == "atual" else 1, saidas[0])


# ── AT-004: o eval-revisores.sh conta por classe ────────────────────────────────────────────────────────────────
class AT004Eval(Base):
    def mede(self, texto: str):
        rev = self.tmp / ("reviews-%d" % (len(list(self.tmp.glob("reviews-*"))) + 1))
        for pasta in sorted(set(re.findall(r"EXTERNAL_REVIEW_\d{8}-\d{6}", texto))):
            shutil.copytree(str(RAIZ / "sdd/fixtures/custo/reviews/EXTERNAL_REVIEW_20261115-110000"), str(rev / pasta))
        led = self.escreve(rev.parent, rev.name + "-LEDGER_REVISAO_F.md", texto)
        alvo = rev.parent / (rev.name + "-ledgers")
        alvo.mkdir()
        shutil.move(str(led), str(alvo / "LEDGER_REVISAO_F.md"))
        rc, out, err = self.roda([BASH, EVAL, rev, "--ledgers", alvo / "LEDGER_REVISAO_F.md"], self.tmp)
        self.assertEqual(rc, 0, out + err)
        return out.replace(str(rev), "<rev>").replace(str(alvo), "<led>")

    @staticmethod
    def classes(out: str) -> str:
        return out[out.index("Classe dos achados do DESIGN por frente"):]

    @staticmethod
    def sem_classes(out: str) -> str:
        return re.sub(r"\nClasse dos achados do DESIGN por frente[^\n]*\n\n(?:\|[^\n]*\n)+", "", out)

    def test_at004_conta_cada_classe_por_frente_e_o_resto_nao_muda(self):
        guia = classes_do_guia()
        linhas = "".join("| R%d | MED | APLICADA | rodada=D1 | DESIGN v1.1 | nao | %s |\n" % (i, PASTA)
                         for i in range(1, len(guia) + 3))
        linhas += "| R1 | HIGH | APLICADA | rodada=1 | teste: `test_x` · conserto | sim | %s |\n" % PASTA.replace("00", "01", 1)
        sete = "# F\n\n%s\n%s\n%s" % (CAB7, SEP7, linhas)
        oito = para_8(sete)
        classes = guia + ["—", "inventada"]   # a 8ª e a 9ª linhas D1: travessão e classe fora da lista
        k = iter(classes)
        oito = re.sub(r"(rodada=D1 \|.*?\| )outro( \|)$", lambda m: m.group(1) + next(k) + m.group(2), oito, flags=re.M)
        out7, out8 = self.mede(sete), self.mede(oito)
        self.assertEqual(self.sem_classes(out7).replace("reviews-1", "reviews-N"),
                         self.sem_classes(out8).replace("reviews-2", "reviews-N"))
        tabela = re.search(r"^\| F \|(.*)\|$", self.classes(out8), re.M).group(1).split("|")
        cont = [int(x) for x in tabela]
        self.assertEqual(cont, [1] * 7 + [2], out8)   # cada classe 1 vez; o travessão e a inventada são `sem classe`
        cab = re.search(r"^\| Frente \|(.*)\|$", self.classes(out8), re.M).group(1)
        self.assertEqual([x.strip() for x in cab.split("|")], guia + ["sem classe"])
        tabela7 = re.search(r"^\| F \|(.*)\|$", self.classes(out7), re.M).group(1).split("|")
        self.assertEqual([int(x) for x in tabela7], [0] * 7 + [len(guia) + 2])   # a linha de 7 células: sem classe


# ── AT-005: o custo-feature.sh ──────────────────────────────────────────────────────────────────────────────────
class AT005Custo(c23.Base):
    def ledger(self) -> Path:
        return self.copiado["ledgers"] / "LEDGER_REVISAO_F99_TESTE.md"

    def linha_de_base(self) -> str:
        mapa = self.escreve(self.tmp, "mapa.tsv", "%s\t%s\t%s\n" % (c23.F, self.raiz, self.ledger()))
        rc, out, err = self.custo("--linha-de-base", str(mapa), "--precos", str(self.copiado["precos"]), "--saida", "-")
        self.assertEqual(rc, 0, out + err)
        return re.sub(r"(?m)^> Gerado por .*$", "", out)

    def test_at005_8_colunas_contam_igual_e_linha_fora_do_formato_e_n_d(self):
        rc, antes, _ = self.custo_padrao_saida()
        base_linha = self.linha_de_base()
        self.ledger().write_text(para_8(ler(self.ledger())), encoding="utf-8")
        rc8, depois, _ = self.custo_padrao_saida()
        self.assertEqual((rc8, self.tabela(depois)), (rc, self.tabela(antes)))
        self.assertEqual(self.linha_de_base(), base_linha)
        self.assertNotIn("fora da conta: a linha do ledger", depois)
        with open(self.ledger(), "a", encoding="utf-8") as h:
            h.write("| R9 | LOW | APLICADA | rodada=1 | x |\n")
        n = len(ler(self.ledger()).splitlines())
        rc5, cinco, _ = self.custo_padrao_saida()
        self.assertEqual(rc5, 0)
        self.assertIn("LEDGER_REVISAO_F99_TESTE.md:%d fora da conta: a linha do ledger tem 5 célula(s) (7 ou 8)" % n,
                      cinco)
        self.assertIn("n/d", " ".join(self.tabela(cinco)["revisão"]))

    def custo_padrao_saida(self):
        return self.custo(c23.F, "--precos", str(self.copiado["precos"]), "--saida", "-")


# ── AT-006: as seções condicionais e o padrão citado ───────────────────────────────────────────────────────────
class AT006Templates(Sandbox):
    def test_at006_as_3_secoes_condicionais_nos_2_templates_e_as_outras_como_antes(self):
        for p in TEMPLATES:
            texto = ler(p)
            rel = p.relative_to(RAIZ).as_posix()   # o git show quer /, e no Windows o str() dá \
            velho = subprocess.run(["git", "-C", str(RAIZ), "show", "%s:%s" % (ANTES, rel)], capture_output=True,
                                   check=True).stdout.decode("utf-8")
            for titulo in ("Agent Assignment Rationale", "Configuration", "Observability"):
                with self.subTest(template=p.name, secao=titulo):
                    corpo = secao(texto, titulo)
                    self.assertTrue(corpo, "a seção %s sumiu" % titulo)
                    self.assertTrue(corpo.lstrip().startswith(NOTA), corpo[:200])
                    self.assertIn("`N.A. — <motivo>`", re.sub(r"\s*\n>\s*", " ", corpo))
                    self.assertIn("mantenha a seção", re.sub(r"\s*\n>\s*", " ", corpo))
            for titulo in ("Components", "Integration Points"):
                with self.subTest(template=p.name, secao=titulo):
                    self.assertEqual(secao(texto, titulo), secao(velho, titulo))
                    self.assertNotIn(NOTA, secao(texto, titulo))
        principal = ler(TEMPLATES[0])
        self.assertIn("passo 4.5 da `sdd-design`", secao(principal, "Landmines aplicáveis"))
        self.assertNotIn("Step 4.5 do `/design`", principal)
        advisor = re.sub(r"\s+", " ", secao(principal, "Advisor Ledger"))
        for termo in ("ledger da revisão", "hash do DESIGN", "`seguir design`", "a release"):
            self.assertIn(termo, advisor)
        self.assertIn("ledger da revisão", re.sub(r"\s+", " ", secao(ler(TEMPLATES[1]), "Advisor Ledger")))

    def test_at006_skill_e_modo_web_mandam_citar_o_padrao(self):
        skill = re.sub(r"\s+", " ", secao(ler(RAIZ / ".agents/skills/sdd-design/SKILL.md"), "5. Code Patterns"))
        web = re.sub(r"\s+", " ", ler(RAIZ / ".agents/skills/sdd-design/web/MODO_WEB.md"))
        for texto, nome in ((skill, "SKILL"), (web, "MODO_WEB")):
            with self.subTest(arquivo=nome):
                self.assertIn("Cite o padrão que já existe, não cole", texto)
                self.assertIn("patterns/<x>.md §Esqueleto", texto)
                self.assertIn("`arquivo:linha`", texto)
                self.assertIn("N.A. — <motivo>", texto)
        self.assertIn("Code Patterns citam o padrão existente", web)

    def test_at006_design_com_as_3_secoes_em_na_passa_no_lint_e_no_drive(self):
        p = RAIZ / "sdd/fixtures/design/DESIGN_CONDICIONAIS_NA.md"
        texto = ler(p)
        for titulo in ("Agent Assignment Rationale", "Configuration", "Observability"):
            self.assertRegex(secao(texto, titulo), r"(?m)^N\.A\. — \S")
        rc, out, err = self.roda([BASH, "-c", '"$1" -B "$2" "$3"', "_", s1.PYTHON, DESIGN_LINT, p], self.tmp)
        self.assertEqual(rc, 0, out + err)
        total = int(re.search(r"\*\*Total Files:\*\*\s*(\d+)", texto).group(1))
        # Modify em vez de Create: a revisão do DESIGN fica dispensável e o drive semeia (como no AT-002 da s1)
        self.assertEqual(self.tarefas_do_drive(texto.replace("| Create |", "| Modify |")), total)

    def tarefas_do_drive(self, texto: str) -> int:
        r = self.repo("drive")
        self.git(r, "symbolic-ref", "HEAD", "refs/heads/frente")
        for s in ("sdd/bin/sdd-drive.sh", "sdd/bin/verify-gate.sh", "sdd/bin/sdd-fluxo.sh", "sdd/bin/design-lint.py",
                  "sdd/bin/revisoes-define.py"):
            self.copia(s, r)
        self.escreve(r, "sdd/bin/report-lint.py", "import sys\nsys.exit(0)\n" + ler(RAIZ / "sdd/bin/report-lint.py"))
        self.escreve(r, ".gitignore", ".verde\ngate.calls\n")
        self.escreve(r, D_DRIVE, define_drive())
        self.escreve(r, "sdd/features/DESIGN_F.md", texto)
        self.commit(r)
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-drive.sh", "iniciar", D_DRIVE], r)
        self.assertTrue((r / PROGRESS_DRIVE).is_file(), out + err)
        return len(re.findall(r"(?m)^- \[ \] ", ler(r / PROGRESS_DRIVE)))


# ── AT-007: o molde, o contrato e as skills com a coluna `classe` ───────────────────────────────────────────────
class AT007Molde(Base):
    def test_at007_molde_contrato_e_skills_trazem_a_classe(self):
        molde = ler(RAIZ / "sdd/templates/LEDGER_REVISAO_TEMPLATE.md")
        self.assertIn(CAB7 + " classe |\n" + SEP7 + "---|", molde)
        plano = re.sub(r"\s+", " ", molde)
        for termo in ["copie a linha `classe:` do achado"] + classes_do_guia() + ["Nas rodadas do código, sempre `—`"]:
            self.assertIn(termo, plano)
        contrato = ler(RAIZ / "sdd/WORKFLOW_CONTRACTS.yaml")
        bloco = contrato[contrato.index("ledger_revisao:"):contrato.index("eval_revisores:")]
        colunas = re.findall(r'^    - "([^"]+)"', bloco[bloco.index("colunas:"):bloco.index("colunas_antigas:")], re.M)
        self.assertEqual(colunas[-1], "classe")
        self.assertEqual(len(colunas), 8)
        lista = re.findall(r'^    - "([^"]+)"', bloco[bloco.index("  classe:"):bloco.index("classe_regra:")], re.M)
        self.assertEqual(lista, classes_do_guia())
        build = re.sub(r"\s+", " ", ler(RAIZ / ".agents/skills/sdd-build/SKILL.md"))
        self.assertIn("e a `classe`, que na revisão do código é sempre `—`", build)
        self.assertIn("com `rodada=D<n>` e a classe (a última coluna", build)
        design = re.sub(r"\s+", " ", ler(RAIZ / ".agents/skills/sdd-design/SKILL.md"))
        self.assertIn("na coluna `classe` (a última), a linha `classe:` do achado no `reviewer.md`", design)

    def test_at007_o_exemplo_do_molde_preenchido_passa_no_lint(self):
        molde = ler(RAIZ / "sdd/templates/LEDGER_REVISAO_TEMPLATE.md")
        exemplo = re.search(r"(?m)^  (R1 · .*)$", molde).group(1)
        linha = "| " + " | ".join(x.strip() for x in exemplo.split(" · ")) + " |\n"
        self.assertEqual(linha.count(" | ") + 1, 8, linha)
        p = self.escreve(self.tmp, "LEDGER_REVISAO_M.md", molde.replace(SEP7 + "---|\n", SEP7 + "---|\n" + linha, 1))
        rc, out = self.lint(p)
        self.assertEqual(rc, 0, out)


# ── AT-008: o hash do DESIGN no META e a regra do loop ──────────────────────────────────────────────────────────
class AT008Loop(s1.Fluxo):
    def cena(self, campo, *linhas, rodada="D1", nome="DESIGN_X.md", teto=None):
        r = self.repo("r%d" % (len(list(self.tmp.glob("r*"))) + 1))
        d = self.escreve(r, "sdd/features/" + nome, ler(FX_FLUXO / "DESIGN_ledger_vazio.md"))
        rev = r / PASTA
        rev.mkdir()
        (rev / "META.txt").write_text("reviewer_exit : 0\nauditor_exit : 0\n"
                                      + ("" if campo is None else "design_sha256 : %s\n" % campo), encoding="utf-8")
        for f in ("reviewer.verdicts.jsonl", "auditor.verdicts.jsonl"):
            (rev / f).write_text("", encoding="utf-8")
        led = self.escreve(r, "LEDGER_REVISAO_X.md", "# X\n\n%s classe |\n%s---|\n%s" % (CAB7, SEP7, "".join(linhas)))
        args = ["loop", "--review", PASTA, "--ledger", "LEDGER_REVISAO_X.md", "--rodada", rodada,
                "--design", "sdd/features/" + nome] + (["--teto", teto] if teto else [])
        rc, out = self.fluxo(*args, cwd=r)
        return rc, out, ler(led), sha(ler(d))

    def aplicada(self, rodada="D1"):
        return "| R1 | MED | APLICADA | rodada=%s | DESIGN v1.1 | nao | %s | outro |\n" % (rodada, PASTA)

    def test_at008_hash_igual_ausente_ou_com_aplicada_conclui(self):
        atual = sha(ler(FX_FLUXO / "DESIGN_ledger_vazio.md"))
        casos = {"igual": ("sdd/features/DESIGN_X.md=" + atual, ()),
                 "sem o campo": (None, ()),
                 "com traço": ("-", ()),
                 "diferente com APLICADA": ("sdd/features/DESIGN_X.md=" + "0" * 64, (self.aplicada(),)),
                 # a APLICADA dentro de bloco cercado conta, como conta para os graves do loop e para o lint (INV-002;
                 # raio de impacto da release)
                 "diferente com APLICADA em cerca": ("sdd/features/DESIGN_X.md=" + "0" * 64,
                                                     ("```\n", self.aplicada(), "```\n"))}
        for nome, (campo, linhas) in casos.items():
            with self.subTest(caso=nome):
                rc, out, led, h = self.cena(campo, *linhas)
                self.assertEqual(rc, 0, out)
                self.assertIn("concluída: rodada=D1 design_sha256=%s %s" % (h, PASTA), led)

    def test_at008_hash_diferente_sem_aplicada_nao_conclui(self):
        casos = {"diferente": ("sdd/features/DESIGN_X.md=" + "0" * 64, (), 10, "D1"),
                 "outro DESIGN no META": ("sdd/features/DESIGN_Y.md=" + "0" * 64, (), 10, "D1"),
                 "APLICADA de outra rodada": ("sdd/features/DESIGN_X.md=" + "0" * 64, (self.aplicada("D0"),), 10, "D1"),
                 "no teto": ("sdd/features/DESIGN_X.md=" + "0" * 64, (), 20, "D3")}
        for nome, (campo, linhas, esperado, rodada) in casos.items():
            with self.subTest(caso=nome):
                rc, out, led, _ = self.cena(campo, *linhas, rodada=rodada)
                self.assertEqual(rc, esperado, out)
                # F88 s3: sem a chave deste DESIGN no META, a frase diz que a chave falta, não "≠ o atual"
                self.assertIn("o META da revisão não tem a chave deste DESIGN" if nome == "outro DESIGN no META"
                              else "o DESIGN mudou depois da revisão (design_sha256 do META ≠ o atual)", out)
                self.assertNotIn("concluída:", led)

    def test_at008_caminho_com_igual_e_dois_designs(self):
        atual = sha(ler(FX_FLUXO / "DESIGN_ledger_vazio.md"))
        campo = "sdd/features/DESIGN_A=B.md=%s outra/DESIGN_A=B.md=%s" % (atual, "0" * 64)
        rc, out, led, _ = self.cena(campo, nome="DESIGN_A=B.md")
        self.assertEqual(rc, 0, out)
        self.assertIn("concluída:", led)


class AT008Revisao(BaseRevisao):
    """O META gravado pelo adversarial-review.sh de verdade, com o adapter simulado."""

    def projeto_com(self, base: dict, feat: dict) -> Path:
        r = self.repo("p%d" % (len(list(self.tmp.glob("p*"))) + 1))
        self.git(r, "checkout", "-q", "-b", "main")
        self.escreve(r, "src/conta.sh", "a\n")
        for rel, t in base.items():
            (r / rel).parent.mkdir(parents=True, exist_ok=True)
            (r / rel).write_bytes(t)
        self.commit(r, "base")
        self.git(r, "checkout", "-q", "-b", "feat")
        for rel, t in feat.items():
            (r / rel).parent.mkdir(parents=True, exist_ok=True)
            (r / rel).write_bytes(t)
        self.escreve(r, "sdd/config.yaml", "review:\n  registry: %s\n" % REG_STUB)
        with open(r / ".git/info/exclude", "a", encoding="utf-8") as h:
            h.write("sdd/reports/reviews/\n")
        return r

    def revisao(self, r: Path, paths: str, env=None):
        rc, out = self.ar(r, "--base", "main", "--reviewer", "stub-a", "--auditor", "stub-b", "--no-revisor2",
                          "--feature", "X", "--paths", paths, env=env)
        self.assertEqual(rc, 0, out)
        return meta(self.pasta(r))

    @staticmethod
    def pares(m: dict) -> dict:
        return dict(x.rsplit("=", 1) for x in m["design_sha256"].split())

    def test_at008_meta_traz_o_hash_do_design_em_lf_e_crlf_e_a_revisao_do_codigo_nao(self):
        texto = "# DESIGN: X\n\nlinha 1\nlinha 2\n"
        for fim in ("\n", "\r\n"):
            with self.subTest(fim=repr(fim)):
                r = self.projeto_com({}, {"sdd/features/DEFINE_X.md": b"def\n",
                                          "sdd/features/DESIGN_X.md": texto.replace("\n", fim).encode("utf-8")})
                m = self.revisao(r, "sdd/features/DEFINE_X.md sdd/features/DESIGN_X.md")
                self.assertEqual(self.pares(m), {"sdd/features/DESIGN_X.md": sha(texto)})
                linhas = ler(self.pasta(r) / "META.txt").splitlines()
                i = [k for k, ln in enumerate(linhas) if ln.startswith("guia_revisor")][0]
                self.assertTrue(linhas[i + 1].startswith("design_sha256"), linhas[i + 1])
        r = self.projeto_com({}, {"src/novo.sh": b"novo\n"})
        rc, out = self.ar(r, "--base", "main", "--reviewer", "stub-a", "--auditor", "stub-b", "--no-revisor2")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("design_sha256", ler(self.pasta(r) / "META.txt"))

    def test_at008_hash_do_conteudo_do_patch_novo_modificado_sem_fim_de_linha_e_sem_mudanca(self):
        velho = b"# DESIGN\n\n" + b"".join(b"linha %d\n" % i for i in range(1, 30))
        novo = velho.replace(b"linha 3\n", b"linha 3 mudada\n").replace(b"linha 25\n", b"") + b"fim sem quebra"
        casos = {"novo sem fim de linha": ({}, {"d/DESIGN_X.md": b"a\nb"}, b"a\nb"),
                 "modificado": ({"d/DESIGN_X.md": velho}, {"d/DESIGN_X.md": novo}, novo),
                 "modificado ganhando o fim de linha": ({"d/DESIGN_X.md": b"a\nb"}, {"d/DESIGN_X.md": b"a\nb\nc\n"},
                                                        b"a\nb\nc\n"),
                 "sem mudança": ({"d/DESIGN_X.md": velho}, {}, velho),
                 # o git corta linha só no \n; um \r sozinho fica dentro da linha (revisão do código, rodada 2, R1)
                 "CR sozinho no meio da linha": ({"d/DESIGN_X.md": b"a\rb\nc\n"}, {"d/DESIGN_X.md": b"a\rb\nd\n"},
                                                 b"a\rb\nd\n")}
        for nome, (base, feat, esperado) in casos.items():
            with self.subTest(caso=nome):
                r = self.projeto_com(base, dict(feat, **{"d/DEFINE_X.md": b"def\n"}))
                m = self.revisao(r, "d/DEFINE_X.md d/DESIGN_X.md")
                self.assertEqual(self.pares(m), {"d/DESIGN_X.md": hashlib.sha256(esperado).hexdigest()})

    def test_at008_dois_designs_com_o_mesmo_nome_e_a_chave_igual_a_do_loop(self):
        r = self.projeto_com({}, {"a/DEFINE_X.md": b"def\n", "a/DESIGN_X.md": b"conteudo A\n",
                                  "b/DESIGN_X.md": b"conteudo B\n"})
        m = self.revisao(r, "./a/DEFINE_X.md ./a/DESIGN_X.md b/DESIGN_X.md")
        self.assertEqual(m["design_sha256"], "a/DESIGN_X.md=%s b/DESIGN_X.md=%s" % (sha("conteudo A\n"),
                                                                                    sha("conteudo B\n")))
        # o loop, rodado de uma subpasta, casa a chave que o adversarial-review.sh gravou
        rev = r / "sub" / PASTA
        rev.mkdir(parents=True)
        (rev / "META.txt").write_text("reviewer_exit : 0\nauditor_exit : 0\ndesign_sha256 : %s\n" % m["design_sha256"],
                                      encoding="utf-8")
        for f in ("reviewer.verdicts.jsonl", "auditor.verdicts.jsonl"):
            (rev / f).write_text("", encoding="utf-8")
        for alvo, esperado in (("../a/DESIGN_X.md", 0), ("../b/DESIGN_X.md", 0)):
            with self.subTest(design=alvo):
                led = r / "sub" / ("LEDGER_%s.md" % alvo[3])
                led.write_text("# L\n\n%s classe |\n%s---|\n" % (CAB7, SEP7), encoding="utf-8")
                rc, out, err = self.roda([BASH, FLUXO, "loop", "--review", PASTA, "--ledger", led.name, "--rodada",
                                          "D1", "--design", alvo], r / "sub", self.env)
                self.assertEqual(rc, esperado, out + err)
        (r / "b/DESIGN_X.md").write_bytes(b"conteudo A\n")   # o conteúdo do outro DESIGN não serve para este
        led = r / "sub" / "LEDGER_c.md"
        led.write_text("# L\n\n%s classe |\n%s---|\n" % (CAB7, SEP7), encoding="utf-8")
        rc, out, err = self.roda([BASH, FLUXO, "loop", "--review", PASTA, "--ledger", led.name, "--rodada", "D1",
                                  "--design", "../b/DESIGN_X.md"], r / "sub", self.env)
        self.assertEqual(rc, 10, out + err)

    @unittest.skipIf(WINDOWS, "git de mentira: no Windows um script sem extensão não vira executável para o subprocess")
    def test_at008_design_editado_durante_o_congelamento_fica_com_o_hash_do_patch(self):
        texto = b"# DESIGN\n\noriginal\n"
        r = self.projeto_com({}, {"sdd/features/DEFINE_X.md": b"def\n", "sdd/features/DESIGN_X.md": texto})
        real = shutil.which("git", path=self.env["PATH"])
        falso = self.tmp / "git-falso"
        falso.mkdir()
        (falso / "git").write_text(
            "#!/bin/sh\ncase \" $* \" in *\" diff \"*\"--binary\"*)\n  \"%s\" \"$@\"; rc=$?\n"
            "  printf 'editado no meio\\n' >> \"%s\"; exit $rc;;\nesac\nexec \"%s\" \"$@\"\n"
            % (real, r / "sdd/features/DESIGN_X.md", real), encoding="utf-8")
        os.chmod(str(falso / "git"), 0o755)
        env = dict(self.env, PATH=str(falso) + os.pathsep + self.env["PATH"])
        m = self.revisao(r, "sdd/features/DEFINE_X.md sdd/features/DESIGN_X.md", env=env)
        self.assertIn(b"editado no meio", (r / "sdd/features/DESIGN_X.md").read_bytes())
        self.assertNotIn(b"editado no meio", (self.pasta(r) / "diff.patch").read_bytes())
        self.assertEqual(self.pares(m), {"sdd/features/DESIGN_X.md": hashlib.sha256(texto).hexdigest()})


# ── AT-009: o seguir design mostra as linhas 🛑 do lint ─────────────────────────────────────────────────────────
class AT009Seguir(s1.Fluxo):
    def test_at009_seguir_mostra_as_linhas_do_lint_com_barra_normal(self):
        r = self.repo_fluxo()
        d = r / "sdd/features/DESIGN_V.md"
        texto = ler(d)
        i, j = texto.index("## Landmines aplicáveis"), texto.index("## Code Patterns")
        d.write_text(texto[:i] + texto[j:], encoding="utf-8")
        gancho = self.tmp / "gancho-windows"
        gancho.mkdir()
        (gancho / "sitecustomize.py").write_text(
            "import os\n_r = os.path.relpath\n"
            "os.path.relpath = lambda p, start=os.curdir: _r(p, start).replace('/', '\\\\')\n", encoding="utf-8")
        env = dict(self.env, PYTHONPATH=str(gancho))
        rc, out, err = self.roda([BASH, FLUXO, "seguir", "design", "sdd/features/DEFINE_V.md", "build"], r, env)
        self.assertEqual(rc, 1, out + err)
        linha = [ln for ln in (out + err).splitlines() if ln.startswith("PARAR: o DESIGN não passa no design-lint")]
        self.assertTrue(linha, out + err)
        self.assertIn("🛑 sdd/features/DESIGN_V.md", linha[0])
        self.assertIn("Landmines", linha[0])
        self.assertNotIn("\\", linha[0])


# ── AT-010: manifest e Advisor Ledger dentro de cerca não valem ────────────────────────────────────────────────
class AT010Cerca(s1.Fluxo):
    @staticmethod
    def cercas(arq: str) -> dict:
        falso = ler(FX / arq)
        corpo = falso.split("````markdown\n", 1)[1].rsplit("````", 1)[0]
        return {"4 crases com uma de 3 dentro": falso,
                "com rótulo": "```text title=exemplo\n" + corpo.replace("```\n", "", 1) + "```\n\n",
                "de tis": "~~~\n" + corpo + "~~~\n\n",
                "em comentário": "<!--\n" + corpo + "-->\n\n"}

    def test_at010_review_design_ignora_o_manifest_cercado(self):
        base = ler(FX_FLUXO / "DESIGN_dispensavel.md")
        rc, out = self.fluxo("review-design", FX_FLUXO / "DESIGN_dispensavel.md")
        self.assertEqual(rc, 1, out)   # o manifest de fora da cerca continua lido: 2 novos, dispensável
        for nome, falso in self.cercas("cerca-manifest.md").items():
            with self.subTest(cerca=nome):
                d = self.escreve(self.tmp, "DESIGN_C.md", base.replace("## File Manifest", falso + "## File Manifest", 1))
                rc, out = self.fluxo("review-design", d)
                self.assertEqual(rc, 1, out)
                self.assertIn("DISPENSAVEL: 2 arquivo(s) novo(s)", out)

    def test_at010_seguir_ignora_o_advisor_ledger_cercado(self):
        for nome, falso in self.cercas("cerca-advisor.md").items():
            with self.subTest(cerca=nome):
                r = self.repo_fluxo()
                d = r / "sdd/features/DESIGN_V.md"
                texto = ler(d)
                d.write_text(texto.replace("## Testing Strategy", falso + "## Testing Strategy", 1), encoding="utf-8")
                rc, out = self.fluxo("seguir", "design", "sdd/features/DEFINE_V.md", "build", cwd=r)
                self.assertEqual(rc, 1, out)
                self.assertIn("não registrada no Advisor Ledger", out)

    def test_at010_advisor_ledger_de_fora_da_cerca_continua_valendo(self):
        r = self.repo_fluxo()
        d = r / "sdd/features/DESIGN_V.md"
        texto = ler(d)
        i = texto.index("## Advisor Ledger")
        j = texto.index("## Revision History")
        d.write_text(texto[:i] + ler(FX / "cerca-advisor.md") + "## Advisor Ledger\n\n| # | Nota | Severidade | Veredito | "
                     "Evidência |\n|---|---|---|---|---|\n| 1 | nota | HIGH | APLICADA | `a.md:1` |\n\n---\n\n" + texto[j:],
                     encoding="utf-8")
        rc, out = self.fluxo("seguir", "design", "sdd/features/DEFINE_V.md", "build", cwd=r)
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
