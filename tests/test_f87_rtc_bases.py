"""F87 s1 — as bases RTC no SDD Open (sdd/kb/rtc-legislacao e sdd/kb/rtc-documentos-fiscais).

Prova os testes de aceitação do DEFINE_SDD_RTC.md:
  AT-001 as duas bases existem, com 53 e 43 regras, registradas no _index.yaml como normativas, e o validate_kb.py
         sai 0 em cada uma;
  AT-002 todo link relativo das bases aponta para arquivo que existe e o nome antigo da pasta não aparece;
  AT-003 o alcance.json de cada base cobre toda regra com exatamente uma família e só valores das listas fechadas;
  AT-004 a conferência do alcance reprova regra sem família, prefixo repetido e valor fora da lista;
  AT-005 a conferência de rastros reprova caminho absoluto de máquina, o nome do repositório privado e CPF/CNPJ
         válido;
  AT-006 o índice e o alcance mantêm a data-base 2026-12-19 e PENDENTE DE REVISÃO;
  AT-007 o funil da sdd-nbc-review continua vendo só as bases nbc-*;
  AT-008 a família restrita sem motivo reprova (governança G04).

Só a biblioteca padrão, sem rede.
"""
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
KB = RAIZ / "sdd" / "kb"
BASES = {"rtc-legislacao": 53, "rtc-documentos-fiscais": 43}
DATA_BASE = "2026-12-19"
PENDENTE = "PENDENTE DE REVISÃO"
NOME_ANTIGO = "reforma-tributaria-consumo"
VALORES = {
    "regimes": {"regular", "simples", "simples-por-fora", "mei"},
    "documentos": {"nfe", "nfce", "nfse", "cte", "bpe", "nenhum"},
}
# O nome do repositório privado da plataforma não entra no Open nem neste teste: só os 16 primeiros hex do sha256 dele,
# em minúsculas (hash inteiro arrisca 11 dígitos seguidos, que o publish-gate barra: LM-012).
NOMES_PRIVADOS_SHA = {"92b9f6cbf6d4bd4b"}
CAMINHO_ABSOLUTO = re.compile(r"(/" + "Users/|/" + "home/[^/\\s]|\\b[A-Za-z]:\\\\[^\\\\\\s])")
# Como cada valor do alcance aparece no título: o motivo de uma dimensão restrita cita um trecho que nomeia um deles.
NOMES_DOS_VALORES = {
    "regular": ("regime regular", "regime normal"), "simples": ("simples",), "simples-por-fora": ("simples",),
    "mei": ("mei",), "nfe": ("nf-e",), "nfce": ("nfc-e",), "nfse": ("nfs-e",), "cte": ("ct-e",), "bpe": ("bp-e",),
    "nenhum": (),
}


def _carregar(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


VARREDURA = _carregar("docs_varredura", RAIZ / "sdd" / "bin" / "docs-varredura.py")
VALIDATE = RAIZ / ".agents" / "skills" / "sdd-kb" / "scripts" / "validate_kb.py"
VALIDA = _carregar("validate_kb", VALIDATE)


def ids_das_regras(base_dir):
    ids = []
    for f in sorted((base_dir / "rules").glob("*.md")):
        m = re.search(r"^regra:\s*(\S+)\s*$", f.read_text(encoding="utf-8"), re.M)
        ids.append(m.group(1) if m else f.stem)
    return ids


def registro_de_captura(f):
    """A exceção do AT-002: só `fontes/registro-captura-*.txt`, que ficam idênticos ao original."""
    return f.parent.name == "fontes" and f.name.startswith("registro-captura-") and f.suffix == ".txt"


def titulos_das_regras(base_dir):
    """{id: título} das regras da base (o `titulo:` do frontmatter; vazio se faltar)."""
    titulos = {}
    for f in sorted((base_dir / "rules").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^regra:\s*(\S+)\s*$", t, re.M)
        ti = re.search(r"^titulo:\s*(.+?)\s*$", t, re.M)
        titulos[m.group(1) if m else f.stem] = ti.group(1) if ti else ""
    return titulos


def familia_de(rid, prefixos):
    """O prefixo mais longo que é o id inteiro ou vem seguido de '-' no id; None se nenhum casa."""
    casam = [p for p in prefixos if rid == p or rid.startswith(p + "-")]
    return max(casam, key=len) if casam else None


def conferir_alcance(base_dir):
    """Lista de problemas do alcance.json da base (vazia quando está certo)."""
    prob = []
    arq = base_dir / "alcance.json"
    if not arq.is_file():
        return [f"{base_dir.name}: alcance.json ausente"]
    try:
        alc = json.loads(arq.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"{base_dir.name}: alcance.json ilegível ({e})"]
    familias = alc.get("familias") or []
    prefixos = [f.get("prefixo") for f in familias]
    for p in sorted({p for p in prefixos if prefixos.count(p) > 1}):
        prob.append(f"{base_dir.name}: família {p} repetida")
    for f in familias:
        for campo, lista in VALORES.items():
            v = f.get(campo)
            if v == "todos":
                continue
            if not isinstance(v, list) or not v or set(v) - lista:
                prob.append(f"{base_dir.name}: família {f.get('prefixo')}: {campo} {v!r} fora da lista")
        motivo = str(f.get("motivo") or "").strip()
        if not motivo:
            prob.append(f"{base_dir.name}: família {f.get('prefixo')}: sem motivo")
        elif f.get("regimes") != "todos" or f.get("documentos") != "todos":
            # G04: a restrição se apoia no título; o motivo cita entre aspas simples o trecho de um título da família
            titulos = [ti.lower() for rid, ti in titulos_das_regras(base_dir).items()
                       if familia_de(rid, [p for p in prefixos if p]) == f.get("prefixo")]
            trechos = re.findall(r"'([^']+)'", motivo)
            if not trechos or any(not any(tr.lower() in ti for ti in titulos) for tr in trechos):
                prob.append(f"{base_dir.name}: família {f.get('prefixo')}: motivo sem trecho do título entre aspas")
                continue
            for campo, dimensao in (("regimes", "o regime"), ("documentos", "o documento")):
                valores = f.get(campo)
                if valores == "todos" or not isinstance(valores, list):
                    continue
                nomes = [n for v in valores for n in NOMES_DOS_VALORES.get(v, ())]
                if not any(re.search(r"(?<![a-z0-9])" + re.escape(n) + r"(?![a-z0-9])", tr.lower())
                           for tr in trechos for n in nomes):
                    prob.append(f"{base_dir.name}: família {f.get('prefixo')}: nenhum trecho citado nomeia {dimensao}")
    usados = set()
    for rid in ids_das_regras(base_dir):
        fam = familia_de(rid, [p for p in prefixos if p])
        if fam is None:
            prob.append(f"{base_dir.name}: regra {rid} sem família no alcance")
        usados.add(fam)
    for p in prefixos:
        if p and p not in usados:
            prob.append(f"{base_dir.name}: família {p} não casa com nenhuma regra")
    return prob


def _digitos_validos(texto):
    for m in re.finditer(r"(?<!\d)(\d{3}\.?\d{3}\.?\d{3}-?\d{2}|\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2})(?!\d)", texto):
        d = re.sub(r"\D", "", m.group(1))
        if (len(d) == 11 and VARREDURA.cpf_valido(d)) or (len(d) == 14 and VARREDURA.cnpj_valido(d)):
            yield m.group(1)


def _cnpj_com_dv(base12):
    """CNPJ com os 2 dígitos verificadores calculados (a fixture não guarda CNPJ válido no pacote)."""
    d = base12
    for pesos in ([5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2], [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]):
        r = sum(int(a) * b for a, b in zip(d, pesos)) % 11
        d += str(0 if r < 2 else 11 - r)
    return d


def _formata_cnpj(d):
    return f"{d[:2]}.{d[2:5]}.{d[5:8]}/{d[8:12]}-{d[12:]}"


def conferir_rastros(base_dir):
    """Lista de arquivos com rastro do repositório privado (o trecho nunca é impresso)."""
    prob = []
    for f in sorted(p for p in base_dir.rglob("*") if p.is_file()):
        rel = f.relative_to(base_dir.parent).as_posix()
        texto = f.read_text(encoding="utf-8", errors="replace")
        if CAMINHO_ABSOLUTO.search(texto):
            prob.append(f"{rel}: caminho absoluto de máquina")
        palavras = set()
        for w in re.findall(r"[a-z0-9_-]{4,}", texto.lower()):
            # o nome inteiro, o nome sem hífen ou sublinhado e cada parte: "nome-main" e "no-me" também casam
            palavras.update([w, re.sub(r"[-_]", "", w)] + re.findall(r"[a-z0-9]{4,}", w))
        if any(hashlib.sha256(w.encode()).hexdigest()[:16] in NOMES_PRIVADOS_SHA for w in palavras):
            prob.append(f"{rel}: nome do repositório privado")
        if any(True for _ in _digitos_validos(texto)):
            prob.append(f"{rel}: CPF ou CNPJ válido")
    return prob


class AT001BasesNoOpen(unittest.TestCase):
    def test_bases_com_as_regras(self):
        for base, n in BASES.items():
            with self.subTest(base=base):
                self.assertTrue((KB / base / "index.md").is_file(), f"{base} sem index.md")
                self.assertEqual(len(ids_das_regras(KB / base)), n)

    def test_registradas_no_indice(self):
        idx = (KB / "_index.yaml").read_text(encoding="utf-8")
        for base in BASES:
            with self.subTest(base=base):
                bloco = re.search(rf"^  {re.escape(base)}:\n((?:    .*\n)+)", idx, re.M)
                self.assertIsNotNone(bloco, f"{base} fora do _index.yaml")
                self.assertIn(f"path: {base}/", bloco.group(1))
                self.assertIn("perfil: normativo", bloco.group(1))

    def test_validate_kb(self):
        for base in BASES:
            with self.subTest(base=base):
                r = subprocess.run([sys.executable, str(VALIDATE), str(KB / base)], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
                self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])


class AT002Links(unittest.TestCase):
    def test_links_relativos_existem(self):
        """O leitor de links é o do validate_kb.py (LM-062: nada de regex próprio)."""
        quebrados, n_links = [], 0
        for base in BASES:
            self.assertTrue((KB / base / "index.md").is_file(), f"{base} ausente: nada a conferir")
            for f in sorted((KB / base).rglob("*.md")):
                for num, alvo in VALIDA.links_em_prosa(f):
                    n_links += 1
                    if not (f.parent / alvo).exists():
                        quebrados.append(f"{f.relative_to(KB)}:{num} → {alvo}")
        self.assertGreater(n_links, 100, "poucos links lidos: o leitor não está vendo as bases")
        self.assertEqual(quebrados, [])

    def test_excecao_so_vale_para_fontes_registro_captura_txt(self):
        self.assertTrue(registro_de_captura(KB / "rtc-legislacao" / "fontes" / "registro-captura-x.txt"))
        self.assertFalse(registro_de_captura(KB / "rtc-legislacao" / "concepts" / "registro-captura-x.md"))
        self.assertFalse(registro_de_captura(KB / "rtc-legislacao" / "fontes" / "registro-captura-x.md"))

    def test_nome_antigo_nao_aparece(self):
        # o registro de captura fica idêntico ao original: o CATALOGO.md confere o SHA-256 dele
        com_nome = [str(f.relative_to(KB)) for base in BASES for f in (KB / base).rglob("*")
                    if f.is_file() and not registro_de_captura(f)
                    and NOME_ANTIGO in f.read_text(encoding="utf-8", errors="replace")]
        self.assertEqual(com_nome, [])


class AT003Alcance(unittest.TestCase):
    def test_toda_regra_com_uma_familia(self):
        for base in BASES:
            with self.subTest(base=base):
                self.assertEqual(conferir_alcance(KB / base), [])


class AT004AlcanceReprova(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.base = self.tmp / "rtc-teste"
        (self.base / "rules").mkdir(parents=True)
        for rid, titulo in (("NFE-A", "Na NF-e, o grupo X"), ("NFE-SIMPLES-B", "Optante do Simples Nacional na NF-e"),
                            ("CTE-C", "No CT-e, o campo Y")):
            (self.base / "rules" / f"{rid}.md").write_text(f"---\nregra: {rid}\ntitulo: {titulo}\n---\n",
                                                           encoding="utf-8")
        self.alc = {"familias": [
            {"prefixo": "NFE", "regimes": "todos", "documentos": ["nfe", "nfce"], "motivo": "o título diz 'NF-e'"},
            {"prefixo": "NFE-SIMPLES", "regimes": ["simples", "mei"], "documentos": ["nfe"],
             "motivo": "o título diz 'Simples Nacional' e 'NF-e'"},
            {"prefixo": "CTE", "regimes": "todos", "documentos": ["cte"], "motivo": "o título diz 'CT-e'"},
        ]}

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _conferir(self):
        (self.base / "alcance.json").write_text(json.dumps(self.alc), encoding="utf-8")
        return conferir_alcance(self.base)

    def test_fixture_certa_passa(self):
        self.assertEqual(self._conferir(), [])

    def test_regra_sem_familia(self):
        self.alc["familias"].pop()
        self.assertIn("rtc-teste: regra CTE-C sem família no alcance", self._conferir())

    def test_prefixo_repetido(self):
        self.alc["familias"].append(dict(self.alc["familias"][0]))
        self.assertIn("rtc-teste: família NFE repetida", self._conferir())

    def test_valor_fora_da_lista(self):
        self.alc["familias"][2]["documentos"] = ["cte", "nfcom"]
        self.assertTrue(any("CTE: documentos" in p for p in self._conferir()))

    def test_base_real_sem_a_familia_cte_reprova(self):
        copia = self.tmp / "rtc-documentos-fiscais"
        shutil.copytree(KB / "rtc-documentos-fiscais", copia)
        alc = json.loads((copia / "alcance.json").read_text(encoding="utf-8"))
        alc["familias"] = [f for f in alc["familias"] if f["prefixo"] != "CTE"]
        (copia / "alcance.json").write_text(json.dumps(alc), encoding="utf-8")
        self.assertIn("rtc-documentos-fiscais: regra CTE-FIM-FSDA-EPEC-GLOBALIZADO sem família no alcance",
                      conferir_alcance(copia))

    def test_prefixo_que_nao_e_palavra_inteira_nao_casa(self):
        self.alc["familias"][2]["prefixo"] = "CT"
        self.assertIn("rtc-teste: regra CTE-C sem família no alcance", self._conferir())


class AT008MotivoDaRestricao(AT004AlcanceReprova):
    """Governança G04: a família restrita sem motivo reprova."""

    def test_familia_restrita_sem_motivo(self):
        self.alc["familias"][1]["motivo"] = ""
        self.assertIn("rtc-teste: família NFE-SIMPLES: sem motivo", self._conferir())

    def test_base_real_restrita_sem_motivo_reprova(self):
        copia = self.tmp / "rtc-documentos-fiscais"
        shutil.copytree(KB / "rtc-documentos-fiscais", copia)
        alc = json.loads((copia / "alcance.json").read_text(encoding="utf-8"))
        for f in alc["familias"]:
            if f["prefixo"] == "NFSE":
                f["motivo"] = ""
        (copia / "alcance.json").write_text(json.dumps(alc), encoding="utf-8")
        self.assertIn("rtc-documentos-fiscais: família NFSE: sem motivo", conferir_alcance(copia))

    def test_familia_restrita_com_motivo_em_branco(self):
        self.alc["familias"][2]["motivo"] = "   "
        self.assertIn("rtc-teste: família CTE: sem motivo", self._conferir())

    def test_motivo_sem_trecho_do_titulo(self):
        self.alc["familias"][2]["motivo"] = "m"
        self.assertIn("rtc-teste: família CTE: motivo sem trecho do título entre aspas", self._conferir())

    def test_trecho_que_nao_esta_no_titulo_da_familia(self):
        self.alc["familias"][2]["motivo"] = "o título diz 'NF-e'"   # é título de outra família
        self.assertIn("rtc-teste: família CTE: motivo sem trecho do título entre aspas", self._conferir())

    def test_regime_restrito_com_trecho_que_so_nomeia_o_documento(self):
        self.alc["familias"][1]["motivo"] = "o título diz 'NF-e'"
        self.assertIn("rtc-teste: família NFE-SIMPLES: nenhum trecho citado nomeia o regime", self._conferir())

    def test_documento_restrito_com_trecho_que_so_nomeia_o_regime(self):
        self.alc["familias"][1]["motivo"] = "o título diz 'Simples Nacional'"
        self.assertIn("rtc-teste: família NFE-SIMPLES: nenhum trecho citado nomeia o documento", self._conferir())

    def test_base_real_restrita_com_motivo_sem_trecho_reprova(self):
        copia = self.tmp / "rtc-documentos-fiscais"
        shutil.copytree(KB / "rtc-documentos-fiscais", copia)
        alc = json.loads((copia / "alcance.json").read_text(encoding="utf-8"))
        for f in alc["familias"]:
            if f["prefixo"] == "NFSE":
                f["motivo"] = "restrito à nota de serviço"
        (copia / "alcance.json").write_text(json.dumps(alc), encoding="utf-8")
        self.assertIn("rtc-documentos-fiscais: família NFSE: motivo sem trecho do título entre aspas",
                      conferir_alcance(copia))


class AT005Rastros(unittest.TestCase):
    def test_bases_sem_rastro(self):
        for base in BASES:
            with self.subTest(base=base):
                self.assertTrue((KB / base / "rules").is_dir(), f"{base} ausente: nada a conferir")
                self.assertEqual(conferir_rastros(KB / base), [])

    def test_fixtures_reprovam(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            base = tmp / "rtc-teste"
            base.mkdir()
            (base / "a.md").write_text("visto em /" + "Users/fulano/projeto\n", encoding="utf-8")
            (base / "e.md").write_text("visto em /" + "home/Fulano/projeto\n", encoding="utf-8")
            (base / "f.md").write_text("visto em C:" + "\\Users\\fulano\\projeto\n", encoding="utf-8")
            (base / "g.md").write_text("visto em /" + "home/_ci/projeto\n", encoding="utf-8")
            (base / "h.md").write_text("visto em D:" + "\\1dados\\projeto\n", encoding="utf-8")
            valido = _cnpj_com_dv("11222333" + "0001")
            (base / "b.md").write_text(f"CNPJ {_formata_cnpj(valido)}\n", encoding="utf-8")
            errado = valido[:-1] + str((int(valido[-1]) + 1) % 10)
            (base / "c.md").write_text(f"CNPJ {_formata_cnpj(errado)} (dígito errado)\n", encoding="utf-8")
            probs = conferir_rastros(base)
            self.assertIn("rtc-teste/a.md: caminho absoluto de máquina", probs)
            self.assertIn("rtc-teste/e.md: caminho absoluto de máquina", probs)
            self.assertIn("rtc-teste/f.md: caminho absoluto de máquina", probs)
            self.assertIn("rtc-teste/g.md: caminho absoluto de máquina", probs)
            self.assertIn("rtc-teste/h.md: caminho absoluto de máquina", probs)
            self.assertIn("rtc-teste/b.md: CPF ou CNPJ válido", probs)
            self.assertFalse(any(p.startswith("rtc-teste/c.md") for p in probs))
        finally:
            shutil.rmtree(tmp)

    def test_nome_privado_reprova_pelo_hash(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            base = tmp / "rtc-teste"
            base.mkdir()
            global NOMES_PRIVADOS_SHA
            guardado = NOMES_PRIVADOS_SHA
            NOMES_PRIVADOS_SHA = guardado | {hashlib.sha256(b"repo-secreto-x").hexdigest()[:16]}
            (base / "d.md").write_text("veio do Repo-Secreto-X\n", encoding="utf-8")
            NOMES_PRIVADOS_SHA = NOMES_PRIVADOS_SHA | {hashlib.sha256(b"segredox").hexdigest()[:16]}
            (base / "e.md").write_text("clonado de segredox-main\n", encoding="utf-8")
            (base / "f.md").write_text("pasta segre_dox\n", encoding="utf-8")
            probs = conferir_rastros(base)
            self.assertIn("rtc-teste/d.md: nome do repositório privado", probs)
            self.assertIn("rtc-teste/e.md: nome do repositório privado", probs)
            self.assertIn("rtc-teste/f.md: nome do repositório privado", probs)
        finally:
            NOMES_PRIVADOS_SHA = guardado
            shutil.rmtree(tmp)


class AT006DataBase(unittest.TestCase):
    def test_indice_e_alcance_pendentes(self):
        for base in BASES:
            with self.subTest(base=base):
                idx = (KB / base / "index.md").read_text(encoding="utf-8")
                self.assertRegex(idx, rf"\*\*Data-base:\*\*\s*{DATA_BASE}")
                self.assertRegex(idx, rf"\*\*Revisado por:\*\*\s*{PENDENTE}")
                alc = json.loads((KB / base / "alcance.json").read_text(encoding="utf-8"))
                self.assertEqual(alc.get("data_base"), DATA_BASE)
                self.assertEqual(alc.get("revisado_por"), PENDENTE)


class AT007FunilNbc(unittest.TestCase):
    def test_funil_nbc_so_ve_nbc(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            shutil.copytree(KB, tmp / "sdd" / "kb")
            (tmp / "sdd" / "NBC_ESCOPO.md").write_text(
                "# Escopo NBC do projeto\n\n- **Porte:** grande, pequena, micro\n"
                "- **Setor:** sem-fins-lucrativos, agronegocio\n- **Ano:** 2027\n", encoding="utf-8")
            nbc = RAIZ / ".agents" / "skills" / "sdd-nbc-review" / "scripts" / "nbc_review.py"
            r = subprocess.run([sys.executable, str(nbc), "funil", str(tmp)], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])
            linhas = [l for l in r.stdout.splitlines() if " · " in l]
            self.assertGreater(len(linhas), 0)
            self.assertFalse([l for l in linhas if "rtc-" in l])
            for base in BASES:
                for rid in ids_das_regras(KB / base)[:5]:
                    self.assertNotIn(rid, r.stdout)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
