"""F103 s1 — a base do IRPF no SDD Open (sdd/kb/irpf-legislacao).

Prova, com a numeração do DEFINE_SDD_IRPF (o AT-010 está em test_f103_kb_frescor.py; o AT-011, nos testes da F87 e F79):
  AT-001 a base existe, com 246 regras nas 21 famílias, registrada no _index.yaml como normativa, e o validate_kb.py
         sai 0;
  AT-002 todo link relativo aponta para arquivo que existe, e toda tabela ou caso citado entre crases também;
  AT-003 o alcance.json cobre toda regra com uma família, só com valores das listas fechadas, e a conferência reprova
         regra sem família, prefixo repetido, valor fora da lista e motivo sem trecho do título;
  AT-004 a base não traz caminho de máquina, nome do repositório privado nem CPF/CNPJ válido, e a conferência os acusa;
  AT-005 o índice e o alcance trazem a data-base e PENDENTE DE REVISÃO, e o log não tem entrada "revisar";
  AT-006 a vigência segue o ano-calendário, e o exercício 2027 está no índice como não coberto;
  AT-007 os exemplos numéricos da Receita e o do preço condicionado dão o mesmo resultado com as tabelas da base;
  AT-008 toda regra com conflito_com aparece em "Conflitos entre fontes" do índice;
  AT-009 o status da regra segue a força da fonte: guia da Receita não confirma, e solução, decisão e ato da PGFN têm
         ficha classificada por pessoa;
  AT-012 a base diz como o valor vai ao centavo e onde entra a sobra das quotas, e as contas seguem o critério.

Só a biblioteca padrão, sem rede.
"""
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal as D
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
KB = RAIZ / "sdd" / "kb"
BASE = KB / "irpf-legislacao"
N_REGRAS = 246
DATA_BASE = "2026-12-27"
PENDENTE = "PENDENTE DE REVISÃO"
FAMILIAS = set("TAB DED DAA PAG FONTE CLEAO ISEN MINIMA RESID NRES SAIDA TRAB ALUG LUCRO APLIC GCAP EXT RURAL PENSAO "
               "RRA PREMIO".split())
VALORES = {
    "residencia": {"residente", "nao-residente", "saida-definitiva"},
    "rendimentos": {"trabalho", "aluguel", "lucros-dividendos", "aplicacoes", "ganho-de-capital", "exterior", "rural",
                    "outros"},
}
# Como cada valor aparece no título: o motivo de uma dimensão restrita cita um trecho que nomeia um deles.
NOMES_DOS_VALORES = {
    "residente": ("residente",), "nao-residente": ("não residente",), "saida-definitiva": ("saída definitiva",),
    "trabalho": ("trabalho",), "aluguel": ("aluguel",), "lucros-dividendos": ("lucros e dividendos",),
    "aplicacoes": ("aplicações",), "ganho-de-capital": ("ganho de capital",),
    "exterior": ("exterior", "moeda estrangeira"), "rural": ("rural",), "outros": ("pensão", "prêmio"),
}


def _carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sys.dont_write_bytecode = True  # carregar o validador não pode deixar __pycache__ dentro da skill (o auditor da F66 acusa)
RTC = _carregar("bases_rtc", RAIZ / "tests" / "test_f87_rtc_bases.py")
e_pessoa = _carregar("kb_frescor", RAIZ / "scripts" / "kb-frescor.py").e_pessoa


def campo(texto, nome):
    m = re.search(rf"^[ \t]*{nome}:[ \t]*(.+?)[ \t]*$", texto, re.M)  # campo vazio não lê a linha de baixo
    return m.group(1) if m else ""


def conferir_alcance(base_dir):
    """Lista de problemas do alcance.json da base (vazia quando está certo)."""
    prob, familias = [], json.loads((base_dir / "alcance.json").read_text(encoding="utf-8")).get("familias") or []
    prefixos = [f.get("prefixo") for f in familias]
    titulos = RTC.titulos_das_regras(base_dir)
    for p in sorted({p for p in prefixos if prefixos.count(p) > 1}):
        prob.append(f"família {p} repetida")
    for f in familias:
        pre, motivo = f.get("prefixo"), str(f.get("motivo") or "").strip()
        if not motivo:
            prob.append(f"família {pre}: sem motivo")
        da_familia = [t.lower() for rid, t in titulos.items() if RTC.familia_de(rid, prefixos) == pre]
        trechos = [t.lower() for t in re.findall(r"'([^']+)'", motivo)]
        for dim, lista in VALORES.items():
            v = f.get(dim)
            if v == "todos":
                continue
            if not isinstance(v, list) or not v or set(v) - lista:
                prob.append(f"família {pre}: {dim} fora da lista")
                continue
            if not trechos or any(not any(t in ti for ti in da_familia) for t in trechos):
                prob.append(f"família {pre}: motivo sem trecho do título entre aspas")
            elif not any(n in t for t in trechos for x in v for n in NOMES_DOS_VALORES[x]):
                prob.append(f"família {pre}: nenhum trecho citado nomeia {dim}")
    usados = {rid: RTC.familia_de(rid, prefixos) for rid in titulos}
    prob += [f"regra {rid} sem família" for rid, fam in usados.items() if fam is None]
    prob += [f"família {p} não casa com nenhuma regra" for p in prefixos if p not in usados.values()]
    for rid, titulo in titulos.items():  # título que nomeia um rendimento fora do alcance: a regra ficaria escondida
        alcance = next((f.get("rendimentos") for f in familias if f.get("prefixo") == usados[rid]), "todos")
        if isinstance(alcance, list):
            prob += [f"regra {rid}: o título nomeia {v}, fora do alcance" for v in sorted(VALORES["rendimentos"])
                     if v not in alcance and any(n in titulo.lower() for n in NOMES_DOS_VALORES[v])]
    return prob


def ler(rel):
    return json.loads((BASE / rel).read_text(encoding="utf-8"), parse_float=D)


def cent(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)  # o critério da base


def quotas(imposto_a_pagar, n):
    """O saldo em n quotas: iguais ao centavo, com a sobra da divisão na primeira."""
    igual = (imposto_a_pagar / n).quantize(D("0.01"), ROUND_DOWN)
    return [imposto_a_pagar - igual * (n - 1)] + [igual] * (n - 1)


def conferir_centavos(base_dir):
    """O que falta para a base dizer como trata os centavos (vazia quando está certo)."""
    idx = (base_dir / "index.md").read_text(encoding="utf-8")
    pontos = idx.split("**Pontos que as normas lidas não resolvem**", 1)[-1].split("\n## ", 1)[0]
    ponto = next((ln for ln in pontos.splitlines() if ln.startswith("- **Centavos")), "")
    quota = (base_dir / "rules" / "PAG-QUOTAS.md").read_text(encoding="utf-8")
    exigido = {"index.md: o critério (arredonda, meio centavo para cima)": "meio centavo para cima" in ponto,
               "index.md: a sobra na primeira quota": "primeira quota" in ponto,
               "index.md: a leitura contrária (Lei 9.069)": "9.069" in ponto,
               "PAG-QUOTAS: a sobra na primeira quota": "sobra" in quota and "R$ 333,34" in quota}
    return [falta for falta, tem in exigido.items() if not tem]


def tabela(nome, data):
    """Os dados da tabela que vale na data (a pasta é a data de início)."""
    for arq in sorted((BASE / "tabelas").glob(f"*/{nome}.json"), reverse=True):
        t = ler(arq.relative_to(BASE))
        if t["vigencia"]["de"] <= data and (t["vigencia"]["ate"] or "9999") >= data:
            return t["dados"]
    raise AssertionError(f"sem tabela {nome} em {data}")


def imposto(faixas, base):
    """O imposto exato da tabela, sem arredondar: só o valor final da conta vai ao centavo."""
    for f in faixas:
        if f["ate"] is None or base <= f["ate"]:
            return max(base * D(f["aliquota"]) - D(f["deduzir"]), D(0))


def calcular(caso):
    e, data = caso["entrada"], caso["data_fato"]
    if caso["regra"] == "PAG-MULTA-DECLARACAO-2025":
        dev, minimo = D(e["imposto_devido"]), D("165.74")
        return {"multa_minima": max(cent(dev / 100), minimo), "multa_maxima": max(cent(dev / 5), minimo)}
    if caso["regra"] == "GCAP-PERMUTA":
        ganho = cent(e["torna"] * e["torna"] / (e["custo"] + e["torna"]))
        return {"ganho": ganho, "custo_da_torna": e["torna"] - ganho,
                "custo_do_imovel_recebido": e["custo"] - (e["torna"] - ganho)}
    if caso["regra"] == "ALUG-IPTU":
        abate = min(e["aluguel"], e["iptu_a_abater"])
        return {"rendimento_tributavel": e["aluguel"] - abate, "iptu_saldo": e["iptu_a_abater"] - abate}
    # retenção mensal e carnê-leão
    faixas = tabela("tabela-mensal", data)["faixas"]
    rend = D(e["rendimento"]) - D(e.get("exclusoes", 0))
    ded = max(cent(faixas[0]["ate"] * D("0.25")), D(e["deducoes_legais"]))
    imp, reducao = imposto(faixas, rend - ded), D(0)
    if data >= "2026":
        r = tabela("redutor-mensal", data)
        if rend <= r["zera_ate"]:
            reducao = min(imp, r["reducao_maxima"])
        elif rend <= r["some_acima_de"]:
            reducao = min(imp, r["constante"] - r["fator"] * rend)
    final = cent(imp - reducao)
    return {"rendimento_tributavel": rend, "desconto_usado": ded, "base": rend - ded, "imposto_tabela": cent(imp),
            "reducao": cent(reducao), "irrf": final, "imposto": final}


class AT009Orientacao(unittest.TestCase):
    def test_pagina_da_receita_e_orientacao_e_nao_confirma(self):
        cat = (BASE / "fontes" / "CATALOGO.md").read_text(encoding="utf-8")
        tipos = {c[1].strip(): c[3].strip() for c in (ln.split("|") for ln in cat.splitlines()) if len(c) > 8}
        paginas = {i for i in tipos if i.startswith(("RFB-", "MF-"))}
        self.assertEqual(len(paginas), 6)
        self.assertEqual({tipos[i] for i in paginas}, {"orientacao-oficial"})
        for arq in (BASE / "rules").glob("*.md"):
            t = arq.read_text(encoding="utf-8")
            if campo(t, "id") in paginas:
                self.assertEqual(campo(t, "status"), "premissa", arq.name)


class AT001Base(unittest.TestCase):
    def test_regras_e_familias(self):
        ids = RTC.ids_das_regras(BASE)
        self.assertEqual(len(ids), N_REGRAS)
        self.assertEqual({i.split("-")[0] for i in ids}, FAMILIAS)

    def test_registrada_no_indice(self):
        idx = (KB / "_index.yaml").read_text(encoding="utf-8")
        bloco = re.search(r"^  irpf-legislacao:\n((?:    .*\n)+)", idx, re.M)
        self.assertIsNotNone(bloco, "irpf-legislacao fora do _index.yaml")
        self.assertIn("path: irpf-legislacao/", bloco.group(1))
        self.assertIn("perfil: normativo", bloco.group(1))

    def test_validate_kb(self):
        r = subprocess.run([sys.executable, str(RTC.VALIDATE), str(BASE)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])
        avisos = [x for x in (r.stdout + r.stderr).splitlines() if x.startswith("WARN") and "PENDENTE DE REVIS" not in x]
        self.assertEqual(len(avisos), 1, avisos)
        self.assertIn("SD-COSIT-9-2012", avisos[0])


class AT002Links(unittest.TestCase):
    def test_links_e_arquivos_citados(self):
        faltam, n = [], 0
        for f in sorted(BASE.rglob("*.md")):
            for num, alvo in RTC.VALIDA.links_em_prosa(f):
                n += 1
                if not (f.parent / alvo).exists():
                    faltam.append(f"{f.relative_to(BASE)}:{num} → {alvo}")
            for alvo in re.findall(r"`((?:tabelas|casos)/[^`*]+\.json)`", f.read_text(encoding="utf-8")):
                if not (BASE / alvo).is_file():
                    faltam.append(f"{f.relative_to(BASE)} → {alvo}")
        self.assertGreater(n, 300, "poucos links lidos: o leitor não está vendo a base")
        self.assertEqual(faltam, [])


class AT003Alcance(unittest.TestCase):
    def test_toda_regra_com_uma_familia(self):
        self.assertEqual(conferir_alcance(BASE), [])

    def test_quem_sai_sem_comunicar_aparece_para_o_residente(self):
        """Quem sai sem avisar segue residente por 12 meses: a regra serve aos dois; as outras SAIDA, só a quem sai."""
        familias = {f["prefixo"]: f for f in json.loads((BASE / "alcance.json").read_text(encoding="utf-8"))["familias"]}
        de = lambda rid: familias[RTC.familia_de(rid, list(familias))]["residencia"]
        self.assertEqual(sorted(de("SAIDA-SEM-COMUNICAR")), ["residente", "saida-definitiva"])
        for rid in sorted(p.stem for p in (BASE / "rules").glob("SAIDA-*.md") if p.stem != "SAIDA-SEM-COMUNICAR"):
            self.assertEqual(de(rid), ["saida-definitiva"], rid)


class AT003AlcanceReprova(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.base = self.tmp / "irpf-legislacao"
        shutil.copytree(BASE, self.base)
        self.alc = json.loads((self.base / "alcance.json").read_text(encoding="utf-8"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _familia(self, prefixo):
        return next(f for f in self.alc["familias"] if f["prefixo"] == prefixo)

    def _conferir(self):
        (self.base / "alcance.json").write_text(json.dumps(self.alc), encoding="utf-8")
        return conferir_alcance(self.base)

    def test_regra_sem_familia(self):
        self.alc["familias"].remove(self._familia("SAIDA"))
        self.assertIn("regra SAIDA-CALCULO sem família", self._conferir())

    def test_prefixo_repetido(self):
        self.alc["familias"].append(dict(self._familia("GCAP")))
        self.assertIn("família GCAP repetida", self._conferir())

    def test_valor_fora_da_lista(self):
        self._familia("RURAL")["rendimentos"] = ["rural", "pesca"]
        self.assertIn("família RURAL: rendimentos fora da lista", self._conferir())

    def test_titulo_nomeia_rendimento_fora_do_alcance(self):
        self.alc["familias"].remove(self._familia("APLIC-CRIPTO"))
        self.assertEqual(self._conferir(), ["regra APLIC-CRIPTO-PAIS: o título nomeia ganho-de-capital, fora do alcance"])

    def test_motivo_sem_trecho(self):
        self._familia("APLIC")["motivo"] = "só para quem investe"
        self.assertIn("família APLIC: motivo sem trecho do título entre aspas", self._conferir())

    def test_trecho_que_nao_nomeia_o_valor(self):
        self._familia("NRES")["motivo"] = "o título diz 'retenção de 25%'"
        self.assertIn("família NRES: nenhum trecho citado nomeia residencia", self._conferir())


class AT004Rastros(unittest.TestCase):
    def test_sem_rastro(self):
        self.assertTrue((BASE / "rules").is_dir())
        self.assertEqual(RTC.conferir_rastros(BASE), [])

    def test_fixtures_reprovam(self):
        # montados aqui, fora do texto; o nome do repositório privado tem prova própria em test_f87_rtc_bases.py
        rastros = {"caminho": "/" + "Users/fulano/base", "cpf": "111.444.777" + "-35",
                   "cnpj": RTC._formata_cnpj(RTC._cnpj_com_dv("11222333" + "0001"))}
        for nome, rastro in rastros.items():
            with self.subTest(rastro=nome), tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "nota.md").write_text(f"exemplo: {rastro}\n", encoding="utf-8")
                achados = RTC.conferir_rastros(Path(tmp))
                self.assertTrue(achados)
                self.assertIn("nota.md", str(achados[0]))


class AT005DataBase(unittest.TestCase):
    def test_pendente_e_data_base(self):
        idx = (BASE / "index.md").read_text(encoding="utf-8")
        self.assertRegex(idx, rf"\*\*Data-base:\*\*\s*{DATA_BASE}")
        self.assertRegex(idx, rf"\*\*Revisado por:\*\*\s*{PENDENTE}")
        alc = json.loads((BASE / "alcance.json").read_text(encoding="utf-8"))
        self.assertEqual((alc.get("data_base"), alc.get("revisado_por")), (DATA_BASE, PENDENTE))

    def test_log_sem_revisao(self):
        log = (BASE / "log.md").read_text(encoding="utf-8")
        self.assertNotRegex(log, r"(?m)^## \[\d{4}-\d{2}-\d{2}\] revisar")


class AT006AnoCalendario(unittest.TestCase):
    def test_exercicio_2026_e_renda_de_2025(self):
        vistas = 0
        for f in sorted((BASE / "rules").glob("*.md")):
            t = f.read_text(encoding="utf-8")
            if "exercício 2026" in campo(t, "titulo"):
                vistas += 1
                with self.subTest(regra=f.stem):
                    self.assertEqual((campo(t, "de"), campo(t, "ate")), ("2025-01-01", "2025-12-31"))
        self.assertGreaterEqual(vistas, 8)

    def test_exercicio_2027_fora_ate_haver_regra(self):
        titulos = [campo(f.read_text(encoding="utf-8"), "titulo") for f in (BASE / "rules").glob("DAA-*.md")]
        fora = (BASE / "index.md").read_text(encoding="utf-8").split("## O que este domínio NÃO cobre", 1)[1]
        listada = "**Declaração do exercício 2027:**" in fora.split("\n---", 1)[0]
        self.assertNotEqual(listada, any("exercício 2027" in ti for ti in titulos),
                            "a declaração de 2027 está numa regra ou na lista do que falta, nunca nas duas nem em nenhuma")


class AT006SemPeriodoDescoberto(unittest.TestCase):
    """Achado da rodada 7: a obrigação existia em 2025 e 2026, mas a base só tinha a regra de um pedaço do período."""

    def _vigentes(self, prefixo, data):
        achadas = {}
        for arq in sorted((BASE / "rules").glob(f"{prefixo}*.md")):
            t = arq.read_text(encoding="utf-8")
            ate = campo(t, "  ate")
            if campo(t, "  de") <= data and (ate == "null" or ate >= data):
                achadas[arq.stem] = campo(t, "titulo")
        return achadas

    def test_informar_criptoativos_tem_uma_regra_por_data(self):
        for data, limite in (("2025-01-01", "30.000,00"), ("2026-06-30", "30.000,00"), ("2026-07-01", "35.000,00")):
            with self.subTest(data=data):
                achadas = [t for t in self._vigentes("APLIC-CRIPTO-", data).values() if "informar" in t]
                self.assertEqual([limite in t for t in achadas], [True], achadas)

    def test_pronon_e_pronas_tem_uma_regra_por_ano(self):
        for data, trecho in (("2025-12-31", "até 1%"), ("2026-01-01", "não deduz")):
            with self.subTest(data=data):
                achadas = list(self._vigentes("DED-PRONON", data).values())
                self.assertEqual([trecho in t for t in achadas], [True], achadas)


class AT007ExemplosDaReceita(unittest.TestCase):
    def test_casos(self):
        casos = sorted((BASE / "casos").glob("*.json"))
        self.assertEqual(len(casos), 13)
        for arq in casos:
            caso = ler(arq.relative_to(BASE))
            with self.subTest(caso=caso["id"]):
                feito = calcular(caso)
                for chave, valor in caso["esperado"].items():
                    self.assertEqual(feito[chave], D(valor), chave)

    def test_acumulados_iguais_a_tabela_mensal(self):
        for data in ("2025-01-01", "2025-05-01"):
            for a, m in zip(tabela("rra", data)["faixas"], tabela("tabela-mensal", data)["faixas"]):
                self.assertEqual(a["ate"], m["ate"])
                self.assertLessEqual(abs(D(a["deduzir"]) - D(m["deduzir"])), D("0.01"))


class AT008Conflitos(unittest.TestCase):
    def test_todo_conflito_esta_no_indice(self):
        idx = (BASE / "index.md").read_text(encoding="utf-8")
        secao = idx.split("## Conflitos entre fontes", 1)[1].split("\n## ", 1)[0]
        com = [f.stem for f in sorted((BASE / "rules").glob("*.md"))
               if campo(f.read_text(encoding="utf-8"), "conflito_com") not in ("", "[]")]
        self.assertGreater(len(com), 10)
        self.assertEqual([r for r in com if f"[{r}]" not in secao], [])


class AT008PaginasSeguemAsRegras(unittest.TestCase):
    """Contradições entre páginas achadas na releitura de 2026-12-29: cada trecho faltava ou apontava a regra errada."""

    TRECHOS = (
        ("rules/DED-MENSAL-LISTA.md", "de aposentado ou pensionista"),
        ("rules/EXT-CAMBIO.md", "[CLEAO-CONVERSAO]"),
        ("rules/NRES-PAIS-FAVORECIDO.md", "à alíquota máxima abaixo de 17%"),
        ("rules/PREMIO-BENS.md", "[PREMIO-DESEMPENHO]"),
        ("concepts/lucros-e-tributacao-minima.md", "se pago como aprovado e até 2028"),
        ("concepts/renda-no-exterior.md", "[CLEAO-CONVERSAO]"),
        ("concepts/retencao-mensal.md", "[TAB-MENSAL-2025-JAN-ABR]"),
        ("concepts/retencao-mensal.md", "[DED-SIMPLIF-MENSAL-2025-JAN-ABR]"),
        ("concepts/residencia-e-saida.md", "menos nos lucros, que seguem em 10%"),
        ("patterns/calcular-irrf-mensal.md", "[DED-SIMPLIF-MENSAL-2025-JAN-ABR]"),
        ("patterns/conferir-ganho-de-capital.md", "[APLIC-FII-GANHO]"),
        ("patterns/conferir-declaracao-anual.md", "em imposto de R$ 100,00 ou mais"),
        ("quick-reference.md", "abaixo de R$ 100,00, quota única"),
        ("quick-reference.md", "lucros 10%; demais 15%"),
    )

    def test_trechos(self):
        for arq, trecho in self.TRECHOS:
            with self.subTest(arq=arq, trecho=trecho):
                self.assertIn(trecho, (BASE / arq).read_text(encoding="utf-8"))


class AT009ForcaDaFonte(unittest.TestCase):
    def test_so_fonte_que_obriga_confirma(self):
        """Toda regra confirmada tem fonte que não é orientação e, se a fonte tem ficha, ato vigente que obriga a Receita."""
        cat = (BASE / "fontes" / "CATALOGO.md").read_text(encoding="utf-8")
        tipos = {c[1].strip(): c[3].strip() for c in (ln.split("|") for ln in cat.splitlines()) if len(c) > 8}
        for arq in sorted((BASE / "rules").glob("*.md")):
            t = arq.read_text(encoding="utf-8")
            fonte, ficha = campo(t, "id"), BASE / "fontes" / "fichas" / f"{campo(t, 'id')}.md"
            if campo(t, "status") != "confirmado":
                continue
            with self.subTest(regra=arq.stem, fonte=fonte):
                self.assertIn(fonte, tipos)
                self.assertNotEqual(tipos[fonte], "orientacao-oficial")
                if ficha.is_file():
                    f = ficha.read_text(encoding="utf-8")
                    self.assertEqual((campo(f, "vincula"), campo(f, "situacao")), ("administracao", "vigente"))


class AT009Fichas(unittest.TestCase):
    SEM_FICHA = {"SD-COSIT-9-2012"}  # decisão do curador em 2026-12-28: só apoio

    def test_toda_solucao_tem_ficha(self):
        cat = (BASE / "fontes" / "CATALOGO.md").read_text(encoding="utf-8")
        sol = set(re.findall(r"(?m)^\| ([A-Z0-9-]+) \|[^|]*\| solucao-de-consulta \|", cat))
        fichas = {f.stem: f.read_text(encoding="utf-8") for f in (BASE / "fontes" / "fichas").glob("*.md")}
        self.assertEqual(len(sol), 39)
        self.assertEqual(sol - set(fichas), self.SEM_FICHA)
        for nome, t in fichas.items():
            with self.subTest(ficha=nome):
                self.assertTrue(e_pessoa(campo(t, "classificada_por")), campo(t, "classificada_por"))
                mae = campo(t, "vinculada_a")
                if nome.startswith("SC-SRRF"):
                    self.assertTrue(mae.startswith("SC-COSIT-") and mae in fichas, mae)
                else:
                    self.assertEqual(mae, "null")
                regras = re.findall(r"[A-Z0-9-]+", campo(t, "regras_afetadas"))
                self.assertTrue(regras)
                for r in regras:
                    self.assertTrue((BASE / "rules" / f"{r}.md").is_file(), r)


    def test_marcador_ou_vazio_nao_e_pessoa(self):
        for valor in ("", " PENDENTE", " a confirmar", " Claude"):
            with self.subTest(valor=valor):
                self.assertFalse(e_pessoa(campo(f"classificada_por:{valor}\nclassificada_em: 2026-12-28\n",
                                                "classificada_por")))

    def test_ficha_lista_toda_regra_que_a_cita(self):
        # a ficha que afasta uma regra lista só as que contraria: o validador exige conflito_com em cada uma
        textos = {f.stem: f.read_text(encoding="utf-8") for f in (BASE / "fontes" / "fichas").glob("*.md")}
        fichas = {nome: campo(t, "regras_afetadas") for nome, t in textos.items() if campo(t, "efeito") != "afasta"}
        for arq in sorted((BASE / "rules").glob("*.md")):
            cabeca = arq.read_text(encoding="utf-8").split("\n---\n", 1)[0]
            for nome in set(re.findall(r"[A-Z][A-Z0-9-]+", cabeca)) & set(fichas):
                with self.subTest(regra=arq.stem, ficha=nome):
                    self.assertIn(arq.stem, re.findall(r"[A-Z0-9-]+", fichas[nome]))


class AT009Decisoes(unittest.TestCase):
    def _fichas(self):
        cat = (BASE / "fontes" / "CATALOGO.md").read_text(encoding="utf-8")
        ids = re.findall(r"(?m)^\| ([A-Z0-9-]+) \|[^|]*\| decisao-(?:judicial|administrativa) \|", cat)
        self.assertEqual(len(ids), 20)
        return {i: (BASE / "fontes" / "fichas" / f"{i}.md").read_text(encoding="utf-8") for i in ids}

    def test_regra_segue_a_forca_da_ficha(self):
        fichas, vistas = self._fichas(), 0
        for arq in (BASE / "rules").glob("*.md"):
            t = arq.read_text(encoding="utf-8")
            f = fichas.get(campo(t, "id"))
            if f:
                vistas += 1
                obriga = (campo(f, "vincula"), campo(f, "situacao")) == ("administracao", "vigente")
                self.assertEqual(campo(t, "status"), "confirmado" if obriga else "premissa", arq.name)
        self.assertEqual(vistas, 4)

    def test_regra_da_ficha_cita_o_ato(self):
        for nome, f in self._fichas().items():
            for r in re.findall(r"[A-Z0-9-]+", campo(f, "regras_afetadas")):
                with self.subTest(ficha=nome, regra=r):
                    cabeca = (BASE / "rules" / f"{r}.md").read_text(encoding="utf-8").split("\n---\n", 1)[0]
                    self.assertIn(nome, cabeca)

    def test_liminar(self):
        f = self._fichas()["STF-ADI-7912-MC"]
        self.assertEqual((campo(f, "situacao"), campo(f, "efeito")), ("provisoria", "suspende"))
        self.assertRegex(campo(f, "reconferir_em"), r"^2027-")
        for r in ("LUCRO-ATE-2025-SEM-RETENCAO", "MINIMA-LUCRO-ATE-2025", "LUCRO-NRES-2026"):
            t = (BASE / "rules" / f"{r}.md").read_text(encoding="utf-8")
            self.assertIn("STF-ADI-7912-MC", campo(t, "conflito_com"))
            self.assertIn("31/01/2026", t)


class AT007Isencao65Anos(unittest.TestCase):
    def test_exemplo_da_regra(self):
        caso = {"regra": "ISEN-65-ANOS", "data_fato": "2025-06-10",
                "entrada": {"rendimento": D("7000.00"), "exclusoes": D("1903.98"), "deducoes_legais": D(0)}}
        self.assertEqual(calcular(caso)["base"], D("4488.82"))
        self.assertIn("R$ 4.488,82", (BASE / "rules" / "ISEN-65-ANOS.md").read_text(encoding="utf-8"))
        self.assertIn("o simplificado não a substitui", (BASE / "rules" / "DED-MENSAL-LISTA.md").read_text(encoding="utf-8"))


class AT007PrecoCondicional(unittest.TestCase):
    def test_exemplo(self):
        def imposto(ganho):
            total, piso = D(0), D(0)
            for f in tabela("ganho-de-capital", "2025-01-01")["faixas"]:
                teto = D(f["ate"]) if f["ate"] is not None else ganho
                total += max(D(0), min(ganho, teto) - piso) * D(f["aliquota"])
                piso = teto
            return total
        t = (BASE / "rules" / "GCAP-PRECO-CONDICIONAL.md").read_text(encoding="utf-8")
        self.assertIn("somam-se", t)
        for valor in (imposto(D(8000000)), 2 * imposto(D(4000000))):
            self.assertIn("R$ " + f"{valor:,.2f}".translate(str.maketrans(",.", ".,")), t)


class AT012Centavos(unittest.TestCase):
    # Perguntas e Respostas IRPF 2026, pergunta 639: base do imposto e imposto a 15% publicado pela Receita. São as contas
    # do guia em que arredondar e cortar dão resultados diferentes.
    GUIA = (("48651.30", "7297.70"), ("166606.50", "24990.98"), ("14174.10", "2126.12"), ("49707.30", "7456.10"),
            ("168882.50", "25332.38"), ("3596.32", "539.45"))

    def test_quota_unica_abaixo_de_cem_reais(self):
        """A conta "imposto dividido por 50" daria zero quotas a quem deve R$ 40,00."""
        texto = (BASE / "rules" / "PAG-QUOTAS.md").read_text(encoding="utf-8")
        self.assertIn("Abaixo de R$ 100,00, é uma quota só", texto)
        for imposto, esperado in (("40", 1), ("99.99", 1), ("100", 2), ("149.99", 2), ("400", 8), ("9000", 8)):
            v = D(imposto)
            self.assertEqual(1 if v < 100 else min(8, int(v / 50)), esperado, imposto)

    def test_selic_das_quotas_comeca_na_terceira(self):
        """A segunda quota paga no prazo tem só 1% (Perguntas e Respostas 2026, pergunta 64)."""
        for arq in [*(BASE / "rules").glob("*.md"), *(BASE / "concepts").glob("*.md"), *(BASE / "patterns").glob("*.md"),
                    BASE / "RULE_MAP.md", BASE / "index.md"]:
            self.assertNotRegex(arq.read_text(encoding="utf-8"), r"(?i)selic desde a segunda", arq.name)

    def test_catalogo_cita_todo_registro_de_captura(self):
        catalogo = (BASE / "fontes" / "CATALOGO.md").read_text(encoding="utf-8")
        for arq in (BASE / "fontes").glob("registro-captura-*.txt"):
            self.assertIn(f"]({arq.name})", catalogo)

    def test_verba_nao_tributada_continua_informada(self):
        """Isento não paga imposto, mas é informado: nenhuma regra manda deixá-lo fora da declaração."""
        for arq in sorted((BASE / "rules").glob("*.md")):
            self.assertNotRegex(arq.read_text(encoding="utf-8"), r"(?i)\bfora da (retenção e da )?declaração", arq.stem)
        self.assertIn("informa", (BASE / "rules" / "TRAB-VERBAS-FORA.md").read_text(encoding="utf-8"))

    def test_a_base_diz_o_criterio(self):
        self.assertEqual(conferir_centavos(BASE), [])

    def test_base_sem_o_criterio_reprova(self):
        with tempfile.TemporaryDirectory() as tmp:
            copia = Path(tmp) / "base"
            (copia / "rules").mkdir(parents=True)
            idx = (BASE / "index.md").read_text(encoding="utf-8")
            (copia / "index.md").write_text(re.sub(r"(?m)^- \*\*Centavos.*\n", "", idx), encoding="utf-8")
            (copia / "rules" / "PAG-QUOTAS.md").write_text("O saldo pode ser pago em até oito quotas.", encoding="utf-8")
            self.assertEqual(len(conferir_centavos(copia)), 4)

    def test_imposto_do_mes_arredonda(self):
        faixas = tabela("tabela-mensal", "2025-05-01")["faixas"]
        self.assertEqual(cent(imposto(faixas, D("5350.50"))), D("562.66"))

    def test_contas_do_guia_da_receita(self):
        for base, publicado in self.GUIA:
            with self.subTest(base=base):
                exato = D(base) * D("0.15")
                self.assertEqual(cent(exato), D(publicado))
                self.assertNotEqual(exato.quantize(D("0.01"), ROUND_DOWN), D(publicado))

    def test_sobra_na_primeira_quota(self):
        self.assertEqual(quotas(D("1000.00"), 3), [D("333.34"), D("333.33"), D("333.33")])
        for valor in ("100.01", "999.99", "12345.67"):
            for n in range(1, 9):
                q = quotas(D(valor), n)
                self.assertEqual((sum(q), len(set(q[1:])) <= 1), (D(valor), True), (valor, n))

    def test_meio_centavo_sobe_com_digito_par(self):
        # o arredondamento bancário (ROUND_HALF_EVEN, o do round() do Python) daria 562,68 e 0,12
        self.assertEqual((cent(D("562.685")), cent(D("0.125"))), (D("562.69"), D("0.13")))

    def test_arredonda_so_no_valor_final(self):
        # arredondar o imposto da tabela e a redução antes de subtrair daria um centavo a mais nos dois
        for rendimento, deducoes, irrf in (("6000.06", "649.60", "382.90"), ("6800.00", "1449.40", "489.45")):
            caso = {"regra": "TAB-REDUTOR-MENSAL", "data_fato": "2026-01-20",
                    "entrada": {"rendimento": D(rendimento), "deducoes_legais": D(deducoes)}}
            with self.subTest(rendimento=rendimento):
                self.assertEqual(calcular(caso)["irrf"], D(irrf))

    def test_nenhum_numero_lido_em_ponto_flutuante(self):
        def numeros(v):
            filhos = v.values() if isinstance(v, dict) else v if isinstance(v, list) else ()
            return [v] if not filhos else [n for f in filhos for n in numeros(f)]
        for arq in sorted([*(BASE / "casos").glob("*.json"), *(BASE / "tabelas").glob("*/*.json")]):
            self.assertFalse([n for n in numeros(ler(arq.relative_to(BASE))) if isinstance(n, float)], arq.name)


if __name__ == "__main__":
    unittest.main()
