"""F59 s1: o gravador dá o código da frente (F<n>).

`roadmap-gravar.sh incluir` sem ID calcula F<maior+1> sobre a padrão buscada, recalcula no reenvio, troca o marcador
{{CODIGO}} da ficha e da investigação e diz o código na saída; ID posicional é erro de uso; o lint avisa frente nova
com ID em texto e ID com zero à esquerda. Remoto temporário (molde das F33 S2, F38 e F40). AT-001 a AT-008 do
DEFINE_CODIGO_DE_CATALOGO.
"""
from __future__ import annotations

import copy
import re
import subprocess
import unittest

from apoio import RAIZ
import test_f33s2_roadmap_ligacao as s2
import test_f38_ficha_da_frente as f38

SKILLS = RAIZ / ".agents" / "skills"
MARCA = "{{CODIGO}}"
FILA = f38.FILA   # F1 Loja, F2 Blog
FILA_TEXTO = """# Roadmap

formato: 1

## LOJA Loja
- features: LOJA

## BLOG Blog
- features: BLOG
"""
INVEST = "# Investigação {{CODIGO}}\n\nA frente {{CODIGO}} parte de 3 status de pedido.\n"


def sem_s2(doc: dict) -> dict:
    """O documento sem as chaves que a s2 acrescentou (vale antes e depois de ela chegar à main)."""
    d = copy.deepcopy(doc)
    for f in d["frentes"]:
        f.pop("codigos", None)
        for c in f["fatias"]:
            c.pop("codigo", None)
    return d


def ficha_marcada(titulo: str = "# {{CODIGO}} Agenda") -> str:
    return f38.ficha(titulo=titulo).replace("PROMPT_SECRETO comece", "Abra a frente {{CODIGO}} e comece")


class Base(f38.Base):
    def incluir(self, *extra: str, nome: str = "Agenda", features: str = "AGENDA") -> tuple[int, str]:
        return self.grava("incluir", "--nome", nome, "--features", features, *extra)

    def ids_no_bare(self) -> list:
        return re.findall(r"^## (\S+)", self.no_bare() or "", re.M)


# ======================================================================================================================
class AT001_Proximo(Base):
    def test_fila_com_f1_e_f2_da_f3(self):
        rc, out = self.incluir("--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F3", out)
        self.assertIn("ENVIADO:", out)
        self.assertEqual(self.ids_no_bare(), ["F1", "F2", "F3"])
        self.assertIn("## F3 Agenda", self.no_bare())

    def test_ficha_e_investigacao_soltas_contam(self):
        self.no_semente("sdd/frentes/F9.md", f38.ficha(titulo="# F9 Solta"))
        self.no_semente("sdd/investigacoes/F12.md", "# solta\n")
        rc, out = self.incluir("--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F13", out)
        self.assertIn("## F13 Agenda", self.no_bare())

    def test_fila_so_com_ids_em_texto_da_f1(self):
        self.com_fila(FILA_TEXTO)
        rc, out = self.incluir("--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F1", out)
        self.assertEqual(self.ids_no_bare(), ["LOJA", "BLOG", "F1"])

    def test_zero_a_esquerda_nao_conta(self):
        self.com_fila(FILA + "\n## F059 Velha\n- features: VELHA\n")
        rc, out = self.incluir("--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F3", out)


class AT002_Reenvio(Base):
    def test_outra_sessao_inclui_e_o_codigo_e_recalculado(self):
        self.outra_sessao(FILA + "\n## F3 Outra\n- features: OUTRA\n")
        rc, out = self.incluir("--ficha", self.arquivo("f.md", ficha_marcada()),
                               "--investigacao", self.arquivo("i.md", INVEST), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("o código mudou: F3 → F4", out)
        self.assertIn("CODIGO: F4", out)
        self.assertEqual(self.ids_no_bare(), ["F1", "F2", "F3", "F4"])
        self.assertIn("## F3 Outra", self.no_bare())
        self.assertIn("## F4 Agenda", self.no_bare())
        self.assertIsNone(self.no_bare("sdd/frentes/F3.md"), "a ficha nossa não pode ir para o código velho")
        fic = self.no_bare("sdd/frentes/F4.md")
        self.assertTrue(fic.startswith("# F4 Agenda"), fic)
        self.assertIn("Abra a frente F4", fic)
        self.assertNotIn("F3", fic)
        self.assertIn("A frente F4 parte", self.no_bare("sdd/investigacoes/F4.md"))

    def test_primeiro_envio_entrou_e_nao_duplica(self):
        # o 1º push entra e o remoto responde erro (a resposta se perdeu): o hook copia os objetos da quarentena,
        # põe a main no commit recebido e recusa; na 2ª tentativa o gravador acha a mudança já lá
        cont = self.tmp / "uma"
        cont.write_text("0", encoding="utf-8")
        pre = self.bare / "hooks" / "pre-receive"
        pre.write_text("#!/bin/sh\nread velho novo ref\nif [ \"$(cat '%s')\" = 0 ]; then echo 1 > '%s'; "
                       "cp -R \"$GIT_QUARANTINE_PATH\"/. objects/; "
                       "env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES "
                       "git update-ref refs/heads/main \"$novo\"; exit 1; fi\nexit 0\n"
                       % (cont.as_posix(), cont.as_posix()), encoding="utf-8")
        pre.chmod(0o755)
        antes = self.commits_main()
        rc, out = self.incluir("--ficha", self.arquivo("f.md", ficha_marcada()), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F3", out)
        self.assertEqual(self.commits_main(), antes + 1)
        self.assertEqual(self.ids_no_bare(), ["F1", "F2", "F3"])


class AT003_Marcador(Base):
    def test_ficha_e_investigacao_com_o_codigo_no_lugar_do_marcador(self):
        rc, out = self.incluir("--ficha", self.arquivo("f.md", ficha_marcada()),
                               "--investigacao", self.arquivo("i.md", INVEST), "--push")
        self.assertEqual(rc, 0, out)
        fic, inv = self.no_bare("sdd/frentes/F3.md"), self.no_bare("sdd/investigacoes/F3.md")
        for doc in (fic, inv):
            self.assertNotIn(MARCA, doc)
        self.assertTrue(fic.startswith("# F3 Agenda"), fic)
        self.assertIn("Abra a frente F3", fic)
        self.assertEqual(inv, INVEST.replace(MARCA, "F3"))

    def test_titulo_com_codigo_escrito_a_mao_e_recusado(self):
        antes = self.no_bare()
        rc, out = self.incluir("--ficha", self.arquivo("f.md", ficha_marcada(titulo="# F77 Agenda")), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn(MARCA, out)
        self.assertEqual(self.no_bare(), antes)
        self.assertIsNone(self.no_bare("sdd/frentes/F77.md"))

    def test_verbo_ficha_troca_o_marcador_pelo_id_dado(self):
        rc, out = self.grava("ficha", "F1", "--de", self.arquivo("f.md", ficha_marcada()), "--push")
        self.assertEqual(rc, 0, out)
        fic = self.no_bare("sdd/frentes/F1.md")
        self.assertNotIn(MARCA, fic)
        self.assertTrue(fic.startswith("# F1 Agenda"), fic)


class AT004_IdPosicional(Base):
    def test_id_posicional_e_erro_de_uso_sem_rede(self):
        antes = self.no_bare()
        self.git(self.a, "remote", "set-url", "origin", str(self.tmp / "nao-existe.git"))
        rc, out = self.grava("incluir", "F3", "--nome", "Agenda", "--features", "AGENDA", "--push")
        self.assertEqual(rc, 64, out)
        self.assertIn("RESULTADO: ERRO DE USO", out)
        self.assertIn("tire o ID", out)
        self.assertNotIn("não consegui buscar", out)
        self.assertEqual(self.no_bare(), antes)


class AT005_SemPush(Base):
    def test_mostra_o_codigo_provisorio_e_nao_envia(self):
        antes = self.no_bare()
        rc, out = self.incluir()
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO PROVISÓRIO: F3", out)
        self.assertIn("pode mudar no envio", out)
        self.assertIn("+## F3 Agenda", out)
        self.assertEqual(self.no_bare(), antes)


class AT006_Lint(s2.Base):
    """Sem a fila F1/F2 do setUp: a ordem dos commits é a do teste."""

    def avisos(self) -> str:
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        return "\n".join(l for l in out.splitlines() if "AVISO" in l)

    def test_texto_depois_da_primeira_numerada_avisa(self):
        self.com_fila("# Roadmap\n\nformato: 1\n\n## BLOG Blog\n- features: BLOG\n")
        self.com_fila("# Roadmap\n\nformato: 1\n\n## BLOG Blog\n- features: BLOG\n\n## F1 Loja\n- features: F1_LOJA\n")
        self.com_fila("# Roadmap\n\nformato: 1\n\n## BLOG Blog\n- features: BLOG\n\n## F1 Loja\n- features: F1_LOJA\n"
                      "\n## LOJA2 Outra\n- features: LOJA2\n")
        av = self.avisos()
        self.assertIn("LOJA2", av)
        self.assertNotIn("BLOG", av)

    def test_zero_a_esquerda_avisa(self):
        self.com_fila(FILA + "\n## F059 Velha\n- features: VELHA\n")
        self.assertIn("F059", self.avisos())

    def test_so_fila_sem_os_avisos(self):
        self.com_fila(FILA + "\n## F059 Velha\n- features: VELHA\n")
        rc, out = self.le("lint", "--so-fila")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("F059", out)


class AT007_FrentesEmTexto(Base):
    def setUp(self):
        super().setUp()
        self.com_fila(FILA_TEXTO)

    def test_verbos_aceitam_id_em_texto(self):
        casos = [("feature", "LOJA", "LOJA_B"), ("mover", "BLOG", "--topo"), ("editar", "LOJA", "--por-que", "vender"),
                 ("ficha", "LOJA", "--de", self.arquivo("f.md", f38.ficha(titulo="# LOJA Loja"))),
                 ("investigacao", "BLOG", "--de", self.arquivo("i.md", "# inv\n")),
                 ("encerrar", "LOJA", "--motivo", "pronto"), ("descartar", "BLOG", "--motivo", "saiu")]
        for c in casos:
            rc, out = self.grava(*c, "--push")
            self.assertEqual(rc, 0, "%s: %s" % (c[0], out))
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)

    def test_json_igual_ao_da_main(self):
        velho = self.tmp / "velho" / "roadmap.sh"
        velho.parent.mkdir()
        rc = subprocess.run(["git", "show", "origin/main:sdd/bin/roadmap.sh"], cwd=str(RAIZ), stdout=subprocess.PIPE)
        if rc.returncode != 0:
            self.skipTest("sem origin/main no repositório do pacote")
        velho.write_bytes(rc.stdout)
        for cmd in ("quadro", "estado"):
            rc_v, doc_v, out_v = self.doc_json(cmd, script=str(velho))
            rc_n, doc_n, out_n = self.doc_json(cmd)
            self.assertEqual((rc_v, rc_n), (0, 0), out_v + out_n)
            self.assertEqual(sem_s2(doc_v), sem_s2(doc_n))   # F59 s2: só acréscimo (codigos, codigo da fatia)


class AT008_SkillsEDocs(unittest.TestCase):
    def test_sdd_roadmap_inclui_sem_id(self):
        t = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("próximo número livre", t)
        self.assertNotRegex(t, r"incluir <ID>")
        for termo in ("incluir --nome", MARCA, "CODIGO:"):
            self.assertIn(termo, t, termo)

    def test_sdd_new_session_mostra_o_codigo(self):
        t = (SKILLS / "sdd-new-session" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("CODIGO:", t)

    def test_molde_da_ficha_usa_o_marcador(self):
        t = (RAIZ / "sdd" / "templates" / "FICHA_FRENTE_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertTrue(t.startswith("# " + MARCA), t[:60])

    def test_docs_citam_o_incluir_sem_id_e_o_marcador(self):
        for doc in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            self.assertNotRegex(t, r"incluir <ID>", doc)
            for termo in ("incluir --nome", MARCA):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))


if __name__ == "__main__":
    unittest.main()
