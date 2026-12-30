"""F87 s3 — as revisões NBC e RTC disparadas no fim da sdd-define: prova de AT-001 a AT-015 do DEFINE_SDD_RTC_s3.

Os scripts rodam como o aluno os roda (subprocesso), sobre projetos montados com os casos de `evals/casos/` das duas
skills. Cada If/Then tem o caso que para e o que passa. O que só o agente faz (seguir o passo 14, não despachar o 3º
revisor) é conferido pelo texto do passo e da referência: isso prova a instrução, não a obediência.

Cada método começa por `test_atNNN_`: o Verify Gate exige ao menos um por AT, e o vermelho de cada um roda com
`-k test_atNNN`. Nenhum teste vai à internet.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path
from unittest import mock

from apoio import BASH, PYTHON, RAIZ, SEM_SYMLINK, Sandbox, apaga

SKILLS = RAIZ / ".agents" / "skills"
BIN = RAIZ / "sdd" / "bin"
QUEM = "Contadora Exemplo"
QUANDO = "2026-12-21T10:00Z"
TEMAS = {"nbc": "NBC", "rtc": "RTC"}
CASO = {"nbc": "sintetico-extrato", "rtc": "sintetico-icms-2029"}   # 1 achado cada, sem conflito entre fontes (o do Simples passou a ter conflito com o comunicado de 23/12/2026)
GATE = '## Verify Gate\n\n```yaml\nverify_gate:\n  kind: test\n  cmd: "true"\n  pass_when: "exit 0"\n```\n'
GOV = "| **Governança** | N.A. — teste | 2026-12-21 |"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def arvore(raiz: Path) -> dict:
    return {str(f.relative_to(raiz)): sha(f) for f in sorted(raiz.rglob("*")) if f.is_file()}


def entrada(tema: str) -> Path:
    return SKILLS / f"sdd-{tema}-review" / "scripts" / f"{tema}_review.py"


def evals(tema: str) -> Path:
    return SKILLS / f"sdd-{tema}-review" / "evals"


def decidido(texto: str, decisao: str = "aplicar", quem: str = QUEM, quando: str = QUANDO, motivo: str = "—") -> str:
    """O relatório com todo achado pendente decidido do mesmo jeito."""
    return re.sub(r"\*\*Decisão:\*\* pendente · \*\*Quem:\*\* — · \*\*Quando:\*\* — · \*\*Motivo:\*\* —",
                  f"**Decisão:** {decisao} · **Quem:** {quem} · **Quando:** {quando} · **Motivo:** {motivo}", texto)


def sem_tipo(texto: str) -> str:
    """O relatório NBC na forma anterior a esta versão: título de 4 campos."""
    return re.sub(r"(?m)^(### A\d+ · [^·\n]+ · [^·\n]+) · (?:correção|aprimoramento|recomendação) · ", r"\1 · ", texto)


class Base(Sandbox):
    F = "X"

    def motor(self, tema: str, *args, env: dict | None = None) -> tuple:
        rc, out, err = self.roda([PYTHON, "-B", entrada(tema), *args], cwd=self.tmp, env=env)
        return rc, out + err

    def projeto(self, tema: str = "nbc", caso: str | None = None, nome: str = "aluno") -> Path:
        """Projeto do aluno: git, sdd/bin do pacote, o DEFINE do caso, o escopo e a base instalada."""
        p = self.repo(nome)
        shutil.copytree(BIN, p / "sdd" / "bin")
        for d in ("features", "reviews"):
            (p / "sdd" / d).mkdir()
        caso = caso or CASO[tema]
        pasta = evals(tema) / "casos" / caso
        T = TEMAS[tema]
        shutil.copy2(pasta / "DEFINE.md", p / "sdd" / "features" / f"DEFINE_{self.F}.md")
        shutil.copy2(pasta / f"{T}_ESCOPO.md", p / "sdd" / f"{T}_ESCOPO.md")
        rc, out = self.motor(tema, "instalar", p)
        self.assertEqual(rc, 0, out)
        self.p, self.define = p, p / "sdd" / "features" / f"DEFINE_{self.F}.md"
        self.rel = p / "sdd" / "reviews" / f"{T}_REVIEW_{self.F}.md"
        self.original = (evals(tema) / "relatorios" / f"{caso}.md").read_text(encoding="utf-8")
        return p

    def trava(self, nome: str = "trava") -> Path:
        """Projeto mínimo para a conferência das decisões: só sdd/bin, o DEFINE e os relatórios."""
        p = self.repo(nome)
        shutil.copytree(BIN, p / "sdd" / "bin")
        for d in ("features", "reviews"):
            (p / "sdd" / d).mkdir()
        self.p, self.define = p, p / "sdd" / "features" / f"DEFINE_{self.F}.md"
        return p

    def escreve_define(self, *linhas: str, corpo: str = "", gov: str = GOV) -> None:
        self.define.write_text(
            f"# DEFINE: {self.F}\n\n| **Status** | Ready for Design |\n\n{corpo}\n## Technical Context\n\n"
            "| Aspect | Value | Notes |\n|---|---|---|\n" + "".join(l + "\n" for l in (gov, *linhas) if l) + "\n" + GATE,
            encoding="utf-8")

    def relatorio(self, tema: str, texto: str) -> Path:
        r = self.p / "sdd" / "reviews" / f"{TEMAS[tema]}_REVIEW_{self.F}.md"
        r.write_text(texto, encoding="utf-8")
        return r

    def modelo(self, tema: str) -> str:
        return (evals(tema) / "relatorios" / f"{CASO[tema]}.md").read_text(encoding="utf-8")

    def gate(self, *args, env: dict | None = None, define: Path | None = None) -> tuple:
        rc, out, err = self.roda([BASH, "sdd/bin/verify-gate.sh", *args, (define or self.define).relative_to(self.p).as_posix()],
                                 self.p, env)
        return rc, out + err

    def para(self, *trechos: str) -> str:
        """`--checar` e o gate inteiro saem 5, citando os trechos."""
        for args in (("--checar",), ()):
            rc, out = self.gate(*args)
            self.assertEqual(rc, 5, out)
            self.assertIn("RESULTADO: CLARIFICAR", out)
            for t in trechos:
                self.assertIn(t, out)
        return out

    def passa(self) -> str:
        for args in (("--checar",), ()):
            rc, out = self.gate(*args)
            self.assertEqual(rc, 0, out)
        return out

    def seguir(self, fase="define", prox="design") -> tuple:
        (self.p / "sdd" / "config.yaml").write_text("flow:\n  autonomous: true\n", encoding="utf-8")
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-fluxo.sh", "seguir", fase,
                                  self.define.relative_to(self.p).as_posix(), prox], self.p)
        return rc, out + err

    def foto(self, tema: str, *extra, estado: str = "estado.json") -> tuple:
        rc, out = self.motor(tema, "fronteira", "--snapshot", self.p, self.tmp / estado, *extra)
        m = re.search(r"selo: (\w+)", out)
        return rc, out, m.group(1) if m else ""

    def comparar(self, tema: str, selo: str, estado: str = "estado.json") -> tuple:
        return self.motor(tema, "fronteira", "--comparar", self.p, self.tmp / estado, self.rel, "--selo", selo)

    def registrar(self, tema: str, decisao: str, *extra, quem: str = QUEM, quando: str = QUANDO, achado: str = "A1") -> tuple:
        return self.motor(tema, "registrar", self.rel, achado, decisao, "--quem", quem, "--quando", quando, *extra)

    def historico(self) -> list:
        return sorted((self.p / "sdd" / "reviews" / "historico").glob("*.md"))


def linha(tema: str, valor: str, nota: str = "2026-12-21") -> str:
    return f"| **Revisão {TEMAS[tema]}** | {valor} | {nota} |"


# ── AT-001 · o verbo alarme ──────────────────────────────────────────────────────────────────────────────────

class Alarme(Base):
    TERMO = {"nbc": "balancete", "rtc": "cClassTrib"}
    LINHAS = ("Governança", "Segurança", "Desempenho", "Revisão NBC", "Revisão RTC")

    def arquivo(self, texto: str) -> Path:
        f = self.tmp / "DEFINE_A.md"
        f.write_text(texto, encoding="utf-8")
        return f

    def test_at001_sem_termo_sem_alarme_e_nao_grava(self):
        f = self.arquivo("# DEFINE: agenda\n\nMostrar os compromissos do dia.\n")
        antes = arvore(self.tmp)
        for tema in TEMAS:
            rc, out = self.motor(tema, "alarme", f)
            self.assertEqual((rc, out.strip().splitlines()[-1]), (0, "RESULTADO: SEM ALARME"), out)
        self.assertEqual(arvore(self.tmp), antes)

    def test_at001_com_termo_lista_e_termina_em_alarme(self):
        for tema, termo in self.TERMO.items():
            rc, out = self.motor(tema, "alarme", self.arquivo(f"# D\n\nLer o {termo} do mês.\n"))
            self.assertEqual(rc, 0, out)
            self.assertIn(f"→ termo: {termo}", out)
            self.assertEqual(out.strip().splitlines()[-1], "RESULTADO: ALARME — 1 termo(s)")

    def test_at001_as_5_linhas_do_technical_context_nao_contam_e_o_resto_conta(self):
        for tema, termo in self.TERMO.items():
            for nome in self.LINHAS:
                l = f"| **{nome}** | N.A. — não trata de {termo} | x |\n"
                tab = "| Aspect | Value | Notes |\n|---|---|---|\n"
                casos = {
                    "na tabela": (f"# D\n\n## Technical Context\n\n{tab}{l}", "SEM ALARME"),
                    "outra seção": (f"# D\n\n## Constraints\n\n{tab}{l}", "ALARME — 1 termo(s)"),
                    "outra linha": (f"# D\n\n## Technical Context\n\n{tab}| **Local** | {termo} | x |\n{l}", "ALARME — 1 termo(s)"),
                    "em cerca": (f"# D\n\n## Technical Context\n\n```text\n{l}```\n", "ALARME — 1 termo(s)"),
                }
                for caso, (texto, fim) in casos.items():
                    with self.subTest(tema=tema, linha=nome, caso=caso):
                        rc, out = self.motor(tema, "alarme", self.arquivo(texto))
                        self.assertEqual(out.strip().splitlines()[-1], "RESULTADO: " + fim, out)

    def test_at001_arquivo_ausente_ou_ilegivel_sai_64_sem_dizer_sem_alarme(self):
        ruim = self.tmp / "bytes.md"
        ruim.write_bytes(b"\xff\xfe\x00balan\xe7o")
        for alvo in (self.tmp / "nao-existe.md", ruim):
            for tema in TEMAS:
                rc, out = self.motor(tema, "alarme", alvo)
                self.assertEqual(rc, 64, out)
                self.assertNotIn("SEM ALARME", out)

    def test_at001_na_do_conferir_usa_a_mesma_regra(self):
        self.projeto("nbc", "real-emissao-nfse")   # o relatório do caso é N.A.
        texto = "# DEFINE: agenda\n\n## Technical Context\n\n| Aspect | Value | Notes |\n|---|---|---|\n%s\n"
        self.rel.write_text(self.original, encoding="utf-8")
        for l, esperado in ((linha("nbc", "N.A. — sem balancete"), 0), ("| **Local** | balancete | x |", 1)):
            self.define.write_text(texto % l, encoding="utf-8")
            rc, out = self.motor("nbc", "conferir", self.rel, self.define, "--fase", "revisor")
            self.assertEqual("N.A. recusado" in out, bool(esperado), out)

    def test_at001_saida_em_cp1252_e_crlf(self):
        f = self.tmp / "DEFINE_CRLF.md"
        f.write_bytes("# D\r\n\r\n## Technical Context\r\n\r\n| **Governança** | N.A. — balancete, cClassTrib | x |\r\n".encode())
        for tema in TEMAS:
            rc, out = self.motor(tema, "alarme", f, env=dict(self.env, PYTHONIOENCODING="cp1252"))
            self.assertEqual((rc, out.strip().splitlines()[-1]), (0, "RESULTADO: SEM ALARME"), out)

    def test_at001_medida_nos_85_defines_da_investigacao(self):
        nomes = (RAIZ / "tests" / "fixtures" / "f87-defines-medidos.txt").read_text(encoding="utf-8").split()
        self.assertEqual(len(set(nomes)), 85)
        onde = {f.name: f for f in (RAIZ / "sdd").rglob("DEFINE_*.md") if "fixtures" not in f.parts}
        achados = [onde[n] for n in nomes if n in onde]
        if not achados:
            self.skipTest("a pasta não tem os DEFINEs do repositório (pacote montado)")
        self.assertEqual(len(achados), 85, sorted(set(nomes) - set(onde)))
        for tema, teto in (("nbc", 18), ("rtc", 10)):
            n = sum("RESULTADO: ALARME" in self.motor(tema, "alarme", f)[1] for f in achados)
            self.assertLessEqual(n, teto, tema)
            self.assertGreater(n, 0, tema)


# ── AT-002, AT-006 e AT-015 · o texto do passo 14 ────────────────────────────────────────────────────────────

class Passo14(Base):
    def setUp(self):
        super().setUp()
        skill = (SKILLS / "sdd-define" / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r"(?ms)^### 14\. Revisões NBC, RTC e IRPF.*?(?=^## )", skill)
        self.passo = m.group(0) if m else ""
        ref = SKILLS / "sdd-define" / "references" / "revisoes-automaticas.md"
        self.ref = ref.read_text(encoding="utf-8") if ref.is_file() else ""
        self.skill = skill

    def nos_dois(self, *trechos):
        for t in trechos:
            self.assertIn(t, self.passo, "SKILL.md")
            self.assertIn(t, self.ref, "referência")

    def test_at002_passo_14_vem_depois_do_13_e_cabe_em_25_linhas(self):
        self.assertTrue(self.passo)
        self.assertLess(self.skill.index("### 13."), self.skill.index("### 14."))
        self.assertLessEqual(len(self.passo.strip().splitlines()), 25)
        self.assertIn("references/revisoes-automaticas.md", self.passo)

    def test_at002_textos_contratados(self):
        self.nos_dois("RESULTADO: SEM ALARME", "N.A. — sem termo do alarme", "RESULTADO: ALARME", "/sdd-nbc-review",
                      "/sdd-rtc-review")
        for t in ("vai ler o DEFINE inteiro", "até 2 revisores", "interromper", "nenhum revisor", "antes do despacho",
                  "DEFINE já atualizado"):
            self.assertIn(t, self.ref)
        self.assertLess(self.ref.index("## NBC"), self.ref.index("## RTC"))

    def test_at002_a_saida_sem_a_palavra_final_e_falha_nao_sem_alarme(self):
        self.assertRegex(self.ref, r"(?s)sem uma dessas duas\s+linhas.{0,80}falha")

    def test_at002_a_sequencia_do_script_o_alarme_da_rtc_le_o_define_atualizado(self):
        self.projeto("nbc")
        self.assertIn("RESULTADO: SEM ALARME", self.motor("rtc", "alarme", self.define)[1])
        self.rel.write_text(self.original, encoding="utf-8")
        self.assertEqual(self.registrar("nbc", "adiar", "--motivo", "esperar a regra da CBS")[0], 0)
        rc, out = self.motor("nbc", "aplicar", self.rel, self.define)
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: ALARME", self.motor("rtc", "alarme", self.define)[1])

    def test_at006_marcador_e_as_2_saidas(self):
        for tema in TEMAS.values():
            self.assertIn(f"revisão {tema} não rodou", self.ref)
        for t in ("rode só o passo 14 do sdd-define", "dispensada — <motivo>", "<nome>, <data>", "falhou — <motivo>",
                  "tentativa 1 de 2", "tentativa 2 de 2"):
            self.assertIn(t, self.ref)
        self.nos_dois("falhou — <motivo>")

    def test_at015_teto_e_descarte_no_texto(self):
        self.nos_dois("no máximo 2 por revisão")
        for t in ("6 por DEFINE", "não despache um terceiro", "sem apagar", "ESCRITA FORA DO PERMITIDO", "regrave"):
            self.assertIn(t, self.ref)


# ── AT-003, AT-005 e AT-006 · a conferência das decisões ─────────────────────────────────────────────────────

class Trava(Base):
    def setUp(self):
        super().setUp()
        self.trava()

    def test_at003_achado_pendente_para_com_qualquer_linha_e_decidido_passa(self):
        for tema, T in TEMAS.items():
            for valor, nota in ((f"{T}_REVIEW_X.md · 1 aplicado", "2026-12-21"), ("N.A. — não trata", "2026-12-21"),
                                ("dispensada — sem tempo", "Ana Exemplo, 2026-12-21")):
                with self.subTest(tema=tema, valor=valor):
                    self.escreve_define(linha(tema, valor, nota))
                    r = self.relatorio(tema, self.modelo(tema))
                    self.para(f"revisão {T}", "A1", "sem decisão")
                    self.relatorio(tema, decidido(self.modelo(tema)))
                    self.passa()
                    r.unlink()

    def test_at003_decisao_incompleta_cita_o_que_falta(self):
        casos = {
            "sem quem decidiu": dict(quem="—"), "sem data e hora em UTC": dict(quando="2026-12-21"),
            "sem motivo": dict(decisao="recusar"), "sem decisão": dict(decisao="talvez"),
        }
        for tema, T in TEMAS.items():
            self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 1"))
            for falta, kw in casos.items():
                with self.subTest(tema=tema, falta=falta):
                    self.relatorio(tema, decidido(self.modelo(tema), **kw))
                    self.para("A1", falta)
            with self.subTest(tema=tema, falta="adiar sem motivo"):
                self.relatorio(tema, decidido(self.modelo(tema), "adiar"))
                self.para("A1", "sem motivo")

    def test_at003_linha_que_nao_fechou(self):
        for tema, T in TEMAS.items():
            for valor in ("pendente", "falhou — sem relatório", "", "ok", f"{T}_REVIEW_X.md · 0", f"{T}_REVIEW_OUTRA.md · 0"):
                with self.subTest(tema=tema, valor=valor):
                    self.escreve_define(linha(tema, valor))
                    self.para(f"revisão {T}")

    def test_at003_relatorio_fora_da_forma_nao_vale_como_zero_achados(self):
        m = self.modelo("nbc")
        ruins = {
            "vazio": "", "cortado": m[:m.index("## Achados")], "título com hífen": m.replace("### A1 · AT-003 ·", "### A1 - AT-003 -"),
            "seção com outro nome": m.replace("## Achados", "## Achados da revisao"), "achado em ####": m.replace("### A1", "#### A1"),
            "Resultado inválido": m.replace("**Resultado:** REVISADO", "**Resultado:** TALVEZ"),
        }
        self.escreve_define(linha("nbc", "NBC_REVIEW_X.md · 0 aplicados"))
        for nome, texto in ruins.items():
            with self.subTest(nome):
                self.relatorio("nbc", texto)
                self.para("revisão NBC", "fora da forma")
        (self.p / "sdd/reviews/NBC_REVIEW_X.md").write_bytes(b"\xff\xfe\x00")
        self.para("revisão NBC", "não se lê")

    def test_at003_zero_achados_na_forma_e_antigo_decidido_passam(self):
        self.escreve_define(linha("nbc", "NBC_REVIEW_X.md · 0 aplicados"))
        zero = (evals("nbc") / "relatorios" / "real-creditos-cbs.md").read_text(encoding="utf-8")
        for texto in (zero, sem_tipo(decidido(self.modelo("nbc"))), sem_tipo(decidido(self.modelo("nbc"), "adiar"))):
            self.relatorio("nbc", texto)
            self.passa()

    def test_at003_achado_aplicado_que_criou_teste_novo_nao_para(self):
        self.escreve_define(linha("nbc", "NBC_REVIEW_X.md · 1 aplicado"),
                            corpo="## Acceptance Tests\n\n| AT-099 | Event-driven | novo | test |\n\n")
        self.relatorio("nbc", decidido(self.modelo("nbc")))
        self.passa()

    def test_at003_decisao_anterior_nunca_vale_como_vigente(self):
        self.escreve_define(linha("nbc", "NBC_REVIEW_X.md · 1"))
        velha = "- **Decisão anterior:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —\n"
        self.relatorio("nbc", re.sub(r"(?m)^(- \*\*Decisão:\*\*.*\n)", lambda m: m.group(1) + velha, decidido(self.modelo("nbc"))))
        self.passa()

    def test_at003_os_dois_leitores_dao_a_mesma_resposta(self):
        self.projeto("nbc", nome="dois")
        texto = self.define.read_text(encoding="utf-8").replace(
            "## Verify Gate", f"## Technical Context\n\n| A | V | N |\n|---|---|---|\n{GOV}\n" + linha("nbc", "NBC_REVIEW_X.md · 1")
            + "\n\n## Verify Gate").replace("kind:       test", 'kind: test').replace("cmd:        pytest tests/test_extrato.py", "cmd: true")
        self.define.write_text(texto, encoding="utf-8")
        antiga = "\\1- **Decisão anterior:** pendente\n"
        for nome, rel in {
            "pendente": self.original, "aplicar": decidido(self.original), "recusar sem motivo": decidido(self.original, "recusar"),
            "adiar sem motivo": decidido(self.original, "adiar"), "adiar": decidido(self.original, "adiar", motivo="depois"),
            "sem quem": decidido(self.original, quem="—"), "sem hora": decidido(self.original, quando="ontem"),
            "antigo adiado": sem_tipo(decidido(self.original, "adiar")), "antigo sem quem": sem_tipo(decidido(self.original, quem="—")),
            "título com hífen": self.original.replace("### A1 · AT-003 ·", "### A1 - AT-003 -"),
            "com anterior": re.sub(r"(?m)^(- \*\*Decisão:\*\*.*\n)", antiga, decidido(self.original)),
        }.items():
            with self.subTest(nome):
                self.rel.write_text(rel, encoding="utf-8")
                rc_motor, out = self.motor("nbc", "conferir", self.rel, self.define)
                rc_trava, out2 = self.gate("--checar")
                self.assertEqual(rc_motor == 0, rc_trava == 0, out + out2)

    def test_at003_linha_dentro_de_cerca_nao_conta(self):
        self.escreve_define(corpo="```text\n## Technical Context\n" + linha("nbc", "pendente") + "\n```\n")
        self.passa()

    def test_at005_sem_as_linhas_so_avisa_e_cita_o_pendente(self):
        self.escreve_define()
        out = self.passa()
        for t in ("revisão NBC", "revisão RTC", "/sdd-nbc-review", "/sdd-rtc-review", "dispensada — <motivo>"):
            self.assertIn(t, out)
        self.relatorio("nbc", self.modelo("nbc"))
        out = self.passa()
        self.assertRegex(out, r"NBC_REVIEW_X\.md.*A1")

    def test_at005_revisao_pedida_a_mao_grava_a_linha_antes_do_despacho(self):
        for tema, T in TEMAS.items():
            t = (SKILLS / f"sdd-{tema}-review" / "references" / "procedimento.md").read_text(encoding="utf-8")
            passo4 = t[t.index("## Passo 4"):t.index("## Passo 5")]
            self.assertIn(f"| **Revisão {T}** | pendente", passo4)
            self.assertIn(f"| **Revisão {T}** | {T}_REVIEW_<F>.md ·", t)

    def test_at006_dispensa_exige_motivo_nome_e_data(self):
        ruins = {
            "motivo": [("dispensada", "Ana, 2026-12-21"), ("dispensada — ", "Ana, 2026-12-21"), ("dispensada — <motivo>", "Ana, 2026-12-21")],
            "nome": [("dispensada — sem tempo", "2026-12-21"), ("dispensada — sem tempo", "<nome>, 2026-12-21")],
            "data": [("dispensada — sem tempo", "Ana"), ("dispensada — sem tempo", "Ana, 2026-13-45"), ("dispensada — sem tempo", "Ana, <data>")],
        }
        for tema in TEMAS:
            for campo, casos in ruins.items():
                for valor, nota in casos:
                    with self.subTest(tema=tema, valor=valor, nota=nota):
                        self.escreve_define(linha(tema, valor, nota))
                        self.para("dispensa sem " + campo)
            for nota in ("Ana Exemplo, 2026-12-21", "Ana Exemplo, 21/12/2026"):
                self.escreve_define(linha(tema, "dispensada — sem tempo", nota))
                self.passa()

    def test_at006_marcador_da_revisao_para_com_as_2_saidas(self):
        marca = "- [NEEDS CLARIFICATION: revisão %s não rodou — tentativa 1 de 2; rode só o passo 14]\n"
        for tema, T in TEMAS.items():
            self.escreve_define(linha(tema, "pendente"), corpo="## Clarifications\n\n" + marca % T + "\n")
            self.para("passo 14", "dispensada — <motivo>")

    def test_at003_cp1252_e_crlf(self):
        self.escreve_define(linha("nbc", "NBC_REVIEW_X.md · 1"))
        r = self.relatorio("nbc", "")
        env = dict(self.env, PYTHONIOENCODING="cp1252")
        self.define.write_bytes(self.define.read_bytes().replace(b"\n", b"\r\n"))
        for texto, esperado in ((self.modelo("nbc"), 5), (decidido(self.modelo("nbc")), 0)):
            r.write_bytes(texto.replace("\n", "\r\n").encode("utf-8"))
            rc, out, err = self.roda([PYTHON, "-B", BIN / "revisoes-define.py", self.define, "--raiz", self.p], self.p, env)
            self.assertEqual(rc, esperado, out + err)
            self.assertNotIn("Traceback", out + err)


# ── AT-004 · todos os caminhos até o Design e o build ────────────────────────────────────────────────────────

class Caminhos(Base):
    def setUp(self):
        super().setUp()
        self.trava()
        self.escreve_define(linha("rtc", "RTC_REVIEW_X.md · 1"))
        self.relatorio("rtc", self.modelo("rtc"))

    def test_at004_seguir_para_e_depois_de_decidido_segue(self):
        for fase, prox in (("define", "design"), ("define", "ux-review")):
            rc, out = self.seguir(fase, prox)
            self.assertEqual(rc, 1, out)
            self.assertRegex(out, r"PARAR: .*revisão RTC.*A1")
        self.relatorio("rtc", decidido(self.modelo("rtc")))
        rc, out = self.seguir()
        self.assertEqual(rc, 0, out)

    def test_at004_drive_para_com_o_motivo(self):
        (self.p / "sdd/features/DESIGN_X.md").write_text("# DESIGN\n\n| **Status** | Ready for Build |\n\n## File Manifest\n\n"
                                                         "| # | File | Action |\n|---|---|---|\n| 1 | `a.py` | Create |\n", encoding="utf-8")
        subprocess.run(["git", "checkout", "-q", "-b", "frente"], cwd=self.p, env=self.env, check=True)
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-drive.sh", "iniciar", "sdd/features/DEFINE_X.md"], self.p)
        self.assertNotEqual(rc, 0, out + err)
        self.assertRegex(out + err, r"revisão RTC.*A1")

    def test_at004_drive_recusa_o_verify_gate_anterior(self):
        g = self.p / "sdd/bin/verify-gate.sh"
        g.write_text(g.read_text(encoding="utf-8").replace("revisoes-define", "outra-coisa"), encoding="utf-8")
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-drive.sh", "iniciar", "sdd/features/DEFINE_X.md"], self.p)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("versão anterior", out + err)

    def test_at004_sem_o_script_ou_sem_python_para_so_com_a_linha(self):
        (self.p / "sdd/bin/revisoes-define.py").unlink()
        self.para("sdd/bin")
        rc, out = self.seguir()
        self.assertEqual(rc, 1, out)
        self.assertIn("atualize sdd/bin/", out)
        self.escreve_define()
        self.passa()
        self.assertEqual(self.seguir()[0], 0)

    def test_at004_python_que_nao_roda_para_so_com_a_linha(self):
        falsos = self.tmp / "python-que-nao-roda"   # como o atalho da Microsoft Store: existe e sai com erro
        falsos.mkdir()
        for nome in ("python3", "python", "py"):
            (falsos / nome).write_bytes(b"#!/bin/sh\nexit 9\n")
            (falsos / nome).chmod(0o755)
        env = {k: v for k, v in self.env.items() if not k.startswith("SDD_PYTHON")}
        env["PATH"] = str(falsos) + os.pathsep + env["PATH"]
        rc, out = self.gate("--checar", env=env)
        self.assertEqual(rc, 5, out)
        self.assertIn("Python", out)
        self.escreve_define()
        rc, out = self.gate("--checar", env=env)
        self.assertEqual(rc, 0, out)

    def test_at004_as_duas_skills_conferem_no_1o_passo(self):
        for skill, passo_2 in (("sdd-design", "### 2"), ("sdd-ux-review", "2. **Jornada.**")):
            t = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
            i = t.index("verify-gate.sh --checar")
            self.assertLess(i, t.index(passo_2), skill)
            trecho = t[i:i + 2600]
            for frase in ("antes de escrever", "revisoes-define", "GOVERNANÇA NÃO REVISADA", "NBC_REVIEW_", "RTC_REVIEW_"):
                self.assertIn(frase, trecho, skill)
        web = (SKILLS / "sdd-design" / "web" / "MODO_WEB.md").read_text(encoding="utf-8")
        for frase in ("Revisão NBC", "Revisão RTC", "sem decisão"):
            self.assertIn(frase, web)

    def test_at004_so_a_falta_da_governanca_da_a_mensagem_que_o_design_reconhece(self):
        self.escreve_define(linha("rtc", "RTC_REVIEW_X.md · 1"), gov="")
        self.para("revisão RTC")   # com a revisão aberta, a parada é a da revisão, não a da governança
        self.relatorio("rtc", decidido(self.modelo("rtc")))
        rc, out = self.gate("--checar")
        self.assertEqual(rc, 5, out)
        self.assertIn("GOVERNANÇA NÃO REVISADA", out)


# ── AT-007 a AT-009 · os 3 tipos na NBC ──────────────────────────────────────────────────────────────────────

class TiposNbc(Base):
    def conferir(self, texto: str, fase: str = "revisor") -> tuple:
        self.rel.write_text(texto, encoding="utf-8")
        return self.motor("nbc", "conferir", self.rel, self.define, "--fase", fase)

    def reprova(self, texto: str, *trechos: str, fase: str = "revisor") -> None:
        rc, out = self.conferir(texto, fase)
        self.assertEqual(rc, 1, out)
        for t in trechos:
            self.assertIn(t, out)

    def test_at007_tipo_sai_do_veredito(self):
        self.projeto("nbc")
        self.assertEqual(self.conferir(self.original)[0], 0)
        self.reprova(sem_tipo(self.original), "A1", "tipo")
        self.reprova(self.original.replace("· correção ·", "· aprimoramento ·"), "A1", "tipo 'aprimoramento'")
        self.reprova(self.original.replace("· correção ·", "· recomendação ·"), "A1", "tipo 'recomendação'")

    def recomendacao(self, motivo: str, status: str = "vigente", conflito: str = "[]", premissa: str = "A receita segue a nota.") -> str:
        """O caso com o AT-003 de acordo e uma recomendação sobre a mesma regra, com o status e o conflito pedidos."""
        regra = next((self.p / "sdd/kb").rglob("TG1002-23-7-NOTA-FISCAL.md"))
        t = re.sub(r"(?m)^status:.*$", f"status: {status}", regra.read_text(encoding="utf-8"))
        t = re.sub(r"(?m)^conflito_com:.*$", f"conflito_com: {conflito}", t)
        regra.write_text(t, encoding="utf-8")
        r = self.original.replace("AT-003 · divergente · correção", "AT-003 · de acordo · recomendação").replace(
            "| AT-003 | divergente |", "| AT-003 | de acordo |")
        return re.sub(r"(?m)^(- \*\*Decisão:\*\*)", f"- **Motivo da recomendação:** {motivo}\n- **Premissa sugerida:** {premissa}\n\\1", r)

    def test_at007_recomendacao_so_pelos_2_motivos_e_sustentada(self):
        self.projeto("nbc")
        for motivo, kw in (("premissa ou data não confirmada", dict(status="premissa")), ("conflito entre fontes", dict(conflito="[CPC47]"))):
            rc, out = self.conferir(self.recomendacao(motivo, **kw))
            self.assertEqual(rc, 0, out)
        self.reprova(self.recomendacao("premissa ou data não confirmada"), "não é sustentado")
        self.reprova(self.recomendacao("conflito entre fontes"), "não é sustentado")
        for motivo in ("regra que muda no período", "porque sim", "—"):
            self.reprova(self.recomendacao(motivo, status="premissa"), "A1", "Motivo da recomendação")

    def test_at008_registrar_e_aplicar_na_nbc(self):
        self.projeto("nbc")
        self.rel.write_text(self.recomendacao("premissa ou data não confirmada", status="premissa"), encoding="utf-8")
        rc, out = self.registrar("nbc", "aplicar")
        self.assertEqual(rc, 0, out)
        t = self.rel.read_text(encoding="utf-8")
        self.assertIn(f"- **Decisão:** aplicar · **Quem:** {QUEM} · **Quando:** {QUANDO} · **Motivo:** —\n", t)
        self.assertNotIn("Leitura escolhida", t)
        rc, out = self.motor("nbc", "aplicar", self.rel, self.define)
        self.assertEqual(rc, 0, out)
        d = self.define.read_text(encoding="utf-8")
        l = next(x for x in d.splitlines() if x.startswith("- Premissa"))
        self.assertTrue(l.startswith("- Premissa contábil (A1 · AT-003): A receita segue a nota. — regra TG1002-23-7-NOTA-FISCAL"), l)
        self.assertTrue(l.endswith("sdd/reviews/NBC_REVIEW_X.md"), l)
        self.assertNotIn("data-base", l)

    def test_at008_adiado_vira_pendencia_e_rodar_de_novo_nao_duplica(self):
        self.projeto("nbc")
        self.rel.write_text(self.original, encoding="utf-8")
        self.assertEqual(self.registrar("nbc", "adiar", "--motivo", "falta o contrato")[0], 0)
        for _ in range(2):
            self.assertEqual(self.motor("nbc", "aplicar", self.rel, self.define)[0], 0)
        d = self.define.read_text(encoding="utf-8")
        self.assertEqual(d.count("- Pendência adiada (A1 · AT-003)"), 1)
        self.assertRegex(d, r"motivo: falta o contrato · sdd/reviews/NBC_REVIEW_X\.md")

    def test_at008_sem_motivo_nao_muda_nenhum_arquivo(self):
        for tema in TEMAS:
            self.projeto(tema, nome="sm-" + tema)
            self.rel.write_text(self.original, encoding="utf-8")
            for decisao in ("recusar", "adiar"):
                antes = arvore(self.p)
                rc, out = self.registrar(tema, decisao)
                self.assertEqual(rc, 1, out)
                self.assertEqual(arvore(self.p), antes)
            self.assertEqual(self.registrar(tema, "aplicar")[0], 0)
            antes = arvore(self.p)
            for decisao, quem in (("aplicar", "Outra Pessoa"), ("recusar", QUEM)):   # trocar o que já está gravado
                rc, out = self.registrar(tema, decisao, quem=quem)
                self.assertEqual(rc, 1, out)
                self.assertIn("--motivo", out)
                self.assertEqual(arvore(self.p), antes)

    def test_at009_relatorio_antigo_vale_na_fase_final_e_misturado_nao(self):
        self.projeto("nbc", "sintetico-provisoes")
        antigo = sem_tipo(decidido(self.original, "adiar"))
        rc, out = self.conferir(antigo, "final")
        self.assertEqual(rc, 0, out)
        misturado = antigo.replace("### A1 · AT-002 · divergente · ", "### A1 · AT-002 · divergente · correção · ")
        self.reprova(misturado, "sem tipo", fase="final")
        self.reprova(decidido(self.original, "adiar"), "adiamento sem motivo", fase="final")

    def test_at009_gabaritos_com_o_total_e_os_23_tipos(self):
        for tema, total in (("nbc", 10), ("rtc", 14)):
            rc, out = self.motor(tema, "gabarito", evals(tema))
            self.assertEqual(rc, 0, out)
            self.assertIn(f"GABARITO APROVADO — {total} de {total} casos", out)
        titulos = [l for f in (evals("nbc") / "relatorios").glob("*.md") for l in f.read_text(encoding="utf-8").splitlines()
                   if l.startswith("### A")]
        self.assertEqual(len(titulos), 23)
        for l in titulos:
            self.assertRegex(l, r"· (divergente · correção|incompleto · aprimoramento|de acordo · recomendação) · ")


# ── AT-010 e AT-011 · link e gravação dentro do projeto ──────────────────────────────────────────────────────

class LinkERaiz(Base):
    @unittest.skipIf(*SEM_SYMLINK)
    def test_at010_link_so_do_arquivo_acha_o_motor_de_verdade(self):
        for tema in TEMAS:
            copia = self.tmp / f"skill-{tema}"
            shutil.copytree(SKILLS / f"sdd-{tema}-review", copia)
            pasta = self.tmp / f"atalho-{tema}"
            pasta.mkdir()
            link = pasta / "revisa.py"
            link.symlink_to(copia / "scripts" / f"{tema}_review.py")
            (pasta / "motor_revisao.py").write_text("print('MOTOR FALSO')\n", encoding="utf-8")   # ao lado do link: nunca usado
            f = self.tmp / "D.md"
            f.write_text("# agenda\n", encoding="utf-8")
            rc, out, err = self.roda([PYTHON, "-B", link, "alarme", f], self.tmp)
            self.assertEqual(rc, 0, out + err)
            self.assertNotIn("FALSO", out)
            m = copia / "scripts" / "motor_revisao.py"
            m.write_text(m.read_text(encoding="utf-8") + "# mudou\n", encoding="utf-8")
            for env in (self.env, dict(self.env, PYTHONIOENCODING="cp1252")):
                rc, out, err = self.roda([PYTHON, "-B", link, "alarme", f], self.tmp, env)
                self.assertEqual(rc, 1, out + err)
                self.assertIn("RESULTADO: MOTOR ALTERADO", out)
                self.assertNotIn("Traceback", err)

    def recusa(self, tema: str, *args) -> None:
        antes = arvore(self.tmp)
        rc, out = self.motor(tema, *args)
        self.assertEqual(rc, 1, out)
        self.assertIn("fora da raiz do projeto", out)
        self.assertEqual(arvore(self.tmp), antes)

    def test_at011_fora_da_raiz_nao_grava(self):
        for tema in TEMAS:
            self.projeto(tema, nome="r-" + tema)
            fora = self.tmp / f"fora-{tema}"
            fora.mkdir()
            rel, define = fora / self.rel.name, fora / self.define.name
            rel.write_text(self.original, encoding="utf-8")
            shutil.copy2(self.define, define)
            self.recusa(tema, "registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO, "--raiz", self.p)
            self.rel.write_text(decidido(self.original), encoding="utf-8")
            self.recusa(tema, "aplicar", self.rel, define)
            self.recusa(tema, "aplicar", rel, self.define, "--raiz", self.p)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at011_link_para_outro_projeto_sem_raiz_nao_grava(self):
        self.projeto("nbc", nome="outro")
        alvo = self.rel
        alvo.write_text(self.original, encoding="utf-8")
        self.projeto("nbc", nome="meu")
        self.rel.symlink_to(alvo)
        self.recusa("nbc", "registrar", self.rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO)


# ── AT-012 · starter, modo web e guia ────────────────────────────────────────────────────────────────────────

class Starter(Base):
    def test_at012_gera_23_skills_e_a_rtc_roda_sem_sdd_bin(self):
        aberto = self.repo("open")   # o gerador lê uma tag: a árvore de trabalho vira uma num repositório de teste
        for rel in (".agents/skills", "sdd/templates", "scripts/starter"):
            shutil.copytree(RAIZ / rel, aberto / rel, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        shutil.copy2(RAIZ / "scripts/gerar-starter.py", aberto / "scripts/gerar-starter.py")
        self.commit(aberto, "open")
        self.git(aberto, "tag", "v9.9.9")
        import test_gerar_starter
        saida = test_gerar_starter.Base.replica(self, "starter")
        rc, out, err = self.roda([PYTHON, "-B", "scripts/gerar-starter.py", "--tag", "v9.9.9", saida], aberto)
        self.assertEqual(rc, 0, out + err)
        skills = sorted(p.parent.name for p in saida.rglob("SKILL.md"))
        self.assertEqual(len(set(skills)), 23, skills)
        self.assertIn("sdd-rtc-review", skills)
        script = next(p for p in saida.rglob("rtc_review.py"))
        self.projeto("rtc", nome="st")
        shutil.rmtree(self.p / "sdd" / "bin")
        shutil.rmtree(self.p / "sdd" / "kb")
        self.rel.write_text(self.original, encoding="utf-8")
        for args in (("instalar", self.p), ("funil", self.p),
                     ("conferir", self.rel, self.define, "--fase", "revisor", "--hoje", "2026-12-21")):
            rc, out, err = self.roda([PYTHON, "-B", script, *args], self.tmp)
            self.assertEqual(rc, 0, out + err)

    def test_at012_modo_web_recomenda_e_nao_diz_que_rodou(self):
        t = (SKILLS / "sdd-define" / "web" / "MODO_WEB.md").read_text(encoding="utf-8")
        for f in ("sdd-nbc-review", "sdd-rtc-review", "antes do Design", "não rodei"):
            self.assertIn(f, t)

    def test_at012_contagem_e_mapa(self):
        raiz = RAIZ / "scripts" / "starter" / "raiz"
        for f in (raiz / "README.md", raiz / "docs/quickstart.md", raiz / "docs/quickstart.pt-BR.md", RAIZ / "scripts/starter/lista.txt"):
            t = f.read_text(encoding="utf-8")
            self.assertIn("23", t, f.name)
            self.assertNotRegex(t, r"\b22 skills|\ball 22\b|\b22 pastas", f.name)
        self.assertIn("sdd-rtc-review", (raiz / "README.md").read_text(encoding="utf-8"))
        guia = (RAIZ / "docs" / "pt-BR" / "guia-do-aluno.md").read_text(encoding="utf-8")
        n = len([p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()])
        self.assertIn(f"{n} skills", guia)
        for f in ("sdd-nbc-review", "sdd-rtc-review"):
            self.assertIn(f, guia)


# ── AT-013 · a divisão da suíte ──────────────────────────────────────────────────────────────────────────────

class Divisao(Base):
    def test_at013_classe_lenta_em_partes_de_ate_4_e_cada_teste_uma_vez(self):
        spec = importlib.util.spec_from_file_location("testes_por_modulo", RAIZ / "scripts" / "testes-por-modulo.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        with mock.patch.object(unittest.defaultTestLoader, "testNamePatterns", None):   # o -k de quem roda não encolhe a lista
            us = m.unidades(RAIZ / "tests")
        lentas = [(u, a, k) for u, a, k in us if u.startswith("test_sdd_open.Projeto") and u.split("[")[0] == "test_sdd_open.Projeto"]
        self.assertTrue(lentas)
        self.assertLessEqual(max(k for _, _, k in lentas), 4)
        self.assertEqual(sum(k for _, _, k in lentas), 28)
        fatias = m.fatiar([(u, k) for u, _, k in us], 16)
        nomes = [u for f in fatias for u in f]
        self.assertEqual(sorted(nomes), sorted(u for u, _, _ in us))
        # a lista do unittest, não a do próprio script
        alvos = {u: a for u, a, _ in us}
        carregador = unittest.TestLoader()
        rodados = [t.id() for u in nomes for a in alvos[u] for t in m._folhas(carregador.loadTestsFromName(a))]
        todos = {t.id() for t in m._folhas(unittest.TestLoader().discover(str(RAIZ / "tests"), "test_*.py"))}
        self.assertEqual(len(rodados), len(set(rodados)))
        self.assertEqual(set(rodados), todos)


# ── AT-014 · a decisão anterior continua legível ─────────────────────────────────────────────────────────────

class Historico(Base):
    def decidir_e_revisar_de_novo(self, tema: str, *extra) -> str:
        self.projeto(tema, nome="h-" + tema)
        self.rel.write_text(decidido(self.original, "recusar", motivo="motivo da Ana"), encoding="utf-8")
        self.decidido = self.rel.read_bytes()
        rc, out, selo = self.foto(tema, *(e() if callable(e) else e for e in extra))
        self.assertEqual(rc, 0, out)
        return selo

    def test_at014_revisar_de_novo_guarda_e_cita_a_anterior(self):
        for tema in TEMAS:
            for nome, extra in (("com o relatório", (lambda: self.rel,)), ("sem o relatório", ())):
                with self.subTest(tema=tema, foto=nome):
                    selo = self.decidir_e_revisar_de_novo(tema, *extra)
                    copias = self.historico()   # guardada antes de o revisor começar
                    self.assertEqual([c.read_bytes() for c in copias], [self.decidido])
                    self.assertRegex(copias[0].name, rf"^{TEMAS[tema]}_REVIEW_X--\d{{8}}T\d{{6}}Z-[0-9a-f]{{8}}\.md$")
                    self.rel.write_text(self.original, encoding="utf-8")
                    rc, out = self.comparar(tema, selo)
                    self.assertEqual(rc, 0, out)
                    novo = self.rel.read_text(encoding="utf-8")
                    citado = re.search(r"(?m)^\*\*Revisão anterior:\*\* (\S+)$", novo).group(1)
                    self.assertIn("motivo da Ana", (self.p / citado).read_text(encoding="utf-8"))
                    hoje = ("--hoje", "2026-12-21") if tema == "rtc" else ()
                    self.assertEqual(self.motor(tema, "conferir", self.rel, self.define, "--fase", "revisor", *hoje)[0], 0)
                    self.rel.write_text(decidido(novo), encoding="utf-8")
                    rc, out = self.motor(tema, "conferir", self.rel, self.define)
                    self.assertEqual(rc, 0, out)
                    for ruim in (re.sub(r"(?m)^\*\*Revisão anterior:.*\n", "", decidido(novo)),
                                 decidido(novo).replace(citado, "sdd/reviews/historico/nao-existe.md")):
                        self.rel.write_text(ruim, encoding="utf-8")
                        rc, out = self.motor(tema, "conferir", self.rel, self.define)
                        self.assertEqual(rc, 1, out)
                        self.assertIn("Revisão anterior", out)
                    apaga(self.p)

    def test_at014_foto_repetida_nao_duplica_e_pendente_nao_guarda(self):
        self.decidir_e_revisar_de_novo("nbc")
        self.foto("nbc")
        self.assertEqual(len(self.historico()), 1)
        shutil.rmtree(self.p / "sdd/reviews/historico")
        self.rel.write_text(self.original, encoding="utf-8")
        self.foto("nbc", self.rel)
        self.assertEqual(self.historico(), [])

    def test_at014_revisor_que_nao_gravou_deixa_a_decisao_valendo(self):
        selo = self.decidir_e_revisar_de_novo("nbc")
        self.assertIn("NADA MUDOU", self.comparar("nbc", selo)[1])
        self.assertEqual(self.rel.read_bytes(), self.decidido)
        rc, out = self.motor("nbc", "conferir", self.rel, self.define)
        self.assertEqual(rc, 0, out)

    def test_at014_sem_poder_guardar_recusa_sem_mudar_nada(self):
        self.projeto("nbc")
        self.rel.write_text(decidido(self.original), encoding="utf-8")
        (self.p / "sdd/reviews/historico").write_text("um arquivo no lugar da pasta\n", encoding="utf-8")
        antes = arvore(self.p)
        rc, out, _ = self.foto("nbc", self.rel)
        self.assertEqual(rc, 1, out)
        self.assertIn("DECISÃO ANTERIOR NÃO GUARDADA", out)
        self.assertEqual(arvore(self.p), antes)
        self.assertFalse((self.tmp / "estado.json").exists())

    def test_at014_troca_no_registrar_deixa_as_anteriores(self):
        for tema in TEMAS:
            self.projeto(tema, nome="t-" + tema)
            self.rel.write_text(self.original, encoding="utf-8")
            self.assertEqual(self.registrar(tema, "recusar", "--motivo", "motivo 1")[0], 0)
            antes = sha(self.rel)
            for quando in (QUANDO, "2026-12-22T08:00Z"):   # repetir igual, ou só com outra hora
                rc, out = self.registrar(tema, "recusar", "--motivo", "motivo 1", quando=quando)
                self.assertEqual((rc, sha(self.rel)), (0, antes), out)
            for i, (d, quem) in enumerate((("recusar", "Bruno"), ("aplicar", "Bruno"), ("adiar", "Carla")), 2):
                rc, out = self.registrar(tema, d, "--motivo", f"motivo {i}", quem=quem)
                self.assertEqual(rc, 0, out)
            t = self.rel.read_text(encoding="utf-8")
            velhas = [l for l in t.splitlines() if l.startswith("- **Decisão anterior:**")]
            self.assertEqual([re.search(r"motivo \d", l).group(0) for l in velhas], ["motivo 3", "motivo 2", "motivo 1"])
            self.assertIn(f"**Quem:** {QUEM} · **Quando:** {QUANDO}", velhas[-1])
            self.assertEqual(t.count("- **Decisão:**"), 1)
            self.assertEqual(self.motor(tema, "conferir", self.rel, self.define)[0], 0)


# ── AT-015 · escrita fora do relatório ───────────────────────────────────────────────────────────────────────

class Descarte(Base):
    def test_at015_escrita_fora_lista_nao_apaga_e_o_gate_continua_parado(self):
        self.projeto("nbc")
        marca = "- [NEEDS CLARIFICATION: revisão NBC não rodou — tentativa 1 de 2; rode só o passo 14]\n"
        texto = self.define.read_text(encoding="utf-8")
        l = linha("nbc", "pendente")
        tab = f"## Clarifications\n\n{marca}\n## Technical Context\n\n| A | V | N |\n|---|---|---|\n{GOV}\n{l}\n\n"
        self.define.write_text(texto.replace("## Verify Gate", tab + "## Verify Gate"), encoding="utf-8")
        rc, out, selo = self.foto("nbc", self.rel)
        self.assertEqual(rc, 0, out)
        # o revisor grava o relatório, um arquivo a mais, e apaga a linha e o marcador do DEFINE
        self.rel.write_text(self.original, encoding="utf-8")
        intruso = self.p / "sdd" / "nota.md"
        intruso.write_text("nota\n", encoding="utf-8")
        self.define.write_text(self.define.read_text(encoding="utf-8").replace(marca, "").replace(l + "\n", ""), encoding="utf-8")
        rc, out = self.comparar("nbc", selo)
        self.assertEqual(rc, 1, out)
        self.assertIn("ESCRITA FORA DO PERMITIDO — 2 arquivo(s)", out)
        self.assertIn("criado: sdd/nota.md", out)
        self.assertIn("alterado: sdd/features/DEFINE_X.md", out)
        self.assertTrue(intruso.exists())
        # o que o passo 14 manda: regravar a linha como falhou
        self.define.write_text(self.define.read_text(encoding="utf-8").replace(
            GOV + "\n", GOV + "\n" + linha("nbc", "falhou — escrita fora do relatório") + "\n"), encoding="utf-8")
        rc, out = self.gate("--checar")
        self.assertEqual(rc, 5, out)
        # com o relatório descartado no disco, nem a dispensa libera
        self.define.write_text(self.define.read_text(encoding="utf-8").replace(
            linha("nbc", "falhou — escrita fora do relatório"), linha("nbc", "dispensada — sem tempo", "Ana, 2026-12-21")), encoding="utf-8")
        self.assertEqual(self.gate("--checar")[0], 5)
        self.rel.unlink()
        self.assertEqual(self.gate("--checar")[0], 0)


# ── revisão externa, rodada 1 (R1 a R6 e N1) ────────────────────────────────────────────────────────────────

def motor_em_processo(tema: str):
    """O motor carregado aqui dentro, já com o tema da skill: para simular falha no meio de uma gravação."""
    import json
    spec = importlib.util.spec_from_file_location(f"motor_{tema}", RAIZ / "scripts" / "motor_revisao.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    pasta = SKILLS / f"sdd-{tema}-review"
    m.configurar(json.loads((pasta / "scripts" / "tema.json").read_text(encoding="utf-8")), str(pasta), str(entrada(tema)))
    return m


def cercado(texto: str, trecho: str) -> str:
    """O trecho do relatório posto dentro de um bloco de código (exemplo, não relatório)."""
    return texto.replace(trecho, "```text\n" + trecho + "\n```")


class RevisaoExterna1(Base):
    def test_r2_resultado_so_dentro_de_cerca_nao_vale(self):
        self.trava()
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 1 aplicado"))
                m = decidido(self.modelo(tema))
                self.relatorio(tema, cercado(m, "**Resultado:** REVISADO"))
                self.para(f"revisão {T}")
                self.relatorio(tema, m + "\n```text\n**Resultado:** TALVEZ\n```\n")   # exemplo depois não atrapalha
                self.passa()
                (self.p / "sdd" / "reviews" / f"{T}_REVIEW_X.md").unlink()

    def test_n1_conferir_nao_le_relatorio_de_dentro_de_cerca(self):
        for tema in TEMAS:
            with self.subTest(tema=tema):
                self.projeto(tema, nome="n1-" + tema)
                m = decidido(self.original)
                self.rel.write_text(m, encoding="utf-8")
                self.assertEqual(self.motor(tema, "conferir", self.rel, self.define)[0], 0)
                corpo = m[m.index("**Resultado:**"):]
                self.rel.write_text(m.replace(corpo, "```markdown\n" + corpo + "\n```\n"), encoding="utf-8")
                rc, out = self.motor(tema, "conferir", self.rel, self.define)
                self.assertNotEqual(rc, 0, out)
                apaga(self.p)

    def test_r4_alarme_so_ignora_as_linhas_conhecidas(self):
        for tema, termo in Alarme.TERMO.items():
            for nome, fim in (("Revisão API", "ALARME — 1 termo(s)"), ("Revisão NBC", "SEM ALARME"), ("Revisão RTC", "SEM ALARME")):
                with self.subTest(tema=tema, linha=nome):
                    f = self.tmp / "DEFINE_R4.md"
                    f.write_text(f"# D\n\n## Technical Context\n\n| A | V | N |\n|---|---|---|\n| **{nome}** | {termo} | x |\n",
                                 encoding="utf-8")
                    rc, out = self.motor(tema, "alarme", f)
                    self.assertEqual(out.strip().splitlines()[-1], "RESULTADO: " + fim, out)

    def test_r5_cita_a_copia_da_decisao_mesmo_com_outra_mais_nova(self):
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                self.projeto(tema, nome="r5-" + tema)
                # uma cópia antiga do mesmo relatório cujo nome ordena depois (como no empate de horário, com sha maior)
                intrusa = self.p / "sdd/reviews/historico" / f"{T}_REVIEW_X--99991231T235959Z-ffffffff.md"
                intrusa.parent.mkdir(parents=True)
                intrusa.write_text(decidido(self.original, "recusar", motivo="motivo de outra"), encoding="utf-8")
                self.rel.write_text(decidido(self.original, "recusar", motivo="motivo da Ana"), encoding="utf-8")
                rc, out, selo = self.foto(tema, self.rel)
                self.assertEqual(rc, 0, out)
                self.rel.write_text(self.original, encoding="utf-8")
                rc, out = self.comparar(tema, selo)
                self.assertEqual(rc, 0, out)
                citado = re.search(r"(?m)^\*\*Revisão anterior:\*\* (\S+)$", self.rel.read_text(encoding="utf-8")).group(1)
                self.assertIn("motivo da Ana", (self.p / citado).read_text(encoding="utf-8"))
                apaga(self.p)

    def test_r6_falha_na_segunda_copia_apaga_a_primeira(self):
        m = motor_em_processo("nbc")
        self.trava()
        for nome in ("NBC_REVIEW_A.md", "NBC_REVIEW_B.md"):
            (self.p / "sdd" / "reviews" / nome).write_text(decidido(self.modelo("nbc")).replace("X", nome[11]), encoding="utf-8")
        real, chamadas = m.gravar, []

        def gravar(caminho, texto):
            chamadas.append(caminho)
            if len(chamadas) == 2:
                raise OSError("disco cheio")
            real(caminho, texto)

        with mock.patch.object(m, "gravar", gravar):
            with self.assertRaises(OSError):
                m.guardar_decididos(str(self.p))
        self.assertEqual(len(chamadas), 2)
        self.assertEqual(self.historico(), [])
        self.assertEqual(len(m.guardar_decididos(str(self.p))), 2)   # sem a falha, guarda as duas

    def test_r1_e_r3_os_textos(self):
        for f in (SKILLS / "sdd-design" / "SKILL.md", SKILLS / "sdd-ux-review" / "SKILL.md", SKILLS / "sdd-design" / "web" / "MODO_WEB.md"):
            with self.subTest(arquivo=f.parent.name + "/" + f.name):
                t = re.sub(r"\s+", " ", f.read_text(encoding="utf-8"))
                self.assertIn("fora de bloco de código", t)
                self.assertRegex(t, r"ou que falta em `sdd/reviews/`|relatório que você não recebeu")
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                t = re.sub(r"\s+", " ", (SKILLS / f"sdd-{tema}-review" / "references" / "procedimento.md").read_text(encoding="utf-8"))
                self.assertIn(f"atualize a linha `Revisão {T}` do DEFINE", t)
                self.assertIn(f"{T}_REVIEW_<F>.md · 0 aplicados · 0 recusados · 0 adiados", t)


class RevisaoExterna2(Base):
    def test_r1_titulo_de_achado_em_dois_cerquilhas_nao_vale_como_zero_achados(self):
        self.trava()
        for tema, T in TEMAS.items():
            for marca in ("##", "#"):
                with self.subTest(tema=tema, marca=marca):
                    self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 0"))
                    m = self.modelo(tema)
                    self.relatorio(tema, m.replace("### A1 ", marca + " A1 "))
                    self.para(f"revisão {T}", "título de achado fora da forma")
        for tema in TEMAS:
            with self.subTest(tema=tema, verbo="conferir"):
                self.projeto(tema, nome="r1-" + tema)
                self.rel.write_text(decidido(self.original).replace("### A1 ", "## A1 "), encoding="utf-8")
                rc, out = self.motor(tema, "conferir", self.rel, self.define)
                self.assertEqual(rc, 1, out)
                self.assertIn("título em ###", out)
                apaga(self.p)

    def test_r3_registrar_nao_troca_a_decisao_do_exemplo_cercado(self):
        for tema in TEMAS:
            with self.subTest(tema=tema):
                self.projeto(tema, nome="r3-" + tema)
                bloco = self.original[self.original.index("### A1"):]
                bloco = bloco[:bloco.index("**Decisão:**")]
                exemplo = "```markdown\n" + bloco + "**Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —\n```\n\n"
                texto = self.original.replace("### A1", exemplo + "### A1", 1)
                self.rel.write_text(texto, encoding="utf-8")
                rc, out = self.registrar(tema, "recusar", "--motivo", "motivo da Ana")
                self.assertEqual(rc, 0, out)
                novo = self.rel.read_text(encoding="utf-8")
                fora = novo[novo.index("```\n", novo.index("```markdown") + 3):]
                self.assertIn(exemplo, novo)                       # o exemplo ficou como estava
                self.assertIn("**Motivo:** motivo da Ana", fora)    # e a decisão foi para o achado
                apaga(self.p)

    def test_r5_seguir_so_avisa_no_define_sem_linha_se_o_leitor_quebra(self):
        self.trava()
        (self.p / "sdd/bin/revisoes-define.py").write_text("isto não é python (\n", encoding="utf-8")
        self.escreve_define()
        rc, out = self.seguir()
        self.assertEqual(rc, 0, out)
        self.assertIn("revisões NBC, RTC e IRPF não conferidas", out)
        self.escreve_define(linha("rtc", "RTC_REVIEW_X.md · 0"))
        rc, out = self.seguir()
        self.assertEqual(rc, 1, out)
        self.assertIn("atualize sdd/bin/", out)

    def test_r2_e_r4_a_leitura_manual(self):
        for f in (SKILLS / "sdd-design" / "SKILL.md", SKILLS / "sdd-ux-review" / "SKILL.md", SKILLS / "sdd-design" / "web" / "MODO_WEB.md"):
            with self.subTest(arquivo=f.parent.name + "/" + f.name):
                t = re.sub(r"\s+", " ", f.read_text(encoding="utf-8"))
                for trecho in ("`REVISADO`, `NAO_SE_APLICA` ou `FORA_DA_JURISDICAO`", "a seção `## Achados`",
                               "`### A<n> · <AT-nnn|novo> · <veredito> · <tipo> · <força>`",
                               "adiado sem motivo (exceto no relatório NBC antigo"):
                    self.assertIn(trecho, t)


class RevisaoExterna3(Base):
    def test_r2_data_e_hora_que_nao_existem_nao_valem(self):
        self.trava()
        for tema, T in TEMAS.items():
            for quando in ("2026-13-40T25:70Z", "2026-02-30T10:00Z", "2026-12-21T10:00:61Z"):
                with self.subTest(tema=tema, quando=quando):
                    self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 1 aplicado"))
                    self.relatorio(tema, decidido(self.modelo(tema), quando=quando))
                    self.para(f"revisão {T}", "sem data e hora em UTC")
                    (self.p / "sdd" / "reviews" / f"{T}_REVIEW_X.md").unlink()
        for tema in TEMAS:
            with self.subTest(tema=tema, verbo="conferir"):
                self.projeto(tema, nome="r2-" + tema)
                self.rel.write_text(decidido(self.original, quando="2026-13-40T25:70Z"), encoding="utf-8")
                rc, out = self.motor(tema, "conferir", self.rel, self.define)
                self.assertEqual(rc, 1, out)
                self.assertIn("sem data e hora em UTC", out)
                apaga(self.p)

    def test_r1_a_leitura_manual_confere_a_forma_de_todo_relatorio(self):
        for f in (SKILLS / "sdd-design" / "SKILL.md", SKILLS / "sdd-ux-review" / "SKILL.md", SKILLS / "sdd-design" / "web" / "MODO_WEB.md"):
            with self.subTest(arquivo=f.parent.name + "/" + f.name):
                t = re.sub(r"\s+", " ", f.read_text(encoding="utf-8"))
                self.assertIn("um relatório da feature, citado ou não (vale também com a linha `N.A.` ou `dispensada`), não se lê", t)


class RevisaoExterna4(Base):
    LEITURA = (SKILLS / "sdd-design" / "SKILL.md", SKILLS / "sdd-ux-review" / "SKILL.md", SKILLS / "sdd-design" / "web" / "MODO_WEB.md")

    def itens(self, f: Path) -> list:
        """Os itens da conferência lendo o texto, sem quebra de linha nem recuo."""
        t = f.read_text(encoding="utf-8")
        ini = t.index("pare se:") if "pare se:" in t else t.index("peça o relatório):")
        fim = t.index("DEFINE sem as linhas", ini) if "pare se:" in t else t.index("Quem decide é o usuário", ini)
        return [re.sub(r"\s+", " ", i).strip() for i in re.split(r"\n\s*- ", t[ini:fim])[1:]]

    def test_r3_n1_n2_a_mesma_lista_completa_nas_3_leituras(self):
        listas = [self.itens(f) for f in self.LEITURA]
        self.assertEqual(len(listas[0]), 5)
        self.assertEqual(listas[0], listas[1])
        self.assertEqual(listas[0], listas[2])
        t = " ".join(listas[0])
        for trecho in ("sem a `Leitura escolhida`", "sem data e hora em UTC que existam (`AAAA-MM-DDTHH:MMZ`)",
                       "não tem a seção `## Vereditos por AT` (relatório cortado)", "fora de um achado, ou duas no mesmo"):
            self.assertIn(trecho, t)

    def test_r1_relatorio_revisado_cortado_depois_de_achados_nao_vale(self):
        self.trava()
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 0"))
                m = decidido(self.modelo(tema))
                self.relatorio(tema, m[:m.index("## Achados")] + "## Achados\n")
                self.para(f"revisão {T}", "Vereditos por AT")
                self.relatorio(tema, m)
                self.passa()

    def test_r2_decisao_depois_de_um_titulo_de_primeiro_nivel_nao_e_do_achado(self):
        self.trava()
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 1"))
                m = self.modelo(tema)
                ini = m.index("### A1")
                fim = m.index("\n## ", ini)          # o achado A1 vai até a próxima seção
                a1 = m[ini:fim]
                dec = re.search(r"(?m)^.*\*\*Decisão:\*\*.*\n", a1).group(0)
                # A1 sem a decisão, e a decisão completa solta depois de um título de 1º nível
                self.relatorio(tema, m[:ini] + a1.replace(dec, "") + "\n# Anexo\n\n" + decidido(dec) + m[fim:])
                out = self.para(f"revisão {T}")
                self.assertRegex(out, r"não pertence a um achado|A1 sem decisão")


class RevisaoExterna5(Base):
    def test_r1_titulo_de_primeiro_nivel_fecha_o_technical_context_no_alarme(self):
        for tema, termo in Alarme.TERMO.items():
            for nome in ("Revisão NBC", "Governança"):
                with self.subTest(tema=tema, linha=nome):
                    f = self.tmp / "DEFINE_R5.md"
                    f.write_text(f"# D\n\n## Technical Context\n\n| A | V | N |\n|---|---|---|\n\n# Anexo\n\n"
                                 f"| A | V | N |\n|---|---|---|\n| **{nome}** | {termo} | x |\n", encoding="utf-8")
                    rc, out = self.motor(tema, "alarme", f)
                    self.assertEqual(out.strip().splitlines()[-1], "RESULTADO: ALARME — 1 termo(s)", out)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_r2_copia_citada_trocada_por_link_quebrado_reprova(self):
        for tema in TEMAS:
            with self.subTest(tema=tema):
                self.projeto(tema, nome="r5b-" + tema)
                self.rel.write_text(decidido(self.original, "recusar", motivo="motivo da Ana"), encoding="utf-8")
                rc, out, selo = self.foto(tema, self.rel)
                self.assertEqual(rc, 0, out)
                self.rel.write_text(self.original, encoding="utf-8")
                rc, out = self.comparar(tema, selo)
                self.assertEqual(rc, 0, out)
                novo = self.rel.read_text(encoding="utf-8")
                citado = self.p / re.search(r"(?m)^\*\*Revisão anterior:\*\* (\S+)$", novo).group(1)
                self.rel.write_text(decidido(novo), encoding="utf-8")
                self.assertEqual(self.motor(tema, "conferir", self.rel, self.define)[0], 0)
                citado.unlink()
                os.symlink(self.tmp / "nao-existe.md", citado)
                rc, out = self.motor(tema, "conferir", self.rel, self.define)
                self.assertEqual(rc, 1, out)
                self.assertIn("Revisão anterior", out)
                apaga(self.p)


class AvaliadorCiclo2(Base):
    VARIANTES = {"1 espaço": " ### A2", "3 espaços": "   ### A2", "citação": "> ### A2", "citação recuada": "  >  ## A2"}

    def com_a2(self, tema: str, prefixo: str) -> str:
        """O relatório com A1 decidido e um A2 sem decisão, com o título recuado ou em citação."""
        m = decidido(self.modelo(tema))
        a2 = f"{prefixo} · AT-002 · divergente · correção · Corrigir\n\n- **O DEFINE diz:** x\n- **A regra diz:** y\n\n"
        return m.replace("## Fora da base", a2 + "## Fora da base", 1)

    def test_a1c2_titulo_recuado_ou_em_citacao_nao_some(self):
        self.trava()
        for tema, T in TEMAS.items():
            self.escreve_define(linha(tema, f"{T}_REVIEW_X.md · 1"))
            with self.subTest(tema=tema, caso="controle"):
                self.relatorio(tema, self.com_a2(tema, "### A2"))
                self.para(f"revisão {T}", "A2 sem decisão")
            for nome, prefixo in self.VARIANTES.items():
                with self.subTest(tema=tema, caso=nome):
                    self.relatorio(tema, self.com_a2(tema, prefixo))
                    self.para(f"revisão {T}", "título de achado fora da forma")
        for tema in TEMAS:
            with self.subTest(tema=tema, verbo="conferir"):
                self.projeto(tema, nome="c2-" + tema)
                for nome, prefixo in self.VARIANTES.items():
                    self.rel.write_text(decidido(self.original).replace("### A1", prefixo.replace("A2", "A9") + " · AT-001 · divergente · correção · Corrigir\n\n### A1", 1), encoding="utf-8")
                    rc, out = self.motor(tema, "conferir", self.rel, self.define)
                    self.assertEqual(rc, 1, (nome, out))
                    self.assertIn("título em ###", out)
                apaga(self.p)


class RaioRelease(AvaliadorCiclo2):
    """Raio de impacto da release: título de achado com # a mais (#### a ######) não some no motor, como na trava."""
    VARIANTES = {"4 #": "#### A2", "6 #": "###### A2"}

    def test_a1c2_titulo_recuado_ou_em_citacao_nao_some(self):
        pass

    def test_raio_titulo_com_hash_a_mais_nao_some(self):
        AvaliadorCiclo2.test_a1c2_titulo_recuado_ou_em_citacao_nao_some(self)


if __name__ == "__main__":
    unittest.main()
