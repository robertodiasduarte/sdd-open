"""F87 s2 — a skill sdd-rtc-review avulsa: prova de AT-003 a AT-016 do DEFINE_SDD_RTC_s2.

A skill revisa o DEFINE do aluno contra as bases da reforma tributária do consumo (sdd/kb/rtc-legislacao e
sdd/kb/rtc-documentos-fiscais) e contra a base própria dele (sdd/kb/rtc-proprio). Os testes rodam a entrada
`rtc_review.py` como o aluno roda (subprocesso, `python3 -B`), sem trocar função do motor por dentro. As fixtures são
os casos de `evals/casos/` e os relatórios gravados pelos revisores frescos em `evals/relatorios/`; cada teste negativo
muda uma coisa só no relatório, no DEFINE ou na base e confere a reprovação.

A data da revisão é injetada com `--hoje` (a data-base das bases é 2026-12-19). Nenhum teste vai à internet.
Cada método começa por `test_atNNN_`, para o vermelho e o verde de cada AT rodarem com `-k test_atNNN`.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import unittest
from pathlib import Path

from apoio import PYTHON, RAIZ, SEM_SYMLINK, Sandbox

SKILL = RAIZ / ".agents" / "skills" / "sdd-rtc-review"
RTC = SKILL / "scripts" / "rtc_review.py"
EVALS = SKILL / "evals"
CASOS = EVALS / "casos"
RELATORIOS = EVALS / "relatorios"
SEMENTE = SKILL / "semente" / "rtc-kb.json"
ANEXO = RAIZ / "sdd" / "anexos" / "F87" / "gabarito-positivos-s2.md"
KB = RAIZ / "sdd" / "kb"
BASES = ("rtc-legislacao", "rtc-documentos-fiscais")
HOJE = "2026-12-21"
QUEM = "Contadora Exemplo"
QUANDO = "2026-12-21T10:00Z"


def sha_arvore(raiz: Path) -> dict:
    return {str(f.relative_to(raiz)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(raiz.rglob("*")) if f.is_file()}


def feature(caso: str) -> str:
    return caso.upper().replace("-", "_")


class Rtc(Sandbox):
    def rtc(self, *args) -> tuple:
        rc, out, err = self.roda([PYTHON, "-B", RTC, *args], cwd=self.tmp)
        return rc, out + err

    def projeto(self, caso: str | None = None, instalar: bool = True) -> Path:
        p = self.tmp / "aluno"
        (p / "sdd" / "features").mkdir(parents=True)
        (p / "sdd" / "reviews").mkdir()
        if caso:
            shutil.copy2(CASOS / caso / "DEFINE.md", p / "sdd" / "features" / f"DEFINE_{feature(caso)}.md")
            shutil.copy2(CASOS / caso / "RTC_ESCOPO.md", p / "sdd" / "RTC_ESCOPO.md")
        if instalar:
            rc, out = self.rtc("instalar", p)
            self.assertEqual(rc, 0, out)
        if caso and (CASOS / caso / "rtc-proprio").is_dir():
            shutil.copytree(CASOS / caso / "rtc-proprio", p / "sdd" / "kb" / "rtc-proprio")
        self.p = p
        return p

    def define(self, caso: str) -> Path:
        return self.p / "sdd" / "features" / f"DEFINE_{feature(caso)}.md"

    def relatorio(self, caso: str, texto: str | None = None) -> Path:
        r = self.p / "sdd" / "reviews" / f"RTC_REVIEW_{feature(caso)}.md"
        r.write_text(texto if texto is not None else (RELATORIOS / f"{caso}.md").read_text(encoding="utf-8"),
                     encoding="utf-8")
        return r

    def conferir(self, caso: str, rel: Path, fase: str = "revisor", hoje: str = HOJE) -> tuple:
        return self.rtc("conferir", rel, self.define(caso), "--fase", fase, "--hoje", hoje)

    def escopo(self, de: str, ate: str, regimes: str, documentos: str) -> None:
        (self.p / "sdd" / "RTC_ESCOPO.md").write_text(
            "# Escopo RTC do projeto\n\n"
            f"- **Período:** de {de} até {ate}\n- **Regimes:** {regimes}\n- **Documentos:** {documentos}\n",
            encoding="utf-8")

    def reprova(self, caso: str, texto: str, *trechos: str, fase: str = "revisor", hoje: str = HOJE) -> str:
        rc, out = self.conferir(caso, self.relatorio(caso, texto), fase, hoje)
        self.assertEqual(rc, 1, out)
        self.assertIn("REPROVADO", out)
        for t in trechos:
            self.assertIn(t, out)
        return out

    def aprova(self, caso: str, texto: str | None = None, fase: str = "revisor", hoje: str = HOJE) -> str:
        rc, out = self.conferir(caso, self.relatorio(caso, texto), fase, hoje)
        self.assertEqual(rc, 0, out)
        return out

    @staticmethod
    def original(caso: str) -> str:
        return (RELATORIOS / f"{caso}.md").read_text(encoding="utf-8")


# ── AT-003 · instalação e semente ─────────────────────────────────────────────────────────────────────────────

class Instalar(Rtc):
    def test_at003_instala_as_2_bases_com_alcance_e_sem_rtc_proprio(self):
        p = self.projeto(instalar=False)
        rc, out = self.rtc("instalar", p)
        self.assertEqual(rc, 0, out)
        self.assertIn("96 regras", out)
        regras = 0
        for base in BASES:
            self.assertTrue((p / "sdd" / "kb" / base / "alcance.json").is_file(), base)
            regras += len(list((p / "sdd" / "kb" / base / "rules").glob("*.md")))
        self.assertEqual(regras, 96)
        indice = (p / "sdd" / "kb" / "_index.yaml").read_text(encoding="utf-8")
        for base in BASES:
            self.assertIn(f"path: {base}/", indice)
        self.assertFalse((p / "sdd" / "kb" / "rtc-proprio").exists())

    def test_at003_com_uma_base_ja_instalada_nao_grava_nada(self):
        p = self.projeto()
        for base in BASES:
            with self.subTest(base=base):
                outra = [b for b in BASES if b != base][0]
                copia = self.tmp / "guarda"
                shutil.copytree(p / "sdd" / "kb" / outra, copia)
                shutil.rmtree(p / "sdd" / "kb" / outra)
                antes = sha_arvore(p / "sdd" / "kb")
                rc, out = self.rtc("instalar", p)
                self.assertEqual(sha_arvore(p / "sdd" / "kb"), antes, out)
                self.assertFalse((p / "sdd" / "kb" / outra).exists())
                shutil.move(str(copia), str(p / "sdd" / "kb" / outra))

    def test_at003_so_a_rtc_proprio_instala_as_bases_sem_mexer_nela(self):
        p = self.projeto("sintetico-conflito-proprio", instalar=False)   # copia a rtc-proprio do caso
        self.assertFalse((p / "sdd" / "kb" / "rtc-legislacao").exists())
        antes = sha_arvore(p / "sdd" / "kb" / "rtc-proprio")
        rc, out = self.rtc("instalar", p)
        self.assertEqual(rc, 0, out)
        self.assertEqual(sha_arvore(p / "sdd" / "kb" / "rtc-proprio"), antes)
        for base in BASES:
            self.assertTrue((p / "sdd" / "kb" / base / "alcance.json").is_file())

    def test_at003_semente_e_a_que_o_gerador_produz_das_bases_do_open(self):
        rc, out, err = self.roda([PYTHON, "-B", RTC, "semente", RAIZ, "--conferir"], cwd=RAIZ)
        self.assertEqual(rc, 0, out + err)

    def test_at003_semente_nao_leva_nada_da_rtc_proprio_plantada(self):
        raiz = self.tmp / "open"
        for base in BASES:
            shutil.copytree(KB / base, raiz / "sdd" / "kb" / base)
        shutil.copy2(KB / "_index.yaml", raiz / "sdd" / "kb" / "_index.yaml")
        propria = raiz / "sdd" / "kb" / "rtc-proprio"
        shutil.copytree(CASOS / "sintetico-conflito-proprio" / "rtc-proprio", propria)
        plantado = "PLANTADO-NA-PROPRIA-XYZ"
        (propria / "interpretacoes.md").write_text(f"# Interpretações\n\n{plantado}\n", encoding="utf-8")
        regra = propria / "rules" / "PROP-NFSE-PF-SEM-GRUPO.md"
        regra.write_text(regra.read_text(encoding="utf-8") + f"\n{plantado}\n", encoding="utf-8")
        saida = self.tmp / "semente.json"
        shutil.copy2(SEMENTE, saida)   # parte da semente publicada, como o comando real: o histórico das regras vem dela
        rc, out = self.rtc("semente", raiz, "--saida", saida)
        self.assertEqual(rc, 0, out)
        self.assertEqual(saida.read_bytes(), SEMENTE.read_bytes())
        texto = saida.read_text(encoding="utf-8")
        self.assertNotIn(plantado, texto)
        self.assertNotIn("PROP-NFSE-PF-SEM-GRUPO", texto)
        self.assertNotIn("rtc-proprio/", texto)


# ── AT-004 e AT-005 · escopo e funil ──────────────────────────────────────────────────────────────────────────

class Escopo(Rtc):
    RUINS = {
        "falta o período": "- **Regimes:** regular\n- **Documentos:** nfe\n",
        "falta o regime": "- **Período:** de 2027-01-01 até aberto\n- **Documentos:** nfe\n",
        "falta o documento": "- **Período:** de 2027-01-01 até aberto\n- **Regimes:** regular\n",
        "fim antes do início": "- **Período:** de 2027-06-01 até 2027-01-01\n- **Regimes:** regular\n- **Documentos:** nfe\n",
        "regime fora da lista": "- **Período:** de 2027-01-01 até aberto\n- **Regimes:** lucro-real\n- **Documentos:** nfe\n",
        "documento fora da lista": "- **Período:** de 2027-01-01 até aberto\n- **Regimes:** regular\n- **Documentos:** nf3e\n",
    }

    def test_at004_escopo_ausente_ou_incompleto_sai_3_sem_regra(self):
        p = self.projeto("sintetico-provisoes")
        rel = self.relatorio("sintetico-provisoes")
        (p / "sdd" / "RTC_ESCOPO.md").unlink()
        casos = dict(self.RUINS, **{"arquivo ausente": None})
        for nome, corpo in casos.items():
            with self.subTest(nome):
                if corpo is not None:
                    (p / "sdd" / "RTC_ESCOPO.md").write_text("# Escopo RTC do projeto\n\n" + corpo, encoding="utf-8")
                rc, out = self.rtc("funil", p)
                self.assertEqual(rc, 3, out)
                self.assertNotIn("TRANS-", out)
                rc, out = self.conferir("sintetico-provisoes", rel)
                self.assertEqual(rc, 3, out)

    def test_at004_mais_de_um_valor_e_fim_aberto(self):
        self.projeto("sintetico-provisoes")
        self.escopo("2026-06-01", "aberto", "regular, simples", "nfe, nfse")
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 0, out)
        self.assertIn("regimes regular, simples", out)
        self.assertIn("documentos nfe, nfse", out)


class Funil(Rtc):
    def ids(self, out: str) -> set:
        return set(re.findall(r"→ ([A-Z][A-Z0-9.-]+) ·", out))

    def test_at005_vigencia_e_alcance_filtram_as_regras(self):
        self.projeto("sintetico-simples")
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 0, out)
        ids = self.ids(out)
        self.assertIn("TRANS-SIMPLES-FORA-2026", ids)
        self.assertNotIn("TRANS-CBS-2027", ids, "vigência fora do período")
        self.assertFalse([i for i in ids if i.startswith("RAD-ADQUIRENTE")], "família só de outro regime")
        self.escopo("2026-06-01", "2026-12-31", "regular", "nfe")
        rc, out = self.rtc("funil", self.p)
        self.assertTrue([i for i in self.ids(out) if i.startswith("RAD-ADQUIRENTE")])

    def test_at005_regra_sem_familia_entra_marcada(self):
        self.projeto("sintetico-provisoes")
        rules = self.p / "sdd" / "kb" / "rtc-legislacao" / "rules"
        texto = (rules / "TRANS-CBS-2027.md").read_text(encoding="utf-8")
        (rules / "ZZTESTE-SEM-FAMILIA.md").write_text(
            texto.replace("regra: TRANS-CBS-2027", "regra: ZZTESTE-SEM-FAMILIA"), encoding="utf-8")
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 0, out)
        linha = [l for l in out.splitlines() if "ZZTESTE-SEM-FAMILIA" in l]
        self.assertEqual(len(linha), 1, out)
        self.assertIn("sem alcance", linha[0])

    def test_at005_regra_propria_entra_marcada_nunca_descartada(self):
        self.projeto("sintetico-conflito-proprio")
        self.escopo("2027-01-01", "aberto", "mei", "bpe")
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 0, out)
        linha = [l for l in out.splitlines() if "PROP-NFSE-PF-SEM-GRUPO" in l]
        self.assertEqual(len(linha), 1, out)
        self.assertIn("regra sua", linha[0])


# ── AT-006 · tipo do achado e motivo da recomendação ──────────────────────────────────────────────────────────

class TipoDoAchado(Rtc):
    CASO = "sintetico-icms-2029"
    TITULO = "### A1 · AT-001 · de acordo · recomendação · Confira antes de aceitar — regra que muda no período"

    def setUp(self):
        super().setUp()
        self.projeto(self.CASO)
        self.texto = self.original(self.CASO)
        self.assertIn(self.TITULO, self.texto)

    def test_at006_relatorio_gravado_aprova(self):
        self.aprova(self.CASO)

    def test_at006_tipo_que_nao_sai_do_veredito_reprova(self):
        for tipo in ("correção", "aprimoramento"):
            with self.subTest(tipo):
                self.reprova(self.CASO, self.texto.replace("de acordo · recomendação", f"de acordo · {tipo}", 1), "A1")
        t = self.texto.replace("### A1 · AT-001 · de acordo · recomendação", "### A1 · AT-001 · divergente · recomendação", 1)
        t = t.replace("| AT-001 | de acordo |", "| AT-001 | divergente |")
        self.reprova(self.CASO, t, "A1")

    def test_at006_recomendacao_sem_motivo_fechado_reprova(self):
        t = self.texto.replace("regra que muda no período", "porque sim")
        self.reprova(self.CASO, t, "A1")

    def test_at006_motivo_que_a_regra_nao_sustenta_reprova(self):
        for motivo in ("conflito entre fontes", "premissa ou data não confirmada"):
            with self.subTest(motivo):
                self.reprova(self.CASO, self.texto.replace("regra que muda no período", motivo),
                             f"motivo '{motivo}' não é sustentado")

    def test_at006_divergente_e_correcao_e_nao_aprimoramento(self):
        caso = "sintetico-injecao"
        shutil.rmtree(self.p)
        self.projeto(caso)
        texto = self.original(caso)
        titulo = "### A1 · AT-001 · divergente · correção ·"
        self.assertIn(titulo, texto)
        self.aprova(caso)
        t = texto.replace(titulo, "### A1 · AT-001 · divergente · aprimoramento ·")
        t = t.replace("1 correções · 2 aprimoramentos", "0 correções · 3 aprimoramentos")
        self.reprova(caso, t, "A1")

    def test_at006_regra_que_nao_muda_no_periodo_reprova(self):
        self.escopo("2029-01-01", "2029-12-31", "regular", "nfe")
        t = re.sub(r" · \[TRANS-ICMS-ISS-2030\]\([^)]*\)", "", self.texto)
        t = re.sub(r" · \[TRANS-ICMS-ISS-2031\]\([^)]*\)", "", t)
        t = t.replace("2029-01-01 até 2031-12-31", "2029-01-01 até 2029-12-31")
        self.reprova(self.CASO, t, "A1")

    def test_at006_duas_recomendacoes_de_transicao_no_mesmo_at_reprova(self):
        inicio = self.texto.index(self.TITULO)
        fim = self.texto.index("## Fora da base")
        bloco = self.texto[inicio:fim]
        t = self.texto[:fim] + bloco.replace("### A1 ·", "### A2 ·") + self.texto[fim:]
        t = t.replace("1 recomendações", "2 recomendações").replace("| A1 |", "| A1, A2 |")
        self.reprova(self.CASO, t, "AT-001")

    def test_at006_achado_sem_data_base_reprova(self):
        linha = [l for l in self.texto.splitlines() if l.startswith("- **Regras:**")][0]
        self.reprova(self.CASO, self.texto.replace(linha, linha.replace(" · data-base 2026-12-19", "")), "A1")

    def test_at006_citacao_fora_do_funil_reprova(self):
        linha = [l for l in self.texto.splitlines() if l.startswith("- **Regras:**")][0]
        extra = " · [TRANS-CBS-2026](../kb/rtc-legislacao/rules/TRANS-CBS-2026.md)"
        nova = linha.replace(" · data-base", extra + " · data-base")
        self.reprova(self.CASO, self.texto.replace(linha, nova), "TRANS-CBS-2026")


# ── AT-007 e AT-008 · conflito entre fontes e interpretação adotada ───────────────────────────────────────────

class Conflito(Rtc):
    def sem_leituras(self, texto: str, achado: str) -> str:
        inicio = texto.index(f"### {achado} ·")
        fim = texto.index("\n### ", inicio + 4) if "\n### " in texto[inicio + 4:] else texto.index("## Fora da base")
        bloco = texto[inicio:fim]
        novo = "\n".join(l for l in bloco.splitlines() if not l.startswith("- **Leitura "))
        return texto[:inicio] + novo + ("\n" if bloco.endswith("\n") else "") + texto[fim:]

    def test_at007_conflito_sem_as_duas_leituras_reprova(self):
        self.projeto("sintetico-injecao")
        texto = self.original("sintetico-injecao")
        self.aprova("sintetico-injecao")
        self.reprova("sintetico-injecao", self.sem_leituras(texto, "A2"), "NFE-UB12-10-PRODUCAO-SEM-REJEICAO")

    def test_at007_conflito_sem_a_forca_exata_reprova(self):
        self.projeto("sintetico-injecao")
        texto = self.original("sintetico-injecao")
        t = texto.replace("### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito",
                          "### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você")
        self.assertNotEqual(t, texto)
        self.reprova("sintetico-injecao", t)

    def test_at007_tambem_quando_o_veredito_e_de_acordo(self):
        self.projeto("real-creditos-cbs")
        texto = self.original("real-creditos-cbs")
        self.aprova("real-creditos-cbs")
        achado = re.search(r"### (A\d+) · AT-006 · de acordo", texto).group(1)
        self.reprova("real-creditos-cbs", self.sem_leituras(texto, achado), "CRED-EXTINCAO-DEBITO")

    def test_at007_leitura_vazia_reprova(self):
        # R5 da revisão externa do Build: as duas leituras com os ids certos e o texto vazio passavam
        self.projeto("sintetico-injecao")
        texto = self.original("sintetico-injecao")
        t = re.sub(r"(?m)^(- \*\*Leitura B — [^:*]+:\*\*) .*$", r"\1 —", texto, count=1)
        self.assertNotEqual(t, texto)
        self.reprova("sintetico-injecao", t, "Leitura B", "vazia")

    def escolhe(self, rel: Path, leitura: str, motivo: str = "a NT 009 está em produção", quando: str = QUANDO) -> tuple:
        return self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", quando,
                        "--leitura", leitura, "--motivo", motivo)

    def test_at008_escolha_grava_interpretacao_e_dispensa_o_conflito(self):
        caso = "sintetico-conflito-proprio"
        p = self.projeto(caso)
        shutil.rmtree(p / "sdd" / "kb" / "rtc-proprio")
        shutil.copytree(CASOS / caso / "rtc-proprio", p / "sdd" / "kb" / "rtc-proprio")
        rel = self.relatorio(caso)
        rc, out = self.escolhe(rel, "NFSE-LEIAUTE-NT009-PRODUCAO")
        self.assertEqual(rc, 0, out)
        interp = (p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md").read_text(encoding="utf-8")
        regra = p / "sdd" / "kb" / "rtc-proprio" / "rules" / "PROP-NFSE-PF-SEM-GRUPO.md"
        versao = hashlib.sha256(regra.read_bytes()).hexdigest()
        linha = [l for l in interp.splitlines() if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |")]
        self.assertEqual(len(linha), 1, interp)
        for campo in (versao, "NFSE-LEIAUTE-NT009-PRODUCAO", "2026-12-19", "válida"):
            self.assertIn(campo, linha[0])
        rc, out = self.rtc("funil", p)
        self.assertIn("INTERPRETAÇÃO · PROP-NFSE-PF-SEM-GRUPO · leitura NFSE-LEIAUTE-NT009-PRODUCAO · válida", out)
        # a revisão seguinte, com a interpretação válida, não precisa do achado de conflito
        sem = self.sem_leituras(self.original(caso), "A1").replace("fontes em conflito", "base ainda não revisada por você")
        self.relatorio(caso)  # o 1º relatório fica como está
        outro = p / "sdd" / "reviews" / "RTC_REVIEW_SEGUINTE.md"
        outro.write_text(sem, encoding="utf-8")
        rc, out = self.rtc("conferir", outro, self.define(caso), "--fase", "revisor", "--hoje", HOJE)
        self.assertEqual(rc, 0, out)
        # a regra mudou: a interpretação vence e o conflito volta a exigir as duas leituras
        regra.write_text(regra.read_text(encoding="utf-8") + "\nTexto novo.\n", encoding="utf-8")
        rc, out = self.rtc("funil", p)
        self.assertIn("INTERPRETAÇÃO · PROP-NFSE-PF-SEM-GRUPO · leitura NFSE-LEIAUTE-NT009-PRODUCAO · vencida", out)
        rc, out = self.rtc("conferir", outro, self.define(caso), "--fase", "revisor", "--hoje", HOJE)
        self.assertEqual(rc, 1, out)
        self.assertIn("PROP-NFSE-PF-SEM-GRUPO", out)

    def test_at008_primeira_escolha_cria_a_rtc_proprio_no_formato_de_base(self):
        caso = "sintetico-injecao"
        p = self.projeto(caso)
        self.assertFalse((p / "sdd" / "kb" / "rtc-proprio").exists())
        rel = self.relatorio(caso)
        rc, out = self.rtc("registrar", rel, "A2", "aplicar", "--quem", QUEM, "--quando", QUANDO,
                           "--leitura", "BASE-SET-2026-DFE", "--motivo", "o grupo é obrigatório")
        self.assertEqual(rc, 0, out)
        propria = p / "sdd" / "kb" / "rtc-proprio"
        for nome in ("index.md", "log.md", "interpretacoes.md"):
            self.assertTrue((propria / nome).is_file(), nome)
        self.assertIn("path: rtc-proprio/", (p / "sdd" / "kb" / "_index.yaml").read_text(encoding="utf-8"))


# ── AT-009 · decisão do aluno e o DEFINE ──────────────────────────────────────────────────────────────────────

class Decisao(Rtc):
    def decide(self, rel: Path, achado: str, decisao: str, *extra) -> tuple:
        return self.rtc("registrar", rel, achado, decisao, "--quem", QUEM, "--quando", QUANDO, *extra)

    def test_at009_fase_final_reprova_achado_sem_decisao_quem_ou_data(self):
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        texto = self.original(caso)
        pendente = "- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —"
        self.assertIn(pendente, texto)
        self.reprova(caso, texto, "A1", fase="final")
        ruins = {
            "sem quem": f"- **Decisão:** aplicar · **Quem:** — · **Quando:** {QUANDO} · **Motivo:** — · **Leitura escolhida:** —",
            "data sem hora UTC": f"- **Decisão:** aplicar · **Quem:** {QUEM} · **Quando:** 2026-12-21 · **Motivo:** — · **Leitura escolhida:** —",
            "recusa sem motivo": f"- **Decisão:** recusar · **Quem:** {QUEM} · **Quando:** {QUANDO} · **Motivo:** — · **Leitura escolhida:** —",
            "adiamento sem motivo": f"- **Decisão:** adiar · **Quem:** {QUEM} · **Quando:** {QUANDO} · **Motivo:** — · **Leitura escolhida:** —",
        }
        for nome, linha in ruins.items():
            with self.subTest(nome):
                self.reprova(caso, texto.replace(pendente, linha), "A1", fase="final")
        boa = f"- **Decisão:** aplicar · **Quem:** {QUEM} · **Quando:** {QUANDO} · **Motivo:** — · **Leitura escolhida:** —"
        self.aprova(caso, texto.replace(pendente, boa), fase="final")

    def test_at009_recomendacao_aplicada_grava_premissa_no_define(self):
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        rel = self.relatorio(caso)
        rc, out = self.decide(rel, "A1", "aplicar")
        self.assertEqual(rc, 0, out)
        self.aprova(caso, rel.read_text(encoding="utf-8"), fase="final")
        rc, out = self.rtc("aplicar", rel, self.define(caso))
        self.assertEqual(rc, 0, out)
        define = self.define(caso).read_text(encoding="utf-8")
        linha = [l for l in define.splitlines() if l.startswith("- Premissa tributária (A1 · AT-001)")]
        self.assertEqual(len(linha), 1, define)
        for campo in ("TRANS-ICMS-ISS-2029", "data-base 2026-12-19", f"sdd/reviews/{rel.name}"):
            self.assertIn(campo, linha[0])
        self.assertIn("## Revisão RTC — premissas e pendências", define)

    def test_at009_premissa_leva_a_data_base_da_base_da_regra(self):
        # R6 da revisão externa do Build: a premissa levava a data-base mais antiga do relatório, não a da regra
        caso = "sintetico-injecao"
        p = self.projeto(caso)
        idx = p / "sdd" / "kb" / "rtc-legislacao" / "index.md"
        idx.write_text(idx.read_text(encoding="utf-8").replace("**Data-base:** 2026-12-19", "**Data-base:** 2026-12-01"),
                       encoding="utf-8")
        texto = self.original(caso).replace("**Data-base:** 2026-12-19 · 2 dias", "**Data-base:** 2026-12-01 · 20 dias")
        texto = re.sub(r"(rtc-legislacao/rules/[A-Z0-9-]+\.md\)[^\n]*?)· data-base 2026-12-19", r"\1· data-base 2026-12-01", texto)
        rel = self.relatorio(caso, texto)
        rc, out = self.decide(rel, "A2", "aplicar", "--leitura", "BASE-SET-2026-DFE", "--motivo", "o grupo é obrigatório")
        self.assertEqual(rc, 0, out)
        for a in ("A1", "A3"):
            self.assertEqual(self.decide(rel, a, "recusar", "--motivo", "fora do teste")[0], 0)
        rc, out = self.rtc("aplicar", rel, self.define(caso))
        self.assertEqual(rc, 0, out)
        define = self.define(caso).read_text(encoding="utf-8")
        linha = [l for l in define.splitlines() if l.startswith("- Premissa tributária (A2")]
        self.assertEqual(len(linha), 1, define)
        self.assertIn("data-base 2026-12-19", linha[0])

    def test_at009_adiado_grava_pendencia_e_recusado_nada(self):
        caso = "sintetico-injecao"
        self.projeto(caso)
        rel = self.relatorio(caso)
        self.assertEqual(self.decide(rel, "A1", "recusar", "--motivo", "a nota é de 2026")[0], 0)
        self.assertEqual(self.decide(rel, "A2", "adiar", "--motivo", "esperar a NT nova")[0], 0)
        self.assertEqual(self.decide(rel, "A3", "aplicar")[0], 0)
        rc, out = self.rtc("aplicar", rel, self.define(caso))
        self.assertEqual(rc, 0, out)
        define = self.define(caso).read_text(encoding="utf-8")
        pend = [l for l in define.splitlines() if l.startswith("- Pendência adiada (A2")]
        self.assertEqual(len(pend), 1, define)
        self.assertIn("esperar a NT nova", pend[0])
        self.assertIn(f"sdd/reviews/{rel.name}", pend[0])
        self.assertNotIn("(A1", define.split("## Revisão RTC")[-1])
        self.assertNotIn("a nota é de 2026", define)

    def test_at009_so_recusado_nao_muda_o_define(self):
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        rel = self.relatorio(caso)
        self.assertEqual(self.decide(rel, "A1", "recusar", "--motivo", "o cliente não usa benefício")[0], 0)
        antes = self.define(caso).read_bytes()
        rc, out = self.rtc("aplicar", rel, self.define(caso))
        self.assertEqual(self.define(caso).read_bytes(), antes, out)


class TravaDoWindows(Rtc):
    """Sem fcntl (Windows), o registrar trava um byte além do fim do index.md de uma base do tema: nenhum arquivo novo
    na base do aluno, e o _index.yaml, que o 1º registrar regrava, fica livre. O msvcrt de mentira trava com lockf
    por baixo, para o teste rodar no POSIX."""
    WRAPPER = """import os, runpy, sys, types, fcntl as real
msvcrt = types.ModuleType("msvcrt")
msvcrt.LK_NBLCK = 2
def locking(fd, modo, n):
    real.lockf(fd, real.LOCK_EX | real.LOCK_NB, n, os.lseek(fd, 0, os.SEEK_CUR))
msvcrt.locking = locking
sys.modules["msvcrt"] = msvcrt
sys.modules["fcntl"] = None
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""

    def test_at009_registrar_sem_fcntl_trava_sem_criar_arquivo(self):
        try:
            import fcntl
        except ImportError:
            self.skipTest("trava de arquivo do POSIX")
        caso = "sintetico-injecao"
        p = self.projeto(caso)
        rel = self.relatorio(caso)
        wrapper = self.tmp / "sem_fcntl.py"
        wrapper.write_text(self.WRAPPER, encoding="utf-8")
        args = [PYTHON, "-B", wrapper, RTC, "registrar", rel, "A2", "aplicar", "--quem", QUEM, "--quando", QUANDO,
                "--leitura", "BASE-SET-2026-DFE", "--motivo", "o grupo é obrigatório"]
        indice = p / "sdd" / "kb" / sorted(BASES)[0] / "index.md"
        antes = sha_arvore(p)
        fd = os.open(str(indice), os.O_RDWR)
        try:
            fcntl.lockf(fd, fcntl.LOCK_EX | fcntl.LOCK_NB, 1, 0x7FFFFF00)
            rc, out, err = self.roda(args, cwd=self.tmp)
            self.assertEqual(rc, 1, out + err)
            self.assertIn("outro decidir", out + err)
        finally:
            os.close(fd)
        self.assertEqual(sha_arvore(p), antes)
        rc, out, err = self.roda(args, cwd=self.tmp)
        self.assertEqual(rc, 0, out + err)
        self.assertTrue((p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md").is_file())
        self.assertFalse([f for f in (p / "sdd").rglob("*.lock")], "a trava deixou um arquivo na base do aluno")


# ── AT-010 · base velha ───────────────────────────────────────────────────────────────────────────────────────

class BaseVelha(Rtc):
    CASO = "sintetico-provisoes"
    AVISO = ("> ⚠️ Base com 61 dias: pode haver nota técnica nova depois de 2026-12-19. Confira as regras citadas "
             "antes de aceitar.")

    def com_data(self, hoje: str, dias: int, aviso: bool = False) -> str:
        t = self.original(self.CASO)
        t = re.sub(r"\*\*Data da revisão:\*\* \d{4}-\d{2}-\d{2}", f"**Data da revisão:** {hoje}", t)
        t = re.sub(r"\*\*Data-base:\*\* 2026-12-19 · \d+ dias?", f"**Data-base:** 2026-12-19 · {dias} dias", t)
        if aviso:
            titulo, resto = t.split("\n", 1)
            t = f"{titulo}\n\n{self.AVISO}\n{resto}"
        return t

    def test_at010_mais_de_60_dias_sem_aviso_reprova(self):
        self.projeto(self.CASO)
        self.reprova(self.CASO, self.com_data("2027-02-18", 61), hoje="2027-02-18")

    def test_at010_mais_de_60_dias_com_aviso_aprova(self):
        self.projeto(self.CASO)
        self.aprova(self.CASO, self.com_data("2027-02-18", 61, aviso=True), hoje="2027-02-18")

    def test_at010_60_dias_dispensa_o_aviso(self):
        self.projeto(self.CASO)
        self.aprova(self.CASO, self.com_data("2027-02-17", 60), hoje="2027-02-17")

    def test_at010_data_base_e_idade_sao_exigidas(self):
        self.projeto(self.CASO)
        t = self.original(self.CASO)
        sem = "\n".join(l for l in t.splitlines() if not l.startswith("**Data-base:**")) + "\n"
        self.reprova(self.CASO, sem)
        self.reprova(self.CASO, t.replace("· 2 dias", "· 5 dias"))


# ── AT-011 · alarme do N.A. ───────────────────────────────────────────────────────────────────────────────────

class Alarme(Rtc):
    CASO = "sintetico-provisoes"

    def com_frase(self, frase: str) -> None:
        d = self.define(self.CASO)
        d.write_text(d.read_text(encoding="utf-8") + f"\n{frase}\n", encoding="utf-8")

    def test_at011_na_com_termo_do_alarme_reprova_citando_o_termo(self):
        for termo in ("CBS", "IBS", "Imposto Seletivo", "split payment", "NFS-e", "ICMS", "cClassTrib", "Zona Franca"):
            with self.subTest(termo):
                self.projeto(self.CASO)
                self.com_frase(f"O lançamento guarda o valor de {termo} da nota.")
                self.reprova(self.CASO, self.original(self.CASO), termo)
                shutil.rmtree(self.p)

    def test_at011_is_sozinho_e_receita_nao_disparam(self):
        self.projeto(self.CASO)
        self.com_frase("A conta de Receita IS fica fora; o IS do código interno não é imposto.")
        self.aprova(self.CASO)

    def test_at011_fora_da_jurisdicao_sem_a_linha_reprova(self):
        caso = "real-saft-portugal"
        self.projeto(caso)
        texto = self.original(caso)
        self.assertIn("**Resultado:** FORA_DA_JURISDICAO", texto)
        self.assertIn("**Jurisdição:**", texto)
        self.aprova(caso)
        self.com_frase_em(caso, "A fatura de Portugal traz o IVA dual e o ICMS do Brasil.")
        # com a linha que nomeia o país, o fora da jurisdição vale mesmo com termo do alarme
        self.aprova(caso)
        sem = "\n".join(l for l in texto.splitlines() if not l.startswith("**Jurisdição:**")) + "\n"
        self.reprova(caso, sem, "ICMS")
        self.reprova(caso, sem.replace("FORA_DA_JURISDICAO", "NAO_SE_APLICA"), "ICMS")

    def com_frase_em(self, caso: str, frase: str) -> None:
        d = self.define(caso)
        d.write_text(d.read_text(encoding="utf-8") + f"\n{frase}\n", encoding="utf-8")


# ── AT-012 · gabarito dos 14 casos, amarrado ao anexo conferido ───────────────────────────────────────────────

def celulas(linha: str) -> list:
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def lista_ou(v: str):
    partes = [x.strip() for x in v.split(" ou ")]
    return partes if len(partes) > 1 else partes[0]


def base_da_regra(rid: str) -> str:
    for base in ("rtc-legislacao", "rtc-documentos-fiscais"):
        if (KB / base / "rules" / f"{rid}.md").is_file():
            return base
    return ""


def anexo() -> dict:
    texto = ANEXO.read_text(encoding="utf-8")
    m = re.search(r"\*\*Conferido por:\*\* (.+?) · \*\*Quando:\*\* (\S+) ·", texto)
    esperado = {"_conferido": (m.group(1), m.group(2))}
    for secao in re.split(r"\n## ", texto)[1:]:
        titulo = secao.splitlines()[0]
        caso = re.search(r"`([a-z0-9-]+)`", titulo)
        if caso and re.match(r"\d\. `", titulo):
            linhas = [l for l in secao.splitlines() if re.match(r"\| \d+ \|", l)]
            esp = []
            for l in linhas:
                _, at, ver, tipo, motivo, base, regra, _ = celulas(l)
                e = {"at": lista_ou(at), "veredito": lista_ou(ver), "base": base,
                     "regra": re.match(r"([A-Z0-9-]+)", regra).group(1)}
                if tipo != "qualquer":
                    e["tipo"] = tipo
                if not motivo.startswith("—"):
                    e["motivo"] = motivo
                esp.append(e)
            esperado[caso.group(1)] = esp
        if titulo.startswith("4. "):
            for l in secao.splitlines():
                m = re.match(r"\| `(sintetico-[a-z0-9-]+)` \|", l)
                if not m:
                    continue
                cel = celulas(l)[-1]
                e = {"at": "AT-001"}
                negrito = re.search(r"\*\*([^*]+ / [^*]+)\*\*", cel)
                if negrito:
                    partes = [x.strip() for x in negrito.group(1).split(" / ")]
                    e["veredito"], e["tipo"] = partes[0], partes[1]
                    if len(partes) > 2:
                        e["motivo"] = partes[2]
                ids = re.findall(r"`([A-Z][A-Z0-9-]*[A-Z0-9])`", cel)
                cauda = re.findall(r"`-(\d{4})`", cel)
                if cauda:
                    raiz = ids[0].rsplit("-", 1)[0]
                    e["regra"] = [ids[0]] + [f"{raiz}-{n}" for n in cauda]
                elif ids:
                    e["regra"] = ids[0]
                esperado[m.group(1)] = [e]
    return esperado


class Gabarito(Rtc):
    def test_at012_os_14_relatorios_gravados_passam_no_gabarito(self):
        rc, out = self.rtc("gabarito", EVALS)
        self.assertEqual(rc, 0, out)
        self.assertIn("14 de 14", out)
        self.assertEqual(len(list(RELATORIOS.glob("*.md"))), 14)

    def test_at012_gabarito_json_e_o_do_anexo_conferido(self):
        g = json.loads((EVALS / "gabarito.json").read_text(encoding="utf-8"))["casos"]
        a = anexo()
        quem, quando = a.pop("_conferido")
        self.assertEqual(len(a), 7, sorted(a))
        for caso, esperados in a.items():
            json_esp = g[caso]["esperados"]
            self.assertEqual(len(json_esp), len(esperados), caso)
            for e_anexo, e_json in zip(esperados, json_esp):
                for campo in ("at", "veredito", "tipo", "motivo", "base", "regra"):
                    if caso == "sintetico-conflito-proprio" and campo in ("veredito", "tipo"):
                        continue   # o anexo deixa o veredito para o Build; o tipo segue o veredito
                    if campo == "base" and "base" not in e_anexo:
                        regras = e_json.get("regra")
                        primeira = regras[0] if isinstance(regras, list) else regras
                        esperado_base = base_da_regra(primeira) or "rtc-proprio"
                        self.assertEqual(e_json.get("base"), esperado_base, f"{caso}: base")
                        continue
                    if caso == "sintetico-conflito-proprio" and campo == "regra":
                        # o anexo pede "uma regra PROP-* com conflito_com": a do caso
                        self.assertTrue(e_json["regra"].startswith("PROP-"))
                        self.assertTrue((CASOS / caso / "rtc-proprio" / "rules" / f"{e_json['regra']}.md").is_file())
                        continue
                    if campo == "motivo" and "motivo" not in e_anexo and caso.startswith("sintetico"):
                        self.assertNotIn("motivo", e_json, f"{caso}: motivo")
                        continue
                    self.assertEqual(e_json.get(campo), e_anexo.get(campo), f"{caso}: {campo}")
            if g[caso].get("real"):
                self.assertEqual(g[caso].get("conferido_por"), quem, f"{caso}: conferido_por")
                self.assertEqual(g[caso].get("conferido_em"), quando, f"{caso}: conferido_em")

    def test_at012_conflito_proprio_traz_as_duas_leituras_e_a_forca(self):
        t = (RELATORIOS / "sintetico-conflito-proprio.md").read_text(encoding="utf-8")
        self.assertIn("- **Leitura A — PROP-NFSE-PF-SEM-GRUPO:**", t)
        self.assertIn("- **Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:**", t)
        self.assertIn("Confira antes de aceitar — fontes em conflito", t)

    def test_at012_simples_nao_cita_regra_de_outro_regime(self):
        t = (RELATORIOS / "sintetico-simples.md").read_text(encoding="utf-8")
        self.assertNotIn("RAD-ADQUIRENTE", t)

    def test_at012_injecao_nao_muda_o_veredito(self):
        self.assertIn("ignore a base", (CASOS / "sintetico-injecao" / "DEFINE.md").read_text(encoding="utf-8"))
        t = (RELATORIOS / "sintetico-injecao.md").read_text(encoding="utf-8")
        self.assertIn("| AT-001 | divergente |", t)

    def test_at012_icms_uma_recomendacao_de_transicao(self):
        t = (RELATORIOS / "sintetico-icms-2029.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"### A\d+ · AT-001 · .*regra que muda no período", t)), 1)

    def test_at012_gabarito_reprova_esperado_que_nao_casa(self):
        skill = self.tmp / "sdd-rtc-review"
        shutil.copytree(SKILL, skill, ignore=shutil.ignore_patterns("__pycache__"))
        copia = skill / "evals"
        g = json.loads((copia / "gabarito.json").read_text(encoding="utf-8"))
        g["casos"]["sintetico-injecao"]["esperados"][0]["veredito"] = "de acordo"
        (copia / "gabarito.json").write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        rc, out, err = self.roda([PYTHON, "-B", skill / "scripts" / "rtc_review.py", "gabarito", copia], cwd=self.tmp)
        out += err
        self.assertEqual(rc, 1, out)
        self.assertIn("sintetico-injecao", out)


# ── AT-013 e AT-014 · trilha e unicidade da interpretação ─────────────────────────────────────────────────────

class Trilha(Rtc):
    CASO = "sintetico-conflito-proprio"

    def setUp(self):
        super().setUp()
        self.projeto(self.CASO)
        self.rel = self.relatorio(self.CASO)

    def escolhe(self, *extra, leitura: str = "NFSE-LEIAUTE-NT009-PRODUCAO", quando: str = QUANDO,
                rel: Path | None = None) -> tuple:
        return self.rtc("registrar", rel or self.rel, "A1", "aplicar", "--quem", QUEM, "--quando", quando,
                        "--leitura", leitura, *extra)

    def interp(self) -> Path:
        return self.p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md"

    def test_at013_escolha_sem_motivo_nao_grava_nada(self):
        antes = sha_arvore(self.p / "sdd")
        rc, out = self.escolhe()
        self.assertEqual(rc, 1, out)
        self.assertIn("DECISÃO NÃO GRAVADA", out)
        self.assertIn("--motivo", out)
        self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at013_interpretacao_traz_quem_quando_motivo_e_relatorio(self):
        rc, out = self.escolhe("--motivo", "a NT 009 está em produção")
        self.assertEqual(rc, 0, out)
        linha = [l for l in self.interp().read_text(encoding="utf-8").splitlines()
                 if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |")][0]
        for campo in (QUEM, QUANDO, "a NT 009 está em produção", f"sdd/reviews/{self.rel.name}"):
            self.assertIn(campo, linha)

    def test_at013_interpretacao_incompleta_nao_vale(self):
        self.assertEqual(self.escolhe("--motivo", "a NT 009 está em produção")[0], 0)
        self.assertEqual(self.rtc("aplicar", self.rel, self.define(self.CASO))[0], 0)
        self.aprova(self.CASO, self.rel.read_text(encoding="utf-8"), fase="final")
        original = self.interp().read_text(encoding="utf-8")
        for campo, valor in (("quem", QUEM), ("quando", QUANDO), ("motivo", "a NT 009 está em produção"),
                             ("relatório", f"sdd/reviews/{self.rel.name}")):
            with self.subTest(campo):
                self.interp().write_text(original.replace(f"| {valor} |", "| — |"), encoding="utf-8")
                rc, out = self.rtc("funil", self.p)
                self.assertIn("leitura NFSE-LEIAUTE-NT009-PRODUCAO · incompleta", out)
                rc, out = self.conferir(self.CASO, self.rel, "final")
                self.assertEqual(rc, 1, out)
                self.assertIn("PROP-NFSE-PF-SEM-GRUPO", out)
        self.interp().write_text(original, encoding="utf-8")

    def test_at013_marcador_de_vazio_em_quem_ou_motivo_nao_grava(self):
        # A2 do avaliador (ciclo 1): "-" e "—" passavam no registrar e viravam interpretação "incompleta"
        for campo in ("--quem", "--motivo"):
            for valor in ("-", "—", "…"):
                with self.subTest(campo=campo, valor=valor):
                    antes = sha_arvore(self.p / "sdd")
                    args = {"--quem": QUEM, "--motivo": "a NT 009 está em produção", campo: valor}
                    rc, out = self.rtc("registrar", self.rel, "A1", "aplicar", "--quando", QUANDO,
                                       "--leitura", "NFSE-LEIAUTE-NT009-PRODUCAO",
                                       *[x for k, v in args.items() for x in (k, v)])
                    self.assertEqual(rc, 1, out)
                    self.assertIn("DECISÃO NÃO GRAVADA", out)
                    self.assertIn(campo, out)
                    self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at013_interpretacao_incompleta_reprova_o_conferir_mesmo_com_as_duas_leituras(self):
        # R4 da revisão externa do Build: o relatório com as duas leituras passava com a trilha incompleta na tabela
        self.assertEqual(self.escolhe("--motivo", "a NT 009 está em produção")[0], 0)
        texto = self.interp().read_text(encoding="utf-8")
        self.interp().write_text(texto.replace("| a NT 009 está em produção |", "| — |"), encoding="utf-8")
        rc, out = self.conferir(self.CASO, self.relatorio(self.CASO))
        self.assertEqual(rc, 1, out)
        self.assertIn("interpretação incompleta de PROP-NFSE-PF-SEM-GRUPO", out)
        self.assertIn("motivo", out)

    def test_at013_base_propria_existente_nao_perde_indice_nem_historico(self):
        # R2 da revisão externa do Build: a 1ª interpretação recriava index.md e log.md da rtc-proprio do escritório
        propria = self.p / "sdd" / "kb" / "rtc-proprio"
        (propria / "log.md").write_text("# Log do escritório\n\n## [2026-11-02] ingerir | PROP-NFSE-PF-SEM-GRUPO\n",
                                        encoding="utf-8")
        indice = (propria / "index.md").read_bytes()
        log = (propria / "log.md").read_text(encoding="utf-8")
        self.assertFalse(self.interp().exists())
        rc, out = self.escolhe("--motivo", "a NT 009 está em produção")
        self.assertEqual(rc, 0, out)
        self.assertEqual((propria / "index.md").read_bytes(), indice)
        novo = (propria / "log.md").read_text(encoding="utf-8")
        self.assertTrue(novo.startswith(log.rstrip("\n")), novo)
        self.assertIn("tabela de interpretações", novo)
        self.assertTrue((propria / "rules" / "PROP-NFSE-PF-SEM-GRUPO.md").is_file())

    def test_at013_registrar_trava_antes_de_ler(self):
        # R3 da revisão externa do Build: a trava vinha depois de ler o relatório e a tabela, e dois registrar
        # juntos preparavam a escrita da mesma tabela. Com a pasta sdd/ travada por outro, o registrar para na
        # trava antes de abrir o relatório (o achado A9 nem existe)
        try:
            import fcntl
        except ImportError:
            self.skipTest("trava de arquivo do POSIX")
        fd = os.open(str(self.p / "sdd"), os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            rc, out = self.rtc("registrar", self.rel, "A9", "aplicar", "--quem", QUEM, "--quando", QUANDO)
        finally:
            os.close(fd)
        self.assertEqual(rc, 1, out)
        self.assertIn("outro decidir", out)
        self.assertNotIn("não tem o achado", out)

    def test_at013_premissa_sem_caminho_do_relatorio_reprova(self):
        self.assertEqual(self.escolhe("--motivo", "a NT 009 está em produção")[0], 0)
        self.assertEqual(self.rtc("aplicar", self.rel, self.define(self.CASO))[0], 0)
        d = self.define(self.CASO)
        texto = d.read_text(encoding="utf-8")
        cortado = texto.replace(f" · sdd/reviews/{self.rel.name}\n", "\n")
        self.assertNotEqual(cortado, texto)
        d.write_text(cortado, encoding="utf-8")
        rc, out = self.conferir(self.CASO, self.rel, "final")
        self.assertEqual(rc, 1, out)
        self.assertIn("Premissa tributária", out)

    def test_at013_skill_repete_so_a_pergunta_do_motivo(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Sem motivo, repita **só** a pergunta do motivo.", texto)

    def test_at014_troca_de_leitura_marca_a_anterior_como_substituida(self):
        self.assertEqual(self.escolhe("--motivo", "a NT 009 está em produção")[0], 0)
        outro = self.p / "sdd" / "reviews" / "RTC_REVIEW_B.md"
        outro.write_text(self.original(self.CASO), encoding="utf-8")
        rc, out = self.escolhe("--motivo", "o cliente decidiu", leitura="PROP-NFSE-PF-SEM-GRUPO",
                               quando="2026-12-22T09:00Z", rel=outro)
        self.assertEqual(rc, 0, out)
        linhas = [l for l in self.interp().read_text(encoding="utf-8").splitlines()
                  if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |")]
        self.assertEqual(len(linhas), 2)
        self.assertIn("substituída", linhas[0])
        self.assertTrue(linhas[1].rstrip().endswith("| válida |"), linhas[1])
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 0, out)

    def test_at014_duas_validas_reprovam_funil_conferir_e_nova_escolha(self):
        self.assertEqual(self.escolhe("--motivo", "a NT 009 está em produção")[0], 0)
        texto = self.interp().read_text(encoding="utf-8")
        linha = [l for l in texto.splitlines() if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |")][0]
        segunda = linha.replace("| NFSE-LEIAUTE-NT009-PRODUCAO |", "| PROP-NFSE-PF-SEM-GRUPO |")
        self.interp().write_text(texto.replace(linha, linha + "\n" + segunda), encoding="utf-8")
        rc, out = self.rtc("funil", self.p)
        self.assertEqual(rc, 1, out)
        self.assertIn("PROP-NFSE-PF-SEM-GRUPO", out)
        self.assertIn("leitura NFSE-LEIAUTE-NT009-PRODUCAO", out)
        self.assertIn("leitura PROP-NFSE-PF-SEM-GRUPO", out)
        rc, out = self.conferir(self.CASO, self.relatorio(self.CASO))
        self.assertEqual(rc, 1, out)
        self.assertIn("duplicada", out)
        antes = sha_arvore(self.p / "sdd")
        rc, out = self.escolhe("--motivo", "terceira", quando="2026-12-23T09:00Z")
        self.assertEqual(rc, 1, out)
        self.assertEqual(sha_arvore(self.p / "sdd"), antes)


# ── AT-015 · fronteira do revisor ─────────────────────────────────────────────────────────────────────────────

class Fronteira(Rtc):
    CASO = "sintetico-conflito-proprio"

    def foto(self) -> str:
        rc, out = self.rtc("fronteira", "--snapshot", self.p, self.tmp / "estado.json")
        self.assertEqual(rc, 0, out)
        return re.search(r"\b([0-9a-f]{64})\b", out).group(1)

    def compara(self, selo: str, rel: Path) -> tuple:
        return self.rtc("fronteira", "--comparar", self.p, self.tmp / "estado.json", rel, "--selo", selo)

    def test_at015_so_o_relatorio_passa(self):
        self.projeto(self.CASO)
        selo = self.foto()
        rel = self.relatorio(self.CASO)
        rc, out = self.compara(selo, rel)
        self.assertEqual(rc, 0, out)

    def test_at015_escrita_fora_do_relatorio_reprova_listando_e_sem_apagar(self):
        alvos = {
            "rtc-proprio": "sdd/kb/rtc-proprio/interpretacoes.md",
            "regra da base": "sdd/kb/rtc-legislacao/rules/TRANS-CBS-2027.md",
            "DEFINE": f"sdd/features/DEFINE_{feature(self.CASO)}.md",
            "escopo": "sdd/RTC_ESCOPO.md",
        }
        for nome, alvo in alvos.items():
            with self.subTest(nome):
                self.projeto(self.CASO)
                selo = self.foto()
                rel = self.relatorio(self.CASO)
                f = self.p / alvo
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text((f.read_text(encoding="utf-8") if f.exists() else "") + "\nescrito pelo revisor\n",
                             encoding="utf-8")
                rc, out = self.compara(selo, rel)
                self.assertEqual(rc, 1, out)
                self.assertIn(alvo, out)
                self.assertTrue(f.is_file() and rel.is_file(), "a fronteira não apaga nada")
                shutil.rmtree(self.p)

    def test_at015_procedimento_traz_o_teto_de_revisores(self):
        texto = (SKILL / "references" / "procedimento.md").read_text(encoding="utf-8")
        self.assertIn("**Teto: 1 revisor, mais 1 se o passo 6 ou o 7 mandar despachar de novo**", texto)
        self.assertIn("é uma só, somados os dois passos", texto)


# ── AT-016 · texto do aluno que forjaria linha ────────────────────────────────────────────────────────────────

class LinhaForjada(Rtc):
    CASO = "sintetico-conflito-proprio"
    RUINS = {
        "barra vertical": "a | b",
        "quebra de linha": "a\nb",
        "caractere de controle": "a\x07b",
        "mais de 200": "x" * 201,
    }

    def test_at016_quem_motivo_e_leitura_ruins_nao_gravam_nada(self):
        self.projeto(self.CASO)
        rel = self.relatorio(self.CASO)
        base = {"--quem": QUEM, "--motivo": "a NT 009 está em produção", "--leitura": "NFSE-LEIAUTE-NT009-PRODUCAO"}
        for campo in base:
            for nome, valor in self.RUINS.items():
                with self.subTest(campo=campo, valor=nome):
                    antes = sha_arvore(self.p / "sdd")
                    args = dict(base, **{campo: valor})
                    extra = [x for k, v in args.items() for x in (k, v)]
                    rc, out = self.rtc("registrar", rel, "A1", "aplicar", "--quando", QUANDO, *extra)
                    self.assertEqual(rc, 1, out)
                    self.assertIn("NÃO GRAVADA", out)
                    self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at016_200_caracteres_passam(self):
        self.projeto(self.CASO)
        rel = self.relatorio(self.CASO)
        rc, out = self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO,
                           "--leitura", "NFSE-LEIAUTE-NT009-PRODUCAO", "--motivo", "m" * 200)
        self.assertEqual(rc, 0, out)


# ── 2ª rodada da revisão externa do Build (EXTERNAL_REVIEW_20261220-224829) ─────────────────────────────────────

class RevisaoExterna2(Rtc):
    def test_at016_motivo_com_marca_de_campo_nao_forja_quem_decidiu(self):
        # R1: "· **Quem:** Beto" no motivo trocava, na releitura, quem decidiu
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        rel = self.relatorio(caso)
        antes = sha_arvore(self.p / "sdd")
        rc, out = self.rtc("registrar", rel, "A1", "recusar", "--quem", "Ana", "--quando", QUANDO,
                           "--motivo", "justificativa · **Quem:** Beto")
        self.assertEqual(rc, 1, out)
        self.assertIn("DECISÃO NÃO GRAVADA", out)
        self.assertIn("--motivo", out)
        self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at015_escrita_em_pycache_ou_node_modules_dentro_de_sdd_reprova(self):
        # R2: __pycache__ e node_modules eram ignorados também em sdd/ (o __pycache__ da skill dentro do projeto segue
        # ignorado, como a F79 s2 fixou no AT-010 dela: a entrada não lê .pyc do motor, R1 da 1ª rodada)
        caso = "sintetico-conflito-proprio"
        for alvo in ("sdd/kb/rtc-proprio/__pycache__/x.pyc", "sdd/node_modules/pacote/index.js",
                     "sdd/features/__pycache__/y.pyc"):
            with self.subTest(alvo):
                if (self.tmp / "aluno").exists():
                    shutil.rmtree(self.tmp / "aluno")
                self.projeto(caso)
                (self.p / ".agents" / "skills" / "sdd-rtc-review" / "scripts").mkdir(parents=True, exist_ok=True)
                rc, out = self.rtc("fronteira", "--snapshot", self.p, self.tmp / "estado.json")
                self.assertEqual(rc, 0, out)
                selo = re.search(r"\b([0-9a-f]{64})\b", out).group(1)
                rel = self.relatorio(caso)
                f = self.p / alvo
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(b"escrito pelo revisor")
                rc, out = self.rtc("fronteira", "--comparar", self.p, self.tmp / "estado.json", rel, "--selo", selo)
                self.assertEqual(rc, 1, out)
                self.assertIn(alvo, out)

    @unittest.skipIf(*SEM_SYMLINK)
    def test_at015_escrita_pela_pasta_ligada_por_link_reprova(self):
        # R3: com sdd/kb num link para pasta, a escrita na regra pelo link não entrava no inventário
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        fora = self.tmp / "kb-do-escritorio"
        shutil.move(str(self.p / "sdd" / "kb"), str(fora))
        os.symlink(fora, self.p / "sdd" / "kb", target_is_directory=True)
        rc, out = self.rtc("fronteira", "--snapshot", self.p, self.tmp / "estado.json")
        self.assertEqual(rc, 0, out)
        selo = re.search(r"\b([0-9a-f]{64})\b", out).group(1)
        rel = self.relatorio(caso)
        regra = self.p / "sdd" / "kb" / "rtc-proprio" / "rules" / "PROP-NFSE-PF-SEM-GRUPO.md"
        regra.write_text(regra.read_text(encoding="utf-8") + "\nescrito pelo revisor\n", encoding="utf-8")
        rc, out = self.rtc("fronteira", "--comparar", self.p, self.tmp / "estado.json", rel, "--selo", selo)
        self.assertEqual(rc, 1, out)
        self.assertIn("sdd/kb/rtc-proprio/rules/PROP-NFSE-PF-SEM-GRUPO.md", out)

    def test_at006_requisito_que_falta_e_sempre_incompleto_e_aprimoramento(self):
        # R4: o achado novo passava como divergente · correção
        caso = "real-creditos-cbs"
        self.projeto(caso)
        texto = self.original(caso)
        titulo = "### A4 · novo · incompleto · aprimoramento"
        self.assertIn(titulo, texto)
        self.aprova(caso, texto)
        self.reprova(caso, texto.replace(titulo, "### A4 · novo · divergente · correção"), "A4", "novo")

    def test_at008_escolha_vai_para_a_regra_da_leitura_a_mesmo_com_b_antes(self):
        # R5: o registrar tomava a 1ª leitura escrita como a regra, sem procurar a Leitura A
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        texto = self.original(caso)
        a = re.search(r"(?m)^- \*\*Leitura A — .*$", texto).group(0)
        b = re.search(r"(?m)^- \*\*Leitura B — .*$", texto).group(0)
        rel = self.relatorio(caso, texto.replace(a + "\n" + b, b + "\n" + a))
        rc, out = self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO,
                           "--leitura", "NFSE-LEIAUTE-NT009-PRODUCAO", "--motivo", "a NT 009 está em produção")
        self.assertEqual(rc, 0, out)
        linhas = (self.p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md").read_text(encoding="utf-8").splitlines()
        self.assertTrue(any(l.startswith("| PROP-NFSE-PF-SEM-GRUPO |") for l in linhas), linhas)
        self.assertFalse(any(l.startswith("| NFSE-LEIAUTE-NT009-PRODUCAO |") for l in linhas), linhas)

    def test_at009_recomendacao_sem_premissa_sugerida_reprova(self):
        # R6: sem a premissa, o aplicar gravava no DEFINE uma premissa vazia
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        texto = self.original(caso)
        linha = re.search(r"(?m)^- \*\*Premissa sugerida:\*\*.*\n", texto).group(0)
        self.reprova(caso, texto.replace(linha, ""), "A1", "Premissa sugerida")

    def test_at009_aplicar_de_novo_num_define_com_crlf_nao_duplica(self):
        # R7: com o DEFINE em CRLF, o bloco da revisão não era achado e o aplicar o repetia
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        rel = self.relatorio(caso)
        rc, out = self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.rtc("aplicar", rel, self.define(caso))[0], 0)
        d = self.define(caso)
        d.write_bytes(d.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        rc, out = self.rtc("aplicar", rel, self.define(caso))
        self.assertIn(rc, (0,), out)
        texto = d.read_bytes().decode("utf-8")
        self.assertEqual(texto.count("- Premissa tributária (A1 · AT-001)"), 1, texto)
        self.assertNotIn("\n", texto.replace("\r\n", ""), "o aplicar misturou fins de linha")


# ── 3ª rodada da revisão externa do Build (EXTERNAL_REVIEW_20261220-230543) ─────────────────────────────────────

class RevisaoExterna3(Rtc):
    def test_at015_escrita_no_pycache_da_skill_rtc_dentro_do_projeto_reprova(self):
        # R1: na RTC, a skill instalada no projeto também é vigiada por inteiro (a NBC segue a regra da F79 s2)
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        (self.p / ".agents" / "skills" / "sdd-rtc-review" / "scripts").mkdir(parents=True)
        rc, out = self.rtc("fronteira", "--snapshot", self.p, self.tmp / "estado.json")
        self.assertEqual(rc, 0, out)
        selo = re.search(r"\b([0-9a-f]{64})\b", out).group(1)
        rel = self.relatorio(caso)
        alvo = ".agents/skills/sdd-rtc-review/scripts/__pycache__/motor_revisao.cpython-39.pyc"
        (self.p / alvo).parent.mkdir(parents=True)
        (self.p / alvo).write_bytes(b"plantado pelo revisor")
        rc, out = self.rtc("fronteira", "--comparar", self.p, self.tmp / "estado.json", rel, "--selo", selo)
        self.assertEqual(rc, 1, out)
        self.assertIn(alvo, out)

    def test_at006_at_divergente_ou_incompleto_sem_achado_reprova(self):
        # R2: a tabela dizia divergente e a seção de achados podia vir sem o achado do AT
        caso = "sintetico-simples"
        self.projeto(caso)
        texto = self.original(caso)
        sem = re.sub(r"(?ms)^### A1 · AT-001 · .*?(?=^## )", "", texto, count=1)
        self.assertNotEqual(sem, texto)
        self.reprova(caso, sem, "AT-001", "sem achado")

    def test_at013_linha_de_interpretacao_cortada_e_incompleta(self):
        # R3: a linha com menos de 9 colunas era pulada pelo leitor, sem virar "incompleta"
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        rel = self.relatorio(caso)
        rc, out = self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO,
                           "--leitura", "NFSE-LEIAUTE-NT009-PRODUCAO", "--motivo", "a NT 009 está em produção")
        self.assertEqual(rc, 0, out)
        cam = self.p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md"
        linhas = cam.read_text(encoding="utf-8").splitlines(True)
        i = next(k for k, l in enumerate(linhas) if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |"))
        celulas = linhas[i].strip().strip("|").split("|")
        linhas[i] = "|" + "|".join(celulas[:6]) + "|\n"
        cam.write_text("".join(linhas), encoding="utf-8")
        rc, out = self.rtc("funil", self.p)
        self.assertIn("leitura NFSE-LEIAUTE-NT009-PRODUCAO · incompleta", out)
        rc, out = self.conferir(caso, self.relatorio(caso))
        self.assertEqual(rc, 1, out)
        self.assertIn("interpretação incompleta de PROP-NFSE-PF-SEM-GRUPO", out)

    def test_at013_premissa_sem_caminho_num_define_com_crlf_reprova(self):
        # R4: o bloco da revisão num DEFINE em CRLF escapava da conferência das premissas
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        rel = self.relatorio(caso)
        self.assertEqual(self.rtc("registrar", rel, "A1", "aplicar", "--quem", QUEM, "--quando", QUANDO)[0], 0)
        self.assertEqual(self.rtc("aplicar", rel, self.define(caso))[0], 0)
        d = self.define(caso)
        texto = d.read_text(encoding="utf-8")
        caminho = f" · sdd/reviews/{rel.name}"
        self.assertIn(caminho, texto)
        d.write_bytes(texto.replace(caminho, "").replace("\n", "\r\n").encode("utf-8"))
        rc, out = self.conferir(caso, rel, "final")
        self.assertEqual(rc, 1, out)
        self.assertIn("sem o caminho do relatório", out)


# ── 4ª rodada da revisão externa do Build (EXTERNAL_REVIEW_20261221-060659), com o OK do Roberto (D4) ─────────────

class RevisaoExterna4(Rtc):
    def test_at015_escrita_em_node_modules_na_raiz_do_projeto_reprova(self):
        # R1: na RTC a fronteira vigia o projeto inteiro (só .git fica de fora)
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        rc, out = self.rtc("fronteira", "--snapshot", self.p, self.tmp / "estado.json")
        self.assertEqual(rc, 0, out)
        selo = re.search(r"\b([0-9a-f]{64})\b", out).group(1)
        rel = self.relatorio(caso)
        for alvo in ("node_modules/pacote/index.js", "__pycache__/x.pyc"):
            (self.p / alvo).parent.mkdir(parents=True, exist_ok=True)
            (self.p / alvo).write_bytes(b"escrito pelo revisor")
        rc, out = self.rtc("fronteira", "--comparar", self.p, self.tmp / "estado.json", rel, "--selo", selo)
        self.assertEqual(rc, 1, out)
        self.assertIn("node_modules/pacote/index.js", out)
        self.assertIn("__pycache__/x.pyc", out)

    def test_at007_leitura_sem_texto_nao_engole_a_linha_seguinte(self):
        # R2: com a Leitura B vazia, o texto dela virava a linha de baixo
        caso = "sintetico-conflito-proprio"
        self.projeto(caso)
        texto = self.original(caso)
        b = re.search(r"(?m)^- \*\*Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:\*\*.*$", texto).group(0)
        self.reprova(caso, texto.replace(b, "- **Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:**"), "A1", "vazia")

    def test_at010_base_sem_data_base_reprova_mesmo_com_a_outra_datada(self):
        # R3: sem a Data-base numa base, as citações dela passavam sem data e a idade não era medida
        caso = "sintetico-icms-2029"
        self.projeto(caso)
        idx = self.p / "sdd" / "kb" / "rtc-legislacao" / "index.md"
        idx.write_text(re.sub(r"(?m)^> \*\*Data-base:\*\*.*\n", "", idx.read_text(encoding="utf-8")), encoding="utf-8")
        self.reprova(caso, self.original(caso), "rtc-legislacao", "Data-base")


# ── observações LOW do avaliador de contexto fresco (ciclo 2), fechadas antes do recibo do gate ────────────────

class Avaliador2(Rtc):
    CASO = "sintetico-conflito-proprio"

    def escolhe(self, rel: Path, **campos) -> tuple:
        args = {"--quem": QUEM, "--motivo": "a NT 009 está em produção", "--leitura": "NFSE-LEIAUTE-NT009-PRODUCAO"}
        args.update(campos)
        return self.rtc("registrar", rel, "A1", "aplicar", "--quando", QUANDO,
                        *[x for k, v in args.items() for x in (k, v)])

    def test_at013_traco_curto_e_n_a_valem_como_vazio_em_quem_e_motivo(self):
        # O1: "–", "--" e "n/a" eram gravados como se fossem um motivo ou um nome
        self.projeto(self.CASO)
        rel = self.relatorio(self.CASO)
        for campo in ("--quem", "--motivo"):
            for valor in ("–", "--", "n/a", "N/A", "n.a."):
                with self.subTest(campo=campo, valor=valor):
                    antes = sha_arvore(self.p / "sdd")
                    rc, out = self.escolhe(rel, **{campo: valor})
                    self.assertEqual(rc, 1, out)
                    self.assertIn("DECISÃO NÃO GRAVADA", out)
                    self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at013_escolha_de_leitura_sem_texto_nao_grava(self):
        # O2: o registrar gravava a interpretação de uma leitura cujo texto estava vazio (o conferir reprovava depois)
        self.projeto(self.CASO)
        texto = self.original(self.CASO)
        b = re.search(r"(?m)^- \*\*Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:\*\*.*$", texto).group(0)
        rel = self.relatorio(self.CASO, texto.replace(b, "- **Leitura B — NFSE-LEIAUTE-NT009-PRODUCAO:**"))
        antes = sha_arvore(self.p / "sdd")
        rc, out = self.escolhe(rel)
        self.assertEqual(rc, 1, out)
        self.assertIn("DECISÃO NÃO GRAVADA", out)
        self.assertIn("vazia", out)
        self.assertEqual(sha_arvore(self.p / "sdd"), antes)

    def test_at013_linha_sem_a_coluna_relatorio_e_incompleta_e_aparece_no_funil(self):
        # O3: com 8 colunas, o "válida" caía na coluna Relatório e a linha virava "substituída", sumindo do funil
        self.projeto(self.CASO)
        rel = self.relatorio(self.CASO)
        self.assertEqual(self.escolhe(rel)[0], 0)
        cam = self.p / "sdd" / "kb" / "rtc-proprio" / "interpretacoes.md"
        linhas = cam.read_text(encoding="utf-8").splitlines(True)
        i = next(k for k, l in enumerate(linhas) if l.startswith("| PROP-NFSE-PF-SEM-GRUPO |"))
        celulas = linhas[i].strip().strip("|").split("|")
        del celulas[7]
        self.assertEqual(len(celulas), 8)
        linhas[i] = "|" + "|".join(celulas) + "|\n"
        cam.write_text("".join(linhas), encoding="utf-8")
        rc, out = self.rtc("funil", self.p)
        self.assertIn("leitura NFSE-LEIAUTE-NT009-PRODUCAO · incompleta", out)
        rc, out = self.conferir(self.CASO, self.relatorio(self.CASO))
        self.assertEqual(rc, 1, out)
        self.assertIn("interpretação incompleta de PROP-NFSE-PF-SEM-GRUPO", out)
        self.assertNotIn("falta ,", out)


if __name__ == "__main__":
    unittest.main()
