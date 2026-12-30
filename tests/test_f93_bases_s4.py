#!/usr/bin/env python3
"""F93 s4 — as bases RTC sem regra confirmada apoiada em notícia, e as bases NBC com a NBC TG 52 e o texto atual do CFC.

O que mudou é medido contra as sementes da v2.75.0, tiradas da tag. A prova de conteúdo vale enquanto a s4 for a última
entrada do log de cada base: quando outra fatia mudar a base, o teste daquela base é pulado e diz por quê. As regras que
valem para sempre (nenhuma confirmada sobre notícia, os limites do motor, o log que só cresce) não são puladas nunca.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import random
import re
import shutil
import subprocess
import unittest
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

from apoio import PYTHON, RAIZ, Sandbox

KB = RAIZ / "sdd" / "kb"
SKILLS = RAIZ / ".agents" / "skills"
VALIDADOR = SKILLS / "sdd-kb" / "scripts" / "validate_kb.py"
PROVAS = RAIZ / "sdd" / "reports" / "evidence" / "KB_DEGRAU_DECISAO_JUDICIAL_s4"
TAG, DIA, QUEM = "v2.75.0", "2026-12-29", "Roberto Dias Duarte"
MARCA = "Pesquisa de atos de 2026-12-28"
TEMAS = {"nbc": ("sdd-nbc-review", "nbc_review.py", "NBC_SEMENTE"), "rtc": ("sdd-rtc-review", "rtc_review.py", "RTC_SEMENTE")}
DOC, LEG = "rtc-documentos-fiscais", "rtc-legislacao"
QG, IF, GI, RP, DC, PM = ("nbc-quadro-geral", "nbc-instrumentos-financeiros", "nbc-grupos-e-investimentos",
                          "nbc-receitas-e-passivos", "nbc-demonstracoes-contabeis", "nbc-pequenas-e-micro")
MUDAM = (DOC, LEG, QG, IF, GI, RP, DC, PM)
PARADAS = ("nbc-agronegocio", "nbc-ativos", "nbc-entidades-sem-fins-lucrativos")
ADIAMENTO = "COM-RFB-CGIBS-20261223-ADIAMENTO"
ORIENTACAO = {
    DOC: {"NFSE-NOT-20261029-LEIAUTE", "NFSE-NOT-20261029-SN", "NFSE-NOT-20261208-REL", ADIAMENTO},
    LEG: {ADIAMENTO, "RFB-NOTICIA-RAD-2026-11", "MF-NOTICIA-RAD-2026-11", "RFB-NOTICIA-APIS-2026-11",
          "RFB-NOTICIA-APIS-2026-12"},
    DC: {"OTCFC1"}, PM: {"OTCFC1"}}
FONTES_NOVAS = {
    (DOC, "RES-CGSN-191-2026"): "ato-normativo", (DOC, "NFSE-FAQ-20261124"): "orientacao-oficial",
    (DOC, "RFB-CGIBS-20260806-VALIDACOES"): "orientacao-oficial", (DOC, "AGU-NOT-20261221"): "orientacao-oficial",
    (LEG, "AGU-NOT-20261221"): "orientacao-oficial", (LEG, "RFB-MANUAL-SN-REGULAR-20260901"): "ato-tecnico",
    (QG, "NBCTG52"): "ato-normativo"}
RELIDAS = {(DOC, "NFSE-PAG-DOCATUAL"): "369c965cbedcc443", (RP, "NBCTG12R1"): "c7820c70bb513323",
           (GI, "NBCTG36R3"): "fea88706e977b933", (IF, "NBCTG40R3"): "a7f406f194871ae9"}
# id: (base, fonte, trechos do localizador, apoio, status, de, trechos do texto)
REGRAS = {
    "NFSE-SIMPLES-EMISSOR-NACIONAL": (DOC, "RES-CGSN-191-2026", ("art. 1º", "art. 59, § 1º", "140/2018", "art. 3º, I"),
                                      ["ATO-CONJ-12-2026", "NFSE-NOT-20261029-SN", "NFSE-FAQ-20261124"], "confirmado",
                                      "2026-11-01", ("01/11/2026", "Emissor Nacional", "ICMS", "§ 1º-B")),
    "NFSE-LEIAUTE-NT009-PRODUCAO": (DOC, "NFSE-PAG-DOCATUAL", ("texto de abertura",),
                                    ["NFSE-NOT-20261208-REL", "NFSE-NT009-V1.02", "NFSE-ANEXOVI-V1.04.02"],
                                    "confirmado", "2026-12-08", ("08/12/2026 vem da notícia", "1.01", "1.02", "não pode ser informado", "E0961")),
    "NFSE-SEM-REJEICAO-IBSCBS-ADN": (DOC, "NFSE-NOT-20261029-LEIAUTE", ("item 2",), ["NFSE-FAQ-20261124"], "premissa",
                                     "2026-10-29", ("31/12/2026", "desconformidade", "sanções", "01/01/2027")),
    "NFE-UB12-10-PRODUCAO-SEM-REJEICAO": (DOC, "NT-2025.002-V1.61", ("RV UB12-10",), ["RFB-CGIBS-20260806-VALIDACOES"],
                                          "confirmado", "2026-01-01", ("Regime Normal", "que não escolheu o regime regular", "DFE-OBRIG-SIMPLES-NACIONAL", "01/03/2027")),
    "SIMPLES-OPCAO-REGULAR": (LEG, "LC214-2025-COMPILADA", ("art. 41, §§ 3º a 5º",), ["RFB-MANUAL-SN-REGULAR-20260901"],
                              "confirmado", "2027-01-01", ("01/09 a 30/10/2026", "03/11 a 20/12/2026", "anterior ao adiamento",
                                                           "01/03/2027", "início de atividade")),
    "TG52-7-QUEM-PODE-OPTAR": (QG, "NBCTG52", ("itens 2, 7 e 9 a 12",), [], "confirmado", "2027-01-01",
                               ("controlada", "prestação pública de contas", "disponíveis para uso público", "mercado público",
                                "fiduciária", "grande grupo", "uma de suas atividades principais")),
    "TG52-20-AO-OPTAR": (QG, "NBCTG52", ("itens 2, 4 a 6A, 13 a 15 e 20",), [], "confirmado", "2027-01-01",
                         ("sem ressalvas", "nota", "período anterior", "explicações em texto", "exigidas por lei", "não traz a lista",
                          "NBC TG 22, 41 ou 50")),
    "TG40-30A-ENERGIA-DA-NATUREZA": (IF, "NBCTG40R3", ("5B a 5D", "30A a 30C", "44OO"), ["NBCTG48"], "confirmado", "2026-01-01",
                                     ("condições naturais", "uso próprio", "variabilidade", "compromissos não reconhecidos",
                                      "oneroso", "desempenho", "única nota")),
    "TG36-4-DISPENSA": (GI, "NBCTG36R3", ("itens 4 a 4D",), [], "confirmado", "2016-01-01",
                        ("salvo a entidade de investimento", "a lei permitir", "sócios consultados", "Comissão de Valores Mobiliários", "oferta pública",
                         "valor justo por meio do resultado")),
    "TG36-31-ENTIDADE-DE-INVESTIMENTO": (GI, "NBCTG36R3", ("itens 27 a 33", "B85E"), [], "confirmado", "2016-01-01",
                                         ("não é, ela mesma, entidade de investimento", "atividade principal")),
    "TG40-25-VALOR-JUSTO": (IF, "NBCTG40R3", ("itens 25 e 29",), [], "confirmado", "2018-01-01", ("passivo de arrendamento",)),
}
CORRIGIDAS = {"TG36-4-DISPENSA", "TG36-31-ENTIDADE-DE-INVESTIMENTO", "TG40-25-VALOR-JUSTO"}   # achadas na conferência das 21
NOVAS = {"TG52-7-QUEM-PODE-OPTAR", "TG52-20-AO-OPTAR", "TG40-30A-ENERGIA-DA-NATUREZA"}
PESQUISA = {
    "rtc": "> **Última pesquisa:** 2026-12-28 (normas: lacuna, só a Resolução CGSN 191 foi lida; soluções de consulta: Diário "
           "Oficial, nada sobre CBS; lacuna: IBS no CGIBS e site de normas da Receita; decisões judiciais: lacuna, o STF não "
           "abriu, ADIs 8.053 e 8.071; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta)",
    "nbc": "> **Última pesquisa:** 2026-12-28 (normas: CFC e Diário Oficial desde 17/12/2026, mais NBC TG 12, 36 e 40; soluções "
           "de consulta: lacuna, não procuradas; decisões judiciais: lacuna, não procuradas; decisões administrativas: lacuna, "
           "não procuradas; orientação oficial: coberta, CFC no Diário Oficial)"}
CAMPOS = ("antes", "depois", "fonte", "data", "por", "motivo")
ATOS = ("decisao-judicial", "decisao-administrativa", "solucao-de-consulta", "orientacao-oficial")
RE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
RE_CONTROLE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")
RE_NEGA = re.compile(r"(não (?:está|aparece|consta)|nenhuma fonte|nem está)[^.]*(?:fonte oficial|traz a data|oficial lida)", re.I)


# ── leitura ──────────────────────────────────────────────────────────────────────────────────────────────────────────

def _modulo(nome: str, caminho: Path):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FRONT = _modulo("nbc_cfc_f93s4", RAIZ / "scripts" / "nbc_cfc.py").frontmatter


def lf(texto: str) -> str:
    return texto.replace("\r\n", "\n")


def lista(valor) -> list:
    return [x.strip() for x in valor.strip("[]").split(",") if x.strip()] if isinstance(valor, str) else []


def catalogo(texto: str) -> dict:
    """{id: células} da tabela de fontes: id, documento, tipo, versão, origem, data, arquivo, SHA-256."""
    fora = {}
    for l in lf(texto).split("\n"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if l.startswith("|") and len(c) == 8 and c[0] != "ID" and not c[0].startswith("---"):
            fora[c[0]] = c
    return fora


def corpo(texto: str) -> str:
    return " ".join(lf(texto).split("\n---\n", 1)[1].split())


def tema(base: str) -> str:
    return base[:3]


@lru_cache(None)
def atual(base: str) -> dict:
    """{caminho na base: texto} do que está em sdd/kb/."""
    return {f.relative_to(KB / base).as_posix(): lf(f.read_text(encoding="utf-8"))
            for f in sorted((KB / base).rglob("*")) if f.is_file() and f.name != ".DS_Store"}


@lru_cache(None)
def semente(t: str) -> dict:
    return json.loads((SKILLS / TEMAS[t][0] / "semente" / f"{t}-kb.json").read_text(encoding="utf-8"))


@lru_cache(None)
def semente_da_tag(t: str):
    """O texto da semente publicada na v2.75.0, ou None quando a cópia do repositório não traz a tag."""
    r = subprocess.run(["git", "show", f"{TAG}:.agents/skills/{TEMAS[t][0]}/semente/{t}-kb.json"], cwd=str(RAIZ),
                       capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


@lru_cache(None)
def antiga(base: str) -> dict:
    s = json.loads(semente_da_tag(tema(base)))
    return {k.split("/", 1)[1]: lf(v) for k, v in s["arquivos"].items() if k.split("/", 1)[0] == base}


def regras(arquivos: dict) -> dict:
    return {k[6:-3]: v for k, v in arquivos.items() if k.startswith("rules/") and k.endswith(".md")}


def entradas(log: str) -> list:
    return [e for e in re.split(r"(?m)^(?=## \[)", log) if e.startswith("## [")]


def outra_fatia_mudou(base: str) -> bool:
    """A base já tem entrada de log depois da s4 (ou, na base que a s4 não toca, depois da v2.75.0)."""
    es = entradas(atual(base)["log.md"])
    if base in PARADAS:
        return len(es) > len(entradas(antiga(base)["log.md"]))
    onde = [i for i, e in enumerate(es) if MARCA in e.split("\n", 1)[0]]
    return bool(onde) and onde[-1] < len(es) - 1


def mudancas(base: str) -> dict:
    """{id: 'regra' | 'fonte'} do que difere da v2.75.0 em regras e linhas do catálogo."""
    fora = {}
    for tipo, a, d in (("regra", regras(antiga(base)), regras(atual(base))),
                       ("fonte", catalogo(antiga(base)["fontes/CATALOGO.md"]), catalogo(atual(base)["fontes/CATALOGO.md"]))):
        for k in sorted(set(a) | set(d)):
            if a.get(k) != d.get(k):
                fora[k] = tipo
    return fora


# ── conferências, usadas nas bases reais e nos casos de propósito errados ───────────────────────────────────────────

def linhas_de_mudanca(entrada: str) -> dict:
    fora = {}
    for l in entrada.split("\n"):
        m = re.match(r"- mudança `([^`]+)`: (.+)$", l)
        if m:
            pares = re.split(r"(?:^|; )(" + "|".join(CAMPOS) + r"): ", m[2])
            fora[m[1]] = {k: v.strip() for k, v in zip(pares[1::2], pares[2::2])}
    return fora


def faltas_do_log(base: str, antes: str, depois: str, ids: set) -> list:
    if not depois.startswith(antes.rstrip("\n")):
        velhas, novas = entradas(antes), entradas(depois)
        qual = next((v.split("\n", 1)[0] for i, v in enumerate(velhas)
                     if i >= len(novas) or novas[i].strip() != v.strip()), "cabeçalho")
        return [f"{base}: entrada antiga mudou: {qual}"]
    fora = []
    linhas = {}
    for e in entradas(depois)[len(entradas(antes)):]:
        titulo = e.split("\n", 1)[0]
        if "] revisar" in titulo:
            fora.append(f"{base}: entrada revisar nova: {titulo}")
        if MARCA in titulo:
            linhas.update(linhas_de_mudanca(e))
    for i in sorted(ids):
        faltam = [c for c in CAMPOS if not linhas.get(i, {}).get(c)]
        if faltam:
            fora.append(f"{base}: {i}: falta {', '.join(faltam)}")
    return fora


def capturas_mudadas(base: str, antes: dict, depois: dict) -> list:
    """Registro de captura publicado não muda nunca: vale também depois que outra fatia mexer na base."""
    return [f"{base}: {k} mudou" for k, v in antes.items()
            if re.fullmatch(r"fontes/registro-captura-.*\.txt", k) and depois.get(k) != v]


def faltas_das_fontes(base: str, antes: dict, depois: dict, so_capturas: bool = False) -> list:
    """Captura intocada, valores antigos guardados no log e a leitura de cada fonte nova ou relida."""
    fora = capturas_mudadas(base, antes, depois)
    if so_capturas:
        return fora
    a, d = catalogo(antes["fontes/CATALOGO.md"]), catalogo(depois["fontes/CATALOGO.md"])
    novo_log = depois["log.md"][len(antes["log.md"].rstrip("\n")):]
    leituras = "\n".join(v for k, v in depois.items() if k == "fontes/CATALOGO.md" or (k.startswith("fontes/registro-") and k not in antes))
    for i in sorted(set(a) | set(d)):
        va, vd = a.get(i), d.get(i)
        if va and (not vd or [va[4], va[5], va[7]] != [vd[4], vd[5], vd[7]]):
            for rotulo, x in (("origem", va[4]), ("data", va[5]), ("SHA-256", va[7])):
                if x not in novo_log:
                    fora.append(f"{base}: {i}: {rotulo} anterior fora do log")
        if vd and (not va or [va[4], va[5], va[7]] != [vd[4], vd[5], vd[7]]):
            bloco = re.search(rf"(?ms)^- `{re.escape(i)}`: (.+?)(?=^- `|^\s*$|\Z)", leituras)
            texto = bloco[1] if bloco else ""
            if not re.fullmatch(r"[0-9a-f]{64}", vd[7]):
                fora.append(f"{base}: {i}: sem SHA-256")
            if not re.fullmatch(r"\d{4}-\d\d-\d\d", vd[5]):
                fora.append(f"{base}: {i}: sem data de leitura")
            for campo in ("método:", "cópia permanente:"):
                if campo not in texto:
                    fora.append(f"{base}: {i}: sem {campo[:-1]}")
            c = re.search(r"cópia permanente: (.+)", texto)
            if c and not re.match(r"(https?://\S+|não existe)", c[1]):
                fora.append(f"{base}: {i}: cópia permanente sem endereço")
    return fora


def limites(s: dict) -> list:
    """O que o motor dos revisores ainda não trata (DEC-8), procurado numa semente: [(número do limite, item)]."""
    fora, arq = [], s["arquivos"]
    bases = sorted({k.split("/", 1)[0] for k in arq})
    for b in bases:
        cat = catalogo(arq.get(f"{b}/fontes/CATALOGO.md", ""))
        fichas = {k.rsplit("/", 1)[1][:-3]: v for k, v in arq.items() if k.startswith(f"{b}/fontes/fichas/") and k.endswith(".md")}
        atos = {i for i, c in cat.items() if any(t in c[2] for t in ATOS)} | set(fichas)
        rs = {k.rsplit("/", 1)[1][:-3]: v for k, v in arq.items() if k.startswith(f"{b}/rules/") and k.endswith(".md")}
        for i in sorted(atos):
            if i in cat and cat[i][6] not in ("—", "-", ""):
                fora.append((1, f"{b}: {i} tem arquivo guardado"))
            if RE_CONTROLE.search(i):
                fora.append((4, f"{b}: {i!r} tem caractere de controle"))
            elif not RE_ID.fullmatch(i):
                fora.append((2, f"{b}: {i} fora da forma de id"))
        for i, t in sorted(fichas.items()):
            if not re.match(r"---\r?\n", t):
                fora.append((3, f"{b}: a ficha {i} não começa com ---"))
        for i, t in sorted(rs.items()):
            fm = FRONT(t)
            f = fm.get("fonte") if isinstance(fm.get("fonte"), dict) else {}
            for x in [f.get("id")] + lista(fm.get("apoio")) + lista(fm.get("conflito_com")):
                if x and x not in cat and x not in rs:
                    fora.append((5, f"{b}: {i} cita {x}, fora do catálogo"))
            for j in rs:
                if j.startswith(i + "."):
                    fora.append((7, f"{b}: {i} é o começo de {j}"))
    return fora


class Bases(Sandbox):
    def setUp(self):
        super().setUp()
        if semente_da_tag("nbc") is None:
            motivo = f"o repositório não traz a tag {TAG}: sem ela não há com o que comparar"
            if os.environ.get("CI"):
                self.fail(motivo)
            self.skipTest(motivo)

    def paradas_na_s4(self, *bases):
        """As bases em que a s4 ainda é a última mudança. Sem nenhuma, o teste é pulado e diz quais mudaram depois."""
        ficam = [b for b in bases if not outra_fatia_mudou(b)]
        if not ficam:
            self.skipTest("mudadas por outra fatia depois da s4: " + ", ".join(bases))
        return ficam

    # ── AT-001 ────────────────────────────────────────────────────────────────────────────────────────────────

    def confere_regra(self, rid: str) -> None:
        base, fonte, loc, apoio, status, de, trechos = REGRAS[rid]
        texto = regras(atual(base)).get(rid, "")
        self.assertTrue(texto, f"falta a regra {rid}")
        fm = FRONT(texto)
        self.assertEqual((fm["fonte"]["id"], lista(fm.get("apoio")), fm["status"], fm["vigencia"]["de"], fm["vigencia"].get("ate")),
                         (fonte, apoio, status, de, None), rid)
        for t in loc:
            self.assertIn(t, fm["fonte"]["localizador"], rid)
        for t in trechos:
            self.assertIn(t, corpo(texto), rid)

    def test_f93s4_at001_as_cinco_regras_rtc(self):
        feitas = self.paradas_na_s4(DOC, LEG)
        for rid, v in REGRAS.items():
            if rid not in NOVAS and v[0] in feitas:
                with self.subTest(rid):
                    self.confere_regra(rid)
                    velha, nova = regras(antiga(v[0]))[rid], regras(atual(v[0]))[rid]
                    self.assertEqual(FRONT(velha).get("conflito_com"), FRONT(nova).get("conflito_com"))
        if DOC in feitas:   # na NF-e entraram só o apoio e as frases do alcance: o resto do texto segue lá
            rid = "NFE-UB12-10-PRODUCAO-SEM-REJEICAO"
            velha, nova = FRONT(regras(antiga(DOC))[rid]), FRONT(regras(atual(DOC))[rid])
            self.assertEqual(velha, {k: v for k, v in nova.items() if k != "apoio"})

    def test_f93s4_at001_nenhuma_confirmada_sobre_noticia(self):
        for base in (DOC, LEG):
            cat = catalogo(atual(base)["fontes/CATALOGO.md"])
            for rid, t in regras(atual(base)).items():
                fm = FRONT(t)
                if fm["status"] == "confirmado":
                    self.assertNotIn("orientacao-oficial", cat[fm["fonte"]["id"]][2], f"{rid}: confirmada sobre notícia")

    # ── AT-002 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at002_tipos_do_catalogo(self):
        for base in self.paradas_na_s4(*MUDAM):
            with self.subTest(base):
                a, d = catalogo(antiga(base)["fontes/CATALOGO.md"]), catalogo(atual(base)["fontes/CATALOGO.md"])
                mudou = {i for i in a if d.get(i, [None] * 3)[2] != a[i][2]}
                self.assertEqual(mudou, ORIENTACAO.get(base, set()))
                for i in mudou:
                    self.assertEqual((a[i][2], d[i][2]), ("ato-tecnico", "orientacao-oficial"), i)
                    self.assertEqual(a[i][:2] + a[i][3:], d[i][:2] + d[i][3:], i)   # só o tipo mudou na linha
                self.assertEqual({i: d[i][2] for i in d if i not in a},
                                 {i: t for (b, i), t in FONTES_NOVAS.items() if b == base})

    def test_f93s4_at002_legenda_dos_dois_catalogos(self):
        for base in (DOC, LEG):
            with self.subTest(base):
                m = re.search(r"(?m)^## Degraus.*\n\n(.+)$", atual(base)["fontes/CATALOGO.md"])
                self.assertIsNotNone(m, "sem a legenda de degraus")
                partes = {re.match(r"`([a-z-]+)`", p.strip())[1]: p for p in m[1].split(" · ")}
                self.assertIn("comunicado", partes["orientacao-oficial"])
                self.assertIn("notícia", partes["orientacao-oficial"])
                self.assertNotIn("notícia", partes["ato-tecnico"])
                ordem = list(partes)
                self.assertLess(ordem.index("ato-tecnico"), ordem.index("orientacao-oficial"))
                self.assertLess(ordem.index("orientacao-oficial"), ordem.index("doutrina"))

    # ── AT-003 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at003_alerta_do_adiamento_cita_a_agu(self):
        for base in self.paradas_na_s4(DOC, LEG):
            with self.subTest(base):
                alerta = "\n".join(l for l in atual(base)["index.md"].split("\n") if l.startswith(">"))
                for t in ("AGU-NOT-20261221", "8.053", "8.071", "21/12/2026", "01/03/2027", "efeitos vinculantes",
                          "a decisão não foi lida", "Plenário ainda pode mudá-la"):
                    self.assertIn(t, alerta)
                self.assertRegex(alerta, r"destaque[^>]*[Ff]onte secundária")

    def test_f93s4_at003_ninguem_nega_a_data_da_nfse(self):
        for arq, texto in atual(DOC).items():
            if arq == "log.md" or arq in antiga(DOC) and arq.startswith("fontes/registro-captura-"):
                continue
            for l in texto.split("\n"):
                if "31/12/2026" in l:
                    self.assertIsNone(RE_NEGA.search(l), f"{arq}: {l[:200]}")

    def test_f93s4_at003_a_procura_acusa_as_frases_antigas(self):
        achados = [arq for arq, t in antiga(DOC).items() if arq != "log.md" and not arq.startswith("fontes/")
                   and any("31/12/2026" in l and RE_NEGA.search(l) for l in t.split("\n"))]
        self.assertEqual(len(achados), 5, achados)

    # ── AT-004 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at004_ato_nao_lido_so_como_lacuna(self):
        for base in self.paradas_na_s4(DOC, LEG):
            with self.subTest(base):
                arq = atual(base)
                self.assertFalse([k for k in arq if k.startswith("fontes/fichas/")])
                for i, c in catalogo(arq["fontes/CATALOGO.md"]).items():
                    self.assertNotIn("decisao-judicial", c[2], i)
                    self.assertNotIn("stf.jus.br", c[4], i)
                for rid, t in regras(arq).items():
                    fm = FRONT(t)
                    citados = [fm["fonte"]["id"]] + lista(fm.get("apoio")) + lista(fm.get("conflito_com"))
                    self.assertFalse([x for x in citados if re.search(r"ADI-?8|STF", x)], rid)
                self.assertIn("decisões judiciais: lacuna, o STF não abriu, ADIs 8.053 e 8.071", arq["index.md"])

    # ── AT-005 e AT-006 ───────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at005_regras_da_nbc_tg_52(self):
        self.paradas_na_s4(QG)
        for rid in ("TG52-7-QUEM-PODE-OPTAR", "TG52-20-AO-OPTAR"):
            with self.subTest(rid):
                self.confere_regra(rid)

    def test_f93s4_at005_tg_52_deixa_de_ser_minuta(self):
        self.paradas_na_s4(QG)
        arq = atual(QG)
        self.assertNotIn("CPC 52", arq["reference/em-consulta.md"])
        linha = [l for l in arq["reference/correspondencia.md"].split("\n") if l.startswith("| 52 |")]
        self.assertEqual(len(linha), 1)
        for t in ("21/12/2026", "| 52 | IFRS 19 |"):
            self.assertIn(t, linha[0])
        self.assertNotIn("sem NBC TG correspondente", arq["reference/correspondencia.md"])

    def test_f93s4_at006_regra_de_energia(self):
        self.paradas_na_s4(IF)
        self.confere_regra("TG40-30A-ENERGIA-DA-NATUREZA")

    def test_f93s4_at006_as_tres_regras_corrigidas(self):
        for rid in sorted(CORRIGIDAS):
            self.paradas_na_s4(REGRAS[rid][0])
            with self.subTest(rid):
                self.confere_regra(rid)

    def test_f93s4_at006_as_tres_normas_apontam_para_o_cfc(self):
        for base in self.paradas_na_s4(RP, GI, IF):
            fid, sha = next((i, s) for (b, i), s in RELIDAS.items() if b == base)
            with self.subTest(fid):
                c = catalogo(atual(base)["fontes/CATALOGO.md"])[fid]
                self.assertTrue(c[4].startswith("https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG"), c[4])
                self.assertTrue(c[7].startswith(sha), c[7])
                self.assertEqual(c[5], DIA)
                self.assertNotRegex(c[1], r"sem as? Revis\S+ NBC[^|]*33")
                if fid == "NBCTG40R3":
                    self.assertIn("sem as Revisões NBC 13 e 22", c[1])

    def prova(self, nome: str) -> dict:
        f = PROVAS / nome
        self.assertTrue(f.is_file(), f"falta a conferência {nome}")
        return {x["regra"]: x for x in json.loads(f.read_text(encoding="utf-8"))["regras"]}

    def confere_prova(self, nome: str, esperadas: dict) -> None:
        """Cada regra esperada está na conferência, com o texto que está na base hoje e resultado confere."""
        lidas = self.prova(nome)
        self.assertEqual(faltas_da_prova(lidas, esperadas), [])

    def test_f93s4_at006_as_21_regras_conferidas_no_texto_novo(self):
        ficam = self.paradas_na_s4(RP, GI, IF)
        esperadas = {}
        for base in (RP, GI, IF):
            ids = {i for (b, i) in RELIDAS if b == base}
            for rid, t in regras(antiga(base)).items():
                fm = FRONT(t)
                if fm["fonte"]["id"] in ids or ids & set(lista(fm.get("conflito_com"))):
                    esperadas[rid] = regras(atual(base))[rid] if base in ficam else None
        self.assertEqual(len(esperadas), 21)
        self.confere_prova("conferencia-21-regras.json", esperadas)

    # ── AT-007 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at007_ultima_pesquisa(self):
        for base in self.paradas_na_s4(*MUDAM, *PARADAS):
            with self.subTest(base):
                achadas = [l for l in atual(base)["index.md"].split("\n") if "Última pesquisa:" in l]
                self.assertEqual(achadas, [PESQUISA[tema(base)]] if base in MUDAM else [])
                for t in ("normas:", "soluções de consulta:", "decisões judiciais:", "decisões administrativas:", "orientação oficial:"):
                    self.assertTrue(all(t in l for l in achadas), t)

    # ── AT-008 e AT-009: a base do aluno ──────────────────────────────────────────────────────────────────────

    def instala(self, t: str, destino: Path) -> None:
        """O aluno com a base da v2.75.0: a semente da tag, instalada pelo revisor de hoje."""
        velha = self.tmp / f"{t}-velha.json"
        with open(velha, "w", encoding="utf-8", newline="\n") as f:   # Path.write_text só tem newline no Python 3.10
            f.write(semente_da_tag(t))
        destino.mkdir()
        rc, out = self.rev(t, "instalar", destino, sem=velha)
        self.assertEqual(rc, 0, out)

    def rev(self, t: str, *args, sem: Path | None = None) -> tuple:
        skill, script, var = TEMAS[t]
        env = dict(self.env, **({var: str(sem)} if sem else {}))
        rc, out, err = self.roda([PYTHON, "-B", SKILLS / skill / "scripts" / script, *args], self.tmp, env=env)
        self.assertNotIn("Traceback", out + err)
        return rc, out + err

    def itens(self, t: str, p: Path) -> list:
        rc, out = self.rev(t, "novidades", p)
        self.assertEqual(rc, 0, out)
        return re.findall(r"(?m)^(?:regra|ficha) \d+ de \d+ · \S+ · (\S+)", out)

    def reprova(self, p: Path, base: str) -> str:
        rc, out, err = self.roda([PYTHON, "-B", VALIDADOR, p / "sdd" / "kb" / base], self.tmp)
        return "" if rc == 0 else (out + err)[-600:]

    def uma_ordem(self, t: str, origem: Path, n: int, ordem: list) -> list:
        p, ruins = self.tmp / f"{t}-ordem-{n}", []
        shutil.copytree(origem, p)
        for k, iid in enumerate(ordem):
            rc, out = self.rev(t, "decidir", p, iid, "trazer", "--quem", "Contadora Exemplo", "--quando", f"2027-01-04T10:{k:02d}Z")
            if rc and iid in self.itens(t, p):   # o ato que veio junto da regra não é mais item: não é recusa
                ruins.append(f"ordem {n}: {iid} recusado: {out[-300:]}")
            for b in sorted({x.name for x in (p / "sdd" / "kb").iterdir() if x.is_dir()} & set(MUDAM)):
                erro = self.reprova(p, b)
                if erro:
                    ruins.append(f"ordem {n}: {b} reprovada depois de {iid}: {erro}")
        for b in (x for x in MUDAM if tema(x) == t):
            cat = catalogo((p / f"sdd/kb/{b}/fontes/CATALOGO.md").read_text(encoding="utf-8"))
            ruins += [f"ordem {n}: {b}: {i} ficou {cat[i][2]}" for i in ORIENTACAO.get(b, ()) if cat[i][2] != "orientacao-oficial"]
        sobra = self.itens(t, p)
        return ruins + ([f"ordem {n}: sobraram {sobra}"] if sobra else [])

    def oito_ordens(self, t: str, esperados: set) -> None:
        bases = [b for b in MUDAM + PARADAS if tema(b) == t]
        self.paradas_na_s4(*[b for b in bases if b in MUDAM])
        origem = self.tmp / f"aluno-{t}"
        self.instala(t, origem)
        todos = self.itens(t, origem)
        ids = {x.rsplit("/", 1)[-1].replace(".md", "") for x in todos}
        self.assertLessEqual(esperados, ids)
        if not any(outra_fatia_mudou(b) for b in bases):   # fatia posterior pode trazer mais itens ao mesmo aluno
            self.assertEqual(ids, esperados)
        sorteio = random.Random(7)
        ordens = [todos, todos[::-1]] + [sorteio.sample(todos, len(todos)) for _ in range(6)]
        with ThreadPoolExecutor(4) as varios:
            ruins = [r for rs in varios.map(lambda a: self.uma_ordem(t, origem, *a), enumerate(ordens)) for r in rs]
        self.assertEqual(ruins, [])

    def test_f93s4_at008_oito_ordens_nas_bases_rtc(self):
        # as 3 notícias da NFS-e chegam junto da regra que as cita: não são item à parte
        sozinhos = {i for b in (DOC, LEG) for i in ORIENTACAO[b] if not i.startswith("NFSE-NOT-")}
        self.oito_ordens("rtc", sozinhos | {r for r, v in REGRAS.items() if tema(v[0]) == "rtc"})

    def test_f93s4_at008_oito_ordens_nas_bases_nbc(self):
        self.oito_ordens("nbc", NOVAS | CORRIGIDAS | {"OTCFC1"})

    def test_f93s4_at009_o_texto_do_aluno_so_sai_com_a_decisao_dele(self):
        self.paradas_na_s4(DOC)
        p = self.tmp / "aluno"
        self.instala("rtc", p)
        rid, fid = "NFSE-SIMPLES-EMISSOR-NACIONAL", "NFSE-NOT-20261208-REL"
        regra, cat = p / f"sdd/kb/{DOC}/rules/{rid}.md", p / f"sdd/kb/{DOC}/fontes/CATALOGO.md"
        regra.write_text(regra.read_text(encoding="utf-8") + "\nNota do escritório: conferir com a prefeitura.\n", encoding="utf-8")
        cat.write_text(cat.read_text(encoding="utf-8").replace("Notícia oficial do CGNFS-e, de 08/12/2026", "Aviso do portal, de 08/12/2026"),
                       encoding="utf-8")
        da_regra, do_cat = regra.read_text(encoding="utf-8"), cat.read_text(encoding="utf-8")
        rc, out = self.rev("rtc", "novidades", p)      # a skill nova chegou; nenhuma decisão ainda
        self.assertEqual((rc, regra.read_text(encoding="utf-8"), cat.read_text(encoding="utf-8")), (0, da_regra, do_cat))
        self.assertIn("você mudou esta regra", out)
        self.assertIn("você mudou este ato", out)

        def traz(iid):
            rc, out = self.rev("rtc", "decidir", p, iid, "trazer", "--quem", "Contadora Exemplo", "--quando", "2027-01-04T10:00Z")
            self.assertEqual(rc, 0, out)
        traz(rid)
        traz("NFSE-LEIAUTE-NT009-PRODUCAO")           # a regra que cita a notícia vem; a linha editada fica e vira item
        self.assertIn("Aviso do portal, de 08/12/2026", cat.read_text(encoding="utf-8"))
        traz(next(x for x in self.itens("rtc", p) if fid in x))
        self.assertNotIn("Aviso do portal, de 08/12/2026", cat.read_text(encoding="utf-8"))
        guardado = "\n".join(f.read_text(encoding="utf-8") for f in sorted((p / "sdd").rglob("*.md"))
                             if f not in (regra, cat))
        self.assertIn("Nota do escritório: conferir com a prefeitura.", guardado)
        self.assertIn("Aviso do portal, de 08/12/2026", guardado)
        self.assertEqual(self.reprova(p, DOC), "")

    # ── AT-010 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at010_as_sementes_nao_caem_nos_limites(self):
        for t in TEMAS:
            self.assertEqual(limites(semente(t)), [], t)

    def test_f93s4_at010_cada_limite_e_acusado(self):
        cab = "| ID | Documento | Degrau | Versão | Origem | Capturado em | Arquivo | SHA-256 |\n|---|---|---|---|---|---|---|---|\n"
        linha = "| {} | Ato fictício | {} | 2026 | https://exemplo.invalid | 2026-12-20 | {} | — |\n"

        def s(cat="", **arqs):
            base = {"rtc-legislacao/fontes/CATALOGO.md": cab + linha.format("LEI-1", "lei-ordinaria", "—") + cat}
            return {"arquivos": dict(base, **{"rtc-legislacao/" + k: v for k, v in arqs.items()})}

        def r(fonte="LEI-1", apoio=""):
            return f"---\nregra: X\nfonte:\n  id: {fonte}\n  localizador: art. 1\n{apoio}status: premissa\nconflito_com: []\n---\n\n# X\n"

        casos = [
            (1, "PR-1", s(linha.format("PR-1", "orientacao-oficial", "pr-1.pdf"))),
            (2, "PR 1", s(linha.format("PR 1", "orientacao-oficial", "—"))),
            (2, "PRÉ-1", s(linha.format("PRÉ-1", "decisao-judicial", "—"))),
            (3, "DEC-1", s(linha.format("DEC-1", "decisao-judicial", "—"), **{"fontes/fichas/DEC-1.md": "\ufeff---\nficha: DEC-1\n---\n"})),
            (3, "DEC-1", s(linha.format("DEC-1", "decisao-judicial", "—"), **{"fontes/fichas/DEC-1.md": "--- \nficha: DEC-1\n---\n"})),
            (4, "PR", s(linha.format("PR\x1b1", "orientacao-oficial", "—"))),
            (5, "SC-9", s(**{"rules/R-1.md": r(apoio="apoio: [SC-9]\n")})),
            (5, "LEI-9", s(**{"rules/R-1.md": r(fonte="LEI-9")})),
            (7, "TG48-3.1", s(**{"rules/TG48-3.1.md": r(), "rules/TG48-3.1.1.md": r()})),
        ]
        self.assertEqual(limites(s(linha.format("PR-1", "orientacao-oficial", "—"), **{"rules/R-1.md": r(apoio="apoio: [PR-1]\n")})), [])
        for n, item, ruim in casos:
            with self.subTest(f"limite {n}: {item}"):
                achados = limites(ruim)
                self.assertEqual([x[0] for x in achados], [n], achados)
                self.assertIn(item, achados[0][1])

    # ── AT-011 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at011_o_resto_das_bases_fica_igual(self):
        esperado = {b: {r for r, v in REGRAS.items() if v[0] == b} for b in MUDAM}
        for base in self.paradas_na_s4(*MUDAM, *PARADAS):
            with self.subTest(base):
                a, d = regras(antiga(base)), regras(atual(base))
                self.assertEqual({r for r in set(a) | set(d) if a.get(r) != d.get(r)}, esperado.get(base, set()))
                for r in a:
                    self.assertEqual(FRONT(a[r])["status"], FRONT(d[r])["status"], r)
                if base in PARADAS:
                    self.assertEqual(atual(base), antiga(base))

    def test_f93s4_at011_totais_e_conflito_do_adiamento(self):
        self.paradas_na_s4(DOC, LEG)
        com = [r for b in (DOC, LEG) for r, t in regras(atual(b)).items() if ADIAMENTO in lista(FRONT(t).get("conflito_com"))]
        self.assertEqual(len(com), 14)
        if len(self.paradas_na_s4(*MUDAM, *PARADAS)) == len(MUDAM + PARADAS):
            self.assertEqual(sum(len(regras(atual(b))) for b in MUDAM + PARADAS), 478)

    def test_f93s4_at011_bases_validas_e_sementes_iguais(self):
        for b in MUDAM + PARADAS:
            self.assertEqual(self.reprova(RAIZ, b), "", b)
        for t in TEMAS:
            rc, out = self.rev(t, "semente", RAIZ, "--conferir")
            self.assertEqual(rc, 0, out)

    # ── AT-012 e AT-013 ───────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at012_log_de_cada_mudanca(self):
        for base in MUDAM + PARADAS:
            with self.subTest(base):
                ids = set() if base in PARADAS or outra_fatia_mudou(base) else set(mudancas(base))
                self.assertEqual(faltas_do_log(base, antiga(base)["log.md"], atual(base)["log.md"], ids), [])
                if base in MUDAM:
                    self.assertTrue([e for e in entradas(atual(base)["log.md"])
                                     if e.startswith(f"## [{DIA}] ingerir | {MARCA}")], "sem a entrada da s4")

    def test_f93s4_at012_arquivos_alterados_e_pendente_de_revisao(self):
        for base in self.paradas_na_s4(*MUDAM):
            with self.subTest(base):
                indice = atual(base)["index.md"]
                self.assertIn("> **Revisado por:** PENDENTE DE REVISÃO", indice)
                secao = indice.split("## Alterado desde a última revisão", 1)[1].split("\n## ", 1)[0]
                editados = {k for k in set(atual(base)) | set(antiga(base)) if atual(base).get(k) != antiga(base).get(k)}
                for k in sorted(editados - {"log.md", "RULE_MAP.md"}):
                    self.assertIn(f"- {k} — {DIA} (ingerir)", secao)
                self.assertEqual(len(re.findall(r"(?m)^- (\S+) — ", secao)), len(set(re.findall(r"(?m)^- (\S+) — ", secao))))

    def test_f93s4_at012_log_errado_e_acusado(self):
        antes = "# Log\n\n## [2026-12-17] criar | Base\n\n- arquivos: a.md\n"
        cheia = "antes: x; depois: y; fonte: z; data: 2026-12-28; por: Ana; motivo: norma nova"
        nova = f"\n## [{DIA}] ingerir | {MARCA}\n\n- mudança `R-1`: {cheia}\n"
        self.assertEqual(faltas_do_log("b", antes, antes + nova, {"R-1"}), [])
        self.assertEqual(faltas_do_log("b", antes, antes + nova.replace("; motivo: norma nova", ""), {"R-1"}), ["b: R-1: falta motivo"])
        self.assertIn("R-2", faltas_do_log("b", antes, antes + nova, {"R-1", "R-2"})[0])
        velha = faltas_do_log("b", antes, antes.replace("a.md", "b.md") + nova, {"R-1"})
        self.assertEqual(velha, ["b: entrada antiga mudou: ## [2026-12-17] criar | Base"])
        self.assertIn("revisar", faltas_do_log("b", antes, antes + nova.replace("ingerir", "revisar"), {"R-1"})[0])

    def test_f93s4_at013_prova_das_fontes(self):
        for base in MUDAM + PARADAS:
            with self.subTest(base):
                self.assertEqual(faltas_das_fontes(base, antiga(base), atual(base), outra_fatia_mudou(base)), [])
        for (base, fid), sha in RELIDAS.items():
            if not outra_fatia_mudou(base):
                self.assertTrue(catalogo(atual(base)["fontes/CATALOGO.md"])[fid][7].startswith(sha), fid)

    def test_f93s4_at013_fonte_sem_prova_e_acusada(self):
        cab = "| ID | Documento | Degrau | Versão | Origem | Capturado em | Arquivo | SHA-256 |\n|---|---|---|---|---|---|---|---|\n"
        x, y = "a" * 64, "b" * 64

        def base(origem, data, sha, nota="", log="", cap="igual"):
            return {"fontes/CATALOGO.md": f"{cab}| N-1 | Norma | ato-normativo | 2026 | {origem} | {data} | — | {sha} |\n\n{nota}\n",
                    "log.md": "# Log\n" + log, "fontes/registro-captura-2026-12-19.txt": cap}

        velha = base("https://antiga.invalid", "2026-12-17", x)
        nota = "- `N-1`: método: SHA-256 do arquivo; cópia permanente: não existe\n"
        log = f"antes: https://antiga.invalid, 2026-12-17, {x}"
        boa = base("https://nova.invalid", DIA, y, nota, log)
        self.assertEqual(faltas_das_fontes("b", velha, boa), [])
        casos = {"b: fontes/registro-captura-2026-12-19.txt mudou": base("https://nova.invalid", DIA, y, nota, log, "outro"),
                 "b: N-1: SHA-256 anterior fora do log": base("https://nova.invalid", DIA, y, nota, log.replace(x, "")),
                 "b: N-1: origem anterior fora do log": base("https://nova.invalid", DIA, y, nota, log.replace("antiga", "z")),
                 "b: N-1: data anterior fora do log": base("https://nova.invalid", DIA, y, nota, log.replace("2026-12-17", "")),
                 "b: N-1: sem SHA-256": base("https://nova.invalid", DIA, "—", nota, log),
                 "b: N-1: sem data de leitura": base("https://nova.invalid", "ontem", y, nota, log),
                 "b: N-1: sem método": base("https://nova.invalid", DIA, y, nota.replace("método: SHA-256 do arquivo; ", ""), log),
                 "b: N-1: sem cópia permanente": base("https://nova.invalid", DIA, y, "- `N-1`: método: arquivo\n", log),
                 "b: N-1: cópia permanente sem endereço": base("https://nova.invalid", DIA, y, nota.replace("não existe", "talvez"), log)}
        for falta, ruim in casos.items():
            with self.subTest(falta):
                self.assertEqual(faltas_das_fontes("b", velha, ruim), [falta])
                # outra fatia mexeu depois: só a captura continua valendo
                self.assertEqual(faltas_das_fontes("b", velha, ruim, True), [falta] if falta.endswith(".txt mudou") else [])

    # ── AT-014 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f93s4_at014_as_oito_regras_conferidas_no_texto_oficial(self):
        ficam = self.paradas_na_s4(DOC, LEG, QG, IF)
        self.confere_prova("conferencia-8-regras.json",
                           {r: regras(atual(v[0])).get(r, "") if v[0] in ficam else None for r, v in REGRAS.items()
                            if r not in CORRIGIDAS})

    def test_f93s4_at014_conferencia_errada_e_acusada(self):
        ok = {"R-1": {"regra": "R-1", "texto_sha": impressao("texto"), "itens": ["item 7"], "resultado": "confere"}}
        self.assertEqual(faltas_da_prova(ok, {"R-1": "texto"}), [])
        self.assertEqual(faltas_da_prova(ok, {"R-1": "texto", "R-2": "x"}), ["R-2: falta na conferência"])
        self.assertEqual(faltas_da_prova(ok, {"R-1": "texto mudado"}), ["R-1: mudou depois da conferência"])
        self.assertEqual(faltas_da_prova({"R-1": dict(ok["R-1"], resultado="diverge")}, {"R-1": "texto"}), ["R-1: diverge"])
        self.assertEqual(faltas_da_prova({"R-1": dict(ok["R-1"], itens=[])}, {"R-1": "texto"}), ["R-1: sem o item lido"])


def impressao(texto: str) -> str:
    """Os 16 primeiros do SHA-256: o hash inteiro pode trazer 11 dígitos seguidos, que o publish-gate barra (LM-012)."""
    return hashlib.sha256(lf(texto).encode("utf-8")).hexdigest()[:16]


def faltas_da_prova(lidas: dict, esperadas: dict) -> list:
    """`esperadas` é {regra: texto de hoje}; None quando outra fatia já mudou a base, e aí o texto não é comparado."""
    fora = []
    for rid, texto in sorted(esperadas.items()):
        x = lidas.get(rid)
        if not x:
            fora.append(f"{rid}: falta na conferência")
        elif texto is not None and x.get("texto_sha") != impressao(texto):
            fora.append(f"{rid}: mudou depois da conferência")
        elif not x.get("itens"):
            fora.append(f"{rid}: sem o item lido")
        elif x.get("resultado") != "confere":
            fora.append(f"{rid}: {x.get('resultado')}")
    return fora


if __name__ == "__main__":
    unittest.main()
