"""F103 s3 — a revisão IRPF disparada no fim da sdd-define: prova de AT-001 a AT-012 do DEFINE_SDD_IRPF_s3.

Os programas rodam como o aluno os roda (subprocesso), sobre projetos montados com os casos de `evals/casos/` das três
skills. Cada If/Then tem o caso que para e o que passa. O que só o agente faz (seguir o passo 14, não despachar o 3º
revisor) é conferido pelo texto do passo e da referência: isso prova a instrução, não a obediência.

Nenhum teste vai à internet. Nenhum CPF fica escrito: os números vêm de `cpf()`, montados na hora. Cada método começa
por `test_atNNN_`: o Verify Gate exige ao menos um por AT.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path
from unittest import mock

import test_f87_revisoes_automaticas as f87
from apoio import BASH, PYTHON, RAIZ, SEM_SYMLINK
from test_f103_irpf_review import N1, N2, mascara

SKILLS, BIN = RAIZ / ".agents" / "skills", RAIZ / "sdd" / "bin"
QUEM, QUANDO = "Contadora Exemplo", "2026-12-30T10:00Z"
TEMAS = {"nbc": "NBC", "rtc": "RTC", "irpf": "IRPF"}
CASO = {**f87.CASO, "irpf": "sintetico-aluguel"}
TERMO = {"nbc": "balancete", "rtc": "cClassTrib", "irpf": "IRRF"}
LINHAS = ("Governança", "Segurança", "Desempenho", "Revisão NBC", "Revisão RTC", "Revisão IRPF")
LEITURAS = ("sdd-design/SKILL.md", "sdd-design/web/MODO_WEB.md", "sdd-ux-review/SKILL.md")
evals, entrada, arvore = f87.evals, f87.entrada, f87.arvore


def linha(tema: str, valor: str, nota: str = "2026-12-30") -> str:
    return f"| **Revisão {TEMAS[tema]}** | {valor} | {nota} |"


def decidido(texto: str, decisao: str = "aplicar", quem: str = QUEM, quando: str = QUANDO, motivo: str = "—") -> str:
    """O relatório com todo achado pendente decidido do mesmo jeito; serve às três formas da linha **Decisão:**."""
    return re.sub(r"\*\*Decisão:\*\* pendente · \*\*Quem:\*\* — · \*\*Quando:\*\* — · \*\*Motivo:\*\* —",
                  f"**Decisão:** {decisao} · **Quem:** {quem} · **Quando:** {quando} · **Motivo:** {motivo}", texto)


def skill(rel: str) -> str:
    return (SKILLS / rel).read_text(encoding="utf-8")


def corrido(texto: str) -> str:
    """O texto sem as quebras de linha da redação, para procurar uma frase."""
    return re.sub(r"\s+", " ", texto)


# Roda dois `manter-cpf` no mesmo processo, como se fosse o Windows: sem fcntl, com um msvcrt que lembra o arquivo travado.
CALCO_WINDOWS = """
import contextlib, io, json, os, runpy, sys, tempfile, types
entrada, temporaria, d1, d2, quem, quando = sys.argv[1:]
travados, presos = [], set()
m = types.ModuleType("msvcrt")
m.LK_NBLCK = 2
def locking(fd, modo, n):
    ident = (os.fstat(fd).st_dev, os.fstat(fd).st_ino)
    travados.append(next(os.path.join(temporaria, f) for f in os.listdir(temporaria)
                         if os.path.samestat(os.stat(os.path.join(temporaria, f)), os.fstat(fd))))
    if ident in presos:
        raise OSError("travado por outra sessao")
    presos.add(ident)
m.locking = locking
sys.modules["fcntl"], sys.modules["msvcrt"] = None, m
tempfile.tempdir = temporaria
saidas = []
for d in (d1, d2):
    sys.argv = [entrada, "manter-cpf", d, "--quem", quem, "--quando", quando, "--motivo", "massa de teste"]
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            runpy.run_path(entrada, run_name="__main__")
        except SystemExit as e:
            saidas.append(e.code or 0)
print(json.dumps({"saidas": saidas, "travados": travados}))
"""

FECHADAS = (linha("nbc", "N.A. — sem termo do alarme"), linha("rtc", "N.A. — sem termo do alarme"))


class Base(f87.Base):
    """O projeto da F87, com o terceiro tema."""

    def projeto(self, tema: str = "irpf", caso: str | None = None, nome: str = "aluno") -> Path:
        with mock.patch.dict(f87.TEMAS, TEMAS), mock.patch.dict(f87.CASO, CASO):
            return super().projeto(tema, caso, nome)

    def relatorio(self, tema: str, texto: str) -> Path:
        with mock.patch.dict(f87.TEMAS, TEMAS):
            return super().relatorio(tema, texto)

    def modelo(self, tema: str) -> str:
        return (evals(tema) / "relatorios" / f"{CASO[tema]}.md").read_text(encoding="utf-8")

    def cpf(self, *extra) -> tuple:
        return self.motor("irpf", "cpf", self.define, *extra)

    def exigir(self) -> tuple:
        return self.cpf("--exigir")

    def manter(self, motivo: str = "massa de teste fictícia", quem: str = QUEM, quando: str = QUANDO) -> tuple:
        return self.motor("irpf", "manter-cpf", self.define, "--quem", quem, "--quando", quando, "--motivo", motivo)

    def fim(self, out: str) -> str:
        return out.strip().splitlines()[-1]

    def sem_numero(self, *textos: str, n: str = N1) -> None:
        for t in textos:
            self.assertNotIn(n, re.sub(r"[.\-/ ]", "", t))

    def trava_antiga(self) -> Path:
        """O revisoes-define.py da v2.77.0: o de hoje sem o tema novo. O teste confere que ele libera, como liberava."""
        f = self.p / "sdd/bin/revisoes-define.py"
        t = f.read_text(encoding="utf-8").replace(', ("IRPF", "/sdd-irpf-review")', "")
        f.write_text(t.replace("IRPF", "RTC"), encoding="utf-8")
        self.assertNotIn("IRPF", f.read_text(encoding="utf-8"))
        return f

    def direto(self) -> tuple:
        rc, out, err = self.roda([PYTHON, "-B", self.p / "sdd/bin/revisoes-define.py", self.define, "--raiz", self.p], self.p)
        return rc, out + err

    def drive(self) -> tuple:
        (self.p / "sdd/features/DESIGN_X.md").write_text(
            "# DESIGN\n\n| **Status** | Ready for Build |\n\n## File Manifest\n\n| # | File | Action |\n|---|---|---|\n"
            "| 1 | `a.py` | Create |\n", encoding="utf-8")
        subprocess.run(["git", "checkout", "-q", "-B", "frente"], cwd=self.p, env=self.env, check=True)
        rc, out, err = self.roda([BASH, "sdd/bin/sdd-drive.sh", "iniciar", "sdd/features/DEFINE_X.md"], self.p)
        return rc, out + err


# ── AT-001 e AT-007 · o passo 14 com as três revisões ────────────────────────────────────────────────────────

class Passo14(Base):
    def setUp(self):
        super().setUp()
        self.skill = skill("sdd-define/SKILL.md")
        m = re.search(r"(?ms)^### 14\. Revisões NBC, RTC e IRPF.*?(?=^## )", self.skill)
        self.passo = m.group(0) if m else ""
        self.ref = skill("sdd-define/references/revisoes-automaticas.md")

    def test_at001_ordem_e_tamanho_do_passo(self):
        self.assertTrue(self.passo, "passo 14 com as três revisões")
        self.assertLessEqual(len(self.passo.strip().splitlines()), 25)
        self.assertLessEqual(len(self.skill.splitlines()), 500)
        for t in (self.passo, self.ref):
            posicoes = [t.index(f"/sdd-{s}-review") for s in TEMAS]
            self.assertEqual(posicoes, sorted(posicoes))
            self.assertIn("DEFINE já atualizado", corrido(t))
        self.assertLess(self.ref.index("## NBC"), self.ref.index("## RTC"))
        self.assertLess(self.ref.index("## RTC"), self.ref.index("## IRPF"))

    def test_at001_textos_da_irpf_na_referencia(self):
        ref = corrido(self.ref)
        for t in ("✅ revisão IRPF: N.A. —", "peça /sdd-irpf-review", "| **Revisão IRPF** | <valor> | <nota> |",
                  "| **Revisão IRPF** | IRPF_REVIEW_<F>.md · <a> aplicados · <r> recusados · <d> adiados |",
                  "[NEEDS CLARIFICATION: revisão IRPF não rodou — tentativa 1 de 2;", "vai ler o DEFINE inteiro",
                  "até 2 revisores", "Para interromper", "irpf_review.py"):
            self.assertIn(t, ref)

    def test_at001_status_e_quality_gate_dizem_as_tres(self):
        for t in (self.skill, skill("sdd-define/references/como-falar.md")):
            self.assertIn("10 Revisões NBC, RTC e IRPF", t)
            self.assertNotRegex(t, r"Revisões NBC e RTC\b")
        self.assertRegex(self.skill, r"\[ \] Passo 14 rodou: linhas Revisão NBC, Revisão RTC e Revisão IRPF")

    def test_at001_o_alarme_da_irpf_le_o_define_que_a_rtc_atualizou(self):
        self.projeto("rtc")
        self.assertEqual(self.fim(self.motor("irpf", "alarme", self.define)[1]), "RESULTADO: SEM ALARME")
        self.rel.write_text(self.original, encoding="utf-8")
        for a in re.findall(r"(?m)^### (A\d+)", self.original):
            rc, out = self.registrar("rtc", "adiar", "--motivo", "esperar a regra do IRRF", achado=a)
            self.assertEqual(rc, 0, out)
        rc, out = self.motor("rtc", "aplicar", self.rel, self.define)
        self.assertEqual(rc, 0, out)
        self.assertIn("RESULTADO: ALARME", self.motor("irpf", "alarme", self.define)[1])

    def test_at001_a_linha_gravada_em_cada_momento_trava_ou_libera(self):
        self.trava()
        marca = "## Clarifications\n\n- [NEEDS CLARIFICATION: revisão IRPF não rodou — %s; rode só o passo 14]\n\n"
        for valor in ("pendente — tentativa 1 de 2", "pendente — CPF sem decisão"):
            self.escreve_define(*FECHADAS, linha("irpf", valor))
            self.para("revisão IRPF")
            self.escreve_define(*FECHADAS, linha("irpf", valor), corpo=marca % valor.split(" — ")[1])
            self.para("passo 14", "dispensada — <motivo>")
        self.escreve_define(*FECHADAS, linha("irpf", "N.A. — sem termo do alarme"))
        self.passa()

    def test_at007_teto_falha_e_as_duas_saidas_no_texto(self):
        self.assertIn("no máximo 2 por revisão", corrido(self.passo))
        ref = corrido(self.ref)
        for t in ("no máximo 2 por revisão, 6 por DEFINE", "🛑 revisão IRPF não rodou — …", "não impede as outras",
                  "não despache um terceiro", "sem apagar", "falhou — <motivo>", "rode só o passo 14 do sdd-define",
                  "| **Revisão <TEMA>** | dispensada — <motivo> | <nome>, <data> |"):
            self.assertIn(t, ref)
        self.assertNotIn("4 por DEFINE", ref)
        contrato = (RAIZ / "sdd/WORKFLOW_CONTRACTS.yaml").read_text(encoding="utf-8")
        self.assertIn('revisores: "no máximo 2 por revisão, 6 por DEFINE"', contrato)

    def test_at007_a_falha_da_irpf_para_e_nao_desfaz_as_outras(self):
        self.trava()
        self.relatorio("nbc", decidido(self.modelo("nbc")))
        fechadas = (linha("nbc", "NBC_REVIEW_X.md · 1 aplicados · 0 recusados · 0 adiados"), FECHADAS[1])
        self.escreve_define(*fechadas, linha("irpf", "falhou — o relatório não saiu"))
        out = self.para("revisão IRPF aberta")
        for tema in ("NBC", "RTC"):
            self.assertNotIn(f"revisão {tema} aberta", out)

    def test_at007_dispensa_incompleta_ou_com_achado_aberto_continua_parando(self):
        self.trava()
        for valor, nota, falta in (("dispensada — <motivo>", "Ana Exemplo, 2026-12-30", "motivo"),
                                   ("dispensada — sem tempo", "2026-12-30", "nome"),
                                   ("dispensada — sem tempo", "Ana Exemplo", "data")):
            with self.subTest(falta=falta):
                self.escreve_define(*FECHADAS, linha("irpf", valor, nota))
                self.para("revisão IRPF", "dispensa sem " + falta)
        self.escreve_define(*FECHADAS, linha("irpf", "dispensada — sem tempo", "Ana Exemplo, 2026-12-30"))
        self.passa()
        self.relatorio("irpf", self.modelo("irpf"))
        self.para("revisão IRPF", "A1 sem decisão")


# ── AT-002 e AT-012 · a pergunta sobre CPF antes do primeiro revisor ─────────────────────────────────────────

class CpfAntesDoRevisor(Base):
    REG = "sdd/IRPF_CPF_MANTIDO.md"

    def com_cpf(self, tema: str = "nbc", *numeros: str) -> None:
        """Projeto sem base nenhuma, com o termo que dispara o tema e os números no corpo."""
        self.trava("p-" + tema)
        corpo = f"Ler o {TERMO[tema]} do titular {' e '.join(numeros or (N1,))}.\n"
        self.escreve_define(*[linha(t, "N.A. — sem termo do alarme") for t in TEMAS if t != tema],
                            linha(tema, "pendente — CPF sem decisão"), corpo=corpo)

    def test_at002_o_alarme_de_cada_revisao_encontra_o_cpf_sem_decisao(self):
        for tema, T in TEMAS.items():
            with self.subTest(tema=tema):
                self.com_cpf(tema)
                self.assertIn("RESULTADO: ALARME", self.motor(tema, "alarme", self.define)[1])
                rc, out = self.exigir()
                self.assertEqual((rc, self.fim(out)), (1, "RESULTADO: CPF SEM DECISÃO — 1"), out)
                self.assertIn(mascara(N1), out)
                self.assertIn("não despache o revisor", out)
                tela = self.para(f"revisão {T}")
                self.sem_numero(out, tela)
                self.define.write_text(self.define.read_text(encoding="utf-8").replace(N1, "[CPF]"), encoding="utf-8")
                rc, out = self.exigir()
                self.assertEqual((rc, self.fim(out)), (0, "RESULTADO: SEM CPF"), out)

    def test_at002_a_foto_da_irpf_recusa_tambem(self):
        self.projeto("irpf")
        with self.define.open("a", encoding="utf-8") as f:
            f.write(f"\nTitular {N1}.\n")
        rc, out, _ = self.foto("irpf", self.rel, "--define", self.define)
        self.assertEqual(rc, 1, out)
        self.assertIn("CPF SEM DECISÃO", out)
        self.assertFalse((self.tmp / "estado.json").exists())
        self.assertEqual(self.manter()[0], 0)
        self.assertEqual(self.foto("irpf", self.rel, "--define", self.define)[0], 0)

    def test_at002_o_passo_pergunta_uma_vez_antes_do_aviso(self):
        passo, ref = skill("sdd-define/SKILL.md"), skill("sdd-define/references/revisoes-automaticas.md")
        passo = corrido(passo[passo.index("### 14."):])
        self.assertIn("irpf_review.py cpf <DEFINE> --exigir", passo)
        self.assertLess(passo.index("--exigir"), passo.index("tentativa 1 de 2"))
        self.assertLess(ref.index("--exigir"), ref.index("Uma IA vai ler o DEFINE inteiro"))
        ref = corrido(ref)
        for t in ("antes do primeiro despacho de qualquer das três", "pendente — CPF sem decisão", "manter-cpf",
                  "2 dígitos finais", "não gasta tentativa", "não pergunte de novo", "a conferência de CPF não respondeu",
                  "RESULTADO: SEM CPF", "RESULTADO: CPF DECIDIDO"):
            self.assertIn(t, ref)

    def test_at012_funciona_sem_a_base_e_vale_para_as_revisoes_seguintes(self):
        self.com_cpf("nbc")
        rc, out = self.manter()
        self.assertEqual(rc, 0, out)
        self.assertFalse((self.p / "sdd/kb").exists())
        reg = (self.p / self.REG).read_text(encoding="utf-8")
        for t in (QUEM, QUANDO, "massa de teste fictícia", mascara(N1)):
            self.assertIn(t, reg)
        self.sem_numero(reg, out)
        antes = arvore(self.p)
        for _ in range(3):   # antes de cada despacho: NBC, RTC e IRPF
            rc, out = self.exigir()
            self.assertEqual((rc, self.fim(out)), (0, "RESULTADO: CPF DECIDIDO — 1"), out)
            self.assertIn(QUEM, out)
            self.sem_numero(out)
        self.assertEqual(arvore(self.p), antes)

    def test_at012_toda_resposta_da_pergunta_tem_o_que_fazer(self):
        ref = skill("sdd-define/references/revisoes-automaticas.md")
        passo = ref[ref.index("### 2. O CPF"):ref.index("### 3. ")]
        for resposta in ("Trocar", "Manter", "Parar", "Não sei"):
            self.assertRegex(passo, rf"(?m)^  - {resposta} ⇒ ", resposta)

    def test_at012_projeto_dentro_de_outro_guarda_o_registro_no_proprio(self):
        self.com_cpf("nbc")
        fora = self.p.parent   # o projeto de fora tem base; o do DEFINE, não
        (fora / "sdd" / "kb").mkdir(parents=True)
        self.assertEqual(self.exigir()[0], 1)
        rc, out = self.manter()
        self.assertEqual(rc, 0, out)
        self.assertTrue((self.p / self.REG).is_file(), out)
        self.assertFalse((fora / self.REG).exists())
        self.assertEqual(self.exigir()[0], 0)
        (self.p / self.REG).replace(fora / self.REG)   # a decisão do projeto de fora não vale para este
        self.assertEqual(self.exigir()[0], 1)

    def test_at012_registro_incompleto_nao_vale_e_diz_o_que_falta(self):
        self.com_cpf("rtc")
        self.assertEqual(self.manter()[0], 0)
        reg = self.p / self.REG
        bom = reg.read_text(encoding="utf-8")
        for campo, valor in (("quem", QUEM), ("quando", QUANDO), ("motivo", "massa de teste fictícia")):
            with self.subTest(campo=campo):
                reg.write_text(bom.replace(f"| {valor} |", "| — |"), encoding="utf-8")
                self.assertNotEqual(reg.read_text(encoding="utf-8"), bom)
                rc, out = self.exigir()
                self.assertEqual((rc, self.fim(out)), (1, "RESULTADO: CPF SEM DECISÃO — 1"), out)
                self.assertRegex(out, rf"falta {campo}\b")
        reg.write_text(bom, encoding="utf-8")
        self.assertEqual(self.exigir()[0], 0)

    def test_at012_segundo_cpf_ou_outro_define_pede_nova_decisao(self):
        self.com_cpf("nbc")
        self.assertEqual(self.manter()[0], 0)
        with self.define.open("a", encoding="utf-8") as f:
            f.write(f"\nDependente {N2}.\n")
        rc, out = self.exigir()
        self.assertEqual((rc, self.fim(out)), (1, "RESULTADO: CPF SEM DECISÃO — 2"), out)
        self.assertIn("não cobre todos os números", out)
        self.assertEqual(self.manter()[0], 0)
        self.assertEqual(self.exigir()[0], 0)
        outro = self.define.with_name("DEFINE_Y.md")
        shutil.copy2(self.define, outro)
        self.assertEqual(self.motor("irpf", "cpf", outro, "--exigir")[0], 1)

    def test_at012_decisao_incompleta_nao_e_gravada(self):
        self.com_cpf("irpf")
        antes = arvore(self.p)
        for kw in (dict(quem="—"), dict(quem=""), dict(quando="ontem"), dict(motivo=""), dict(motivo="x | y")):
            with self.subTest(**kw):
                rc, out = self.manter(**kw)
                self.assertEqual(rc, 1, out)
                self.assertIn("DECISÃO NÃO GRAVADA", out)
                self.assertEqual(arvore(self.p), antes)

    def test_at012_numero_inteiro_no_registro_para(self):
        self.com_cpf("nbc")
        self.assertEqual(self.manter()[0], 0)
        reg = self.p / self.REG
        reg.write_text(reg.read_text(encoding="utf-8") + f"\nnota: {N2}\n", encoding="utf-8")
        rc, out = self.exigir()
        self.assertEqual((rc, self.fim(out)), (1, "RESULTADO: CPF NO REGISTRO"), out)
        self.sem_numero(out, n=N2)

    def test_at012_o_que_nao_responde_nunca_sai_zero(self):
        self.com_cpf("nbc")
        self.assertEqual(self.motor("irpf", "cpf", self.define.with_name("nao-existe.md"), "--exigir")[0], 64)
        self.assertEqual(self.cpf("--exige")[0], 64)   # opção que o verbo não conhece, como numa skill anterior
        self.define.write_bytes(b"\xff\xfe\x00")
        rc, out = self.exigir()
        self.assertNotEqual(rc, 0, out)
        self.assertNotIn("SEM CPF", out)

    def test_at012_sem_a_opcao_o_verbo_continua_como_era(self):
        self.com_cpf("nbc")
        rc, out = self.cpf()
        self.assertEqual((rc, self.fim(out)), (0, "RESULTADO: CPF NO DEFINE — 1"), out)

    def test_at012_cp1252_e_crlf(self):
        self.com_cpf("nbc")
        self.define.write_bytes(self.define.read_bytes().replace(b"\n", b"\r\n"))
        env = dict(self.env, PYTHONIOENCODING="cp1252")
        rc, out = self.motor("irpf", "cpf", self.define, "--exigir", env=env)
        self.assertEqual((rc, self.fim(out)), (1, "RESULTADO: CPF SEM DECISÃO — 1"), out)

    def test_at012_no_windows_a_trava_do_registro_e_uma_por_projeto(self):
        """Com um msvcrt simulado: enquanto uma sessão grava, a outra é recusada, mesmo com outro DEFINE e sem base."""
        self.com_cpf("nbc")
        temporaria = self.tmp / "temporaria"
        temporaria.mkdir()
        calco = self.tmp / "calco.py"
        calco.write_text(CALCO_WINDOWS, encoding="utf-8")
        outro = self.define.with_name("DEFINE_Y.md")
        shutil.copy2(self.define, outro)
        antes = arvore(self.p)
        rc, out, err = self.roda([PYTHON, "-B", calco, entrada("irpf"), temporaria, self.define, outro, QUEM, QUANDO], self.tmp)
        self.assertEqual(rc, 0, out + err)
        dados = json.loads(out.strip().splitlines()[-1])
        self.assertEqual(dados["saidas"], [0, 1])   # o segundo encontra o byte travado pelo primeiro
        self.assertEqual(len(set(dados["travados"])), 1)
        self.assertEqual([f.name for f in temporaria.iterdir()], [Path(dados["travados"][0]).name])
        novos = {f for f, s in arvore(self.p).items() if antes.get(f) != s}
        self.assertEqual({f.replace("\\", "/") for f in novos}, {self.REG})
        self.assertIn("DEFINE_X.md", (self.p / self.REG).read_text(encoding="utf-8"))
        self.assertNotIn("DEFINE_Y.md", (self.p / self.REG).read_text(encoding="utf-8"))


# ── AT-003 e AT-004 · a trava lê a IRPF ──────────────────────────────────────────────────────────────────────

class Trava(Base):
    def setUp(self):
        super().setUp()
        self.trava()

    def test_at003_achado_sem_decisao_para_com_qualquer_linha_e_decidido_passa(self):
        for valor, nota in (("IRPF_REVIEW_X.md · 2 aplicados", "2026-12-30"), ("N.A. — não trata", "2026-12-30"),
                            ("dispensada — sem tempo", "Ana Exemplo, 2026-12-30")):
            with self.subTest(valor=valor):
                self.escreve_define(*FECHADAS, linha("irpf", valor, nota))
                r = self.relatorio("irpf", self.modelo("irpf"))
                self.para("revisão IRPF", "A1 sem decisão", "A2 sem decisão", "/sdd-irpf-review")
                self.assertEqual(self.direto()[0], 5)
                self.relatorio("irpf", decidido(self.modelo("irpf")))
                self.passa()
                r.unlink()

    def test_at003_decisao_incompleta_cita_o_que_falta(self):
        self.escreve_define(*FECHADAS, linha("irpf", "IRPF_REVIEW_X.md · 2"))
        for falta, kw in {"sem quem decidiu": dict(quem="—"), "sem data e hora em UTC": dict(quando="2026-12-30"),
                          "sem motivo": dict(decisao="recusar"), "sem decisão": dict(decisao="talvez")}.items():
            with self.subTest(falta=falta):
                self.relatorio("irpf", decidido(self.modelo("irpf"), **kw))
                self.para("revisão IRPF", falta)
        self.relatorio("irpf", decidido(self.modelo("irpf"), "adiar"))
        self.para("A1 sem motivo")

    def test_at003_conflito_aplicado_pede_a_leitura_escolhida(self):
        self.escreve_define(*FECHADAS, linha("irpf", "IRPF_REVIEW_X.md · 3"))
        m = (evals("irpf") / "relatorios" / "sintetico-lucro-liminar.md").read_text(encoding="utf-8")
        self.relatorio("irpf", decidido(m))
        self.para("sem a leitura escolhida")

    def test_at003_linha_que_nao_fechou_ou_relatorio_errado(self):
        for valor in ("pendente", "falhou — sem relatório", "", "ok", "IRPF_REVIEW_X.md · 0", "IRPF_REVIEW_OUTRA.md · 0",
                      "RTC_REVIEW_X.md · 0", "N.A."):
            with self.subTest(valor=valor):
                self.escreve_define(*FECHADAS, linha("irpf", valor))
                self.para("revisão IRPF")
        m = self.modelo("irpf")
        self.escreve_define(*FECHADAS, linha("irpf", "IRPF_REVIEW_X.md · 0"))
        for nome, texto in {"vazio": "", "cortado": m[:m.index("## Achados")], "sem o tipo": f87.sem_tipo(m)}.items():
            with self.subTest(nome):
                self.relatorio("irpf", texto)
                self.para("revisão IRPF", "fora da forma")

    def test_at003_seguir_e_drive_param_e_depois_seguem(self):
        self.escreve_define(*FECHADAS, linha("irpf", "IRPF_REVIEW_X.md · 2"))
        self.relatorio("irpf", self.modelo("irpf"))
        rc, out = self.seguir()
        self.assertEqual(rc, 1, out)
        self.assertRegex(out, r"PARAR: .*revisão IRPF.*A1")
        rc, out = self.drive()
        self.assertNotEqual(rc, 0, out)
        self.assertRegex(out, r"revisão IRPF.*A1")
        self.assertIn("NBC, RTC ou IRPF", out)
        self.relatorio("irpf", decidido(self.modelo("irpf")))
        self.assertEqual(self.seguir()[0], 0)
        self.assertNotIn("revisão IRPF", self.drive()[1])

    def test_at004_sem_a_linha_so_avisa_e_cita_o_que_esta_aberto(self):
        for linhas in ((), FECHADAS):
            with self.subTest(linhas=len(linhas)):
                self.escreve_define(*linhas)
                out = self.passa()
                self.assertIn("revisão IRPF: o DEFINE não tem a linha", out)
                self.assertIn("/sdd-irpf-review", out)
                r = self.relatorio("irpf", self.modelo("irpf"))
                self.assertRegex(self.passa(), r"IRPF_REVIEW_X\.md.*A1 sem decisão")
                self.assertEqual(self.seguir()[0], 0)
                r.unlink()


# ── AT-005 · a trava de versão anterior ──────────────────────────────────────────────────────────────────────

class TravaAntiga(Base):
    def setUp(self):
        super().setUp()
        self.trava()
        self.escreve_define(*FECHADAS, linha("irpf", "IRPF_REVIEW_X.md · 2"))
        self.relatorio("irpf", self.modelo("irpf"))

    def test_at005_o_script_antigo_libera_sozinho_e_todo_caminho_recusa(self):
        self.trava_antiga()
        rc, out = self.direto()
        self.assertEqual((rc, self.fim(out)), (0, "RESULTADO: REVISÕES FECHADAS"), out)   # o furo de hoje
        self.para("REVISÃO NÃO CONFERIDA", "não conhece a revisão IRPF", "sdd/bin/")
        rc, out = self.seguir()
        self.assertEqual(rc, 1, out)
        self.assertRegex(out, r"PARAR: .*IRPF.*atualize sdd/bin/")
        rc, out = self.drive()
        self.assertEqual(rc, 2, out)
        self.assertIn("revisoes-define.py é de uma versão anterior", out)

    def test_at005_script_antigo_sem_a_linha_da_irpf_nao_para(self):
        self.trava_antiga()
        self.escreve_define(*FECHADAS)
        self.passa()
        self.assertEqual(self.seguir()[0], 0)

    def test_at005_sem_o_script_ou_com_ele_quebrado_a_linha_da_irpf_sozinha_para(self):
        self.escreve_define(linha("irpf", "IRPF_REVIEW_X.md · 2"))
        f = self.p / "sdd/bin/revisoes-define.py"
        f.write_text("IRPF = (\n", encoding="utf-8")
        for caso in ("quebrado", "ausente"):
            with self.subTest(caso):
                if caso == "ausente":
                    f.unlink()
                self.para("REVISÃO NÃO CONFERIDA", "NBC, RTC ou IRPF")
                rc, out = self.seguir()
                self.assertEqual(rc, 1, out)
                self.assertIn("atualize sdd/bin/", out)
        self.escreve_define()
        self.passa()

    def test_at005_as_skills_conferem_pela_leitura(self):
        for rel in (LEITURAS[0], LEITURAS[2]):
            t = corrido(skill(rel))
            self.assertIn("grep -c revisoes-define sdd/bin/verify-gate.sh", t)
            self.assertIn("grep -c IRPF sdd/bin/revisoes-define.py", t)
        listas = []
        for rel in LEITURAS:
            t = corrido(skill(rel))
            for x in ("`Revisão NBC`, `Revisão RTC` e `Revisão IRPF`", "IRPF_REVIEW_"):
                self.assertIn(x, t, rel)
            listas.append(re.findall(r"- (a linha diz.*?|a linha é.*?|a linha cita.*?|um relatório da.*?|um achado está.*?)[;.] ", t))
        self.assertEqual(len(listas[0]), 5)
        self.assertEqual(listas[0], listas[1])
        self.assertEqual(listas[0], listas[2])

    def test_at005_o_passo_14_avisa_para_atualizar(self):
        ref = corrido(skill("sdd-define/references/revisoes-automaticas.md"))
        self.assertIn("grep -c IRPF sdd/bin/revisoes-define.py", ref)
        self.assertRegex(ref, r"⚠️ [^`]*sdd/bin/[^`]*versão anterior[^`]*atualiz")


# ── AT-006 · a linha de uma revisão não dispara outra ────────────────────────────────────────────────────────

class LinhasIgnoradas(Base):
    def test_at006_as_tres_skills_ignoram_as_mesmas_linhas(self):
        for tema in TEMAS:
            linhas = json.loads(skill(f"sdd-{tema}-review/scripts/tema.json"))["linhas_de_revisao"]
            self.assertEqual(linhas, list(LINHAS[3:]), tema)   # as 3 primeiras são fixas no motor

    def test_at006_as_6_linhas_nao_contam_e_o_resto_conta(self):
        tab = "| Aspect | Value | Notes |\n|---|---|---|\n"
        for tema, termo in TERMO.items():
            for nome in LINHAS:
                l = f"| **{nome}** | N.A. — não trata de {termo} | x |\n"
                fora = 2 if (tema, nome) == ("irpf", "Revisão IRPF") else 1   # fora da tabela, o nome da linha também é termo
                for caso, texto, fim in (
                        ("na tabela", f"# D\n\n## Technical Context\n\n{tab}{l}", "SEM ALARME"),
                        ("outra seção", f"# D\n\n## Constraints\n\n{tab}{l}", f"ALARME — {fora} termo(s)"),
                        ("outra linha", f"# D\n\n## Technical Context\n\n{tab}| **Local** | {termo} | x |\n{l}",
                         "ALARME — 1 termo(s)")):
                    with self.subTest(tema=tema, linha=nome, caso=caso):
                        f = self.tmp / "DEFINE_A.md"
                        f.write_text(texto, encoding="utf-8")
                        self.assertEqual(self.fim(self.motor(tema, "alarme", f)[1]), "RESULTADO: " + fim)

    def marcador(self, tema: str, estado: str = "tentativa 1 de 2") -> str:
        """O marcador como a referência do passo 14 manda gravar."""
        ref = skill("sdd-define/references/revisoes-automaticas.md")
        m = re.search(rf"(?m)^\[NEEDS CLARIFICATION: revisão {TEMAS[tema]} não rodou — tentativa 1 de 2;[^\]\n]*\]$", ref)
        self.assertIsNotNone(m, tema)
        return m.group(0).replace("tentativa 1 de 2", estado)

    def test_at006_o_marcador_do_passo_14_nao_dispara_nenhuma_revisao(self):
        for tema in TEMAS:
            for estado in ("tentativa 1 de 2", "tentativa 2 de 2", "CPF sem decisão"):
                m = self.marcador(tema, estado)
                for alarme in TEMAS:
                    for caso, texto, fim in (
                            ("marcador", f"# D\n\n## Clarifications\n\n- {m}\n", "SEM ALARME"),
                            ("termo ao lado", f"# D\n\n## Clarifications\n\n- {m} Ler o {TERMO[alarme]}.\n", "ALARME — 1 termo(s)"),
                            ("outra dúvida", f"# D\n\n[NEEDS CLARIFICATION: qual {TERMO[alarme]}?]\n", "ALARME — 1 termo(s)")):
                        with self.subTest(marcador=tema, estado=estado, alarme=alarme, caso=caso):
                            f = self.tmp / "DEFINE_A.md"
                            f.write_text(texto, encoding="utf-8")
                            self.assertEqual(self.fim(self.motor(alarme, "alarme", f)[1]), "RESULTADO: " + fim)

    def test_at006_o_na_da_pessoa_juridica_vale_com_o_marcador_aberto(self):
        """O passo 14 grava o marcador antes de despachar: o revisor confere o relatório com ele no DEFINE."""
        self.projeto("irpf", "sintetico-pessoa-juridica")
        rel = self.relatorio("irpf", (evals("irpf") / "relatorios/sintetico-pessoa-juridica.md").read_text(encoding="utf-8"))
        for marcado in (False, True):
            if marcado:
                with self.define.open("a", encoding="utf-8") as f:
                    f.write(f"\n## Clarifications\n\n- {self.marcador('irpf')}\n")
            rc, out = self.motor("irpf", "conferir", rel, self.define, "--raiz", self.p)
            self.assertEqual(rc, 0, f"marcado={marcado}\n{out}")

    def test_at006_o_molde_do_define_nao_dispara_nenhuma_revisao(self):
        for tema in TEMAS:
            with self.subTest(tema=tema):
                out = self.motor(tema, "alarme", RAIZ / "sdd/templates/DEFINE_TEMPLATE.md")[1]
                self.assertEqual(self.fim(out), "RESULTADO: SEM ALARME", out)


# ── AT-008 · a NBC e a RTC continuam como estavam ────────────────────────────────────────────────────────────

class NaoRegressao(Base):
    def test_at008_os_tres_gabaritos(self):
        for tema, n in (("nbc", 10), ("rtc", 14), ("irpf", 10)):
            rc, out = self.motor(tema, "gabarito", evals(tema))
            self.assertEqual(rc, 0, out)
            self.assertIn(f"APROVADO — {n} de {n} casos", out)

    def test_at008_nbc_e_rtc_nao_ganham_verbo_nem_pergunta(self):
        f = self.tmp / "DEFINE_A.md"
        f.write_text(f"# D\n\nLer o balancete e o cClassTrib de {N1}.\n", encoding="utf-8")
        for tema in ("nbc", "rtc"):
            self.assertEqual(self.motor(tema, "cpf", f, "--exigir")[0], 64)
            rc, out = self.motor(tema, "alarme", f)
            self.assertEqual((rc, self.fim(out)), (0, "RESULTADO: ALARME — 1 termo(s)"), out)
            self.assertNotIn("CPF", out)

    def test_at008_a_nbc_continua_sem_as_recusas_novas(self):
        t = json.loads(skill("sdd-nbc-review/scripts/tema.json"))
        self.assertFalse(t["recursos"].get("trilha_rigida"))


# ── AT-009 · starter, modo web, guia e contrato ──────────────────────────────────────────────────────────────

class Starter(Base):
    def test_at009_gera_23_skills_e_a_irpf_roda_sem_sdd_bin(self):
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
        skills = {p.parent.name for p in saida.rglob("SKILL.md")}
        self.assertEqual(len(skills), 23, sorted(skills))
        self.assertIn("sdd-irpf-review", skills)
        script = next(p for p in saida.rglob("irpf_review.py"))
        self.projeto("irpf", nome="st")
        shutil.rmtree(self.p / "sdd" / "bin")
        shutil.rmtree(self.p / "sdd" / "kb")
        self.rel.write_text(self.original, encoding="utf-8")
        for args in (("instalar", self.p), ("funil", self.p), ("cpf", self.define, "--exigir"),
                     ("conferir", self.rel, self.define, "--fase", "revisor", "--hoje", "2026-12-29")):
            rc, out, err = self.roda([PYTHON, "-B", script, *args], self.tmp)
            self.assertEqual(rc, 0, out + err)

    def test_at009_modo_web_recomenda_as_tres_e_nao_diz_que_rodou(self):
        t = skill("sdd-define/web/MODO_WEB.md")
        for x in ("sdd-nbc-review", "sdd-rtc-review", "sdd-irpf-review", "antes do Design", "não rodei"):
            self.assertIn(x, t)

    def test_at009_contagem_mapa_e_contrato(self):
        raiz = RAIZ / "scripts" / "starter" / "raiz"
        for f in (raiz / "README.md", raiz / "docs/quickstart.md", raiz / "docs/quickstart.pt-BR.md",
                  RAIZ / "scripts/starter/lista.txt"):
            t = f.read_text(encoding="utf-8")
            self.assertRegex(t, r"\b23\b", f.name)
            self.assertNotRegex(t, r"\b22 skills|\ball 22\b", f.name)
        self.assertEqual((raiz / "README.md").read_text(encoding="utf-8").count("skills/sdd-irpf-review/"), 2)
        for rel in ("docs/verify-gate-contract.md", "docs/pt-BR/verify-gate-contract.md", "docs/pt-BR/guia-do-aluno.md",
                    "docs/cli-conventions.md", "sdd/templates/fragments/VERIFY_GATE.md", "docs/sdd-drive.md",
                    "docs/pt-BR/sdd-drive.md"):
            t = corrido((RAIZ / rel).read_text(encoding="utf-8"))
            self.assertIn("IRPF", t, rel)
            self.assertNotRegex(t, r"NBC (?:or|ou) RTC\b|NBC and RTC\b|NBC e RTC\b", rel)
        self.assertIn("| **Revisão IRPF** |", (RAIZ / "sdd/templates/DEFINE_TEMPLATE.md").read_text(encoding="utf-8"))
        self.assertIn("NBC|RTC|IRPF", (RAIZ / "sdd/WORKFLOW_CONTRACTS.yaml").read_text(encoding="utf-8"))


# ── AT-010 · qual revisão cobre o quê ────────────────────────────────────────────────────────────────────────

class Fronteira(Base):
    def test_at010_cada_skill_aponta_as_outras_duas(self):
        for tema in TEMAS:
            t = skill(f"sdd-{tema}-review/SKILL.md")
            for outra in set(TEMAS) - {tema}:
                self.assertRegex(corrido(t), rf"`/?sdd-{outra}-review`", f"{tema} → {outra}")

    def test_at010_nenhum_texto_diz_que_a_irpf_so_roda_a_mao(self):
        velhos = re.compile(r"ainda não a chama|só quando você pede: sdd-irpf-review|IRPF_REVIEW_\{F\}\.md` \(avulsa, pedida à mão"
                            r"|IRPF[^.|\n]{0,80}\bsó (?:roda|é chamada)[^.|\n]{0,20}à mão|Peça à mão, depois do Define, quando o sistema")
        alvos = [RAIZ / "AGENTS.md.tmpl", RAIZ / "README.md", RAIZ / "README.pt-BR.md"]
        for pasta in (SKILLS, RAIZ / "docs", RAIZ / "sdd" / "templates"):
            alvos += [f for f in pasta.rglob("*") if f.suffix in (".md", ".json", ".yaml") and "semente" not in f.parts]
        for f in alvos:
            achou = velhos.search(f.read_text(encoding="utf-8"))
            self.assertIsNone(achou, f"{f.relative_to(RAIZ)}: {achou and achou.group(0)}")
        irpf = corrido(skill("sdd-irpf-review/SKILL.md"))
        self.assertRegex(irpf, r"`sdd-define` (?:a )?chama")


# ── AT-011 · as recusas novas da RTC e a repetição única ─────────────────────────────────────────────────────

class Rtc(Base):
    def conferir(self, texto: str, fase: str = "revisor") -> tuple:
        self.rel.write_text(texto, encoding="utf-8")
        return self.motor("rtc", "conferir", self.rel, self.define, "--fase", fase, "--hoje", "2026-12-21")

    def test_at011_sem_revisao_nao_ha_achado(self):
        self.projeto("rtc", "sintetico-imobilizado")
        rc, out = self.conferir(self.original)
        self.assertEqual(rc, 0, out)
        a1 = re.search(r"(?ms)^### A1 .*?(?=^### |^## )", self.modelo("rtc")).group(0)
        rc, out = self.conferir(self.original.replace("## Achados\n", "## Achados\n\n" + a1, 1))
        self.assertEqual(rc, 1, out)
        self.assertIn("não traz achado: A1", out)

    def test_at011_id_repetido_reprova_e_nao_se_decide(self):
        self.projeto("rtc")
        a1 = re.search(r"(?ms)^### A1 .*?(?=^### |^## )", self.original).group(0)
        rc, out = self.conferir(self.original.replace(a1, a1 + a1))
        self.assertEqual(rc, 1, out)
        self.assertIn("2 achados com o id A1", out)
        antes = arvore(self.p)
        rc, out = self.registrar("rtc", "aplicar")
        self.assertEqual(rc, 1, out)
        self.assertEqual(arvore(self.p), antes)

    def test_at011_traco_nao_e_nome(self):
        self.projeto("rtc")
        self.rel.write_text(self.original, encoding="utf-8")
        antes = arvore(self.p)
        for quem in ("—", "-", "n/a"):
            rc, out = self.registrar("rtc", "aplicar", quem=quem)
            self.assertEqual(rc, 1, out)
            self.assertEqual(arvore(self.p), antes)
        self.assertEqual(self.registrar("rtc", "aplicar")[0], 0)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at011_destino_por_link_para_fora_nao_grava(self):
        self.projeto("rtc")
        fora = self.tmp / "fora"
        fora.mkdir()
        shutil.rmtree(self.p / "sdd/kb")
        (self.p / "sdd/kb").symlink_to(fora, target_is_directory=True)
        rc, out = self.motor("rtc", "instalar", self.p)
        self.assertNotEqual(rc, 0, out)
        self.assertIn("link", out)
        self.assertEqual(list(fora.iterdir()), [])

    def test_at011_uma_repeticao_so_nas_tres(self):
        for tema in TEMAS:
            with self.subTest(tema=tema):
                t = corrido(skill(f"sdd-{tema}-review/references/procedimento.md"))
                self.assertRegex(t, r"Teto: 1 revisor, mais 1 se o passo 6 ou o 7 mandar despachar de novo")
                self.assertNotRegex(t, r"mais 1 se o passo 7 reprovar")
                self.assertGreaterEqual(len(re.findall(r"se (?:ainda não|já) houve repetição", t)), 2)

    def test_at011_status_da_rtc_com_as_10_etapas(self):
        for nome in ("SKILL.md", "references/procedimento.md", "references/como-falar.md"):
            linhas = [x for x in skill(f"sdd-rtc-review/{nome}").splitlines() if "Revisão RTC: " in x and " 1 Base" in x]
            self.assertTrue(linhas, nome)
            for x in linhas:
                self.assertEqual(re.findall(r"(?:✅|▶️|⬜|⏸️|➖) (\d+) ", x), [str(n) for n in range(1, 11)], f"{nome}: {x}")


if __name__ == "__main__":
    unittest.main()
