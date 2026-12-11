"""F40: datas da frente e investigação inicial no quadro.

`roadmap.sh estado|quadro --json` ganha `cadastro`, `conclusao` e `investigacao` por frente; o gravador ganha
`incluir … --investigacao <arquivo>` e o verbo `investigacao <ID> --de <arquivo>`; o lint avisa investigação solta.
Remoto temporário (molde da F33 S2 e da F38). AT-001 a AT-009 do DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.
"""
from __future__ import annotations

import re
import subprocess
import unittest

from apoio import RAIZ
import test_f38_ficha_da_frente as f38

SKILLS = RAIZ / ".agents" / "skills"
INVEST = "# Investigação inicial\n\nINV_SECRETO a tabela de pedidos tem 3 status.\n"


class Base(f38.Base):
    def frentes_json(self, cmd: str = "quadro") -> dict:
        rc, doc, out = self.doc_json(cmd)
        self.assertEqual(rc, 0, out)
        return {f["id"]: f for f in doc["frentes"]}


# ======================================================================================================================
class AT001_Cadastro(Base):
    def test_data_do_commit_que_pos_a_frente_na_fila(self):
        # a fila do setUp (F1 e F2) entrou em 2026-11-01; a F3 entra depois e é renomeada mais tarde
        self.quando("2026-11-20T10:00:00")
        self.com_fila(f38.FILA + "\n## F3 Agenda\n- features: F3_AGENDA\n")
        self.quando("2026-11-25T10:00:00")
        self.com_fila(f38.FILA + "\n## F3 Agenda nova\n- features: F3_AGENDA\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F1"]["cadastro"], "2026-11-01")
        self.assertEqual(fr["F3"]["cadastro"], "2026-11-20", "renomear a frente não muda a data do cadastro")
        for cmd in ("estado", "quadro"):
            self.assertTrue(all(re.match(r"^\d{4}-\d{2}-\d{2}$", f["cadastro"]) for f in self.frentes_json(cmd).values()))

    def test_as_tres_chaves_vem_sempre_mesmo_nulas(self):
        for cmd in ("estado", "quadro"):
            for f in self.frentes_json(cmd).values():
                for k in ("cadastro", "conclusao", "investigacao"):
                    self.assertIn(k, f, "%s sem %s no %s --json" % (f["id"], k, cmd))

    def test_prefixo_de_outro_id_nao_conta(self):
        # F30 entra antes de F3: o título "## F30 …" não é o cadastro da F3 (nem o de F1 é o de F10)
        self.quando("2026-11-10T10:00:00")
        self.com_fila(f38.FILA + "\n## F30 Trinta\n- features: F30_TRINTA\n")
        self.quando("2026-11-22T10:00:00")
        self.com_fila(f38.FILA + "\n## F30 Trinta\n- features: F30_TRINTA\n\n## F3 Tres\n- features: F3_TRES\n"
                      "\n## F10 Dez\n- features: F10_DEZ\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F3"]["cadastro"], "2026-11-22")
        self.assertEqual(fr["F30"]["cadastro"], "2026-11-10")
        self.assertEqual(fr["F10"]["cadastro"], "2026-11-22")

    def test_frente_so_no_ensaio_tem_cadastro_nulo(self):
        ensaio = self.arquivo("ensaio.md", f38.FILA + "\n## F9 Nova\n- features: F9_NOVA\n")
        rc, doc, out = self.doc_json("quadro", "--fila", ensaio)
        self.assertEqual(rc, 0, out)
        self.assertIsNone(self.frente(doc, "F9")["cadastro"])


class AT002_Conclusao(Base):
    def test_encerrada_por_decisao_leva_a_data_da_decisao(self):
        self.com_fila(f38.FILA.replace("- esforco: formiga", "- esforco: formiga\n- decisao: encerrada 2026-11-28, feita"))
        fr = self.frentes_json()
        self.assertEqual(fr["F1"]["estado"], "encerrada")
        self.assertEqual(fr["F1"]["conclusao"], "2026-11-28")
        self.assertIsNone(fr["F2"]["conclusao"], "sem começar não tem conclusão")

    def test_descartada_tambem_leva_a_data_da_decisao(self):
        self.com_fila(f38.FILA.replace("- esforco: formiga", "- esforco: formiga\n- decisao: descartada 2026-11-27, saiu"))
        self.assertEqual(self.frentes_json()["F1"]["conclusao"], "2026-11-27")

    def test_encerrada_por_ledger_shipado_leva_a_data_do_ledger_mais_recente(self):
        self.no_semente("sdd/releases/F1_LOJA/s1_v1.0.0.yaml",
                        "feature_id: F1_LOJA\nslice_id: s1\nversao: 1.0.0\nestado: shipado\ndata: 2026-11-10\n")
        self.no_semente("sdd/releases/F1_LOJA/s2_v1.1.0.yaml",
                        "feature_id: F1_LOJA\nslice_id: s2\nversao: 1.1.0\nestado: shipado\ndata: 2026-11-18\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F1"]["estado"], "encerrada")
        self.assertEqual(fr["F1"]["conclusao"], "2026-11-18")

    def test_aberta_nao_tem_conclusao(self):
        self.no_semente("sdd/features/DEFINE_F2_BLOG.md", "x\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F2"]["estado"], "aberta")
        self.assertIsNone(fr["F2"]["conclusao"])

    def test_aberta_com_uma_fatia_shipada_nao_tem_conclusao(self):
        # uma feature publicada e outra ainda no Define: a frente segue aberta, sem data de conclusão
        self.com_fila(f38.FILA.replace("- features: F2_BLOG", "- features: F2_BLOG, F2_AGENDA"))
        self.no_semente("sdd/releases/F2_BLOG/s1_v1.0.0.yaml",
                        "feature_id: F2_BLOG\nslice_id: s1\nversao: 1.0.0\nestado: shipado\ndata: 2026-11-12\n")
        self.no_semente("sdd/features/DEFINE_F2_AGENDA.md", "x\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F2"]["estado"], "aberta")
        self.assertIsNone(fr["F2"]["conclusao"])


class AT003_Investigacao(Base):
    def test_existe_na_padrao_leva_so_a_data(self):
        self.quando("2026-11-15T10:00:00")
        self.no_semente("sdd/investigacoes/F2.md", INVEST)
        self.quando("2026-11-21T10:00:00")
        self.no_semente("sdd/investigacoes/F2.md", INVEST + "mais uma linha\n")
        fr = self.frentes_json()
        self.assertEqual(fr["F2"]["investigacao"], {"data": "2026-11-15"}, "a data é a do commit que criou o arquivo")
        self.assertIsNone(fr["F1"]["investigacao"])
        for cmd in ("quadro", "estado"):
            rc, _, bruto = self.doc_json(cmd)
            self.assertNotIn("INV_SECRETO", bruto, "o conteúdo vazou no %s --json" % cmd)
            self.assertNotIn("sdd/investigacoes", bruto, "o caminho vazou no %s --json" % cmd)

    def test_investigacao_nao_e_documento_de_fase(self):
        self.no_semente("sdd/investigacoes/F2.md", INVEST)
        self.assertEqual(self.frentes_json("estado")["F2"]["estado"], "sem_comecar")


class AT004_IncluirComInvestigacao(Base):
    def test_um_commit_com_fila_ficha_e_investigacao(self):
        antes = self.commits_main()
        inv = self.arquivo("inv.md", INVEST)
        fic = self.arquivo("f3.md", f38.ficha(titulo="# {{CODIGO}} Agenda"))   # F59: o gravador dá o código (F3)
        args = ("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--ficha", fic, "--investigacao", inv)
        rc, out = self.grava(*args)
        self.assertEqual(rc, 0, out)
        self.assertIn("b/sdd/investigacoes/F3.md", out)
        self.assertEqual(self.commits_main(), antes, "sem --push não envia")
        rc, out = self.grava(*args, "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/ROADMAP.md", "sdd/frentes/F3.md", "sdd/investigacoes/F3.md"})
        self.assertEqual(self.no_bare("sdd/investigacoes/F3.md"), INVEST)

    def test_incluir_nao_sobrescreve_investigacao_que_ja_existe(self):
        # F59: a investigação solta F3 ocupa o número; a frente nova vira F4 e a F3 fica como estava
        self.no_semente("sdd/investigacoes/F3.md", INVEST)
        antes = self.commits_main()
        rc, out = self.grava("incluir", "--nome", "Agenda", "--features", "F3_AGENDA",
                             "--investigacao", self.arquivo("inv.md", INVEST + "x\n"), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F4", out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.no_bare("sdd/investigacoes/F3.md"), INVEST)
        self.assertEqual(self.no_bare("sdd/investigacoes/F4.md"), INVEST + "x\n")


class AT005_VerboInvestigacao(Base):
    def test_um_commit_so_com_a_investigacao_e_repetir_nao_muda(self):
        antes = self.commits_main()
        arq = self.arquivo("inv.md", INVEST)
        rc, out = self.grava("investigacao", "F1", "--de", arq, "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/investigacoes/F1.md"})
        self.assertEqual(self.git(self.bare, "log", "-1", "--format=%s", "main").strip(), "roadmap: investigacao F1")
        rc, out = self.grava("investigacao", "F1", "--de", arq, "--push")
        self.assertEqual(rc, 10, out)

    def test_recusa_vazia_grande_nula_fora_de_utf8_e_frente_inexistente(self):
        antes = self.commits_main()
        for nome, conteudo in (("vazia.md", " \n\n"), ("grande.md", "x" * (100 * 1024 + 1)), ("nula.md", "a\x00b\n")):
            rc, out = self.grava("investigacao", "F1", "--de", self.arquivo(nome, conteudo), "--push")
            self.assertEqual(rc, 2, nome + ": " + out)
        latin = self.tmp / "latin.md"
        latin.write_bytes("investigação".encode("latin-1"))
        rc, out = self.grava("investigacao", "F1", "--de", str(latin), "--push")
        self.assertEqual(rc, 64, out)
        rc, out = self.grava("investigacao", "F9", "--de", self.arquivo("boa.md", INVEST), "--push")
        self.assertEqual(rc, 2, out)
        rc, out = self.grava("investigacao", "F1", "--push")
        self.assertEqual(rc, 64, out)
        self.assertEqual(self.commits_main(), antes)

    def test_no_teto_exato_passa(self):
        corpo = "x" * (100 * 1024 - 1) + "\n"
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("teto.md", corpo), "--push")
        self.assertEqual(rc, 0, out)


class AT006_InvestigacaoMudouNoMeio(Base):
    def test_a_da_outra_sessao_nao_e_sobrescrita(self):
        self.no_semente("sdd/investigacoes/F1.md", INVEST)
        b = self.clone("b")
        self.escreve(b, "sdd/investigacoes/F1.md", "OUTRA_SESSAO\n")
        self.commit(b, "roadmap: investigacao F1")
        self.git(b, "push", "-q", "origin", "HEAD:refs/heads/outra")
        sha = self.git(b, "rev-parse", "HEAD").strip()
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                     "env -u GIT_QUARANTINE_PATH git update-ref refs/heads/main %s; exit 1; fi\nexit 0\n"
                     % (cont.as_posix(), cont.as_posix(), sha), encoding="utf-8")
        h.chmod(0o755)
        rc, out = self.grava("investigacao", "F1", "--de", self.arquivo("minha.md", "MINHA_SESSAO\n"), "--push")
        self.assertEqual(rc, 20, out)
        self.assertEqual(self.no_bare("sdd/investigacoes/F1.md"), "OUTRA_SESSAO\n")


class AT007_LintInvestigacaoSolta(Base):
    def test_avisa_sem_reprovar(self):
        self.no_semente("sdd/investigacoes/F9.md", INVEST)
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        aviso = [l for l in out.splitlines() if "AVISO" in l and "investigação sem frente" in l]
        self.assertEqual(len(aviso), 1, out)
        self.assertIn("sdd/investigacoes/F9.md", aviso[0])

    def test_sem_aviso_quando_a_frente_existe(self):
        self.no_semente("sdd/investigacoes/F1.md", INVEST)
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("investigação sem frente", out)


class AT008_Compatibilidade(Base):
    def test_json_de_antes_mais_tres_chaves(self):
        velho = self.tmp / "velho" / "roadmap.sh"
        velho.parent.mkdir()
        rc = subprocess.run(["git", "show", "origin/main:sdd/bin/roadmap.sh"], cwd=str(RAIZ), stdout=subprocess.PIPE)
        if rc.returncode != 0:
            self.skipTest("sem origin/main no repositório do pacote")
        velho.write_bytes(rc.stdout)
        self.no_semente("sdd/frentes/F2.md", f38.ficha())
        for cmd in ("quadro", "estado"):
            rc_v, doc_v, out_v = self.doc_json(cmd, script=str(velho))
            rc_n, doc_n, out_n = self.doc_json(cmd)
            self.assertEqual((rc_v, rc_n), (0, 0), out_v + out_n)
            self.assertEqual(doc_v["formato"], doc_n["formato"])
            self.assertEqual({k: v for k, v in doc_v.items() if k != "frentes"},
                             {k: v for k, v in doc_n.items() if k != "frentes"})
            for fv, fn in zip(doc_v["frentes"], doc_n["frentes"]):
                novas = set(fn) - set(fv)
                self.assertLessEqual(novas, {"cadastro", "conclusao", "investigacao", "codigos"}, fn)   # F59 s2: codigos
                for k in fv:
                    self.assertEqual(fv[k], fn[k], k)


class AT009_SkillEDocs(unittest.TestCase):
    def test_sdd_roadmap_pergunta_a_investigacao_e_avisa_dado_pessoal(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        for termo in ("--investigacao", "investigacao <ID> --de", "sdd/investigacoes/<ID>.md", "investigação inicial"):
            self.assertIn(termo, t, termo)
        bloco = t[t.index("**A investigação inicial**"):][:1500]
        self.assertIn("dado pessoal", bloco)

    def test_docs_citam_as_chaves_e_a_convencao(self):
        for doc in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("cadastro", "conclusao", "investigacao", "sdd/investigacoes/"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))


if __name__ == "__main__":
    unittest.main()
