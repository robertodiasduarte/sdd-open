"""F53, fatia 2: a tese do projeto (carteira de frentes).

O leitor único da tese no sdd/bin/carteira.sh (tese, conferir-tese, conferir --tese, o teto em estacionar e a linha
da tese no lista), o --tese e o verbo tese do roadmap-gravar.sh, o roadmap.sh ref e o texto da sdd-roadmap 1.6.0.
Cada AT do DEFINE_CARTEIRA_DE_FRENTES_s2 tem um método test_at0NN_*; os do gravador rodam sobre um bare local (sem
rede), com as bases da fatia 1 e da F33S2. Os casos do teto moram no arquivo único da fórmula
(tests/fixtures/carteira/casos.json, os "teto da tese").
"""
from __future__ import annotations

import json
import re
import unittest

from apoio import BASH
import test_f33s2_roadmap_ligacao
from test_f33s3_roadmap_quadro import FRENTE
from test_f53_carteira_de_frentes import BaseGravador, COMO_FALAR, SKILL, caso, casos

TRECHO = "atende pessoalmente cada cliente"
PORQUE = "a frente troca o atendimento por um robô"
SEM_FRENTES = "# Roadmap\n\nformato: 1\n"


def texto_tese(marca: str = "o escritório que atende pessoalmente cada cliente e explica os números",
               nome: str = "Conciliador", extra: str = "") -> str:
    return ("# Tese do projeto\n\n<!-- molde: sdd/templates/TESE_TEMPLATE.md -->\n\n## %s\n\n"
            "- problema: o fechamento atrasa para os clientes do Simples, porque a conciliação é manual\n"
            "- muda: o cliente recebe o fechamento até o dia 5 e a equipe para de digitar extrato\n"
            "- marca: %s\n- data: 2026-12-12\n%s" % (nome, marca, extra))


def com_tese(**extra: str) -> dict:
    return dict(dict(caso("conciliacao com IA")["entrada"], tese_trecho=TRECHO, tese_porque=PORQUE), **extra)


class BaseTese(BaseGravador):
    def tese_no_bare(self, texto: str | None = None) -> None:
        self.escreve(self.semente, "sdd/TESE.md", texto if texto is not None else texto_tese())
        self.commit(self.semente, "tese")
        self.git(self.semente, "push", "-q", str(self.bare), "main:refs/heads/main")
        self.git(self.a, "fetch", "-q", "origin")
        self.antes = self.no_bare()

    def arq_tese(self, texto: str | None = None, nome: str = "tese.md"):
        return self.escreve(self.tmp, nome, texto if texto is not None else texto_tese())

    def tese(self) -> tuple[int, str]:
        rc, out, err = self.carteira("tese", cwd=self.a)
        return rc, out + err

    def nada_mudou(self) -> None:
        self.assertEqual(self.no_bare(), self.antes)
        self.assertIsNone(self.no_bare("sdd/contas/F3.md"))


# ======================================================================================================================
class AT001_Skill(BaseTese):
    """AT-001: sem a tese, as 3 perguntas antes da conta; com ela, nenhuma (a saída do carteira.sh tese decide)."""

    def test_at001_a_skill_pede_a_tese_pela_saida_do_script(self):
        skill = SKILL.read_text(encoding="utf-8")
        incluir = skill[skill.find("### Incluir"):]
        perguntas = ("Que problema este aplicativo resolve, e para quem?",
                     "O que muda para a equipe ou para o cliente quando ele estiver funcionando?",
                     "Como o escritório quer ser conhecido?")
        pos = [incluir.find(p) for p in perguntas]
        self.assertTrue(all(p > 0 for p in pos), pos)
        self.assertEqual(pos, sorted(pos))
        self.assertLess(incluir.find("bash sdd/bin/carteira.sh tese"), pos[0])
        self.assertLess(pos[-1], incluir.find("Hoje, quem faz isso e como?"))
        for frase in ("pergunta 1 de 3", "uma vez só", "depois", "não sei", "--tese <arquivo>",
                      "sem pergunta da tese"):
            self.assertIn(frase, incluir)

    def test_at001_saida_10_sem_tese_e_0_com_tese(self):
        rc, out = self.tese()
        self.assertEqual(rc, 10, out)
        self.assertIn("📝 Falta a tese do projeto", out)
        self.tese_no_bare()
        rc, out = self.tese()
        self.assertEqual(rc, 0, out)
        self.assertIn("Conciliador", out)


# ======================================================================================================================
class AT002_Leitor(BaseTese):
    def test_at002_tese_gravada_mostra_aplicativos_e_nao_sei(self):
        self.tese_no_bare(texto_tese(marca="nao sei", extra="\n## Portal\n\n- problema: o cliente pede guia por "
                                     "telefone\n- muda: o cliente baixa a guia sozinho\n- marca: o escritório que "
                                     "responde no mesmo dia\n- data: 2026-12-12\n"))
        rc, out = self.tese()
        self.assertEqual(rc, 0, out)
        self.assertIn("Conciliador", out)
        self.assertIn("Portal", out)
        self.assertIn("falta marca em Conciliador", out)

    def test_at002_fora_do_molde_sai_2(self):
        self.tese_no_bare("# Tese\n\n- problema: solto, fora de seção\n")
        rc, out = self.tese()
        self.assertEqual(rc, 2, out)
        self.assertIn("🛑", out)
        self.assertIn("→", out)

    def test_at002_sem_fila_sai_11_e_fila_vazia_le_a_ref(self):
        b = self.repo("sem-fila")
        self.git(b, "checkout", "-q", "-b", "main")
        self.commit(b, "inicio")
        rc, out, err = self.carteira("tese", cwd=b)
        self.assertEqual(rc, 11, out + err)
        self.com_fila(SEM_FRENTES)
        rc, out = self.tese()
        self.assertEqual(rc, 10, out)
        rc, out = self.le("ref")
        self.assertEqual(rc, 0, out)
        self.assertIn("REF: origin/main", out)

    def test_at002_conferir_tese(self):
        rc, out, err = self.carteira("conferir-tese", str(self.arq_tese()))
        self.assertEqual(rc, 0, out + err)
        for ruim, motivo in ((texto_tese().replace("- muda: ", "- mudou: "), "chave"),
                             (texto_tese().replace("- data: 2026-12-12\n", ""), "data"),
                             ("# Tese do projeto\n", "seção")):
            with self.subTest(motivo=motivo):
                rc, out, err = self.carteira("conferir-tese", str(self.arq_tese(ruim, "ruim.md")))
                self.assertEqual(rc, 2, out + err)


# ======================================================================================================================
class AT003_Gravador(BaseTese):
    def test_at003_tese_no_mesmo_commit_da_inclusao(self):
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        tese = self.arq_tese()
        n = len(self.commits())
        rc, out = self.grava("incluir", "--nome", "Conciliar", "--features", "F9_C", "--conta", str(conta),
                             "--tese", str(tese))
        self.assertEqual(rc, 0, out)
        self.assertIn("b/sdd/TESE.md", out)
        self.assertEqual(len(self.commits()), n)
        rc, out = self.grava("incluir", "--nome", "Conciliar", "--features", "F9_C", "--conta", str(conta),
                             "--tese", str(tese), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(self.commits()), n + 1)
        self.assertEqual(self.mudou_no_commit(), ["sdd/ROADMAP.md", "sdd/TESE.md", "sdd/contas/F3.md"])
        self.assertEqual(self.no_bare("sdd/TESE.md"), texto_tese())

    def test_at003_incluir_tese_com_tese_existente_recusado(self):
        self.tese_no_bare()
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta),
                             "--tese", str(self.arq_tese(texto_tese(marca="outra marca de escritório"))), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("já existe a tese sdd/TESE.md", out)
        self.assertIn("roadmap-gravar.sh tese --de", out)
        self.nada_mudou()
        self.assertEqual(self.no_bare("sdd/TESE.md"), texto_tese())

    def test_at003_verbo_tese_troca_so_a_tese(self):
        self.tese_no_bare()
        nova = texto_tese(marca="o escritório que responde no mesmo dia")
        rc, out = self.grava("tese", "--de", str(self.arq_tese(nova)), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.mudou_no_commit(), ["sdd/TESE.md"])
        self.assertEqual(self.no_bare("sdd/TESE.md"), nova)
        rc, out = self.grava("tese", "--de", str(self.arq_tese(nova)), "--push")
        self.assertEqual(rc, 10, out)


# ======================================================================================================================
class AT004_Depois(BaseTese):
    def test_at004_depois_entra_so_com_a_conta_e_o_lista_lembra(self):
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        rc, out = self.grava("incluir", "--nome", "Conciliar", "--features", "F9_C", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.mudou_no_commit(), ["sdd/ROADMAP.md", "sdd/contas/F3.md"])
        self.assertIsNone(self.no_bare("sdd/TESE.md"))
        rc, out = self.lista()
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.startswith("📝 Falta a tese do projeto"), out)
        # revisão rodada 6, R1: o lembrete traz as 3 perguntas, como as da skill
        skill = SKILL.read_text(encoding="utf-8")
        for q in ("Que problema este aplicativo resolve, e para quem?",
                  "O que muda para a equipe ou para o cliente quando ele estiver funcionando?",
                  "Como o escritório quer ser conhecido?"):
            self.assertIn(q, out.split("\n\n")[0])
            self.assertIn(q, skill)

    def test_at004_lista_com_tese_e_com_nao_sei(self):
        self.tese_no_bare(texto_tese(marca="nao sei"))
        rc, out = self.lista()
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.startswith("📝 Tese do projeto: falta marca em Conciliador."), out)
        self.tese_no_bare()
        rc, out = self.lista()
        self.assertTrue(out.startswith("Tese do projeto: gravada."), out)


# ======================================================================================================================
class AT005_Teto(BaseTese):
    def test_at005_um_caso_por_ramo(self):
        teto = [c for c in casos() if c["nome"].startswith("teto da tese")]
        self.assertGreaterEqual(len(teto), 6)
        for ramo in ("fazer agora vira", "fatiar vira", "estacionar fica", "nao fazer fica", "melhor caso",
                     "obrigatoria"):
            self.assertTrue(any(ramo in c["nome"] for c in teto), ramo)

    def test_at005_hierarquia_do_alerta(self):
        rc, out = self.conta_texto(com_tese())
        self.assertEqual(rc, 0, out)
        linhas = out.splitlines()
        self.assertEqual(linhas[0], "**⏸️ Estacionar.** (pela tese; sem ela, ✅ Fazer agora)")
        self.assertEqual(linhas[1], '⚠️ Contradiz a tese: "%s" — %s.' % (TRECHO, PORQUE))
        self.assertLess(out.find("A decisão é sua"), out.find("ordem de grandeza"))

    def test_at005_gravador_aceita_o_trecho_da_tese_gravada(self):
        self.tese_no_bare()
        conta = self.arquivo(self.completa(com_tese()))
        rc, out = self.grava("incluir", "--nome", "Robô", "--features", "F9_R", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertIn("- veredito: estacionar", self.no_bare("sdd/contas/F3.md"))


# ======================================================================================================================
class AT006_Trecho(BaseTese):
    def grava_conta(self, campos: dict, *extra: str) -> tuple[int, str]:
        conta = self.arquivo(campos, "trecho.md")
        return self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta), *extra, "--push")

    def test_at006_trecho_invalido_recusado(self):
        self.tese_no_bare()
        for trecho, msg in (("atende por WhatsApp cada cliente", "não está na tese"),
                            ("cada cliente", "3 palavras"),
                            ("Atende pessoalmente cada cliente", "não está na tese")):
            with self.subTest(trecho=trecho):
                rc, out = self.grava_conta(self.completa(com_tese(tese_trecho=trecho)))
                self.assertEqual(rc, 2, out)
                self.assertIn(msg, out)
                self.assertIn("→", out)
                self.nada_mudou()

    def test_at006_nao_sei_nao_se_cita(self):
        self.tese_no_bare(texto_tese(marca="nao sei"))
        rc, out = self.grava_conta(self.completa(com_tese(tese_trecho="nao sei")))
        self.assertEqual(rc, 2, out)
        self.nada_mudou()

    def test_at006_sem_tese_gravada_recusado(self):
        rc, out = self.grava_conta(self.completa(com_tese()))
        self.assertEqual(rc, 2, out)
        self.assertIn("não há tese gravada", out)
        self.nada_mudou()

    def test_at006_espacos_em_sequencia_valem_e_a_tese_da_mesma_inclusao_vale(self):
        rc, out = self.grava_conta(self.completa(com_tese(tese_trecho="atende  pessoalmente   cada cliente")),
                                   "--tese", str(self.arq_tese()))
        self.assertEqual(rc, 0, out)

    def test_at006_trecho_e_porque_vazios_recusados(self):
        # revisão rodada 7, N1: as duas chaves presentes e vazias não passam por conta sem citação
        for extra in ({"tese_trecho": "", "tese_porque": ""}, {"tese_trecho": "", "tese_porque": PORQUE}):
            with self.subTest(extra=extra):
                conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"], **extra), "vazia.md")
                rc, out, err = self.carteira("conferir", str(conta), "--tese", str(self.arq_tese()))
                self.assertEqual(rc, 2, out + err)
                self.assertIn("pela metade", out + err)

    def test_at006_conferir_direto(self):
        conta = self.arquivo(self.completa(com_tese()))
        rc, out, err = self.carteira("conferir", str(conta))
        self.assertEqual(rc, 2, out + err)
        rc, out, err = self.carteira("conferir", str(conta), "--tese", str(self.arq_tese()))
        self.assertEqual(rc, 0, out + err)


# ======================================================================================================================
class AT007_Motivo(BaseTese):
    def test_at007_contrariar_o_teto_pede_motivo(self):
        self.tese_no_bare()
        sem = self.arquivo(self.completa(com_tese(), escolha="fazer agora"), "sem.md")
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(sem), "--push")
        self.assertEqual(rc, 2, out)
        self.assertIn("não tem motivo", out)
        self.nada_mudou()
        com = self.arquivo(self.completa(com_tese(), escolha="fazer agora",
                                         motivo="o cliente pediu e a equipe revisa cada resposta"), "com.md")
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(com), "--push")
        self.assertEqual(rc, 0, out)
        gravada = self.no_bare("sdd/contas/F3.md")
        self.assertIn("- escolha: fazer agora", gravada)
        self.assertIn("- motivo: o cliente pediu e a equipe revisa cada resposta", gravada)


# ======================================================================================================================
class AT008_Controle(BaseTese):
    def test_at008_tese_suja_recusada_sem_gravar_nada(self):
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        sujas = {
            "quebra": texto_tese(marca="o escritório\rque atende"),
            "controle": texto_tese(marca="o escritório\x07que atende"),
            "longa": texto_tese(marca="x" * 301),
            "falta": texto_tese().replace("- marca: o escritório que atende pessoalmente cada cliente e explica os "
                                          "números\n", ""),
            "repetido": texto_tese(extra="\n## conciliador\n\n- problema: a\n- muda: b\n- marca: c\n- data: "
                                         "2026-12-12\n"),
        }
        for nome, texto in sujas.items():
            with self.subTest(caso=nome):
                p = self.tmp / ("suja-%s.md" % nome)
                p.write_bytes(texto.encode("utf-8"))
                rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta),
                                     "--tese", str(p), "--push")
                self.assertEqual(rc, 2, out)
                self.assertIn("→", out)
                self.nada_mudou()
                self.assertIsNone(self.no_bare("sdd/TESE.md"))
                rc, out = self.grava("tese", "--de", str(p), "--push")
                self.assertEqual(rc, 2, out)
                self.assertIsNone(self.no_bare("sdd/TESE.md"))

    def test_at008_primeira_pergunta_pede_o_tipo_de_cliente(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("Diga o tipo de cliente ou de equipe, não nomes", skill)


# ======================================================================================================================
class AT009_Quadro(BaseTese):
    def test_at009_quadro_nao_le_a_tese(self):
        unico = "frase única da tese que não pode vazar"
        rc, sem, err = self.roda([BASH, test_f33s2_roadmap_ligacao.LER, "quadro", "--json"], self.a)
        self.assertEqual(rc, 0, sem + err)
        self.tese_no_bare(texto_tese(marca=unico))
        for args in (["quadro", "--json"], ["quadro"], ["estado"], ["estado", "--json"]):
            with self.subTest(args=args):
                rc, out, err = self.roda([BASH, test_f33s2_roadmap_ligacao.LER, *args], self.a)
                self.assertEqual(rc, 0, out + err)
                self.assertNotIn(unico, out + err)
                self.assertNotIn("Conciliador", out + err)
        rc, com, _ = self.roda([BASH, test_f33s2_roadmap_ligacao.LER, "quadro", "--json"], self.a)
        for a, b in zip(json.loads(sem)["frentes"], json.loads(com)["frentes"]):
            self.assertEqual(set(a), FRENTE)
            self.assertEqual(set(a), set(b))


# ======================================================================================================================
class AT010_Compatibilidade(BaseTese):
    def test_at010_contas_da_fatia_1_dao_o_mesmo(self):
        antigos = [c for c in casos() if not c["nome"].startswith("teto da tese") and "recusa" not in c]
        self.assertGreaterEqual(len(antigos), 19)
        for c in antigos:
            with self.subTest(caso=c["nome"]):
                rc, doc, saida = self.conta_json(c["entrada"])
                self.assertEqual(rc, 0, saida)
                self.assertEqual(doc["veredito"], c["esperado"]["veredito"])
                self.assertEqual(doc["veredito_sem_tese"], doc["veredito"])
                self.assertIsNone(doc["tese"])
                self.assertNotIn("Contradiz a tese", "\n".join(doc["texto"]))

    def test_at010_incluir_e_conta_sem_tese_como_antes(self):
        self.tese_no_bare()
        conta = self.arquivo(self.completa(caso("nao sei na 2a")["entrada"]))
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        conta = self.arquivo(self.completa(caso("conciliacao (AT-002)")["entrada"]), "nova.md")
        rc, out = self.grava("conta", "F3", "--de", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.mudou_no_commit(), ["sdd/contas/F3.md"])

    def test_at010_tese_fora_do_molde_nao_barra_conta_que_nao_a_cita(self):
        # revisão rodada 5, R1: a tese gravada fora do molde só pesa na conta que a cita
        self.tese_no_bare(texto_tese().replace("- marca: o escritório que atende pessoalmente cada cliente e "
                                               "explica os números\n", ""))
        conta = self.arquivo(self.completa(caso("conciliacao com IA")["entrada"]))
        rc, out = self.grava("incluir", "--nome", "X", "--features", "F9_X", "--conta", str(conta), "--push")
        self.assertEqual(rc, 0, out)
        ruim = self.arq_tese(self.no_bare("sdd/TESE.md"), "ruim.md")
        rc, out, err = self.carteira("conferir", str(self.arquivo(self.completa(com_tese()), "cita.md")),
                                     "--tese", str(ruim))
        self.assertEqual(rc, 2, out + err)
        rc, out, err = self.carteira("tese", cwd=self.a)
        self.assertEqual(rc, 2, out + err)

    def test_at010_versao_da_skill(self):
        # a 1.6.0 trouxe a tese; versão posterior (F62: 1.7.0) também vale (LM-061)
        m = re.search(r'version: "(\d+)\.(\d+)\.(\d+)"', SKILL.read_text(encoding="utf-8"))
        self.assertIsNotNone(m)
        self.assertGreaterEqual(tuple(int(x) for x in m.groups()), (1, 6, 0))
        t = COMO_FALAR.read_text(encoding="utf-8")
        self.assertIn("tese", t)


if __name__ == "__main__":
    unittest.main()
