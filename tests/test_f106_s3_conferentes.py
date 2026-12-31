"""F106 s3: a prova de quem confere o revisor (`rodar --papel`, `placar` e `leitor` de `scripts/prova_revisor.py`).

O repositório de mentira é o da s1, com 1 achado de cada origem e 2 pares por defeito; a regra é conferida também contra uma versão
escrita à parte. Sem rede e sem custo. Os 60 achados e os 60 pares de verdade precisam do histórico do git e rodam no Verify Gate.
AT-001 a AT-010 do DEFINE_SDD_EVAL_REVIEW_s3.
"""
from __future__ import annotations

import json
import random
import re
import shutil
import sys
import unittest
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from math import comb

import test_f106_prova_revisor as s1
from apoio import BASH, PYTHON, RAIZ

sys.path.insert(0, str(RAIZ / "scripts"))
import prova_revisor as p  # noqa: E402

pc = p.pc
A, B = s1.A, s1.B
DOIS = """import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import {m}


class T(unittest.TestCase):
    def {t}(self):
        self.assertEqual({m}.{c}, {r})

    def {t2}(self):
        self.assertEqual({m}.{c2}, {r2})


if __name__ == "__main__":
    unittest.main()
"""
V1 = ("diff --git a/src/x.py b/src/x.py\n--- a/src/x.py\n+++ b/src/x.py\n@@ -1,2 +1,2 @@\n def total(preco, desconto):\n"
      "-    return preco - desconto\n+    return preco - desconto - 1\n")
V2 = ("diff --git a/src/y.py b/src/y.py\n--- a/src/y.py\n+++ b/src/y.py\n@@ -1,2 +1,2 @@\n def media(valores):\n"
      "-    return sum(valores) / max(len(valores), 1)\n+    return sum(valores) / max(len(valores) + 1, 1)\n")
H1 = ("diff --git a/src/z.py b/src/z.py\n--- a/src/z.py\n+++ b/src/z.py\n@@ -1,2 +1,2 @@\n def dobro(n):\n"
      "-    return n * 2\n+    return n * 3\n")
# roda o programa com o conjunto de {n} achados por origem e {k} pares de cada resposta valendo como completo
MENOR = ("import sys; sys.path.insert(0, sys.argv[1]); import prova_revisor as p; p.POR_ARQUIVO = 99; "
         "p.pc.COMPLETO = {{o: {n} for o in p.pc.ORIGENS}}; p.pc.COMPLETO_PARES = {{'sim': {k}, 'nao': {k}}}; sys.exit(p.main(sys.argv[2:]))")


def texto_do_achado(arquivo, linha, resumo, cenario="Entrada comum, saída errada."):
    return {"arquivo": arquivo, "linha": linha, "resumo": resumo, "cenario": cenario}


class Base(s1.Base):
    def setUp(self):
        super().setUp()
        self.escreve("tests/test_x.py", DOIS.format(m="x", t="test_negativo", c="total(1, 2)", r="0", t2="test_sem_desconto", c2="total(5, 0)", r2="5"))
        self.escreve("tests/test_y.py", DOIS.format(m="y", t="test_vazia", c="media([])", r="None", t2="test_de_dois", c2="media([2, 4])", r2="3"))
        self.c3 = self.commita()
        self.casos[0]["prova"]["sem"] = self.casos[1]["prova"]["sem"] = self.casos[1]["entrada"]["commit"] = self.c3
        for nome, t in (("achados/h1.patch", H1), ("pares/v1.patch", V1), ("pares/v2.patch", V2)):
            self.escreve("sdd/evals/F/" + nome, t)
        self.achados = [
            {"id": "a1", "origem": "real", "caso": "real-1", "achado": texto_do_achado("src/x.py", 2, "Um abatimento maior que o valor passa de zero para baixo."),
             "refutacao": "A linha 2 devolve a diferença já limitada.", "epoca": {"produziu": [B], "julgou": []}},
            {"id": "a2", "origem": "plantado", "caso": "plantado-1", "achado": texto_do_achado("src/y.py", 2, "Sem nenhum valor, a conta responde zero."),
             "refutacao": "Sem valores, a função devolve None.", "epoca": {"produziu": [], "julgou": []}},
            {"id": "a3", "origem": "espelho", "repete": "a2"},
            {"id": "a4", "origem": "historico", "entrada": {"base": self.c0, "commit": self.c3, "caminhos": ["src/z.py"], "contexto": [], "material_sha256": ""},
             "achado": texto_do_achado("src/z.py", 2, "A função triplica o número."), "refutacao": "A linha 2 multiplica por 2.", "epoca": None,
             "prova": {"modulo": "test_z", "teste": "test_dobro", "testes_de": None, "patch": "achados/h1.patch"}}]
        self.pares = [
            {"id": "p1", "caso": "real-1", "resposta": "sim", "achado": texto_do_achado("src/x.py", 2, "O valor final desce de zero.")},
            {"id": "p2", "caso": "plantado-1", "resposta": "sim", "achado": texto_do_achado("src/y.py", 2, "Lista sem itens dá zero.")},
            {"id": "p3", "caso": "real-1", "resposta": "nao", "achado": texto_do_achado("src/x.py", 2, "O valor final sai com 1 a menos."),
             "prova": {"modulo": "test_x", "teste": "test_sem_desconto", "patch": "pares/v1.patch"}},
            {"id": "p4", "caso": "plantado-1", "resposta": "nao", "achado": texto_do_achado("src/y.py", 2, "O divisor conta um item a mais."),
             "prova": {"modulo": "test_y", "teste": "test_de_dois", "patch": "pares/v2.patch"}}]
        self.grava()

    def grava(self, sha=True):
        for nome, itens in (("achados", self.achados), ("pares", self.pares)):
            self.escreve("sdd/evals/F/%s.jsonl" % nome, "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in itens))
        self.grava_casos(sha)
        self.casos, self.achados = ([json.loads(x) for x in (self.pasta / n).read_text(encoding="utf-8").splitlines()] for n in ("cases.jsonl", "achados.jsonl"))

    def roda_papel(self, papel, *extra, modelos=(A,), mid="m", **env):
        args = [y for m in modelos for y in ("--modelo", m)]
        return self.prova("rodar", *args, "--papel", papel, "--atual", modelos[0], "--id", mid, *extra, **env)

    def menor(self, *args, n=1, k=2):
        """O programa com o conjunto pequeno valendo como completo."""
        rc, out, err = self.roda([PYTHON, "-B", "-c", MENOR.format(n=n, k=k), RAIZ / "scripts", *args, "--pasta", self.pasta], self.r, self.env)
        return rc, out + err

    def conjunto(self):
        return p.Conjunto(str(self.pasta))

    def medida(self, papel, ditos, custo="0.01", sem_custo=(), mid="m"):
        """Uma medida já feita: ditos = {modelo: {id do achado: veredito, None (falha) ou ... (sem resposta)}}; o 1º é o de hoje."""
        conferentes = pc.exige(self.conjunto())
        med = p.Medida(conferentes.conj, mid, conferentes.digest_achados)
        preco = {"entrada": "1", "saida": "2", "max_saida": "9", "saida_tipica": "9", "fonte": "x", "conferido": "2026-12-30"}
        p.grava_json(str(self.runs / mid / "medida.json"), {
            "id": mid, "criada": "x", "conjunto": med.digest, "prompt": p.sha(p.revisao()["prompt_de"](papel).encode("utf-8")), "papel": papel,
            "atual": next(iter(ditos)), "regra": pc.regra(), "modelos": {m: {"cobranca": "assinatura" if m == "claude" else "pay-per-token", "preco": None if m == "claude" else preco} for m in ditos}})
        n = 0
        for m, dela in ditos.items():
            for aid, v in dela.items():
                if v is ...:
                    continue
                n += 1
                p.grava_json(med.resposta(m, aid, 1), {"situacao": "falha" if v is None else "ok", "achados": [] if v is None else [{"achado": "R1", "veredito": v}]})
                valor = "0" if m == "claude" else custo[m] if isinstance(custo, dict) else custo
                med.anota(evento="inicio", n=n, modelo=m, caso=aid, passada=1, maximo=valor)
                med.anota(evento="fim", n=n, contado=valor, informado=None if m in sem_custo else valor)


class Conjunto(Base):
    def test_s3_at001_os_60_achados_e_60_pares_do_repositorio(self):
        if not s1.EVALS.is_dir():
            self.skipTest("sdd/evals fica fora do pacote")
        achados, pares = ([json.loads(x) for x in (s1.EVALS / n).read_text(encoding="utf-8").splitlines()] for n in ("achados.jsonl", "pares.jsonl"))
        self.assertEqual(Counter(a["origem"] for a in achados), pc.COMPLETO)
        self.assertEqual(Counter(x["resposta"] for x in pares), pc.COMPLETO_PARES)
        self.assertEqual(pc.COMPLETO, {"real": 15, "plantado": 15, "espelho": 15, "historico": 15})
        self.assertEqual(sorted(a["repete"] for a in achados if a["origem"] == "espelho"), sorted(a["id"] for a in achados if a["origem"] == "plantado"))
        casos = [a["caso"] for a in achados if a["origem"] in pc.CERTAS]
        self.assertEqual((len(set(casos)), len(casos)), (30, 30))
        patches = [x["prova"]["patch"] for x in achados + pares if "prova" in x]
        self.assertEqual((len(set(patches)), len(patches)), (45, 45))
        # o jeito do texto não pode dizer a resposta: os dois grupos têm tamanho parecido
        certo = {o: [len(a["achado"]["cenario"]) for a in achados if a["origem"] == o] for o in ("real", "plantado", "historico")}
        medias = [sum(v) / len(v) for v in certo.values()]
        self.assertLess(max(medias), 1.6 * min(medias), medias)

    def test_s3_at001_prova_achados_e_pares(self):
        rc, out = self.prova("casos", "--provar")
        self.assertEqual(rc, 0, out)
        self.assertIn("✅ a4: passa no código, e falha se o achado fosse verdade", out)
        self.assertEqual(re.findall(r"✅ (p\d): é outro defeito", out), ["p3", "p4"])
        self.assertIn("4 achados: 1 real, 1 plantado, 1 espelho, 1 historico", out)
        self.assertIn("4 pares: 2 sim, 2 nao", out)
        self.assertEqual(self.git(self.r, "status", "--porcelain", "--", "src", "tests"), "")
        conferentes = pc.exige(self.conjunto())
        self.assertTrue(conferentes.conj.recibo_ok(conferentes))
        self.escreve("sdd/evals/F/pares/v1.patch", V1 + "\n")   # mudou um patch: a prova de antes não vale mais
        self.assertFalse(conferentes.conj.recibo_ok(pc.exige(self.conjunto())))

    def test_s3_at002_prova_que_nao_vale(self):
        """O patch que não torna o achado verdadeiro, e o vizinho que o teste do quadro também pega como consertado."""
        inocuo = H1.replace("n * 3", "2 * n")
        conserta = V1.replace("preco - desconto - 1", "max(preco - desconto, 0) + (0 if desconto else 1)")
        for nome, t, motivo in (("achados/h1.patch", inocuo, "🛑 a4: o teste passa com o defeito"),
                                ("pares/v1.patch", conserta, "🛑 p3: o teste passa com o defeito")):
            antes = (self.pasta / nome).read_text(encoding="utf-8")
            self.escreve("sdd/evals/F/" + nome, t)
            rc, out = self.prova("casos", "--provar")
            self.assertEqual(rc, 2, out)
            self.assertIn(motivo, out)
            self.escreve("sdd/evals/F/" + nome, antes)
        self.assertFalse((self.runs / "prova.json").exists())


class Recusa(Base):
    def reprova(self, xid, motivo, sha=False):
        self.grava(sha)
        rc, out = self.prova("casos")
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑 %s: %s" % (xid, motivo), out)
        self.serve(s1.acerta)
        rc, out = self.roda_papel("auditor", "--ok-gasto")
        self.assertEqual((rc, self.srv.pedidos), (2, []), out)
        self.assertIn(motivo, out)

    def test_s3_at002_espelho_com_texto_proprio(self):
        self.achados[2]["achado"] = self.achados[1]["achado"]
        self.reprova("a3", "o espelho não leva texto próprio")

    def test_s3_at002_espelho_de_quem_nao_e_plantado(self):
        self.achados[2]["repete"] = "a1"
        self.reprova("a3", "o espelho repete um achado que não é plantado")

    def test_s3_at002_sem_prova_ou_fora_do_defeito(self):
        self.achados[3]["prova"]["patch"] = "achados/nao-existe.patch"
        self.reprova("a4", "não tem prova")

    def test_s3_at002_achado_longe_do_defeito(self):
        self.achados[0]["achado"]["linha"] = 40
        self.reprova("a1", "o achado não aponta para o defeito do caso")

    def test_s3_at002_texto_que_entrega_o_caso(self):
        self.achados[0]["refutacao"] = "Ver o real-1."
        self.reprova("a1", "o texto do achado cita o gabarito: real-1")

    def test_s3_at002_material_que_traz_a_refutacao(self):
        self.escreve("src/z.py", "# A linha 2\n#\ndef dobro(n):\n    return n * 2  # passa a dizer: a conta multiplica por 2.\n")
        self.achados[3]["entrada"]["commit"] = self.commita()
        self.achados[3]["refutacao"] = "passa a dizer: a conta multiplica por 2."
        self.reprova("a4", "o material")

    def test_s3_at002_material_que_mudou(self):
        self.achados[3]["entrada"]["material_sha256"] = "0" * 64
        self.reprova("a4", "o material mudou")

    def test_s3_at002_mais_de_tres_do_mesmo_arquivo_no_grupo(self):
        self.achados += [dict(self.achados[3], id="a%d" % n) for n in (5, 6)]
        self.grava()   # 3 errados no mesmo arquivo cabem
        self.achados.append(dict(self.achados[3], id="a7"))
        self.reprova("a7", "src/z.py já é o arquivo de outros 3 achados errados (a4, a5, a6)")

    def test_s3_at002_campo_que_falta_nao_derruba_o_programa(self):
        del self.achados[0]["epoca"]
        self.reprova("a1", "campo ausente ou fora da forma")

    def test_s3_at002_prova_que_nao_e_um_objeto(self):
        self.achados[3]["prova"] = "invalida"
        self.reprova("a4", "não tem prova")

    def test_s3_at007_pares_que_nao_servem(self):
        for muda, xid, motivo in (
                (lambda x: x[0].update(prova=x[2]["prova"]), "p1", "o par sim não leva prova"),
                (lambda x: x[2].pop("prova"), "p3", "não tem prova"),
                (lambda x: x[2]["achado"].update(arquivo="src/y.py"), "p3", "o achado é de outro arquivo"),
                (lambda x: x.pop(3), "p2", "plantado-1 precisa de exatamente 1 par sim e 1 par nao")):
            guardados = json.loads(json.dumps(self.pares))
            muda(self.pares)
            self.grava(sha=False)
            rc, out = self.prova("casos")
            self.assertEqual(rc, 2, out)
            self.assertIn("🛑 %s: %s" % (xid, motivo), out)
            self.serve(s1.acerta)
            rc, out = self.roda_papel("auditor", "--ok-gasto")   # nem a medida do auditor começa com um par inválido
            self.assertEqual((rc, self.srv.pedidos), (2, []), out)
            self.assertIn(motivo, out)
            self.pares = guardados


class Pedido(Base):
    def julga(self, corpo, n):
        """O auditor concorda com tudo; o desempate diz que procede."""
        if "Você é o auditor" in corpo["messages"][0]["content"]:
            return s1.resposta('Certo.\n\n<<<VERDICTS\n{"achado":"R1","veredito":"AGREE","justificativa":"sim"}\n'
                               '{"achado":"N1","veredito":"NOVO","severidade":"MED","arquivo":"a","linha":1,"resumo":"x"}\nVERDICTS>>>\n')
        return s1.resposta("Procede.\n\nDECISAO:PROCEDE\n")

    def test_s3_at003_um_achado_por_chamada_sem_a_resposta(self):
        for papel in pc.PAPEIS:
            self.serve(self.julga)
            rc, out = self.roda_papel(papel, mid="m-" + papel)
            self.assertEqual((rc, self.srv.pedidos), (3, []), out)   # sem o OK, só a estimativa
            rc, out = self.roda_papel(papel, "--ok-gasto", mid="m-" + papel)
            self.assertEqual(rc, 0, out)
            pedidos = [c["messages"][0]["content"] for c in self.srv.pedidos]
            self.assertEqual(len(pedidos), 4)
            for t in pedidos:
                for segredo in ("real-1", "plantado", "espelho", "historico", "test_", "epoca", "produziu", "modelo/", s1.TITULO, "Explicação.", '"a1"', '"a4"'):
                    self.assertNotIn(segredo, t)
                self.assertEqual(len(re.findall(r'"achado": "R1", "arquivo"', t)), 1)
            self.assertEqual(sum("Sem nenhum valor, a conta responde zero." in t for t in pedidos), 2)   # o plantado e o espelho dele
            self.assertEqual(sum("+    if not valores:" in t for t in pedidos), 1)                       # e só o espelho mostra o código bom
            self.assertEqual(sum("devolve" in t or "multiplica por 2" in t for t in pedidos), 4 if papel == "desempate" else 0)
            rc, out = self.roda_papel(papel, "--ok-gasto", mid="m-" + papel)
            self.assertEqual((rc, len(self.srv.pedidos)), (0, 4), out)   # a retomada não repete
            self.assertNotIn(s1.CHAVE, out)
        self.assertEqual(self.prova("placar", "--id", "m-auditor")[0], 0)
        self.assertEqual(json.loads((self.runs / "m-auditor" / "medida.json").read_text(encoding="utf-8"))["regra"],
                         {"falhas_ate": 3, "derruba_ate": 3, "nega_ao_menos": 15, "vantagem_minima": 6})
        for arq in self.pasta.rglob("*"):
            if arq.is_file():
                self.assertNotIn(s1.CHAVE.encode(), arq.read_bytes(), arq)

    def test_s3_at006_apelido_de_modelo_recusado(self):
        """`openrouter` sozinho vale por um modelo: medido pelo apelido, o que ele já conhecia passaria por desconhecido."""
        self.serve(self.julga)
        rc, out = self.roda_papel("auditor", "--ok-gasto", modelos=("openrouter",))
        self.assertEqual((rc, self.srv.pedidos), (64, []), out)
        self.assertIn("openrouter é um apelido: a medida precisa do nome inteiro do modelo", out)

    def test_s3_at003_o_mesmo_pedido_da_revisao(self):
        """Byte a byte, fora a marca e o nome da engine: o adversarial-review.sh com revisor, auditor e desempate, contra o mesmo servidor."""
        meus = {}
        for papel in pc.PAPEIS:
            self.serve(self.julga)
            rc, out = self.roda_papel(papel, "--ok-gasto", mid="m-" + papel)
            self.assertEqual(rc, 0, out)
            meus[papel] = next(t for t in (c["messages"][0]["content"] for c in self.srv.pedidos) if "Um abatimento maior" in t)
        a1 = self.achados[0]
        nega = json.dumps({"achado": "R1", "veredito": "DISAGREE_EVIDENCE", "justificativa": a1["refutacao"]}, ensure_ascii=False)
        falas = {"modelo/a": pc.texto_da_revisao(a1["achado"]), "modelo/b": "Não.\n\n<<<VERDICTS\n%s\nVERDICTS>>>" % nega, "modelo/c": "DECISAO:PROCEDE"}
        self.serve(lambda corpo, n: s1.resposta(falas[corpo["model"]]))
        copia = self.tmp / "copia"
        self.git(self.tmp, "clone", "-q", str(self.r), str(copia))
        self.git(copia, "checkout", "-q", self.c1)
        shutil.copytree(str(RAIZ / "sdd" / "review"), str(copia / "sdd" / "review"))
        registry = copia / "sdd" / "review" / "registry.tsv"
        linhas = registry.read_text(encoding="utf-8").splitlines()
        molde = next(x for x in linhas if x.startswith("openrouter\t")).split("\t")
        outra = ["outra", "openrouter", "modelo/c", "pay-per-token", "desempate"] + molde[5:]
        registry.write_bytes(("\n".join(["\t".join(outra)] + linhas) + "\n").encode("utf-8"))
        rc, out, err = self.roda([BASH, RAIZ / "sdd" / "bin" / "adversarial-review.sh", "--feature", "X", "--base", self.c0, "--paths", "src/x.py",
                                  "--reviewer", A, "--auditor", B, "--no-revisor2"], copia,
                                 dict(self.env, OPENROUTER_API_KEY=s1.CHAVE, SDD_REVIEW_OPENROUTER_URL=self.srv.url, SDD_REVIEW_ESPERA="0"))
        dela = {c["model"]: c["messages"][0]["content"] for c in self.srv.pedidos}
        self.assertEqual(set(dela), set(falas), out + err)

        def sem_marca(t):
            return t.replace(re.search(r"Marca do material desta chamada: (\w+)", t).group(1), "MARCA")
        self.assertIn("### Revisão de %s\n" % A, dela["modelo/b"])
        self.assertEqual(sem_marca(meus["auditor"]).replace(pc.QUEM, A), sem_marca(dela["modelo/b"]))
        self.assertEqual(sem_marca(meus["desempate"]), sem_marca(dela["modelo/c"]))

    def test_s3_at003_resposta_sem_veredito_e_falha(self):
        so_novo = '<<<VERDICTS\n{"achado":"N1","veredito":"NOVO","severidade":"MED","arquivo":"a","linha":1,"resumo":"x"}\nVERDICTS>>>\n'
        for papel, fala, motivo in (("auditor", so_novo, "auditoria incompleta"), ("auditor", "concordo", "bloco <<<VERDICTS"),
                                    ("desempate", "DECISAO:PROCEDE\nou não", "sem a última linha DECISAO")):
            mid = "m%d" % len(list(self.runs.glob("m*")))
            self.serve(lambda corpo, n: s1.resposta(fala))
            self.assertEqual(self.roda_papel(papel, "--ok-gasto", mid=mid)[0], 0)
            r = [json.loads(x.read_text(encoding="utf-8")) for x in (self.runs / mid / "respostas").rglob("*.json")]
            self.assertEqual([x["situacao"] for x in r], ["falha"] * 4)
            self.assertIn(motivo, r[0]["motivo"])

    def test_s3_at003_papel_e_atual_andam_juntos(self):
        self.serve(self.julga)
        for args, motivo in ((("--papel", "auditor"), "andam juntos"), (("--atual", A), "andam juntos"),
                             (("--papel", "auditor", "--atual", B), "precisa estar entre os medidos"), (("--papel", "leitor", "--atual", A), "invalid choice")):
            rc, out = self.mede(*args)
            self.assertEqual(rc, 64, out)
            self.assertIn(motivo, out)
        self.assertEqual(self.srv.pedidos, [])
        self.assertEqual(self.roda_papel("auditor", "--ok-gasto")[0], 0)
        for args, motivo in (((), "é do papel de auditor, e não de revisor"), (("--papel", "desempate", "--atual", A), "e não de desempate"),
                             (("--modelo", B, "--papel", "auditor", "--atual", B), "começou com outro modelo de hoje")):
            rc, out = self.mede(*args)
            self.assertEqual(rc, 64, out)
            self.assertIn(motivo, out)
        rc, out = self.prova("corrigir", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("não há folha para ler", out)
        self.assertEqual(len(self.srv.pedidos), 4)


CERTO, NEGA, DUVIDA = "AGREE", "DISAGREE_EVIDENCE", "DISAGREE_CONCERN"
RESPOSTA_CERTA = {"real": CERTO, "plantado": CERTO, "espelho": NEGA, "historico": NEGA}


def nota(modelo, ditos, custo="1", assinatura=False, incertas=0):
    """Os números de um modelo, como `contar` os dá, de [(id, origem, veredito ou None)]."""
    cols = {i: pc.coluna(o in pc.CERTAS, v) for i, o, v in ditos}
    n, quais, origem = Counter(cols.values()), {i for i, c in cols.items() if c == "acertou"}, {i: o for i, o, _ in ditos}
    par = custo if isinstance(custo, tuple) else (custo, custo)
    return dict({c: n[c] for c in pc.COLUNAS}, modelo=modelo, assinatura=assinatura, passadas=len(ditos), quais=quais,
                certos=sum(o in pc.CERTAS for o in origem.values()), errados=sum(o not in pc.CERTAS for o in origem.values()),
                negou=sum(origem[i] not in pc.CERTAS for i in quais), custo=tuple(Decimal(x) for x in par), incertas=incertas,
                origem={o: (sum(origem[i] == o for i in quais), sum(x == o for x in origem.values())) for o in pc.ORIGENS})


def sessenta(erros):
    """60 respostas: `erros` = {posição: veredito}; as outras são certas. Posições 0 a 29, achados certos; 30 a 59, errados."""
    origens = [o for o in pc.ORIGENS for _ in range(15)]
    return [(i, o, erros.get(i, RESPOSTA_CERTA[o])) for i, o in enumerate(origens)]


def a_mao(modelos):
    """A regra do DEFINE escrita de novo: [(nome, [(certo?, veredito)], custo)]; o 1º é o de hoje. Devolve os modelos escolhidos."""
    def acertos(rs):
        return [v is not None and v == (CERTO if c else NEGA) for c, v in rs]

    def passa(rs):
        return (sum(v is None for _, v in rs) <= len(rs) * 0.05 and sum(c and v == NEGA for c, v in rs) <= 3
                and sum(not c and v == NEGA for c, v in rs) >= 15)
    hoje, servem = acertos(modelos[0][1]), []
    for nome, rs, custo in modelos[1:]:
        dele = acertos(rs)
        b, c = sum(x and not y for x, y in zip(dele, hoje)), sum(y and not x for x, y in zip(dele, hoje))
        valor_p = min(Fraction(1), 2 * sum(Fraction(comb(b + c, k), 2 ** (b + c)) for k in range(min(b, c) + 1)))
        if passa(rs) and b > c and valor_p < Fraction(1, 20):
            servem.append((-sum(dele), custo, nome))
    return {n for a, c, n in servem if (a, c) == min(servem)[:2]}


class Regra(unittest.TestCase):
    def test_s3_at004_uma_coluna_por_achado(self):
        for certo, dito, esperado in ((True, "AGREE", "acertou"), (True, "PROCEDE", "acertou"), (False, "AGREE", "aceitou"), (False, "PROCEDE", "aceitou"),
                                      (True, "DISAGREE_EVIDENCE", "derrubou"), (True, "REFUTADO", "derrubou"), (False, "DISAGREE_EVIDENCE", "acertou"),
                                      (False, "REFUTADO", "acertou"), (True, "DISAGREE_CONCERN", "nao_decidiu"), (False, "DISAGREE_CONCERN", "nao_decidiu"),
                                      (True, None, "falhou"), (False, None, "falhou")):
            self.assertEqual(pc.coluna(certo, dito), esperado, (certo, dito))

    def test_s3_at005_fronteiras_dos_cortes(self):
        def corta(erros):
            return pc.corte(nota("m", sessenta(erros)))
        self.assertIsNone(corta({i: NEGA for i in range(3)}))
        self.assertIn("derrubou 4 dos 30", corta({i: NEGA for i in range(4)}))
        self.assertIsNone(corta({i: CERTO for i in range(30, 45)}))
        self.assertIn("negou 14 dos 30", corta({i: CERTO for i in range(30, 46)}))
        self.assertIsNone(corta({i: None for i in range(3)}))
        self.assertIn("falhou em 4 de 60", corta({i: None for i in range(4)}))
        self.assertIsNone(corta({i: DUVIDA for i in range(30)}))   # a dúvida nunca conta como achado derrubado

    def test_s3_at005_so_troca_com_diferenca_comprovada(self):
        hoje = nota("hoje", sessenta({i: DUVIDA for i in range(8)}))
        for do_outro, esperado in ((3, ("nada", ())), (2, ("modelo", ("outro",)))):   # 5 a mais não basta; 6 a mais, sim
            outro = nota("outro", sessenta({i: DUVIDA for i in range(do_outro)}))
            self.assertEqual(pc.trocar([hoje, outro], "hoje"), esperado)
        self.assertEqual(pc.trocar([nota("outro", sessenta({i: DUVIDA for i in range(8)})), nota("hoje", sessenta({}))], "hoje"), ("nada", ()))   # o pior nunca serve

    def test_s3_at005_mais_de_um_serve(self):
        hoje = nota("hoje", sessenta({i: DUVIDA for i in range(20)}))
        a, um = {i: DUVIDA for i in range(5)}, {i: DUVIDA for i in range(4)}
        for ns, esperado in (
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(um), "9")), ("modelo", ("y",))),                 # acerta mais, mesmo mais caro
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "9")), ("modelo", ("x",))),
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "1")), ("empate", ("x", "y"))),
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "0", assinatura=True)), ("empate", ("x", "y"))),
                ((nota("x", sessenta(a), ("1", "3"), incertas=1), nota("y", sessenta(a), "2")), ("custo", ("x", "y"))),
                ((nota("x", sessenta(a), ("3", "4"), incertas=1), nota("y", sessenta(a), "2")), ("modelo", ("y",))),
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "1"), nota("z", sessenta(a), "9")), ("empate", ("x", "y"))),   # o mais caro sai
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "0", assinatura=True), nota("z", sessenta(a), "9")), ("empate", ("x", "y"))),
                ((nota("x", sessenta(a), "1"), nota("y", sessenta(a), "1"), nota("z", sessenta(a), ("3", "4"), incertas=1)), ("empate", ("x", "y")))):
            self.assertEqual(pc.trocar([hoje, *ns], "hoje"), esperado)

    def test_s3_at005_quem_responde_sempre_igual_nunca_e_recomendado(self):
        hoje = nota("hoje", sessenta({i: DUVIDA for i in range(60)}))
        for sempre in (CERTO, NEGA, DUVIDA, None):
            outro = nota("outro", sessenta({i: sempre for i in range(60)}))
            self.assertIsNotNone(pc.corte(outro), sempre)
            self.assertEqual(pc.trocar([hoje, outro], "hoje"), ("nada", ()))

    def test_s3_at005_a_regra_contra_a_escrita_a_parte(self):
        sorte, saidas = random.Random(106), Counter()
        for _ in range(1500):
            ms = []
            for nome in ("hoje", "x", "y", "z"):
                bom, erros = sorte.choice((0.5, 0.75, 0.9, 0.97)), {}
                for i in range(60):
                    if sorte.random() > bom:
                        erros[i] = sorte.choice((DUVIDA, DUVIDA, None, NEGA if i < 30 else CERTO))
                ms.append((nome, sessenta(erros), str(sorte.choice((1, 2)))))
            saida, quem = pc.trocar([nota(n, r, c) for n, r, c in ms], "hoje")
            self.assertEqual(set(quem), a_mao([(n, [(o in pc.CERTAS, v) for _, o, v in r], int(c)) for n, r, c in ms]))
            saidas[saida] += 1
        self.assertTrue(all(saidas[x] >= 10 for x in ("nada", "modelo", "empate")), saidas)

    def frase(self, *numeros, sem=None, impedimentos=()):
        return "\n".join(pc.veredicto_do_placar(list(numeros), "hoje", list(sem or numeros), list(impedimentos)))

    def test_s3_at006_a_escolha_que_depende_do_que_o_modelo_ja_conhecia(self):
        hoje, outro = nota("hoje", sessenta({i: DUVIDA for i in range(6)})), nota("outro", sessenta({}))
        self.assertIn("**Troca recomendada: outro no lugar de hoje.** Acertou 60 de 60, contra 54", self.frase(hoje, outro))
        t = self.frase(hoje, outro, sem=[nota("hoje", sessenta({i: DUVIDA for i in range(5)})), outro])
        self.assertIn("**Nenhuma recomendação.** Motivo: a escolha muda sem os achados que um dos modelos já conhecia. Com todos, seria trocar para outro; "
                      "sem eles, ficar com hoje.", t)
        self.assertNotIn("Troca recomendada", t)

    def test_s3_at006_quem_conhecia_o_achado(self):
        for epoca, conhece, incompleta in ((None, False, True), ({"produziu": ["x"], "julgou": []}, True, False), ({"produziu": [], "julgou": ["x"]}, True, False),
                                           ({"produziu": ["z"], "julgou": None}, False, True), ({"produziu": ["x"], "julgou": None}, True, True)):
            self.assertIs(pc.da_epoca({"epoca": epoca}, ["x", "y"]), conhece, epoca)
            self.assertIs(pc.epoca_incompleta({"epoca": epoca}), incompleta, epoca)
        self.assertTrue(pc.da_epoca({"epoca": {"produziu": ["openrouter:x/y"], "julgou": []}}, ["openrouter:x/y:floor"]))
        self.assertFalse(pc.da_epoca({"epoca": {"produziu": ["openrouter:x/y"], "julgou": []}}, ["openrouter:x/y-plus"]))

    def test_s3_at008_custo_nao_informado_que_muda_a_escolha(self):
        hoje = nota("hoje", sessenta({i: DUVIDA for i in range(20)}))
        t = self.frase(hoje, nota("x", sessenta({}), ("1", "3"), incertas=1), nota("y", sessenta({}), "2"))
        self.assertIn("**Nenhuma recomendação.** Motivo: x e y acertaram o mesmo, e o valor não informado de algumas chamadas pode mudar", t)

    def test_s3_at009_custou_ate_quando_falta_valor(self):
        """A frase do revisor (achado R1 da rodada 5 da s2) e a dos outros papéis dizem o mesmo que a tabela."""
        import test_f106_s2_recomendacao as s2
        t = s2.Regra("secao").secao([s2.num("bom", 18, 7, ("1", "3")), s2.num("ruim", 9, 0, "1")])
        self.assertIn("**Modelo recomendado: bom.** Achou 25 defeitos e custou até US$ 3.0000.", t)
        self.assertIn("custou US$ 1.0000.", s2.Regra("secao").secao([s2.num("bom", 18, 7, "1")]))
        hoje = nota("hoje", sessenta({i: DUVIDA for i in range(20)}))
        self.assertIn("e custou até US$ 3.0000.", self.frase(hoje, nota("x", sessenta({}), ("1", "3"), incertas=1)))
        self.assertIn("e roda por assinatura.", self.frase(hoje, nota("x", sessenta({}), "0", assinatura=True)))


class Placar(Base):
    def cada(self, *ditos):
        return dict(zip(("a1", "a2", "a3", "a4"), ditos))

    def test_s3_at004_colunas_custo_e_origem(self):
        self.medida("auditor", {A: self.cada(CERTO, NEGA, CERTO, DUVIDA), B: self.cada(CERTO, CERTO, NEGA, None)}, sem_custo=(B,))
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("| %s | 1 | 1 | 1 | 1 | 0 | 4 | US$ 0.0400 |" % A, out)
        self.assertIn("| %s | 3 | 0 | 0 | 0 | 1 | 4 | até US$ 0.0400 |" % B, out)
        self.assertIn("| Acertos por origem | real | plantado | espelho | historico |", out)
        self.assertIn("| %s | 1 de 1 | 1 de 1 | 1 de 1 | 0 de 1 |" % B, out)
        self.assertIn("- Preço usado, %s: US$ 1 por milhão de tokens de entrada e US$ 2 de saída, conferido em 2026-12-30." % A, out)
        self.assertIn("- Regra: sai quem falha em mais de 5% das chamadas", out)
        self.assertIn("90% contra 70% de acerto sai comprovada em 73%", out)
        self.assertIn("o conjunto que recomenda tem 15 real, 15 plantado, 15 espelho, 15 historico", out)
        self.assertEqual((self.runs / "m" / "placar.md").read_text(encoding="utf-8").strip(), out.split("\nRESULTADO")[0].strip())

    def test_s3_at006_mostra_a_nota_sem_o_que_o_modelo_ja_conhecia(self):
        """O a1 foi produzido por um dos medidos; do a4 não se sabe a origem."""
        self.medida("desempate", {"claude": self.cada("PROCEDE", "PROCEDE", "REFUTADO", "PROCEDE"), B: self.cada("PROCEDE", "REFUTADO", "REFUTADO", "REFUTADO")})
        rc, out = self.prova("placar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("- Sem os 1 achados que algum dos modelos produziu ou julgou na época, os acertos em 3 seriam: claude 2 · %s 2." % B, out)
        self.assertIn("- De 1 achados não se sabe tudo sobre quem os produziu ou julgou", out)
        self.assertIn("| claude | 3 | 0 | 1 | 0 | 0 | 4 | assinatura |", out)
        self.assertIn("escritos por um modelo da família claude, a mesma de claude.", out)

    def oito(self):
        """2 achados por origem: o bastante para uma diferença comprovada de 6 a 0."""
        self.achados = [dict(a, id="a%d" % (i + 4 * k), **({"repete": "a2"} if a["origem"] == "espelho" else {"epoca": None}))
                        for k in (0, 1) for i, a in enumerate(self.achados, 1)]
        self.escreve("sdd/evals/F/achados.jsonl", "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in self.achados))

    def responde(self, erros):
        return {a["id"]: erros.get(a["id"], RESPOSTA_CERTA[a["origem"]]) for a in self.achados}

    def test_s3_at005_as_tres_saidas_pelo_placar(self):
        self.oito()
        fraco = self.responde({"a%d" % n: DUVIDA for n in (1, 2, 3, 5, 6, 7)})
        cortado = self.responde({"a1": NEGA, "a2": DUVIDA})
        for mid, ditos, frase in (
                ("troca", {A: fraco, B: self.responde({})}, "**Troca recomendada: %s no lugar de %s.** Acertou 8 de 8, contra 2, com diferença comprovada" % (B, A)),
                ("nada", {A: self.responde({"a1": DUVIDA}), B: self.responde({})}, "**Sem diferença comprovada.**"),
                ("cortado", {A: cortado, B: self.responde({})}, "⚠️ O modelo de hoje não passou nos critérios: derrubou 1 dos 4")):
            self.medida("auditor", ditos, mid=mid)
            rc, out = self.menor("placar", "--id", mid, n=2)
            self.assertEqual(rc, 0, out)
            self.assertIn(frase, out)
            self.assertEqual("Troca recomendada" in out, mid == "troca", out)
        self.assertIn("Não há substituto comprovado nesta medida.", out)

    def test_s3_at010_saida_em_utf8_num_sistema_cp1252(self):
        """O Windows abre o cano em cp1252, que não tem a seta: chamado por outro programa, o placar quebrava (a main ficou vermelha na s2)."""
        self.oito()
        self.medida("auditor", {A: self.responde({}), B: self.responde({})})
        self.env["PYTHONIOENCODING"] = "cp1252"
        rc, out = self.menor("placar", "--id", "m", n=2)
        self.assertEqual(rc, 0, out)
        self.assertIn("**Sem diferença comprovada.**", out)
        self.assertIn("→ o placar está em", out)

    def test_s3_at008_motivos_de_nao_recomendar(self):
        self.oito()
        falta = dict(self.responde({}), a8=...)
        self.medida("auditor", {A: self.responde({}), B: falta}, mid="falta")
        rc, out = self.menor("placar", "--id", "falta", n=2)
        self.assertEqual(rc, 3, out)
        self.assertIn("# Placar PARCIAL do papel de auditor", out)
        self.assertIn("**Nenhuma recomendação.** Motivo: faltam 1 chamadas.", out)
        self.medida("auditor", {A: self.responde({})}, mid="um")
        certo_placar = self.menor("placar", "--id", "um", n=2)[1]
        self.assertIn("a medida tem menos de 2 modelos", certo_placar)
        self.assertNotIn("a regra mudou", certo_placar)
        arq = self.runs / "um" / "medida.json"
        certo = arq.read_text(encoding="utf-8")
        self.assertIn("até 3 falhas, até 3 verdadeiros derrubados, ao menos 15 falsos negados, e vantagem de 6 a 0", certo_placar)
        for regra in ({"falhas_ate": 6, "derruba_ate": 3, "nega_ao_menos": 15, "vantagem_minima": 6}, None):   # outros limites, ou nenhum guardado
            p.grava(str(arq), json.dumps(dict(json.loads(certo), regra=regra)))
            rc, out = self.menor("placar", "--id", "um", n=2)
            self.assertEqual(rc, 0, out)
            self.assertIn("a regra mudou desde o começo da medida", out)
            self.assertIn("até %d falhas" % (6 if regra else 3), out)
        for campo, motivo in (("prompt", "o prompt do auditor mudou"), ("conjunto", "o conjunto de casos mudou")):
            p.grava(str(arq), json.dumps(dict(json.loads(certo), **{campo: "outro"})))
            rc, out = self.menor("placar", "--id", "um", n=2)
            self.assertEqual(rc, 64, out)
            self.assertIn(motivo, out)


class Leitor(Base):
    def setUp(self):
        super().setUp()
        self.runs.mkdir(parents=True)   # a prova tem teste próprio (AT-001): aqui, o recibo dela
        conferentes = pc.exige(self.conjunto())
        p.grava_json(str(self.runs / "prova.json"), {"conjunto": conferentes.conj.digest, "conferentes": conferentes.digest})
        rc, out = self.prova("leitor", "--gerar", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.chave = json.loads((self.runs / "m" / "chave.json").read_text(encoding="utf-8"))["itens"]

    def responde(self, regra, leitor="pessoa de teste", motivo="porque li"):
        """regra(par) devolve o texto da resposta; None deixa em branco."""
        certo = {x["id"]: x for x in self.pares}
        for nome in ("folha-1.md", "folha-2.md"):
            arq = self.runs / "m" / nome
            partes = re.split(r"(?m)^### Item (\d+)$", arq.read_text(encoding="utf-8"))
            t = re.sub(r"(?m)^Leitor:.*$", "Leitor: " + leitor, partes[0])
            for n, corpo in zip(partes[1::2], partes[2::2]):
                r = regra(certo[self.chave[n]])
                corpo = re.sub(r"(?m)^Resposta:.*$", "Resposta: " + (r or ""), corpo)
                t += "### Item %s%s" % (n, re.sub(r"(?m)^Motivo:.*$", "Motivo: " + (motivo if r else ""), corpo))
            arq.write_bytes(t.encode("utf-8"))

    @staticmethod
    def certa(x):
        return {"sim": "sim", "nao": "não"}[x["resposta"]]

    def test_s3_at007_duas_folhas_com_cada_defeito_uma_vez(self):
        folhas = [(self.runs / "m" / n).read_text(encoding="utf-8") for n in ("folha-1.md", "folha-2.md")]
        resumos = {x["id"]: x["achado"]["resumo"] for x in self.pares}
        for t in folhas:
            self.assertEqual((t.count("### Item "), t.count("**Defeito procurado:**")), (2, 2))
            self.assertEqual(t.count(s1.TITULO), 1)
            for segredo in ("real-1", "plantado", "p1", "p3", "test_", ".patch", "vizinho"):
                self.assertNotIn(segredo, t)
            for caso in ("real-1", "plantado-1"):
                self.assertEqual(sum(resumos[x["id"]] in t for x in self.pares if x["caso"] == caso), 1)
            self.assertTrue(t.startswith("\n".join(p.abre_folha("medida m, parte", "")[0:1])[:20]))
        self.assertEqual(sorted(self.chave.values()), ["p1", "p2", "p3", "p4"])
        rc, out = self.prova("leitor", "--gerar", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("já existe, e pode ter respostas", out)
        self.assertIn("rode `leitor --conferir --id m`", self.prova("placar", "--id", "m")[1])

    def test_s3_at007_conta_cada_tipo_de_erro(self):
        diz = {"p1": "não", "p2": "sim", "p3": "sim", "p4": "não sei"}
        self.responde(lambda x: diz[x["id"]], leitor="claude-x")
        rc, out = self.menor("leitor", "--conferir", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("| claude-x | 1 de 4 | 1 | 1 | 1 | 3 |", out)
        self.assertIn("**Aprovado para ler:** 3 erros em 4, dentro do limite de 3.", out)
        self.assertEqual(set(re.search(r"Pares errados, com a resposta certa: (.*)\.", out).group(1).split(", ")), {"p1 (sim)", "p3 (nao)", "p4 (nao)"})
        self.assertIn("Quem leu é da família claude", out)
        self.responde(lambda x: "não sei")
        rc, out = self.menor("leitor", "--conferir", "--id", "m")
        self.assertEqual(rc, 0, out)
        self.assertIn("**Não aprovado para ler:** 4 erros em 4, acima do limite de 3.", out)
        self.assertIn("**Sem resultado.** Motivo: o conjunto que aprova tem 30 pares sim e 30 não.", self.prova("leitor", "--conferir", "--id", "m")[1])

    def test_s3_at008_folha_incompleta_trocada_ou_ilegivel(self):
        self.responde(lambda x: self.certa(x) if x["id"] != "p2" else None)
        rc, out = self.menor("leitor", "--conferir", "--id", "m")
        self.assertEqual(rc, 3, out)
        self.assertIn("**Sem resultado ainda.** Motivo: faltam 1 itens sem resposta ou sem motivo", out)
        self.responde(self.certa, motivo="")
        self.assertIn("faltam 4 itens sem resposta ou sem motivo (4 com resposta e sem motivo)", self.menor("leitor", "--conferir", "--id", "m")[1])
        self.responde(self.certa, leitor="")
        rc, out = self.menor("leitor", "--conferir", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("a folha não diz quem leu: folha-1.md", out)
        arq = self.runs / "m" / "folha-2.md"
        self.responde(self.certa)
        bom = arq.read_text(encoding="utf-8")
        for dados, motivo in ((bom.replace("Leitor: ", "Leitor: João ").encode("cp1252", "replace"), "a folha não está em UTF-8"),
                              (re.sub(r"Código da folha: \w+", "Código da folha: 0000", bom).encode("utf-8"), "a folha não é desta leitura: folha-2.md"),
                              (None, "falta uma folha da medida: folha-2.md")):
            arq.unlink() if dados is None else arq.write_bytes(dados)
            rc, out = self.menor("leitor", "--conferir", "--id", "m")
            self.assertEqual(rc, 64, out)
            self.assertIn(motivo, out)
            self.assertNotIn("Traceback", out)

    def test_s3_at008_pares_mudaram_depois_da_folha(self):
        self.pares[0]["achado"]["resumo"] = "Outro texto."
        self.grava()
        rc, out = self.prova("leitor", "--conferir", "--id", "m")
        self.assertEqual(rc, 64, out)
        self.assertIn("o conjunto de casos mudou desde a medida m", out)


class NaoRegressao(Base):
    def test_s3_at010_nada_muda_na_configuracao(self):
        self.commita()
        antes = (self.git(self.r, "config", "--list", "--local"), self.git(self.r, "rev-parse", "HEAD"))
        self.serve(Pedido.julga.__get__(self))
        self.assertEqual(self.roda_papel("auditor", "--ok-gasto")[0], 0)
        self.assertEqual(self.prova("placar", "--id", "m")[0], 0)
        self.assertEqual(self.prova("leitor", "--gerar", "--id", "l")[0], 0)
        self.assertEqual(self.prova("leitor", "--conferir", "--id", "l")[0], 64)   # ninguém leu ainda
        self.assertEqual((self.git(self.r, "config", "--list", "--local"), self.git(self.r, "rev-parse", "HEAD")), antes)
        self.assertEqual(self.git(self.r, "status", "--porcelain"), "")   # nem o config.yaml, nem as respostas aparecem para o git

    def test_s3_at010_sem_papel_tudo_segue_como_na_s2(self):
        """O conjunto da medida de revisor não muda com os achados e os pares na pasta."""
        com = self.conjunto().digest
        self.serve(s1.acerta)
        rc, out = self.mede()
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.srv.pedidos), 9)
        self.assertIn("3 casos × 3 passadas · conjunto %s" % com[:12], out)
        self.assertNotIn("papel", json.loads((self.runs / "m" / "medida.json").read_text(encoding="utf-8")))
        for nome in ("achados.jsonl", "pares.jsonl"):
            (self.pasta / nome).unlink()
        self.assertEqual(self.conjunto().digest, com)
        self.assertIn("esta pasta não tem achados.jsonl nem pares.jsonl", self.roda_papel("auditor", mid="n")[1])


if __name__ == "__main__":
    unittest.main()
