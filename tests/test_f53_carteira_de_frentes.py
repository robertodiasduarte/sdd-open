"""F53, fatia 1: a conta da frente (carteira de frentes).

sdd/bin/carteira.sh (conta, conferir, lista), o --conta e o verbo conta do roadmap-gravar.sh, a máscara de reais do
roadmap.sh quadro --json e o texto da sdd-roadmap 1.5.0. A fórmula tem uma fonte só: tests/fixtures/carteira/casos.json.
Cada AT do DEFINE_CARTEIRA_DE_FRENTES tem um método test_at0NN_*; os do gravador rodam sobre um bare local (sem rede),
com a base da F33S2.
"""
from __future__ import annotations

import json
import math
import re
import unittest
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox
import test_f33s2_roadmap_ligacao
from test_f33s3_roadmap_quadro import FRENTE

CARTEIRA = str(RAIZ / "sdd" / "bin" / "carteira.sh")
CASOS = RAIZ / "tests" / "fixtures" / "carteira" / "casos.json"
SKILL = RAIZ / ".agents" / "skills" / "sdd-roadmap" / "SKILL.md"
COMO_FALAR = RAIZ / ".agents" / "skills" / "sdd-roadmap" / "references" / "como-falar.md"
RS_NUM = re.compile(r"R\$\s*\d")
ORDEM = ("formula", "data", "tipo", "obrigatoria", "descricao", "quem_faz", "vezes_mes", "minutos_vez", "reais_vez",
         "multa_valor", "multa_vezes_ano", "valor_hora", "manter_reais", "manter_horas", "esforco",
         "implantacao_horas", "veredito", "escolha", "motivo")


def casos() -> list:
    return json.loads(CASOS.read_text(encoding="utf-8"))["casos"]


def caso(nome: str) -> dict:
    for c in casos():
        if c["nome"].startswith(nome):
            return c
    raise KeyError(nome)


def texto_conta(campos: dict, titulo: str = "# Conta da frente {{CODIGO}}") -> str:
    linhas = [titulo, ""]
    for k in ORDEM:
        if k in campos:
            linhas.append("- %s: %s" % (k, campos[k]))
    for k in campos:
        if k not in ORDEM:
            linhas.append("- %s: %s" % (k, campos[k]))
    return "\n".join(linhas) + "\n"


class BaseConta(Sandbox):
    def arquivo(self, campos: dict, nome: str = "conta.md") -> Path:
        return self.escreve(self.tmp, nome, texto_conta(campos))

    def carteira(self, *args: str, cwd: Path | None = None) -> tuple[int, str, str]:
        return self.roda([BASH, CARTEIRA, *args], cwd or self.tmp)

    def conta_json(self, campos: dict) -> tuple[int, dict | None, str]:
        rc, out, err = self.carteira("conta", "--de", str(self.arquivo(campos)), "--json")
        return rc, (json.loads(out) if rc == 0 else None), out + err

    def conta_texto(self, campos: dict) -> tuple[int, str]:
        rc, out, err = self.carteira("conta", "--de", str(self.arquivo(campos)))
        return rc, out + err

    def completa(self, entrada: dict, **extra: str) -> dict:
        """A conta pronta para gravar: o veredito calculado pelo script, a escolha e a data."""
        rc, doc, saida = self.conta_json(entrada)
        self.assertEqual(rc, 0, saida)
        campos = dict({"formula": "1", "data": "2026-12-11"}, **entrada)
        campos["veredito"] = doc["veredito"]
        campos["escolha"] = doc["veredito"]
        campos.update(extra)
        return campos


# ======================================================================================================================
class AT009_Casos(BaseConta):
    """AT-009, AT-002, AT-003, AT-004 e AT-012: o script contra cada caso do arquivo de casos."""

    def test_at009_cada_caso_do_arquivo(self):
        lista = casos()
        self.assertGreaterEqual(len(lista), 18)
        for c in lista:
            with self.subTest(caso=c["nome"]):
                rc, doc, saida = self.conta_json(c["entrada"])
                if "recusa" in c:
                    self.assertEqual(rc, 2, saida)
                    self.assertIn(c["recusa"], saida)
                    self.assertIn("RESULTADO: REPROVOU", saida)
                    continue
                self.assertEqual(rc, 0, saida)
                for chave, valor in c["esperado"].items():
                    self.assertEqual(doc.get(chave), valor, "%s: %s" % (chave, saida))
                if "texto_contem" in c:
                    self.assertIn(c["texto_contem"], "\n".join(doc["texto"]))

    def test_at009_ramos_cobertos(self):
        nomes = " | ".join(c["nome"] for c in casos())
        for ramo in ("nao sei na 2a", "nao sei na 4a", "receita", "multa", "sem valor da hora", "obrigatoria",
                     "elefante", "payback de 36", "centavo"):
            self.assertIn(ramo, nomes)

    def test_at002_conciliacao_e_painel(self):
        rc, out = self.conta_texto(caso("conciliacao (AT-002)")["entrada"])
        self.assertEqual(rc, 0, out)
        self.assertIn("cerca de 5 semanas", out)
        rc, out = self.conta_texto(caso("painel")["entrada"])
        self.assertEqual(rc, 0, out)
        self.assertIn("cerca de 30 anos", out)

    def test_at003_conciliacao_com_ia(self):
        rc, doc, saida = self.conta_json(caso("conciliacao com IA")["entrada"])
        self.assertEqual(rc, 0, saida)
        self.assertEqual((doc["liquido_horas_mes"], doc["payback_meses"], doc["equilibrio_vezes_mes"]), ("8", "5", 460))
        self.assertEqual(doc["custo_unidade"], {"em": "reais", "hoje": "1,67", "solucao": "1,00"})
        self.assertEqual(doc["veredito"], "fazer agora")
        texto = "\n".join(doc["texto"])
        for trecho in ("Fazer agora", "Se paga em cerca de 5 meses", "payback", "460 vezes por mês",
                       "ponto de equilíbrio", "hoje são 600", "R$ 1,67", "R$ 1,00", "ordem de grandeza"):
            self.assertIn(trecho, texto)

    def test_at004_nunca_se_paga(self):
        for nome in ("ganho igual", "ganho menor"):
            with self.subTest(caso=nome):
                rc, doc, saida = self.conta_json(caso(nome)["entrada"])
                self.assertEqual(rc, 0, saida)
                self.assertEqual(doc["veredito"], "nao fazer")
                self.assertTrue(doc["nunca"])
                self.assertIsNone(doc["payback_meses"])
                texto = "\n".join(doc["texto"])
                self.assertIn("Não fazer", texto)
                self.assertIn("nunca se paga", texto)
                self.assertNotIn("Se paga em", texto)

    def test_at012_fronteiras_e_float(self):
        doze = caso("sem valor da hora")
        self.assertIn("float_erra", doze)
        e = doze["entrada"]
        # a mesma conta em float: o payback passa de 12 e o veredito viraria estacionar
        liq = float(e["vezes_mes"]) * float(e["minutos_vez"].replace(",", ".")) / 60 - float(e["manter_horas"].replace(",", "."))
        self.assertGreater(24 / liq, 12)
        rc, doc, saida = self.conta_json(e)
        self.assertEqual((rc, doc["payback_meses"], doc["veredito"]), (0, "12", "fazer agora"), saida)
        centavo = caso("centavo")
        self.assertEqual("%.2f" % round(3 * 50.5 / 60, 2), "2.52")   # o float arredonda para baixo
        rc, doc, saida = self.conta_json(centavo["entrada"])
        self.assertEqual(doc["custo_unidade"]["hoje"], "2,53", saida)
        rc, doc, saida = self.conta_json(caso("payback de 36")["entrada"])
        self.assertEqual((doc["payback_meses"], doc["veredito"]), ("36", "estacionar"), saida)
        rc, doc, saida = self.conta_json(caso("conciliacao com IA")["entrada"])
        self.assertEqual(doc["equilibrio_vezes_mes"], 460, saida)   # já inteiro: não vira 461
        self.assertEqual(math.ceil(460), 460)

    def test_at012_decimal_com_virgula_e_ponto(self):
        e = dict(caso("sem valor da hora")["entrada"], minutos_vez="0.7", manter_horas="0.1")
        rc, doc, saida = self.conta_json(e)
        self.assertEqual((rc, doc["payback_meses"]), (0, "12"), saida)
        for ruim in ("1.000,5", "1 000", "-3", "abc"):
            with self.subTest(valor=ruim):
                rc, _, saida = self.conta_json(dict(e, minutos_vez=ruim))
                self.assertEqual(rc, 2, saida)


# ======================================================================================================================
class AT006_Conferir(BaseConta):
    def setUp(self):
        super().setUp()
        self.boa = self.completa(caso("conciliacao com IA")["entrada"])

    def conferir(self, campos: dict) -> tuple[int, str]:
        rc, out, err = self.carteira("conferir", str(self.arquivo(campos)))
        return rc, out + err

    def test_at006_valida(self):
        rc, out = self.conferir(self.boa)
        self.assertEqual(rc, 0, out)

    def test_at006_contrariar_sem_motivo_recusa(self):
        rc, out = self.conferir(dict(self.boa, escolha="estacionar"))
        self.assertEqual(rc, 2, out)
        self.assertIn("A escolha difere do veredito e não tem motivo", out)
        self.assertIn("→ escreva o motivo em uma frase", out)

    def test_at006_contrariar_com_motivo_grava(self):
        rc, out = self.conferir(dict(self.boa, escolha="estacionar", motivo="esperar o fechamento do ano"))
        self.assertEqual(rc, 0, out)

    def test_at006_veredito_colado_recusa(self):
        rc, out = self.conferir(dict(self.boa, veredito="estacionar", escolha="estacionar"))
        self.assertEqual(rc, 2, out)
        self.assertIn("fazer agora", out)

    def test_at006_nao_fazer_pede_motivo(self):
        nunca = self.completa(caso("ganho menor")["entrada"])
        rc, out = self.conferir(nunca)
        self.assertEqual(rc, 2, out)
        rc, out = self.conferir(dict(nunca, motivo="o custo de manter come o ganho"))
        self.assertEqual(rc, 0, out)

    def test_at006_chave_desconhecida_ou_repetida(self):
        rc, out = self.conferir(dict(self.boa, cor="azul"))
        self.assertEqual(rc, 2, out)
        p = self.escreve(self.tmp, "rep.md", texto_conta(self.boa) + "- esforco: girafa\n")
        rc, o, e = self.carteira("conferir", str(p))
        self.assertEqual(rc, 2, o + e)

    def test_at006_texto_longo(self):
        rc, out = self.conferir(dict(self.boa, quem_faz="x" * 301))
        self.assertEqual(rc, 2, out)


class AT007_Obrigatoria(BaseConta):
    def test_at007_obrigatoria_sem_conta(self):
        campos = self.completa(caso("obrigatoria")["entrada"])
        self.assertEqual(campos["veredito"], "obrigatoria")
        rc, out, err = self.carteira("conferir", str(self.arquivo(campos)))
        self.assertEqual(rc, 0, out + err)

    def test_at007_obrigatoria_sem_descricao_recusa(self):
        campos = {"formula": "1", "data": "2026-12-11", "tipo": "obrigatoria", "obrigatoria": "lei",
                  "veredito": "obrigatoria", "escolha": "obrigatoria"}
        rc, out, err = self.carteira("conferir", str(self.arquivo(campos)))
        self.assertEqual(rc, 2, out + err)
        self.assertIn("Obrigatória sem a descrição", out + err)
        rc, out, err = self.carteira("conta", "--de", str(self.arquivo(campos)))
        self.assertEqual(rc, 2, out + err)


# ======================================================================================================================
class BaseGravador(test_f33s2_roadmap_ligacao.Base, BaseConta):
    def setUp(self):
        super().setUp()
        self.com_fila()
        self.antes = self.no_bare()

    def commits(self) -> list:
        return self.git(self.bare, "rev-list", "refs/heads/main").split()

    def mudou_no_commit(self) -> list:
        return sorted(self.git(self.bare, "diff-tree", "--no-commit-id", "--name-only", "-r",
                               "refs/heads/main").split())

    def lista(self) -> tuple[int, str]:
        self.git(self.a, "fetch", "-q", "origin")
        rc, out, err = self.carteira("lista", cwd=self.a)
        return rc, out + err


class AT005_NaoFazer(BaseGravador):
    def test_at005_lista_vazia(self):
        rc, out = self.lista()
        self.assertEqual(rc, 0, out)
        self.assertIn("Nenhuma frente fora da fila ainda.", out)

    def test_at005_nao_fazer_num_commit(self):
        conta = self.arquivo(self.completa(caso("ganho menor")["entrada"], motivo="o custo de manter come o ganho"))
        n = len(self.commits())
        rc, out = self.grava("incluir", "--nome", "Classificar com IA", "--features", "F9_IA",
                             "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("CODIGO: F3", out)
        self.assertEqual(len(self.commits()), n + 1)
        self.assertEqual(self.mudou_no_commit(), ["sdd/ROADMAP.md", "sdd/contas/F3.md"])
        fila = self.no_bare()
        self.assertIn("- decisao: descartada 2026-12-11, não fazer: o custo de manter come o ganho; poupa 24 h", fila)
        self.assertEqual(self.no_bare("sdd/contas/F3.md"), conta.read_text(encoding="utf-8").replace("{{CODIGO}}", "F3"))
        self.assertIn("poupou cerca de 24 horas", out)
        rc, saida = self.lista()
        self.assertEqual(rc, 0, saida)
        self.assertIn("F3", saida)
        self.assertIn("o custo de manter come o ganho", saida)
        self.assertIn("24 horas poupadas", saida)

    def test_at005_nao_fazer_com_recuo_ou_comentario(self):
        """Revisão 1, R1: o gravador lê escolha e motivo como o carteira.sh (recuo vale, comentário não)."""
        campos = self.completa(caso("ganho menor")["entrada"], motivo="manter custa mais")
        texto = texto_conta(campos).replace("- escolha:", "  - escolha:").replace("- motivo:", "  - motivo:")
        conta = self.escreve(self.tmp, "recuo.md", texto)
        rc, out = self.grava("incluir", "--nome", "Com recuo", "--features", "F8_R", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("- decisao: descartada 2026-12-11, não fazer: manter custa mais; poupa 24 h", self.no_bare())
        bom = self.completa(caso("conciliacao com IA")["entrada"])
        texto = texto_conta(bom) + "<!--\n- escolha: nao fazer\n- motivo: exemplo\n-->\n"
        conta = self.escreve(self.tmp, "comentario.md", texto)
        rc, out = self.grava("incluir", "--nome", "Com comentario", "--features", "F9_C", "--conta", str(conta),
                             "--push")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("decisao", self.no_bare().split("## F4")[1])
        texto = texto_conta(campos).replace("\n- motivo:", "<!--\n-->- motivo:")
        conta = self.escreve(self.tmp, "quebra.md", texto)
        rc, out = self.grava("incluir", "--nome", "Com quebra", "--features", "F7_Q", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("- decisao: descartada 2026-12-11, não fazer: manter custa mais; poupa 24 h",
                      self.no_bare().split("## F5")[1])
        texto = texto_conta(campos).replace("- escolha: nao fazer", "- escolha:\u00a0nao fazer\u00a0")
        conta = self.escreve(self.tmp, "nbsp.md", texto)
        rc, out = self.grava("incluir", "--nome", "Com nbsp", "--features", "F6_N", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("- decisao: descartada 2026-12-11, não fazer: manter custa mais; poupa 24 h",
                      self.no_bare().split("## F6")[1])

    def test_at005_lista_soma_as_horas(self):
        a = self.arquivo(self.completa(caso("ganho menor")["entrada"], motivo="manter custa mais"), "a.md")
        b = self.arquivo(self.completa(caso("painel")["entrada"], motivo="só se paga em décadas"), "b.md")
        self.assertEqual(self.grava("incluir", "--nome", "A", "--features", "F8_A", "--conta", str(a),
                                    "--push")[0], 0)
        self.assertEqual(self.grava("incluir", "--nome", "B", "--features", "F9_B", "--conta", str(b),
                                    "--push")[0], 0)
        rc, saida = self.lista()
        self.assertIn("2 frentes fora da fila", saida)
        self.assertIn("84 horas poupadas", saida)   # 24 + 60

    def test_at005_sem_conta_na_lista(self):
        conta = self.arquivo(self.completa(caso("receita sem o valor da hora")["entrada"]))
        rc, out = self.grava("incluir", "--nome", "Consultoria", "--features", "F9_C", "--conta", str(conta),
                             "--push")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("decisao", self.no_bare().split("## F3")[1])
        rc, saida = self.lista()
        self.assertIn("Sem conta", saida)
        self.assertIn("o valor da hora", saida)

    def test_at005_verbo_conta(self):
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        rc, out = self.grava("conta", "F1", "--de", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.mudou_no_commit(), ["sdd/contas/F1.md"])
        self.assertEqual(self.no_bare(), self.antes)
        rc, out = self.grava("conta", "F7", "--de", str(conta), "--push")
        self.assertEqual(rc, 2, out)


class AT006_Gravador(BaseGravador):
    def test_at006_gravador_recusa_contrariada_sem_motivo(self):
        campos = self.completa(caso("conciliacao com IA")["entrada"], escolha="estacionar")
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta",
                             str(self.arquivo(campos)), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("A escolha difere do veredito e não tem motivo", out)
        self.assertEqual(self.no_bare(), self.antes)
        self.assertIsNone(self.no_bare("sdd/contas/F3.md"))

    def test_at006_gravador_grava_contrariada_com_motivo(self):
        campos = self.completa(caso("conciliacao com IA")["entrada"], escolha="estacionar",
                               motivo="esperar o fechamento do ano")
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta",
                             str(self.arquivo(campos)), "--push")
        self.assertEqual(rc, 0, out)
        conta = self.no_bare("sdd/contas/F3.md")
        for linha in ("- veredito: fazer agora", "- escolha: estacionar", "- motivo: esperar o fechamento do ano"):
            self.assertIn(linha, conta)


class AT007_Gravador(BaseGravador):
    def test_at007_obrigatoria_entra_sem_decisao(self):
        campos = self.completa(caso("obrigatoria")["entrada"])
        rc, out = self.grava("incluir", "--nome", "Conserto", "--features", "F9_C", "--apetite", "6 h",
                             "--conta", str(self.arquivo(campos)), "--push")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("decisao", self.no_bare().split("## F3")[1])
        self.assertIn("- tipo: obrigatoria", self.no_bare("sdd/contas/F3.md"))


# ======================================================================================================================
FICHA_REAIS = """# F2 Dois

## Objetivo

Painel de honorários.

## Benefícios

O escritório economiza R$ 1.600 por mês.

## Principais funções

Soma R$1600 de honorários.

## Diagnóstico

Custa R$ 300 hoje (fica só no repositório).

## Decisões

## Perguntas abertas

## Prompt de início
"""


class AT008_Reais(BaseGravador):
    def test_at008_gravador_recusa_reais_nos_textos_publicos(self):
        for opc in ("--por-que", "--proxima", "--nome"):
            with self.subTest(opcao=opc):
                nome = "economiza R$ 1.600 por mês" if opc == "--nome" else "X"
                extra = [] if opc == "--nome" else [opc, "economiza R$ 1.600 por mês"]
                rc, out = self.grava("incluir", "--nome", nome, "--features", "F9_X", *extra, "--push")
                self.assertEqual(rc, 2, out)
                self.assertIn("O quadro publicado não mostra valores em reais", out)
                self.assertIn("→ escreva em horas", out)
        rc, out = self.grava("editar", "F1", "--por-que", "R$1600", "--push")
        self.assertEqual(rc, 2, out)
        rc, out = self.grava("descartar", "F2", "--motivo", "custa R$ 300", "--push")
        self.assertEqual(rc, 2, out)
        self.assertEqual(self.no_bare(), self.antes)

    def test_at008_ficha_com_reais_recusada(self):
        ficha = self.escreve(self.tmp, "ficha.md", FICHA_REAIS.replace("# F2 Dois", "# {{CODIGO}} X"))
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--ficha", str(ficha), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("reais", out)
        self.assertEqual(self.no_bare(), self.antes)
        rc, out = self.le("ficha", "--checar", str(ficha))
        self.assertEqual(rc, 2, out)
        ok = self.escreve(self.tmp, "ok.md", FICHA_REAIS.replace("R$ 1.600", "20 horas").replace("R$1600", "tudo"))
        rc, out = self.le("ficha", "--checar", str(ok))
        self.assertEqual(rc, 0, out)   # o Diagnóstico não é público: reais ali valem

    def test_at008_nao_fazer_com_reais_no_motivo(self):
        conta = self.arquivo(self.completa(caso("ganho menor")["entrada"], motivo="custa R$ 300 por mês"))
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("O quadro publicado não mostra valores em reais", out)
        self.assertEqual(self.no_bare(), self.antes)

    def test_at008_quadro_mascara_o_que_ja_esta_gravado(self):
        fila = test_f33s2_roadmap_ligacao.FILA.replace("- por que: primeiro", "- por que: economiza R$ 1.600")
        fila += "- proxima: cobrar R$1600\n- decisao: descartada 2026-12-01, não fazer: custa R$ 300; poupa 8 h\n"
        self.escreve(self.semente, "sdd/frentes/F2.md", FICHA_REAIS)
        self.escreve(self.semente, "sdd/contas/F2.md", texto_conta(self.completa(caso("conciliacao com IA")["entrada"])))
        self.com_fila(fila)
        rc, out, err = self.roda([BASH, test_f33s2_roadmap_ligacao.LER, "quadro", "--json"], self.a)
        self.assertEqual(rc, 0, out + err)
        self.assertIsNone(RS_NUM.search(out), out)
        self.assertIn("R$ …", out)
        doc = json.loads(out)
        for f in doc["frentes"]:
            self.assertEqual(set(f), FRENTE)
        f2 = [f for f in doc["frentes"] if f["id"] == "F2"][0]
        self.assertEqual(f2["ficha"]["beneficios"], "O escritório economiza R$ … por mês.")
        self.assertNotIn("Diagnóstico", out)


# ======================================================================================================================
class AT011_Compatibilidade(BaseGravador):
    def test_at011_incluir_sem_conta_como_antes(self):
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--prioridade", "alta",
                             "--esforco", "girafa", "--apetite", "20 h", "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.mudou_no_commit(), ["sdd/ROADMAP.md"])
        rc, out = self.le("lint", "--so-fila")
        self.assertEqual(rc, 0, out)
        rc, out = self.lista()
        self.assertEqual(rc, 0, out)

    def test_at011_lista_sem_fila(self):
        b = self.repo("sem-fila")
        self.git(b, "checkout", "-q", "-b", "main")
        self.commit(b, "inicio")
        rc, out, err = self.carteira("lista", cwd=b)
        self.assertEqual(rc, 11, out + err)


# ======================================================================================================================
class AT013_Controle(BaseGravador):
    def test_at013_conta_com_quebra_de_linha_recusada(self):
        campos = self.completa(caso("conciliacao com IA")["entrada"])
        texto = texto_conta(campos).replace("- quem_faz: o auxiliar", "- quem_faz: o\rauxiliar")
        for sujo in (texto, texto.replace("o\rauxiliar", "o\x07auxiliar")):
            with self.subTest(sujo=repr(sujo[60:120])):
                p = self.tmp / "suja.md"
                p.write_bytes(sujo.encode("utf-8"))
                rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(p), "--push")
                self.assertEqual(rc, 2, out)
                self.assertIn("roadmap-gravar: a conta tem caractere de controle", out)
                self.assertIn("→", out)
                self.assertEqual(self.no_bare(), self.antes)
                self.assertIsNone(self.no_bare("sdd/contas/F3.md"))

    def test_at013_motivo_com_controle_recusado(self):
        rc, out = self.grava("descartar", "F2", "--motivo", "não\x07vale", "--push")
        self.assertNotEqual(rc, 0, out)
        self.assertEqual(self.no_bare(), self.antes)

    def test_at013_primeira_pergunta_pede_o_cargo(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("Diga o cargo, não o nome", skill)


# ======================================================================================================================
class AT001_Skill(unittest.TestCase):
    def test_at001_quatro_perguntas_uma_por_vez(self):
        skill = SKILL.read_text(encoding="utf-8")
        trechos = ("Hoje, quem faz isso e como?", "Quantas vezes por mês isso acontece",
                   "Quanto vale a hora de quem faz?", "quanto ela custa por mês para manter?")
        pos = [skill.find(t) for t in trechos]
        self.assertTrue(all(p > 0 for p in pos), pos)
        self.assertEqual(pos, sorted(pos))
        self.assertIn("pergunta 1 de 4", skill)
        self.assertIn("uma por vez", skill)
        self.assertIn("ferramenta ou IA", skill)
        self.assertIn("carteira.sh conta --de", skill)
        self.assertIn("nunca da conta de cabeça", skill)
        incluir = skill[skill.find("Incluir"):]
        self.assertLess(incluir.find("Esforço"), incluir.find("Hoje, quem faz isso e como?"))
        self.assertLess(incluir.find("Hoje, quem faz isso e como?"), incluir.find("Objetivo"))


class AT010_Texto(unittest.TestCase):
    def test_at010_payback_equilibrio_ordem_de_grandeza(self):
        for p in (SKILL, COMO_FALAR):
            with self.subTest(arquivo=p.name):
                t = p.read_text(encoding="utf-8")
                self.assertIn("payback", t)
                self.assertIn("ponto de equilíbrio", t)
                self.assertIn("ordem de grandeza", t)

    def test_at010_aviso_de_repositorio_publico(self):
        t = SKILL.read_text(encoding="utf-8")
        self.assertIn("Se o repositório for público, qualquer pessoa o vê. Prefere responder em horas?", t)

    def test_at010_glossario(self):
        t = COMO_FALAR.read_text(encoding="utf-8")
        for termo in ("fazer agora", "fatiar", "estacionar", "não fazer", "sem conta", "obrigatória"):
            self.assertIn(termo, t.lower())

    def test_at010_versao_da_skill(self):
        t = SKILL.read_text(encoding="utf-8")
        self.assertRegex(t, r'version: "1\.([5-9]|\d\d)\.\d+"')   # 1.5.0 na fatia 1; a fatia 2 sobe a minor


if __name__ == "__main__":
    unittest.main()
