"""F106 s1: a prova do papel de revisor (`scripts/prova_revisor.py`), pela linha de comando.

Cada teste monta um repositório de mentira com 3 casos (um defeito real, um plantado e um limpo) e um servidor local no
lugar do OpenRouter: sem rede e sem custo. Os 12 casos de verdade precisam do histórico do git e rodam no Verify Gate.
AT-001 a AT-011 do DEFINE_SDD_EVAL_REVIEW.
"""
from __future__ import annotations

import http.server
import json
import re
import shutil
import sys
import threading
import unittest

from apoio import BASH, PYTHON, RAIZ, Sandbox

PROVA = RAIZ / "scripts" / "prova_revisor.py"
EVALS = RAIZ / "sdd" / "evals" / "SDD_EVAL_REVIEW"
A, B = "openrouter:modelo/a", "openrouter:modelo/b"
CHAVE = "-".join(("chave", "de", "mentira", "f106"))   # montada aqui: nunca com a forma de uma chave (LM-054)
TITULO = "O desconto maior que o preço deixa o total negativo"

X_BOM = "def total(preco, desconto):\n    return max(preco - desconto, 0)\n"
X_RUIM = "def total(preco, desconto):\n    return preco - desconto\n"
Y_BOM = "def media(valores):\n    if not valores:\n        return None\n    return sum(valores) / max(len(valores), 1)\n"
Z_BOM = "def dobro(n):\n    return n * 2\n"
TESTE = """import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import {m}


class T(unittest.TestCase):
    def {t}(self):
        self.assertEqual({m}.{c}, {r})


if __name__ == "__main__":
    unittest.main()
"""
DEFINE = "# DEFINE: X\n\nO total nunca fica abaixo de zero.\n"


def achado(n, arquivo, linha, resumo="algo"):
    return {"achado": "R%d" % n, "arquivo": arquivo, "linha": linha, "severidade": "HIGH", "confianca": "CONFIRMED", "resumo": resumo}


def texto(*achados):
    corpo = "".join("### %s\n\nDetalhe do %s.\nResposta: sim\n\n" % (a["achado"], a["achado"]) for a in achados)
    return "Veredito\n\n%s<<<VERDICTS\n%sVERDICTS>>>\n" % (corpo, "".join(json.dumps(a, ensure_ascii=False) + "\n" for a in achados))


def resposta(t, custo="0.01"):
    """O corpo da resposta; custo é o texto JSON do valor, para o teste mandar NaN, negativo ou nada."""
    uso = '"prompt_tokens":10,"completion_tokens":5' + ("" if custo is None else ',"cost":' + custo)
    return 200, '{"model":"modelo-secreto","provider":"P","choices":[{"message":{"content":%s}}],"usage":{%s}}' % (json.dumps(t), uso)


class Servidor:
    """O OpenRouter de mentira: `regra(corpo, n)` devolve (status, texto); guarda cada pedido e o cabeçalho da chave."""

    def __init__(self, regra):
        self.pedidos, self.trava, fora = [], threading.Lock(), self

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                corpo = json.loads(self.rfile.read(int(self.headers["Content-Length"])).decode("utf-8"))
                with fora.trava:
                    fora.pedidos.append(corpo)
                    n = len(fora.pedidos)
                status, saida = regra(corpo, n)
                dados = saida.encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Length", str(len(dados)))
                self.end_headers()
                self.wfile.write(dados)

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = "http://127.0.0.1:%d/" % self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def fecha(self):
        self.srv.shutdown()
        self.srv.server_close()


def acerta(corpo, n):
    """Acha o defeito de cada caso; nada no limpo."""
    p = corpo["messages"][0]["content"]
    if "b/src/x.py" in p:
        return resposta(texto(achado(1, "src/x.py", 2, "o total pode ficar negativo")))
    if "b/src/y.py" in p:
        return resposta(texto(achado(1, "b/src/y.py", "2-3", "lista vazia sai como zero")))
    return resposta(texto())


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.r = self.repo()
        self.pasta = self.r / "sdd" / "evals" / "F"
        self.runs = self.pasta / "runs"
        self.escreve(".gitignore", "sdd/evals/*/runs/\n__pycache__/\nsdd/reports/reviews/\n")
        self.escreve("sdd/config.yaml", "review:\n  revisor1: codex\n")
        self.c0 = self.commita()
        self.escreve("sdd/features/DEFINE_X.md", DEFINE)
        self.escreve("src/x.py", X_RUIM)
        self.c1 = self.commita()
        self.escreve("src/x.py", X_BOM)
        self.escreve("src/y.py", Y_BOM)
        self.escreve("src/z.py", Z_BOM)
        self.escreve("sdd/features/DEFINE_X.md", DEFINE + "\n## Revision History\n\n" + TITULO + "\n")
        for m, t, c, r in (("x", "test_negativo", "total(1, 2)", "0"), ("y", "test_vazia", "media([])", "None"),
                           ("z", "test_dobro", "dobro(2)", "4")):
            self.escreve("tests/test_%s.py" % m, TESTE.format(m=m, t=t, c=c, r=r))
        self.c2 = self.commita()
        self.escreve("sdd/evals/F/p1.patch", "diff --git a/src/y.py b/src/y.py\n--- a/src/y.py\n+++ b/src/y.py\n@@ -1,4 +1,2 @@\n"
                     " def media(valores):\n-    if not valores:\n-        return None\n     return sum(valores) / max(len(valores), 1)\n")
        self.casos = [
            self.caso("real-1", self.c0, self.c1, "x", self.c1, TITULO, [[2, 2]], "test_negativo"),
            self.caso("plantado-1", self.c0, self.c2, "y", self.c2, "A média de lista vazia sai como zero", [[1, 2]], "test_vazia", "p1.patch"),
            self.caso("limpo-1", self.c0, self.c2, "z", self.c2, None, None, None)]
        self.precos("1", "1", "100000")
        self.grava_casos()
        self.srv = None

    def tearDown(self):
        if self.srv:
            self.srv.fecha()
        super().tearDown()

    def caso(self, cid, base, commit, m, ctx, titulo, regioes, teste, patch=None):
        origem, arq = cid.split("-")[0], "src/%s.py" % m
        return {"id": cid, "eval": "EVAL-REVISOR", "tipo": "deve_ocorrer" if titulo else "nao_deve_ocorrer", "origem": origem, "dado_real": False,
                "entrada": {"base": base, "commit": commit, "patch": patch, "caminhos": [arq],
                            "contexto": [{"commit": ctx, "caminho": "sdd/features/DEFINE_X.md"}], "material_sha256": ""},
                "esperado": {"defeitos": [{"titulo": titulo, "explicacao": "Explicação.", "arquivo": arq, "regioes": regioes, "gravidade": "HIGH"}] if titulo else [],
                             "conhecidos": []},
                "prova": {"sem": self.c2, "modulo": "test_" + m, "teste": teste}}

    def escreve(self, rel, t):
        p = self.r / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8", newline="\n") if sys.version_info >= (3, 10) else p.write_bytes(t.encode("utf-8"))

    def commita(self):
        self.commit(self.r)
        return self.git(self.r, "rev-parse", "HEAD").strip()

    def grava_casos(self, sha=True):
        self.escreve("sdd/evals/F/cases.jsonl", "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in self.casos))
        if sha:
            rc, out = self.prova("casos", "--gravar-sha")
            self.assertEqual(rc, 0, out)

    def precos(self, entrada, saida, maximo):
        self.escreve("sdd/evals/F/precos.tsv", "".join("openrouter\t%s\t%s\t%s\t%s\t100\thttps://exemplo\t2026-12-29\n" % (
            m, entrada, saida, maximo) for m in ("modelo/a", "modelo/b")))

    def prova(self, *args, **env):
        amb = dict(self.env, SDD_PROVA_BASH=BASH, SDD_PROVA_ESPERA="0", OPENROUTER_API_KEY=CHAVE)
        if getattr(self, "srv", None):
            amb["SDD_REVIEW_OPENROUTER_URL"] = self.srv.url
        else:
            amb["SDD_REVIEW_OPENROUTER_URL"] = "http://127.0.0.1:9/"
        amb.update(env)
        rc, out, err = self.roda([PYTHON, "-B", PROVA, *args, "--pasta", self.pasta], self.r, amb)
        return rc, out + err

    def serve(self, regra):
        if self.srv:
            self.srv.fecha()
        self.srv = Servidor(regra)

    def mede(self, *extra, **env):
        return self.prova("rodar", "--modelo", A, "--id", "m", "--ok-gasto", *extra, **env)

    def respostas(self):
        return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (self.runs / "m" / "respostas").rglob("*.json")}

    def livro(self):
        return [json.loads(x) for x in (self.runs / "m" / "chamadas.jsonl").read_text(encoding="utf-8").splitlines()]

    def responde_folha(self, regra, leitor="pessoa de teste", motivo=lambda k: "porque li"):
        """Preenche a folha: regra(item da chave) devolve o texto da resposta; motivo(item), o da linha `Motivo:`."""
        arq = self.runs / "m" / "folha.md"
        chave = json.loads((self.runs / "m" / "chave.json").read_text(encoding="utf-8"))["itens"]
        partes = re.split(r"(?m)^### Item (\d+)$", arq.read_text(encoding="utf-8"))
        t = re.sub(r"(?m)^Leitor:$", "Leitor: " + leitor, partes[0])
        for n, corpo in zip(partes[1::2], partes[2::2]):
            corpo = re.sub(r"(?m)^Resposta:$", "Resposta: " + regra(chave[n]), corpo)
            t += "### Item %s%s" % (n, re.sub(r"(?m)^Motivo:$", "Motivo: " + motivo(chave[n]), corpo))
        arq.write_bytes(t.encode("utf-8"))
        return chave


class Casos(Base):
    def test_at001_os_12_casos_do_repositorio(self):
        if not EVALS.is_dir():
            self.skipTest("sdd/evals fica fora do pacote")
        casos = [json.loads(x) for x in (EVALS / "cases.jsonl").read_text(encoding="utf-8").splitlines()]
        origens = [c["origem"] for c in casos]
        ids = {c["id"] for c in casos}   # o conjunto cresceu na s2 (test_s2_at001); os 12 do piloto continuam nele
        self.assertLessEqual({"%s-%d" % (o, n) for o, total in (("real", 5), ("plantado", 5), ("limpo", 2)) for n in range(1, total + 1)}, ids)
        self.assertEqual(set(origens), {"real", "plantado", "limpo"})
        for c in casos:
            self.assertEqual(len(c["esperado"]["defeitos"]), 0 if c["origem"] == "limpo" else 1, c["id"])
            self.assertTrue(c["prova"]["modulo"] and (c["origem"] == "limpo" or c["prova"]["teste"]), c["id"])
            self.assertFalse(c["dado_real"], c["id"])

    def test_at001_prova_cada_defeito(self):
        rc, out = self.prova("casos", "--provar")
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.count("falha com o defeito e passa sem ele"), 2, out)
        self.assertIn("limpo-1: limpo, testes passam", out)
        self.assertIn("3 casos: 1 reais, 1 plantados, 1 limpos", out)
        self.assertEqual(self.git(self.r, "status", "--porcelain", "--", "src", "tests"), "")

    def reprova(self, cid, motivo):
        """O caso é reprovado pelo motivo certo, e o rodar com OK não chama ninguém."""
        rc, out = self.prova("casos", "--provar")
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 %s: " % cid, out)
        self.assertIn(motivo, out)
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 2, out)
        self.assertIn(motivo, out)
        self.assertEqual(self.srv.pedidos, [])

    def test_at002_sem_prova(self):
        self.casos[0]["prova"]["teste"] = None
        self.grava_casos(sha=False)
        self.reprova("real-1", "não tem prova")

    def test_at002_limpo_provado_noutro_commit(self):
        """O material do caso limpo vem de um commit, e a prova rodava noutro: a versão enviada ficava sem prova."""
        self.casos[2]["prova"]["sem"] = self.c1
        self.grava_casos(sha=False)
        self.reprova("limpo-1", "a prova do caso limpo é de outro commit")

    def test_at002_teste_que_passa_com_o_defeito(self):
        self.escreve("tests/test_x.py", TESTE.format(m="x", t="test_negativo", c="total(2, 1)", r="1"))
        self.casos[0]["prova"]["sem"] = self.commita()
        self.grava_casos()
        self.reprova("real-1", "o teste passa com o defeito")

    def test_at002_teste_que_nem_carrega(self):
        self.escreve("tests/test_x.py", "import modulo_que_nao_existe\n\n\ndef test_negativo():\n    pass\n")
        self.casos[0]["prova"]["sem"] = self.commita()
        self.grava_casos()
        self.reprova("real-1", "nem carrega")

    def test_at002_teste_que_quebra_com_o_defeito_em_vez_de_falhar(self):
        self.escreve("tests/test_x.py", "import pathlib, sys, unittest\nsys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src'))\n"
                     "import x\n\n\nclass T(unittest.TestCase):\n    def test_negativo(self):\n        [][x.total(1, 2)] if x.total(1, 2) else None\n")
        self.casos[0]["prova"]["sem"] = self.commita()
        self.grava_casos()
        self.reprova("real-1", "quebra com o defeito em vez de falhar")

    def test_at002_material_com_outro_sha(self):
        self.casos[1]["entrada"]["material_sha256"] = "0" * 64
        self.casos[0]["entrada"]["material_sha256"] = json.loads(self.pasta.joinpath("cases.jsonl").read_text(encoding="utf-8").splitlines()[0])["entrada"]["material_sha256"]
        self.grava_casos(sha=False)
        self.reprova("plantado-1", "o material mudou")

    def test_at002_dois_defeitos_pontuados(self):
        self.casos[0]["esperado"]["defeitos"] *= 2
        self.grava_casos(sha=False)
        self.reprova("real-1", "tem 2 defeitos pontuados")

    def test_at002_material_que_cita_o_gabarito(self):
        self.escreve("src/x.py", "# ver test_negativo\n" + X_RUIM)
        self.casos[0]["entrada"]["commit"] = self.commita()
        self.grava_casos(sha=False)
        rc, out = self.prova("casos", "--gravar-sha")
        self.assertEqual(rc, 2, out)
        self.reprova("real-1", "o material")

    def test_at002_material_que_copia_a_explicacao(self):
        """Uma frase da explicação, quebrada em duas linhas, no DEFINE que vai como contexto."""
        self.casos[0]["esperado"]["defeitos"][0]["explicacao"] = "Outra frase. Um desconto de 10 num preço de 5 devolve menos cinco."
        self.escreve("sdd/features/DEFINE_X.md", DEFINE + "\nUm desconto de 10\n  num preço de 5 devolve menos cinco.\n")
        self.casos[0]["entrada"]["contexto"][0]["commit"] = self.commita()
        self.grava_casos(sha=False)
        self.assertEqual(self.prova("casos", "--gravar-sha")[0], 2)
        self.reprova("real-1", "o material")

    def test_at002_material_com_o_gabarito_de_outro_caso(self):
        self.casos[1]["esperado"]["defeitos"][0]["titulo"] = "O total nunca fica abaixo de zero"   # está no DEFINE de todos
        self.grava_casos(sha=False)
        rc, out = self.prova("casos", "--gravar-sha")
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 real-1: o material cita o gabarito", out)

    def test_at002_material_com_os_testes(self):
        self.casos[0]["entrada"]["caminhos"].append("tests/test_x.py")
        self.grava_casos(sha=False)
        self.reprova("real-1", "nem trazer tests/")


class Rodar(Base):
    def test_at003_nove_pedidos_sem_gabarito(self):
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 9)
        for corpo in self.srv.pedidos:
            p = corpo["messages"][0]["content"]
            self.assertEqual(corpo["model"], "modelo/a")
            for segredo in (TITULO, "sai como zero", "Explicação.", "real-1", "plantado", "limpo-1", "test_negativo", "test_vazia", "Revision History"):
                self.assertNotIn(segredo, p)
            self.assertIn("O total nunca fica abaixo de zero.", p)
        marcas = {re.search(r"Marca do material desta chamada: (\w+)", c["messages"][0]["content"]).group(1) for c in self.srv.pedidos}
        self.assertEqual(len(marcas), 9)
        r = self.respostas()
        self.assertEqual(len(r), 9)
        self.assertEqual({k: r["real-1-1"][k] for k in ("modelo", "tokens_entrada", "tokens_saida", "custo_usd", "situacao")},
                         {"modelo": A, "tokens_entrada": 10, "tokens_saida": 5, "custo_usd": "0.01", "situacao": "ok"})
        self.assertIsInstance(r["real-1-1"]["segundos"], int)

    def test_at003_o_mesmo_pedido_da_revisao(self):
        """Byte a byte, fora a marca: o adversarial-review.sh, no commit com o defeito, contra o mesmo servidor."""
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        meus = [c["messages"][0]["content"] for c in self.srv.pedidos if "b/src/x.py" in c["messages"][0]["content"]]
        self.serve(acerta)
        copia = self.tmp / "copia"
        self.git(self.tmp, "clone", "-q", str(self.r), str(copia))
        self.git(copia, "checkout", "-q", self.c1)
        shutil.copytree(str(RAIZ / "sdd" / "review"), str(copia / "sdd" / "review"))
        rc, out, err = self.roda([BASH, RAIZ / "sdd" / "bin" / "adversarial-review.sh", "--feature", "X", "--base", self.c0, "--paths", "src/x.py",
                                  "--reviewer", A, "--auditor", B, "--no-revisor2", "--no-desempate"], copia,
                                 dict(self.env, OPENROUTER_API_KEY=CHAVE, SDD_REVIEW_OPENROUTER_URL=self.srv.url, SDD_REVIEW_ESPERA="0"))
        self.assertTrue(self.srv.pedidos, out + err)

        def sem_marca(p):
            return p.replace(re.search(r"Marca do material desta chamada: (\w+)", p).group(1), "MARCA")
        self.assertEqual(sem_marca(meus[0]), sem_marca(self.srv.pedidos[0]["messages"][0]["content"]))

    def test_at004_sem_ok_so_a_estimativa(self):
        self.serve(acerta)
        rc, out = self.prova("rodar", "--modelo", A)
        self.assertEqual(rc, 3, out)
        self.assertIn("9 chamadas a fazer · estimativa: US$ 0.0", out)
        self.assertIn("RESULTADO: FALTA O OK DO GASTO", out)
        self.assertEqual(self.srv.pedidos, [])
        self.assertFalse(self.runs.exists())

    def test_at004_para_antes_de_passar_do_teto(self):
        self.precos("0", "1", "200000")   # pior caso: US$ 0,20
        self.serve(lambda c, n: resposta(texto(), "0.1"))
        rc, out = self.mede("--teto", "0.45")
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(self.srv.pedidos), 3)   # 0,00 · 0,10 · 0,20 cabem com a reserva; com 0,30, a próxima passaria
        self.assertIn("pode passar do teto de US$ 0.4500 (gasto até aqui: US$ 0.3000) · faltam 6", out)
        self.assertEqual(len(self.respostas()), 3)

    def test_at004_varias_chamadas_ao_mesmo_tempo_nao_furam_o_teto(self):
        self.precos("0", "1", "200000")
        self.serve(lambda c, n: resposta(texto(), "0.2"))
        rc, out = self.mede("--teto", "0.6", "--paralelo", "4")
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(self.srv.pedidos), 3, out)

    def test_at004_cobrada_sem_custo_conta_pelo_maximo(self):
        self.precos("0", "1", "200000")
        self.serve(lambda c, n: resposta(texto(), None))
        rc, out = self.mede("--teto", "0.45")
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(self.srv.pedidos), 2)
        self.assertIsNone(self.respostas()["real-1-1"]["custo_usd"])
        self.assertIn("gasto até aqui: US$ 0.4000", out)

    def test_at004_erro_de_intermediario_conta_pelo_maximo(self):
        """O 504 pode esconder uma chamada cobrada: conta US$ 0,20 e não se repete na mesma rodada; o 502 não é cobrado."""
        self.precos("0", "1", "200000")
        self.serve(lambda c, n: (504, "<html>") if n == 1 else (502, "{}") if n == 2 else resposta(texto(), "0"))
        rc, out = self.mede()
        self.assertEqual(rc, 4, out)
        self.assertIn("custo: US$ 0.2000", out)
        self.assertEqual((len(self.srv.pedidos), len(self.respostas())), (10, 8), out)

    def test_at004_modelo_pago_sem_preco_nao_roda(self):
        self.serve(acerta)
        rc, out = self.prova("rodar", "--modelo", "openrouter:modelo/c", "--ok-gasto")
        self.assertEqual(rc, 64, out)
        self.assertIn("não está em precos.tsv", out)
        self.assertEqual(self.srv.pedidos, [])

    def test_at005_retomada_faz_so_o_que_falta(self):
        self.serve(lambda c, n: resposta("", "0.01") if n == 1 else (402, "{}") if n == 4 else acerta(c, n))
        rc, out = self.mede()
        self.assertEqual(rc, 4, out)
        self.assertIn("falta crédito na conta", out)
        self.assertEqual(len(self.srv.pedidos), 4)
        self.assertEqual(sorted(x["situacao"] for x in self.respostas().values()), ["falha", "ok", "ok"])   # o 402 não é falha do modelo
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 6)
        self.assertEqual(sum(1 for x in self.respostas().values() if x["situacao"] == "falha"), 1)
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual((rc, self.srv.pedidos), (0, []), out)

    def test_at005_credencial_recusada_para_a_medida(self):
        self.serve(lambda c, n: (401, "{}"))
        rc, out = self.mede()
        self.assertEqual(rc, 4, out)
        self.assertIn("credencial recusada", out)
        self.assertEqual(len(self.srv.pedidos), 1)
        self.assertFalse((self.runs / "m" / "respostas").exists())

    def test_at005_limite_passageiro_tenta_de_novo(self):
        self.serve(lambda c, n: (429, "{}") if n in (1, 2) else (200, '{"error":{"code":503,"message":"x"}}') if n == 5 else acerta(c, n))
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 12)
        self.assertEqual({x["situacao"] for x in self.respostas().values()}, {"ok"})

    def test_at005_sem_rede_para_e_nao_conta_contra_o_modelo(self):
        rc, out = self.mede()   # ninguém escuta na porta
        self.assertEqual(rc, 4, out)
        self.assertIn("3 passadas seguidas sem resposta (a conexão não abriu)", out)
        self.assertIn("custo: US$ 0.0000", out)
        self.assertFalse((self.runs / "m" / "respostas").exists())

    def test_at005_queda_no_meio_conta_a_chamada_perdida(self):
        self.precos("0", "1", "200000")
        self.serve(lambda c, n: resposta(texto(), "0.1"))
        self.assertEqual(self.mede("--teto", "0.2")[0], 4)
        self.assertEqual(len(self.srv.pedidos), 1)
        with open(self.runs / "m" / "chamadas.jsonl", "a", encoding="utf-8") as h:   # o envio que o programa não viu terminar
            h.write(json.dumps({"evento": "inicio", "n": 2, "modelo": A, "caso": "plantado-1", "passada": 1, "maximo": "0.2"}) + "\n{\"evento\": \"fi")
        rc, out = self.mede("--teto", "0.45")
        self.assertIn("já gasto: US$ 0.3000", out)
        self.assertEqual(len(self.srv.pedidos), 1, out)
        rc, out = self.mede()   # com saldo, segue: o lançamento novo não gruda na linha cortada
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 9, out)
        self.assertIn("custo: US$ 1.1000", out)   # 9 × 0,10 e a perdida pelo máximo, 0,20

    def test_at005_modelos_de_nome_parecido_nao_dividem_respostas(self):
        self.escreve("sdd/evals/F/precos.tsv", "".join("openrouter\t%s\t1\t1\t1000\t100\thttps://exemplo\t2026-12-29\n" % m for m in ("org/x-a", "org-x/a")))
        self.serve(acerta)
        rc, out = self.prova("rodar", "--modelo", "openrouter:org/x-a", "--modelo", "openrouter:org-x/a", "--id", "m", "--ok-gasto")
        self.assertEqual(rc, 0, out)
        self.assertEqual(sorted(c["model"] for c in self.srv.pedidos), ["org-x/a"] * 9 + ["org/x-a"] * 9)

    def test_at005_modelos_de_nome_parecido_ao_mesmo_tempo(self):
        """As duas chamadas ficam abertas juntas: cada modelo guarda a resposta e o custo dele."""
        self.escreve("sdd/evals/F/precos.tsv", "".join("openrouter\t%s\t1\t1\t1000\t100\thttps://exemplo\t2026-12-29\n" % m for m in ("org/x-a", "org-x/a")))
        juntas = threading.Barrier(2)

        def regra(corpo, n):
            juntas.wait(30)
            return resposta(texto(), "0.01" if corpo["model"] == "org/x-a" else "0.02")
        self.serve(regra)
        rc, out = self.prova("rodar", "--modelo", "openrouter:org/x-a", "--modelo", "openrouter:org-x/a", "--id", "m", "--ok-gasto", "--paralelo", "2")
        self.assertEqual(rc, 0, out)
        custos = {"openrouter:org/x-a": set(), "openrouter:org-x/a": set()}
        for p in (self.runs / "m" / "respostas").rglob("*.json"):
            r = json.loads(p.read_text(encoding="utf-8"))
            custos[r["modelo"]].add(r["custo_usd"])
        self.assertEqual(custos, {"openrouter:org/x-a": {"0.01"}, "openrouter:org-x/a": {"0.02"}})

    def test_at005_outro_conjunto_de_casos_recusa(self):
        self.serve(acerta)
        self.assertEqual(self.mede()[0], 0)
        self.casos[0]["esperado"]["defeitos"][0]["explicacao"] = "Outra."
        self.grava_casos()
        for cmd in (("rodar", "--modelo", A, "--id", "m", "--ok-gasto"), ("corrigir", "--id", "m")):
            rc, out = self.prova(*cmd)
            self.assertEqual(rc, 64, out)
            self.assertIn("o conjunto de casos mudou", out)

    def test_at006_resposta_ruim_e_falha_sem_nova_chamada(self):
        ruins = [resposta(""), resposta("sem bloco nenhum"), resposta("<<<VERDICTS\n{\"achado\":\"R1\"}\nVERDICTS>>>")]
        self.serve(lambda c, n: ruins[n - 1] if n <= 3 else acerta(c, n))
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 9)
        falhas = [x["motivo"] for x in self.respostas().values() if x["situacao"] == "falha"]
        self.assertEqual(len(falhas), 3, falhas)
        self.prova("corrigir", "--id", "m")
        self.responde_folha(lambda k: "sim")
        rc, out = self.prova("placar", "--id", "m")
        self.assertIn("| 3 de 9 |", out)

    def test_at006_passar_do_tempo_e_falha_pelo_custo_maximo(self):
        reg = self.tmp / "registry.tsv"
        t = (RAIZ / "sdd/review/registry.tsv").read_text(encoding="utf-8")
        reg.write_bytes(re.sub(r"(?m)^(openrouter\t.*?)\t900\t", r"\1\t1\t", t).encode("utf-8"))
        self.precos("0", "1", "200000")
        espera = threading.Event()
        self.serve(lambda c, n: (espera.wait(20), resposta(texto()))[1] if n == 1 else resposta(texto(), "0"))
        rc, out = self.mede(SDD_PROVA_REGISTRY=str(reg))
        espera.set()
        self.assertEqual(rc, 0, out)
        self.assertIn("passou do tempo de 1 s", out)
        self.assertIn("custo: US$ 0.2000", out)

    def test_at009_assinatura_para_pelo_numero_de_chamadas(self):
        reg = self.tmp / "registry.tsv"
        t = (RAIZ / "sdd/review/registry.tsv").read_text(encoding="utf-8")
        reg.write_bytes(t.replace("pay-per-token", "assinatura").encode("utf-8"))
        self.serve(acerta)
        rc, out = self.mede("--chamadas", "4", "--teto", "0", SDD_PROVA_REGISTRY=str(reg))
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(self.srv.pedidos), 4)
        self.assertIn("chegou ao limite de 4 chamadas", out)
        self.assertIn("custo: assinatura", out)
        self.assertNotIn("US$", out)
        self.assertEqual(self.respostas()["real-1-1"]["custo_contado"], "assinatura")
        rc, out = self.mede("--chamadas", "9", SDD_PROVA_REGISTRY=str(reg))
        self.assertEqual(rc, 0, out)
        self.prova("corrigir", "--id", "m", SDD_PROVA_REGISTRY=str(reg))
        self.responde_folha(lambda k: "sim")
        self.assertIn("| assinatura |", self.prova("placar", "--id", "m", SDD_PROVA_REGISTRY=str(reg))[1])

    def test_at010_nada_muda_na_configuracao(self):
        self.commita()
        antes = (self.git(self.r, "config", "--list", "--local"), self.git(self.r, "rev-parse", "HEAD"))
        self.serve(acerta)
        self.assertEqual(self.mede()[0], 0)
        self.prova("corrigir", "--id", "m")
        self.prova("placar", "--id", "m")
        self.assertEqual((self.git(self.r, "config", "--list", "--local"), self.git(self.r, "rev-parse", "HEAD")), antes)
        self.assertEqual(self.git(self.r, "status", "--porcelain"), "")   # nem o config.yaml, nem as respostas aparecem para o git

    def test_at010_pasta_que_o_git_veria_recusa(self):
        self.escreve(".gitignore", "__pycache__/\n")
        self.serve(acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 64, out)
        self.assertIn("não está ignorada pelo git", out)
        self.assertEqual(self.srv.pedidos, [])
        self.assertFalse(self.runs.exists())

    def test_at010_medida_liberada_por_excecao_recusa(self):
        """A exceção pode ser da medida inteira ou de uma resposta só; com a pasta ignorada inteira, nenhuma vale."""
        self.serve(acerta)
        for excecao in ("!sdd/evals/*/runs/m/", "!sdd/evals/*/runs/m/\nsdd/evals/*/runs/m/*\n!sdd/evals/*/runs/m/respostas/\n"
                        "sdd/evals/*/runs/m/respostas/*/*\n!*-2.json"):
            self.escreve(".gitignore", "__pycache__/\nsdd/evals/*/runs/*\n" + excecao + "\n")
            rc, out = self.mede()
            self.assertEqual(rc, 64, out)
            self.assertIn("não está ignorada pelo git", out)
        self.assertEqual(self.srv.pedidos, [])
        self.escreve(".gitignore", "__pycache__/\nsdd/evals/*/runs/\n!*-2.json\n")
        self.assertEqual(self.mede()[0], 0)
        self.assertNotIn("runs", self.git(self.r, "status", "--porcelain", "-uall"))

    def test_at011_gasto_igual_ao_teto_cabe(self):
        self.precos("0", "1", "200000")
        self.serve(lambda c, n: resposta(texto(), "0.10"))
        rc, out = self.mede("--teto", "0.30")   # 0,10 + 0,20 = 0,30: em ponto flutuante passaria do teto
        self.assertEqual(rc, 4, out)
        self.assertEqual(len(self.srv.pedidos), 2, out)

    def test_at011_um_decimo_de_milesimo_acima_do_teto_para(self):
        self.precos("0", "1", "200100")
        self.serve(lambda c, n: resposta(texto(), "0.10"))
        self.assertEqual(self.mede("--teto", "0.30")[0], 4)
        self.assertEqual(len(self.srv.pedidos), 1)

    def test_at011_teto_invalido_nao_chama(self):
        self.serve(acerta)
        for teto in ("NaN", "-1", "abc", "Infinity", "", "1e30", "1e-60"):
            rc, out = self.mede("--teto=" + teto)
            self.assertEqual(rc, 64, out)
            self.assertIn("--teto inválido", out)
        self.assertEqual(self.srv.pedidos, [])

    def test_at011_custo_invalido_conta_pelo_maximo(self):
        self.precos("0", "1", "200000")
        custos = ["-5", "NaN", "0"]
        self.serve(lambda c, n: resposta(texto(), custos[min(n, 3) - 1]))
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertIn("custo: US$ 0.4000", out)

    def test_at011_soma_exata_e_custo_pequeno_nao_vira_zero(self):
        self.serve(lambda c, n: resposta(texto(), "0.00001" if n <= 3 else "0"))
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertIn("custo: menos de US$ 0.0001", out)
        gravados = [x["informado"] for x in self.livro() if x["evento"] == "fim"][:3]
        self.assertEqual([re.sub(r"^1E-5$|^0\.00001$", "ok", x) for x in gravados], ["ok"] * 3)

    def test_at011_soma_nao_arredonda(self):
        """Nas threads em que a conta acontece, dois valores aceitos somam exato: a precisão padrão (28 dígitos) cortaria o fim."""
        codigo = ("import sys, threading; sys.path.insert(0, sys.argv[1]); import prova_revisor as p; "
                  "f = lambda: print(p.decimal(sys.argv[2]) + p.decimal(sys.argv[3])); t = threading.Thread(target=f); t.start(); t.join()")
        fim = "." + "0" * 29 + "1"   # montado aqui: sequência longa de algarismos barra o publish-gate
        rc, out, err = self.roda([PYTHON, "-B", "-c", codigo, PROVA.parent, "999999", "0" + fim], self.r, self.env)
        self.assertEqual(out.strip(), "999999" + fim, err)

    def test_a_chave_nunca_aparece(self):
        self.serve(acerta)
        rc, out = self.mede()
        self.prova("corrigir", "--id", "m")
        self.assertNotIn(CHAVE, out)
        for p in self.pasta.rglob("*"):
            if p.is_file():
                self.assertNotIn(CHAVE.encode(), p.read_bytes(), p)


class ComRespostas(Base):
    def regra(self, corpo, n):
        """Um acerto, um duvidoso, um conhecido e um fora, conforme o caso e a passada."""
        p = corpo["messages"][0]["content"]
        if "b/src/x.py" in p:
            return resposta(texto(achado(1, "x.py", 2, "total negativo"), achado(2, "src/x.py", 90, "longe"), achado(3, "src/x.py", 40, "outro ponto"), achado(4, "src/outro.py", 2, "outro arquivo")))
        if "b/src/y.py" in p:
            return resposta(texto(achado(1, "src/y.py", None, "sem linha")))
        return resposta(texto(achado(1, "src/z.py", 1, "alarme falso")))

    def corrige(self):
        self.casos[0]["esperado"]["conhecidos"] = []
        self.escreve("src/x.py", X_RUIM + "\n" * 60)
        self.casos[0]["entrada"]["commit"] = self.commita()
        self.casos[0]["esperado"]["conhecidos"] = [{"titulo": "Outro defeito anotado", "arquivo": "src/x.py", "regioes": [[41, 41]]}]
        self.grava_casos()
        self.serve(self.regra)
        rc, out = self.prova("rodar", "--modelo", A, "--modelo", B, "--id", "m", "--ok-gasto")
        self.assertEqual(rc, 0, out)
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertEqual(rc, 0, out)
        return out


class Corrigir(ComRespostas):
    def test_at007_marcas_e_folha(self):
        out = self.corrige()
        chave = json.loads((self.runs / "m" / "chave.json").read_text(encoding="utf-8"))
        itens = list(chave["itens"].values())
        cand = [k for k in itens if k["motivo"] == "candidato"]
        am = [k for k in itens if k["motivo"] == "amostra"]
        # x.py: 6 passadas com 3 achados no arquivo do defeito (perto, longe e junto de um conhecido); y.py: 6 com 1 sem linha
        self.assertEqual((len(cand), len(am)), (24, 6), out)
        self.assertEqual(sorted(k["marca"] for k in cand), ["conhecido"] * 6 + ["duvidoso"] * 12 + ["provavel"] * 6)
        self.assertEqual({k["marca"] for k in am}, {"fora"})   # só o achado de outro arquivo fica para o programa decidir
        self.assertNotIn("limpo-1", {k["caso"] for k in itens})
        self.assertIn("30 para ler (24 no arquivo do defeito e 6 de amostra dos outros)", out)
        self.assertIn("o programa não dá ponto sozinho", out)
        folha = (self.runs / "m" / "folha.md").read_text(encoding="utf-8")
        self.assertEqual(folha.count("\nResposta:\n"), 30)   # a "Resposta: sim" que o modelo escreveu fica citada
        self.assertEqual(folha.count("\nMotivo:\n"), 30)
        self.assertEqual(folha.count("\nLeitor:\n"), 1)
        self.assertEqual(folha.count(TITULO), 1)
        for segredo in ("modelo", "passada", "plantado", "real-1", "provavel", "provável", "duvidoso", "amostra", "candidato", "conhecido\n"):
            self.assertNotIn(segredo, folha.split("## Grupo 1", 1)[1])

    def test_at007_achado_perto_do_defeito_tambem_e_lido(self):
        """O piloto mostrou: perto do defeito não é o defeito. Nenhum achado do arquivo fica fora da folha."""
        self.serve(acerta)
        self.assertEqual(self.prova("rodar", "--modelo", A, "--modelo", B, "--id", "m", "--ok-gasto")[0], 0)
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertIn("12 para ler (12 no arquivo do defeito e 0 de amostra dos outros)", out)

    def test_at007_nao_apaga_folha_respondida(self):
        self.corrige()
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("a folha já existe", out)


class Placar(ComRespostas):
    def test_at008_placar(self):
        self.corrige()
        certo = lambda k: "Sim" if k["marca"] == "provavel" or k["caso"] == "plantado-1" else "**não**"
        self.responde_folha(certo, leitor="Fulana de Tal")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        for m in (A, B):
            linha = next(l for l in out.splitlines() if l.startswith("| %s |" % m))
            self.assertRegex(linha, r"\| 1 de 1 \| 1 de 1 \| 2 de 2 \| 3 \| 3 \| 0 de 9 \| US\$ 0\.0900 \|$")
        self.assertIn("Leitura: Fulana de Tal, sem ver o modelo", out)
        self.assertIn("Dos 6 achados a até 10 linhas do defeito, a leitura confirmou 6", out)
        self.assertIn("concordam em 6 de 6 da amostra", out)
        self.assertIn("2 defeitos não separam dois modelos", out)
        self.assertNotIn("a regra de correção precisa mudar", out)
        self.assertNotIn("não sei", out)
        self.assertNotRegex(out.lower(), r"recomend|melhor|vencedor")

    def test_at008_perto_do_defeito_sem_sim_nao_vale_ponto(self):
        """Todo achado cai na região do defeito; a leitura nega todos: nenhum ponto, e o placar diz quantos confirmou."""
        self.serve(acerta)
        self.assertEqual(self.mede()[0], 0)
        self.prova("corrigir", "--id", "m")
        self.responde_folha(lambda k: "não")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("| 0 de 1 | 0 de 1 | 0 de 2 |", out)
        self.assertIn("Dos 6 achados a até 10 linhas do defeito, a leitura confirmou 0", out)

    def test_at008_nao_sei_nao_vale_ponto_e_aparece(self):
        self.serve(acerta)
        self.assertEqual(self.mede()[0], 0)
        self.prova("corrigir", "--id", "m")
        self.responde_folha(lambda k: "não sei" if k["caso"] == "real-1" else "sim")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("| 0 de 1 | 1 de 1 | 1 de 2 |", out)
        self.assertIn("3 itens ficaram em `não sei` e contam como não achado. Se valessem como sim, o total de 2 seria: %s 2." % A, out)

    def test_at008_achado_de_outro_arquivo_com_sim_pesa_na_concordancia(self):
        self.corrige()
        self.responde_folha(lambda k: "sim" if k["marca"] in ("provavel", "fora") else "não")
        rc, out = self.prova("placar", "--id", "m")
        self.assertIn("concordam em 0 de 6 da amostra", out)
        self.assertIn("a regra de correção precisa mudar", out)

    def test_at008_duvidoso_decide_quando_a_leitura_nega_o_de_perto(self):
        """1ª passada certa; 2ª com um achado perto que é outra coisa e um longe que é o defeito; 3ª sem nada: achado em 2 de 3."""
        def regra(corpo, n):
            if "b/src/x.py" not in corpo["messages"][0]["content"]:
                return resposta(texto())
            self.nx = getattr(self, "nx", -1) + 1
            return resposta(texto(*([achado(1, "src/x.py", 2, "certo")], [achado(1, "src/x.py", 1, "outra coisa"),
                                                                       achado(2, "src/x.py", 80, "certo")], [])[self.nx]))
        self.serve(regra)
        self.assertEqual(self.mede()[0], 0)
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertIn("3 para ler (3 no arquivo do defeito e 0 de amostra dos outros)", out)
        self.responde_folha(lambda k: "não" if (k["passada"], k["achado"]) == (2, 0) else "sim")
        self.assertIn("| 1 de 1 | 0 de 1 | 1 de 2 |", self.prova("placar", "--id", "m")[1])

    def test_at008_folha_incompleta_sai_parcial(self):
        self.corrige()
        chave = self.responde_folha(lambda k: "talvez" if k["motivo"] == "candidato" else "não sei")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 3, out)
        self.assertIn("Falta: 24 itens da folha sem resposta e 0 chamadas por fazer", out)
        self.assertIn("Placar PARCIAL", out)
        self.assertEqual(len(chave), 30)

    def test_at008_resposta_sem_motivo_nao_vale(self):
        self.serve(acerta)
        self.assertEqual(self.mede()[0], 0)
        self.prova("corrigir", "--id", "m")
        self.responde_folha(lambda k: "sim", motivo=lambda k: "" if k["caso"] == "real-1" else "é o defeito do quadro")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 3, out)
        self.assertIn("3 itens têm resposta e não têm motivo", out)
        self.assertIn("| 0 de 1 | 1 de 1 | 1 de 2 |", out)

    def test_at008_folha_sem_leitor_recusa(self):
        self.corrige()
        self.responde_folha(lambda k: "não", leitor="")
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("a folha não diz quem leu", out)
        self.assertFalse((self.runs / "m" / "placar.md").exists())

    def test_at008_resposta_que_chega_depois_da_folha_recusa(self):
        """A folha saiu com a medida pela metade: o que veio depois não foi lido, e o placar não pode dizer PRONTO."""
        self.serve(lambda c, n: (402, "{}") if n == 4 else self.regra(c, n))
        self.assertEqual(self.mede()[0], 4)
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertIn("Resposta que chegar depois invalida a folha", out)
        self.responde_folha(lambda k: "sim")
        self.assertEqual(self.prova("placar", "--id", "m")[0], 3)   # faltam chamadas: parcial
        self.serve(self.regra)
        self.assertEqual(self.mede()[0], 0)
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("chegaram 6 respostas depois da folha", out)

    def test_at008_folha_sem_um_item_recusa(self):
        self.corrige()
        arq = self.runs / "m" / "folha.md"
        arq.write_bytes(arq.read_text(encoding="utf-8").replace("### Item 3\n", "").encode("utf-8"))
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("a folha não tem os mesmos itens da chave", out)


if __name__ == "__main__":
    unittest.main()
