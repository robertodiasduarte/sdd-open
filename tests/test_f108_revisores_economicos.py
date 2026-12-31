"""F108 — a sdd-configurar-revisores sugere só modelo medido, por papel, conforme os agentes que a pessoa tem.

Um teste ou mais por AT do DEFINE_REVISORES_ECONOMICOS, com o número no nome (o Verify Gate confere). Sem rede: os
agentes são scripts falsos num PATH restrito, e o OpenRouter é o servidor local do test_f28_revisores.
"""
from __future__ import annotations

import json
import re
import unittest

import test_f28_revisores as f28
from apoio import RAIZ

SKILL = RAIZ / ".agents/skills/sdd-configurar-revisores"
SOL = "openrouter:openai/gpt-6.1-sol"
QWEN = "openrouter:qwen/qwen3.7-plus"
ELIMINADO = "deepseek/deepseek-v4-flash"
SUGESTOES = "sdd/review/sugestoes.tsv"
PRECOS = "sdd/review/precos.tsv"


class Base(f28.Base):
    def par(self, saida):
        m = re.search(r"(?m)^par sugerido: revisor (\S+) · auditor (\S+)", saida)
        self.assertTrue(m, saida)
        return m.groups()

    def linha(self, saida, comeco):
        achadas = [ln for ln in saida.splitlines() if ln.startswith(comeco)]
        self.assertEqual(len(achadas), 1, (comeco, saida))
        return achadas[0]

    def troca(self, r, rel, antes, depois):
        texto = f28.ler(r / rel)
        self.assertIn(antes, texto)
        (r / rel).write_text(texto.replace(antes, depois), encoding="utf-8")

    def tira_linha(self, r, rel, trecho):
        linhas = f28.ler(r / rel).splitlines(True)
        ficam = [ln for ln in linhas if ln.startswith("#") or trecho not in ln]
        self.assertEqual(len(linhas) - len(ficam), 1, trecho)
        (r / rel).write_text("".join(ficam), encoding="utf-8")


class Par(Base):
    def test_at001_um_agente_revisa_e_o_openrouter_audita(self):
        r = self.projeto()
        for agente in ("claude", "codex", "gemini"):
            with self.subTest(agente=agente):
                rc, out = self.diag(r, "--agente", agente, clis=(agente,))
                self.assertEstado(out, "R04", rc, 10)
                self.assertEqual(self.par(out), (agente, QWEN))
                self.assertIn("≈ US$ 0,03 ", self.linha(out, "estimativa por revisão:"))
                self.assertNotIn(ELIMINADO, out)

    def test_at001_com_a_chave_o_testar_confere_so_o_auditor_sugerido(self):
        f28.OpenRouterFalso.respostas["/api/v1/models"] = (
            200, json.dumps({"data": [{"id": "qwen/qwen3.7-plus"}]}).encode())
        r = self.projeto()
        rc, out = self.diag(r, "--testar", "--agente", "claude", chave=True)
        self.assertEstado(out, "R13", rc, 0)

    def test_at002_sem_agente_o_par_e_o_medido(self):
        r = self.projeto()
        for chave, estado in ((False, "R04"), (True, "R07")):
            rc, out = self.diag(r, clis=(), chave=chave)
            self.assertEstado(out, estado, rc, 10)
            self.assertEqual(self.par(out), (SOL, QWEN))
            self.assertIn("≈ US$ 0,22 ", self.linha(out, "estimativa por revisão:"))
            self.assertNotIn(ELIMINADO, out)
            self.assertNotIn("par alternativo", out)

    def test_at002_com_agente_o_par_do_openrouter_aparece_como_alternativa(self):
        r = self.projeto()
        for clis in (("claude",), ("claude", "gemini")):
            _, out = self.diag(r, clis=clis)
            alt = self.linha(out, "par alternativo, só pelo OpenRouter:")
            self.assertIn("revisor %s · auditor %s" % (SOL, QWEN), alt)
            self.assertIn("≈ US$ 0,22", alt)

    def test_at003_com_dois_ou_mais_quem_constroi_nao_revisa(self):
        r = self.projeto()
        for clis, constroi, esperado in ((("claude", "codex"), "claude", ("codex", "claude")),
                                         (("claude", "codex"), "codex", ("claude", "codex")),
                                         (("claude", "gemini"), "claude", ("gemini", "claude")),
                                         (("claude", "codex", "gemini"), "claude", ("codex", "claude")),
                                         (("claude", "codex", "gemini"), "gemini", ("claude", "codex"))):
            with self.subTest(clis=clis, constroi=constroi):
                rc, out = self.diag(r, "--agente", constroi, clis=clis)
                self.assertEstado(out, "R03", rc, 10)
                self.assertEqual(self.par(out), esperado)
                self.assertNotIn("US$", self.linha(out, "estimativa por revisão:"))


class Aviso(Base):
    AVISO = "aviso de mesmo agente:"

    def test_at004_o_unico_agente_constroi_e_revisa(self):
        r = self.projeto()
        _, out = self.diag(r, "--agente", "claude")
        aviso = self.linha(out, self.AVISO)
        self.assertIn("pontos cegos", aviso)
        self.assertIn("segurança", aviso)
        self.assertIn("2º revisor", aviso)

    def test_at004_sem_o_nome_o_aviso_e_condicional(self):
        r = self.projeto()
        _, out = self.diag(r)
        self.assertIn("se for o claude que constrói", self.linha(out, self.AVISO))

    def test_at004_com_revisores_ou_com_mais_agentes_nao_sai(self):
        vazio = self.projeto()
        for clis in ((), ("claude", "codex")):
            _, out = self.diag(vazio, "--agente", "claude", clis=clis)
            self.assertNotIn(self.AVISO, out)
        pronto = self.projeto("  revisor1: claude\n  auditor: %s\n" % QWEN)
        _, out = self.diag(pronto, "--agente", "claude", chave=True)
        self.assertNotIn(self.AVISO, out)

    def test_at009_nome_desconhecido_vale_outro_sem_erro_nem_aviso(self):
        r = self.projeto()
        for nome in ("cursor", "", "openrouter", "../x {n}"):
            with self.subTest(nome=nome):
                rc, out = self.diag(r, "--agente", nome)
                self.assertEstado(out, "R04", rc, 10)
                self.assertEqual(self.par(out), ("claude", QWEN))
                self.assertNotIn(self.AVISO, out)
        self.assertEqual(self.git(r, "status", "--porcelain"), "")        # --agente também só lê
        for args in (("--agente",), ("--agente", "--testar")):
            rc, out = self.diag(r, *args)
            self.assertEqual(rc, 64, out)
            self.assertIn("RESULTADO: PAROU", out)


class SemSugestao(Base):
    def test_at005_tabela_ausente_ilegivel_ou_sem_o_papel(self):
        def apaga(r):
            (r / SUGESTOES).unlink()

        def binaria(r):
            (r / SUGESTOES).write_bytes(b"\xff\xfe\x00auditor\n")

        def sem_auditor(r):
            self.tira_linha(r, SUGESTOES, "auditor\t")

        def colunas_a_menos(r):
            self.troca(r, SUGESTOES, "auditor\topenrouter\t", "auditor\topenrouter ")

        def sem_a_data(r):
            texto = f28.ler(r / SUGESTOES)
            (r / SUGESTOES).write_text(re.sub(r"(?m)^(auditor\t.*)\t[\d-]+$", r"\1", texto), encoding="utf-8")
            self.assertNotEqual(texto, f28.ler(r / SUGESTOES))

        def linha_curta(r):
            self.tira_linha(r, SUGESTOES, "auditor\t")
            with open(r / SUGESTOES, "a", encoding="utf-8") as h:
                h.write("auditor\topenrouter\n")

        def engine_errada(r):
            self.troca(r, SUGESTOES, "auditor\topenrouter\t", "auditor\tcodex\t")

        for estraga in (apaga, binaria, sem_auditor, colunas_a_menos, sem_a_data, linha_curta, engine_errada):
            with self.subTest(caso=estraga.__name__):
                r = self.projeto()
                estraga(r)
                rc, out = self.diag(r, "--agente", "claude")
                self.assertEstado(out, "R04", rc, 10)
                self.assertNotIn("Traceback", out)
                self.assertRegex(out, r"não há modelo sugerido para o auditor.*upgrade")
                self.assertNotIn("openrouter:", out)
                self.assertNotIn("estimativa por revisão", out)

    def test_at005_com_um_papel_escolhido_o_testar_para_antes_de_consultar(self):
        r = self.projeto("  revisor1: claude\n")
        rc, out = self.diag(r, "--testar", "--agente", "claude", chave=True)
        self.assertEstado(out, "R10", rc, 10)
        self.assertEqual(f28.OpenRouterFalso.log, [])

    def test_at005_sem_sugestao_o_testar_confere_so_a_chave(self):
        r = self.projeto()
        (r / SUGESTOES).unlink()
        rc, out = self.diag(r, "--testar", clis=(), chave=True)
        self.assertEstado(out, "R13", rc, 0)
        self.assertEqual(f28.OpenRouterFalso.log, [("GET", "/api/v1/key")])

    def test_at006_o_codex_nunca_com_o_modelo_da_mesma_empresa(self):
        r = self.projeto()
        for clis in (("codex",), ("claude", "codex"), ("codex", "gemini")):
            _, out = self.diag(r, clis=clis)
            self.assertNotIn(SOL, self.linha(out, "par sugerido:"))
        for clis in (("codex",), ("claude", "codex")):        # nem no alternativo: seria pagar pelo modelo do codex
            _, out = self.diag(r, clis=clis)
            self.assertNotIn(SOL, out)
            self.assertIn("mesma empresa do codex", self.linha(out, "par alternativo, só pelo OpenRouter: não sugerido"))
        _, out = self.diag(r, clis=("codex",))
        self.assertNotIn("só o OpenRouter", self.linha(out, "passo:"))
        self.troca(r, SUGESTOES, "auditor\topenrouter\tqwen/qwen3.7-plus", "auditor\topenrouter\topenai/gpt-6.1-sol")
        rc, out = self.diag(r, clis=("codex",))
        self.assertEstado(out, "R04", rc, 10)
        self.assertRegex(out, r"não há modelo sugerido para o auditor.*mesma empresa")
        self.assertNotIn("par sugerido: revisor codex · auditor " + SOL, out)
        _, out = self.diag(r, clis=("claude",))
        self.assertEqual(self.par(out), ("claude", SOL))


class Estimativa(Base):
    def test_at007_custo_comum_e_o_aviso_sem_a_palavra_ate(self):
        r = self.projeto()
        for clis in ((), ("claude",)):
            _, out = self.diag(r, clis=clis)
            est = self.linha(out, "estimativa por revisão:")
            self.assertIn("mudança comum", est)
            self.assertIn("pode passar de 10 vezes", est)
            self.assertNotRegex(est, r"\baté\b")

    def test_at011_sem_o_preco_de_um_modelo_nao_ha_estimativa(self):
        for trecho, modelo in (("openai/gpt-6.1-sol", "openai/gpt-6.1-sol"), ("qwen/qwen3.7-plus", "qwen/qwen3.7-plus")):
            with self.subTest(modelo=modelo):
                r = self.projeto()
                self.tira_linha(r, PRECOS, trecho)
                _, out = self.diag(r, clis=())
                self.assertIn("%s: preço desconhecido" % modelo, out)
                self.assertNotIn("estimativa por revisão", out)
                _, out = self.diag(r, clis=("claude",))
                alt = self.linha(out, "par alternativo, só pelo OpenRouter:")
                self.assertNotIn("≈", alt)
                self.assertIn("sem preço na tabela: %s" % modelo, alt)

    def test_at011_preco_ilegivel_vale_preco_ausente(self):
        for valor in ("NaN", "-1", "Infinity", "abc", ""):
            with self.subTest(valor=valor):
                r = self.projeto()
                self.troca(r, PRECOS, "qwen/qwen3.7-plus\t0.32\t", "qwen/qwen3.7-plus\t%s\t" % valor)
                rc, out = self.diag(r)
                self.assertEstado(out, "R04", rc, 10)
                self.assertNotIn("Traceback", out)
                self.assertIn("qwen/qwen3.7-plus: preço desconhecido", out)
                self.assertNotIn("estimativa por revisão", out)

    def test_at011_arredonda_uma_vez_para_o_centavo_mais_proximo(self):
        # auditoria: 55 mil de entrada + 12 mil de saída (Decision 4)
        for entrada, saida, esperado in (("0.32", "1.28", "≈ US$ 0,03 "), ("1", "0", "≈ US$ 0,06 "),
                                         ("0.8", "0", "≈ US$ 0,04 "), ("0.1", "0.1", "menos de US$ 0,01")):
            with self.subTest(entrada=entrada, saida=saida):
                r = self.projeto()
                self.troca(r, PRECOS, "qwen/qwen3.7-plus\t0.32\t1.28\t",
                           "qwen/qwen3.7-plus\t%s\t%s\t" % (entrada, saida))
                _, out = self.diag(r)
                self.assertIn(esperado, self.linha(out, "estimativa por revisão:"))


class Textos(unittest.TestCase):
    def test_at008_limite_mensal_e_a_primeira_opcao(self):
        passos = f28.ler(SKILL / "references/PASSO_A_PASSO.md")
        bloco2 = " ".join(passos.split("## Bloco 2", 1)[1].split("\n## ", 1)[0].split())
        self.assertRegex(bloco2, r"US\$ 5[^.]*mensal")
        falar = f28.ler(SKILL / "references/como-falar.md")
        ex1 = falar.split("## Exemplo 1", 1)[1].split("\n## ", 1)[0]
        primeira = re.findall(r"(?m)^- \*\*(.+?)\*\*(.*)$", ex1.split("**Sua decisão**", 1)[1])[0]
        self.assertEqual(primeira[0], "a sua assinatura revisa, o OpenRouter audita")
        self.assertIn("(recomendado)", primeira[1])

    def test_at004_a_skill_passa_o_agente_e_avisa_uma_vez(self):
        skill = f28.ler(SKILL / "SKILL.md")
        self.assertIn("diagnosticar.sh --agente ", skill)
        self.assertIn("aviso de mesmo agente", skill)


class NaoRegressao(Base):
    def test_at010_so_le_nao_muda_a_escolha_e_nao_chama_modelo(self):
        r = self.projeto()
        self.git(r, "config", "--local", "sdd.revisor1", "claude")
        self.git(r, "config", "--local", "sdd.auditor", "openrouter:" + ELIMINADO)
        antes = {p: p.read_bytes() for p in r.rglob("*") if p.is_file()}
        rc, out = self.diag(r, chave=True)
        self.assertEstado(out, "R02", rc, 0)
        self.assertNotIn("par sugerido", out)
        self.diag(r, "--testar", chave=True)
        self.assertEqual(antes, {p: p.read_bytes() for p in r.rglob("*") if p.is_file()})
        self.assertEqual(sorted(f28.OpenRouterFalso.log), [("GET", "/api/v1/key"), ("GET", "/api/v1/models")])

    def test_at010_o_par_misto_ja_gravado_continua_com_estimativa(self):
        r = self.projeto("  revisor1: claude\n  auditor: %s\n" % QWEN)
        _, out = self.diag(r, chave=True)
        self.assertRegex(self.linha(out, "estimativa por revisão:"), r"≈ US\$ 0,0\d")
        self.assertNotIn("sem sugestão", out)

    def test_at010_revisor_e_auditor_iguais_continuam_recusados(self):
        r = self.projeto()
        for id_ in ("claude", QWEN):
            rc, out = self.diag(r, "--gravar", id_, id_)
            self.assertEstado(out, "R11", rc, 30)


if __name__ == "__main__":
    unittest.main()
