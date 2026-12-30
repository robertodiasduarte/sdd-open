"""Contrato do sdd/bin/sdd-drive.sh (DEFINE F14_DRIVE AT-001 a AT-018): o script decide, conta e para; nunca publica.
O script roda de verdade, por subprocess, numa cópia dele com os vizinhos reais; o gate é um comando de fixture."""
from __future__ import annotations

import json
import os
import re
import shutil
import stat
import tempfile
import threading
import time
import types
import unittest

from apoio import BASH, RAIZ, SEM_FCNTL, SEM_SYMLINK, SO_NO_WINDOWS, Sandbox

D = "sdd/features/DEFINE_F.md"
ESTADO = "sdd/reports/progress/DRIVE_F.json"
PROGRESS = "sdd/reports/progress/PROGRESS_F.md"
RELATORIO = "sdd/reports/DRIVE_REPORT_F.md"
MARCADOR = "[NEEDS " + "CLARIFICATION: qual?]"
# As 12 frases são contrato (UX_REVIEW_F14_DRIVE U2): fixas aqui, fora do script que as imprime.
FRASES = {
    "gate-verde": "O teste final passou e os relatórios estão prontos. Nada foi publicado.",
    "simulacao": "Simulação: nada foi executado nem gravado.",
    "orcamento-rodadas": "O teste final continuou vermelho nas rodadas permitidas. Nada foi publicado.",
    "manual-ux": "O teste final precisa da conferência de uma pessoa. Nada foi publicado.",
    "clarificacao-pendente": "O DEFINE ainda tem dúvida aberta, ou uma revisão (governança, NBC, RTC ou IRPF) pendente.",
    "define-invalido": "O DEFINE não tem um teste final válido.",
    "gate-inconclusivo": "O teste final não chegou ao fim: isso não é vermelho e não gastou rodada.",
    "gate-alterado": "O comando do teste final mudou desde o início desta execução.",
    "bloqueio-humano": "A construção parou e precisa de você. Nada foi publicado.",
    "aguardando-sessao": "Esta etapa precisa de uma sessão nova do agente. Nada foi publicado.",
    "estado-invalido": "Não consegui ler onde a execução parou, e não vou adivinhar.",
    "branch-padrao": "O piloto não roda na branch principal: ele precisa de uma frente de trabalho própria.",
}
GOV = "## Technical Context\n\n| Aspect | Value | Notes |\n|---|---|---|\n| **Governança** | N.A. — teste | t |\n\n"


def define(cmd="echo x >> gate.calls; test -f .verde", kind="test", fallback="—", corpo=""):
    return ("# DEFINE: F\n\n" + corpo + "\n" + GOV + "## Verify Gate\n\n```yaml\nverify_gate:\n  kind: " + kind + "\n  cmd: \"" + cmd + "\"\n"
            "  pass_when: \"exit 0\"\n  threshold: \"—\"\n  manual_fallback: \"" + fallback + "\"\n```\n")


# F88: o design-lint passou a exigir as duas seções com dados.
LANDMINES_E_TESTES = "\n## Landmines aplicáveis\n\n| LM | Onde | Resposta |\n|---|---|---|\n| LM-001 | a | x |\n\n## Testing Strategy\n\n| AT | Teste |\n|---|---|\n| AT-001 | t |\n"


def design(arquivos=("a", "b"), acao="Modify", ledger=""):
    linhas = "".join("| %d | `%s` | %s | x | (general) | None |\n" % (k + 1, a, acao) for k, a in enumerate(arquivos))
    return ("# DESIGN: F\n\n## Metadata\n\n| Attribute | Value |\n|---|---|\n| **Status** | Ready for Build |\n\n## Key Decisions\n\n"
            "### Decision 1: x\n\nx\n\n## File Manifest\n\n| # | File | Action | Purpose | Agent / Owner | Dependencies |\n"
            "|---:|---|---|---|---|---|\n" + linhas + "\n**Total Files:** %d\n" % len(arquivos)
            + LANDMINES_E_TESTES + ledger)


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.git(self.r, "symbolic-ref", "HEAD", "refs/heads/frente")
        for s in ("sdd/bin/sdd-drive.sh", "sdd/bin/verify-gate.sh", "sdd/bin/sdd-fluxo.sh", "sdd/bin/design-lint.py",
                  "sdd/bin/revisoes-define.py"):
            self.copia(s, self.r)
        self.escreve(self.r, "sdd/bin/report-lint.py",
                     "import os, sys\nrc = int(open('.lint-rc').read()) if os.path.exists('.lint-rc') else 0\nprint('lint ' + ' '.join(sys.argv[1:]))\nsys.exit(rc)\n"
                     # F88 s3: o design-lint lê do report-lint as funções de camadas; o de mentira sai antes delas
                     + (RAIZ / "sdd/bin/report-lint.py").read_text(encoding="utf-8"))
        self.escreve(self.r, ".gitignore", ".verde\ngate.calls\n.lint-rc\n.rc\nbrief.md\n")
        self.escreve(self.r, D, define())
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design())
        self.commit(self.r)

    def drive(self, *args, env=None):
        return self.roda([BASH, "sdd/bin/sdd-drive.sh", *args], self.r, env)

    def assertParada(self, res, motivo, exitc=20):
        rc, out, err = res
        self.assertEqual(rc, exitc, out + err)
        self.assertIn("motivo: " + motivo, out)
        self.assertIn(FRASES[motivo], out)
        self.assertResultado(out)

    def assertAcao(self, res, acao):
        rc, out, err = res
        self.assertEqual(rc, 10, out + err)
        self.assertRegex(out, r"(?m)^ACAO: %s$" % acao)
        self.assertRegex(out, r"(?m)^rodada: \d+/\d+$")
        self.assertIn("RESULTADO: CONTINUAR", out)

    def estado(self):
        return json.loads((self.r / ESTADO).read_text(encoding="utf-8"))

    def chamadas(self):
        p = self.r / "gate.calls"
        return len(p.read_text(encoding="utf-8").splitlines()) if p.exists() else 0

    def feito(self):
        self.escreve(self.r, PROGRESS, "- [x] a\n- [x] b\n")

    def verde(self):
        self.escreve(self.r, ".verde", "")

    def novo_commit(self, nome="codigo.txt"):
        self.escreve(self.r, nome, "x\n")
        self.git(self.r, "add", nome)
        self.git(self.r, "commit", "-q", "-m", "c")

    def existe(self, rel):
        return (self.r / rel).exists()


class Iniciar(Base):
    def test_grava_o_estado_e_diz_a_1a_acao(self):
        res = self.drive("iniciar", D)
        self.assertAcao(res, "RODADA")
        self.assertIn("rodada: 1/3", res[1])
        self.assertIn("tarefa: 1 de 2 — a", res[1])
        st = self.estado()
        self.assertEqual((st["define"], st["maximo"], st["gates"]), (D, 3, []))
        self.assertEqual(st["inicio"], self.git(self.r, "rev-parse", "HEAD").strip())
        self.assertRegex(st["gate_sha"], r"^[0-9a-f]{64}$")

    def test_json_do_projeto_nao_entra_no_lugar_do_modulo(self):
        self.escreve(self.r, "json.py", "raise SystemExit('sombra')\n")
        self.assertEqual(self.drive("--dry-run", D)[0], 0)

    def test_vizinho_que_cai_sem_motivo_nao_vira_acao(self):
        self.drive("iniciar", D)
        self.escreve(self.r, "sdd/bin/sdd-fluxo.sh", "#!/bin/bash\n# --drive\necho quebrou >&2\nexit 1\n")
        rc, out, err = self.drive("proximo", D)
        self.assertEqual(rc, 2, out + err)
        self.assertNotIn("ACAO:", out)


class Recusas(Base):
    def assertSemEstado(self):
        self.assertFalse(self.existe(ESTADO))

    def test_branch_padrao_pelo_slot_e_pelo_remoto_e_head_destacado(self):
        self.escreve(self.r, "sdd/config.yaml", "project:\n  default_branch: frente\n")
        self.assertParada(self.drive("iniciar", D), "branch-padrao")
        self.assertParada(self.drive("--dry-run", D), "branch-padrao")
        self.assertSemEstado()
        (self.r / "sdd/config.yaml").unlink()
        self.git(self.r, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/frente")
        self.assertParada(self.drive("iniciar", D), "branch-padrao")
        self.git(self.r, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
        self.git(self.r, "checkout", "-q", "--detach")
        res = self.drive("iniciar", D)
        self.assertParada(res, "branch-padrao")
        self.assertIn("HEAD destacado", res[1])
        self.assertSemEstado()

    def test_master_sem_slot_nem_remoto_tambem_e_padrao(self):
        # L7 do ciclo 1
        self.git(self.r, "branch", "-m", "frente", "master")
        self.assertParada(self.drive("iniciar", D), "branch-padrao")

    def test_outra_branch_com_slot_passa(self):
        # o outro lado: o slot de exemplo main não barra a frente
        self.escreve(self.r, "sdd/config.yaml", "project:\n  default_branch: main\n")
        self.assertAcao(self.drive("iniciar", D), "RODADA")

    def test_define_sem_gate_valido(self):
        for texto in ("# DEFINE: F\n\n" + GOV, define(kind="xyz"), define(cmd="N/A (x)")):
            with self.subTest(texto=texto[-80:]):
                self.escreve(self.r, D, texto)
                self.assertParada(self.drive("iniciar", D), "define-invalido")
                self.assertParada(self.drive("--dry-run", D), "define-invalido")
                self.assertSemEstado()

    def test_define_que_nao_existe(self):
        (self.r / D).unlink()
        self.assertParada(self.drive("iniciar", D), "define-invalido")

    def test_duvida_aberta_e_governanca_pendente(self):
        for texto in (define(corpo=MARCADOR), define().replace("N.A. — teste", "pendente")):
            with self.subTest():
                self.escreve(self.r, D, texto)
                self.assertParada(self.drive("iniciar", D), "clarificacao-pendente")
                self.assertSemEstado()

    def test_vizinho_antigo_sai_2_e_nao_acusa_o_define(self):
        for arq, marca in (("sdd/bin/verify-gate.sh", "--checar"), ("sdd/bin/verify-gate.sh", "revisoes-define"), ("sdd/bin/sdd-fluxo.sh", "--drive"),
                           ("sdd/bin/revisoes-define.py", "IRPF")):
            with self.subTest(arq=arq):
                original = (self.r / arq).read_text(encoding="utf-8")
                (self.r / arq).write_text(original.replace(marca, "--outra"), encoding="utf-8")
                for verbo in ("iniciar", "--dry-run", "--resume"):
                    rc, out, err = self.drive(verbo, D)
                    self.assertEqual(rc, 2, out + err)
                    self.assertIn("RESULTADO: FALHA", err)
                    self.assertIn(arq, err)
                    self.assertIn("doctor", err)
                    self.assertNotIn("define-invalido", out + err)
                self.assertSemEstado()
                (self.r / arq).write_text(original, encoding="utf-8")

    def test_uso(self):
        for args in ((), ("xyz",), ("iniciar",), ("iniciar", "sdd/features/OUTRO.md"), ("iniciar", "../DEFINE_F.md"),
                     ("iniciar", D, "--max"), ("iniciar", D, "extra"), ("proximo",), ("bloqueio", D), ("recibo", D, " "),
                     ("aguardar", D, "x"), ("--self-test", "x")):
            with self.subTest(args=args):
                rc, out, err = self.drive(*args)
                self.assertEqual(rc, 64, out + err)
                self.assertIn("RESULTADO: ERRO DE USO", err)

    def test_fora_de_git_sai_64(self):
        fora = self.tmp / "fora"
        fora.mkdir()
        rc, _o, e = self.roda([BASH, self.r / "sdd/bin/sdd-drive.sh", "iniciar", D], fora)
        self.assertEqual(rc, 64, e)

    def test_link_que_sai_do_repositorio_e_recusado(self):
        # R2 da rodada 2
        fora = self.tmp / "fora"
        fora.mkdir()
        import os as _os
        _os.symlink(str(fora), str(self.r / "sdd/reports"))
        rc, out, err = self.drive("iniciar", D)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("aponta para fora do repositório", err)
        self.assertEqual(list(fora.iterdir()), [])

    def test_link_dentro_do_repositorio_passa(self):
        # o outro lado de R2
        (self.r / "outra").mkdir()
        import os as _os
        _os.symlink(str(self.r / "outra"), str(self.r / "sdd/reports"))
        self.escreve(self.r, ".gitignore", ".verde\ngate.calls\n.lint-rc\n.rc\nbrief.md\nsdd/reports\noutra/\n")
        self.commit(self.r)
        self.assertAcao(self.drive("iniciar", D), "RODADA")
        self.assertTrue((self.r / "outra/progress/DRIVE_F.json").is_file())

    def test_define_em_latin1_e_invalido(self):
        # R6 da rodada 2
        (self.r / D).write_bytes(define().encode("utf-8") + b"\nnota\xe7\n")
        self.assertParada(self.drive("iniciar", D), "define-invalido")
        self.assertFalse(self.existe(ESTADO))

    def test_define_em_utf8_com_acento_passa(self):
        # o outro lado de R6
        self.escreve(self.r, D, define(corpo="ação válida"))
        self.assertAcao(self.drive("iniciar", D), "RODADA")

    def test_nao_consegue_gravar_sai_2(self):
        self.escreve(self.r, "sdd/reports", "arquivo no lugar da pasta\n")
        rc, out, err = self.drive("iniciar", D)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("RESULTADO: FALHA", err)


class Simulacao(Base):
    def test_mostra_o_plano_e_nao_grava_nem_roda(self):
        antes = self.git(self.r, "status", "--porcelain", "--ignored")
        res = self.drive("--dry-run", D)
        self.assertParada(res, "simulacao", 0)
        self.assertIn("kind: test", res[1])
        self.assertIn("cmd: echo x >> gate.calls", res[1])
        self.assertEqual(self.git(self.r, "status", "--porcelain", "--ignored"), antes)
        self.assertEqual(self.chamadas(), 0)
        self.assertFalse(self.existe("sdd/reports"))


class Limite(Base):
    def maximo(self, *args):
        self.assertAcao(self.drive("iniciar", D, *args), "RODADA")
        return self.estado()["maximo"]

    def test_flag_slot_e_default(self):
        self.assertEqual(self.maximo(), 3)
        (self.r / ESTADO).unlink()
        self.escreve(self.r, "sdd/config.yaml", "drive:\n  max_rounds: 5\n")
        self.assertEqual(self.maximo(), 5)
        (self.r / ESTADO).unlink()
        self.assertEqual(self.maximo("--max", "2"), 2)

    def test_valor_invalido_sai_64_dizendo_de_onde_veio(self):
        for arg, slot, onde in (("0", None, "--max"), ("x", None, "--max"), (None, "-1", "drive.max_rounds"), (None, "dois", "drive.max_rounds")):
            with self.subTest(arg=arg, slot=slot):
                if slot:
                    self.escreve(self.r, "sdd/config.yaml", "drive:\n  max_rounds: %s\n" % slot)
                rc, out, err = self.drive("iniciar", D, *(("--max", arg) if arg else ()))
                self.assertEqual(rc, 64, out + err)
                self.assertIn(onde, err)
                self.assertFalse(self.existe(ESTADO))


class Proxima(Base):
    def test_sem_design(self):
        (self.r / "sdd/features/DESIGN_F.md").unlink()
        self.git(self.r, "add", "-A")
        self.git(self.r, "commit", "-q", "-m", "c")
        self.assertAcao(self.drive("iniciar", D), "DESIGN")

    def test_design_que_nao_passa_no_lint_volta_ao_design_com_o_motivo(self):
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design().replace("**Total Files:** 2", "**Total Files:** 9"))
        res = self.drive("iniciar", D)
        self.assertAcao(res, "DESIGN")
        self.assertIn("design-lint", res[1])

    def test_so_a_1a_tabela_do_manifest_vira_tarefa(self):
        # M1 do ciclo 2: nos DESIGNs reais, a tabela de responsáveis fica dentro da seção
        texto = design(("a", "b.py")).replace("| 2 | `b.py` |", "| 2 | `b.py` (novo) |")
        texto += "\n### Agent Assignment Rationale\n\n| Agent / Owner | Files Assigned | Why |\n|---|---|---|\n| (general) | todos | x |\n"
        texto += "\n| File | x |\n|---|---|\n| fantasma.py | y |\n"
        self.escreve(self.r, "sdd/features/DESIGN_F.md", texto)
        self.assertAcao(self.drive("iniciar", D), "RODADA")
        self.assertEqual(re.findall(r"(?m)^- \[ \] (.+)$", (self.r / PROGRESS).read_text(encoding="utf-8")), ["a", "b.py"])

    def test_nome_com_crase_no_progress_nao_reabre_a_tarefa(self):
        # L10 do ciclo 2
        self.drive("iniciar", D)
        self.escreve(self.r, PROGRESS, "- [x] `a`\n- [x] b\n")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_revisao_exigida_sem_registro_e_com_high_aberto(self):
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("a", "b", "c"), "Create"))
        res = self.drive("iniciar", D)
        self.assertAcao(res, "REVISAO_DESIGN")
        led = "\n## Advisor Ledger\n\n| # | Nota | Severidade | Veredito |\n|---|---|---|---|\n| H1 | x | HIGH | %s |\n"
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("a", "b", "c"), "Create", led % "aberta"))
        self.assertAcao(self.drive("proximo", D), "REVISAO_DESIGN")
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("a", "b", "c"), "Create", led % "APLICADA"))
        self.assertAcao(self.drive("proximo", D), "RODADA")

    def test_saida_64_com_linha_parar_nao_vira_design(self):
        # L2 do ciclo 2
        self.drive("iniciar", D)
        self.escreve(self.r, "sdd/bin/sdd-fluxo.sh", "#!/bin/bash\n# --drive\necho 'PARAR: x'\nexit 64\n")
        rc, out, err = self.drive("proximo", D)
        self.assertEqual(rc, 2, out + err)

    def test_saida_64_do_seguir_nao_vira_design(self):
        self.drive("iniciar", D)
        self.escreve(self.r, "sdd/bin/sdd-fluxo.sh", "#!/bin/bash\n# --drive\nexit 64\n")
        rc, out, err = self.drive("proximo", D)
        self.assertEqual(rc, 2, out + err)
        self.assertNotIn("ACAO: DESIGN", out)
        self.assertNotIn("Traceback", err)

    def test_tarefa_i_de_n_e_verificar_quando_acaba(self):
        self.drive("iniciar", D)
        self.escreve(self.r, PROGRESS, "- [x] a\n- [ ] b\n")
        res = self.drive("proximo", D)
        self.assertAcao(res, "RODADA")
        self.assertIn("tarefa: 2 de 2 — b", res[1])
        self.feito()
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_semeia_e_acrescenta_linha_nova_do_manifest(self):
        self.drive("iniciar", D)
        self.assertEqual((self.r / PROGRESS).read_text(encoding="utf-8").split("\n")[2:4], ["- [ ] a", "- [ ] b"])
        self.escreve(self.r, PROGRESS, "- [x] a · sha 123\n- [x] b\n")
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("a", "b", "c")))
        res = self.drive("proximo", D)
        self.assertAcao(res, "RODADA")
        self.assertIn("tarefa: 3 de 3 — c", res[1])
        self.assertEqual((self.r / PROGRESS).read_text(encoding="utf-8").count("- [ ]"), 1, "linha já feita não volta")

    def test_linha_nova_com_nome_que_e_prefixo_de_outra_ainda_entra(self):
        # L6 do ciclo 1: `x` existe no manifest, e `x y.md` já está no PROGRESS
        self.drive("iniciar", D)
        self.escreve(self.r, PROGRESS, "- [x] x y.md\n- [x] a — feito\n")
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("x", "a")))
        res = self.drive("proximo", D)
        self.assertAcao(res, "RODADA")
        self.assertIn("tarefa: 3 de 3 — x", res[1])

    def test_progress_ou_manifest_sem_linhas(self):
        # R4 da rodada 4: o manifest sem linha reprova no design-lint, e a resposta é voltar ao DESIGN, com o motivo
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(()))
        res = self.drive("iniciar", D)
        self.assertAcao(res, "DESIGN")
        self.assertIn("design-lint", res[1])
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design())
        self.escreve(self.r, PROGRESS, "só texto\n")
        res = self.drive("proximo", D)
        self.assertParada(res, "estado-invalido")
        self.assertIn(PROGRESS, res[1])

    def test_sem_subagente_a_retomada_tambem_conta_a_repeticao(self):
        # R2 da rodada 1: aguardar, sessão nova, --resume, a mesma tarefa, para sempre
        self.drive("iniciar", D)
        self.escreve(self.r, "brief.md", "x\n")
        self.assertEqual(self.drive("aguardar", D, "executor-drive", "brief.md")[0], 40)
        self.assertAcao(self.drive("--resume", D), "RODADA")
        self.assertEqual(self.drive("aguardar", D, "executor-drive", "brief.md")[0], 40)
        self.assertAcao(self.drive("--resume", D), "RODADA")
        self.assertEqual(self.drive("aguardar", D, "executor-drive", "brief.md")[0], 40)
        self.assertParada(self.drive("--resume", D), "bloqueio-humano")

    def test_retomada_depois_do_bloqueio_recomeca_a_conta(self):
        # o outro lado de R2: quem resolveu o bloqueio não fica preso
        self.drive("iniciar", D)
        self.drive("proximo", D)
        self.drive("proximo", D)
        self.assertParada(self.drive("proximo", D), "bloqueio-humano")
        self.assertAcao(self.drive("--resume", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA")

    def test_brief_ja_no_destino_para_em_40(self):
        # R5 da rodada 1, rebatido: o caminho que a skill usa
        self.drive("iniciar", D)
        self.escreve(self.r, "sdd/reports/briefs/BRIEF_executor-drive_F.md", "x\n")
        res = self.drive("aguardar", D, "executor-drive", "sdd/reports/briefs/BRIEF_executor-drive_F.md")
        self.assertParada(res, "aguardando-sessao", 40)

    def test_anotacao_nova_nao_zera_a_repeticao(self):
        # R1 da rodada 2: o executor anota um erro diferente a cada volta, sem que nada ande
        self.drive("iniciar", D)
        self.escreve(self.r, PROGRESS, "- [ ] a — falhou X\n- [ ] b\n")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.escreve(self.r, PROGRESS, "- [ ] a — falhou Y\n- [ ] b\n")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.escreve(self.r, PROGRESS, "- [ ] a — falhou Z\n- [ ] b\n")
        self.assertParada(self.drive("proximo", D), "bloqueio-humano")

    def test_tarefa_que_anda_zera_a_repeticao_mesmo_sem_commit(self):
        # o outro lado de R1: marcar [x] muda a posição
        self.drive("iniciar", D)
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.escreve(self.r, PROGRESS, "- [x] a\n- [ ] b\n")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA")

    def test_anotacao_de_erro_no_progress_nao_cria_tarefa(self):
        # R8 da rodada 1
        self.drive("iniciar", D)
        self.escreve(self.r, PROGRESS, "- [ ] a: falhou o teste X\n- [x] b — feito\n")
        res = self.drive("proximo", D)
        self.assertIn("tarefa: 2 de 2 — a: falhou o teste X", res[1])

    def test_3a_repeticao_para_e_mudanca_de_head_zera(self):
        self.drive("iniciar", D)
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.novo_commit()  # andou
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA")
        res = self.drive("proximo", D)
        self.assertParada(res, "bloqueio-humano")
        self.assertIn("tarefa: 1 de 2 — a", res[1])
        self.assertAcao(self.drive("--resume", D), "RODADA")
        self.assertAcao(self.drive("proximo", D), "RODADA", )


class Verificar(Base):
    def pronto(self, *args):
        self.drive("iniciar", D, *args)
        self.feito()

    def test_log_com_o_comando_primeiro_e_o_exit_real(self):
        self.pronto()
        res = self.drive("verificar", D)
        self.assertAcao(res, "CORRIGIR")
        self.assertIn("restam 2 rodada(s)", res[1])
        log = (self.r / "sdd/reports/evidence/F/DRIVE-gate-r1.log").read_text(encoding="utf-8").split("\n")
        self.assertTrue(log[0].startswith("$ verify-gate.sh"))
        self.assertEqual(log[-2], "[exit=2]")
        g = self.estado()["gates"][0]
        self.assertEqual((g["exit"], g["rodada"], g["commit"]), (2, 1, self.git(self.r, "rev-parse", "HEAD").strip()))
        self.assertEqual(self.chamadas(), 1)

    def test_verde_vai_para_avaliar_e_gate_rodou_pelo_script(self):
        self.pronto()
        self.verde()
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")
        self.assertEqual(self.chamadas(), 1)

    def test_tarefa_pendente_nao_roda_o_gate(self):
        self.drive("iniciar", D)
        self.assertAcao(self.drive("verificar", D), "RODADA")
        self.assertEqual(self.chamadas(), 0)

    def test_sem_mudanca_de_codigo_nao_roda_de_novo_nem_gasta(self):
        self.pronto()
        self.drive("verificar", D)
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.escreve(self.r, "sdd/reports/x.md", "doc\n")
        self.git(self.r, "add", "sdd/reports/x.md")
        self.git(self.r, "commit", "-q", "-m", "só documento")
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.assertEqual(self.chamadas(), 1)
        self.novo_commit()
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.assertEqual(self.chamadas(), 2, "commit de código roda de novo")
        self.assertEqual(len(self.estado()["gates"]), 2)

    def test_sujo_fora_dos_documentos_vira_commitar(self):
        self.pronto()
        for rel, adiciona in (("src/novo.py", False), ("sdd/bin/report-lint.py", False)):
            with self.subTest(rel=rel):
                self.escreve(self.r, rel, "x\n")
                res = self.drive("verificar", D)
                self.assertAcao(res, "COMMITAR")
                self.assertIn("   - " + rel, res[1])
                self.assertEqual(self.chamadas(), 0)
                self.git(self.r, "add", rel)
                self.git(self.r, "commit", "-q", "-m", "c")

    def test_rename_de_codigo_para_pasta_de_documento_vira_commitar(self):
        # M2 do ciclo 1: tirar código do lugar é mudança de código, mesmo com o nome novo em sdd/reports/
        self.novo_commit()
        self.pronto()
        self.git(self.r, "mv", "codigo.txt", "sdd/reports/codigo.txt")
        res = self.drive("verificar", D)
        self.assertAcao(res, "COMMITAR")
        self.assertIn("   - codigo.txt", res[1])
        self.assertEqual(self.chamadas(), 0)

    def test_rename_commitado_para_documento_nao_conta_como_so_documento(self):
        # H1 do ciclo 2, regressão do conserto de M2: o commit que a própria ação pede apagava o sinal
        self.novo_commit()
        self.pronto()
        self.verde()
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")
        self.git(self.r, "mv", "codigo.txt", "sdd/reports/codigo.txt")
        self.assertAcao(self.drive("verificar", D), "COMMITAR")
        self.git(self.r, "commit", "-q", "-m", "tira o código do lugar")
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_rename_commitado_depois_do_vermelho_roda_o_gate(self):
        self.novo_commit()
        self.pronto()
        self.drive("verificar", D)
        self.git(self.r, "mv", "codigo.txt", "sdd/reports/codigo.txt")
        self.git(self.r, "commit", "-q", "-m", "tira o código do lugar")
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.assertEqual(self.chamadas(), 2)

    def test_rename_commitado_de_documento_para_codigo_roda_o_gate(self):
        self.escreve(self.r, "sdd/reports/x.py", "x\n")
        self.commit(self.r)
        self.pronto()
        self.verde()
        self.drive("verificar", D)
        self.git(self.r, "mv", "sdd/reports/x.py", "x.py")
        self.git(self.r, "commit", "-q", "-m", "vira código")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_rename_commitado_so_entre_documentos_mantem_o_verde(self):
        # o outro lado
        self.escreve(self.r, "sdd/reports/x.md", "x\n")
        self.commit(self.r)
        self.pronto()
        self.verde()
        self.drive("verificar", D)
        (self.r / "sdd/reviews").mkdir()
        self.git(self.r, "mv", "sdd/reports/x.md", "sdd/reviews/x.md")
        self.git(self.r, "commit", "-q", "-m", "documento")
        self.assertAcao(self.drive("proximo", D), "AVALIAR_E_RELATAR")

    def test_rename_na_2a_coluna_acusa_o_nome_inteiro(self):
        # L3 do ciclo 2: git add -N deixa o rename na coluna da árvore
        self.novo_commit("a.p")
        self.pronto()
        self.git(self.r, "rm", "-q", "--cached", "a.p")
        (self.r / "a.p").rename(self.r / "b.p")
        self.git(self.r, "add", "-N", "b.p")
        res = self.drive("verificar", D)
        self.assertAcao(res, "COMMITAR")
        self.assertEqual(self.chamadas(), 0)

    def test_script_em_pasta_de_documento_conta_como_codigo(self):
        # M2 do ciclo 3: o gate pode estar lá; .md segue sendo documento
        self.escreve(self.r, "sdd/reports/gate.sh", "exit 0\n")
        self.commit(self.r)
        self.pronto()
        self.verde()
        self.drive("verificar", D)
        self.escreve(self.r, "sdd/reports/gate.sh", "exit 1\n")
        res = self.drive("verificar", D)
        self.assertAcao(res, "COMMITAR")
        self.assertIn("sdd/reports/gate.sh", res[1])
        self.git(self.r, "add", "sdd/reports/gate.sh")
        self.git(self.r, "commit", "-q", "-m", "muda o gate")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_ponteiro_de_submodule_com_ignore_all_nao_passa(self):
        # M1 do ciclo 3: o .gitmodules viaja com o repositório
        lib = self.repo("lib")
        self.escreve(lib, "l.txt", "1\n")
        self.commit(lib)
        v1 = self.git(lib, "rev-parse", "HEAD").strip()
        self.escreve(lib, "l.txt", "2\n")
        self.commit(lib)
        self.git(self.r, "-c", "protocol.file.allow=always", "submodule", "--quiet", "add", str(lib), "sub")
        self.git(self.r / "sub", "checkout", "-q", v1)
        self.git(self.r, "add", "sub")
        self.git(self.r, "config", "-f", ".gitmodules", "submodule.sub.ignore", "all")
        self.commit(self.r)
        self.pronto()
        self.verde()
        self.drive("verificar", D)
        self.git(self.r / "sub", "checkout", "-q", "master" if self.git(lib, "symbolic-ref", "--short", "HEAD").strip() == "master" else "main")
        self.assertAcao(self.drive("verificar", D), "COMMITAR")
        self.git(self.r, "add", "-f", "sub")
        self.git(self.r, "commit", "-q", "-m", "ponteiro")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_rename_entre_pastas_de_documento_nao_trava(self):
        # o outro lado
        self.escreve(self.r, "sdd/reports/x.md", "doc\n")
        self.commit(self.r)
        self.pronto()
        (self.r / "sdd/reviews").mkdir()
        self.git(self.r, "mv", "sdd/reports/x.md", "sdd/reviews/x.md")
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.assertEqual(self.chamadas(), 1)

    def test_proximo_ve_codigo_sem_commit_depois_do_verde_e_do_vermelho(self):
        # R3 da rodada 1
        self.pronto()
        self.drive("verificar", D)
        self.escreve(self.r, "src/conserto.py", "x\n")
        self.assertAcao(self.drive("proximo", D), "COMMITAR")
        (self.r / "src/conserto.py").unlink()
        self.verde()
        self.novo_commit()
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")
        self.escreve(self.r, "src/a.py", "x\n")
        self.assertAcao(self.drive("proximo", D), "COMMITAR")

    def test_proximo_nao_liga_para_documento_sujo(self):
        # o outro lado de R3
        self.pronto()
        self.verde()
        self.drive("verificar", D)
        self.escreve(self.r, "sdd/reviews/X.md", "x\n")
        self.assertAcao(self.drive("proximo", D), "AVALIAR_E_RELATAR")

    def test_documento_nao_rastreado_nao_trava(self):
        self.pronto()
        self.escreve(self.r, "sdd/reviews/X.md", "x\n")
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.assertEqual(self.chamadas(), 1)

    def stub_gate(self):
        p = self.r / "sdd/bin/verify-gate.sh"
        (self.r / "sdd/bin/verify-gate-real.sh").write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
        p.write_text('#!/bin/bash\n# --checar · revisoes-define\ncase "$1" in --print|--checar) exec bash "$(dirname "$0")/verify-gate-real.sh" "$@" ;; esac\n'
                     'echo x >> gate.calls\nexit "$(cat .rc)"\n', encoding="utf-8")
        self.commit(self.r)

    def test_exits_que_nao_gastam_rodada(self):
        self.stub_gate()
        self.pronto()
        for codigo, motivo in ((3, "gate-inconclusivo"), (127, "gate-inconclusivo"), (1, "gate-inconclusivo"), (4, "manual-ux"),
                               (5, "clarificacao-pendente"), (64, "define-invalido")):
            with self.subTest(codigo=codigo):
                self.escreve(self.r, ".rc", str(codigo))
                self.assertParada(self.drive("verificar", D), motivo)
                self.assertAcao(self.drive("--resume", D), "VERIFICAR")
        st = self.estado()
        self.assertEqual(len(st["gates"]), 6)
        self.assertNotIn(2, [g["exit"] for g in st["gates"]])
        self.assertEqual(len(list((self.r / "sdd/reports/evidence/F").glob("DRIVE-gate-r*.log"))), 6, "nenhum log sobrescrito")

    def test_parada_de_conferencia_nao_fica_presa_depois_de_resolver(self):
        # L2 do ciclo 1: só o que veio do teste final espera o --resume
        self.drive("iniciar", D)
        self.feito()
        self.escreve(self.r, D, define(corpo=MARCADOR))
        self.assertParada(self.drive("proximo", D), "clarificacao-pendente")
        self.escreve(self.r, D, define())
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_parada_do_gate_aparece_no_proximo_ate_o_resume(self):
        self.stub_gate()
        self.pronto()
        self.escreve(self.r, ".rc", "3")
        self.drive("verificar", D)
        self.assertParada(self.drive("proximo", D), "gate-inconclusivo")
        self.assertAcao(self.drive("--resume", D), "VERIFICAR")

    def test_limite(self):
        self.pronto("--max", "2")
        self.assertAcao(self.drive("verificar", D), "CORRIGIR")
        self.novo_commit()
        self.assertParada(self.drive("verificar", D), "orcamento-rodadas")
        self.assertEqual(self.chamadas(), 2)
        self.novo_commit("outro.txt")
        for verbo in ("proximo", "verificar", "concluir"):
            with self.subTest(verbo=verbo):
                self.assertParada(self.drive(verbo, D), "orcamento-rodadas")
        self.assertEqual(self.chamadas(), 2, "o limite barra por script")
        res = self.drive("--resume", D)
        self.assertParada(res, "orcamento-rodadas")
        self.verde()
        self.assertAcao(self.drive("--resume", D, "--max", "3"), "VERIFICAR")
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")


class CommitDuranteOGate(Base):
    """H1 e M1 do ciclo 1: o gate prova o que existia quando começou."""

    def setUp(self):
        super().setUp()
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; sleep 2; test -f .verde"))
        self.commit(self.r)
        self.drive("iniciar", D)
        self.feito()
        self.verde()

    def espera_acabar(self):
        for _ in range(100):
            if not self.existe("sdd/reports/progress/DRIVE_F.lock"):
                return
            time.sleep(0.1)
        self.fail("o teste final do fundo não terminou")

    def gate_comecou(self):
        for _ in range(100):
            if self.chamadas():
                return
            time.sleep(0.05)
        self.fail("o gate não começou")

    def test_commit_de_codigo_no_meio_nao_ganha_o_verde(self):
        testado = self.git(self.r, "rev-parse", "HEAD").strip()
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.gate_comecou()
        self.novo_commit()
        self.espera_acabar()
        self.assertEqual(self.estado()["gates"][-1]["commit"], testado)
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")
        self.assertEqual(self.chamadas(), 2)

    def test_commit_so_de_documento_no_meio_mantem_o_verde(self):
        # o outro lado
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.gate_comecou()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.git(self.r, "add", "sdd/reports/BUILD_REPORT_F.md")
        self.git(self.r, "commit", "-q", "-m", "relatório")
        self.espera_acabar()
        self.assertParada(self.drive("concluir", D), "gate-verde", 0)

    def test_troca_de_comando_no_meio_nao_vale_o_gate_que_nao_rodou(self):
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.gate_comecou()
        self.escreve(self.r, D, define(cmd="false"))
        # R5 da rodada 2: com o gate rodando, o --resume não grava nada, nem o aceite
        self.assertAcao(self.drive("--resume", D, "--aceitar-gate-novo"), "ESPERAR")
        self.espera_acabar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.assertParada(self.drive("concluir", D), "gate-alterado")
        self.assertAcao(self.drive("--resume", D, "--aceitar-gate-novo"), "VERIFICAR")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")

    def test_verde_com_arquivo_novo_lista_o_arquivo(self):
        # R4 da rodada 2: a frase fixa perdia a lista que a ação pede
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; echo y > coverage.xml"))
        self.commit(self.r)
        (self.r / ESTADO).unlink()
        self.drive("iniciar", D)
        self.feito()
        res = self.drive("verificar", D)
        self.assertAcao(res, "COMMITAR")
        self.assertIn("   - coverage.xml", res[1])
        self.assertIn("O teste final passou", res[1])

    def test_a_variavel_no_ambiente_de_quem_chama_nao_abre_a_trava(self):
        # L11 do ciclo 2: só o filho do --fundo herda
        self.git(self.r, "rev-parse", "HEAD")
        self.escreve(self.r, PROGRESS, "- [ ] a\n- [x] b\n")
        self.assertAcao(self.drive("verificar", D, env=dict(self.env, SDD_DRIVE_TRAVA_HERDADA="1")), "RODADA")
        self.assertEqual(self.chamadas(), 0)

    def test_vermelho_com_commit_no_meio_diz_o_log_e_a_rodada(self):
        # L13 do ciclo 2
        (self.r / ".verde").unlink()
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.gate_comecou()
        self.novo_commit()
        self.espera_acabar()
        self.assertEqual(self.estado()["gates"][-1]["exit"], 2)
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_a_variavel_do_fundo_nao_chega_ao_gate(self):
        # M3 do ciclo 1: a suíte de um projeto pode exercitar este script
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; test -z $SDD_DRIVE_TRAVA_HERDADA && test -f .verde"))
        self.commit(self.r)
        (self.r / ESTADO).unlink()
        self.drive("iniciar", D)
        self.feito()
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.espera_acabar()
        self.assertEqual(self.estado()["gates"][-1]["exit"], 0, (self.r / "sdd/reports/evidence/F/DRIVE-gate-r1.log").read_text(encoding="utf-8"))


class Gravacao(Base):
    """CI Windows no 682fc60: o --resume respondeu COMMITAR por um .drive-* que sobrou. No Windows, trocar um arquivo que
    outro processo tem aberto falha (o fim do --fundo grava o estado depois de soltar a trava), e o temporário ficava."""

    DOC = (".md", ".json", ".lock")

    def gravador(self, **troca):
        fonte = (RAIZ / "sdd/bin/sdd-drive.sh").read_text(encoding="utf-8")
        corpo = re.search(r"(?ms)^def gravar_atomico\(.*?(?=^\S)", fonte).group(0)
        erros = []
        falso = types.SimpleNamespace(**{n: getattr(os, n) for n in ("path", "makedirs", "fdopen", "replace", "remove", "name")})
        for n, v in troca.items():
            setattr(falso, n, v)
        g = dict(os=falso, tempfile=tempfile, time=types.SimpleNamespace(sleep=lambda s: None), falha=erros.append)
        exec(corpo, g)
        return g["gravar_atomico"], erros

    def temporarios(self):
        return sorted(x.name for x in self.r.rglob(".drive-*"))

    def test_troca_que_falha_nao_deixa_temporario(self):
        self.drive("iniciar", D)
        rel = self.r / "sdd/reports/DRIVE_REPORT_F.md"
        if rel.exists():
            rel.unlink()
        rel.mkdir()   # trocar um arquivo por uma pasta falha em todo sistema
        rc, out, err = self.drive("bloqueio", D, "falta a chave")
        self.assertEqual(rc, 2, out + err)
        self.assertIn("não consegui gravar", out + err)
        self.assertEqual(self.temporarios(), [])

    def test_nome_do_temporario_e_de_documento(self):
        # o temporário de um drive morto (ou gravando agora) não pode contar como código
        for nome in ("DRIVE_F.json", "DRIVE_REPORT_F.md"):
            with self.subTest(nome=nome):
                visto = []
                grava, erros = self.gravador(replace=lambda t, c: (visto.append(t), os.replace(t, c)))
                grava(str(self.r / "sdd/reports/progress" / nome), "x\n")
                self.assertEqual(erros, [])
                self.assertTrue(visto[0].endswith(self.DOC), visto)

    def test_sobra_com_nome_de_documento_nao_trava_o_proximo(self):
        self.drive("iniciar", D)
        self.feito()
        self.escreve(self.r, "sdd/reports/progress/.drive-abcdefgh.json", "{")
        self.escreve(self.r, "sdd/reports/progress/DRIVE_F.4242.lock", "4242")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_arquivo_estranho_na_pasta_continua_codigo(self):
        self.drive("iniciar", D)
        self.feito()
        self.escreve(self.r, "sdd/reports/progress/.drive-gate.sh", "true\n")
        self.assertAcao(self.drive("proximo", D), "COMMITAR")

    def test_no_windows_a_troca_ocupada_e_tentada_de_novo(self):
        tentativas = []

        def ocupado(t, c):
            tentativas.append(t)
            if len(tentativas) < 4:
                raise PermissionError(13, "em uso")
            os.replace(t, c)
        alvo = self.r / "sdd/reports/progress/DRIVE_F.json"
        grava, erros = self.gravador(name="nt", replace=ocupado)
        grava(str(alvo), "novo\n")
        self.assertEqual((erros, len(tentativas)), ([], 4))
        self.assertEqual(alvo.read_text(encoding="utf-8"), "novo\n")

    def test_a_troca_desiste_e_limpa(self):
        def nunca(t, c):
            raise PermissionError(13, "em uso")
        for sistema in ("nt", "posix"):
            with self.subTest(sistema=sistema):
                grava, erros = self.gravador(name=sistema, replace=nunca)
                grava(str(self.r / "sdd/reports/progress/DRIVE_F.json"), "x\n")
                self.assertEqual(len(erros), 1)
                self.assertEqual(self.temporarios(), [])

    def test_nome_da_trava_em_preparo_e_de_documento(self):
        fonte = (RAIZ / "sdd/bin/sdd-drive.sh").read_text(encoding="utf-8")
        corpo = re.search(r"(?ms)^def pega_trava\(.*?(?=^\S)", fonte).group(0)
        visto = []

        def liga(t, c):
            visto.append(t)
            os.link(t, c)
        falso = types.SimpleNamespace(path=os.path, makedirs=os.makedirs, getpid=os.getpid, link=liga, remove=os.remove)
        alvo = str(self.r / "sdd/reports/progress/DRIVE_F.lock")
        g = dict(os=falso, open=open, trava=lambda p: alvo, falha=self.fail)
        exec(corpo, g)
        self.assertTrue(g["pega_trava"](types.SimpleNamespace(feature="F", p=lambda r: str(self.r / r))))
        self.assertTrue(visto[0].endswith(".lock"), visto)

    @unittest.skipUnless(*SO_NO_WINDOWS)
    def test_estado_aberto_por_outro_processo(self):
        self.drive("iniciar", D)
        f = open(str(self.r / ESTADO), encoding="utf-8")
        t = threading.Timer(4.0, f.close)
        t.start()
        self.addCleanup(t.cancel)
        rc, out, err = self.drive("bloqueio", D, "falta a chave")
        self.assertIn("motivo: bloqueio-humano", out, out + err)
        self.assertEqual(self.temporarios(), [])


class SegundoPlano(Base):
    def setUp(self):
        super().setUp()
        # F16W2: gate de 5 s (era 2): no Git Bash do Windows só a partida do drive leva ~2,3 s, e o "não espera o gate"
        # precisa de folga entre a partida e o fim do gate
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; sleep 5; test -f .verde"))
        self.commit(self.r)
        self.drive("iniciar", D)
        self.feito()

    def espera_acabar(self):
        for _ in range(300):
            if not self.existe("sdd/reports/progress/DRIVE_F.lock"):
                return
            time.sleep(0.1)
        self.fail("o teste final do fundo não terminou")

    def test_fundo_devolve_na_hora_e_o_resultado_chega_pelo_proximo(self):
        self.verde()
        inicio = time.time()
        res = self.drive("verificar", D, "--fundo")
        self.assertAcao(res, "ESPERAR")
        self.assertLess(time.time() - inicio, 4.5, "não pode esperar o gate")
        self.assertAcao(self.drive("proximo", D), "ESPERAR")
        self.assertAcao(self.drive("verificar", D), "ESPERAR")
        self.espera_acabar()
        self.assertAcao(self.drive("proximo", D), "AVALIAR_E_RELATAR")
        self.assertEqual(self.chamadas(), 1, "2ª chamada não abre outro gate")

    def test_duas_chamadas_juntas_rodam_um_gate_so(self):
        import subprocess
        procs = [subprocess.Popen([BASH, "sdd/bin/sdd-drive.sh", "verificar", D], cwd=str(self.r), env=self.env, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                  stdin=subprocess.DEVNULL) for _ in range(2)]
        saidas = [p.communicate()[0].decode("utf-8", "replace") for p in procs]
        self.assertEqual(self.chamadas(), 1, saidas)
        self.assertTrue(any("ACAO: ESPERAR" in s for s in saidas), saidas)
        self.assertEqual(len(self.estado()["gates"]), 1)

    def test_trava_com_pid_invalido_se_libera(self):
        # L16 do ciclo 2
        self.escreve(self.r, "sdd/reports/progress/DRIVE_F.lock", "-1")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_trava_viva_cita_o_arquivo(self):
        import os as _os
        self.escreve(self.r, "sdd/reports/progress/DRIVE_F.lock", str(_os.getpid()))
        res = self.drive("proximo", D)
        self.assertAcao(res, "ESPERAR")
        self.assertIn("DRIVE_F.lock", res[1])

    def test_trava_com_numero_enorme_se_libera(self):
        # L8 do ciclo 3
        self.escreve(self.r, "sdd/reports/progress/DRIVE_F.lock", "9" * 20)  # montado aqui: o publish-gate reprova 11+ dígitos em arquivo
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_trava_de_processo_morto_se_libera(self):
        self.escreve(self.r, "sdd/reports/progress/DRIVE_F.lock", "999999")
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")
        self.assertFalse(self.existe("sdd/reports/progress/DRIVE_F.lock"))

    def test_bloqueio_gravado_durante_o_gate_segura(self):
        # R9 da rodada 1
        self.verde()
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.assertParada(self.drive("bloqueio", D, "falta a chave"), "bloqueio-humano")
        self.espera_acabar()
        self.assertEqual(self.estado()["motivo"], "bloqueio-humano")
        self.assertParada(self.drive("proximo", D), "bloqueio-humano")
        self.assertEqual(len(self.estado()["gates"]), 1, "o resultado do gate não se perde")
        self.assertAcao(self.drive("--resume", D), "AVALIAR_E_RELATAR")

    def test_trava_nasce_com_o_pid_sem_janela_vazia(self):
        # R10 da rodada 1: o arquivo só aparece já preenchido
        import subprocess
        p = subprocess.Popen([BASH, "sdd/bin/sdd-drive.sh", "verificar", D], cwd=str(self.r), env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                             stdin=subprocess.DEVNULL)
        vistos = set()
        trava = self.r / "sdd/reports/progress/DRIVE_F.lock"
        while p.poll() is None:
            try:
                vistos.add(trava.read_text(encoding="utf-8"))
            except OSError:
                pass
        self.assertNotIn("", vistos)
        self.assertTrue(vistos, "a trava precisa ter existido")
        self.assertEqual(list((self.r / "sdd/reports/progress").glob("DRIVE_F.[0-9]*.lock")), [], "nada sobra")

    def test_recibo_gravado_durante_o_gate_nao_se_perde(self):
        self.verde()
        self.assertAcao(self.drive("verificar", D, "--fundo"), "ESPERAR")
        self.assertEqual(self.drive("recibo", D, "decidi x")[0], 0)
        self.espera_acabar()
        st = self.estado()
        self.assertEqual(st["recibos"], ["decidi x"])
        self.assertEqual(len(st["gates"]), 1)


class ImpressaoDigital(Base):
    def test_cmd_alterado_para_em_todo_verbo_sem_rodar(self):
        self.drive("iniciar", D)
        self.feito()
        self.escreve(self.r, D, define(cmd="true"))
        for verbo in ("proximo", "verificar", "concluir", "--resume"):
            with self.subTest(verbo=verbo):
                res = self.drive(verbo, D)
                self.assertParada(res, "gate-alterado")
                self.assertIn("antes: echo x", res[1])
                self.assertIn("agora: true", res[1])
        self.assertEqual(self.chamadas(), 0)

    def test_checklist_do_manual_tambem_conta(self):
        self.escreve(self.r, D, define(cmd="N/A (manual-ux)", kind="manual-ux", fallback="Eu abri A"))
        self.commit(self.r)
        self.drive("iniciar", D)
        self.escreve(self.r, D, define(cmd="N/A (manual-ux)", kind="manual-ux", fallback="Eu abri B"))
        self.assertParada(self.drive("proximo", D), "gate-alterado")

    def test_mudanca_fora_do_bloco_nao_para(self):
        self.drive("iniciar", D)
        self.escreve(self.r, D, define(corpo="uma nota nova"))
        self.assertAcao(self.drive("proximo", D), "RODADA")

    def test_outro_campo_do_bloco_diz_qual_mudou(self):
        # L5 do ciclo 1: o comando igual não pode ser dito como comando mudado
        self.drive("iniciar", D)
        self.escreve(self.r, D, define().replace('threshold: "—"', 'threshold: "0.9"'))
        res = self.drive("proximo", D)
        self.assertParada(res, "gate-alterado")
        self.assertIn("O comando é igual; mudou outro campo do bloco", res[1])
        self.assertIn("threshold:  0.9", res[1])

    def test_troca_aceita_de_outro_campo_diz_qual(self):
        # R4 da rodada 1
        self.drive("iniciar", D)
        self.escreve(self.r, D, define().replace('threshold: "—"', 'threshold: "0.1"'))
        self.drive("--resume", D, "--aceitar-gate-novo")
        self.assertIn("threshold: 0.1", (self.r / RELATORIO).read_text(encoding="utf-8"))

    def test_troca_aceita_entra_no_relatorio_na_hora(self):
        # L4 do ciclo 1
        self.drive("iniciar", D)
        self.escreve(self.r, D, define(cmd="true"))
        self.drive("--resume", D, "--aceitar-gate-novo")
        texto = (self.r / RELATORIO).read_text(encoding="utf-8")
        self.assertIn("para `true`", texto)

    def test_aceitar_invalida_o_verde_antigo(self):
        self.drive("iniciar", D)
        self.feito()
        self.verde()
        self.drive("verificar", D)
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; test -f .outro"))
        self.commit(self.r)
        self.assertAcao(self.drive("--resume", D, "--aceitar-gate-novo"), "VERIFICAR")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")
        rel = (self.r / RELATORIO)
        self.drive("recibo", D, "x")
        texto = rel.read_text(encoding="utf-8")
        self.assertIn("test -f .verde", texto)
        self.assertIn("test -f .outro", texto)

    def test_aceitar_depois_de_vermelho_roda_no_mesmo_head(self):
        self.drive("iniciar", D)
        self.feito()
        self.drive("verificar", D)
        self.assertEqual(self.chamadas(), 1)
        self.escreve(self.r, D, define(cmd="echo x >> gate.calls; true"))
        self.commit(self.r)
        self.git(self.r, "reset", "-q", "--soft", "HEAD~1")
        self.git(self.r, "commit", "-q", "-m", "mesmo conteúdo")
        self.assertAcao(self.drive("--resume", D, "--aceitar-gate-novo"), "VERIFICAR")
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")
        self.assertEqual(self.chamadas(), 2)


class Retomada(Base):
    def test_diz_onde_parou_e_nao_gasta(self):
        self.drive("iniciar", D)
        self.feito()
        self.drive("verificar", D)
        self.novo_commit()
        rodada = self.estado()["gates"]
        res = self.drive("--resume", D)
        self.assertAcao(res, "VERIFICAR")
        self.assertIn("retomando: rodada 2/3 · 2 de 2 tarefas prontas · último teste final: 2 · não gastei rodada", res[1])
        self.assertEqual(self.estado()["gates"], rodada)

    def test_estado_invalido_em_todo_verbo(self):
        for verbo, extra in (("--resume", ()), ("proximo", ()), ("verificar", ()), ("concluir", ()), ("bloqueio", ("x",)), ("recibo", ("x",)),
                             ("aguardar", ("executor-drive", "brief.md"))):
            with self.subTest(verbo=verbo, caso="ausente"):
                self.assertParada(self.drive(verbo, D, *extra), "estado-invalido")
        self.escreve(self.r, ESTADO, "{ nao é json")
        self.assertParada(self.drive("proximo", D), "estado-invalido")
        self.assertIn("{ nao é json", (self.r / ESTADO).read_text(encoding="utf-8"), "nunca reescreve o que não entendeu")
        self.escreve(self.r, ESTADO, "[1]")
        self.assertParada(self.drive("proximo", D), "estado-invalido")
        (self.r / ESTADO).unlink()
        self.drive("iniciar", D)
        st = self.estado()
        st["define"] = "sdd/features/DEFINE_OUTRO.md"
        self.escreve(self.r, ESTADO, json.dumps(st))
        res = self.drive("proximo", D)
        self.assertParada(res, "estado-invalido")
        self.assertIn("outro DEFINE", res[1])

    def test_forma_errada_e_estado_invalido_nunca_traceback(self):
        # M4 do ciclo 1
        self.drive("iniciar", D)
        base = self.estado()
        for campo, valor in (("gates", [dict()]), ("gates", [1]), ("gates", [dict(n=1, rodada=1, commit="x", exit="2", log="l", impressao="i")]), ("repeticao", 3),
                             ("recibos", 3), ("trocas_gate", 3), ("gate_cmd", None), ("inicio", None), ("maximo", True)):
            with self.subTest(campo=campo, valor=valor):
                st = dict(base)
                st[campo] = valor
                self.escreve(self.r, ESTADO, json.dumps(st))
                for args in (("proximo", D), ("recibo", D, "x"), ("--resume", D)):
                    res = self.drive(*args)
                    self.assertParada(res, "estado-invalido")
                    self.assertNotIn("Traceback", res[2])

    def test_gate_no_estado_sem_o_log_nao_prova_nada(self):
        # M3 do ciclo 3
        self.drive("iniciar", D)
        self.feito()
        st = self.estado()
        head = self.git(self.r, "rev-parse", "HEAD").strip()
        st["gates"] = [dict(n=1, rodada=1, commit=head, exit=0, log="nao/existe.log", impressao=st["gate_sha"])]
        self.escreve(self.r, ESTADO, json.dumps(st))
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")
        st["gates"][0]["commit"] = "HEAD"
        self.escreve(self.r, ESTADO, json.dumps(st))
        self.assertParada(self.drive("concluir", D), "estado-invalido")

    def test_log_que_diz_outro_exit_nao_prova(self):
        # o outro lado de M3: o log existe, e o exit dele manda
        self.drive("iniciar", D)
        self.feito()
        self.verde()
        self.drive("verificar", D)
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.escreve(self.r, "sdd/reports/evidence/F/DRIVE-gate-r1.log", "$ x\n[exit=1]\n")
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")

    def test_motivo_com_tipo_errado(self):
        # L10 do ciclo 3
        self.drive("iniciar", D)
        st = self.estado()
        st["motivo"] = []
        self.escreve(self.r, ESTADO, json.dumps(st))
        self.assertParada(self.drive("recibo", D, "x"), "estado-invalido")

    def test_gate_real_sem_a_ferramenta_para_em_inconclusivo(self):
        # R1 da rodada 1, rebatido por medição: sem stub, o gate sem --strict sai 3 e não vira verde
        self.escreve(self.r, D, define(cmd="ferramenta-que-nao-existe --testa"))
        self.commit(self.r)
        self.drive("iniciar", D)
        self.feito()
        self.assertParada(self.drive("verificar", D), "gate-inconclusivo")
        self.assertEqual(self.estado()["gates"][-1]["exit"], 3)

    def test_outros_campos_com_forma_errada(self):
        # M4 do ciclo 2
        self.drive("iniciar", D)
        base = self.estado()
        for campo, valor in (("motivo", "xyz"), ("motivo", 3), ("detalhe", 3), ("gate_linhas", 3), ("maximo", 0), ("maximo", -1), ("versao", 99), ("feature", "OUTRA"), ("parada_gate", "xyz")):
            with self.subTest(campo=campo, valor=valor):
                st = dict(base)
                st[campo] = valor
                self.escreve(self.r, ESTADO, json.dumps(st))
                for args in (("proximo", D), ("recibo", D, "x")):
                    self.assertParada(self.drive(*args), "estado-invalido")

    def test_o_estado_que_o_proprio_script_grava_passa_na_forma(self):
        # o outro lado de M4
        self.drive("iniciar", D)
        self.feito()
        self.drive("verificar", D)
        self.drive("recibo", D, "r")
        self.novo_commit()
        self.assertAcao(self.drive("proximo", D), "VERIFICAR")

    def test_iniciar_com_estado_recusa_e_aponta_a_saida(self):
        self.drive("iniciar", D)
        res = self.drive("iniciar", D)
        self.assertParada(res, "estado-invalido")
        self.assertIn("--resume", res[1])
        self.assertIn(ESTADO, res[1])


class Concluir(Base):
    def verde_ate_avaliar(self):
        self.drive("iniciar", D)
        self.feito()
        self.verde()
        self.assertAcao(self.drive("verificar", D), "AVALIAR_E_RELATAR")

    def test_concluir_responde_o_mesmo_que_proximo(self):
        # M9 do ciclo 1: tarefa reaberta, linha nova do manifest e DESIGN sumido não viram verde
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.escreve(self.r, PROGRESS, "- [ ] a\n- [x] b\n")
        self.assertAcao(self.drive("concluir", D), "RODADA")
        self.feito()
        self.escreve(self.r, "sdd/features/DESIGN_F.md", design(("a", "b", "c")))
        self.assertAcao(self.drive("concluir", D), "RODADA")
        self.feito()
        self.escreve(self.r, PROGRESS, "- [x] a\n- [x] b\n- [x] c\n")
        (self.r / "sdd/features/DESIGN_F.md").unlink()
        self.git(self.r, "add", "-A", "sdd/features")
        self.git(self.r, "commit", "-q", "-m", "c")
        self.assertAcao(self.drive("concluir", D), "DESIGN")

    def test_bloqueio_segura_ate_o_resume(self):
        # L4 do ciclo 3
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.drive("bloqueio", D, "falta a chave")
        for verbo in ("concluir", "proximo", "verificar"):
            with self.subTest(verbo=verbo):
                res = self.drive(verbo, D)
                self.assertParada(res, "bloqueio-humano")
                self.assertIn("falta a chave", res[1])
        self.assertAcao(self.drive("--resume", D), "AVALIAR_E_RELATAR")
        self.assertParada(self.drive("concluir", D), "gate-verde", 0)

    def test_branch_padrao_no_meio_para(self):
        # L5 do ciclo 3
        self.verde_ate_avaliar()
        self.git(self.r, "checkout", "-q", "-b", "main")
        self.assertParada(self.drive("concluir", D), "branch-padrao")
        self.assertParada(self.drive("verificar", D), "branch-padrao")

    def test_parada_guardada_vale_tambem_no_concluir(self):
        # L1 do ciclo 2
        self.escreve(self.r, D, define(cmd="N/A (manual-ux)", kind="manual-ux"))
        self.commit(self.r)
        self.drive("iniciar", D)
        self.feito()
        self.assertParada(self.drive("verificar", D), "manual-ux")
        self.assertParada(self.drive("concluir", D), "manual-ux")

    def test_sujo_sem_verde_vira_commitar(self):
        # L1 do ciclo 1
        self.drive("iniciar", D)
        self.feito()
        self.escreve(self.r, "src/a.py", "x\n")
        self.assertAcao(self.drive("concluir", D), "COMMITAR")

    def test_sem_gate_nao_conclui(self):
        self.drive("iniciar", D)
        self.feito()
        self.assertAcao(self.drive("concluir", D), "VERIFICAR")

    def test_sem_relatorio_nao_conclui(self):
        self.verde_ate_avaliar()
        res = self.drive("concluir", D)
        self.assertAcao(res, "AVALIAR_E_RELATAR")
        self.assertIn("BUILD_REPORT_F.md", res[1])

    def test_conclui_com_documento_depois_do_verde(self):
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.git(self.r, "add", "sdd/reports/BUILD_REPORT_F.md")
        self.git(self.r, "commit", "-q", "-m", "relatório")
        res = self.drive("concluir", D)
        self.assertParada(res, "gate-verde", 0)
        self.assertIn("sdd-release", res[1])
        self.assertIn("Nada foi publicado.", res[1])

    def test_codigo_depois_do_verde_volta_ao_gate(self):
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.novo_commit()
        res = self.drive("concluir", D)
        self.assertAcao(res, "VERIFICAR")
        self.assertIn("código novo", res[1])

    def test_codigo_sujo_depois_do_verde_vira_commitar(self):
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.escreve(self.r, "src/a.py", "x\n")
        self.assertAcao(self.drive("concluir", D), "COMMITAR")

    def test_relatorio_que_reprova_volta_com_as_linhas(self):
        self.verde_ate_avaliar()
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.escreve(self.r, ".lint-rc", "1")
        res = self.drive("concluir", D)
        self.assertAcao(res, "AVALIAR_E_RELATAR")
        self.assertIn("lint sdd/reports/BUILD_REPORT_F.md", res[1])


class Relatorio(Base):
    def test_toda_parada_reescreve_com_o_motivo(self):
        self.drive("iniciar", D, "--max", "1")
        self.feito()
        self.drive("verificar", D)
        texto = (self.r / RELATORIO).read_text(encoding="utf-8")
        self.assertIn(FRASES["orcamento-rodadas"] + " Rodadas vermelhas: 1 de 1.", texto.split("\n")[2])
        self.assertIn("| Motivo | orcamento-rodadas |", texto)
        self.assertIn("DRIVE-gate-r1.log", texto)
        self.assertIn("Nada foi publicado", texto.split("\n")[-2])
        self.drive("--resume", D, "--max", "2")
        self.drive("bloqueio", D, "falta a chave do banco")
        texto = (self.r / RELATORIO).read_text(encoding="utf-8")
        self.assertIn("| Motivo | bloqueio-humano |", texto)
        self.assertIn("falta a chave do banco", texto)

    def test_recibo_nao_apaga_o_motivo_do_bloqueio(self):
        # L3 do ciclo 1
        self.drive("iniciar", D)
        self.drive("bloqueio", D, "falta a chave do banco")
        self.drive("recibo", D, "decidi x")
        texto = (self.r / RELATORIO).read_text(encoding="utf-8")
        self.assertIn("falta a chave do banco", texto)
        self.assertIn("- decidi x", texto)

    def test_commits_desde_o_inicio(self):
        self.drive("iniciar", D)
        self.novo_commit()
        self.drive("bloqueio", D, "x")
        self.assertRegex((self.r / RELATORIO).read_text(encoding="utf-8"), r"(?m)^- [0-9a-f]+ c$")

    def test_recibo_na_secao_e_sai_0(self):
        self.drive("iniciar", D)
        rc, out, _ = self.drive("recibo", D, "usei o modo de sempre; desfaça com git revert")
        self.assertEqual(rc, 0, out)
        texto = (self.r / RELATORIO).read_text(encoding="utf-8")
        self.assertIn("## Decidi sozinho\n\n- usei o modo de sempre; desfaça com git revert", texto)


class EstadoSoUmPorVez(Base):
    """R2 e R3 do Codex, rodada 4: nenhum verbo grava com uma cópia antiga."""

    def saidas(self, procs):
        """[(exit, saída)] de processos em paralelo, sem deixar um cano cheio pendurar ninguém (as saídas são curtas)."""
        for p in procs:
            self.addCleanup(lambda p=p: (p.kill(), p.wait(), p.stdout.close()))
        return [(lambda out: (p.returncode, out.decode("utf-8", "replace")))(p.communicate(timeout=300)[0]) for p in procs]

    def assertTodosZero(self, saidas):
        self.assertEqual([rc for rc, _ in saidas], [0] * len(saidas),
                         "\n".join("── processo %d saiu %d:\n%s" % (k, rc, out) for k, (rc, out) in enumerate(saidas)))

    def test_recibos_juntos_nao_se_perdem(self):
        import subprocess
        self.drive("iniciar", D)
        procs = [subprocess.Popen([BASH, "sdd/bin/sdd-drive.sh", "recibo", D, "r%d" % k], cwd=str(self.r), env=self.env,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL) for k in range(6)]
        self.assertTodosZero(self.saidas(procs))
        self.assertEqual(sorted(self.estado()["recibos"]), ["r%d" % k for k in range(6)])
        self.assertFalse(self.existe("sdd/reports/progress/DRIVE_F.estado.lock"), "a trava não sobra")

    # Só a trava, do código real, em laço e com espera curta: no Windows, apagar a trava ao largar recusa a abertura de
    # quem chega naquele instante (medido: ~5% das aberturas), e 6 recibos, que gastam o tempo no arranque, quase não batem nisso.
    DISPUTA = """
import errno, os, sys, time, types
try:
    import fcntl
    msvcrt = None
except ImportError:
    fcntl = None
    import msvcrt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
fonte, raiz, voltas = open(sys.argv[1], encoding="utf-8").read(), sys.argv[2], int(sys.argv[3])
real, volta = time, 0
time = types.SimpleNamespace(time=real.time, sleep=lambda s: real.sleep(s / 25))
def falha(motivo, seta=""):
    print("FALHA na volta %s: %s" % (volta, motivo))
    sys.exit(2)
exec(fonte[fonte.index("_ESTADO_PEGO = None"):fonte.index("def le_estado(")])
p = types.SimpleNamespace(raiz=raiz, feature="F", p=lambda r: os.path.join(raiz, r))
conta = os.path.join(raiz, "conta.txt")
for volta in range(voltas):
    segura_estado(p)
    with open(conta, encoding="utf-8") as f:
        n = int(f.read())
    with open(conta, "w", encoding="utf-8") as f:
        f.write(str(n + 1))
    real.sleep(0.001)
    larga_estado()
    real.sleep(0.001)
"""

    def test_disputa_pela_trava_nao_falha_nem_perde_gravacao(self):
        # CI Windows no 33b5831: 1 de 6 recibos juntos saiu 2
        import subprocess
        import sys
        raiz = self.tmp / "disputa"
        raiz.mkdir()
        self.escreve(raiz, "conta.txt", "0")
        script = self.escreve(self.tmp, "disputa.py", self.DISPUTA)
        procs = [subprocess.Popen([sys.executable, "-I", "-B", str(script), str(RAIZ / "sdd/bin/sdd-drive.sh"), str(raiz), "200"],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL) for _ in range(6)]
        self.assertTodosZero(self.saidas(procs))
        self.assertEqual((raiz / "conta.txt").read_text(encoding="utf-8"), "1200", "gravação perdida: a trava não excluiu")

    def segurador(self, recusas, erro=PermissionError, sistema="nt", pasta=None):
        """segura_estado real, com a abertura recusada as N primeiras vezes e relógio falso: (motivo da falha, aberturas)."""
        import errno
        try:
            import fcntl
            msvcrt = None
        except ImportError:
            fcntl = None
            import msvcrt
        fonte = (RAIZ / "sdd/bin/sdd-drive.sh").read_text(encoding="utf-8")
        corpo = fonte[fonte.index("_ESTADO_PEGO = None"):fonte.index("def le_estado(")]
        agora, aberturas = [0.0], []

        class Parou(Exception):
            pass

        def abre(*a):
            aberturas.append(1)
            if len(aberturas) > 100000:
                raise AssertionError("laço sem fim")
            if len(aberturas) <= recusas:
                raise erro(13, "Permission denied")
            return os.open(*a)

        def falha(motivo, seta=""):
            raise Parou(motivo)
        falso = types.SimpleNamespace(**{n: getattr(os, n) for n in dir(os) if not n.startswith("__")})
        falso.open, falso.name = abre, sistema
        falso.makedirs = pasta or os.makedirs
        g = dict(os=falso, errno=errno, fcntl=fcntl, msvcrt=msvcrt, falha=falha,
                 time=types.SimpleNamespace(time=lambda: agora[0], sleep=lambda s: agora.__setitem__(0, agora[0] + s)))
        exec(corpo, g)
        raiz = str(self.r)
        try:
            g["segura_estado"](types.SimpleNamespace(raiz=raiz, feature="F", p=lambda r: os.path.join(raiz, r)))
        except Parou as e:
            return str(e), len(aberturas), agora[0]
        finally:
            g["larga_estado"]()
        return "", len(aberturas), agora[0]

    def test_no_windows_a_abertura_recusada_e_tentada_de_novo(self):
        self.assertEqual(self.segurador(3)[:2], ("", 4))

    def test_abertura_sempre_recusada_desiste_em_segundos(self):
        motivo, n, gasto = self.segurador(10 ** 9)
        self.assertIn("não consegui abrir a trava", motivo)
        self.assertGreater(n, 1)
        self.assertLess(gasto, 10)

    def test_pasta_da_trava_recusada_nao_espera(self):
        # revisão (LOW): a recusa do makedirs não é a da abertura; a mensagem tem de apontar a pasta
        def recusa(*a, **k):
            raise PermissionError(13, "Permission denied")
        motivo, n, gasto = self.segurador(0, pasta=recusa)
        self.assertIn("não consegui criar a pasta da trava", motivo)
        self.assertEqual((n, gasto), (0, 0.0))

    def test_fora_do_windows_ou_outro_erro_desiste_na_hora(self):
        for caso in (dict(sistema="posix"), dict(erro=OSError, sistema="posix"), dict(erro=IsADirectoryError)):
            with self.subTest(**caso):
                motivo, n, _ = self.segurador(1, **caso)
                self.assertIn("não consegui abrir a trava", motivo)
                self.assertEqual(n, 1)

    def test_trava_de_estado_abandonada_vence(self):
        self.drive("iniciar", D)
        trava = self.escreve(self.r, "sdd/reports/progress/DRIVE_F.estado.lock", "")
        velho = time.time() - 120
        os.utime(str(trava), (velho, velho))
        self.assertAcao(self.drive("proximo", D), "RODADA")

    def _dono(self, trava):
        """Um processo que segura a trava de estado e fica vivo, como um verbo parado no meio."""
        import subprocess
        import sys
        dono = subprocess.Popen([sys.executable, "-I", "-c",
                                 "import fcntl, os, sys, time\n"
                                 "fd = os.open(sys.argv[1], os.O_RDONLY | os.O_CREAT, 0o644)\n"
                                 "fcntl.flock(fd, fcntl.LOCK_EX)\nprint('pego', flush=True)\ntime.sleep(300)\n", str(trava)],
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.addCleanup(lambda: (dono.kill(), dono.wait(), dono.stdout.close()))
        self.assertEqual(dono.stdout.readline().strip(), b"pego")
        return dono

    @unittest.skipIf(*SEM_FCNTL)
    def test_trava_de_dono_vivo_nao_vence_pela_idade(self):
        # R1 do Codex, rodada 5: a trava vencia aos 60 s com o dono vivo, e o recibo de um apagava o do outro
        import subprocess
        self.drive("iniciar", D)
        trava = self.r / "sdd/reports/progress/DRIVE_F.estado.lock"
        dono = self._dono(trava)
        velho = time.time() - 600
        os.utime(str(trava), (velho, velho))
        recibo = subprocess.Popen([BASH, "sdd/bin/sdd-drive.sh", "recibo", D, "esperou"], cwd=str(self.r), env=self.env,
                                  stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.addCleanup(lambda: (recibo.kill(), recibo.wait(), recibo.stdout.close()))
        time.sleep(3)
        self.assertIsNone(recibo.poll(), "o recibo tomou a trava de um dono vivo")
        self.assertEqual(self.estado()["recibos"], [])
        # o outro lado: o dono morre sem largar (corte), e a trava se solta sozinha
        dono.kill()
        dono.wait()
        out = recibo.communicate(timeout=60)[0].decode("utf-8", "replace")
        self.assertEqual(recibo.returncode, 0, out)
        self.assertEqual(self.estado()["recibos"], ["esperou"])

    @unittest.skipIf(*SEM_SYMLINK)   # link no lugar da trava (R1 do Codex, rodada 6)
    def test_trava_que_nao_abre_sai_2_sem_laco(self):
        # R3 de Claude, rodada 5: o OSError da trava abandonada voltava ao laço sem espera e sem limite
        self.drive("iniciar", D)
        os.makedirs(str(self.r / "sdd/reports/progress"), exist_ok=True)
        os.symlink(str(self.r / "nao-existe/trava"), str(self.r / "sdd/reports/progress/DRIVE_F.estado.lock"))
        inicio = time.time()
        rc, out, err = self.drive("recibo", D, "x")
        self.assertLess(time.time() - inicio, 30)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("apague sdd/reports/progress/DRIVE_F.estado.lock", err)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_trava_que_e_link_nao_cria_arquivo_fora(self):
        # R1 de Claude, rodada 6: o link para uma pasta que existe criava o alvo fora do repositório
        self.drive("iniciar", D)
        fora = self.tmp / "fora"
        fora.mkdir()
        os.symlink(str(fora / "trava"), str(self.r / "sdd/reports/progress/DRIVE_F.estado.lock"))
        rc, out, err = self.drive("recibo", D, "x")
        self.assertEqual(rc, 2, out + err)
        self.assertIn("apague sdd/reports/progress/DRIVE_F.estado.lock", err)
        self.assertFalse((fora / "trava").exists(), "nada é criado fora do repositório")
        self.assertEqual(self.estado()["recibos"], [], "sem trava, o estado não muda")

    def test_a_trava_de_estado_e_solta_mesmo_em_parada(self):
        self.drive("iniciar", D)
        self.drive("bloqueio", D, "x")
        self.assertFalse(self.existe("sdd/reports/progress/DRIVE_F.estado.lock"))


class ParadaResolvida(Base):
    def test_recibo_depois_de_resolver_nao_repete_o_motivo_velho(self):
        # R3 de Claude, rodada 4
        self.drive("iniciar", D)
        self.escreve(self.r, D, define(corpo=MARCADOR))
        self.assertParada(self.drive("proximo", D), "clarificacao-pendente")
        self.escreve(self.r, D, define())
        self.assertAcao(self.drive("proximo", D), "RODADA")
        self.drive("recibo", D, "decidi x")
        self.assertIn("| Motivo | em andamento |", (self.r / RELATORIO).read_text(encoding="utf-8"))


class Aguardar(Base):
    def setUp(self):
        super().setUp()
        self.drive("iniciar", D)
        self.escreve(self.r, "brief.md", "faça a tarefa\n")

    def test_parada_com_a_tarefa_e_o_aviso_das_paradas(self):
        res = self.drive("aguardar", D, "executor-drive", "brief.md")
        self.assertParada(res, "aguardando-sessao", 40)
        self.assertIn("tarefa: a", res[1])
        self.assertIn("até 2 parada(s)", res[1])
        self.assertIn("nada foi publicado", res[1])
        self.assertIn("<<<RODADA", res[1])
        self.assertTrue(self.existe("sdd/reports/briefs/BRIEF_executor-drive_F.md"))
        self.assertAcao(self.drive("--resume", D), "RODADA")
        self.assertNotIn("até 2 parada(s)", self.drive("aguardar", D, "executor-drive", "brief.md")[1], "avisa uma vez")

    def test_despachar_com_erro_e_repetido_sem_gravar_o_motivo(self):
        rc, out, err = self.drive("aguardar", D, "executor-drive", "nao-existe.md")
        self.assertEqual(rc, 64, out + err)
        self.assertNotIn("motivo: aguardando-sessao", out)
        self.assertEqual(self.estado()["motivo"], "")

    def test_bloqueio(self):
        res = self.drive("bloqueio", D, "falta a chave")
        self.assertParada(res, "bloqueio-humano")
        self.assertIn("falta a chave", res[1])


class Barreira(Base):
    """AT-017: a sequência inteira com git e gh de mentira; o registro mostra que nada publica."""

    def test_nenhum_verbo_publica(self):
        shims = self.tmp / "shims"
        shims.mkdir()
        registro = self.tmp / "chamadas.log"
        real = shutil.which("git")
        for nome, destino in (("git", 'exec "%s" "$@"' % real), ("gh", "exit 0")):
            p = shims / nome
            p.write_text('#!/bin/sh\necho "%s $*" >> "%s"\n%s\n' % (nome, registro, destino), encoding="utf-8")
            p.chmod(p.stat().st_mode | stat.S_IEXEC)
        env = dict(self.env, PATH=str(shims) + os.pathsep + self.env["PATH"])
        self.escreve(self.r, "brief.md", "x\n")
        self.assertEqual(self.drive("--dry-run", D, env=env)[0], 0)
        self.assertEqual(self.drive("iniciar", D, env=env)[0], 10)
        self.assertEqual(self.drive("proximo", D, env=env)[0], 10)
        self.assertEqual(self.drive("recibo", D, "r", env=env)[0], 0)
        self.assertEqual(self.drive("aguardar", D, "executor-drive", "brief.md", env=env)[0], 40)
        self.assertEqual(self.drive("--resume", D, env=env)[0], 10)
        self.feito()
        self.assertEqual(self.drive("verificar", D, env=env)[0], 10)
        self.verde()
        self.novo_commit()
        self.assertEqual(self.drive("verificar", D, env=env)[0], 10)
        self.escreve(self.r, "sdd/reports/BUILD_REPORT_F.md", "x\n")
        self.assertEqual(self.drive("concluir", D, env=env)[0], 0)
        self.assertEqual(self.drive("bloqueio", D, "b", env=env)[0], 20)
        log = registro.read_text(encoding="utf-8")
        self.assertIn("git ", log, "o shim precisa ter sido chamado, senão o teste não prova nada")
        for proibido in (r"\bpush\b", r"^gh ", r"\brelease\b", r"workflow run", r"\bfetch\b"):
            self.assertIsNone(re.search(proibido, log, re.M), proibido)

    def test_o_script_nao_cita_comando_que_publica(self):
        texto = (RAIZ / "sdd/bin/sdd-drive.sh").read_text(encoding="utf-8")
        for proibido in ("git push", "\"push\"", "gh release", "workflow run", "deploy.cmd", "DEPLOY_CMD"):
            self.assertNotIn(proibido, texto)


class SelfTest(Sandbox):
    def test_fica_vermelho_num_script_quebrado_e_diz_o_caso(self):
        copia = self.tmp / "copia/sdd/bin"
        shutil.copytree(str(RAIZ / "sdd/bin"), str(copia))
        s = copia / "sdd-drive.sh"
        s.write_text(s.read_text(encoding="utf-8").replace('def barra_orcamento(p, st):\n    if vermelhos(st) >= st["maximo"]:', 'def barra_orcamento(p, st):\n    if False:'), encoding="utf-8")
        rc, out, err = self.roda([BASH, s, "--self-test"], self.tmp)
        self.assertEqual(rc, 2, out + err)
        self.assertIn("o limite segue valendo", out.split("self-test:")[1])
        self.assertIn("RESULTADO: FALHA", out)

    def test_nao_depende_da_configuracao_global_do_git(self):
        # L9 do ciclo 1: commit assinado na máquina de quem roda não pode reprovar o script
        cfg = self.tmp / "cfg"
        cfg.write_text("[commit]\n\tgpgsign = true\n", encoding="utf-8")
        rc, out, err = self.roda([BASH, RAIZ / "sdd/bin/sdd-drive.sh", "--self-test"], self.tmp, dict(self.env, GIT_CONFIG_GLOBAL=str(cfg)))
        self.assertEqual(rc, 0, out + err)

    def test_verde_sem_git_e_sem_deixar_nada(self):
        temp = self.tmp / "temp"
        temp.mkdir()
        fora = self.tmp / "fora"
        fora.mkdir()
        rc, out, err = self.roda([BASH, RAIZ / "sdd/bin/sdd-drive.sh", "--self-test"], fora, dict(self.env, TMPDIR=str(temp)))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("RESULTADO: VERDE", out)
        self.assertEqual(list(temp.iterdir()), [])
        self.assertEqual(list(fora.iterdir()), [])
        for motivo in FRASES:
            self.assertIn(motivo, out)
        self.assertLess(out.index("branch-padrao"), out.index("verde: iniciar"), "vermelhos antes dos verdes")


if __name__ == "__main__":
    unittest.main()
