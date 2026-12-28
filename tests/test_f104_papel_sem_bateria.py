"""F104 (CI_PAPEL_SEM_BATERIA): push só de papel da fila não roda a bateria. Um método test_at00N por AT, no mínimo.

O programa da entrada roda de verdade num repositório git montado aqui, e a varredura roda com o comando escrito no
publish-gate.yml. A cadeia de jobs é simulada com o `needs` e o `if` lidos do próprio workflow. O que só se prova no GitHub
(o `before` do evento, 2 jobs numa gravação da fila) é conferido no encerramento da frente.
"""
from __future__ import annotations

import ast
import importlib.util
import itertools
import os
import re
import sys
import unittest
from unittest import mock

from apoio import BASH, RAIZ, SEM_NOME_ESPECIAL
from test_f26_docs_na_main import SEM_GITLEAKS, Base, chave_github, cpf
from test_f97_uma_bateria import FUNCOES, RESULTADOS, avalia, condicao, precisa
from test_release_workflow import GATE, RELEASE, job, sem_comentarios
from test_seguranca_catalogo import SemMaterialDeOrigem

PROGRAMA = RAIZ / "scripts/papel-sem-bateria.py"
TESTES = {"gate", "testes-macos", "testes-windows"}
PASTAS = ("frentes", "contas", "fatias", "decisoes", "apontamentos", "investigacoes", "anexos")
PAPEIS = ["sdd/ROADMAP.md", "sdd/TESE.md"] + ["sdd/%s/%s" % (p, n) for p in PASTAS for n in ("F9.md", "F9/nota.md")]
COMUM, EXECUTAVEL, LINK, SUBMODULO = "100644", "100755", "120000", "160000"
SAIDAS = ("sim", "nao", "", "outro")


def programa():
    """O módulo do programa, para ler a lista e trocar o git (o nome tem hífen: não se importa pelo nome)."""
    spec = importlib.util.spec_from_file_location("papel_sem_bateria", str(PROGRAMA))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def jobs_que_rodam(evento: str, entrada: str, pular: str, cancelada: bool = False) -> set:
    """Os jobs de teste que o GitHub abriria. Sem função de status no `if`, vale success(), que olha a entrada."""
    nomes = {"github.event_name": evento, "needs.entrada.result": entrada, "needs.entrada.outputs.pular": pular,
             "always()": True, "cancelled()": cancelada, "success()": entrada == "success", "failure()": entrada == "failure"}
    rodam = set()
    for nome in TESTES:
        cond = condicao(GATE, nome)
        if not any(f in cond for f in FUNCOES):
            cond = "success() && (%s)" % cond if cond else "success()"
        if avalia(cond, nomes):
            rodam.add(nome)
    return rodam


# ── a cadeia de jobs, simulada ───────────────────────────────────────────────────────────────────────────────────────
class Cadeia(unittest.TestCase):
    def setUp(self):
        self.assertEqual({n: precisa(GATE, n) for n in TESTES}, {n: ["entrada"] for n in TESTES})

    def test_at001_push_com_entrada_verde_e_sim_pula_os_tres(self):
        self.assertEqual(jobs_que_rodam("push", "success", "sim"), set())

    def test_at001_a_entrada_le_o_push_inteiro_e_expoe_a_decisao(self):
        entrada = sem_comentarios(job(GATE, "entrada"))
        self.assertIn("      pular: ${{ steps.papel.outputs.pular }}\n", entrada)
        self.assertIn("        id: papel\n", entrada)
        self.assertRegex(entrada, r"(?m)^          fetch-depth: 0\b")
        self.assertIn("          ANTES: ${{ github.event.before }}\n", entrada)
        self.assertRegex(entrada, r"(?m)^        run: python3 -B scripts/papel-sem-bateria\.py$")

    def test_at002_a_varredura_roda_em_toda_execucao(self):
        docs = sem_comentarios(job(GATE, "documentos"))
        self.assertNotRegex(docs, r"(?m)^ *(- )?(needs|if|continue-on-error):")
        self.assertLess(docs.index("Install gitleaks"), docs.index("docs-varredura.sh"))

    def test_at004_so_pula_com_push_entrada_verde_e_sim(self):
        for entrada, pular in itertools.product(RESULTADOS, SAIDAS):
            if (entrada, pular) != ("success", "sim"):
                self.assertEqual(jobs_que_rodam("push", entrada, pular), TESTES, (entrada, pular))

    def test_at004_entrada_pendurada_vira_vermelha(self):
        tempos = re.findall(r"(?m)^ *timeout-minutes: (\d+)$", sem_comentarios(job(GATE, "entrada")))
        self.assertEqual(len(tempos), 3)   # job, checkout e programa
        self.assertGreater(int(tempos[0]), int(tempos[1]) + int(tempos[2]))   # quem estoura é o passo, e o job falha

    def test_at005_pull_request_e_disparo_manual_rodam_tudo(self):
        for evento, entrada, pular in itertools.product(("pull_request", "workflow_dispatch"), RESULTADOS, SAIDAS):
            self.assertEqual(jobs_que_rodam(evento, entrada, pular), TESTES, (evento, entrada, pular))

    def test_at008_execucao_cancelada_nao_abre_job(self):
        self.assertEqual(jobs_que_rodam("push", "success", "nao", cancelada=True), set())


class Workflow(unittest.TestCase):
    def test_at008_so_leitura_sem_fila_e_mesmos_gatilhos(self):
        yaml = sem_comentarios(GATE)
        self.assertRegex(yaml, r"(?m)^permissions:\n  contents: read$")
        self.assertEqual(yaml.count("permissions:"), 1)   # nenhum job pede a sua
        self.assertNotRegex(yaml, r":\s*write\b|write-all")
        self.assertNotRegex(yaml, r"concurrency|cancel-in-progress|paths-ignore|paths:")
        self.assertIn("\non:\n  push:\n    branches: [main]\n  pull_request:\n  workflow_dispatch:\n", yaml)

    def test_at008_as_conferencias_continuam(self):
        passos = re.findall(r"(?m)^      - name: (.*)$", job(GATE, "gate"))
        for passo in ("Install gitleaks", "Run publish gate (on the package assembled by git archive)",
                      "Skill integrity (invisible Unicode, remote code piped to a shell)",
                      "Verify the exit contract (the framework's own regression suite)", "Playbook lint self-test",
                      "Skill frontmatter (Agent Skills spec)", "Decision classes and chained flow",
                      "Unit tests (contracts of every script)", "Version gate",
                      "Generator smoke (init is idempotent, sdd/ untouched by sync)",
                      "Shell syntax, no zsh, no symlinks (on the package)"):
            self.assertIn(passo, passos)
        self.assertNotRegex(sem_comentarios(job(GATE, "gate")), r"(?m)^ {6,}(- )?if:")
        self.assertEqual(GATE.count("run: bash sdd/bin/docs-varredura.sh"), 1)   # uma vez só, no job documentos

    def test_at008_release_nao_conhece_o_papel(self):
        self.assertNotIn("papel-sem-bateria", RELEASE)
        self.assertNotIn("github.event.before", RELEASE)
        self.assertIn("run: python3 -B scripts/bateria-da-main.py", job(RELEASE, "entrada"))


# ── o programa da entrada, executado ─────────────────────────────────────────────────────────────────────────────────
class ComEntrada(Base):
    def cabeca(self, r) -> str:
        return self.git(r, "rev-parse", "HEAD").strip()

    def entrada(self, r, antes: str, sha: str, *args, evento: str = "push", **env) -> tuple[str, str]:
        """(o valor de `pular` em GITHUB_OUTPUT, o que foi impresso)."""
        saida = self.tmp / "github-output"
        saida.write_text("", encoding="utf-8")
        rc, out, err = self.roda([sys.executable, "-B", PROGRAMA, *args], r,
                                 dict(self.env, GITHUB_EVENT_NAME=evento, GITHUB_SHA=sha, ANTES=antes,
                                      GITHUB_OUTPUT=str(saida), **env))
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("Traceback", err)
        self.assertResultado(out)
        self.assertEqual(len(re.findall(r"(?m)^::", out)), 1, out)   # um aviso, e nenhum comando forjado por nome de arquivo
        self.assertRegex(out, r"(?m)^::notice::\S")
        gravado = saida.read_bytes().decode("utf-8")
        self.assertIn(gravado, ("pular=sim\n", "pular=nao\n"))
        return gravado[len("pular="):-1], out


class Programa(ComEntrada):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.n = 0
        self.base = self.comita({"scripts/a.py": COMUM, "sdd/ROADMAP.md": COMUM, "sdd/frentes/F1.md": COMUM})

    def comita(self, mudancas: dict, texto: str = "") -> str:
        """Um commit direto no índice, {caminho: modo, ou None para apagar}: vale para link, executável e submódulo em
        qualquer sistema. Sem `texto`, cada commit traz um conteúdo novo."""
        self.n += 1
        conteudo = self.escreve(self.tmp, "conteudo", texto or "versão %d\n" % self.n)
        blob = self.git(self.r, "hash-object", "-w", "--no-filters", str(conteudo)).strip()
        for caminho, modo in mudancas.items():
            if modo is None:
                self.git(self.r, "update-index", "--force-remove", "--", caminho)
            else:
                objeto = self.base if modo == SUBMODULO else blob
                self.git(self.r, "update-index", "--add", "--cacheinfo", modo, objeto, caminho)
        self.git(self.r, "commit", "-q", "--allow-empty", "-m", "c")
        return self.cabeca(self.r)

    def volta(self, sha: str) -> None:
        self.git(self.r, "update-ref", "HEAD", sha)
        self.git(self.r, "read-tree", sha)

    def junta(self, *pais: str) -> str:
        """Um merge com o que está no índice."""
        arvore = self.git(self.r, "write-tree").strip()
        return self.git(self.r, "commit-tree", arvore, "-m", "merge", *[x for p in pais for x in ("-p", p)]).strip()

    def assertRodaTudo(self, antes: str, sha: str, *args, **env) -> str:
        pular, out = self.entrada(self.r, antes, sha, *args, **env)
        self.assertEqual(pular, "nao", out)
        self.assertEqual(jobs_que_rodam("push", "success", pular), TESTES)
        return out

    def test_at001_papel_da_lista_em_um_ou_mais_commits(self):
        um = self.comita(dict.fromkeys(PAPEIS, COMUM))
        dois = self.comita({"sdd/ROADMAP.md": COMUM})
        tres = self.comita({"sdd/ROADMAP.md": COMUM, "sdd/decisoes/F9.md": COMUM})
        for antes, sha, frase in ((self.base, um, "%d arquivo(s) em 1 commit(s)" % len(PAPEIS)),
                                  (um, tres, "2 arquivo(s) em 2 commit(s)"), (dois, tres, "2 arquivo(s) em 1 commit(s)")):
            with self.subTest(frase):
                pular, out = self.entrada(self.r, antes, sha)
                self.assertEqual(pular, "sim", out)
                self.assertEqual(jobs_que_rodam("push", "success", pular), set())
                self.assertIn("só papel da fila: " + frase, out)

    def test_at003_codigo_em_qualquer_posicao_do_push(self):
        for posicao in range(3):
            with self.subTest(posicao=posicao):
                self.volta(self.base)
                for i in range(3):
                    sha = self.comita({"sdd/ROADMAP.md": COMUM, **({"scripts/a.py": COMUM} if i == posicao else {})})
                self.assertIn("scripts/a.py", self.assertRodaTudo(self.base, sha))

    def test_at003_codigo_posto_e_tirado_no_mesmo_push(self):
        self.comita({"scripts/novo.py": COMUM})
        sha = self.comita({"scripts/novo.py": None, "sdd/ROADMAP.md": COMUM})
        self.assertEqual(self.git(self.r, "diff", "--name-only", self.base, sha).split(), ["sdd/ROADMAP.md"])
        self.assertIn("scripts/novo.py", self.assertRodaTudo(self.base, sha))

    def test_at003_codigo_que_chega_por_merge(self):
        lado = self.comita({"scripts/novo.py": COMUM})
        self.volta(self.base)
        papel = self.comita({"sdd/ROADMAP.md": COMUM})
        self.git(self.r, "update-index", "--add", "--cacheinfo", COMUM,
                 self.git(self.r, "rev-parse", lado + ":scripts/novo.py").strip(), "scripts/novo.py")
        self.assertRodaTudo(papel, self.junta(papel, lado))
        self.assertRodaTudo(self.base, self.junta(papel, self.base))   # o código só existe no próprio commit de merge

    def test_at004_before_que_nao_serve(self):
        sha = self.comita({"sdd/ROADMAP.md": COMUM})
        self.assertEqual(self.entrada(self.r, self.base, sha)[0], "sim")   # o mesmo push, com o before certo
        for nome, antes in (("ausente", ""), ("zerado", "0" * 40), ("fora do clone", "a" * 40), ("nome", "HEAD~1"),
                            ("curto", self.base[:12]), ("opção", "--all"), ("o próprio commit", sha)):
            with self.subTest(nome):
                self.assertIn("na dúvida", self.assertRodaTudo(antes, sha))
        for outro in ("", "HEAD"):
            with self.subTest(sha=outro):
                self.assertIn("na dúvida", self.assertRodaTudo(self.base, outro))

    def test_at004_push_forcado(self):
        antiga = self.comita({"sdd/ROADMAP.md": COMUM})
        self.volta(self.base)
        nova = self.comita({"sdd/ROADMAP.md": COMUM})   # só papel dos dois lados: quem segura é a conferência do ancestral
        self.assertIn("ancestral", self.assertRodaTudo(antiga, nova))

    def test_at004_push_sem_arquivo(self):
        self.assertIn("na dúvida", self.assertRodaTudo(self.base, self.comita({})))

    def test_at004_git_que_falha(self):
        sha = self.comita({"sdd/ROADMAP.md": COMUM})
        self.assertIn("na dúvida", self.assertRodaTudo(self.base, sha, "--limite", "0"))
        vazia = self.tmp / "vazia"
        vazia.mkdir()
        self.assertIn("na dúvida", self.assertRodaTudo(self.base, sha, PATH=str(vazia)))
        pular, out = self.entrada(vazia, self.base, sha)   # pasta sem repositório
        self.assertEqual(pular, "nao", out)

    def test_at004_resposta_ilegivel_do_git(self):
        m = programa()
        bom = b":100644 100644 aaaaaaa bbbbbbb M\0sdd/ROADMAP.md\0"
        ambiente = {"GITHUB_EVENT_NAME": "push", "GITHUB_SHA": "a" * 40, "ANTES": "b" * 40}

        def decide(resposta: bytes):
            with mock.patch.dict(os.environ, ambiente), mock.patch.object(
                    m, "git", lambda args, *_, **__: resposta if args[0] == "diff-tree" else b"c\n"):
                return m.decide(60)[0]

        self.assertTrue(decide(bom))
        for ruim in (b"", b"lixo", bom[:-1], bom + b"sobra\0", b"lixo\0sdd/ROADMAP.md\0", bom.replace(b" M", b" ?")):
            with self.subTest(ruim), self.assertRaises(m.Duvida):
                decide(ruim)

    def test_at005_o_programa_so_pula_em_push(self):
        sha = self.comita({"sdd/ROADMAP.md": COMUM})
        for evento in ("pull_request", "workflow_dispatch", ""):
            with self.subTest(evento=evento):
                self.assertEqual(self.entrada(self.r, self.base, sha, evento=evento)[0], "nao")

    def test_at006_nome_so_parecido(self):
        for caminho in ("sdd/ROADMAP.md.sh", "sdd/ROADMAP.mdx", "sdd/ROADMAPxmd", "sdd/roadmap.md", "x/sdd/ROADMAP.md",
                        "sdd/ROADMAP.md/a.py", "sdd/frentes.md", "sdd/frentes2/F1.md", "sdd/frentes/F1.md.py",
                        "sdd/frentes/F1.MD", "sdd/anexos/F9/dados.json", "sdd/features/DEFINE_X.md", "README.md"):
            with self.subTest(caminho):
                self.volta(self.base)
                mudancas = {caminho: COMUM}
                if caminho.startswith("sdd/ROADMAP.md/"):
                    mudancas = {"sdd/ROADMAP.md": None, caminho: COMUM}
                self.assertRodaTudo(self.base, self.comita(mudancas))

    def test_at006_apagado_renomeado_link_executavel_e_submodulo(self):
        casos = {"apagado": {"sdd/frentes/F1.md": None}, "link": {"sdd/frentes/F1.md": LINK},
                 "link novo": {"sdd/frentes/F2.md": LINK}, "executável": {"sdd/frentes/F1.md": EXECUTAVEL},
                 "executável novo": {"sdd/frentes/F2.md": EXECUTAVEL}, "submódulo": {"sdd/frentes/F2.md": SUBMODULO}}
        for nome, mudancas in casos.items():
            with self.subTest(nome):
                self.volta(self.base)
                self.assertRodaTudo(self.base, self.comita(mudancas))

    def test_at006_codigo_renomeado_para_papel(self):
        antes = self.comita({"scripts/b.py": COMUM}, texto="mesmo conteúdo\n" * 20)
        sha = self.comita({"scripts/b.py": None, "sdd/frentes/F2.md": COMUM}, texto="mesmo conteúdo\n" * 20)
        self.git(self.r, "config", "diff.renames", "true")
        self.assertIn("R100", self.git(self.r, "diff", "--name-status", antes, sha))   # para o git, é um arquivo renomeado
        self.assertIn("scripts/b.py", self.assertRodaTudo(antes, sha))

    @unittest.skipIf(*SEM_NOME_ESPECIAL)
    def test_at006_nome_com_quebra_de_linha_nao_forja_comando(self):
        sha = self.comita({"sdd/frentes/a\n::error::forjado\npular=sim\n.md": COMUM})
        self.assertRodaTudo(self.base, sha)   # o entrada() confere que só há um comando do Actions na saída

    def test_at007_define_guardado_como_papel_e_codigo(self):
        """test_f87_revisoes_automaticas.py mede todo DEFINE_*.md debaixo de sdd/, em qualquer pasta."""
        for caminho in ("sdd/anexos/DEFINE_X.md", "sdd/anexos/F9/DEFINE_X.md", "sdd/frentes/a/b/DEFINE_X.md"):
            with self.subTest(caminho):
                self.volta(self.base)
                self.assertRodaTudo(self.base, self.comita({caminho: COMUM, "sdd/ROADMAP.md": COMUM}))
        self.volta(self.base)
        sha = self.comita({"sdd/anexos/DEFINE_X/nota.md": COMUM, "sdd/frentes/F9_DEFINE_X.md": COMUM})
        self.assertEqual(self.entrada(self.r, self.base, sha)[0], "sim")   # só o nome do arquivo conta

    def test_at007_excecao_com_outra_caixa_e_codigo(self):
        """No macOS e no Windows, um nome que só muda a caixa cai em cima do arquivo que o teste lê."""
        for caminho in ("sdd/anexos/f87/gabarito-positivos-s2.md", "sdd/anexos/F87/Gabarito-Positivos-S2.md",
                        "sdd/anexos/F9/define_x.md"):
            with self.subTest(caminho):
                self.volta(self.base)
                self.assertRodaTudo(self.base, self.comita({caminho: COMUM}))

    def test_at007_papel_lido_por_teste_e_codigo(self):
        lidos = programa().LIDO_POR_TESTE
        self.assertIn(b"sdd/anexos/F87/gabarito-positivos-s2.md", lidos)
        for caminho in lidos:
            with self.subTest(caminho):
                self.volta(self.base)
                sha = self.comita({caminho.decode("utf-8"): COMUM, "sdd/ROADMAP.md": COMUM})
                self.assertRodaTudo(self.base, sha)


# ── AT-002: a varredura, com o comando do workflow ───────────────────────────────────────────────────────────────────
class Varredura(ComEntrada):
    @unittest.skipIf(*SEM_GITLEAKS)
    def test_at002_segredo_ou_cpf_em_papel_deixa_a_varredura_vermelha(self):
        comandos = re.findall(r"(?m)^        run: (.*docs-varredura.*)$", job(GATE, "documentos"))
        self.assertEqual(len(comandos), 1)
        r = self.com_varredura()
        for nome, texto, esperado in (("limpo", "# Fila\n", 0), ("CPF", "contato %s\n" % cpf("123456789"), 1),
                                      ("segredo", "token = %s\n" % chave_github(), 1)):
            with self.subTest(nome):
                antes = self.cabeca(r)
                self.escreve(r, "sdd/ROADMAP.md", texto)
                self.commit(r, nome)
                self.assertEqual(self.entrada(r, antes, self.cabeca(r))[0], "sim")   # só a varredura olha este push
                rc, out, err = self.roda([BASH, "-e", "-c", comandos[0]], r)
                self.assertEqual(rc, esperado, out + err)


# ── AT-007: a lista só tem papel que ninguém lê e que não vai no pacote ──────────────────────────────────────────────
def texto_fixo(n) -> bool:
    return isinstance(n, ast.Constant) and isinstance(n.value, str)


class Leituras(ast.NodeVisitor):
    """Os caminhos que um teste monta a partir da raiz do repositório: RAIZ / "a" / "b", joinpath, glob, os.path.join,
    constante do módulo, copia("a/b"), ler("a/b") e a função do módulo que junta a raiz com o que recebe. Perguntar se
    existe não é ler: apagar papel já conta como código. Não vê o caminho que chega por variável nem a varredura de pasta
    acima da lista (DESIGN, decisão 3)."""

    def __init__(self, codigo: str):
        self.nomes, self.achados, self.leitoras = {"RAIZ": "", "ROOT": ""}, set(), {"copia", "ler"}
        arvore = ast.parse(codigo)
        for n in arvore.body:
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                p = self.caminho(n.value)
                if p is not None:
                    self.nomes[n.targets[0].id] = p
        for f in ast.walk(arvore):
            if isinstance(f, ast.FunctionDef):
                recebe = {a.arg for a in f.args.args}
                if any(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div) and self.caminho(n.left) == ""
                       and isinstance(n.right, ast.Name) and n.right.id in recebe for n in ast.walk(f)):
                    self.leitoras.add(f.name)
        self.visit(arvore)

    def caminho(self, n):
        if isinstance(n, ast.Name):
            return self.nomes.get(n.id)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
            base, partes = self.caminho(n.left), [n.right]
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "str" and len(n.args) == 1:
            return self.caminho(n.args[0])
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("joinpath", "glob", "rglob"):
            base, partes = self.caminho(n.func.value), n.args
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "join" and n.args:
            base, partes = self.caminho(n.args[0]), n.args[1:]
        else:
            return None
        fixas = [p.value for p in itertools.takewhile(texto_fixo, partes)]
        return "/".join(x for x in [base] + fixas if x) if base is not None and fixas else None

    def visit(self, n):
        p = self.caminho(n)
        if p is not None:
            self.achados.add(p)
            return
        if isinstance(n, ast.Attribute) and n.attr in ("exists", "is_file") and self.caminho(n.value) is not None:
            return
        if isinstance(n, ast.Call) and getattr(n.func, "attr", getattr(n.func, "id", "")) in self.leitoras:
            self.achados |= {a.value for a in n.args if texto_fixo(a)}
        self.generic_visit(n)


def papel_lido(codigo: str) -> set:
    return {p for p in Leituras(codigo).achados if re.match(r"sdd/((ROADMAP|TESE)\.md$|(%s)(/|$))" % "|".join(PASTAS), p)}


class Lista(Base):
    def test_at007_nenhum_papel_da_lista_vai_no_pacote(self):
        m = programa()
        self.assertEqual([p for p in PAPEIS if not m.papel_neutro("A", COMUM, p.encode())], [])
        pacote = (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8").split()
        self.assertGreater(len(pacote), 400)
        self.assertEqual([p for p in pacote if m.papel_neutro("M", COMUM, p.encode("utf-8"))], [])
        r = self.repo()
        self.copia(".gitattributes", r)
        fora = self.git(r, "check-attr", "export-ignore", "--", *PAPEIS).splitlines()
        self.assertEqual(fora, [p + ": export-ignore: set" for p in PAPEIS])

    def test_at007_so_a_excecao_e_lida_por_teste(self):
        lidos = set()
        for f in sorted((RAIZ / "tests").glob("*.py")):
            lidos |= papel_lido(f.read_text(encoding="utf-8"))
        self.assertEqual(lidos, {p.decode("utf-8") for p in programa().LIDO_POR_TESTE},
                         "papel lido por teste entra em LIDO_POR_TESTE (scripts/papel-sem-bateria.py), e só ele")

    def test_at007_a_busca_de_termos_do_repositorio_nao_le_papel(self):
        """O teste que lia o repositório inteiro: um termo citado na fila passaria aqui e reprovaria o próximo push de código."""
        m = programa()
        lidos = set(SemMaterialDeOrigem().arquivos())
        self.assertIn("docs/security.md", lidos)
        self.assertEqual(sorted(p for p in lidos if m.papel_neutro("M", COMUM, p.encode("utf-8"))), [])

    def test_at007_a_busca_acha_cada_forma_de_ler(self):
        for codigo, esperado in (('x = (RAIZ / "sdd/ROADMAP.md").read_text()', {"sdd/ROADMAP.md"}),
                                 ('D = RAIZ / "sdd"\ndef f():\n    return ler(D / "anexos" / nome)', {"sdd/anexos"}),
                                 ('list(RAIZ.glob("sdd/contas/*.md"))', {"sdd/contas/*.md"}),
                                 ('RAIZ.joinpath("sdd", "TESE.md")', {"sdd/TESE.md"}),
                                 ('self.copia("sdd/frentes", r)', {"sdd/frentes"}),
                                 ('def ler(rel):\n    return (RAIZ / rel).read_text()\nler("sdd/TESE.md")', {"sdd/TESE.md"}),
                                 ('from test_f17_textos import ler\nler("sdd/TESE.md")', {"sdd/TESE.md"}),
                                 ('open(os.path.join(str(RAIZ), "sdd", "contas", nome))', {"sdd/contas"}),
                                 ('(RAIZ / "sdd/ROADMAP.md").exists()', set()),
                                 ('def escreve(r, rel):\n    return r / rel\nescreve(tmp, "sdd/TESE.md")', set()),
                                 ('(self.r / "sdd/ROADMAP.md").read_text()', set()),
                                 ('RAIZ / "sdd/templates/TESE.md"', set())):
            with self.subTest(codigo):
                self.assertEqual(papel_lido(codigo), esperado)


if __name__ == "__main__":
    unittest.main()
