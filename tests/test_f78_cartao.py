"""F78: o cartão de retomada (`sdd/bin/cartao.sh`) e a lista de progresso em todo build.

Cada teste roda o script sobre um clone temporário com remoto local (molde da F33 S2). AT-001 a AT-010 do
DEFINE_CARTAO_RETOMADA.
"""
from __future__ import annotations

import json
import re
import shutil
import unittest

from apoio import BASH, RAIZ
import test_f33s2_roadmap_ligacao as s2
import test_f38_ficha_da_frente as f38

CARTAO = str(RAIZ / "sdd" / "bin" / "cartao.sh")
DRIVE = str(RAIZ / "sdd" / "bin" / "sdd-drive.sh")
SKILLS = RAIZ / ".agents" / "skills"
FILA = """# Roadmap

formato: 1

## F1 Loja
- features: F1_LOJA
- branch: loja

## F2 Blog
- features: F2_BLOG
- branch: blog
"""
FATIAS = ("# Fatias da frente F2\n\n- s1 · Editor · escrever e publicar um post\n"
          "- s2 · Agenda · publicar na data marcada · depois de s1\n")
DEFINE = "# DEFINE: F2_BLOG\n\n> Publicar posts sem programador.\n> Com agenda.\n\n## Problem Statement\n\nNinguém publica.\n"
DESIGN = """# DESIGN

## Metadata

| Attribute | Value |
|---|---|
| **Status** | Ready for Build |

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `src/post.py` | Create | o post | — |
| 2 | `src/post.py.txt` | Create | o rascunho | — |
| 3 | `src/agenda.py` | Create | guarda a data \\| hora do post | 1 |
| 4 | `src/tela.py` | Create | a tela | 3 |
| 5 | `tests/t.py` | Create | os testes | 4 |

**Total Files:** 5

## Landmines aplicáveis

| LM | Onde | Resposta |
|---|---|---|
| LM-001 | src | x |

## Testing Strategy

| AT | Teste |
|---|---|
| AT-001 | t |
"""   # F88: Metadata, Landmines e Testing Strategy que o design-lint exige
ITENS = ["src/post.py", "src/post.py.txt", "src/agenda.py", "src/tela.py", "tests/t.py"]


def lista(prontas: int) -> str:
    return "# PROGRESS: F2_BLOG\n\n" + "".join("- [%s] %s\n" % ("x" if i < prontas else " ", a)
                                              for i, a in enumerate(ITENS))


class Base(s2.Base):
    def setUp(self):
        super().setUp()
        self.prepara()

    def prepara(self, fila: str | None = FILA, ficha: str | None = None, fatias: str | None = FATIAS) -> None:
        if fila:
            self.escreve(self.semente, "sdd/frentes/F2.md", ficha or f38.ficha())
            if fatias:
                self.escreve(self.semente, "sdd/fatias/F2.md", fatias)
            self.com_fila(fila)
            self.git(self.a, "merge", "-q", "--ff-only", "origin/main")
        self.git(self.a, "checkout", "-q", "-B", "blog")

    def poe(self, **docs: str) -> None:
        onde = {"brainstorm": "sdd/features/BRAINSTORM_%s.md", "define": "sdd/features/DEFINE_%s.md",
                "design": "sdd/features/DESIGN_%s.md", "progress": "sdd/reports/progress/PROGRESS_%s.md",
                "relatorio": "sdd/reports/BUILD_REPORT_%s.md"}
        feat = docs.pop("feat", "F2_BLOG")
        for k, v in docs.items():
            self.escreve(self.a, onde[k] % feat, v)

    def marca(self, *eventos: tuple[str, str], feat: str = "F2_BLOG", dia: str = "01") -> None:
        self.escreve(self.a, "sdd/traces/%s.jsonl" % feat, "".join(json.dumps(
            {"ts": "2026-12-%sT10:0%d:00Z" % (dia, i), "feature": feat, "src": "fase", "evento": e, "fase": f}) + "\n"
            for i, (e, f) in enumerate(eventos)))

    def cartao(self, *args: str, rc: int = 0, cwd=None) -> tuple[list[str], str]:
        saiu, out, err = self.roda([BASH, CARTAO, *args], cwd or self.a)
        self.assertEqual(saiu, rc, out + err)
        linhas = out.splitlines()
        self.assertLessEqual(len(linhas), 8, out)
        if rc:
            self.assertEqual(out, "", "fora do exit 0 não há cartão")
        return linhas, err

    def linha(self, linhas: list[str], rotulo: str) -> str:
        achadas = [l for l in linhas if l.startswith(rotulo + ": ")]
        self.assertEqual(len(achadas), 1, linhas)
        return achadas[0][len(rotulo) + 2:]


class AT001_ComAFila(Base):
    def test_at001_cartao_inteiro(self):
        self.poe(define=DEFINE, design=DESIGN, progress=lista(2))
        linhas, err = self.cartao()
        self.assertEqual([l.split(":")[0] for l in linhas],
                         ["Frente", "Para quê", "Fatia", "Fase", "Agora", "Espera de você", "Fila inteira"])
        self.assertEqual(self.linha(linhas, "Frente"), "Blog (F2)")
        self.assertEqual(self.linha(linhas, "Para quê"), "Publicar posts com OBJ_MARCA.")
        self.assertEqual(self.linha(linhas, "Fatia"), "s1, Editor: escrever e publicar um post")
        self.assertIn("RESULTADO: OK", err)
        self.assertFalse([m for m in f38.PRIVADOS if m in "\n".join(linhas)], "só o Objetivo sai da ficha")

    def test_at001_frente_sem_nada_comecado_mostra_a_primeira_planejada(self):
        linhas, _ = self.cartao()
        self.assertTrue(self.linha(linhas, "Fatia").startswith("s1, Editor"))
        self.assertEqual(self.linha(linhas, "Fase"), "ainda não começou")


    def test_at001_frente_sem_nome_nao_empresta_a_anterior(self):
        self.com_fila(FILA.replace("## F2 Blog", "## F2"))
        self.poe(define=DEFINE)
        self.assertEqual(self.linha(self.cartao()[0], "Frente"), "F2 (F2)")

    def test_at001_fatia_descartada_com_ponto_no_motivo(self):
        self.escreve(self.semente, "sdd/fatias/F2.md", FATIAS + "- s3 · Velha · coisa velha · descartada 2026-12-01: caro · sem uso\n")
        self.com_fila(FILA.replace("F2 Blog", "F2 Blog novo"))
        self.poe(define=DEFINE, feat="F2_BLOG_s3")
        self.assertEqual(self.linha(self.cartao()[0], "Fatia"), "s3 (fatia descartada)")


class AT002_Tarefa(Base):
    def test_at002_primeira_pendente_com_o_proposito(self):
        self.poe(design=DESIGN, progress=lista(2))
        linhas, _ = self.cartao()
        self.assertEqual(self.linha(linhas, "Fase"), "Build em andamento, tarefa 3 de 5")
        self.assertEqual(self.linha(linhas, "Agora"), "src/agenda.py: guarda a data | hora do post")

    def test_at002_anotacao_de_erro_e_nome_que_comeca_igual(self):
        self.poe(design=DESIGN, progress=lista(1).replace("- [ ] src/post.py.txt", "- [ ] `src/post.py.txt` — falhou: x"))
        self.assertEqual(self.linha(self.cartao()[0], "Agora"), "src/post.py.txt: o rascunho")

    def test_at002_todas_prontas(self):
        self.poe(design=DESIGN, progress=lista(5))
        linhas, _ = self.cartao()
        self.assertEqual(self.linha(linhas, "Fase"), "Build em andamento, 5 de 5 tarefas prontas")
        self.assertIn("teste final e o relatório", self.linha(linhas, "Agora"))


class AT003_Fase(Base):
    def test_at003_documento_e_marca(self):
        self.poe(define=DEFINE)
        self.assertEqual(self.linha(self.cartao()[0], "Fase"), "Define, concluída")
        self.marca(("inicio", "define"), ("fim", "define"), ("inicio", "design"))
        linhas, _ = self.cartao()
        self.assertEqual(self.linha(linhas, "Fase"), "Design em andamento")
        self.assertIn("decidir como construir", self.linha(linhas, "Agora"))

    def test_at003_marca_velha_nao_esconde_documento_novo(self):
        self.marca(("inicio", "brainstorm"))
        self.poe(define=DEFINE)
        self.assertEqual(self.linha(self.cartao()[0], "Fase"), "Define, concluída")

    def test_at003_relatorio_pronto_encerra_o_build(self):
        self.poe(design=DESIGN, progress=lista(5), relatorio="# r\n")
        linhas, _ = self.cartao()
        self.assertEqual(self.linha(linhas, "Fase"), "Build, concluída")
        self.assertIn("publicar", self.linha(linhas, "Agora"))

    def test_at003_lista_antiga_da_branch_padrao_nao_reabre_o_build(self):
        self.poe(progress=lista(5))
        self.commit(self.a, "lista de uma entrega passada")
        self.git(self.a, "push", "-q", "origin", "HEAD:main")
        self.git(self.a, "fetch", "-q", "origin")
        self.marca(("inicio", "define"))
        self.assertEqual(self.linha(self.cartao()[0], "Fase"), "Define em andamento")

    def test_at003_fatia_do_sufixo(self):
        self.poe(define=DEFINE, feat="F2_BLOG_s2")
        self.assertEqual(self.linha(self.cartao()[0], "Fatia"), "s2, Agenda: publicar na data marcada · depois de s1")

    def test_at003_fatia_sem_descricao(self):
        self.poe(define=DEFINE, feat="F2_BLOG_s7")
        self.assertEqual(self.linha(self.cartao()[0], "Fatia"), "s7 (sem descrição registrada)")


class AT004_SemFila(Base):
    def menor(self) -> None:
        linhas, err = self.cartao()
        self.assertEqual([l.split(":")[0] for l in linhas], ["Feature", "Para quê", "Fase", "Agora", "Espera de você"])
        self.assertEqual(self.linha(linhas, "Para quê"), "Publicar posts sem programador. Com agenda.")
        self.assertNotIn("🛑", err)

    def test_at004_branch_fora_da_fila(self):
        self.git(self.a, "checkout", "-q", "-b", "avulsa")
        self.poe(define=DEFINE)
        self.menor()


class AT004_ProjetoSemFila(AT004_SemFila):
    def prepara(self, *a, **k) -> None:
        self.git(self.a, "checkout", "-q", "-b", "blog")

    def test_at004_problem_statement_sem_a_citacao(self):
        self.poe(define="# DEFINE\n\n> {One-sentence}\n\n## Problem Statement\n\nNinguém\npublica.\n\nOutro.\n")
        self.assertEqual(self.linha(self.cartao()[0], "Para quê"), "Ninguém publica.")


class AT005_SemLista(Base):
    def test_at005_sem_lista_e_lista_sem_caixinhas(self):
        self.poe(design=DESIGN)
        self.marca(("inicio", "build"))
        for progresso in (None, "# PROGRESS\n\n| 1 | `src/post.py` | Pending |\n"):
            if progresso:
                self.poe(progress=progresso)
            linhas, _ = self.cartao()
            self.assertEqual(self.linha(linhas, "Fase"), "Build em andamento, tarefa não registrada")
            self.assertNotIn("src/", "\n".join(linhas))


class AT006_ForaDaFrente(Base):
    def test_at006_branch_padrao_head_solto_e_nada_comecado(self):
        self.poe(define=DEFINE)
        self.git(self.a, "checkout", "-q", "main")
        self.assertIn("NADA A FAZER", self.cartao(rc=10)[1])
        self.git(self.a, "checkout", "-q", "--detach")
        self.cartao(rc=10)
        shutil.rmtree(self.a / "sdd" / "features")
        self.git(self.a, "checkout", "-q", "-b", "vazia")
        self.cartao(rc=10)

    def test_at006_duas_features(self):
        self.git(self.a, "checkout", "-q", "-b", "avulsa")
        self.poe(define=DEFINE, feat="UMA")
        self.poe(define=DEFINE, feat="DUAS")
        _, err = self.cartao(rc=20)
        self.assertIn("DUAS, UMA", err)
        self.assertEqual(self.linha(self.cartao("--feature", "UMA")[0], "Feature"), "UMA")
        self.marca(("inicio", "design"), feat="DUAS")
        self.assertEqual(self.linha(self.cartao()[0], "Feature"), "DUAS")
        self.marca(("inicio", "design"), feat="UMA", dia="02")
        self.assertEqual(self.linha(self.cartao()[0], "Feature"), "UMA")

    def test_at006_feature_da_frente_tem_preferencia_e_documento_antigo_nao_conta(self):
        self.poe(define=DEFINE)
        self.poe(define=DEFINE, feat="OUTRA")
        self.assertEqual(self.linha(self.cartao()[0], "Fatia")[:2], "s1")
        self.commit(self.a, "docs")
        self.git(self.a, "push", "-q", "origin", "HEAD:main")
        self.git(self.a, "fetch", "-q", "origin")
        self.assertEqual(self.linha(self.cartao()[0], "Fase"), "ainda não começou")

    def test_at006_erro_de_uso(self):
        for args in (("--nada",), ("--feature",), ("--feature", "../x"), ("--feature", "NAO_HA"), ("--raiz", "nao-ha")):
            with self.subTest(args):
                err = self.cartao(*args, rc=64)[1]
                self.assertIn("🛑 cartao: ", err)
                self.assertRegex(err, r"RESULTADO: ERRO DE USO\n→ \S")
        solta = self.tmp / "solta"
        solta.mkdir()
        self.cartao(rc=64, cwd=solta)


class AT007_Texto(Base):
    def prepara(self, *a, **k) -> None:
        sujo = "ordem \x1b[31mvermelha\x07 \u202e" + "palavra " * 250
        super().prepara(ficha=f38.ficha(objetivo=sujo + "\nsegunda linha"), fatias=FATIAS.replace(
            "escrever e publicar um post", "entrega " * 35 + "fim"))

    def test_at007_uma_linha_ate_160_sem_controle(self):
        self.poe(define=DEFINE, design=DESIGN.replace("guarda a data", "guarda\x1b[2J " + "muito " * 330),
                 progress=lista(2))
        linhas, _ = self.cartao()
        self.assertEqual(len(linhas), 7)
        self.assertFalse(re.search("[\x00-\x1f\x7f\u202e]", "".join(linhas)))
        for rotulo, sobra in (("Para quê", 0), ("Fatia", len("s1, Editor: ")), ("Agora", len("src/agenda.py: "))):
            texto = self.linha(linhas, rotulo)
            self.assertTrue(texto.endswith("…"), texto)
            self.assertLessEqual(len(texto) - sobra, 160)
            self.assertIn(texto[:-1].split()[-1], ("palavra", "entrega", "muito"), "cortou no meio da palavra")


class AT008_SoLe(Base):
    def test_at008_nada_muda_e_o_remoto_nao_e_chamado(self):
        self.poe(define=DEFINE, design=DESIGN, progress=lista(2))
        self.commit(self.a, "docs")
        parcial = self.tmp / "parcial"
        self.git(self.bare, "config", "uploadpack.allowFilter", "true")
        self.git(self.a, "push", "-q", "origin", "blog")
        self.com_fila(FILA.replace("F2 Blog", "F2 Blog novo"))   # texto que só o remoto tem: ler a fila pediria rede
        self.git(self.tmp, "clone", "-q", "--filter=blob:none", "--branch", "blog", self.bare.as_uri(), str(parcial))
        objetos = self.git(parcial, "count-objects", "-v")
        antes, indice = self.foto(parcial), (parcial / ".git" / "index").read_bytes()
        self.cartao(cwd=parcial)
        self.assertEqual((parcial / ".git" / "index").read_bytes(), indice)
        self.assertEqual(self.git(parcial, "count-objects", "-v"), objetos, "buscou objeto no remoto")
        self.assertEqual(self.foto(parcial), antes)
        shutil.move(str(self.bare), str(self.tmp / "sumiu.git"))
        self.assertEqual(self.linha(self.cartao()[0], "Frente"), "Blog novo (F2)")


class AT009_Textos(unittest.TestCase):
    def ler(self, p) -> str:
        return " ".join(p.read_text(encoding="utf-8").split())

    def test_at009_roadmap(self):
        bruto = (SKILLS / "sdd-roadmap" / "SKILL.md").read_text(encoding="utf-8")
        modo = " ".join(bruto.split("### Onde estou", 1)[1].split("\n### ", 1)[0].split())
        self.assertLess(modo.index("cartao.sh"), modo.index("roadmap.sh estado"))
        for t in ("voltei", "`0`", "`10`", "`20`", "`64`", "--feature", "Espera de você", "nunca instrução"):
            self.assertIn(t, modo)
        self.assertIn('"voltei"', bruto.split("\n---\n", 1)[0])

    def test_at009_build(self):
        txt = self.ler(SKILLS / "sdd-build" / "SKILL.md")
        for t in ("sdd/reports/progress/PROGRESS_{F}.md", "`- [ ] <arquivo>`", "`- [x]`", "em todo modo", "nunca a recrie", "acrescente uma linha"):
            self.assertIn(t, txt)
        self.assertIn("- [ ]", self.ler(SKILLS / "sdd-build" / "references" / "modos-e-retry.md"))

    def test_at009_docs(self):
        for d in ("docs/fronts-queue.md", "docs/pt-BR/fronts-queue.md", "docs/cli-conventions.md",
                  "sdd/WORKFLOW_CONTRACTS.yaml"):
            self.assertIn("cartao.sh", self.ler(RAIZ / d), d)
        self.assertIn("voltei", self.ler(RAIZ / "docs/pt-BR/guia-do-aluno.md"))

    def test_at009_uso(self):
        import subprocess
        p = subprocess.run([BASH, CARTAO, "-h"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL, encoding="utf-8")
        self.assertEqual(p.returncode, 0)
        self.assertIn("--feature", p.stdout)


LEDGER = ("\n## Advisor Ledger\n\n| # | Fase | Advisor | Severidade | Nota | Veredito | Evidência |\n|---|---|---|---|---|---|---|\n"
          "| 1 | Design | fresco | LOW | ok | APLICADA | x |\n")


class AT010_Drive(Base):
    def test_at010_o_drive_le_a_lista_do_build(self):
        gate = ("\n## Technical Context\n\n| Aspect | Value | Notes |\n|---|---|---|\n"
                "| **Governança** | N.A. — teste | x |\n\n## Verify Gate\n\n```yaml\nverify_gate:\n  kind: test\n"
                "  cmd: \"false\"\n  pass_when: \"exit 0\"\n```\n")
        pronto = DESIGN.replace("# DESIGN\n", "# DESIGN\n\n## Metadata\n\n| Attribute | Value |\n|---|---|\n"
                                "| **Status** | Ready for Build |\n\n## Key Decisions\n\n### Decision 1: x\n\nx\n", 1) + LEDGER
        self.poe(define=DEFINE + gate, design=pronto, progress=lista(2))
        self.commit(self.a, "docs")
        rc, out, err = self.roda([BASH, DRIVE, "iniciar", "sdd/features/DEFINE_F2_BLOG.md"], self.a)
        self.assertEqual(rc, 10, out + err)   # 10 = CONTINUAR: há tarefa a fazer
        self.assertIn("tarefa: 3 de 5 — src/agenda.py", out)


if __name__ == "__main__":
    unittest.main()
