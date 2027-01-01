"""F41 — custo da frente (DEFINE_F41_CUSTO_DA_FRENTE: AT-001 a AT-010).

custo-feature.sh ganha: sub-linhas `↳ modelo <agente> · <modelo>` e `↳ arredondamento` em cada linha de custo, a linha
`Modelos sem preço:`, o aviso `⚠️ Sessão fora da pasta:`, a opção `--dir-sessoes <agente>=<pasta>`, os preços do
projeto em sdd/precos/ (por cima da tabela do registry) e o modo `--frente <ID> [--ficha <arquivo>]`, que soma os
CUSTO_<FEATURE>.md da frente num CUSTO_FRENTE_<ID>.md.

Tudo inventado: sessões, preços (US$ por milhão de tokens) e relatórios. Cada número esperado foi feito à mão:
  modelo-a e modelo-b: 100,05 entrada · 0 saída. 1000 tokens de entrada = 0,10005.
  Duas mensagens de 1000 tokens, uma de cada modelo, na fase define: linha 0,2001 (0,2001 exato);
  sub-linhas 0,1000 e 0,1000 (meio para o par, a regra do numero()); resíduo 0,2001 − 0,2000 = 0,0001.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from apoio import BASH, RAIZ, Sandbox

CUSTO = RAIZ / "sdd/bin/custo-feature.sh"
F = "F41_TESTE"
DINHEIRO = re.compile(r"^(-)?(≈)?(<)?(\d{1,12}(?:\.\d{1,12})?)( \+ n/d)?$")
FICHA = ("# F7 Sete\n\n## Objetivo\n\nSomar.\n\n## Benefícios\n\nVer.\n\n## Principais funções\n\n- somar\n\n"
         "## Diagnóstico\n\nHoje não se soma.\n\n## Decisões\n\n- nenhuma\n\n## Perguntas abertas\n\n## Prompt de início\n\n"
         "Abra a frente F7.\n")


def pasta_claude(raiz: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(raiz.resolve()).replace("\\", "/"))


def escrito(txt: str) -> Decimal:
    m = DINHEIRO.match(txt)
    if not m:
        return Decimal(0)
    v = Decimal(m.group(4))
    return -v if m.group(1) else v


def linhas(texto: str) -> list:
    """As linhas de tabela de 9 células, em ordem (rótulo, resto)."""
    out = []
    for ln in texto.splitlines():
        c = [x.strip() for x in ln.split("|")][1:-1]
        if len(c) == 9 and c[0] != "Fase" and not c[0].startswith("---"):
            out.append(c)
    return out


def tabela_n(texto: str, n: int) -> list:
    out = []
    for ln in texto.splitlines():
        c = [x.strip() for x in ln.split("|")][1:-1]
        if len(c) == n and not c[0].startswith("---"):
            out.append(c)
    return out


class Base(Sandbox):
    def setUp(self):
        super().setUp()
        self.raiz = self.repo("projeto")
        self.git(self.raiz, "checkout", "-q", "-b", "main")
        self.cc = self.tmp / "claude-config"
        (self.tmp / "codex-home" / "sessions").mkdir(parents=True)
        self.env = dict(self.env, CLAUDE_CONFIG_DIR=str(self.cc), CODEX_HOME=str(self.tmp / "codex-home"))
        self.precos = self.tmp / "precos"
        self.tabela_precos(self.precos, {"modelo-a": ("100.05", "0"), "modelo-b": ("100.05", "0")})
        self.n = 0

    # --- montagem ------------------------------------------------------------------------------------------------
    def tabela_precos(self, pasta: Path, modelos: dict, cache: dict | None = None) -> None:
        cab = "# teste\n"
        self.escreve(pasta, "precos.tsv", cab + "".join(
            "claude\t%s\t%s\t%s\thttps://example.com/p\t2026-12-04\n" % (m, a, b) for m, (a, b) in modelos.items()))
        self.escreve(pasta, "precos-cache.tsv", cab + "".join(
            "claude\t%s\t%s\t%s\thttps://example.com/p\t2026-12-04\n" % (m, a, b) for m, (a, b) in (cache or {}).items()))

    def marcas(self, *marcas) -> None:
        self.escreve(self.raiz, "sdd/traces/%s.jsonl" % F, "".join(
            json.dumps({"ts": "2026-12-04T%sZ" % h, "feature": F, "src": "fase", "evento": e, "fase": f}) + "\n"
            for h, e, f in marcas))

    def sessao(self, msgs, pasta: Path | None = None) -> Path:
        """msgs: (hora, modelo, entrada). Um turno às 09:59:00 abre a sessão."""
        destino = pasta or (self.cc / "projects" / pasta_claude(self.raiz))
        linhas_ = [json.dumps({"type": "user", "timestamp": "2026-12-04T09:59:00Z",
                               "message": {"role": "user", "content": "pedido"}})]
        for hora, modelo, entrada in msgs:
            self.n += 1
            linhas_.append(json.dumps({"type": "assistant", "timestamp": "2026-12-04T%sZ" % hora, "requestId": "r%d" % self.n,
                                       "message": {"id": "m%d" % self.n, "model": modelo, "usage": {
                                           "input_tokens": entrada, "output_tokens": 0}}}))
        self.escreve(destino, "s%d.jsonl" % self.n, "\n".join(linhas_) + "\n")
        return destino

    def custo(self, *args: str, precos: bool = True) -> tuple[int, str, str]:
        extra = ["--precos", str(self.precos)] if precos else []
        return self.roda([BASH, CUSTO, *args, *extra], self.raiz)

    def feature(self, *args: str, precos: bool = True) -> tuple[int, str, str]:
        return self.custo(F, "--saida", "-", *args, precos=precos)


# ======================================================================================================================
class AT004SubLinhas(Base):
    """AT-004 (e G09, S17): sub-linha por modelo e resíduo de arredondamento."""

    def setUp(self):
        super().setUp()
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.sessao([("10:01:00", "modelo-a", 1000), ("10:02:00", "modelo-b", 1000)])

    def test_at004_sub_linha_por_modelo_soma_a_linha_com_o_residuo(self):
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        t = linhas(out)
        rot = [c[0] for c in t]
        i = rot.index("define")
        self.assertEqual(t[i][7], "0.2001", out)
        subs = []
        for c in t[i + 1:]:
            if not c[0].startswith("↳"):
                break
            subs.append(c)
        nomes = [c[0] for c in subs]
        self.assertIn("↳ modelo claude · modelo-a", nomes, out)
        self.assertIn("↳ modelo claude · modelo-b", nomes, out)
        self.assertIn("↳ arredondamento", nomes, out)
        for col in (6, 7):
            self.assertEqual(sum((escrito(c[col]) for c in subs), Decimal(0)), escrito(t[i][col]), out)
        for col in (2, 3, 4, 5):   # tokens fecham sem resíduo
            self.assertEqual(sum(int(c[col]) for c in subs), int(t[i][col]), out)
        res = next(c for c in subs if c[0] == "↳ arredondamento")
        self.assertEqual(res[7], "0.0001", out)
        # as sub-linhas ficam fora do total
        total = next(c for c in t if c[0] == "**total**")
        self.assertEqual(total[7], "0.2001", out)
        print("AT-004 sub-linhas e resíduo (PASS 1 · FAIL 0)")

    def test_at004_sem_residuo_quando_fecha(self):
        self.tabela_precos(self.precos, {"modelo-a": ("100", "0"), "modelo-b": ("100", "0")})
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("↳ arredondamento", out)
        self.assertIn("↳ modelo claude · modelo-a", out)

    def test_at004_nome_de_modelo_fora_do_molde_vira_interrogacao(self):
        self.sessao([("10:03:00", "x|forjado\n| linha", 10)])
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("↳ modelo claude · ?", out)
        self.assertNotIn("forjado", out)


class AT005SemRegressao(unittest.TestCase):
    """AT-005: as suítes da F23 continuam verdes sem mudança."""

    def test_at005_suites_da_f23(self):
        env = {k: v for k, v in os.environ.items() if k not in ("SDD_TRACE", "SDD_TRACE_DIR")}
        r = subprocess.run([sys.executable, "-B", "-m", "unittest", "test_f23_custo", "test_f23b2_papeis",
                            "test_f23b3_revisao"], cwd=str(RAIZ / "tests"), env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=900)
        self.assertEqual(r.returncode, 0, r.stderr[-3000:])


class AT006Precos(Base):
    """AT-006: sdd/precos/ do projeto por cima da tabela do registry; a tabela real deste repositório."""

    def test_at006_preco_do_projeto_sem_precos(self):
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.sessao([("10:01:00", "modelo-a", 1000)])
        rc, out, _ = self.feature(precos=False)
        self.assertEqual(rc, 0, out)
        self.assertEqual(next(c for c in linhas(out) if c[0] == "define")[7], "n/d", out)
        self.tabela_precos(self.raiz / "sdd/precos", {"modelo-a": ("100.05", "0")})
        rc, out, _ = self.feature(precos=False)
        self.assertEqual(next(c for c in linhas(out) if c[0] == "define")[7], "0.1000", out)   # 0,10005 → meio para o par
        # com --precos, só a pasta dada (como antes da F41)
        vazio = self.tmp / "vazio"
        self.tabela_precos(vazio, {})
        rc, out, _ = self.roda([BASH, CUSTO, F, "--saida", "-", "--precos", str(vazio)], self.raiz)
        self.assertEqual(next(c for c in linhas(out) if c[0] == "define")[7], "n/d", out)
        print("AT-006 preço do projeto (PASS 1 · FAIL 0)")

    def test_at006_tabela_real_deste_repositorio(self):
        if not (RAIZ / "sdd/ROADMAP.md").exists():   # no pacote montado, nem a fila nem os preços do projeto vão
            self.assertFalse((RAIZ / "sdd/precos").exists())
            return
        modelos = {"claude-opus-5-6", "claude-sonnet-5-6", "claude-opus-5-5", "claude-sonnet-5-5", "claude-fable-5-2",
                   "claude-fable-5-1", "claude-opus-5", "claude-opus-4-8"}
        for nome in ("precos.tsv", "precos-cache.tsv"):
            texto = (RAIZ / "sdd/precos" / nome).read_text(encoding="utf-8")
            achados = set()
            for ln in texto.splitlines():
                if not ln.strip() or ln.startswith("#"):
                    continue
                c = ln.split("\t")
                self.assertEqual(len(c), 6, ln)
                if c[:2] == ["codex", "gpt-6.1-sol"]:   # F41 s4: pelo pior caso (AT-029 em test_f41_s4_fase_reservada)
                    continue
                self.assertEqual(c[0], "claude", ln)
                Decimal(c[2]), Decimal(c[3])
                self.assertEqual(c[4], "https://platform.claude.com/docs/en/about-claude/pricing", ln)
                self.assertRegex(c[5], r"^\d{4}-\d{2}-\d{2}$")
                achados.add(c[1])
            self.assertEqual(achados, modelos, nome)
            self.assertIn("claude-haiku-5-5", texto)    # fora, com o motivo no comentário
            self.assertIn("gpt-6.1-sol", texto)

    def test_at006_fora_do_pacote(self):
        entradas = re.search(r'SDD_ENTRADAS_PACOTE="([^"]*)"', (RAIZ / "bin/lib/versao.sh").read_text(encoding="utf-8"))
        self.assertNotIn("precos", entradas.group(1).split())
        self.assertNotIn("sdd/precos", (RAIZ / ".gitattributes").read_text(encoding="utf-8"))
        self.assertNotIn("sdd/precos/", (RAIZ / "MANIFEST.txt").read_text(encoding="utf-8"))
        cab = (RAIZ / "sdd/review/precos-cache.tsv").read_text(encoding="utf-8")
        self.assertIn("sdd/precos/", cab)


class AT007SemPreco(Base):
    """AT-007: a linha `Modelos sem preço:`; a release a transforma em CONCERNS."""

    def setUp(self):
        super().setUp()
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))

    def test_at007_nenhum(self):
        self.sessao([("10:01:00", "modelo-a", 1000)])
        rc, out, _ = self.feature()
        self.assertEqual(rc, 0, out)
        self.assertIn("Modelos sem preço: nenhum.", out)

    def test_at007_sessao_sem_preco(self):
        self.sessao([("10:01:00", "modelo-a", 1000), ("10:02:00", "modelo-z", 1000)])
        rc, out, _ = self.feature()
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"Modelos sem preço: 1 \(claude · modelo-z\) — .*sdd/precos/")
        print("AT-007 modelo sem preço (PASS 1 · FAIL 0)")

    def test_at007_revisao_por_assinatura_sem_preco(self):
        self.sessao([("10:01:00", "modelo-a", 1000)])
        rev = self.raiz / "sdd/reports/reviews/EXTERNAL_REVIEW_20261204-100500"
        self.escreve(rev, "META.txt", "docs_sdd: DEFINE_%s.md\nreviewer_engine: codex\nreviewer_modelo: gpt-x\n"
                                      "reviewer_custo: assinatura\nreviewer_tokens_entrada: 100\nreviewer_tokens_saida: 10\n"
                                      "reviewer_tokens_cache_lido: 0\nreviewer_tokens_cache_criado: 0\n" % F)
        rc, out, _ = self.feature()
        self.assertEqual(rc, 0, out)
        self.assertRegex(out, r"Modelos sem preço: 1 \(codex · gpt-x\)")
        self.assertIn("↳ modelo codex · gpt-x", out)

    def test_at007_release_concerns(self):
        rel = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        trecho = rel[rel.index("Modelos sem preço"):][:600]
        self.assertIn("CONCERNS", trecho)
        self.assertIn("sdd/precos/", trecho)


class AT008SessaoForaDaPasta(Base):
    """AT-008: fase marcada sem mensagem ⇒ aviso claro, exit igual."""

    def test_at008_aviso(self):
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"),
                    ("10:20:00", "inicio", "build"), ("10:30:00", "fim", "build"))
        rc, out, _ = self.feature()
        self.assertEqual(rc, 0, out)
        ln = next((x for x in out.splitlines() if x.startswith("⚠️ Sessão fora da pasta:")), "")
        for trecho in ("define", "build", "pasta dela", "--dir-sessoes claude="):
            self.assertIn(trecho, ln, out)
        print("AT-008 aviso de sessão fora da pasta (PASS 1 · FAIL 0)")

    def test_at008_sem_aviso_com_sessao(self):
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.sessao([("10:01:00", "modelo-a", 1000)])
        rc, out, _ = self.feature()
        self.assertEqual(rc, 0, out)
        self.assertNotIn("Sessão fora da pasta", out)


class AT009DirSessoes(Base):
    """AT-009: --dir-sessoes leva o --dir do leitor até o custo."""

    def setUp(self):
        super().setUp()
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.outra = self.sessao([("10:01:00", "modelo-a", 1000)], pasta=self.tmp / "sessoes-de-outra-pasta")

    def test_at009_pasta_apontada(self):
        rc, out, _ = self.feature()
        self.assertIn("Sessão fora da pasta", out)
        rc, out, err = self.feature("--dir-sessoes", "claude=%s" % self.outra)
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(next(c for c in linhas(out) if c[0] == "define")[2], "1000", out)
        self.assertNotIn("Sessão fora da pasta", out)
        self.assertNotIn(str(self.outra), out)
        self.assertNotIn("sessoes-de-outra-pasta", out)
        self.assertIn("pasta apontada à mão", out)
        print("AT-009 --dir-sessoes (PASS 1 · FAIL 0)")

    def test_at009_invalidos(self):
        casos = ((("claude",), "<agente>=<pasta>"), (("naoexiste=%s" % self.outra,), "sem leitor"),
                 (("claude=%s" % (self.tmp / "nao-existe"),), "não existe"),
                 (("claude=%s" % self.outra, "--dir-sessoes", "claude=%s" % self.outra), "duas vezes"))
        for caso, causa in casos:
            rc, out, err = self.feature("--dir-sessoes", *caso)
            self.assertEqual(rc, 64, "%s: %s" % (caso, out + err))
            self.assertIn("--dir-sessoes", err, caso)
            self.assertIn(causa, err, caso)
        rc, out, err = self.custo("--frente", "F7", "--dir-sessoes", "claude=%s" % self.outra)
        self.assertEqual(rc, 64, out + err)
        self.assertIn("só no modo feature", err)


# ======================================================================================================================
def custo_md(feature: str, total: list, modelos: list, sem_preco: str | None = "nenhum.") -> str:
    """Um CUSTO_<FEATURE>.md no molde que o custo-feature.sh grava. total e cada modelo: 6 valores (4 tokens, pago,
    nominal); modelos: (rótulo, valores)."""
    def ln(rot, v, exe="1", tempo="0h00m01s"):
        return "| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (rot, exe, v[0], v[1], v[2], v[3], v[4], v[5], tempo)
    corpo = ["# Custo — %s" % feature, "", "> x", "",
             "| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|", ln("build", total)]
    corpo += [ln(r, v, "—", "—") for r, v in modelos]
    corpo += [ln("sem fase", ["0"] * 4 + ["0.0000", "0.0000"], "0"), ln("revisão", ["0"] * 4 + ["0.0000", "0.0000"], "0"),
              ln("**total**", total), "", "Fora da conta: 0."]
    if sem_preco is not None:
        corpo.append("Modelos sem preço: %s" % sem_preco)
    return "\n".join(corpo) + "\n"


class Frente(Base):
    def setUp(self):
        super().setUp()
        self.fila("formato: 1\n\n## F7 Sete\n- features: F7_A, F7_B, F7_C\n")

    def fila(self, texto: str) -> None:
        self.escreve(self.raiz, "sdd/ROADMAP.md", texto)
        self.commit(self.raiz, "fila")

    def relatorio(self, feature: str, texto: str) -> None:
        self.escreve(self.raiz, "sdd/reports/CUSTO_%s.md" % feature, texto)

    def frente(self, *args: str) -> tuple[int, str, str]:
        return self.roda([BASH, CUSTO, "--frente", *args], self.raiz)


class AT001Frente(Frente):
    """AT-001: total da frente, por feature e por modelo; as linhas por modelo fecham com o total."""

    def test_at001_soma(self):
        self.relatorio("F7_A", custo_md("F7_A", ["1000", "10", "500", "5", "0.0000", "0.2001"], [
            ("↳ modelo claude · modelo-a", ["600", "6", "300", "3", "0.0000", "0.1000"]),
            ("↳ modelo claude · modelo-b", ["400", "4", "200", "2", "0.0000", "0.1000"]),
            ("↳ arredondamento", ["0", "0", "0", "0", "0.0000", "0.0001"])]))
        self.relatorio("F7_B", custo_md("F7_B", ["2000", "20", "0", "0", "1.5000", "1.5000"], [
            ("↳ modelo openrouter · q/m", ["2000", "20", "0", "0", "1.5000", "1.5000"])]))
        rc, out, err = self.frente("F7")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("RESULTADO: MEDIDO", out)
        arq = self.raiz / "sdd/reports/CUSTO_FRENTE_F7.md"
        self.assertTrue(arq.exists())
        texto = arq.read_text(encoding="utf-8")
        feats = {c[0]: c[1:] for c in tabela_n(texto, 7) if c[0].startswith("F7_")}
        self.assertEqual(feats["F7_A"], ["1000", "10", "500", "5", "0.0000", "0.2001"])
        self.assertEqual(feats["F7_B"], ["2000", "20", "0", "0", "1.5000", "1.5000"])
        mods = {(c[0], c[1]): c[2:] for c in tabela_n(texto, 8) if c[0] not in ("Agente",)}
        self.assertEqual(mods[("claude", "modelo-a")], ["600", "6", "300", "3", "0.0000", "0.1000"])
        self.assertEqual(mods[("openrouter", "q/m")], ["2000", "20", "0", "0", "1.5000", "1.5000"])
        self.assertEqual(mods[("—", "arredondamento")][5], "0.0001")
        tot = mods[("**total**", "")]
        self.assertEqual(tot[:4], ["3000", "30", "500", "5"])
        self.assertEqual(tot[5], "1.7001 + n/d")   # F7_C sem relatório
        soma = sum((escrito(v[5]) for k, v in mods.items() if k[0] != "**total**"), Decimal(0))
        self.assertEqual(soma, escrito(tot[5]))
        print("AT-001 total da frente (PASS 1 · FAIL 0)")

    def test_at001_saida_traco_nao_grava(self):
        self.relatorio("F7_A", custo_md("F7_A", ["1", "1", "0", "0", "0.0000", "0.0001"], [
            ("↳ modelo claude · modelo-a", ["1", "1", "0", "0", "0.0000", "0.0001"])]))
        rc, out, _ = self.frente("F7", "--saida", "-")
        self.assertEqual(rc, 0, out)
        self.assertFalse((self.raiz / "sdd/reports/CUSTO_FRENTE_F7.md").exists())


class AT002Lacunas(Frente):
    """AT-002: sem relatório e n/d nunca viram zero; relatório anterior à F41 entra sem modelo."""

    def test_at002_formas(self):
        self.relatorio("F7_A", custo_md("F7_A", ["10", "1", "0", "0", "n/d", "≈1.5000 + n/d"], [
            ("↳ modelo claude · modelo-a", ["10", "1", "0", "0", "n/d", "≈1.5000 + n/d"])]))
        self.relatorio("F7_B", custo_md("F7_B", ["5", "0", "0", "0", "0.0000", "<0.000001"], [], sem_preco=None))
        rc, out, err = self.frente("F7")
        self.assertEqual(rc, 0, out + err)
        texto = (self.raiz / "sdd/reports/CUSTO_FRENTE_F7.md").read_text(encoding="utf-8")
        feats = {c[0]: c[1:] for c in tabela_n(texto, 7) if c[0].startswith("F7_")}
        self.assertEqual(feats["F7_C"][4:], ["n/d", "n/d"])
        self.assertEqual(feats["F7_B"][5], "<0.000001")
        mods = {(c[0], c[1]): c[2:] for c in tabela_n(texto, 8)}
        self.assertEqual(mods[("—", "sem modelo")][0], "5")
        tot = mods[("**total**", "")]
        self.assertTrue(tot[4].endswith("+ n/d") and tot[5].endswith("+ n/d"), tot)
        self.assertEqual(escrito(tot[5]), Decimal("1.500001"))   # <0.000001 conta pelo teto, nunca zero
        self.assertIn("Features sem relatório: 1 (F7_C)", texto)
        print("AT-002 lacunas (PASS 1 · FAIL 0)")

    def test_at002_nome_que_a_fila_aceita_e_o_custo_nao(self):
        # revisão R2 (N1): a fila aceita "/" e nome longo (NOME do roadmap.sh); o custo não acha relatório para eles,
        # e a feature entra como sem relatório (n/d), nunca some da frente
        longo = "F7_" + "x" * 90
        self.fila("formato: 1\n\n## F7 Sete\n- features: F7_A, F7/S2, %s\n" % longo)
        self.relatorio("F7_A", custo_md("F7_A", ["10", "1", "0", "0", "0.0000", "0.0010"], [
            ("↳ modelo claude · modelo-a", ["10", "1", "0", "0", "0.0000", "0.0010"])]))
        rc, out, err = self.frente("F7")
        self.assertEqual(rc, 0, out + err)
        texto = (self.raiz / "sdd/reports/CUSTO_FRENTE_F7.md").read_text(encoding="utf-8")
        self.assertIn("Features sem relatório: 2 (F7/S2, %s)" % longo, texto)
        feats = {c[0]: c[1:] for c in tabela_n(texto, 7)}
        self.assertEqual(feats["F7/S2"][4:], ["n/d", "n/d"])
        tot = {(c[0], c[1]): c[2:] for c in tabela_n(texto, 8)}[("**total**", "")]
        self.assertEqual(tot[5], "0.0010 + n/d")
        print("AT-002 nome fora do molde do custo (PASS 1 · FAIL 0)")

    def test_at002_linha_forjada_e_ignorada(self):
        md = custo_md("F7_A", ["10", "1", "0", "0", "0.0000", "0.0010"], [
            ("↳ modelo claude · modelo-a", ["10", "1", "0", "0", "0.0000", "0.0010"])])
        md = md.replace("| sem fase |", "| ↳ modelo claude · x | y | — | 999 | 0 | 0 | 0 | 0.0000 | 9.0000 | — |\n"
                                       "| ↳ modelo claude · bom | — | abc | 0 | 0 | 0 | 0.0000 | 9.0000 | — |\n| sem fase |")
        self.relatorio("F7_A", md)
        rc, out, err = self.frente("F7", "--saida", "-")
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("9.0000", out)
        self.assertNotIn("999", out)
        self.assertIn("fora do molde", out)


class AT003Recusas(Frente):
    """AT-003: ID inválido, frente fora da fila, fila ilegível ⇒ 64; nenhum relatório ⇒ 2; nada gravado."""

    def test_at003(self):
        for args, rc_esperado, trecho in ((["F7;rm"], 64, "inválid"), (["F9"], 64, "F9"), (["F7"], 2, "SEM DADOS")):
            rc, out, err = self.frente(*args)
            self.assertEqual(rc, rc_esperado, "%s: %s" % (args, out + err))
            self.assertIn(trecho, out + err, args)
        self.fila("formato: 1\n\n## F7 Sete\n- features: F7_A, F7_A\n")   # a fila reprova a repetida (G10)
        self.relatorio("F7_A", custo_md("F7_A", ["1"] * 4 + ["0.0000", "0.0001"], []))
        rc, out, err = self.frente("F7")
        self.assertEqual(rc, 64, out + err)
        self.assertIn("roadmap.sh", out + err)
        sem_fila = self.repo("sem-fila")
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F7"], sem_fila)
        self.assertEqual(rc, 64, out + err)
        self.assertFalse(list((self.raiz / "sdd/reports").glob("CUSTO_FRENTE_*")))
        print("AT-003 recusas (PASS 1 · FAIL 0)")


class AT010Ficha(Frente):
    """AT-010: a linha da ficha só no Diagnóstico, substituída; o quadro não muda; a regra nas skills e na doc."""

    def json_quadro(self) -> str:
        rc, out, err = self.roda([BASH, RAIZ / "sdd/bin/roadmap.sh", "quadro", "--json"], self.raiz)
        self.assertEqual(rc, 0, err)
        d = json.loads(out)
        return json.dumps(d["frentes"], sort_keys=True)

    def test_at010_ficha(self):
        self.escreve(self.raiz, "sdd/frentes/F7.md", FICHA)
        self.commit(self.raiz, "ficha")
        antes = self.json_quadro()
        copia = self.escreve(self.tmp, "ficha.md", FICHA)
        self.relatorio("F7_A", custo_md("F7_A", ["1"] * 4 + ["0.0000", "0.5000"], [
            ("↳ modelo claude · modelo-a", ["1"] * 4 + ["0.0000", "0.5000"])]))
        for _ in range(2):
            rc, out, err = self.frente("F7", "--ficha", str(copia))
            self.assertEqual(rc, 0, out + err)
        self.relatorio("F7_B", custo_md("F7_B", ["1"] * 4 + ["0.0000", "0.2500"], [
            ("↳ modelo claude · modelo-a", ["1"] * 4 + ["0.0000", "0.2500"])]))
        rc, out, err = self.frente("F7", "--ficha", str(copia))
        texto = copia.read_text(encoding="utf-8")
        custo = [x for x in texto.splitlines() if x.startswith("- Custo da frente")]
        self.assertEqual(len(custo), 1, texto)
        self.assertIn("0.7500", custo[0])
        self.assertIn("2 de 3", custo[0])
        diag = texto[texto.index("## Diagnóstico"):texto.index("## Decisões")]
        self.assertIn(custo[0], diag)
        self.assertIn("Hoje não se soma.", diag)
        rc, out, err = self.roda([BASH, RAIZ / "sdd/bin/roadmap.sh", "ficha", "--checar", str(copia)], self.raiz)
        self.assertEqual(rc, 0, out + err)
        shutil.copy(str(copia), str(self.raiz / "sdd/frentes/F7.md"))
        self.commit(self.raiz, "ficha com custo")
        self.assertEqual(self.json_quadro(), antes)
        print("AT-010 ficha (PASS 1 · FAIL 0)")

    def test_at010_ficha_sem_diagnostico(self):
        copia = self.escreve(self.tmp, "ficha.md", FICHA.replace("## Diagnóstico", "## Outra"))
        self.relatorio("F7_A", custo_md("F7_A", ["1"] * 4 + ["0.0000", "0.5000"], []))
        rc, out, err = self.frente("F7", "--ficha", str(copia))
        self.assertEqual(rc, 64, out + err)
        self.assertIn("## Diagnóstico", err)
        self.assertNotIn("Custo da frente", copia.read_text(encoding="utf-8"))
        self.assertFalse((self.raiz / "sdd/reports/CUSTO_FRENTE_F7.md").exists())

    def test_at010_textos(self):
        regra = {".agents/skills/sdd-new-session/SKILL.md": "sessão aberta na pasta",
                 ".agents/skills/sdd-release/SKILL.md": "sessão aberta na pasta",
                 "sdd/templates/fragments/MARCA_FASE.md": "sessão aberta na pasta",
                 "docs/pt-BR/adversarial-review.md": "sessão aberta na pasta",
                 "docs/adversarial-review.md": "session opened in"}
        for rel, trecho in regra.items():
            self.assertIn(trecho, (RAIZ / rel).read_text(encoding="utf-8"), rel)
        rel = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        for trecho in ("custo-feature.sh --frente", "--ficha", "roadmap-gravar.sh ficha"):
            self.assertIn(trecho, rel)
        for doc in ("docs/adversarial-review.md", "docs/pt-BR/adversarial-review.md"):
            t = (RAIZ / doc).read_text(encoding="utf-8")
            for trecho in ("--frente", "--dir-sessoes", "sdd/precos/", "↳ modelo"):
                self.assertIn(trecho, t, doc)
        # s1: o total ficava só no repositório. s3 (decisão do Roberto, 05/12/2026): o publicador lê o CUSTO_FRENTE só
        # com roadmap.publicar_custo: sim (AT-019 e AT-020 em test_f41_s3_custo_no_quadro.py)
        pub = (RAIZ / "sdd/bin/roadmap-publicar.sh").read_text(encoding="utf-8")
        self.assertIn('if custo_estado != "sim":', pub)


class S2Arredondamento(Base):
    """F41S2: o `**total**` também fecha com as linhas escritas (G09 no nível do total) e sub-linha toda zerada não
    sai. Conta feita à mão: 1000 tokens de modelo-a = 0,10005, que se escreve 0.1000 (meio para o par). Uma mensagem
    em define e outra em design: as fases escrevem 0.1000 e 0.1000; o total exato 0,2001 se escreve 0.2001; a
    diferença 0.0001 vai para a `↳ arredondamento` do total."""

    def setUp(self):
        super().setUp()
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"),
                    ("10:20:00", "inicio", "design"), ("10:30:00", "fim", "design"))
        self.sessao([("10:01:00", "modelo-a", 1000), ("10:21:00", "modelo-a", 1000)])

    def test_s2_total_fecha_com_as_linhas_escritas(self):
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        t = linhas(out)
        rot = [c[0] for c in t]
        i = rot.index("**total**")
        self.assertEqual(t[i][7], "0.2001", out)
        self.assertEqual(t[i + 1][0], "↳ arredondamento", out)
        self.assertEqual(t[i + 1][7], "0.0001", out)
        partes = [c for c in t if c[0] in ("define", "design", "sem fase", "revisão")] + [t[i + 1]]
        for col in (6, 7):
            self.assertEqual(sum((escrito(c[col]) for c in partes), Decimal(0)), escrito(t[i][col]), out)
        print("F41S2 total fecha com as linhas escritas (PASS 1 · FAIL 0)")

    def test_s2_frente_sem_sem_modelo_nem_fora_da_conta(self):
        rc, out, err = self.custo(F)   # grava sdd/reports/CUSTO_F41_TESTE.md
        self.assertEqual(rc, 0, out + err)
        self.escreve(self.raiz, "sdd/ROADMAP.md", "formato: 1\n\n## F7 Sete\n- features: %s\n" % F)
        self.commit(self.raiz, "fila")
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F7", "--saida", "-"], self.raiz)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("Fora da conta: 0.", out)
        self.assertNotIn("sem modelo", out)
        mods = {(c[0], c[1]): c[2:] for c in tabela_n(out, 8)}
        self.assertEqual(mods[("**total**", "")][5], "0.2001", out)
        print("F41S2 frente sem sem modelo (PASS 1 · FAIL 0)")

    def test_s2_sub_linha_zerada_nao_sai(self):
        self.sessao([("10:02:00", "<synthetic>", 0)])
        rc, out, err = self.feature()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("↳ modelo claude · ?", out)
        self.assertIn("↳ modelo claude · modelo-a", out)
        print("F41S2 sub-linha zerada não sai (PASS 1 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
