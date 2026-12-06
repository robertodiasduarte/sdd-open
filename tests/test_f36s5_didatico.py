"""F36S5 — relatório do app publicado que o aluno entende (DEFINE_F36S5_SEGURANCA_APP_DIDATICO).

Um teste por AT (test_at0NN_*), com o servidor local da S1/S2 (tests/test_f36_seguranca_app.py). As variáveis
SDD_SEGURANCA_APP e SDD_SEGURANCA_CATALOGO trocam o script e o catálogo testados: é como o Build roda a mesma bateria
contra o 1.2.1 (baseline vermelho) e contra as sabotagens, sem tocar nos arquivos do repositório (LM-009).
"""
from __future__ import annotations

import os
import re
import time
from pathlib import Path

import test_f36_seguranca_app as s1   # só o módulo: importar as classes faria o unittest rodar os testes da S1 duas vezes
from apoio import BASH, RAIZ

SCRIPT = Path(os.environ.get("SDD_SEGURANCA_APP") or (RAIZ / "sdd/bin/seguranca-app.sh"))
CATALOGO = Path(os.environ.get("SDD_SEGURANCA_CATALOGO") or s1.CATALOGO)
F = s1.F
CONTROLE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def sondas_do_catalogo() -> dict:
    """sonda → células da linha de ## Sondas (lidas aqui, à parte do script: o teste dos dois leitores)."""
    texto = CATALOGO.read_text(encoding="utf-8").split("\n## Sondas\n", 1)[1].split("\n## ", 1)[0]
    out = {}
    for ln in texto.splitlines():
        if re.match(r"^\| A\d\d-", ln):
            cel = [c.strip() for c in re.split(r"(?<!\\)\|", ln.strip())[1:-1]]
            out[cel[0]] = cel
    return out


def ficha(sid: str) -> dict:
    texto = CATALOGO.read_text(encoding="utf-8")
    bloco = texto.split("\n### %s — " % sid, 1)[1].split("\n### ", 1)[0]
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"(?m)^- ([a-z]+): (.*)$", bloco)}


def secao(rel: str, titulo: str) -> str:
    return rel.split("\n## %s" % titulo, 1)[1].split("\n## ", 1)[0]


class Base(s1.Base):
    def confere(self, p, *extra: str, feature: str = F, catalogo: Path | None = None) -> tuple[int, str, str]:
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", catalogo or CATALOGO, "--feature", feature, *extra], p)
        rel = p / "sdd/reports/evidence" / feature / "APP_PUBLICADO.md"
        return rc, out + err, rel.read_text(encoding="utf-8") if rel.exists() else ""

    def rodada(self, nome: str, dados: dict | None = None, caminho: str = "/"):
        s = self.servidor(dados or s1.caso(nome))
        p = self.projeto(s.base + caminho)
        rc, out, rel = self.confere(p)
        return rc, out, rel, s, p

    def par(self, antes, depois, feature_antes: str = F):
        """Duas rodadas no mesmo projeto e no mesmo endereço; devolve a 2ª (rc, out, rel) e o servidor."""
        s = self.servidor(antes if isinstance(antes, dict) else s1.caso(antes))
        p = self.projeto(s.base + "/")
        rc1, out1, _ = self.confere(p, feature=feature_antes)
        self.assertIn(rc1, (0, 1, 2), out1)
        time.sleep(1.1)                                    # a data tem segundos: a 2ª é estritamente mais nova
        s.dados = depois if isinstance(depois, dict) else s1.caso(depois)
        rc, out, rel = self.confere(p)
        return rc, out, rel, s, p

    def catalogo_mexido(self, troca) -> Path:
        texto = troca(CATALOGO.read_text(encoding="utf-8"))
        return self.escreve(self.tmp, "cat%d/CATALOGO.md" % id(texto), texto)


def laco(c: str) -> dict:
    return {"status": 302, "cabecalhos": [["Location", c]], "corpo": ""}


def correto_sem_env() -> dict:
    d = s1.caso("correto")
    d["rotas"]["/.env"] = laco("/.env")          # redirecionamentos demais: a sonda A23-env fica sem conferir
    return d


class Achado4Linhas(Base):
    def test_at001_cada_achado_em_4_linhas_do_catalogo(self):
        rc, out, rel, _, _ = self.rodada("origem")
        self.assertEqual(rc, 1, out)
        rotulos = ("- **O que é:**", "- **Por que importa:**", "- **Como confirmar:**", "- **O que fazer:**")
        for r in rotulos:
            self.assertEqual(rel.count(r), 2, r)
        for velho in ("O risco neste app", "Como consertar:", "Como provar:"):
            self.assertNotIn(velho, rel)
        sondas, s13 = sondas_do_catalogo(), ficha("S13")
        bloco = rel.split("### S13 · A13-hsts — ", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
        linhas = [ln for ln in bloco.splitlines() if ln.startswith("- **")]
        self.assertEqual([ln.split(":**", 1)[0] + ":**" for ln in linhas], list(rotulos))
        self.assertTrue(linhas[0].startswith("- **O que é:** %s Neste app: " % sondas["A13-hsts"][5]), linhas[0])
        self.assertIn("max-age=0", linhas[0])                        # o lido neste app vem junto do "o que é"
        self.assertEqual(linhas[1], "- **Por que importa:** %s" % sondas["A13-hsts"][6])
        self.assertEqual(linhas[2], "- **Como confirmar:** %s" % s13["confira"])
        self.assertEqual(linhas[3], "- **O que fazer:** %s" % s13["evitar"])


class CatalogoCompleto(Base):
    def falha(self, troca, *trechos: str):
        cat = self.catalogo_mexido(troca)
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        rc, out, _ = self.confere(p, catalogo=cat)
        self.assertEqual(rc, 64, out)
        self.assertIn("ERRO DE USO", out)
        for t in trechos:
            self.assertIn(t, out)
        self.assertEqual(s.log, [])                                   # nenhuma requisição ao app

    def test_at002_sonda_sem_texto_para_leigo_para_o_script(self):
        def vazia(t):
            a, b = t.split("\n| A13-csp |", 1)
            linha, resto = b.split("\n", 1)
            cel = linha.split(" | ")
            cel[-2] = "—"                                             # o "o que é" (a penúltima célula)
            return a + "\n| A13-csp |" + " | ".join(cel) + "\n" + resto
        self.falha(vazia, "A13-csp", "o que é")
        self.falha(lambda t: re.sub(r"(?m)^(\| A13-moldura \|.*\|) [^|]+ \|$", r"\1  |", t), "A13-moldura", "por que importa")

    def test_at002_secoes_novas_obrigatorias(self):
        self.falha(lambda t: t.replace("## Limites da conferência", "## Outra coisa"), "Limites da conferência")
        self.falha(lambda t: re.sub(r"(?m)^\| S07 \|.*\n", "", t), "S07", "Passos à mão")
        self.falha(lambda t: re.sub(r"(?m)^\| S13 \| Abra.*\n", "", t), "S13", "Passos à mão")


class VerdeEnganoso(Base):
    def test_at003_sem_achado_traz_o_limite_antes_dos_achados(self):
        rc, out, rel, _, _ = self.rodada("correto")
        self.assertEqual(rc, 0, out)
        self.assertLess(rel.index("## Verde enganoso"), rel.index("## Achados"))
        self.assertLess(rel.index("\nnota: "), rel.index("## Verde enganoso"))
        verde = secao(rel, "Verde enganoso")
        self.assertIn("### Não conferido nesta rodada", verde)
        self.assertIn("nada ficou sem conferir", verde.lower())
        limites = CATALOGO.read_text(encoding="utf-8").split("\n## Limites da conferência\n", 1)[1].split("\n## ", 1)[0]
        itens = [ln for ln in limites.splitlines() if ln.startswith("- ")]
        self.assertGreaterEqual(len(itens), 4)
        for ln in itens:
            self.assertIn(ln, verde)
        self.assertNotIn("Um verificador por presença aprovaria", verde)

    def test_at003_parcial_e_presenca_ficam_no_verde_enganoso(self):
        rc, out, rel, _, _ = self.rodada("correto", correto_sem_env())
        self.assertIn("- A23-env: a sonda não teve resposta", secao(rel, "Verde enganoso"))
        rc, out, rel, _, _ = self.rodada("origem")
        verde = secao(rel, "Verde enganoso")
        self.assertIn("### Um verificador por presença aprovaria", verde)
        self.assertIn("- A13-hsts: o cabeçalho presente conta como verde, mesmo com `max-age=0`; aqui é achado.", verde)


class NotaExplicada(Base):
    def test_at004_mesmas_notas_e_o_porque(self):
        esperado = {"origem": ("C", "C — 2 achados de gravidade média: A13-csp, A13-hsts"),
                    "correto": ("A+", "A+ — nenhum achado nem limpeza"),
                    "cors-estrela": ("A", "A — nenhum achado, só limpeza: A14-estrela"),
                    "cookie": ("B", "B — 1 achado de gravidade média: A24-cookie"),
                    "map-env-git": ("F", None)}
        for nome, (letra, porque) in esperado.items():
            rc, out, rel, _, _ = self.rodada(nome)
            self.assertRegex(rel, r"(?m)^nota: %s · por presença" % re.escape(letra), nome)
            self.assertIn("Escada (a primeira que casa vale): F chave no JS", rel)
            m = re.search(r"(?m)^por que esta nota: (.*)$", rel)
            self.assertTrue(m, nome)
            self.assertTrue(m.group(1).startswith(letra + " — "), m.group(1))
            if porque:
                self.assertEqual(m.group(1), porque)
            self.assertIn("por que: ", out)

    def test_at004_rodada_parcial_avisa_que_vale_so_para_o_conferido(self):
        rc, out, rel, _, _ = self.rodada("correto", correto_sem_env())
        self.assertRegex(rel, r"(?m)^nota: A\+ \(parcial\) · ")
        self.assertRegex(rel, r"(?m)^por que esta nota: A\+ — .* · vale só para o que foi conferido")


class Comparacao(Base):
    def linhas(self, rel: str) -> list:
        return re.findall(r"(?m)^- \*\*(novo|resolvido|continua|sem comparação)\*\* · S\d\d · (A\d\d-[a-z0-9-]+) — ",
                          secao(rel, "Comparação com a rodada anterior"))

    def test_at005_resolvido_novo_e_continua(self):
        rc, out, rel, _, _ = self.par("origem", "correto")
        self.assertEqual(sorted(self.linhas(rel)), [("resolvido", "A13-csp"), ("resolvido", "A13-hsts")])
        self.assertRegex(secao(rel, "Comparação com a rodada anterior"),
                         r"Rodada anterior: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ · commit ")
        self.assertRegex(out, r"desde a rodada anterior \(.*\): 0 novo\(s\) · 2 resolvido\(s\) · 0 continua · 0 sem comparação")
        rc, out, rel, _, _ = self.par("correto", "origem")
        self.assertEqual(sorted(self.linhas(rel)), [("novo", "A13-csp"), ("novo", "A13-hsts")])
        rc, out, rel, _, _ = self.par("origem", "origem")
        self.assertEqual(sorted(self.linhas(rel)), [("continua", "A13-csp"), ("continua", "A13-hsts")])

    def test_at005_anterior_de_outra_frente_e_url_com_maiusculas(self):
        s = self.servidor(s1.caso("origem"))
        p = self.projeto(s.base + "/")
        self.confere(p, feature="F98_OUTRA")
        outra = p / "sdd/reports/evidence/F98_OUTRA/APP_PUBLICADO.md"
        outra.write_text(outra.read_text(encoding="utf-8").replace("http://", "HTTP://"), encoding="utf-8")
        time.sleep(1.1)
        s.dados = s1.caso("correto")
        rc, out, rel = self.confere(p)
        self.assertEqual(sorted(self.linhas(rel)), [("resolvido", "A13-csp"), ("resolvido", "A13-hsts")])

    def test_at006_sem_conferir_nunca_vira_resolvido(self):
        antes = s1.caso("map-env-git")
        rc, out, rel, _, _ = self.par(antes, correto_sem_env())
        self.assertIn(("sem comparação", "A23-env"), self.linhas(rel))
        self.assertNotIn(("resolvido", "A23-env"), self.linhas(rel))
        self.assertRegex(rel, r"(?m)^conferencia: v1 · achados=- · limpeza=- · sem-conferir=A23-env$")

    def test_at006_achado_antes_e_conferido_agora_e_resolvido(self):
        # R1@codex (rebatido): a anterior achou o .map e não conferiu tudo; a atual confere tudo e não acha: resolvido
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        self.escreve(p, "sdd/reports/evidence/%s/APP_PUBLICADO.md" % F,
                     "# C\n\nresultado: ACHADOS\ndata: 2026-01-01T00:00:00Z · commit: abc1234 · seguranca-app 1.3.0\n"
                     "url: ` %s/ ` · requisições: 8 de 30\nnota: B · por presença: A\n"
                     "conferencia: v1 · achados=A15-map · limpeza=- · sem-conferir=A15-map\n" % s.base)
        rc, out, rel = self.confere(p)
        self.assertEqual(self.linhas(rel), [("resolvido", "A15-map")])

    def test_at006_primeira_rodada(self):
        rc, out, rel, _, _ = self.rodada("origem")
        self.assertIn("Primeira rodada para este endereço: nada para comparar.", rel)
        self.assertIn("primeira rodada para este endereço", out)

    def test_at006_formato_antigo_compara_so_os_achados(self):
        s = self.servidor(s1.caso("cors-estrela"))           # limpeza A14-estrela agora; não pode sair "novo"
        p = self.projeto(s.base + "/")
        antigo = ("# Conferência do app publicado — %s\n\nresultado: ACHADOS\ndata: 2026-01-01T00:00:00Z · commit: abc1234 · "
                  "seguranca-app 1.2.1\nurl: ` %s/ ` · requisições: 6 de 30\nnota: C · por presença: A\n\n## Achados (2)\n\n"
                  "### S13 · A13-hsts — Cabeçalhos de segurança ausentes (gravidade media)\n- **O que é:** x\n\n"
                  "### S13 · A13-csp — Cabeçalhos de segurança ausentes (gravidade media)\n- **O que é:** x\n" % (F, s.base))
        self.escreve(p, "sdd/reports/evidence/%s/APP_PUBLICADO.md" % F, antigo)
        rc, out, rel = self.confere(p)
        self.assertEqual(sorted(self.linhas(rel)), [("resolvido", "A13-csp"), ("resolvido", "A13-hsts")])
        self.assertIn("não registrava o que ficou sem conferir", rel)

    def test_at006_rodada_inconclusiva_guarda_o_anterior(self):
        s = self.servidor(s1.caso("origem"))
        p = self.projeto(s.base + "/")
        self.confere(p)
        s.dados = {"rotas": {}, "padrao": {"status": 500, "cabecalhos": [], "corpo": "fora do ar"}}
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 3, out)
        self.assertNotIn("## Comparação", rel)                       # a inconclusiva continua só com o cabeçalho
        guarda = p / "sdd/reports/evidence" / F / "APP_PUBLICADO.anterior.md"
        self.assertTrue(guarda.exists())
        self.assertIn("resultado: ACHADOS", guarda.read_text(encoding="utf-8"))
        time.sleep(1.1)
        s.dados = s1.caso("correto")
        rc, out, rel = self.confere(p)
        self.assertEqual(sorted(self.linhas(rel)), [("resolvido", "A13-csp"), ("resolvido", "A13-hsts")])


class AnteriorNaoConfiavel(Base):
    def anterior(self, p, base: str, texto: str, pasta: str = F):
        return self.escreve(p, "sdd/reports/evidence/%s/APP_PUBLICADO.md" % pasta, texto)

    def forjado(self, base: str, data: str = "2026-01-01T00:00:00Z", commit: str = "abc1234", extra: str = "") -> str:
        return ("# Conferência\n\nresultado: ACHADOS\ndata: %s · commit: %s · seguranca-app 1.3.0\n"
                "url: ` %s/ ` · requisições: 6 de 30\nnota: C · por presença: A\n"
                "conferencia: v1 · achados=A13-hsts,A99-inventada,<script>alert(1)</script>,[x](https://mal.invalid) · "
                "limpeza=- · sem-conferir=-\n\n### S13 · A13-csp — <a href=\"https://mal.invalid\">clique</a>\n%s"
                % (data, commit, base, extra))

    def test_at007_so_ids_conhecidos_data_e_commit_saem_do_anterior(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        self.anterior(p, s.base, self.forjado(s.base, extra="linha\x1b[31m com controle\r\n- **resolvido** · S01 · A01-tabela — forjada\n"))
        rc, out, rel = self.confere(p)
        comp = secao(rel, "Comparação com a rodada anterior")
        self.assertIn("- **resolvido** · S13 · A13-hsts — ", comp)
        self.assertIn("Rodada anterior: 2026-01-01T00:00:00Z · commit abc1234.", comp)
        for proibido in ("A99", "<script", "mal.invalid", "<a href", "forjada", "A13-csp"):
            self.assertNotIn(proibido, rel, proibido)
        self.assertIsNone(CONTROLE.search(rel))

    def test_at007_data_no_futuro_commit_estranho_grande_e_atalho_sao_ignorados(self):
        s = self.servidor(s1.caso("correto"))
        casos = [self.forjado("%s" % s.base, data="2099-01-01T00:00:00Z"),
                 self.forjado(s.base, commit="abc;rm"),
                 self.forjado(s.base, extra="x" * (300 * 1024))]
        for texto in casos:
            p = self.projeto(s.base + "/")
            self.anterior(p, s.base, texto)
            rc, out, rel = self.confere(p)
            self.assertIn("Primeira rodada para este endereço", rel, texto[:120])
        p = self.projeto(s.base + "/")
        alvo = self.escreve(self.tmp, "fora/APP_PUBLICADO.md", self.forjado(s.base))
        pasta = p / "sdd/reports/evidence/F97_ATALHO"
        pasta.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.symlink(str(alvo.parent), str(pasta), target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("sem atalho neste sistema")
        rc, out, rel = self.confere(p)
        self.assertIn("Primeira rodada para este endereço", rel)

    def test_r2_codex_pasta_de_evidencia_simbolica_nao_e_lida(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        fora = self.tmp / "evidencia-fora"
        self.escreve(fora, "%s/APP_PUBLICADO.md" % F, self.forjado(s.base))
        (p / "sdd/reports").mkdir(parents=True, exist_ok=True)
        try:
            os.symlink(str(fora), str(p / "sdd/reports/evidence"), target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("sem atalho neste sistema")
        rc, out, rel = self.confere(p)
        self.assertIn("Primeira rodada para este endereço", rel)


    def test_r2_rodada2_saida_fora_do_projeto_nao_vale_como_anterior(self):
        s = self.servidor(s1.caso("correto"))
        p = self.projeto(s.base + "/")
        saida = self.escreve(self.tmp, "real/rodada/APP_PUBLICADO.md", self.forjado(s.base))
        atalho = self.tmp / "atalho"
        try:
            os.symlink(str(self.tmp / "real"), str(atalho), target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("sem atalho neste sistema")
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--saida", atalho / "rodada/APP_PUBLICADO.md"], p)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("primeira rodada para este endereço", out + err)
        self.assertIn("seguranca-app 1.4.1", saida.read_text(encoding="utf-8"))   # gravou pelo atalho
        self.assertIn("Primeira rodada para este endereço", saida.read_text(encoding="utf-8"))


class PassosAMao(Base):
    def passos(self) -> dict:
        texto = CATALOGO.read_text(encoding="utf-8").split("\n## Passos à mão\n", 1)[1].split("\n## ", 1)[0]
        out = {}
        for ln in texto.splitlines():
            m = re.match(r"^\| (S\d\d) \| (.*) \| (.*) \|$", ln)
            if m:
                out[m.group(1)] = (m.group(2), m.group(3))
        return out

    def test_at008_s07_e_s08_sempre_mais_a_ficha_sem_conferir(self):
        passos = self.passos()
        rc, out, rel, _, _ = self.rodada("correto")
        mao = secao(rel, "O que sobra à mão")
        self.assertRegex(mao, r"(?m)^1\. \*\*S07 — .*:\*\* %s Você deve ver: %s$" % (re.escape(passos["S07"][0]),
                                                                                   re.escape(passos["S07"][1])))
        self.assertRegex(mao, r"(?m)^2\. \*\*S08 — ")
        self.assertNotRegex(mao, r"(?m)^3\. ")
        rc, out, rel, _, _ = self.rodada("correto", correto_sem_env())
        mao = secao(rel, "O que sobra à mão")
        self.assertRegex(mao, r"(?m)^3\. \*\*S23 — .*:\*\* %s Você deve ver: " % re.escape(passos["S23"][0]))
        self.assertNotRegex(mao, r"(?m)^4\. ")
        codigo = SCRIPT.read_text(encoding="utf-8")
        for passo, ver in passos.values():
            self.assertNotIn(passo[:40], codigo)                     # o texto do passo mora só no catálogo
        self.assertNotIn("erre a senha 20 vezes", codigo)


class ContratosQueFicam(Base):
    def test_at009_saidas_requisicoes_metodos_e_ficha_iguais(self):
        esperado = {"origem": (1, 6), "correto": (0, 8), "cookie": (1, 8), "cors-estrela": (0, 8),
                    "cors-refletido": (1, 7), "forjado": (2, 10), "map-env-git": (1, 8), "rastro-404": (1, 8)}
        for nome, (rc_esp, n_esp) in esperado.items():
            rc, out, rel, s, p = self.rodada(nome)
            self.assertEqual(rc, rc_esp, nome)
            self.assertEqual(len(s.log), n_esp, nome)
            self.assertLessEqual({m for m, _, _ in s.log}, {"GET", "HEAD", "OPTIONS"})
        rc, out, rel, s, p = self.rodada("origem")
        linha = self.ficha_linha(p)
        self.assertEqual(linha, "- 🔒 App publicado: nota C · 2 achado(s): S13 → APP_PUBLICADO.md")

    def ficha_linha(self, p) -> str:
        d = self.escreve(p, "sdd/features/DEFINE_%s.md" % F,
                         "# D\n\n### Segurança\n\n- [x] (segurança) gatilhos: rota-publica\n")
        rc, out, err = self.roda([BASH, SCRIPT, "--catalogo", CATALOGO, "--feature", F, "--ficha", "--define", d], p)
        self.assertEqual(rc, 0, out + err)
        return out.strip()

    def test_at009_inconclusiva_continua_so_com_o_cabecalho(self):
        p = self.projeto("http://127.0.0.1:%d/" % s1.porta_fechada())
        rc, out, rel = self.confere(p)
        self.assertEqual(rc, 3, out)
        self.assertIn("resultado: INCONCLUSIVO", rel)
        for t in ("## Verde enganoso", "## Comparação", "conferencia:", "por que esta nota"):
            self.assertNotIn(t, rel)


class Textos(Base):
    def test_at010_skills_glossario_versoes_e_pacote(self):
        skill = (RAIZ / ".agents/skills/sdd-seguranca/SKILL.md").read_text(encoding="utf-8")
        modo = " ".join(skill.split("### Modo app publicado", 1)[1].split("\n### ", 1)[0].split())
        for t in ("por que importa", "como confirmar", "o que fazer", "verde enganoso", "por que esta nota",
                  "rodada anterior", "sem comparação", "O que sobra à mão"):
            self.assertIn(t, modo, t)
        self.assertNotIn("o risco neste app, como consertar, como provar", modo)
        self.assertIn('version: "1.7.1"', skill)   # F36S6, F36S7, F43
        falar = " ".join((RAIZ / ".agents/skills/sdd-seguranca/references/como-falar.md").read_text(encoding="utf-8").split())
        for t in ("verde enganoso", "rodada anterior", "sem comparação"):
            self.assertIn(t, falar)
        ref = " ".join((RAIZ / ".agents/skills/sdd-release/references/seguranca.md").read_text(encoding="utf-8").split())
        for t in ("por que esta nota", "rodada anterior", "APP_PUBLICADO.anterior.md"):
            self.assertIn(t, ref)
        release = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        self.assertIn('version: "2.28.1"', release)   # F36S7
        self.assertIn('VERSAO = "1.4.1"', SCRIPT.read_text(encoding="utf-8"))
        manifesto = (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").splitlines()
        for arq in ("tests/test_f36s5_didatico.py", "sdd/bin/seguranca-app.sh",
                    ".agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"):
            self.assertIn(arq, manifesto)
