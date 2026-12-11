"""F59 s2: o código da feature (F<n>.<k>) e da fatia (F<n>.<k>/s<m>), pela posição na fila.

`roadmap.sh codigo <FEATURE>` lê a posição k da feature na linha `features` da frente F<n>; o `quadro --json` e o
`estado --json` ganham `codigos` (por frente) e `codigo` (por fatia), só acréscimo; o `lint` avisa o código gravado
num DEFINE ou ledger que descolou da posição. Remoto temporário (molde das F33 S2, F38 e F40). AT-001 a AT-008 do
DEFINE_CODIGO_DE_CATALOGO_s2.
"""
from __future__ import annotations

import copy
import subprocess
import unittest

from apoio import RAIZ
import test_f38_ficha_da_frente as f38

SKILLS = RAIZ / ".agents" / "skills"
FASES = ("sdd-define", "sdd-design", "sdd-build", "sdd-release")
FILA7 = """# Roadmap

formato: 1

## F7 Loja
- features: LOJA_A, LOJA_B, LOJA_C, LOJA_D_s3

## LOJA Loja antiga
- features: LOJA_X

## F059 Velha
- features: VELHA_Y
"""
FILA5 = """# Roadmap

formato: 1

## F5 Agenda
- features: A, B

## LOJA Loja
- features: C
"""
AVISO = "código gravado diferente da posição"


def define(codigo: str | None) -> str:
    linha = "| **Código** | %s |\n" % codigo if codigo else ""
    return ("# DEFINE: x\n\n## Metadata\n\n| Attribute | Value |\n|-----------|-------|\n| **Feature** | X |\n"
            + linha + "| **Status** | Ready for Design |\n")


def ledger(feature: str, fatia: str, codigo: str | None = None) -> str:
    return ("feature_id: %s\n" % feature + ("feature_codigo: %s\n" % codigo if codigo else "")
            + "slice_id: %s\nversao: 1.0.0\nestado: parcial\n" % fatia)


def sem_s2(doc: dict) -> dict:
    """O documento sem as chaves da s2 (o que o leitor de antes já dava)."""
    d = copy.deepcopy(doc)
    for f in d["frentes"]:
        f.pop("codigos", None)
        for c in f["fatias"]:
            c.pop("codigo", None)
    return d


class Base(f38.Base):
    FILA = FILA7

    def setUp(self):
        super().setUp()
        self.com_fila(self.FILA)

    def codigo(self, nome: str) -> tuple[int, str]:
        return self.le("codigo", nome)


# ======================================================================================================================
class AT001_CodigoPelaPosicao(Base):
    def test_posicao_a_partir_de_1(self):
        for nome, esperado in (("LOJA_A", "F7.1"), ("LOJA_B", "F7.2"), ("LOJA_C", "F7.3")):
            rc, out = self.codigo(nome)
            self.assertEqual(rc, 0, out)
            self.assertIn("CODIGO: %s\n" % esperado, out)
            self.assertIn("RESULTADO: OK", out)

    def test_sufixo_da_fatia(self):
        rc, out = self.codigo("LOJA_B_s2")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F7.2/s2\n", out)

    def test_nome_inteiro_primeiro(self):
        rc, out = self.codigo("LOJA_D_s3")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F7.4\n", out)


class AT002_SemCodigo(Base):
    def test_fora_da_fila_e_id_em_texto_saem_10(self):
        for nome in ("NADA", "NADA_s2", "LOJA_X", "LOJA_X_s2", "VELHA_Y"):
            rc, out = self.codigo(nome)
            self.assertEqual(rc, 10, "%s: %s" % (nome, out))
            self.assertNotIn("CODIGO:", out, nome)
            self.assertIn("RESULTADO: NADA A FAZER", out)

    def test_nome_fora_do_molde_sai_64(self):
        for args in (("codigo", "a b"), ("codigo",), ("codigo", "LOJA_A", "--json"), ("codigo", "-x")):
            rc, out = self.le(*args)
            self.assertEqual(rc, 64, "%s: %s" % (args, out))
            self.assertNotIn("CODIGO:", out)


class AT002_FilaComFeatureRepetida(Base):
    FILA = FILA5

    def test_codigo_reprova_como_todo_verbo(self):
        for fila in (FILA5.replace("- features: C", "- features: A"), FILA5.replace("A, B", "A, B, A")):
            self.com_fila(fila)
            rc, out = self.codigo("A")
            self.assertEqual(rc, 2, out)
            self.assertNotIn("CODIGO:", out)
            self.assertIn("RESULTADO: REPROVOU", out)


class AT002_SemFila(f38.Base):
    def setUp(self):
        super().setUp()
        self.git(self.semente, "rm", "-q", "sdd/ROADMAP.md")
        self.commit(self.semente, "sem fila")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def test_sem_fila_sai_11(self):
        rc, out = self.le("codigo", "LOJA_A")
        self.assertEqual(rc, 11, out)
        self.assertNotIn("CODIGO:", out)


class AT003_Json(Base):
    FILA = FILA5

    def setUp(self):
        super().setUp()
        self.no_semente("sdd/releases/A/s1_v1.0.0.yaml", ledger("A", "s1"))
        self.no_semente("sdd/releases/A/fix-1_v1.0.1.yaml", ledger("A", "fix-1"))
        self.no_semente("sdd/releases/C/s1_v1.0.0.yaml", ledger("C", "s1"))

    def test_codigos_e_fatias(self):
        for cmd in ("quadro", "estado"):
            rc, doc, out = self.doc_json(cmd)
            self.assertEqual(rc, 0, out)
            self.assertEqual(doc["formato"], 1)
            f5, loja = self.frente(doc, "F5"), self.frente(doc, "LOJA")
            self.assertEqual(f5["codigos"], {"A": "F5.1", "B": "F5.2"})
            self.assertEqual(list(f5["codigos"]), ["A", "B"])
            self.assertIsNone(loja["codigos"])
            por_slice = {c["slice"]: c["codigo"] for c in f5["fatias"]}
            self.assertEqual(por_slice, {"s1": "F5.1/s1", "fix-1": None})
            self.assertEqual([c["codigo"] for c in loja["fatias"]], [None])

    def test_so_acrescimo_comparado_com_a_main(self):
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
            self.assertEqual(sem_s2(doc_v), sem_s2(doc_n))
            self.assertIn("codigos", doc_n["frentes"][0])


class AT004_LintAvisa(Base):
    FILA = FILA5

    def avisos(self) -> list:
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        return [l for l in out.splitlines() if AVISO in l]

    def test_codigo_descolado_avisa_com_arquivo(self):
        self.no_semente("sdd/features/DEFINE_B.md", define("F5.1"))
        self.no_semente("sdd/archive/A/DEFINE_A_s2.md", define("F5.2/s2"))
        self.no_semente("sdd/releases/A/s1_v1.0.0.yaml", ledger("A", "s1", "F5.9"))
        avisos = self.avisos()
        self.assertEqual(len(avisos), 3, avisos)
        for caminho, gravado, certo in (("sdd/features/DEFINE_B.md", "F5.1", "F5.2"),
                                        ("sdd/archive/A/DEFINE_A_s2.md", "F5.2/s2", "F5.1"),
                                        ("sdd/releases/A/s1_v1.0.0.yaml", "F5.9", "F5.1")):
            linha = [a for a in avisos if caminho in a]
            self.assertEqual(len(linha), 1, (caminho, avisos))
            self.assertIn(gravado, linha[0])
            self.assertIn(certo, linha[0])

    def test_codigo_certo_nao_avisa(self):
        self.no_semente("sdd/features/DEFINE_A.md", define("F5.1"))
        self.no_semente("sdd/archive/B/DEFINE_B_s2.md", define("F5.2/s2"))
        self.no_semente("sdd/releases/B/s1_v1.0.0.yaml", ledger("B", "s1", "F5.2"))
        self.assertEqual(self.avisos(), [])


class AT005_ContratoQueFica(Base):
    FILA = FILA5

    def test_antigos_sem_codigo_nao_avisam(self):
        self.no_semente("sdd/features/DEFINE_A.md", define(None))
        self.no_semente("sdd/releases/B/s1_v1.0.0.yaml", ledger("B", "s1"))
        rc, out = self.le("lint")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(AVISO, out)

    def test_feature_repetida_reprova(self):
        for fila in (FILA5.replace("- features: C", "- features: A"), FILA5.replace("A, B", "A, B, A")):
            self.com_fila(fila)
            for args in (("lint",),):
                rc, out = self.le(*args)
                self.assertEqual(rc, 2, "%s: %s" % (args, out))
                self.assertIn("RESULTADO: REPROVOU", out)


class AT006_DefineELedger(unittest.TestCase):
    def ler(self, rel: str) -> str:
        return (RAIZ / rel).read_text(encoding="utf-8")

    def test_molde_do_define_tem_a_linha(self):
        t = self.ler("sdd/templates/DEFINE_TEMPLATE.md")
        self.assertRegex(t, r"\| \*\*Código\*\* \|")
        self.assertIn("roadmap.sh codigo", t)

    def test_skills_e_ledger_gravam_o_codigo(self):
        d = self.ler(".agents/skills/sdd-define/SKILL.md")
        self.assertIn("**Código**", d)
        self.assertIn("roadmap.sh codigo", d)
        for rel in (".agents/skills/sdd-release/SKILL.md", ".agents/skills/sdd-release/references/ledger.md"):
            t = self.ler(rel)
            self.assertIn("feature_codigo", t, rel)
            self.assertIn("roadmap.sh codigo", t, rel)
            self.assertRegex(t, r"(omit|de fora)", rel)
        self.assertRegex(self.ler(".agents/skills/sdd-release/references/ledger.md"), r"(?m)^feature_codigo: F\d+\.\d+ ")


class AT007_Status(unittest.TestCase):
    def test_fases_terminam_o_status_com_o_codigo(self):
        for s in FASES:
            t = (SKILLS / s / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("roadmap.sh codigo", t, s)
            self.assertIn("· F59.1/s2", t, s)
            self.assertIn("1. **Status** — uma linha que começa pelo nome da fase", t, s)


class AT008_Docs(unittest.TestCase):
    def test_docs_citam_verbo_posicao_e_aviso(self):
        for doc, posicao in (("docs/fronts-queue.md", "from 1"), ("docs/pt-BR/fronts-queue.md", "a partir de 1")):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for termo in ("roadmap.sh codigo", "`codigos`", posicao, AVISO if "pt-BR" in doc else "differs"):
                self.assertIn(termo, t, "%s sem %s" % (doc, termo))


if __name__ == "__main__":
    unittest.main()
