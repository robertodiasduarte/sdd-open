"""F97 (CI_UMA_BATERIA): uma bateria de testes por publicação. Um método test_at00N por AT do DEFINE, no mínimo.

O programa da entrada roda de verdade, com git real e um `gh` de mentira no PATH. A cadeia de jobs é simulada com o
`needs` e o `if` lidos do próprio release.yml, com a regra do GitHub: sem função de status no `if`, vale success(), que
olha a cadeia inteira. O que só se prova no GitHub (uma bateria por publicação) é conferido na primeira Release.
"""
from __future__ import annotations

import importlib.util
import itertools
import json
import os
import re
import stat
import sys
import time
import unittest
from unittest import mock

from apoio import RAIZ, WINDOWS, Sandbox
from test_release_workflow import GATE, RELEASE, job, sem_comentarios, sem_entrada

PROGRAMA = RAIZ / "scripts/bateria-da-main.py"
TESTES = ("testes", "testes-macos", "testes-windows")
RESULTADOS = ("success", "failure", "cancelled", "skipped")
FUNCOES = ("success()", "failure()", "cancelled()", "always()")

GH = """#!{python}
import json, os, sys, time
d = os.environ["GH_DIR"]
with open(os.path.join(d, "gh.log"), "a", encoding="utf-8") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
with open(os.path.join(d, "gh.log"), encoding="utf-8") as f:
    n = len(f.readlines())
with open(os.path.join(d, "respostas.json"), encoding="utf-8") as f:
    respostas = json.load(f)
r = respostas[min(n, len(respostas)) - 1]
time.sleep(r.get("dorme", 0))
sys.stdout.write(r.get("saida", ""))
sys.stderr.write(r.get("erro", ""))
sys.exit(r.get("rc", 0))
"""


# ── a cadeia de jobs, simulada ───────────────────────────────────────────────────────────────────────────────────────
def avalia(expr: str, nomes: dict) -> bool:
    """O subconjunto das expressões do GitHub que o release.yml usa: ! && || == != (), texto, nome e função."""
    fichas = re.findall(r"'[^']*'|\w+\(\)|[\w.-]+|&&|\|\||==|!=|[!()]", expr)
    if "".join(fichas) != re.sub(r"\s+(?=(?:[^']*'[^']*')*[^']*$)", "", expr):
        raise AssertionError("expressão que o teste não sabe ler: " + expr)

    def atomo():
        f = fichas.pop(0)
        if f == "!":
            return not atomo()
        if f == "(":
            v = ou()
            assert fichas.pop(0) == ")", expr
            return v
        if f[0] == "'":
            return f[1:-1]
        if f not in nomes:
            raise AssertionError("nome desconhecido no if: " + f)
        return nomes[f]

    def compara():
        a = atomo()
        while fichas and fichas[0] in ("==", "!="):
            igual = fichas.pop(0) == "=="
            a = (str(a).lower() == str(atomo()).lower()) is igual   # o GitHub compara texto sem olhar maiúsculas
        return a

    def e():
        a = compara()
        while fichas and fichas[0] == "&&":
            fichas.pop(0)
            b = compara()
            a = a and b
        return a

    def ou():
        a = e()
        while fichas and fichas[0] == "||":
            fichas.pop(0)
            b = e()
            a = a or b
        return a

    v = ou()
    assert not fichas, expr
    return bool(v)


def precisa(texto: str, nome: str) -> list[str]:
    m = re.search(r"(?m)^    needs: \[?([^\]\n]*)\]?$", sem_comentarios(job(texto, nome)))
    return [x.strip() for x in m.group(1).split(",")] if m else []


def condicao(texto: str, nome: str) -> str:
    m = re.search(r"(?m)^    if: \$\{\{ (.*) \}\}$", sem_comentarios(job(texto, nome)))
    return m.group(1) if m else ""


def simula(texto: str, ref: str, entrada: str, pular: str, resultados: dict, cancelada: bool = False) -> dict:
    """O resultado de cada job. `resultados` diz como termina cada job que roda (padrão: success)."""
    fim = {"entrada": entrada}
    for nome in TESTES + ("release",):
        cadeia, fila = set(), precisa(texto, nome)
        while fila:
            x = fila.pop()
            if x not in cadeia:
                cadeia.add(x)
                fila += precisa(texto, x)
        nomes = {"github.ref_type": ref, "false": False, "needs.entrada.outputs.pular": pular, "always()": True,
                 "cancelled()": cancelada, "success()": all(fim[x] == "success" for x in cadeia),
                 "failure()": any(fim[x] == "failure" for x in cadeia)}
        nomes.update({"needs.%s.result" % x: fim[x] for x in precisa(texto, nome)})
        cond = condicao(texto, nome)
        if not any(f in cond for f in FUNCOES):
            cond = "success() && (%s)" % cond if cond else "success()"
        fim[nome] = resultados.get(nome, "success") if avalia(cond, nomes) else "skipped"
    return fim


class Cadeia(unittest.TestCase):
    def setUp(self):
        job(RELEASE, "entrada")   # sem o job de entrada não há o que simular
        self.assertEqual({n: precisa(RELEASE, n) for n in TESTES}, {n: ["entrada"] for n in TESTES})

    def assertRodaTudo(self, ref: str, entrada: str, pular: str) -> None:
        fim = simula(RELEASE, ref, entrada, pular, {})
        self.assertEqual({n: fim[n] for n in TESTES + ("release",)}, dict.fromkeys(TESTES + ("release",), "success"),
                         (ref, entrada, pular))

    def test_at001_main_que_para_nao_abre_teste_nem_publica(self):
        self.assertEqual(simula(RELEASE, "branch", "success", "sim", {}),
                         dict(dict.fromkeys(TESTES + ("release",), "skipped"), entrada="success"))

    def test_at002_main_sem_tag_testa_e_publica(self):
        self.assertRodaTudo("branch", "success", "nao")

    def test_at003_tag_roda_tudo_com_qualquer_entrada(self):
        for entrada, pular in itertools.product(RESULTADOS, ("sim", "nao", "", "outro")):
            self.assertRodaTudo("tag", entrada, pular)

    def test_at004_entrada_quebrada_ou_sem_saida_roda_tudo(self):
        for pular in ("nao", "", "outro"):
            self.assertRodaTudo("branch", "success", pular)
        for entrada, pular in itertools.product(("failure", "cancelled", "skipped"), ("sim", "nao", "")):
            self.assertRodaTudo("branch", entrada, pular)

    def test_at005_release_so_com_os_tres_verdes(self):
        self.assertEqual(precisa(RELEASE, "release"), list(TESTES))
        for ref, entrada, pular in (("branch", "success", "nao"), ("branch", "failure", ""), ("tag", "success", "nao"),
                                    ("tag", "failure", "")):
            for fins in itertools.product(RESULTADOS, repeat=3):
                fim = simula(RELEASE, ref, entrada, pular, dict(zip(TESTES, fins)))
                self.assertEqual(fim["release"] == "success", fins == ("success",) * 3, (ref, entrada, fins))

    def test_at005_todo_job_de_que_o_release_precisa_esta_na_condicao(self):
        cond = condicao(RELEASE, "release")
        self.assertEqual(re.findall(r"needs\.([\w-]+)\.result == 'success'", cond), precisa(RELEASE, "release"))

    def test_at005_execucao_cancelada_nao_abre_job(self):
        for ref in ("branch", "tag"):
            fim = simula(RELEASE, ref, "success", "nao", {}, cancelada=True)
            self.assertEqual({fim[n] for n in TESTES + ("release",)}, {"skipped"})


class Workflow(unittest.TestCase):
    def test_at007_entrada_so_le_e_so_o_release_escreve(self):
        entrada = sem_comentarios(job(RELEASE, "entrada"))
        self.assertRegex(entrada, r"(?m)^    permissions:\n      contents: read\n      actions: read(?: +#.*)?\n    outputs:$")
        self.assertEqual(re.findall(r"(?m)^ *([\w-]+): write(?: +#.*)?$", sem_comentarios(RELEASE)),
                         ["contents", "id-token", "attestations"])
        self.assertEqual(sem_comentarios(job(RELEASE, "release")).count(": write"), 3)

    def test_at007_entrada_falha_em_vez_de_pendurar(self):
        entrada = sem_comentarios(job(RELEASE, "entrada"))
        self.assertEqual(re.findall(r"(?m)^ *timeout-minutes: (\d+)$", entrada), ["10", "5", "3"])   # job, checkout, programa
        self.assertIn("fetch-depth: 0", entrada)   # sem ele o checkout não traz as tags
        self.assertIn("      pular: ${{ steps.bateria.outputs.pular }}\n", entrada)
        self.assertIn("        id: bateria\n", entrada)
        self.assertRegex(entrada, r"(?m)^        run: python3 -B scripts/bateria-da-main\.py$")
        self.assertNotRegex(entrada, r"(?m)^ *(- )?if:")

    def test_at007_fila_e_passos_dos_jobs_seguem_iguais(self):
        self.assertIn("  group: release-${{ github.ref }}\n  cancel-in-progress: false\n", RELEASE)
        self.assertEqual(sem_entrada(job(RELEASE, "testes-windows")).rstrip(),
                         sem_entrada(job(GATE, "testes-windows"), GATE).rstrip())
        self.assertEqual(re.findall(r"(?m)^      - (?:name: (.*)|uses: .*)$", job(RELEASE, "release")),
                         ["", "Compute version", "Build package and checksums", "Attest the package (before the Release)",
                          "Attestation file and release notes", "Publish release", "Advance the publicada branch"])
        for nome in ("testes", "testes-macos", "release"):
            self.assertNotRegex(sem_comentarios(job(RELEASE, nome)), r"(?m)^ {6,}(- )?if:", nome)


# ── o programa da entrada, executado ─────────────────────────────────────────────────────────────────────────────────
class Programa(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.escreve(self.r, "a.txt", "1\n")
        self.commit(self.r)
        self.sha = self.git(self.r, "rev-parse", "HEAD").strip()
        pasta = self.tmp / "bin"
        pasta.mkdir()
        gh = pasta / "gh"
        gh.write_text(GH.format(python=sys.executable), encoding="utf-8")
        gh.chmod(gh.stat().st_mode | stat.S_IEXEC)
        if WINDOWS:   # o Python nativo não roda script sem extensão; o .bat o chama
            (pasta / "gh.bat").write_text('@"%s" "%s" %%*\r\n' % (sys.executable, gh), encoding="utf-8")
        self.dir_gh = self.tmp / "ghdir"
        self.dir_gh.mkdir()
        self.saida = self.tmp / "github-output"
        self.env = dict(self.env, PATH=str(pasta) + os.pathsep + self.env["PATH"], GH_DIR=str(self.dir_gh),
                        GITHUB_REF_TYPE="branch", GITHUB_SHA=self.sha, GITHUB_OUTPUT=str(self.saida))

    def execucao(self, **muda) -> dict:
        return dict(dict(headSha=self.sha, headBranch="v1.2.0", event="push", status="queued", conclusion="",
                         url="https://example.com/execucao-da-tag"), **muda)

    def entrada(self, *respostas, espera="0", limite="60", **env) -> tuple[str, str]:
        """(o que foi para GITHUB_OUTPUT, o que foi impresso). Resposta: lista de execuções ou um dict do gh de mentira."""
        cenario = [r if isinstance(r, dict) else {"saida": json.dumps(r)} for r in respostas] or [{"rc": 9}]
        (self.dir_gh / "respostas.json").write_text(json.dumps(cenario), encoding="utf-8")
        for f in (self.saida, self.dir_gh / "gh.log"):
            if f.exists():
                f.unlink()
        rc, out, err = self.roda([sys.executable, "-B", PROGRAMA, "--espera", espera, "--intervalo", "0.1",
                                  "--limite", limite], self.r, dict(self.env, **env))
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("Traceback", err)
        self.assertResultado(out)
        self.assertEqual(out.count("::notice::"), 1, out)
        return self.saida.read_bytes().decode("utf-8"), out

    def consultas(self) -> list[list[str]]:
        p = self.dir_gh / "gh.log"
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []

    def test_at001_main_com_a_execucao_da_tag_para(self):
        self.git(self.r, "tag", "-a", "v1.2.0", "-m", "versão")
        for estado, fim in (("queued", ""), ("in_progress", ""), ("pending", ""), ("requested", ""), ("waiting", ""),
                            ("completed", "success")):
            with self.subTest(estado=estado):
                gravado, out = self.entrada([self.execucao(status=estado, conclusion=fim)])
                self.assertEqual(gravado, "pular=sim\n")
                self.assertIn("v1.2.0", out)
                self.assertIn("https://example.com/execucao-da-tag", out)
        c = self.consultas()[0]
        self.assertEqual(c[:2], ["run", "list"])
        for opcao, valor in (("--workflow", "release.yml"), ("--branch", "v1.2.0"), ("--event", "push"), ("--commit", self.sha)):
            self.assertEqual(c[c.index(opcao) + 1], valor)

    def test_at001_vale_a_maior_tag_do_commit(self):
        for t in ("v1.9.0", "v1.10.0", "v1.11.0-rc1"):
            self.git(self.r, "tag", t)
        gravado, _ = self.entrada([self.execucao(headBranch="v1.10.0")])
        self.assertEqual((gravado, self.consultas()[0][5]), ("pular=sim\n", "v1.10.0"))

    def test_at002_commit_sem_tag_de_versao_testa_e_publica(self):
        self.git(self.r, "tag", "v0.9.0")
        self.commit(self.r, "depois da tag")
        novo = self.git(self.r, "rev-parse", "HEAD").strip()
        for t in ("v2.3.0-rc1", "arquivo/v1.0.0", "v1.2"):
            self.git(self.r, "tag", t)
        gravado, _ = self.entrada([self.execucao(headSha=novo, headBranch="v2.3.0")], GITHUB_SHA=novo)
        self.assertEqual((gravado, self.consultas()), ("pular=nao\n", []))

    def test_at003_execucao_de_tag_nao_consulta_nada(self):
        self.git(self.r, "tag", "v1.2.0")
        gravado, _ = self.entrada([self.execucao()], GITHUB_REF_TYPE="tag")
        self.assertEqual((gravado, self.consultas()), ("pular=nao\n", []))

    def test_at004_na_duvida_roda_tudo(self):
        self.git(self.r, "tag", "v1.2.0")
        duvidas = {
            "sem execução da tag": [],
            "outro commit": [self.execucao(headSha="0" * 40)],
            "outra tag": [self.execucao(headBranch="v1.3.0")],
            "a própria main": [self.execucao(headBranch="main")],
            "outro evento": [self.execucao(event="workflow_dispatch")],
            "vermelha": [self.execucao(status="completed", conclusion="failure")],
            "cancelada": [self.execucao(status="completed", conclusion="cancelled")],
            "estado desconhecido": [self.execucao(status="novo")],
            "sem os campos": [{}],
            "sem endereço": [self.execucao(url="")],
            "endereço que não é texto de uma linha": [self.execucao(url="https://example.com/a\npular=sim")],
            "lista de outra coisa": ["x", 1, None],
            "resposta que não é lista": {"saida": '{"message": "Not Found"}'},
            "resposta ilegível": {"saida": "<html>"},
            "resposta vazia": {"saida": ""},
            "gh com erro": {"rc": 1, "erro": "HTTP 502\n", "saida": json.dumps([self.execucao()])},
        }
        for nome, resposta in duvidas.items():
            with self.subTest(nome):
                gravado, out = self.entrada(resposta)
                self.assertEqual(gravado, "pular=nao\n")
                self.assertIn("na dúvida", out)

    def test_at004_evento_que_nao_diz_branch_roda_tudo(self):
        self.git(self.r, "tag", "v1.2.0")
        for tipo in ("", "outro"):
            with self.subTest(tipo=tipo):
                self.assertEqual(self.entrada([self.execucao()], GITHUB_REF_TYPE=tipo)[0], "pular=nao\n")

    def test_at004_gh_lento_ou_git_que_falha_roda_tudo(self):
        self.git(self.r, "tag", "v1.2.0")
        lenta = {"dorme": 4, "saida": json.dumps([self.execucao()])}
        self.assertEqual(self.entrada(lenta, limite="1")[0], "pular=nao\n")
        for sha in ("", "HEAD", "0" * 40):   # sem o commit do evento não há como achar a tag
            with self.subTest(sha=sha):
                self.assertEqual(self.entrada([self.execucao()], GITHUB_SHA=sha)[0], "pular=nao\n")

    def test_at006_espera_a_execucao_aparecer(self):
        self.git(self.r, "tag", "v1.2.0")
        gravado, _ = self.entrada([], {"rc": 1}, [self.execucao()], espera="60")
        self.assertEqual((gravado, len(self.consultas())), ("pular=sim\n", 3))

    def test_at006_com_os_tempos_padrao_nunca_passa_de_60_segundos(self):
        spec = importlib.util.spec_from_file_location("bateria_da_main", str(PROGRAMA))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        agora, consultas, demoras = [0.0], [], []

        def roda(cmd, limite):   # o git responde na hora; cada consulta ao gh demora o que o caso diz e não acha nada
            if cmd[0] == "git":
                return "v1.2.0\n"
            demora = demoras[min(len(consultas), len(demoras) - 1)]
            consultas.append(agora[0])
            agora[0] += min(limite, demora)
            return "[]"

        def dorme(s):
            agora[0] += s

        ambiente = {"GITHUB_REF_TYPE": "branch", "GITHUB_SHA": "a" * 40, "GITHUB_OUTPUT": str(self.saida)}
        with mock.patch.object(m, "roda", roda), mock.patch.object(time, "monotonic", lambda: agora[0]), \
                mock.patch.object(time, "sleep", dorme), mock.patch.dict(os.environ, ambiente), \
                mock.patch.object(sys, "argv", ["bateria-da-main.py"]), mock.patch("builtins.print"):
            # a última consulta pode começar a menos de 1 s do fim: a demora da 1ª escolhe quanto falta (avaliador, A2)
            for caso in ([99.0], [0.0], [9.9, 0, 0, 0, 0, 99.0], [4.5, 5.2, 0, 0, 99.0]):
                with self.subTest(demoras=caso):
                    agora[0], consultas[:], demoras[:] = 0.0, [], caso
                    self.saida.write_text("", encoding="utf-8")
                    self.assertEqual(m.main(), 0)
                    self.assertEqual(self.saida.read_text(encoding="utf-8"), "pular=nao\n")
                    self.assertGreater(len(consultas), 1)
                    self.assertLessEqual(agora[0], 60)


if __name__ == "__main__":
    unittest.main()
