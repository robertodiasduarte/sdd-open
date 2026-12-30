#!/usr/bin/env python3
"""F107 s1 — treze regras NBC mais exatas, a regra nova dos itens 19A e 19B da NBC TG 40 e a Revisão NBC 31 no site do CFC.

O que mudou é medido contra a semente da v2.76.0, tirada da tag. A prova de conteúdo vale enquanto a s1 for a última entrada
do log de cada base: quando outra fatia mudar a base, o teste daquela base é pulado e diz por quê.
"""
from __future__ import annotations

import json
import os
import random
import re
import shutil
import subprocess
import unittest
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import test_f93_bases_s4 as s4
from apoio import PYTHON, RAIZ, Sandbox

# do módulo da s4 vêm só as funções; as classes de teste dele não são importadas pelo nome, para não rodarem duas vezes
FRONT, atual, catalogo, corpo, entradas, impressao = s4.FRONT, s4.atual, s4.catalogo, s4.corpo, s4.entradas, s4.impressao
lf, linhas_de_mudanca, regras = s4.lf, s4.linhas_de_mudanca, s4.regras
TAG, QUEM, MARCA = "v2.76.0", "Roberto Dias Duarte", "Acertos da F107 (s1)"
SEMENTE = ".agents/skills/sdd-nbc-review/semente/nbc-kb.json"
REVISOR = RAIZ / ".agents" / "skills" / "sdd-nbc-review" / "scripts" / "nbc_review.py"
PROVA = RAIZ / "sdd" / "reports" / "evidence" / "KB_ACERTOS_s1" / "conferencia-14-regras.json"
AT, DC, GI, IF, QG, RP = ("nbc-ativos", "nbc-demonstracoes-contabeis", "nbc-grupos-e-investimentos",
                          "nbc-instrumentos-financeiros", "nbc-quadro-geral", "nbc-receitas-e-passivos")
PM = "nbc-pequenas-e-micro"
MUDAM = (AT, DC, GI, IF, QG, RP)
PARADAS = (PM, "nbc-agronegocio", "nbc-entidades-sem-fins-lucrativos")
CFC31 = "https://www1.cfc.org.br/sisweb/SRE/docs/RevisaoNBC31.pdf"
SHA31 = "9f663ae3959e35b5"
DOU = "https://www.in.gov.br/web/dou/-/"
RET51, RET31 = DOU + "aviso-de-retificacao-nbc-tg-51-688776899", DOU + "aviso-de-retificacao-nbc-31-688896216"
# item: (regra, base, localizador, trechos novos, trechos que saem)
ITENS = {
    "01": ("TG40-7-SIGNIFICANCIA", IF, "itens 6, 7, 8 e 20",
           ("a partir de 2027, a Revisão NBC 31 muda só a frase inicial dos itens 8 e 20",
            "A lista do que informar não muda."), ("reescreve os itens 8 e 20",)),
    "02": ("TG40-25-VALOR-JUSTO", IF, "itens 25, 29 e 30",
           ("se o valor justo dela não puder ser medido de forma confiável (29(c))", "a nota traz as informações do item 30"),
           ("em certos casos",)),
    "03": ("TG52-20-AO-OPTAR", QG, "itens 2, 4 a 6A, 13 a 15 e 20; vigência",
           ("também traz o comparativo dos valores, salvo se outra norma permitir ou exigir o contrário",
            "só quando for necessário para entender o período atual (item 15)"), ("o comparativo, de valores e de texto",)),
    "08": ("TG12-13-REVERSAO", RP, "itens 13 a 15, 28 e 34",
           ("com financiamento embutido (na venda, se significativo), os juros saem",
            "em conta de Receita Bruta, para controle, e os juros, em conta de dedução (item 14)"),
           ("O registro fiscal continua pelo valor do documento",)),
    "09": ("TG12-26-QUANDO", RP, "itens 4, 8, 10 a 12, 22, 26 e 27",
           ("Exceções: tributo diferido e certos financiamentos subsidiados (`TG12-11-FORA`), e item não monetário como o "
            "adiantamento por bens e serviços (10).",), ()),
    "10": ("TG25-45-VALOR-PRESENTE", RP, "itens 45 a 47 e 60",
           ("O item 4 da NBC TG 12 dá preferência à norma específica, o que favorece a NBC TG 25. Registrar a taxa",), ()),
    "11": ("TG36-20-PERIODO", GI, "itens 20 e B88",
           ("Controle obtido em 1º de outubro, exercício até dezembro: só o último trimestre",), ("Comprou em outubro",)),
    "13": ("TG36-4-DISPENSA", GI, "itens 4 a 4D",
           ("obrigada a medir todas as controladas", "Consolidadas em IFRS, como editadas pelo IASB, também servem.",
            "não se aplica a planos de benefícios pós-emprego e outros de longo prazo a empregados, que seguem a NBC TG 33 (4A)"),
           ("que mede todas as controladas", "Consolidadas em IFRS também servem")),
    "14": ("TG36-7-CONTROLE", GI, "itens 5 a 18, B58 e B60",
           ("o alcance das decisões, os direitos dos outros, a remuneração e a participação própria (B60)",
            "Some os direitos de quem age pelo investidor (`TG36-B74-AGENTE-DE-FATO`)."), ()),
    "15": ("TG36-B35-MAIORIA", GI, "itens B34 a B50", ("votos potenciais que possam ser exercidos de fato (B47)",),
           ("votos potenciais ou",)),
    "16": ("TG40-14-GARANTIA-E-ATRASO", IF, "itens 14, 18 e 19",
           ("Vale também para outra cláusula descumprida que permita cobrança antecipada, salvo se sanada ou renegociada até "
            "a data das demonstrações (19).",), ()),
    "18": ("TG40-35F-PERDA-ESPERADA", IF, "itens 35F a 35I, 35M e 35N",
           ("Nos demais casos, a exposição é aberta por grau de risco (35M).",), ()),
    "19": ("TG40-42D-TRANSFERENCIA", IF, "itens 42A, 42B, 42D e 42E",
           ("as restrições de uso", "Se o credor só pode cobrar dos ativos cedidos, entra o quadro de valor justo",
            "envolvimento contínuo também é explicado, inclusive em ativo já baixado"), ()),
}
# item: título novo; nos outros itens, o título não muda
TITULOS = {"10": "Provisão é descontada a valor presente quando o efeito é material"}
NOVA = "TG40-19A-OPCAO-DE-VENDA"
RECUSADAS = {"TG36-25-PERDA-DE-CONTROLE": GI, "TG40-31-RISCOS": IF}
CATORZE = {v[0]: v[1] for v in ITENS.values()}
CATORZE[NOVA] = IF


@lru_cache(None)
def da_tag(caminho: str):
    r = subprocess.run(["git", "show", f"{TAG}:{caminho}"], cwd=str(RAIZ), capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


@lru_cache(None)
def antiga(base: str) -> dict:
    s = json.loads(da_tag(SEMENTE))
    return {k.split("/", 1)[1]: lf(v) for k, v in s["arquivos"].items() if k.split("/", 1)[0] == base}


def da_s1(base: str) -> str:
    """A entrada da s1 no log da base, ou texto vazio."""
    return next((e for e in entradas(atual(base)["log.md"]) if MARCA in e.split("\n", 1)[0]), "")


def dia(base: str) -> str:
    m = re.match(r"## \[(\d{4}-\d\d-\d\d)\]", da_s1(base))
    return m[1] if m else ""


def outra_fatia_mudou(base: str) -> bool:
    es = entradas(atual(base)["log.md"])
    if base in PARADAS:
        return len(es) > len(entradas(antiga(base)["log.md"]))
    onde = [i for i, e in enumerate(es) if MARCA in e.split("\n", 1)[0]]
    return bool(onde) and onde[-1] < len(es) - 1


def datas(texto: str) -> dict:
    """{base: updated} do índice geral."""
    return dict(re.findall(r"(?m)^  ([a-z0-9-]+):\n(?:    .*\n)*?    updated: (\S+)", lf(texto)))


def faltas_da_regra(texto: str, loc: str, novos: tuple, saem: tuple) -> list:
    if not texto:
        return ["a regra não existe"]
    achado, c = FRONT(texto)["fonte"]["localizador"], corpo(texto)
    return ([f"localizador: {achado}"] if achado != loc else []) + [f"falta: {t}" for t in novos if t not in c] + \
           [f"ainda traz: {t}" for t in saem if t in c]


def faltas_da_fonte(base: str, cat: str, log: str) -> list:
    """A linha da Revisão NBC 31, a prova da leitura e os valores antigos no log."""
    c, fora = catalogo(cat).get("REVNBC31"), []
    if not c:
        return [f"{base}: sem a linha REVNBC31"]
    if c[4] != CFC31:
        fora.append(f"{base}: origem {c[4]}")
    if not (re.fullmatch(r"[0-9a-f]{64}", c[7]) and c[7].startswith(SHA31)):
        fora.append(f"{base}: SHA-256 {c[7][:16]}")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", c[5]) or c[5] < "2026-12-29":
        fora.append(f"{base}: data de leitura {c[5]}")
    m = re.search(r"(?m)^- `REVNBC31`: (.+)$", cat)
    if not (m and "método: " in m[1] and re.search(r"cópia permanente: (https?://\S+|não existe)", m[1]) and DOU in m[1]):
        fora.append(f"{base}: sem método, cópia permanente ou Diário Oficial")
    if re.search(r"Revis(?:ão|ões) NBC[^.|]*\b31\b[^.|]*LegisWeb", cat):
        fora.append(f"{base}: o catálogo ainda diz que a 31 foi lida no LegisWeb")
    velha = catalogo(antiga(base)["fontes/CATALOGO.md"])["REVNBC31"]
    antes = linhas_de_mudanca(log).get("REVNBC31", {}).get("antes", "")
    fora += [f"{base}: {n} anterior fora do log" for n, k in (("origem", 4), ("data", 5), ("SHA-256", 7)) if velha[k] not in antes]
    return fora


def faltas_do_log(base: str, antes: str, depois: str, ids: set) -> list:
    """As entradas antigas iguais e a da s1 com os 6 campos em cada id."""
    velhas, novas = entradas(antes), entradas(depois)
    for i, v in enumerate(velhas):
        if i >= len(novas) or novas[i].strip() != v.strip():
            return [f"{base}: entrada antiga mudou: {v.split(chr(10), 1)[0]}"]
    minhas = [e for e in novas[len(velhas):] if MARCA in e.split("\n", 1)[0]]
    if len(minhas) != 1:
        return [f"{base}: {len(minhas)} entradas da s1"]
    linhas, fora = linhas_de_mudanca(minhas[0]), []
    for i in sorted(ids):
        faltam = [c for c in s4.CAMPOS if not linhas.get(i, {}).get(c)]
        if faltam:
            fora.append(f"{base}: {i}: falta {', '.join(faltam)}")
        elif linhas[i]["por"] != QUEM:
            fora.append(f"{base}: {i}: por {linhas[i]['por']}")
    return fora


class Acertos(Sandbox):
    def setUp(self):
        super().setUp()
        if da_tag(SEMENTE) is None:
            motivo = f"o repositório não traz a tag {TAG}: sem ela não há com o que comparar"
            if os.environ.get("CI"):
                self.fail(motivo)
            self.skipTest(motivo)

    def ainda_da_s1(self, *bases) -> list:
        ficam = [b for b in bases if not outra_fatia_mudou(b)]
        if not ficam:
            self.skipTest("mudadas por outra fatia depois da s1: " + ", ".join(bases))
        return ficam

    # ── AT-001 e AT-002 ───────────────────────────────────────────────────────────────────────────────────────

    def confere_item(self, n: str) -> None:
        rid, base, loc, novos, saem = ITENS[n]
        self.ainda_da_s1(base)
        velha, nova = regras(antiga(base))[rid], regras(atual(base)).get(rid, "")
        self.assertEqual(faltas_da_regra(nova, loc, novos, saem), [], rid)
        self.assertTrue(faltas_da_regra(velha, loc, novos, saem), f"{rid}: o teste já passava na {TAG}")
        a, d = FRONT(velha), FRONT(nova)
        a["fonte"], d["fonte"] = a["fonte"]["id"], d["fonte"]["id"]
        a["titulo"] = TITULOS.get(n, a["titulo"])
        self.assertEqual(a, d, f"{rid}: mudou mais que o localizador e o título decidido")
        self.assertIn(f"# {rid} — {d['titulo']}\n", nova)

    def test_f107s1_at001_item_01_significancia(self):
        self.confere_item("01")

    def test_f107s1_at001_item_02_valor_justo(self):
        self.confere_item("02")

    def test_f107s1_at001_item_03_ao_optar(self):
        self.confere_item("03")

    def test_f107s1_at001_item_08_reversao(self):
        self.confere_item("08")

    def test_f107s1_at001_item_09_quando(self):
        self.confere_item("09")

    def test_f107s1_at001_item_10_valor_presente(self):
        self.confere_item("10")

    def test_f107s1_at001_item_11_periodo(self):
        self.confere_item("11")

    def test_f107s1_at001_item_13_dispensa(self):
        self.confere_item("13")

    def test_f107s1_at001_item_14_controle(self):
        self.confere_item("14")

    def test_f107s1_at001_item_15_maioria(self):
        self.confere_item("15")

    def test_f107s1_at001_item_16_garantia_e_atraso(self):
        self.confere_item("16")

    def test_f107s1_at001_item_18_perda_esperada(self):
        self.confere_item("18")

    def test_f107s1_at001_item_19_transferencia(self):
        self.confere_item("19")

    def test_f107s1_at002_item_04_regra_nova(self):
        self.ainda_da_s1(IF)
        self.assertNotIn(NOVA, regras(antiga(IF)))
        texto = regras(atual(IF)).get(NOVA, "")
        self.assertTrue(texto, "falta a regra")
        fm = FRONT(texto)
        self.assertEqual((fm["fonte"]["id"], fm["fonte"]["localizador"], fm["status"], fm["vigencia"]["de"], fm["vigencia"].get("ate")),
                         ("REVNBC31", "alteração 5, itens 19A, 19B e 44KK da NBC TG 40", "confirmado", "2027-01-01", None))
        c = corpo(texto)
        dezenove_a, dezenove_b = c.split("Se ele, ou o que só paga na liquidação da entidade,", 1)
        for t in ("tem nota: valor", "como a entidade administra a recompra e o que mudou no ano", "saída de caixa esperada",
                  "como foi calculada"):
            self.assertIn(t, dezenove_a)
        self.assertIn("mudou entre passivo e patrimônio: valor, época e motivo.", dezenove_b)
        self.assertIn("Até 2026, a exigência está nos itens 80A e 136A da NBC TG 26.", dezenove_b)

    # ── AT-003 a AT-005 ───────────────────────────────────────────────────────────────────────────────────────

    def test_f107s1_at003_item_05_revisao_31_no_cfc(self):
        for b in self.ainda_da_s1(*MUDAM):
            with self.subTest(b):
                self.assertEqual(faltas_da_fonte(b, atual(b)["fontes/CATALOGO.md"], da_s1(b)), [])
        com = {b for b in MUDAM + PARADAS if "REVNBC31" in catalogo(atual(b)["fontes/CATALOGO.md"])}
        self.assertEqual(com, set(MUDAM))

    def test_f107s1_at003_fonte_errada_e_acusada(self):
        self.ainda_da_s1(DC)
        cat, log = atual(DC)["fontes/CATALOGO.md"], da_s1(DC)
        velha = catalogo(antiga(DC)["fontes/CATALOGO.md"])["REVNBC31"]
        casos = {"origem": (cat.replace(CFC31, velha[4]), log), "SHA-256 0": (cat.replace(SHA31, "0" * 16), log),
                 "sem método": (cat.replace("- `REVNBC31`: método: ", "- `REVNBC31`: "), log),
                 "LegisWeb": (cat.replace("13, 19, 22 e 33", "13, 19, 22, 31 e 33"), log),
                 "SHA-256 anterior": (cat, log.replace(velha[7], "")), "data anterior": (cat, log.replace(velha[5], ""))}
        for falta, (c, l) in casos.items():
            with self.subTest(falta):
                self.assertIn(falta, " ".join(faltas_da_fonte(DC, c, l)))

    def test_f107s1_at004_item_06_retificacoes_lidas(self):
        for b, titulo, enderecos in ((DC, "## O que não foi lido", (RET51, RET31)), (QG, "## Citadas, mas não lidas", (RET51,))):
            if outra_fatia_mudou(b):
                continue
            with self.subTest(b):
                self.assertIn("retificação", antiga(b)["fontes/CATALOGO.md"].split(titulo, 1)[1])
                antes, depois = atual(b)["fontes/CATALOGO.md"].split(titulo, 1)
                self.assertNotIn("retificação", depois.split("\n## ", 1)[0])
                for e in enderecos:
                    self.assertRegex(antes, re.escape(e) + r"\), de 25/02/2026, .+ já as traz\.")

    def test_f107s1_at005_item_07_datas_do_indice(self):
        a, d = datas(da_tag("sdd/kb/_index.yaml")), datas((s4.KB / "_index.yaml").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(a), 11)
        esperado = {b: dia(b) for b in MUDAM}
        esperado[PM] = "2026-12-29"
        for b in self.ainda_da_s1(*MUDAM, *PARADAS):
            with self.subTest(b):
                self.assertEqual(d[b], esperado.get(b, a[b]))
        # as RTC só podem ficar iguais ou, quando outra fatia as mudar, andar para a frente
        for b in ("rtc-legislacao", "rtc-documentos-fiscais"):
            self.assertGreaterEqual(d[b], a[b])

    # ── AT-007 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f107s1_at007_as_catorze_conferidas_no_texto_oficial(self):
        self.assertTrue(PROVA.is_file(), "falta a conferência das 14 regras")
        lidas = {x["regra"]: x for x in json.loads(PROVA.read_text(encoding="utf-8"))["regras"]}
        self.assertEqual(set(lidas), set(CATORZE))
        textos = {r: None if outra_fatia_mudou(b) else regras(atual(b)).get(r, "") for r, b in CATORZE.items()}
        self.assertEqual(s4.faltas_da_prova(lidas, textos), [])

    def test_f107s1_at007_conferencia_errada_e_acusada(self):
        ok = {"R-1": {"regra": "R-1", "texto_sha": impressao("texto"), "itens": ["item 7"], "resultado": "confere"}}
        for lidas, textos, falta in ((ok, {"R-1": "texto", "R-2": "x"}, "R-2: falta"), (ok, {"R-1": "outro"}, "mudou depois"),
                                     ({"R-1": dict(ok["R-1"], resultado="diverge")}, {"R-1": "texto"}, "diverge")):
            with self.subTest(falta):
                self.assertIn(falta, " ".join(s4.faltas_da_prova(lidas, textos)))

    # ── AT-008 ────────────────────────────────────────────────────────────────────────────────────────────────

    def rev(self, *args, sem=None) -> tuple:
        env = dict(self.env, **({"NBC_SEMENTE": str(sem)} if sem else {}))
        rc, out, err = self.roda([PYTHON, "-B", REVISOR, *args], self.tmp, env=env)
        self.assertNotIn("Traceback", out + err)
        return rc, out + err

    def itens(self, p) -> list:
        rc, out = self.rev("novidades", p)
        self.assertEqual(rc, 0, out)
        return re.findall(r"(?m)^(?:regra|ficha) \d+ de \d+ · \S+ · (\S+)", out)

    def uma_ordem(self, origem, n: int, ordem: list) -> list:
        p, ruins = self.tmp / f"ordem-{n}", []
        shutil.copytree(origem, p)
        for k, iid in enumerate(ordem):
            rc, out = self.rev("decidir", p, iid, "trazer", "--quem", "Contadora Exemplo", "--quando", f"2027-01-04T10:{k:02d}Z")
            if rc:
                ruins.append(f"ordem {n}: {iid} recusado: {out[-300:]}")
            for b in {CATORZE[iid.rsplit("/", 1)[-1].replace(".md", "")]}:
                rc, out, err = self.roda([PYTHON, "-B", s4.VALIDADOR, p / "sdd" / "kb" / b], self.tmp)
                if rc:
                    ruins.append(f"ordem {n}: {b} reprovada depois de {iid}: {(out + err)[-400:]}")
        for r, b in CATORZE.items():
            if lf((p / f"sdd/kb/{b}/rules/{r}.md").read_text(encoding="utf-8")) != regras(atual(b))[r]:
                ruins.append(f"ordem {n}: {r} não ficou igual à base mãe")
        sobra = self.itens(p)
        return ruins + ([f"ordem {n}: sobraram {sobra}"] if sobra else [])

    def test_f107s1_at008_oito_ordens(self):
        if len(self.ainda_da_s1(*MUDAM, *PARADAS)) < len(MUDAM + PARADAS):
            self.skipTest("outra fatia mudou uma base NBC: a lista de itens do aluno não é mais a da s1")
        velha, origem = self.tmp / "velha.json", self.tmp / "aluno"
        with open(velha, "w", encoding="utf-8", newline="\n") as f:   # Path.write_text só tem newline no Python 3.10
            f.write(da_tag(SEMENTE))
        origem.mkdir()
        rc, out = self.rev("instalar", origem, sem=velha)
        self.assertEqual(rc, 0, out)
        todos = self.itens(origem)
        self.assertEqual(sorted(x.rsplit("/", 1)[-1].replace(".md", "") for x in todos), sorted(CATORZE))
        sorteio = random.Random(7)
        ordens = [todos, todos[::-1]] + [sorteio.sample(todos, len(todos)) for _ in range(6)]
        with ThreadPoolExecutor(4) as varios:
            ruins = [r for rs in varios.map(lambda a: self.uma_ordem(origem, *a), enumerate(ordens)) for r in rs]
        self.assertEqual(ruins, [])

    # ── AT-009 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f107s1_at009_log_de_cada_mudanca(self):
        for b in MUDAM:
            with self.subTest(b):
                ids = {r for r, x in CATORZE.items() if x == b} | {"REVNBC31"}
                self.assertEqual(faltas_do_log(b, antiga(b)["log.md"], atual(b)["log.md"], ids), [])
        for b in self.ainda_da_s1(*MUDAM):
            with self.subTest(b):
                secao = atual(b)["index.md"].split("## Alterado desde a última revisão", 1)[1].split("\n## ", 1)[0]
                editados = {k for k in set(atual(b)) | set(antiga(b)) if atual(b).get(k) != antiga(b).get(k)}
                for k in sorted(editados - {"log.md", "RULE_MAP.md"}):
                    self.assertEqual(secao.count(f"- {k} — "), 1, k)
                    self.assertIn(f"- {k} — {dia(b)} (ingerir)", secao)

    def test_f107s1_at009_log_errado_e_acusado(self):
        antes = "# Log\n\n## [2026-12-17] criar | Base\n\n- arquivos: a.md\n"
        nova = (f"\n## [2027-01-04] ingerir | {MARCA}\n\n- mudança `R-1`: antes: x; depois: y; fonte: z; data: 2026-12-29; "
                f"por: {QUEM}; motivo: faltava\n")
        self.assertEqual(faltas_do_log("b", antes, antes + nova, {"R-1"}), [])
        self.assertEqual(faltas_do_log("b", antes, antes + nova.replace("; motivo: faltava", ""), {"R-1"}), ["b: R-1: falta motivo"])
        self.assertEqual(faltas_do_log("b", antes, antes + nova.replace(QUEM, "Ana"), {"R-1"}), ["b: R-1: por Ana"])
        self.assertIn("R-2", faltas_do_log("b", antes, antes + nova, {"R-1", "R-2"})[0])
        self.assertIn("entrada antiga mudou", faltas_do_log("b", antes, antes.replace("a.md", "b.md") + nova, {"R-1"})[0])

    # ── AT-010 ────────────────────────────────────────────────────────────────────────────────────────────────

    def test_f107s1_at010_o_resto_fica_igual(self):
        for b in self.ainda_da_s1(*MUDAM, *PARADAS):
            with self.subTest(b):
                a, d = antiga(b), atual(b)
                # o índice só fica igual quando a data da s1 é a mesma que a F93 já tinha gravado nele
                mudou = {k for k in set(a) | set(d) if a.get(k) != d.get(k)}
                minhas = {f"rules/{r}.md" for r, x in CATORZE.items() if x == b}
                self.assertEqual(mudou, minhas | {"fontes/CATALOGO.md", "log.md"} | ({"RULE_MAP.md", "index.md"} & mudou)
                                 if b in MUDAM else set())
                self.assertIn("> **Revisado por:** PENDENTE DE REVISÃO", d["index.md"])
                ca, cd = catalogo(a["fontes/CATALOGO.md"]), catalogo(d["fontes/CATALOGO.md"])
                self.assertEqual({k for k in set(ca) | set(cd) if ca.get(k) != cd.get(k)}, {"REVNBC31"} if b in MUDAM else set())
        for r, b in RECUSADAS.items():
            if not outra_fatia_mudou(b):
                self.assertEqual(regras(antiga(b))[r], regras(atual(b))[r], r)
        if not any(outra_fatia_mudou(b) for b in MUDAM + PARADAS):
            self.assertEqual((sum(len(regras(antiga(b))) for b in MUDAM + PARADAS), sum(len(regras(atual(b))) for b in MUDAM + PARADAS)),
                             (382, 383))

    def test_f107s1_at010_semente_igual_as_bases(self):
        rc, out = self.rev("semente", RAIZ, "--conferir")
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
