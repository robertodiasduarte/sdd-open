"""F41 s3 — custo no quadro (DEFINE_F41_CUSTO_DA_FRENTE: AT-013 a AT-021 e AT-023; o AT-022 são as suítes antigas).

custo-feature.sh ganha `--regenerar` (relatório antigo refeito com os preços de hoje e a pasta das sessões da frente;
sem marca, `sem divisão por fase`; revisão e voltas do gate mantidas do anterior quando não há como medir de novo), a
seção `## Por fase` no `--frente` e o modo `--quadro <arquivo>` (o objeto `custo` em JSON). O roadmap-publicar.sh
acrescenta esse objeto a cada frente só com `roadmap.publicar_custo: sim`; sem o slot, o envio é o de hoje e sai uma
linha de aviso. As marcas de fase (sdd/traces/) passam a ir para o git.

Números feitos à mão, com os preços de fixture do test_f41_custo_da_frente (100,05 por milhão de tokens de entrada):
1000 tokens = 0,10005, escrito 0.1000; duas mensagens (modelo-a e modelo-b) = 0.2001, sub-linhas 0.1000 + 0.1000 e
`↳ arredondamento` 0.0001.
"""
from __future__ import annotations

import json
import subprocess
import unittest
from decimal import Decimal
from pathlib import Path

from apoio import BASH, RAIZ
import test_f33_roadmap
from test_f41_custo_da_frente import Base, F, escrito, linhas, tabela_n

CUSTO = str(RAIZ / "sdd/bin/custo-feature.sh")
PUBLICAR = str(RAIZ / "sdd/bin/roadmap-publicar.sh")
ROADMAP = str(RAIZ / "sdd/bin/roadmap.sh")


def ln9(rot, v, exe="1", tempo="0h00m01s"):
    return "| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % ((rot, exe) + tuple(v) + (tempo,))


def relatorio(feature: str, corpo: list, rodape: list) -> str:
    return "\n".join(["# Custo — %s" % feature, "", "> Gerado por `sdd/bin/custo-feature.sh` em 2026-11-01 10:00 UTC.",
                      "", "| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ "
                      "| Tempo ativo |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"] + corpo + [""] + rodape) + "\n"


REV = ln9("revisão", ["500", "50", "0", "0", "0.0300", "0.7000 + n/d"], "3", "0h10m00s")
REV_SUB = [ln9("↳ modelo openrouter · q/m", ["500", "50", "0", "0", "0.0300", "0.0300"], "—", "—"),
           ln9("↳ modelo codex · gpt-x", ["0", "0", "0", "0", "0.0000", "n/d"], "—", "—"),
           ln9("↳ arredondamento", ["0", "0", "0", "0", "0.0000", "0.6700"], "—", "—")]
VOLTAS = "Voltas do Verify Gate: 4 (verde na 2ª)."


def antigo(feature: str = F) -> str:
    """Um relatório anterior à F41: fases sem modelo, nominal n/d nas sessões, revisão com valor."""
    return relatorio(feature, [
        ln9("define", ["10", "20", "30", "40", "0.0000", "n/d"]),
        ln9("sem fase", ["0", "0", "0", "0", "0.0000", "n/d"], "0"),
        REV] + REV_SUB + [
        ln9("**total**", ["510", "70", "30", "40", "0.0300", "0.7000 + n/d"], "4")],
        [VOLTAS, "Leitores de sessão: claude LIDO.", "Fora da conta: 0.", "Modelos sem preço: nenhum."])


class Regenerar(Base):
    def setUp(self):
        super().setUp()
        self.outra = self.tmp / "sessoes-da-frente"
        self.outra.mkdir()
        self.arq = self.raiz / "sdd" / "reports" / ("CUSTO_%s.md" % F)
        self.escreve(self.raiz, "sdd/reports/CUSTO_%s.md" % F, antigo())

    def regenerar(self, *extra: str) -> tuple[int, str, str]:
        return self.custo(F, "--regenerar", "--dir-sessoes", "claude=%s" % self.outra, *extra)


# ======================================================================================================================
class AT013Regenerar(Regenerar):
    """AT-013: com marca, por fase; sem marca, `sem divisão por fase`; só a pasta apontada conta."""

    def test_at013_com_marca_por_fase_so_a_pasta_apontada(self):
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.sessao([("10:01:00", "modelo-a", 1000), ("10:02:00", "modelo-b", 1000)], pasta=self.outra)
        self.sessao([("10:03:00", "modelo-a", 1000)])   # pasta padrão (a da sessão atual): nunca entra
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        t = linhas(self.arq.read_text(encoding="utf-8"))
        rot = [c[0] for c in t]
        self.assertEqual(t[rot.index("define")][7], "0.2001", t)
        self.assertIn("↳ modelo claude · modelo-a", rot)
        self.assertNotIn("sem divisão por fase", rot)
        print("AT-013 com marca (PASS 1 · FAIL 0)")

    def test_at013_sem_marca_sem_divisao_por_fase(self):
        self.sessao([("08:01:00", "modelo-a", 1000), ("23:02:00", "modelo-b", 1000)], pasta=self.outra)
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        texto = self.arq.read_text(encoding="utf-8")
        t = linhas(texto)
        rot = [c[0] for c in t]
        i = rot.index("sem divisão por fase")
        self.assertEqual(t[i][7], "0.2001", texto)
        self.assertEqual(t[i + 1][0], "↳ modelo claude · modelo-a", texto)
        self.assertNotIn("define", rot)
        self.assertNotIn("sem fase", rot)
        self.assertIn("Sem marca de fase:", texto)
        self.assertNotIn(str(self.outra), texto)   # a pasta apontada nunca vai para o relatório
        print("AT-013 sem marca (PASS 1 · FAIL 0)")


class AT014NadaLido(Regenerar):
    """AT-014: sem mensagem lida, o relatório anterior fica byte a byte."""

    def test_at014_pasta_vazia_mantem_o_anterior(self):
        antes = self.arq.read_bytes()
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 2, out + err)
        self.assertIn("SEM DADOS", out)
        self.assertIn("relatório anterior foi mantido", out)
        self.assertEqual(self.arq.read_bytes(), antes)
        print("AT-014 pasta vazia (PASS 1 · FAIL 0)")

    def test_at014_nada_na_janela_das_marcas(self):
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        self.sessao([("15:00:00", "modelo-a", 1000)], pasta=self.outra)
        antes = self.arq.read_bytes()
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 2, out + err)
        self.assertEqual(self.arq.read_bytes(), antes)
        print("AT-014 fora da janela (PASS 1 · FAIL 0)")


class AT015Mantido(Regenerar):
    """AT-015: sem META, a revisão (e as voltas do gate, sem volta no trace) vêm do relatório anterior."""

    def test_at015_revisao_e_voltas_copiadas_e_somadas(self):
        self.sessao([("08:01:00", "modelo-a", 1000), ("08:02:00", "modelo-b", 1000)], pasta=self.outra)
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        texto = self.arq.read_text(encoding="utf-8")
        for linha in [REV] + REV_SUB + [VOLTAS]:
            self.assertIn(linha, texto.splitlines())
        self.assertIn("Mantido do relatório anterior: revisão, voltas do Verify Gate.", texto)
        t = linhas(texto)
        tot = [c for c in t if c[0] == "**total**"][0]
        self.assertEqual(tot[2], "2500", texto)   # 1000 + 1000 das sessões + 500 da revisão copiada
        self.assertEqual(escrito(tot[7]), Decimal("0.2001") + Decimal("0.7000"), texto)
        self.assertTrue(tot[7].endswith("+ n/d"), texto)
        self.assertEqual(tot[6], "0.0300", texto)
        # o --frente desse relatório fecha sem `sem modelo`
        self.escreve(self.raiz, "sdd/ROADMAP.md", "formato: 1\n\n## F7 Sete\n- features: %s\n" % F)
        self.commit(self.raiz, "fila")
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F7", "--saida", "-"], self.raiz)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("Fora da conta: 0.", out)
        self.assertNotIn("sem modelo", out)
        print("AT-015 revisão mantida (PASS 1 · FAIL 0)")

    def test_at015_volta_do_trace_vence_a_copiada(self):
        self.escreve(self.raiz, "sdd/traces/%s.jsonl" % F, json.dumps(
            {"ts": "2026-12-04T08:00:00Z", "feature": F, "src": "verify-gate", "kind": "test", "exit": 0}) + "\n")
        self.sessao([("08:01:00", "modelo-a", 1000)], pasta=self.outra)
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        texto = self.arq.read_text(encoding="utf-8")
        self.assertIn("Voltas do Verify Gate: 1 (verde na 1ª).", texto)
        self.assertNotIn(VOLTAS, texto)
        self.assertIn("Mantido do relatório anterior: revisão.", texto)
        print("AT-015 voltas do trace (PASS 1 · FAIL 0)")


class AT016Recusas(Regenerar):
    """AT-016: --regenerar sem pasta apontada, sem relatório ou com --saida ⇒ 64, nada gravado."""

    def test_at016_recusas(self):
        self.sessao([("08:01:00", "modelo-a", 1000)], pasta=self.outra)
        antes = self.arq.read_bytes()
        rc, out, err = self.custo(F, "--regenerar")
        self.assertEqual(rc, 64, out + err)
        self.assertIn("--dir-sessoes", err)
        rc, out, err = self.regenerar("--saida", "-")
        self.assertEqual(rc, 64, out + err)
        self.assertEqual(self.arq.read_bytes(), antes)
        self.arq.unlink()
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 64, out + err)
        self.assertFalse(self.arq.exists())
        print("AT-016 recusas (PASS 3 · FAIL 0)")


class AT023Idempotente(Regenerar):
    """AT-023 (G10): duas rodadas dão o mesmo relatório, salvo a linha da data."""

    def test_at023_duas_vezes_mesmo_relatorio(self):
        self.sessao([("08:01:00", "modelo-a", 1000), ("08:02:00", "modelo-b", 1000)], pasta=self.outra)
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        um = [l for l in self.arq.read_text(encoding="utf-8").splitlines() if not l.startswith("> Gerado")]
        rc, out, err = self.regenerar()
        self.assertEqual(rc, 0, out + err)
        dois = [l for l in self.arq.read_text(encoding="utf-8").splitlines() if not l.startswith("> Gerado")]
        self.assertEqual(um, dois)
        print("AT-023 idempotente (PASS 1 · FAIL 0)")


# ======================================================================================================================
class AT017MarcasNoGit(unittest.TestCase):
    """AT-017: as marcas no git do SDD Open, na release, e fora do pacote."""

    def test_at017_nao_ignorado(self):
        # Sem .git (cópia do git archive, como no Verify Gate) só o check-ignore fica de fora: ele precisa do repositório.
        if (RAIZ / ".git").exists():
            r = subprocess.run(["git", "-C", str(RAIZ), "check-ignore", "-q", "sdd/traces/F99_X.jsonl"])
            self.assertEqual(r.returncode, 1)
        attrs = (RAIZ / ".gitattributes").read_text(encoding="utf-8")
        self.assertIn("sdd/** export-ignore", attrs.splitlines())
        self.assertNotIn("sdd/traces -export-ignore", attrs)
        skill = (RAIZ / ".agents/skills/sdd-release/SKILL.md").read_text(encoding="utf-8")
        fecho = skill[skill.index("## Encerramento"):]
        self.assertIn("sdd/traces/{F}.jsonl", fecho)
        print("AT-017 marcas no git (PASS 1 · FAIL 0)")


# ======================================================================================================================
def feature_nova(feature: str) -> str:
    """Relatório da s2: fases com modelo e arredondamento, e resíduo sob o total."""
    return relatorio(feature, [
        ln9("define", ["100", "0", "0", "0", "0.0000", "0.2001"]),
        ln9("↳ modelo claude · modelo-a", ["50", "0", "0", "0", "0.0000", "0.1000"], "—", "—"),
        ln9("↳ modelo claude · modelo-b", ["50", "0", "0", "0", "0.0000", "0.1000"], "—", "—"),
        ln9("↳ arredondamento", ["0", "0", "0", "0", "0.0000", "0.0001"], "—", "—"),
        ln9("build", ["200", "0", "0", "0", "0.0000", "0.1000"]),
        ln9("↳ modelo claude · modelo-a", ["200", "0", "0", "0", "0.0000", "0.1000"], "—", "—"),
        ln9("↳ papel avaliador · modelo-a", ["5", "0", "0", "0", "0.0000", "0.0500"]),
        ln9("sem fase", ["0", "0", "0", "0", "0.0000", "0.0000"], "0"),
        ln9("revisão", ["10", "0", "0", "0", "0.0100", "0.0100"]),
        ln9("↳ modelo openrouter · q/m", ["10", "0", "0", "0", "0.0100", "0.0100"], "—", "—"),
        ln9("**total**", ["310", "0", "0", "0", "0.0100", "0.3102"]),
        ln9("↳ arredondamento", ["0", "0", "0", "0", "0.0000", "0.0001"], "—", "—")],
        ["Fora da conta: 0.", "Modelos sem preço: nenhum."])


def feature_velha(feature: str) -> str:
    return relatorio(feature, [ln9("define", ["7", "0", "0", "0", "0.0000", "0.5000"]),
                               ln9("sem fase", ["0", "0", "0", "0", "0.0000", "0.0000"], "0"),
                               ln9("revisão", ["0", "0", "0", "0", "0.0000", "0.0000"], "0"),
                               ln9("**total**", ["7", "0", "0", "0", "0.0000", "0.5000"])], ["Fora da conta: 0."])


class AT018PorFase(Base):
    """AT-018 (G09): `## Por fase` fecha por fase, até o total, e com o `## Por modelo`."""

    def setUp(self):
        super().setUp()
        self.escreve(self.raiz, "sdd/ROADMAP.md", "formato: 1\n\n## F7 Sete\n- features: F7_A, F7_B, F7_C\n")
        self.commit(self.raiz, "fila")
        self.escreve(self.raiz, "sdd/reports/CUSTO_F7_A.md", feature_nova("F7_A"))
        self.escreve(self.raiz, "sdd/reports/CUSTO_F7_B.md", feature_velha("F7_B"))

    def secao(self, texto: str, titulo: str) -> list:
        parte = texto.split("## %s\n" % titulo, 1)[1].split("\n## ", 1)[0]
        return [c for c in tabela_n(parte, 7)[1:]] if titulo == "Por fase" else tabela_n(parte, 8)[1:]

    def test_at018_por_fase_fecha(self):
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F7", "--saida", "-"], self.raiz)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("## Por fase", out)
        fase = self.secao(out, "Por fase")
        topo = [c for c in fase if not c[0].startswith("↳") and c[0] != "**total**"]
        self.assertEqual([c[0] for c in topo], ["define", "build", "sem fase", "revisão", "arredondamento"], out)
        self.assertEqual({c[0]: c[6] for c in topo}["define"], "0.7001", out)   # 0.2001 + 0.5000
        total = [c for c in fase if c[0] == "**total**"][0]
        self.assertTrue(total[6].endswith("+ n/d"), out)   # F7_C sem relatório
        # fases + arredondamento = total
        for col in (5, 6):
            self.assertEqual(sum((escrito(c[col]) for c in topo), Decimal(0)), escrito(total[col]), out)
        # cada fase: modelos + arredondamento = fase
        i = 0
        while i < len(fase):
            c = fase[i]
            if c[0].startswith("↳") or c[0] == "**total**":
                i += 1
                continue
            subs = []
            j = i + 1
            while j < len(fase) and fase[j][0].startswith("↳"):
                subs.append(fase[j])
                j += 1
            zerada = all(x in ("0", "0.0000") for x in c[1:])
            if c[0] != "arredondamento" and not zerada:
                self.assertTrue(subs, "fase %s sem sub-linha\n%s" % (c[0], out))
                for col in (5, 6):
                    self.assertEqual(sum((escrito(s[col]) for s in subs), Decimal(0)), escrito(c[col]),
                                     "fase %s col %d\n%s" % (c[0], col, out))
            i = j
        self.assertIn("↳ modelo — · sem modelo", [c[0] for c in fase], out)   # a fase da F7_B
        self.assertNotIn("↳ papel avaliador · modelo-a", [c[0] for c in fase])
        mod_total = [c for c in self.secao(out, "Por modelo") if c[0] == "**total**"][0]
        self.assertEqual(total[1:], mod_total[2:], out)
        print("AT-018 por fase (PASS 1 · FAIL 0)")

    def test_at018_total_so_nd_igual_nas_duas_secoes(self):
        """Revisão R2 (rodada 1 da s3): define n/d e as outras linhas 0.0000 não podem virar `0.0000 + n/d` só no
        ## Por fase; o --quadro aceita o relatório."""
        self.escreve(self.raiz, "sdd/ROADMAP.md", "formato: 1\n\n## F8 Oito\n- features: F8_A\n")
        self.commit(self.raiz, "fila 8")
        self.escreve(self.raiz, "sdd/reports/CUSTO_F8_A.md", relatorio("F8_A", [
            ln9("define", ["7", "0", "0", "0", "n/d", "n/d"]),
            ln9("sem fase", ["0", "0", "0", "0", "0.0000", "0.0000"], "0"),
            ln9("revisão", ["0", "0", "0", "0", "0.0000", "0.0000"], "0"),
            ln9("**total**", ["7", "0", "0", "0", "n/d", "n/d"])], ["Fora da conta: 0."]))
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F8"], self.raiz)
        self.assertEqual(rc, 0, out + err)
        texto = (self.raiz / "sdd/reports/CUSTO_FRENTE_F8.md").read_text(encoding="utf-8")
        fase = [c for c in self.secao(texto, "Por fase") if c[0] == "**total**"][0]
        mod = [c for c in self.secao(texto, "Por modelo") if c[0] == "**total**"][0]
        self.assertEqual(fase[1:], mod[2:], texto)
        rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(self.raiz / "sdd/reports/CUSTO_FRENTE_F8.md")], self.raiz)
        self.assertEqual(rc, 0, out + err)
        print("AT-018 total só n/d (PASS 1 · FAIL 0)")


# ======================================================================================================================
class Quadro(test_f33_roadmap.Base):
    def setUp(self):
        super().setUp()
        self.fila("formato: 1\n\n## F1 Um\n- features: F1_UM\n\n## F2 Dois\n- features: F2_DOIS\n")
        self.escreve(self.r, "sdd/reports/CUSTO_F1_UM.md", feature_nova("F1_UM"))
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F1"], self.r)
        self.assertEqual(rc, 0, out + err)
        self.commit(self.r, "custo")
        self.saida = self.tmp / "enviado.json"

    def slot(self, custo: str | None) -> None:
        texto = "project:\n  default_branch: main\nroadmap:\n  publicar_cmd: \"cat > '%s'\"\n" % self.saida.as_posix()
        if custo is not None:
            texto += "  publicar_custo: %s\n" % custo
        self.escreve(self.r, "sdd/config.yaml", texto)

    def publica(self) -> tuple[int, str]:
        rc, out, err = self.roda([BASH, PUBLICAR], self.r)
        return rc, out + err

    def quadro(self) -> bytes:
        r = subprocess.run([BASH, ROADMAP, "quadro", "--json"], cwd=str(self.r), stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, env=self.env)
        return r.stdout


class AT019Ligado(Quadro):
    """AT-019: com `sim`, cada frente leva `custo` (objeto ou null), lido do commit da fila."""

    def test_at019_custo_no_json(self):
        self.slot("sim")
        texto_frente = (self.r / "sdd/reports/CUSTO_FRENTE_F1.md").read_text(encoding="utf-8")
        # mudança na pasta, sem commit: não entra
        (self.r / "sdd/reports/CUSTO_FRENTE_F1.md").write_text(texto_frente.replace("0.3102", "9.9999"),
                                                                 encoding="utf-8")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        doc = json.loads(self.saida.read_text(encoding="utf-8"))
        por_id = {f["id"]: f for f in doc["frentes"]}
        self.assertIsNone(por_id["F2"]["custo"])
        c = por_id["F1"]["custo"]
        self.assertEqual(c["total"]["nominal"], {"texto": "0.3102", "valor": "0.3102", "nd": False})
        self.assertEqual(c["total"]["entrada"], 310)
        self.assertEqual(c["features"], {"com_relatorio": 1, "total": 1})
        self.assertFalse(c["parcial"])
        fases = {f["fase"]: f for f in c["fases"]}
        self.assertEqual(fases["define"]["nominal"]["texto"], "0.2001")
        self.assertEqual({(m["agente"], m["modelo"]) for m in fases["define"]["modelos"] if m["agente"] != "—"},
                         {("claude", "modelo-a"), ("claude", "modelo-b")})
        self.assertIn(("openrouter", "q/m"), {(m["agente"], m["modelo"]) for m in c["modelos"]})
        self.assertNotIn("9.9999", json.dumps(doc))
        self.assertNotIn(str(self.r), json.dumps(doc))
        print("AT-019 custo no JSON (PASS 1 · FAIL 0)")

    def test_at019_git_config_liga(self):
        self.slot(None)
        self.git(self.r, "config", "--local", "sdd.quadro-publicar-custo", "sim")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        doc = json.loads(self.saida.read_text(encoding="utf-8"))
        self.assertIsNotNone(doc["frentes"][0]["custo"])
        self.assertNotIn("ℹ️  custo:", out)
        print("AT-019 git config (PASS 1 · FAIL 0)")


class AT020Desligado(Quadro):
    """AT-020: ausente ⇒ bytes de hoje e a linha de aviso; `nao` ⇒ bytes de hoje, sem a linha."""

    def test_at020_ausente(self):
        self.slot(None)
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.saida.read_bytes(), self.quadro())
        avisos = [l for l in out.splitlines() if l.startswith("ℹ️  custo:")]
        self.assertEqual(len(avisos), 1, out)
        self.assertIn("publicar_custo: sim", avisos[0])
        self.assertIn("quanto o projeto gastou", avisos[0])
        print("AT-020 ausente (PASS 1 · FAIL 0)")

    def test_at020_nao(self):
        self.slot("nao")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.saida.read_bytes(), self.quadro())
        self.assertNotIn("custo:", out)
        print("AT-020 nao (PASS 1 · FAIL 0)")


class AT021Recusas(Quadro):
    """AT-021: célula fora do molde ⇒ null; valor estranho no slot ⇒ desligado com aviso; n/d nunca vira zero."""

    def test_at021_celula_forjada(self):
        p = self.r / "sdd/reports/CUSTO_FRENTE_F1.md"
        p.write_text(p.read_text(encoding="utf-8").replace("| 0.3102 |", "| 1e9 |", 1), encoding="utf-8")
        self.commit(self.r, "forjado")
        self.slot("sim")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        doc = json.loads(self.saida.read_text(encoding="utf-8"))
        self.assertIsNone(doc["frentes"][0]["custo"])
        rc2, out2, err2 = self.roda([BASH, CUSTO, "--quadro", str(p)], self.r)
        self.assertEqual(rc2, 2, out2 + err2)
        self.assertEqual(out2.strip(), "")
        print("AT-021 célula forjada (PASS 1 · FAIL 0)")

    def test_at021_linha_estragada_some(self):
        """Revisão R1 (rodada 1): linha de tabela que perde o `|` não pode sumir em silêncio do custo publicado."""
        p = self.r / "sdd/reports/CUSTO_FRENTE_F1.md"
        texto = p.read_text(encoding="utf-8")
        for alvo in ("| openrouter | q/m |", "| build |", "| ↳ modelo claude · modelo-b |", "| F1_UM |",
                     "| sem fase |", "| sem fase  |"):   # revisão R1 da rodada 2: linha que vale zero também
            q = self.tmp / ("estragado-%d.md" % len(alvo))
            linhas_ = texto.splitlines(True)
            k = next(i for i, l in enumerate(linhas_) if l.startswith(alvo.replace("  |", " |")))
            linhas_[k] = (" " + linhas_[k]) if len(alvo) % 2 else linhas_[k][1:]   # espaço antes do |, ou sem o |
            q.write_text("".join(linhas_), encoding="utf-8")
            rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(q)], self.r)
            self.assertEqual(rc, 2, "%s: %s" % (alvo, out + err))
            self.assertEqual(out.strip(), "", alvo)
        print("AT-021 linha estragada (PASS 6 · FAIL 0)")

    def test_at021_linha_que_imita_cabecalho(self):
        """Revisão R1 (rodada 3): linha que imita o cabeçalho ou o separador não escapa da conferência."""
        p = self.r / "sdd/reports/CUSTO_FRENTE_F1.md"
        texto = p.read_text(encoding="utf-8")
        linhas_ = texto.splitlines(True)
        k = next(i for i, l in enumerate(linhas_) if l.startswith("| sem fase |"))
        casos = {"fase": "| Fase | 0 | 0 | 0 | 0 | 1e9 | 0.0000 |\n",
                 "separador": "|---| 1e9 | 0 | 0 | 0 | 0.0000 | 0.0000 |\n",
                 "cabeçalho repetido": "| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |\n"}
        for nome, linha in casos.items():
            q = self.tmp / ("imita-%d.md" % len(linha))
            q.write_text("".join(linhas_[:k] + [linha] + linhas_[k + 1:]), encoding="utf-8")
            rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(q)], self.r)
            self.assertEqual(rc, 2, "%s: %s" % (nome, out + err))
            self.assertEqual(out.strip(), "", nome)
        print("AT-021 linha que imita o cabeçalho (PASS 3 · FAIL 0)")

    def test_at021_linha_fora_da_forma_ou_tabela_partida(self):
        """Revisão R1 e N1 (rodada 4): texto depois do último `|`, espaço a mais ou linha em branco no meio da tabela."""
        p = self.r / "sdd/reports/CUSTO_FRENTE_F1.md"
        linhas_ = p.read_text(encoding="utf-8").splitlines(True)
        k = next(i for i, l in enumerate(linhas_) if l.startswith("| build |"))
        casos = {"coluna depois do |": linhas_[:k] + [linhas_[k].rstrip("\n") + " 1e9\n"] + linhas_[k + 1:],
                 "espaço a mais": linhas_[:k] + [linhas_[k].replace("| build |", "| build  |", 1)] + linhas_[k + 1:],
                 "linha em branco": linhas_[:k] + ["\n"] + linhas_[k:]}
        for nome, ls in casos.items():
            q = self.tmp / ("forma-%d.md" % len(nome))
            q.write_text("".join(ls), encoding="utf-8")
            rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(q)], self.r)
            self.assertEqual(rc, 2, "%s: %s" % (nome, out + err))
            self.assertEqual(out.strip(), "", nome)
        print("AT-021 linha fora da forma (PASS 3 · FAIL 0)")

    def test_at019_sem_modelo_so_na_fase_e_parcial(self):
        """Revisão R2 (rodada 3): sub-linha `sem modelo` numa fase marca o custo como parcial."""
        p = self.r / "sdd/reports/CUSTO_FRENTE_F1.md"
        texto = p.read_text(encoding="utf-8")
        rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(p)], self.r)
        self.assertEqual(rc, 0, out + err)
        self.assertFalse(json.loads(out)["parcial"], "o molde da classe deveria ser inteiro")
        q = self.tmp / "sem-modelo-na-fase.md"
        q.write_text(texto.replace("| ↳ modelo claude · modelo-b |", "| ↳ modelo — · sem modelo |", 1),
                     encoding="utf-8")
        rc, out, err = self.roda([BASH, CUSTO, "--quadro", str(q)], self.r)
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(json.loads(out)["parcial"])
        print("AT-019 sem modelo só na fase (PASS 1 · FAIL 0)")

    def test_at021_valor_estranho(self):
        self.slot("talvez")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.saida.read_bytes(), self.quadro())
        self.assertIn("publicar_custo", out)
        self.assertIn("AVISO", out)
        self.assertNotIn("talvez", out)
        print("AT-021 valor estranho (PASS 1 · FAIL 0)")

    def test_at021_nd_nunca_zero(self):
        self.escreve(self.r, "sdd/reports/CUSTO_F2_DOIS.md", relatorio("F2_DOIS", [
            ln9("define", ["7", "0", "0", "0", "n/d", "n/d"]),
            ln9("↳ modelo codex · gpt-x", ["7", "0", "0", "0", "n/d", "n/d"], "—", "—"),
            ln9("**total**", ["7", "0", "0", "0", "n/d", "n/d"])], ["Fora da conta: 0."]))
        rc, out, err = self.roda([BASH, CUSTO, "--frente", "F2"], self.r)
        self.assertEqual(rc, 0, out + err)
        self.commit(self.r, "f2")
        self.slot("sim")
        rc, out = self.publica()
        self.assertEqual(rc, 0, out)
        c = {f["id"]: f for f in json.loads(self.saida.read_text(encoding="utf-8"))["frentes"]}["F2"]["custo"]
        self.assertEqual(c["total"]["nominal"], {"texto": "n/d", "valor": None, "nd": True})
        self.assertTrue(c["parcial"])
        print("AT-021 n/d (PASS 1 · FAIL 0)")


if __name__ == "__main__":
    unittest.main()
