"""F78 s2: palavras simples e o cartão nas fronteiras (abertura das 6 fases e cada tarefa do Build).

Cada teste roda os scripts de verdade sobre um clone temporário com remoto local (molde da F78 s1). AT-001 a AT-010 do
DEFINE_CARTAO_RETOMADA_s2.
"""
from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
import unittest

from apoio import BASH, RAIZ
import test_f38_ficha_da_frente as f38
import test_f78_cartao as s1

BIN = RAIZ / "sdd" / "bin"
SKILLS = RAIZ / ".agents" / "skills"
FASES = {"brainstorm": "Brainstorm", "define": "Define", "ux-review": "Revisão de UX", "design": "Design",
         "build": "Build", "release": "Release"}
FRASE = "Qualquer pessoa da equipe publica um texto sozinha."
DEFINE = s1.DEFINE.replace("\n\n> ", "\n\n> **Em palavras simples:** %s\n>\n> " % FRASE, 1)
MANIFEST = """| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `src/post.py` | Create | o post | — |
| 2 | `src/a.py`, `src/b.py` | Create | os dois lados | 1 |
| 3 | `src/post.py` | Modify | a data do post | 2 |
| 4 | `src/tela.py` | Create | a tela | 3 |
| 5 | `tests/t.py` | Create | os testes | 4 |
"""
ITENS = ["src/post.py", "src/a.py", "src/post.py", "src/tela.py", "tests/t.py"]
TEXTOS = {1: ("Guardar o texto escrito.", "O texto volta igual ao abrir de novo."),
          2: ("Ligar quem escreve a quem revisa.", "O revisor vê o texto na lista dele."),
          3: ("Deixar escolher o dia de publicar.", "O texto sai no dia marcado."),
          4: ("Mostrar tudo numa página.", "A página abre com a lista."),
          5: ("Conferir o conjunto.", "A conferência passa.")}


def tabela(textos: dict = TEXTOS) -> str:
    return "\n## Tarefas em palavras simples\n\n| # | O que muda | Pronto quando |\n|---|---|---|\n" + "".join(
        "| %s | %s | %s |\n" % (n, a, b) for n, (a, b) in textos.items())


def design(textos: dict | None = TEXTOS) -> str:
    antes, resto = s1.DESIGN.split("| # | Arquivo |", 1)
    depois = resto.split("**Total Files:** 5\n", 1)[1]
    antes = antes.replace("## File Manifest", "## Key Decisions\n\n### Decision 1: x\n\n**Context:** x\n**Choice:** x\n"
                          "**Rationale:** x\n**Alternatives Rejected:** x\n\n## File Manifest", 1)
    return antes + MANIFEST + "\n**Total Files:** 5\n" + (tabela(textos) if textos is not None else "") + depois


def lista(prontas: int) -> str:
    return "# PROGRESS: F2_BLOG\n\n" + "".join("- [%s] %s\n" % ("x" if i < prontas else " ", a)
                                              for i, a in enumerate(ITENS))


def modulo(nome: str):
    velho, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec = importlib.util.spec_from_file_location("teste_" + nome.replace("-", "_"), BIN / (nome + ".py"))
        m = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = m
        spec.loader.exec_module(m)
        return m
    finally:
        sys.dont_write_bytecode = velho


def texto(*partes: str) -> str:
    return " ".join(RAIZ.joinpath(*partes).read_text(encoding="utf-8").split())


class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.env["SDD_OPEN_CHECK_UPDATES"] = "0"   # sem consulta de versão: nada de rede

    def abertura(self, fase: str, bin_=BIN, skill: str | None = None) -> list[str]:
        rc, out, err = self.roda([BASH, str(bin_ / "abertura.sh"), "--skill", skill or "sdd-" + fase, "--versao", "1.0.0",
                                  "--raiz", str(self.a)], self.tmp, self.env)
        self.assertEqual((rc, err), (0, ""), out)
        return out.splitlines()

    def itens(self, linhas: list[str]) -> list[str]:
        return [l[2:] for l in linhas if l.startswith("- ")]

    def auto(self, fase: str = "design") -> list[str]:
        return self.itens(self.abertura(fase))

    def da_tarefa(self, *args: str, rc: int = 0) -> list[str]:
        saiu, out, err = self.roda([BASH, s1.CARTAO, "--tarefa", *args], self.a)
        self.assertEqual(saiu, rc, out + err)
        if rc:
            self.assertEqual(out, "")
        self.assertEqual(len(self.itens(out.splitlines())), len(out.splitlines()), out)
        self.assertLessEqual(len(out.splitlines()), 2)
        return self.itens(out.splitlines())

    def py(self, script: str, *args: str) -> tuple[int, str]:
        rc, out, err = self.roda([sys.executable, str(BIN / script), *args], self.a)
        return rc, out + err

    def copia_bin(self):
        destino = self.tmp / "bin-copia"
        shutil.copytree(str(BIN), str(destino), ignore=shutil.ignore_patterns("__pycache__"))
        return destino


class AT001_CartaoNaAbertura(Base):
    def test_f78s2_at001_as_seis_fases(self):
        self.poe(define=DEFINE, design=design())
        for fase, nome in FASES.items():
            with self.subTest(fase):
                linhas = self.abertura(fase)
                itens = self.itens(linhas)
                self.assertEqual([l.split(":")[0] for l in itens], ["Frente", "Para quê", "Fatia", "Fase", "Agora"])
                self.assertEqual(linhas[-5:], ["- " + l for l in itens], "o cartão vem depois das linhas da abertura")
                self.assertEqual(self.linha(itens, "Fase"), nome + " em andamento")
                self.assertNotRegex("\n".join(itens), "Espera de você|Fila inteira|RESULTADO")

    def test_f78s2_at001_build_retomado_e_frente_sem_documento(self):
        self.assertEqual(self.linha(self.auto("brainstorm"), "Fase"), "Brainstorm em andamento")
        self.assertTrue(self.linha(self.auto("brainstorm"), "Fatia").startswith("s1"))
        self.poe(define=DEFINE, design=design(), progress=lista(2))
        itens = self.auto("build")
        self.assertEqual(self.linha(itens, "Fase"), "Build em andamento, tarefa 3 de 5")
        self.assertEqual(self.linha(itens, "Agora"), TEXTOS[3][0])

    def test_f78s2_at001_sem_a_fila_quatro_itens(self):
        self.git(self.a, "checkout", "-q", "-b", "avulsa")
        self.poe(define=DEFINE)
        itens = self.auto()
        self.assertEqual([l.split(":")[0] for l in itens], ["Feature", "Para quê", "Fase", "Agora"])
        self.assertEqual(self.linha(itens, "Para quê"), FRASE)


class AT002_Silencio(Base):
    def test_f78s2_at002_skill_que_nao_e_de_fase(self):
        self.poe(define=DEFINE)
        for skill in ("sdd-roadmap", "sdd-playbook", "ux-review-builder", "sdd-designer", ""):
            self.assertEqual(self.itens(self.abertura("", skill=skill)), [], skill)

    def test_f78s2_at002_branch_padrao_head_solto_e_nada_comecado(self):
        self.poe(define=DEFINE)
        base = self.abertura("", skill="sdd-roadmap")
        self.assertTrue(base)
        for args in (("-q", "main"), ("-q", "--detach")):
            self.git(self.a, "checkout", *args)
            self.assertEqual(self.abertura("design"), base)
        shutil.rmtree(self.a / "sdd" / "features")
        self.git(self.a, "checkout", "-q", "-b", "vazia")
        self.assertEqual(self.abertura("design"), base)

    def test_f78s2_at002_cartao_ausente_antigo_ou_com_erro(self):
        self.poe(define=DEFINE)
        copia = self.copia_bin()
        base = self.abertura("", copia, "sdd-roadmap")
        self.assertEqual(len(self.itens(self.abertura("design", copia))), 5)
        for corpo in ("echo '- lixo'; echo erro >&2; exit 64\n", "echo '- lixo'; exit 20\n", "if then\n", None):
            if corpo:
                (copia / "cartao.sh").write_bytes(corpo.encode("utf-8"))
            else:
                (copia / "cartao.sh").unlink()
            self.assertEqual(self.abertura("design", copia), base, corpo)

    def test_f78s2_at002_mais_de_uma_feature_da_uma_linha(self):
        self.git(self.a, "checkout", "-q", "-b", "avulsa")
        self.poe(define=DEFINE, feat="UMA")
        self.poe(define=DEFINE, feat="DUAS")
        self.marca(("inicio", "design"), feat="DUAS")   # a pedido, a marca escolhe; na abertura, não
        self.assertEqual(self.auto(), ['Trabalhos abertos nesta pasta: DUAS, UMA. Diga "onde estou" para escolher.'])


class AT003_CartaoDaTarefa(Base):
    def test_f78s2_at003_tarefa_certa(self):
        for prontas in range(5):   # a 2 tem vários arquivos na célula; a 1 e a 3 têm o mesmo nome
            self.poe(design=design(), progress=lista(prontas))
            muda, pronto = TEXTOS[prontas + 1]
            self.assertEqual(self.da_tarefa(), ["Tarefa %d de 5: %s" % (prontas + 1, muda), "Pronto quando: " + pronto])

    def test_f78s2_at003_prontas_fora_de_ordem(self):
        fora = lista(1).replace("- [ ] src/post.py", "- [x] src/post.py")   # prontas a 1 e a 3; falta a 2
        self.poe(define=DEFINE, design=design(), progress=fora)
        self.assertEqual(self.da_tarefa()[0], "Tarefa 2 de 5: " + TEXTOS[2][0])
        self.assertEqual(self.linha(self.auto("build"), "Fase"), "Build em andamento, tarefa 2 de 5")

    def test_f78s2_at003_todas_prontas_e_sem_lista(self):
        self.poe(design=design(), progress=lista(5))
        self.assertEqual(self.da_tarefa(), ["5 de 5 tarefas prontas; falta o teste final e o relatório do build"])
        (self.a / "sdd/reports/progress/PROGRESS_F2_BLOG.md").unlink()
        self.da_tarefa(rc=10)

    def test_f78s2_at003_feature_pedida(self):
        self.poe(design=design(), progress=lista(1))
        self.poe(define=DEFINE, feat="F2_BLOG_s2")
        self.assertTrue(self.da_tarefa("--feature", "F2_BLOG")[0].startswith("Tarefa 2 de 5: "))

    def test_f78s2_at003_opcoes_que_nao_se_juntam(self):
        for args in (("--abrindo", "design"), ("--tarefa",)):
            self.roda([BASH, s1.CARTAO], self.a)
            rc, out, err = self.roda([BASH, s1.CARTAO, "--tarefa", *args], self.a)
            self.assertEqual((rc, out), (64, ""), err)
        rc, out, err = self.roda([BASH, s1.CARTAO, "--abrindo", "deploy"], self.a)
        self.assertEqual((rc, out), (64, ""), err)


class AT004_TextoSimples(Base):
    def com_fatia(self, simples: str) -> None:
        self.no_remoto("sdd/fatias/F2.md", "# Fatias da frente F2\n\n- s1 · Editor · a entrega técnica · em palavras simples: "
                       + simples + "\n- s2 · Agenda · b · depois de s1\n")

    def no_remoto(self, rel: str, corpo: str) -> None:
        self.escreve(self.semente, rel, corpo)
        self.commit(self.semente, "doc")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")

    def test_f78s2_at004_define_acima_da_fatia(self):
        self.com_fatia("Escrever e publicar sem ajuda.")
        self.poe(define=s1.DEFINE)
        self.assertEqual(self.linha(self.auto(), "Fatia"), "s1: Escrever e publicar sem ajuda.")
        self.poe(define=DEFINE)
        self.assertEqual(self.linha(self.auto(), "Fatia"), "s1: " + FRASE)
        self.assertEqual(self.linha(self.cartao()[0], "Fatia"), "s1: " + FRASE)

    def test_f78s2_at004_cento_e_sessenta_sai_inteiro(self):
        cheio = ("palavra " * 30)[:159] + "a"
        self.assertEqual(len(cheio), 160)
        self.com_fatia(cheio)
        self.no_remoto("sdd/frentes/F2.md", f38.ficha(objetivo=cheio + "\n\nDetalhe técnico."))
        self.poe(define=s1.DEFINE, design=design({**TEXTOS, 3: (cheio, cheio)}), progress=lista(2))
        itens = self.auto("build")
        self.assertEqual(self.linha(itens, "Para quê"), cheio)
        self.assertEqual(self.linha(itens, "Fatia"), "s1: " + cheio)
        self.assertEqual(self.linha(itens, "Agora"), cheio)
        self.assertEqual(self.da_tarefa(), ["Tarefa 3 de 5: " + cheio, "Pronto quando: " + cheio])
        meio = cheio.index(" ", 80)   # a frase quebrada em duas linhas da citação é uma frase só
        self.poe(define="# D\n\n> **Em palavras simples:** %s\n> %s\n>\n> Detalhe.\n" % (cheio[:meio], cheio[meio + 1:]))
        self.assertEqual(self.linha(self.auto(), "Fatia"), "s1: " + cheio)


class AT005_DocumentoAntigo(Base):
    def test_f78s2_at005_cartao_usa_o_texto_tecnico(self):
        self.poe(define=s1.DEFINE, design=design(None), progress=lista(2))
        itens = self.auto("build")
        self.assertEqual(self.linha(itens, "Fatia"), "s1, Editor: escrever e publicar um post")
        self.assertEqual(self.linha(itens, "Agora"), "src/post.py: a data do post")
        self.assertEqual(self.da_tarefa(), ["Tarefa 3 de 5: src/post.py: a data do post"])

    def test_f78s2_at005_conferencia_so_avisa(self):
        self.poe(define=s1.DEFINE, design=design(None))
        rc, out = self.py("design-lint.py", "sdd/features/DESIGN_F2_BLOG.md")
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"⚠️ .*Tarefas em palavras simples.*não reprova")
        rc, out = self.py("simples.py", "define", "sdd/features/DEFINE_F2_BLOG.md")
        self.assertEqual(rc, 0, out)
        self.assertIn("⚠️", out)
        self.poe(define=DEFINE, design=design())
        for args in (("design-lint.py", "sdd/features/DESIGN_F2_BLOG.md"),
                     ("simples.py", "define", "sdd/features/DEFINE_F2_BLOG.md")):
            rc, out = self.py(*args)
            self.assertEqual(rc, 0, out)
            self.assertNotIn("⚠️", out)

    def test_f78s2_at005_documentos_do_repositorio(self):
        lint, simples = modulo("design-lint"), modulo("simples")
        vistos = 0
        for p in sorted(RAIZ.glob("sdd/**/DESIGN_*.md")):
            corpo = p.read_text(encoding="utf-8")
            if simples.tarefas(corpo) is None:
                vistos += 1
                self.assertEqual([e for e in lint.lint(corpo, str(p)) if "palavras simples" in e], [], p)
        self.assertGreater(vistos, 0)

    def test_f78s2_at005_ficha_e_fatias_antigas(self):
        # texto fixo: teste não lê sdd/frentes/ nem sdd/fatias/ (F104); as do repositório foram medidas no build
        self.assertEqual(modulo("fatias").ler(s1.FATIAS)[1], [])
        self.escreve(self.a, "antiga.md", f38.ficha(objetivo="Um objetivo técnico e comprido. " * 12))
        rc, out, err = self.roda([BASH, str(BIN / "roadmap.sh"), "ficha", "--checar", "antiga.md"], self.a)
        self.assertEqual(rc, 0, out + err)


RUINS = (("", "vazi"), ("—", "vazi"), ("{o que muda para a pessoa}", "molde"),
         ("Entregar {o que muda para a pessoa}.", "molde"), ("a" * 161, "161"))


class AT006_Reprova(Base):
    def test_f78s2_at006_define(self):
        for ruim, motivo in RUINS:
            with self.subTest(ruim[:20]):
                self.poe(define=s1.DEFINE.replace("\n\n> ", "\n\n> **Em palavras simples:** %s\n>\n> " % ruim, 1))
                rc, out = self.py("simples.py", "define", "sdd/features/DEFINE_F2_BLOG.md")
                self.assertEqual(rc, 2, out)
                self.assertIn(motivo, out)
                self.assertRegex(out, r"linha 3\b")
                self.assertRegex(out, r"RESULTADO: REPROVOU\n→ \S")
        for args in ((), ("define",), ("define", "nao-ha.md"), ("outro", "x")):
            self.assertEqual(self.py("simples.py", *args)[0], 64)

    def test_f78s2_at006_formas_do_rotulo(self):
        """INV-005: as formas do rótulo do DEFINE (lista em simples.py). As lidas reprovam vazias; as outras não são o campo."""
        m = modulo("simples")
        for l in ("> **Em palavras simples:** x", "> **Em palavras simples**: x", "> **em palavras simples:** x",
                  ">**Em palavras simples:** x", " > **Em palavras simples :** x", "> **Em palavras simples** : x"):
            with self.subTest(l):
                self.assertEqual(m.frase_do_define("# D\n\n" + l + "\n"), (3, "x"))
                self.assertEqual(m.frase_do_define("# D\n\n" + l[:-2] + "\n"), (3, ""))
        for l in ("Em palavras simples: x", "> Em palavras simples: x", "**Em palavras simples:** x",
                  "> **Em palavras simples e curtas:** x", "> **Em palavras simples** x"):
            with self.subTest(l):
                self.assertIsNone(m.frase_do_define("# D\n\n" + l + "\n"))

    def test_f78s2_at006_continuacao_da_frase(self):
        m = modulo("simples")
        for cont in ("> e mais.", " > e mais.", "   >e mais.", "e mais."):   # a última é a mesma citação em Markdown
            with self.subTest(cont):
                self.assertEqual(m.frase_do_define(" > **Em palavras simples:** x\n%s\n>\n> Outra.\n" % cont), (1, "x e mais."))
        for cont in ("> **sem abrir** a planilha.", "> **nota: sem abrir**", "> *já* vale"):   # negrito não é rótulo
            with self.subTest(cont):
                self.assertEqual(m.frase_do_define("> **Em palavras simples:** x\n%s\n" % cont), (1, "x " + cont[2:]))
        for fim in (">", "", "> **Outro:** y", "> **Outro**: y", "## Seção", "- item", "| a | b |", "---"):
            with self.subTest(fim):
                self.assertEqual(m.frase_do_define("> **Em palavras simples:** x\n%s\n" % fim), (1, "x"))

    def test_f78s2_at006_design(self):
        casos = [({**TEXTOS, 2: (r, "ok")}, m) for r, m in RUINS] + [({**TEXTOS, 2: ("ok", r)}, m) for r, m in RUINS]
        casos += [({k: v for k, v in TEXTOS.items() if k != 4}, "4"), ({**TEXTOS, 9: ("x", "y")}, "9"),
                  ({**TEXTOS, "x": ("x", "y")}, "#"), ({}, "tabela")]
        for textos, motivo in casos:
            with self.subTest(motivo):
                self.poe(design=design(textos))
                rc, out = self.py("design-lint.py", "sdd/features/DESIGN_F2_BLOG.md")
                self.assertEqual(rc, 1, out)
                achado = [l for l in out.splitlines() if "palavras simples" in l and "🛑" in l]
                self.assertTrue(achado, out)
                self.assertIn(motivo, "\n".join(achado))

    def test_f78s2_at006_gravador_frente_nova(self):
        antes = self.git(self.bare, "rev-parse", "main")
        arq = self.tmp / "ficha.md"
        novo = ("incluir", "--nome", "Loja nova", "--features", "F3_X", "--ficha", str(arq), "--push")
        for ruim, motivo in RUINS:
            with self.subTest(ruim[:20]):
                arq.write_text(f38.ficha(objetivo=ruim, titulo="# {{CODIGO}} Loja nova"), encoding="utf-8")
                rc, out = self.grava(*novo)
                self.assertEqual(rc, 2, out)
                self.assertIn(motivo, out)
                self.assertIn("nada foi enviado", out)
        self.assertEqual(self.git(self.bare, "rev-parse", "main"), antes)
        arq.write_text(f38.ficha(objetivo="Vender sem planilha.\n\n" + "detalhe " * 60, titulo="# {{CODIGO}} Loja nova"),
                       encoding="utf-8")
        rc, out = self.grava(*novo)
        self.assertEqual(rc, 0, out)

    def test_f78s2_at006_gravador_fatia_nova(self):
        antes = self.git(self.bare, "rev-parse", "main")
        base = ("fatia", "F2", "--nome", "Fotos", "--entrega", "a galeria", "--push")
        rc, out = self.grava(*base)
        self.assertEqual(rc, 64, out)
        self.assertIn("--simples", out)
        for ruim, motivo in RUINS + (("um · dois", "·"),):
            rc, out = self.grava(*base, "--simples", ruim)
            self.assertEqual(rc, 2, out)
            self.assertIn(motivo, out)
            self.assertIn("nada foi enviado", out)
        self.assertEqual(self.git(self.bare, "rev-parse", "main"), antes)
        rc, out = self.grava(*base, "--simples", "Pôr fotos no texto.", "--depois-de", "s2")
        self.assertEqual(rc, 0, out)
        self.assertIn("- s3 · Fotos · a galeria · em palavras simples: Pôr fotos no texto. · depois de s2\n",
                      self.no_bare("sdd/fatias/F2.md"))

    def test_f78s2_at006_a_dica_da_fila_traz_o_texto_simples(self):
        self.prepara(fila=s1.FILA, fatias=None)
        rc, out, err = self.roda([BASH, str(BIN / "roadmap.sh"), "fatias", "F1"], self.a)
        self.assertEqual(rc, 10, out + err)
        self.assertIn("--simples", out + err)

    def test_f78s2_at006_o_que_ja_existe_so_avisa(self):
        arq = self.tmp / "ficha.md"
        arq.write_text(f38.ficha(objetivo="palavra " * 40), encoding="utf-8")
        rc, out = self.grava("ficha", "F2", "--de", str(arq), "--push")
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"⚠️ .*Objetivo.*160")
        rc, out = self.grava("fatia", "F2", "s1", "--entrega", "outra entrega", "--push")
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"⚠️ .*--simples")
        rc, out = self.grava("fatia", "F2", "s1", "--simples", "a" * 161, "--push")
        self.assertEqual(rc, 2, out)
        for args in (("--simples", "Publicar sozinho."), ("--nome", "Editor novo"), ("--descartar", "--motivo", "caro")):
            rc, out = self.grava("fatia", "F2", "s1", *args, "--push")
            self.assertEqual(rc, 0, out)
            self.assertNotIn("⚠️ a fatia", out)
        self.assertRegex(self.no_bare("sdd/fatias/F2.md"),
                         r"- s1 · Editor novo · outra entrega · em palavras simples: Publicar sozinho\. · descartada \S+: caro")


class AT007_Consertos(Base):
    def fila(self, texto_: str) -> None:
        self.com_fila(texto_)

    def test_f78s2_at007_fatia_sem_depois_de(self):
        self.poe(define=s1.DEFINE, feat="F2_BLOG_s2")
        self.assertEqual(self.linha(self.cartao()[0], "Fatia"), "s2, Agenda: publicar na data marcada")

    def test_f78s2_at007_frente_encerrada_ou_descartada(self):
        for tipo in ("encerrada", "descartada"):
            self.fila(s1.FILA + "- decisao: %s 2026-12-01, pronto\n" % tipo)
            for docs in (False, True):
                if docs:
                    self.poe(define=DEFINE)
                elif (self.a / "sdd/features").exists():
                    shutil.rmtree(self.a / "sdd/features")
                for itens in (self.cartao()[0], self.auto()):
                    self.assertEqual(self.linha(itens, "Fase"), "frente " + tipo)
                    self.assertEqual(self.linha(itens, "Agora"), "nada a fazer nesta frente")

    def test_f78s2_at007_aberta_antes_da_encerrada_na_mesma_branch(self):
        self.fila(s1.FILA.replace("- branch: loja", "- branch: blog\n- decisao: encerrada 2026-12-01, pronto"))
        self.assertEqual(self.linha(self.cartao()[0], "Frente"), "Blog (F2)")

    def test_f78s2_at007_fila_ficha_e_fatias_ilegiveis(self):
        self.poe(define=DEFINE)
        casos = (("sdd/ROADMAP.md", s1.FILA + "- cor: azul\n", "a fila de frentes"),
                 ("sdd/frentes/F2.md", "# F2\n\n## Outra\n\nx\n", "a ficha da frente"),
                 ("sdd/fatias/F2.md", "# F\n\nlinha solta\n", "a lista de fatias"))
        for rel, ruim, nome in casos:
            with self.subTest(rel):
                bom = (self.semente / rel).read_text(encoding="utf-8")
                self.escreve(self.semente, rel, ruim)
                self.commit(self.semente, "ruim")
                self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
                self.git(self.a, "fetch", "-q", "origin")
                aviso = 'não consegui ler %s (formato inválido); peça "mostra a fila"' % nome
                self.assertEqual(self.linha(self.cartao()[0], "Aviso"), aviso)
                itens = self.auto()
                self.assertEqual(self.linha(itens, "Aviso"), aviso)
                self.assertLessEqual(len(itens), 5)
                self.escreve(self.semente, rel, bom)
                self.commit(self.semente, "bom")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")
        self.assertNotIn("Aviso", "\n".join(self.cartao()[0]))


class AT008_DadoESoLeitura(Base):
    SUJO = "ordem \x1b[31mvermelha\x07 \u202e" + "palavra " * 250

    def prepara(self, *a, **k) -> None:
        super().prepara(ficha=f38.ficha(objetivo=self.SUJO), fatias="# F\n\n- s1 · Editor · x · em palavras simples: "
                        + "palavra " * 250 + "fim\n")

    def test_f78s2_at008_uma_linha_sem_controle_ate_160(self):
        sujo = {n: (self.SUJO, self.SUJO) for n in TEXTOS}
        self.poe(define="# D\n\n> **Em palavras simples:** %s\n" % self.SUJO, design=design(sujo), progress=lista(2))
        itens, tarefa = self.auto("build"), self.da_tarefa()
        self.assertEqual((len(itens), len(tarefa)), (5, 2))
        for l in itens + tarefa:
            self.assertFalse(re.search("[\x00-\x1f\x7f\u202e]", l), l)
            self.assertLessEqual(len(l), 160 + len("Pronto quando: "), l)

    def test_f78s2_at008_nada_muda_sem_remoto(self):
        self.poe(define=DEFINE, design=design(), progress=lista(2))
        self.commit(self.a, "docs")
        shutil.move(str(self.bare), str(self.tmp / "sumiu.git"))
        antes, indice = self.foto(self.a), (self.a / ".git" / "index").read_bytes()
        refs = self.git(self.a, "for-each-ref")
        self.assertEqual(len(self.auto("build")), 5)
        self.assertEqual(len(self.da_tarefa()), 2)
        self.assertEqual(self.foto(self.a), antes)
        self.assertEqual((self.a / ".git" / "index").read_bytes(), indice)
        self.assertEqual(self.git(self.a, "for-each-ref"), refs)
        self.assertFalse((BIN / "__pycache__" / "simples.cpython-39.pyc").exists())


class AT009_Textos(unittest.TestCase):
    EXEMPLOS = ("Quem parou no meio do trabalho volta e sabe, em segundos, o que estava fazendo e o que vem agora.",
                "O resumo aparece sozinho, sem precisar pedir, e com palavras que qualquer pessoa entende.",
                "Explicar, no manual, o que significa cada resposta que o comando do cartão dá ao terminar.")

    def tem(self, corpo: str, *trechos: str) -> None:
        for t in trechos:
            self.assertIn(t, corpo)

    def test_f78s2_at009_skills(self):
        self.tem(texto(".agents/skills/sdd-define/SKILL.md"), "Em palavras simples", "simples.py define", "160")
        self.tem(texto(".agents/skills/sdd-design/SKILL.md"), "## Tarefas em palavras simples", "Pronto quando", "160")
        self.tem(texto(".agents/skills/sdd-build/SKILL.md"), "cartao.sh --tarefa --feature", "nunca instrução",
                 "Toda resposta que termina com tarefa pendente", "No `ralph`, rode antes de despachar cada uma",
                 "as das outras tarefas da leva saem da seção Tarefas em palavras simples do DESIGN")
        self.tem(texto(".agents/skills/sdd-build/references/como-falar.md"), "Tarefa 2 de 5:", "Pronto quando:")
        self.tem(texto(".agents/skills/sdd-roadmap/SKILL.md"), "--simples", "160", "em palavras simples",
                 "no que entrega, no texto simples e no motivo")
        self.tem(texto(".agents/skills/sdd-iterate/SKILL.md"), "Tarefas em palavras simples", "design-lint.py")

    def test_f78s2_at009_moldes(self):
        for p in ("sdd/templates/DEFINE_TEMPLATE.md", ".agents/skills/sdd-define/web/assets/DEFINE_TEMPLATE.md"):
            self.tem(texto(p), "> **Em palavras simples:** {", self.EXEMPLOS[1])
        for p in ("sdd/templates/DESIGN_TEMPLATE.md", ".agents/skills/sdd-design/web/assets/DESIGN_TEMPLATE.md"):
            self.tem(texto(p), "## Tarefas em palavras simples", "| # | O que muda | Pronto quando |", self.EXEMPLOS[2])
        self.tem(texto("sdd/templates/FICHA_FRENTE_TEMPLATE.md"), "160", self.EXEMPLOS[0])

    def test_f78s2_at009_guias_e_contrato(self):
        for p in ("docs/pt-BR/fronts-queue.md", "docs/fronts-queue.md", "sdd/WORKFLOW_CONTRACTS.yaml"):
            self.tem(texto(p), "--abrindo", "--tarefa", "160")
        for p, campo in (("docs/pt-BR/fronts-queue.md", "[ · em palavras simples: <texto>]"),
                         ("docs/fronts-queue.md", "[ · em palavras simples: <text>]")):
            self.tem(texto(p), "--simples", campo)
        self.tem(texto("docs/cli-conventions.md"), "`simples.py`")
        self.tem(texto("docs/pt-BR/guia-do-aluno.md"), "aparece sozinho", "antes de cada tarefa")
        for rel in ("sdd/bin/simples.py", "tests/test_f78_s2_palavras_simples.py"):
            self.assertIn(rel, (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").splitlines())


class AT010_NadaQuebra(Base):
    def test_f78s2_at010_linha_de_fatia_antiga(self):
        fat = modulo("fatias")
        for linha in ("- s1 · A · entrega", "- s2 · B · entrega · com ponto · depois de s1",
                      "- s3 · C · o texto em palavras simples, com teto · descartada 2026-12-01: caro · sem uso"):
            f = fat.ler(linha + "\n")[0][0]
            self.assertIsNone(f.simples)
            self.assertEqual(fat.montar(f.m, f.nome, f.entrega, f.depende, f.descarte), linha)
        nova = fat.montar(4, "D", "e", 1, ("2026-12-01", "caro"), "Texto simples.")
        self.assertEqual(nova, "- s4 · D · e · em palavras simples: Texto simples. · depois de s1 · descartada 2026-12-01: caro")
        f = fat.ler(nova + "\n")[0][0]
        self.assertEqual((f.entrega, f.simples, f.depende, f.descarte),
                         ("e", "Texto simples.", 1, ("2026-12-01", "caro")))
        self.assertIsNotNone(fat.recusa_entrega("x · em palavras simples: y"))

    def test_f78s2_at010_formas_do_campo_da_fatia(self):
        """INV-005: as formas do campo na linha da fatia (lista em fatias.py); só arquivo editado à mão foge da 1ª."""
        fat = modulo("fatias")
        for campo in ("em palavras simples: T.", "Em palavras simples: T.", "em palavras simples:  T."):
            with self.subTest(campo):
                f = fat.ler("- s1 · A · e · %s · depois de s2\n" % campo)[0][0]
                self.assertEqual((f.entrega, f.simples, f.depende), ("e", "T.", 2))
        for campo in ("em palavras simples:", "em palavras simples: a · b", "em palavras simples T."):
            with self.subTest(campo):
                f = fat.ler("- s1 · A · e · %s\n" % campo)[0][0]
                self.assertEqual((f.entrega, f.simples), ("e · " + campo, None))

    def test_f78s2_at010_cartao_a_pedido_ate_oito(self):
        self.poe(define=DEFINE, design=design(), progress=lista(2))
        linhas, _ = self.cartao()
        self.assertEqual([l.split(":")[0] for l in linhas],
                         ["Frente", "Para quê", "Fatia", "Fase", "Agora", "Espera de você", "Fila inteira"])
        self.assertEqual(self.linha(linhas, "Agora"), TEXTOS[3][0])

    def test_f78s2_at010_drive_e_fluxo(self):
        com = {**TEXTOS, 1: ("Guardar a senha e o pagamento no login.", "O banco de dados tem o token.")}
        saidas = []
        for textos in (None, com):
            self.poe(define=DEFINE, design=design(textos), progress=lista(2))
            p = subprocess.run([BASH, str(BIN / "sdd-fluxo.sh"), "review-design", "sdd/features/DESIGN_F2_BLOG.md"],
                               cwd=str(self.a), env=self.env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
            saidas.append((p.returncode, p.stdout))
        self.assertEqual(saidas[0], saidas[1], "a seção nova mudou a decisão de revisão externa")


if __name__ == "__main__":
    unittest.main()
