"""F38: ficha da frente (sdd/frentes/<ID>.md), prioridade e esforço na fila.

Leitor (`roadmap.sh`) e gravador (`roadmap-gravar.sh`) sobre um remoto temporário (molde da F33 S2). AT-001 a AT-010
do DEFINE_F38_FICHA_DA_FRENTE.
"""
from __future__ import annotations

import json
import re
import subprocess
import unittest
from pathlib import Path

from apoio import BASH, RAIZ
import test_f33s2_roadmap_ligacao as s2

LER = str(RAIZ / "sdd" / "bin" / "roadmap.sh")
GRAVAR = str(RAIZ / "sdd" / "bin" / "roadmap-gravar.sh")
SKILLS = RAIZ / ".agents" / "skills"
MOLDE = RAIZ / "sdd" / "templates" / "FICHA_FRENTE_TEMPLATE.md"
SECOES = ["Objetivo", "Benefícios", "Principais funções", "Diagnóstico", "Decisões", "Perguntas abertas",
          "Prompt de início"]
PRIVADOS = ["DIAG_SECRETO", "DEC_SECRETO", "PERG_SECRETO", "PROMPT_SECRETO"]

FILA = """# Roadmap

formato: 1

## F1 Loja
- features: F1_LOJA
- prioridade: baixa
- esforco: formiga

## F2 Blog
- features: F2_BLOG
- prioridade: alta
- esforco: girafa
"""

FILA_SEM_CHAVES = """# Roadmap

formato: 1

## F1 Loja
- features: F1_LOJA
- por que: vender online

## F2 Blog
- depois de: F1
- features: F2_BLOG
- apetite: 20 h
"""


def ficha(objetivo: str = "Publicar posts com OBJ_MARCA.", beneficios: str = "BEN_MARCA mais leitores.",
          funcoes: str = "- FUN_MARCA editor\n- agenda", titulo: str = "# F2 Blog") -> str:
    corpo = {"Objetivo": objetivo, "Benefícios": beneficios, "Principais funções": funcoes,
             "Diagnóstico": "DIAG_SECRETO o editor atual trava.", "Decisões": "DEC_SECRETO usar markdown.",
             "Perguntas abertas": "PERG_SECRETO quem revisa?", "Prompt de início": "PROMPT_SECRETO comece pelo editor."}
    partes = [titulo, ""] if titulo else []
    for s in SECOES:
        partes += ["## " + s, "", corpo[s], ""]
    return "\n".join(partes)


class Base(s2.Base):
    def setUp(self):
        super().setUp()
        self.com_fila(FILA)

    def no_semente(self, rel: str, texto: str, msg: str = "doc") -> None:
        self.escreve(self.semente, rel, texto)
        self.commit(self.semente, msg)
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def doc_json(self, *args: str, script: str = LER) -> tuple[int, dict | None, str]:
        rc, out, err = self.roda([BASH, script, *args, "--json"], self.a)
        try:
            return rc, (json.loads(out) if out.strip() else None), out + err
        except ValueError:
            return rc, None, out + err

    def frente(self, doc: dict, fid: str) -> dict:
        return next(f for f in doc["frentes"] if f["id"] == fid)

    def arquivo(self, nome: str, texto: str) -> str:
        p = self.tmp / nome
        p.write_text(texto, encoding="utf-8")
        return str(p)

    def commits_main(self) -> int:
        return int(self.git(self.bare, "rev-list", "--count", "main").strip())

    def arquivos_do_topo(self) -> set:
        out = self.git(self.bare, "show", "--name-only", "--format=", "main")
        return {l for l in out.splitlines() if l.strip()}


# ======================================================================================================================
class AT001_Etiquetas(Base):
    def test_estado_quadro_e_json_mostram_prioridade_e_esforco(self):
        for cmd in ("estado", "quadro"):
            rc, out = self.le(cmd)
            self.assertEqual(rc, 0, out)
            linha = next(l for l in out.splitlines() if "F2" in l and "Blog" in l)
            self.assertIn("prioridade alta", linha, out)
            self.assertIn("esforço girafa", linha, out)
        rc, doc, out = self.doc_json("quadro")
        self.assertEqual(rc, 0, out)
        self.assertEqual(doc["formato"], 1)
        f2 = self.frente(doc, "F2")
        self.assertEqual((f2["prioridade"], f2["esforco"]), ("alta", "girafa"), out)
        self.assertEqual((self.frente(doc, "F1")["prioridade"], self.frente(doc, "F1")["esforco"]), ("baixa", "formiga"))

    def test_media_com_e_sem_acento_e_esforco_com_cedilha(self):
        self.com_fila(FILA.replace("- prioridade: baixa", "- prioridade: média")
                      .replace("- prioridade: alta", "- prioridade: media").replace("- esforco: girafa", "- esforço: elefante"))
        rc, doc, out = self.doc_json("quadro")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.frente(doc, "F1")["prioridade"], "media")
        self.assertEqual(self.frente(doc, "F2")["prioridade"], "media")
        self.assertEqual(self.frente(doc, "F2")["esforco"], "elefante")


class AT002_ValorForaDaLista(Base):
    def test_lint_reprova_valor_fora_da_lista(self):
        for ruim, chave in (("- prioridade: urgente", "prioridade"), ("- esforco: baleia", "esforco")):
            alvo = "- prioridade: alta" if chave == "prioridade" else "- esforco: girafa"
            self.com_fila(FILA.replace(alvo, ruim))
            rc, out = self.le("lint")
            self.assertEqual(rc, 2, out)
            self.assertIn(chave, out)
            self.assertRegex(out, r"linha \d+|:\d+")

    def test_gravador_recusa_sem_commit(self):
        antes = self.commits_main()
        rc, out = self.grava("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--prioridade", "urgente",
                             "--push")
        self.assertEqual(rc, 2, out)
        rc, out = self.grava("editar", "F1", "--esforco", "baleia", "--push")
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.commits_main(), antes)


class AT003_PrioridadeEhEtiqueta(Base):
    def test_lint_avisa_alta_abaixo_de_baixa_e_proximo_segue_a_posicao(self):
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        aviso = [l for l in out.splitlines() if "AVISO" in l and "prioridade" in l]
        self.assertEqual(len(aviso), 1, out)
        self.assertIn("F2", aviso[0])
        self.assertIn("F1", aviso[0])
        rc, out = self.le("proximo")
        self.assertEqual(rc, 0, out)
        self.assertIn("PROXIMO: F1", out)

    def test_sem_aviso_quando_a_baixa_esta_encerrada(self):
        self.com_fila(FILA.replace("- esforco: formiga", "- esforco: formiga\n- decisao: encerrada 2026-11-30, feita"))
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        self.assertFalse([l for l in out.splitlines() if "AVISO" in l and "prioridade" in l], out)


class AT004_ResumoNoJson(Base):
    def test_so_as_tres_secoes_publicas_saem(self):
        self.no_semente("sdd/frentes/F2.md", ficha())
        rc, doc, out = self.doc_json("quadro")
        self.assertEqual(rc, 0, out)
        f2 = self.frente(doc, "F2")
        self.assertEqual(set(f2["ficha"]), {"objetivo", "beneficios", "funcoes"})
        self.assertIn("OBJ_MARCA", f2["ficha"]["objetivo"])
        self.assertIn("BEN_MARCA", f2["ficha"]["beneficios"])
        self.assertIn("FUN_MARCA", f2["ficha"]["funcoes"])
        self.assertIsNone(self.frente(doc, "F1")["ficha"])
        for cmd in ("quadro", "estado"):
            rc, _, bruto = self.doc_json(cmd)
            for marca in PRIVADOS:
                self.assertNotIn(marca, bruto, "%s vazou no %s --json" % (marca, cmd))

    def test_teto_de_600_e_secao_vazia_vira_null(self):
        self.no_semente("sdd/frentes/F2.md", ficha(objetivo="x" * 1000, beneficios=""))
        rc, doc, out = self.doc_json("quadro")
        self.assertEqual(rc, 0, out)
        r = self.frente(doc, "F2")["ficha"]
        self.assertLessEqual(len(r["objetivo"]), 600)
        self.assertTrue(r["objetivo"].endswith("…"), r["objetivo"][-5:])
        self.assertIsNone(r["beneficios"])

    def test_comentario_do_molde_nao_sai(self):
        self.no_semente("sdd/frentes/F2.md", ficha(objetivo="<!-- COMENT_MARCA do molde -->\nVender mais."))
        rc, doc, out = self.doc_json("quadro")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.frente(doc, "F2")["ficha"]["objetivo"], "Vender mais.")
        self.assertNotIn("COMENT_MARCA", out)


class AT005_FichaNaoEhFase(Base):
    def test_frente_so_com_ficha_continua_sem_comecar(self):
        self.com_fila(FILA_SEM_CHAVES)   # contrato que fica: vale também para o leitor de antes da F38
        self.no_semente("sdd/frentes/F2.md", ficha())
        self.no_semente("sdd/frentes/F1.md", ficha(titulo="# F1 Loja"))
        rc, doc, out = self.doc_json("estado")
        self.assertEqual(rc, 0, out)
        for fid in ("F1", "F2"):
            self.assertEqual(self.frente(doc, fid)["estado"], "sem_comecar", out)
        self.assertEqual(self.frente(doc, "F1")["coluna"], "proximo")
        self.assertEqual(self.frente(doc, "F2")["coluna"], "depois")


class AT006_GravadorUmCommit(Base):
    def test_incluir_com_ficha_um_commit_com_os_dois_arquivos(self):
        antes = self.commits_main()
        arq = self.arquivo("f3.md", ficha(titulo="# {{CODIGO}} Agenda"))   # F59: o gravador dá o código (F3)
        rc, out = self.grava("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--prioridade", "média",
                             "--esforco", "elefante", "--ficha", arq)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes, "sem --push não envia")
        rc, out = self.grava("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--prioridade", "média",
                             "--esforco", "elefante", "--ficha", arq, "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/ROADMAP.md", "sdd/frentes/F3.md"})
        fila = self.no_bare()
        self.assertIn("- prioridade: média", fila)
        self.assertIn("- esforco: elefante", fila)
        self.assertEqual(self.no_bare("sdd/frentes/F3.md"), ficha(titulo="# F3 Agenda"))

    def test_verbo_ficha_um_commit_so_com_a_ficha(self):
        antes = self.commits_main()
        arq = self.arquivo("f1.md", ficha(titulo="# F1 Loja"))
        rc, out = self.grava("ficha", "F1", "--de", arq, "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.arquivos_do_topo(), {"sdd/frentes/F1.md"})
        self.assertEqual(self.git(self.bare, "log", "-1", "--format=%s", "main").strip(), "roadmap: ficha F1")
        rc, out = self.grava("ficha", "F1", "--de", arq, "--push")
        self.assertEqual(rc, 10, out)

    def test_ficha_invalida_ou_frente_inexistente_recusa(self):
        antes = self.commits_main()
        ruim = self.arquivo("ruim.md", ficha(titulo="# {{CODIGO}} Agenda").replace("## Decisões", "## Escolhas"))
        rc, out = self.grava("ficha", "F1", "--de", ruim, "--push")
        self.assertEqual(rc, 2, out)
        rc, out = self.grava("incluir", "--nome", "Agenda", "--features", "F3_AGENDA", "--ficha", ruim, "--push")
        self.assertEqual(rc, 2, out)
        boa = self.arquivo("boa.md", ficha())
        rc, out = self.grava("ficha", "F9", "--de", boa, "--push")
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.commits_main(), antes)


class AT007_FichaMudouNoMeio(Base):
    def test_ficha_da_outra_sessao_nao_e_sobrescrita(self):
        self.no_semente("sdd/frentes/F1.md", ficha(titulo="# F1 Loja"))
        b = self.clone("b")
        outra = ficha(objetivo="OUTRA_SESSAO", titulo="# F1 Loja")
        self.escreve(b, "sdd/frentes/F1.md", outra)
        self.commit(b, "roadmap: ficha F1")
        self.git(b, "push", "-q", "origin", "HEAD:refs/heads/outra")
        sha = self.git(b, "rev-parse", "HEAD").strip()
        cont = self.tmp / "recusas"
        cont.write_text("0", encoding="utf-8")
        h = self.bare / "hooks" / "pre-receive"
        h.write_text("#!/bin/sh\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                     "env -u GIT_QUARANTINE_PATH git update-ref refs/heads/main %s; exit 1; fi\nexit 0\n"
                     % (cont.as_posix(), cont.as_posix(), sha), encoding="utf-8")
        h.chmod(0o755)
        arq = self.arquivo("minha.md", ficha(objetivo="MINHA_SESSAO", titulo="# F1 Loja"))
        rc, out = self.grava("ficha", "F1", "--de", arq, "--push")
        self.assertEqual(rc, 20, out)
        self.assertIn("OUTRA_SESSAO", self.no_bare("sdd/frentes/F1.md"))


class AT008_ComandoFicha(Base):
    def test_prompt_de_inicio_e_sem_ficha(self):
        self.no_semente("sdd/frentes/F2.md", ficha())
        rc, out, _ = self.roda([BASH, LER, "ficha", "F2", "--prompt"], self.a)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.strip(), "PROMPT_SECRETO comece pelo editor.", out)
        rc, out = self.le("ficha", "F1", "--prompt")
        self.assertEqual(rc, 11, out)
        rc, out = self.le("ficha", "F2")
        self.assertEqual(rc, 0, out)
        self.assertIn("DIAG_SECRETO", out)

    def test_checar(self):
        boa = self.arquivo("boa.md", ficha())
        rc, out = self.le("ficha", "--checar", boa)
        self.assertEqual(rc, 0, out)
        for ruim in (ficha().replace("## Perguntas abertas\n", ""),
                     ficha().replace("## Objetivo", "## Objetivo\n\nx\n\n## Objetivo"),
                     ficha() + "\n## Anotações\n\nsolta\n"):
            rc, out = self.le("ficha", "--checar", self.arquivo("ruim.md", ruim))
            self.assertEqual(rc, 2, out)


class AT009_Compatibilidade(Base):
    ANTIGAS = {"id", "nome", "posicao", "estado", "coluna", "fase", "features", "depois_de", "espera", "branch",
               "onde", "ultimo_movimento", "fatias", "proxima", "por_que", "decisao", "apetite"}

    def test_fila_antiga_da_o_mesmo_json_mais_tres_chaves_nulas(self):
        self.com_fila(FILA_SEM_CHAVES)
        velho = self.tmp / "velho" / "roadmap.sh"
        velho.parent.mkdir()
        rc = subprocess.run(["git", "show", "origin/main:sdd/bin/roadmap.sh"], cwd=str(RAIZ), stdout=subprocess.PIPE)
        if rc.returncode != 0:
            self.skipTest("sem origin/main no repositório do pacote")
        velho.write_bytes(rc.stdout)
        rc_v, doc_v, out_v = self.doc_json("quadro", script=str(velho))
        rc_n, doc_n, out_n = self.doc_json("quadro")
        self.assertEqual((rc_v, rc_n), (0, 0), out_v + out_n)
        for fv, fn in zip(doc_v["frentes"], doc_n["frentes"]):
            self.assertTrue(self.ANTIGAS <= set(fn), fn)
            # F40 acrescentou cadastro, conclusao e investigacao (o contrato é só acréscimo)
            self.assertLessEqual(set(fn) - set(fv), {"prioridade", "esforco", "ficha", "cadastro", "conclusao",
                                                     "investigacao", "codigos"}, "só chaves novas entram")
            for k in self.ANTIGAS & set(fv):
                self.assertEqual(fv[k], fn[k], k)
            self.assertEqual((fn.get("prioridade"), fn.get("esforco"), fn.get("ficha")), (None, None, None))
        self.assertEqual(doc_v["formato"], doc_n["formato"])


class AT010_SkillsEMolde(unittest.TestCase):
    def test_molde_tem_as_sete_secoes_em_ordem(self):
        texto = MOLDE.read_text(encoding="utf-8")
        titulos = re.findall(r"^## (.+)$", texto, re.M)
        self.assertEqual(titulos, SECOES)
        self.assertIn("sdd/templates/FICHA_FRENTE_TEMPLATE.md", (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8"))

    def test_sdd_roadmap_monta_a_ficha_com_o_aluno(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        for termo in ("--ficha", "--prioridade", "--esforco", "ficha <ID> --de", "não sei", "Objetivo", "Benefícios",
                      "Principais funções", "formiga", "girafa", "elefante", "dado pessoal"):
            self.assertIn(termo, t, termo)

    def test_sdd_new_session_entrega_o_prompt_de_inicio(self):
        t = (SKILLS / "sdd-new-session" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("roadmap.sh ficha", t)
        self.assertIn("--prompt", t)
        self.assertIn("Prompt de início", t)


if __name__ == "__main__":
    unittest.main()
