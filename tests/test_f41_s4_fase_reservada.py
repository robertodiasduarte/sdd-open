"""F41 s4 — fase com nome reservado e marcas no commit do custo (DEFINE_F41_CUSTO_DA_FRENTE: AT-024 a AT-027; o
AT-028 são as suítes antigas).

`total` e `arredondamento` são rótulos que o custo-feature.sh escreve por conta própria. O marca-fase.sh passa a
recusá-los; o custo-feature.sh ignora a marca reservada que vier num trace escrito à mão e, no --frente, põe a feature
cujo relatório tem uma linha de topo com esses nomes inteira em `fora das fases` (G09: com o total dela, fechando a
soma, e o --quadro a aceita como parcial). A sdd-release diz, fora do bloco da frente, que sdd/traces/{F}.jsonl vai no
commit do CUSTO_{F}.md.

Números com os preços de fixture do test_f41_custo_da_frente (100,05 por milhão de tokens de entrada): 1000 tokens =
0,10005, escrito 0.1000.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import unittest
from decimal import Decimal

from apoio import BASH, RAIZ
from test_f41_custo_da_frente import Base, F, escrito, linhas, tabela_n
from test_f41_s3_custo_no_quadro import feature_nova, ln9, relatorio

CUSTO = str(RAIZ / "sdd/bin/custo-feature.sh")
MARCA = str(RAIZ / "sdd/bin/marca-fase.sh")
RESERVADAS = ("total", "arredondamento")


# ======================================================================================================================
class AT024MarcaFase(Base):
    """AT-024: o marca-fase.sh recusa os nomes reservados e não grava nada."""

    def marca(self, evento: str, fase: str) -> tuple[int, str]:
        env = dict(self.env, SDD_TRACE_DIR=str(self.tmp / "traces"))
        r = subprocess.run([BASH, MARCA, evento, fase, F], cwd=str(self.raiz), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=env)
        return r.returncode, r.stdout + r.stderr

    def test_at024_recusa_os_nomes_reservados(self):
        arq = self.tmp / "traces" / ("%s.jsonl" % F)
        for fase in RESERVADAS:
            for evento in ("inicio", "fim"):
                rc, out = self.marca(evento, fase)
                self.assertEqual(rc, 64, out)
                self.assertIn("nome reservado", out)
                self.assertFalse(arq.exists() and fase in arq.read_text(encoding="utf-8"), out)
        print("AT-024 nomes reservados (PASS 1 · FAIL 0)")

    def test_at024_outro_nome_continua_gravado(self):
        for fase in ("define", "totalizar", "arredondamento-2", "papel-avaliador"):
            rc, out = self.marca("inicio", fase)
            self.assertEqual(rc, 0, out)
        texto = (self.tmp / "traces" / ("%s.jsonl" % F)).read_text(encoding="utf-8")
        self.assertEqual([json.loads(x)["fase"] for x in texto.splitlines()],
                         ["define", "totalizar", "arredondamento-2", "papel-avaliador"])
        print("AT-024 controle (PASS 1 · FAIL 0)")

    def test_at024_uma_lista_so(self):
        """LM-062: a lista do marca-fase.sh é a mesma do custo-feature.sh."""
        marca = open(MARCA, encoding="utf-8").read()
        m = re.search(r'case "\$\{fase\}" in ([a-z|]+)\)', marca)
        self.assertIsNotNone(m, "o marca-fase.sh não tem o case dos nomes reservados")
        custo = open(CUSTO, encoding="utf-8").read()
        c = re.search(r"^FASES_RESERVADAS = \(([^)]*)\)", custo, re.M)
        self.assertIsNotNone(c, "o custo-feature.sh não tem FASES_RESERVADAS")
        self.assertEqual(sorted(m.group(1).split("|")), sorted(re.findall(r'"([a-z-]+)"', c.group(1))))
        self.assertEqual(sorted(m.group(1).split("|")), sorted(RESERVADAS))
        print("AT-024 lista única (PASS 1 · FAIL 0)")


# ======================================================================================================================
def sem_data(texto: str) -> list:
    return [x for x in texto.splitlines() if not x.startswith("> Gerado") and not x.startswith("Fora da conta")]


class AT025Trace(Base):
    """AT-025: a marca reservada escrita à mão é ignorada, dita em Fora da conta, e nunca vira linha de fase."""

    def roda_com(self, *marcas) -> str:
        self.marcas(*marcas)
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        return out

    def test_at025_marca_reservada_ignorada(self):
        self.sessao([("10:05:00", "modelo-a", 1000), ("10:25:00", "modelo-b", 1000)])
        base = [("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define")]
        limpo = self.roda_com(*base)
        for nome in RESERVADAS:
            out = self.roda_com(*(base + [("10:20:00", "inicio", nome), ("10:30:00", "fim", nome)]))
            rot = [c[0] for c in linhas(out)]
            self.assertNotIn(nome, rot, out)
            self.assertEqual(sem_data(out), sem_data(limpo), out)
            fora = [x for x in out.splitlines() if x.startswith("Fora da conta")][0]
            self.assertIn("trace:3", fora, out)
            self.assertIn("nome reservado: %s" % nome, fora, out)
        print("AT-025 trace (PASS 1 · FAIL 0)")


# ======================================================================================================================
def feature_reservada(feature: str, nome: str) -> str:
    """Uma fase comum e uma fase com o nome dado, logo antes do **total** (sem `sem fase`): o caso que o leitor de hoje
    confunde com o resíduo do total (`total`) ou com a linha de arredondamento da frente (`arredondamento`)."""
    return relatorio(feature, [
        ln9("define", ["100", "0", "0", "0", "0.0100", "0.1000"]),
        ln9("↳ modelo claude · modelo-a", ["100", "0", "0", "0", "0.0100", "0.1000"], "—", "—"),
        ln9(nome, ["200", "0", "0", "0", "0.0000", "0.2000 + n/d"]),
        ln9("↳ modelo claude · modelo-b", ["200", "0", "0", "0", "0.0000", "0.2000"], "—", "—"),
        ln9("↳ modelo codex · gpt-x", ["0", "0", "0", "0", "0.0000", "n/d"], "—", "—"),
        ln9("**total**", ["300", "0", "0", "0", "0.0100", "0.3000 + n/d"])],
        ["Fora da conta: 0.", "Modelos sem preço: codex · gpt-x."])


class AT026Frente(Base):
    """AT-026 (G09): a feature de nome reservado vai inteira para `fora das fases`, e tudo fecha."""

    def setUp(self):
        super().setUp()
        self.escreve(self.raiz, "sdd/ROADMAP.md", "formato: 1\n\n## F9 Nove\n- features: F9_A, F9_B\n")
        self.commit(self.raiz, "fila")
        self.escreve(self.raiz, "sdd/reports/CUSTO_F9_A.md", feature_nova("F9_A"))

    def secao(self, texto: str, titulo: str) -> list:
        parte = texto.split("## %s\n" % titulo, 1)[1].split("\n## ", 1)[0]
        return tabela_n(parte, 7)[1:] if titulo == "Por fase" else tabela_n(parte, 8)[1:]

    def frente(self, nome: str) -> str:
        self.escreve(self.raiz, "sdd/reports/CUSTO_F9_B.md", feature_reservada("F9_B", nome))
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F9"], self.raiz)
        self.assertEqual(rc, 0, out + err)
        return (self.raiz / "sdd/reports/CUSTO_FRENTE_F9.md").read_text(encoding="utf-8")

    def fecha(self, texto: str) -> list:
        fase = self.secao(texto, "Por fase")
        topo = [c for c in fase if not c[0].startswith("↳") and c[0] != "**total**"]
        total = [c for c in fase if c[0] == "**total**"][0]
        for col in (5, 6):
            self.assertEqual(sum((escrito(c[col]) for c in topo), Decimal(0)), escrito(total[col]), texto)
        mod_total = [c for c in self.secao(texto, "Por modelo") if c[0] == "**total**"][0]
        self.assertEqual(total[1:], mod_total[2:], texto)
        return topo

    def quadro(self) -> dict:
        rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(self.raiz / "sdd/reports/CUSTO_FRENTE_F9.md")], self.raiz)
        self.assertEqual(rc, 0, out + err)
        return json.loads(out)

    def test_at026_nome_reservado_vai_inteiro_para_fora_das_fases(self):
        for nome in RESERVADAS:
            texto = self.frente(nome)
            topo = self.fecha(texto)
            rot = [c[0] for c in topo]
            self.assertIn("fora das fases", rot, texto)
            self.assertNotIn("total", rot, texto)
            fora = {c[0]: c for c in topo}["fora das fases"]
            # exatamente o **total** da F9_B: tokens, pago e nominal (o n/d mantido, nunca zero)
            self.assertEqual(fora[1:], ["300", "0", "0", "0", "0.0100", "0.3000 + n/d"], texto)
            # nada da F9_B no arredondamento: o da frente é só o resíduo da F9_A (0.0001 do total dela)
            arred = {c[0]: c for c in topo}.get("arredondamento")
            self.assertIsNotNone(arred, texto)
            self.assertEqual(arred[5:], ["0.0000", "0.0001"], texto)
            self.assertIn("CUSTO_F9_B.md", [x for x in texto.splitlines() if x.startswith("Fora da conta")][0], texto)
            q = self.quadro()
            self.assertTrue(q["parcial"], q)
            self.assertIn("fora das fases", [f["fase"] for f in q["fases"]], q)
        print("AT-026 fora das fases (PASS 1 · FAIL 0)")

    def test_at026_controle_nome_comum_volta_as_fases(self):
        texto = self.frente("outra")
        rot = [c[0] for c in self.fecha(texto)]
        self.assertIn("outra", rot, texto)
        self.assertNotIn("fora das fases", rot, texto)
        self.assertNotIn("fora das fases", [f["fase"] for f in self.quadro()["fases"]])
        print("AT-026 controle (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT027Release(unittest.TestCase):
    """AT-027: a ordem de commitar as marcas está no Encerramento, fora do bloco da frente."""

    def test_at027_marcas_antes_do_bloco_da_frente(self):
        texto = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        enc = texto.split("\n## Encerramento (obrigatório)\n", 1)[1].split("\n### ", 1)[0]
        antes = enc.split("**Custo da frente (F41).**", 1)[0]
        frase = re.sub(r"\s+", " ", antes)
        self.assertIn("`sdd/traces/{F}.jsonl`", frase)
        self.assertRegex(frase, r"CUSTO_\{F\}\.md`[^.]*sdd/traces/\{F\}\.jsonl`, por nome")
        self.assertIn("somem com a pasta da frente", frase)
        # o bloco da frente não repete a ordem: cita o mesmo commit
        bloco = re.sub(r"\s+", " ", enc.split("**Custo da frente (F41).**", 1)[1])
        self.assertNotIn("sdd/traces/{F}.jsonl", bloco)
        print("AT-027 release (PASS 1 · FAIL 0)")

    def test_at027_commit_de_papel_leva_o_custo_e_as_marcas(self):
        """Raio de impacto da release (0b): o item 16 tem lista fechada e sai antes do Encerramento; ele tem de nomear o
        custo e as marcas, e o custo tem de ser gravado antes dele."""
        texto = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        item16 = re.sub(r"\s+", " ", texto.split("16. **Commit de papel.**", 1)[1].split("\n17. ", 1)[0])
        for nome in ("`sdd/reports/CUSTO_{F}.md`", "`sdd/traces/{F}.jsonl`", "`sdd/reports/CUSTO_FRENTE_<ID>.md`"):
            self.assertIn(nome, item16)
        self.assertRegex(item16, r"Antes dele, .*marca-fase\.sh fim release \{F\}.*custo-feature\.sh \{F\}")
        enc = re.sub(r"\s+", " ", texto.split("\n## Encerramento (obrigatório)\n", 1)[1].split("\n### ", 1)[0])
        self.assertIn("Antes do commit de papel (item 16)", enc)
        print("AT-027 commit de papel (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT029PrecoPessimista(unittest.TestCase):
    """AT-029: o gpt-6.1-sol entra na tabela pelo preço da faixa cara (prompt acima de 272 mil tokens), o pior caso."""

    URL = "https://developers.openai.com/api/docs/pricing"

    def linha(self, nome: str) -> list:
        for ln in (RAIZ / "sdd/precos" / nome).read_text(encoding="utf-8").splitlines():
            c = ln.split("\t")
            if not ln.startswith("#") and c[:2] == ["codex", "gpt-6.1-sol"]:
                return c
        self.fail("codex · gpt-6.1-sol fora de sdd/precos/%s" % nome)

    def test_at029_gpt_6_1_sol_no_pior_caso(self):
        if not (RAIZ / "sdd/precos").exists():
            self.skipTest("pacote sem sdd/precos")
        c = self.linha("precos.tsv")
        # padrão 2.00 / 10.00; acima de 272 mil tokens, entrada x2 e saída x1,5
        self.assertEqual([Decimal(c[2]), Decimal(c[3]), c[4]], [Decimal("4.00"), Decimal("15.00"), self.URL])
        self.assertRegex(c[5], r"^\d{4}-\d{2}-\d{2}$")
        c = self.linha("precos-cache.tsv")
        # cache lido 0.10 x2; gravação de 12 h (5.00) x2: a gravação mais cara da página
        self.assertEqual([Decimal(c[2]), Decimal(c[3]), c[4]], [Decimal("0.20"), Decimal("10.00"), self.URL])
        texto = (RAIZ / "sdd/precos/precos.tsv").read_text(encoding="utf-8")
        self.assertIn("pior caso", texto)
        print("AT-029 preço pessimista (PASS 1 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
