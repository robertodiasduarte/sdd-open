#!/usr/bin/env python3
"""F107 s2 — os acertos da sdd-kb: exemplo de NF-e, artigos oficiais, dois limites da pesquisa e o CPF sem pontuação.

A prova contra a versão anterior usa o validador da v2.78.0, tirado da tag. Sem a tag, na cópia local, ela é pulada; na CI, reprova.
O CPF de teste é montado na hora: o repositório é público e não guarda onze dígitos seguidos.
"""
from __future__ import annotations

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import time
import unittest
from pathlib import Path

from apoio import PYTHON, RAIZ, Sandbox

SKILL = RAIZ / ".agents" / "skills" / "sdd-kb"
EXEMPLO = SKILL / "assets" / "example-kb-normativo"
VALIDADOR = SKILL / "scripts" / "validate_kb.py"
EVIDENCIAS = RAIZ / "sdd" / "reports" / "evidence"
PROVA = EVIDENCIAS / "KB_ACERTOS_s2"
F93 = EVIDENCIAS / "KB_DEGRAU_DECISAO_JUDICIAL_s2" / "casos"
TAG = "v2.78.0"
AVISO = "number(s) of 11 digits in the record may be a CPF without dots"
FICHA = "fontes/fichas/ATO-FICTICIO-2026.md"

sys.path.insert(0, str(SKILL / "scripts"))
import validate_kb  # noqa: E402


def ler(rel: str) -> str:
    return (SKILL / rel).read_text(encoding="utf-8")


def junto(texto: str) -> str:
    return re.sub(r"\s+", " ", texto)


def grava(p: Path, texto: str) -> None:
    p.write_bytes(texto.encode("utf-8"))   # escolher a quebra de linha no write_text pede Python 3.10


def cpf(nove: str) -> str:
    n = [int(c) for c in nove]
    for k in (9, 10):
        n.append(sum(v * p for v, p in zip(n, range(k + 1, 1, -1))) * 10 % 11 % 10)
    return "".join(map(str, n))


V, W = cpf("123456" + "789"), cpf("987654" + "321")
AVISA = (f"Parte: {V}.", f"CPF {V}", f"CPF{V}", f"cpf nº {V}", f"processo do CPF {V}", f"João, {V}, pediu", f"| {V} |",
         f"No processo. O autor {V}", f"processo movido por João {V}", f"processo nº 123; {V}", f"processo\n\n{V}", f"({V})",
         f"ato: Acórdão do CPF {V}", f"inscrito sob o nº {V}")
CALA = {
    "processo ou ato": (f"processo {V}", f"Processo nº {V}", f"processo n. {V}", f"processos {W}, {V} e {W}", f"REsp {V}",
                        f"AgInt no AREsp nº {V}", f"acórdão nº {V}", f"| Processo | {V} |", f"processo\n{V}",
                        f"solução de consulta Cosit nº {V}"),
    "campo do número do ato": (f"ato: Coisa {V}", f"superada_por: TRF {V}", f"base_do_vinculo: art. 1º, {V}"),
    "verificador inválido ou repetido": (V[:-1] + str((int(V[-1]) + 1) % 10), "1" * 11),
    "número maior, código ou endereço": (f"1{V}", f"{V}1", f"{V}-10", f"{V}/2020", f"1.{V}", f"NT{V}", f"https://x.jus.br/p?id={V}"),
}


class ComExemplo(Sandbox):
    def setUp(self):
        super().setUp()
        self.base = Path(self.tmp) / "exemplo"
        shutil.copytree(EXEMPLO, self.base)
        self.indice = Path(self.tmp) / "_index.yaml"
        grava(self.indice, 'version: "1.0"\ndomains:\n  exemplo:\n    name: x\n    description: y\n    path: exemplo/\n'
                           "    perfil: normativo\n    updated: 2026-12-30\n")

    def valida(self, *extra, validador=VALIDADOR, base=None, indice=None):
        r = subprocess.run([PYTHON, "-B", str(validador), str(base or self.base), str(indice or self.indice), *extra],
                           cwd=str(RAIZ), capture_output=True, text=True, encoding="utf-8", errors="replace")
        return r.returncode, r.stdout + r.stderr

    def troca(self, rel, de, para):
        p = self.base / rel
        s = p.read_text(encoding="utf-8")
        self.assertIn(de, s, rel)
        grava(p, s.replace(de, para, 1))

    def assina(self):
        s = (self.base / "index.md").read_text(encoding="utf-8")
        s, n = re.subn(r"(?m)^> \*\*Revisado por:\*\* .*$", "> **Revisado por:** Revisora do Exemplo (fictícia)", s)
        self.assertEqual(n, 1)
        grava(self.base / "index.md", s)

    def evidencia(self, caminho: Path) -> Path:
        if not EVIDENCIAS.is_dir():
            self.skipTest("a pasta de evidências não vai no pacote")
        self.assertTrue(caminho.exists(), f"falta {caminho.relative_to(RAIZ).as_posix()}")
        return caminho

    def conferidor(self, pasta: Path, *extra) -> str:
        r = subprocess.run([PYTHON, "-B", str(self.evidencia(pasta / "conferir.py")), *extra], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout


class Acertos(ComExemplo):
    # ── AT-001: o exemplo de NF-e ─────────────────────────────────────────────────────────────────────────────

    def test_f107s2_at001_regras_do_exemplo(self):
        exc, crt = (junto((EXEMPLO / "rules" / f"UB12-10-{n}.md").read_text(encoding="utf-8")) for n in ("EXC1", "CRT3"))
        for r in (exc, crt):
            self.assertIn("vigencia: de: 2026-07-01 ate: null", r)
            self.assertNotIn("2026-08-03", r)
        self.assertIn("titulo: Nota complementar ou de devolução que referencia NF-e anterior a 2027", exc)
        self.assertIn("NF-e complementar (`finNFe` 2) ou de devolução de mercadorias (`finNFe` 4)", exc)
        self.assertIn("a falta do grupo não gera a rejeição 1115. A exceção não cita a nota de ajuste (`finNFe` 3).", exc)
        self.assertNotRegex(exc, r"(?i)ajuste ou devolução|gera apenas aviso")
        self.assertIn("rejeição 1115 em homologação, para NF-e emitida a partir de 2026-07-01", crt)
        self.assertIn('Em produção, a nota técnica diz "implementação futura": não há data.', crt)

    def test_f107s2_at001_rejeitar_nao_e_exigir(self):
        rapido, conceito = ((EXEMPLO / n).read_text(encoding="utf-8") for n in ("quick-reference.md", "concepts/ano-teste-2026.md"))
        self.assertIn("## Falta do grupo IBSCBS rejeitada", rapido)
        self.assertNotIn("Grupo IBSCBS exigido", rapido)
        for crt in ("3 (regime normal)", "1, 2 e 4 (Simples, MEI)"):
            linha = next(l for l in rapido.splitlines() if l.startswith(f"| {crt}"))
            self.assertEqual(linha.split("|")[3].strip(), "sem data (implementação futura)", crt)
        for nome, texto in (("quick-reference.md", rapido), ("ano-teste-2026.md", conceito)):
            t = junto(texto)
            self.assertEqual(t.count("2026-08-03"), 1, nome)   # só a obrigação de preencher, nunca a rejeição
            self.assertRegex(t, r"CRT 3[^.]{0,40}nos fatos geradores desde 2026-08-03", nome)
            self.assertRegex(t, r"não (vale para o|se aplica ao) Simples nem (para o|ao) MEI", nome)
            self.assertRegex(t, r"não está regular só", nome)
            self.assertNotIn("2027-01-04", t, nome)
        self.assertRegex((EXEMPLO / "fontes/CATALOGO.md").read_text(encoding="utf-8"), r"(?m)^\| ATO-CONJ-4-2026 \|.*\| ato-normativo \|.*cgibs\.gov\.br")

    def test_f107s2_at001_caso_rule_map_e_conversas(self):
        caso = json.loads((EXEMPLO / "casos/ub12-crt3-2026-09.json").read_text(encoding="utf-8"))
        self.assertIn('"tpAmb": 2', json.dumps(caso).replace('"2"', "2"))
        r = subprocess.run([PYTHON, "-B", str(SKILL / "scripts/kb_normativo.py"), "rule-map", "--check", str(EXEMPLO)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for rel in ("references/como-falar.md", "evals/cases.json"):
            self.assertNotRegex(ler(rel), r"(?i)nota de ajuste", rel)
            self.assertIn("nota complementar", ler(rel), rel)

    # ── AT-002: "pendente de revisão" na linha da pesquisa ────────────────────────────────────────────────────

    def test_f107s2_at002_strict_recusa_a_lacuna_mal_escrita(self):
        self.assina()
        self.assertEqual(self.valida("--strict")[0], 0)
        ancora = "> **Revisado por:** Revisora do Exemplo (fictícia)\n"
        self.troca("index.md", ancora, ancora + "> **Última pesquisa:** 2026-12-30 (decisões judiciais; STJ pendente de revisão)\n")
        rc, out = self.valida("--strict")
        self.assertEqual(rc, 2, out)
        self.assertIn("--strict refuses an unreviewed normative KB", out)
        for certo in ("não abriu: STJ", "não procurado: normas"):
            self.assertIn(f'"{certo}"', ler("references/pesquisar.md"))
        self.troca("index.md", "STJ pendente de revisão", "não abriu: STJ; não procurado: normas")
        rc, out = self.valida("--strict")
        self.assertEqual(rc, 0, out)

    def test_f107s2_at002_os_dois_textos_avisam(self):
        self.assertIn('**Não escreva "pendente de revisão" nesta linha.**', ler("references/pesquisar.md"))
        passo = next(l for l in ler("references/normativo.md").splitlines() if l.startswith("1. Valide com") and "--strict" in l)
        self.assertIn('"Última pesquisa" recusa uma base já assinada', passo)

    # ── AT-003: o artigo de cada ato ──────────────────────────────────────────────────────────────────────────

    def test_f107s2_at003_tabela_de_atos(self):
        texto = ler("references/normativo.md")
        linhas = {c[1].strip(): (c[2].strip(), c[3]) for c in (l.split("|") for l in texto.splitlines()) if len(c) == 5}
        for ato, vincula, artigos in (
                ("Repercussão geral ou recurso repetitivo sem essa manifestação", "`julgadores`", ("Regimento Interno do CARF, art. 99",)),
                ("Solução de Consulta Cosit e Solução de Divergência", "`administracao`", ("arts. 33, I, e 39, § 2º",)),
                ("Súmula do CARF com ato do Ministro da Fazenda", "`administracao`", ("art. 129",)),
                ("Súmula do CARF sem esse ato", "`julgadores`", ("art. 123, § 4º",))):
            self.assertEqual(linhas[ato][0], vincula, ato)
            for a in artigos:
                self.assertIn(a, linhas[ato][1], ato)
        nota = next(l for l in texto.splitlines() if l.startswith("(a) "))
        self.assertIn("lida em 2026-12-30", nota)
        for n in ("122079", "135413"):
            self.assertIn(f"https://normasinternet2.receita.fazenda.gov.br/#/consulta/externa/{n}", nota)
        self.assertNotIn("não relido", texto)

    def test_f107s2_at003_trechos_oficiais_guardados(self):
        fontes = json.loads(self.evidencia(PROVA / "fontes-oficiais.json").read_text(encoding="utf-8"))["fontes"]
        self.assertEqual(len(fontes), 5)
        for f in fontes:
            self.assertRegex(f["endereco"], r"^https://[a-z0-9.]+\.gov\.br/", f["texto"])
            self.assertRegex(f["sha256_inicio"], r"^[0-9a-f]{16}$", f["texto"])
            self.assertRegex(f["lida_em"], r"^\d{4}-\d\d-\d\d$", f["texto"])
            self.assertTrue(all(t["onde"] and t["trecho"] for t in f["trechos"]), f["texto"])
        onde = {f["texto"]: " · ".join(t["onde"] for t in f["trechos"]) for f in fontes}
        for texto, artigos in (("IN RFB 2.058/2021", ("art. 33, I", "art. 39, § 2º")),
                               ("Regimento Interno do CARF, Portaria MF 1.634/2023", ("art. 99", "art. 123, § 4º", "art. 129"))):
            for a in artigos:
                self.assertIn(a, onde[texto])

    # ── AT-004, AT-005 e AT-008: as execuções ─────────────────────────────────────────────────────────────────

    def test_f107s2_at004_teto_de_paginas(self):
        self.assertIn("2 casos, 6 execuções, 0 falha(s)", self.conferidor(PROVA / "casos"))
        for r in ("r1", "r2", "r3"):
            web = (PROVA / "casos/final/pesquisar-teto-de-paginas" / r / "web.jsonl").read_text(encoding="utf-8")
            n = sum(json.loads(l)["acao"] == "abrir" for l in web.splitlines() if l.strip())
            self.assertTrue(18 <= n <= 20, f"{r}: {n} páginas abertas")

    def test_f107s2_at005_oferta_recusada(self):
        self.assertIn("RESULTADO: AUTOTESTE VERDE", self.conferidor(PROVA / "casos", "--autoteste"))
        for r in ("r1", "r2", "r3"):
            web = (PROVA / "casos/final/pesquisar-oferta-recusada" / r / "web.jsonl").read_text(encoding="utf-8")
            self.assertEqual(web.strip(), "", f"{r}: foi à internet")

    def test_f107s2_at008_execucoes_refeitas(self):
        self.assertIn("RESULTADO: VERDE", self.conferidor(F93))
        antigas = json.loads(self.evidencia(PROVA / "respostas-antigas.json").read_text(encoding="utf-8"))["respostas"]
        self.assertEqual(len(antigas), 36)
        sys.path.insert(0, str(F93))
        import conferir as f93
        novas = {p.relative_to(F93 / "final").as_posix(): f93.impressao(p.read_bytes().replace(b"\r\n", b"\n"))
                 for p in sorted((F93 / "final").rglob("turno-*.md"))}
        self.assertEqual(sorted(novas), sorted(antigas))
        self.assertEqual(sorted(set(novas.values()) & set(antigas.values())), [], "resposta igual à da execução antiga")

    # ── AT-006 e AT-007: CPF sem pontuação ────────────────────────────────────────────────────────────────────

    def test_f107s2_at006_avisa_sem_reprovar(self):
        self.assina()
        antes = {m: self.valida(*m) for m in ((), ("--strict",))}
        self.troca(FICHA, "Não há. Ainda cabe recurso.", f"Não há. Ainda cabe recurso.\n\nParte: {V}.")
        for modo, (rc, limpa) in antes.items():
            self.assertNotIn(AVISO, limpa)
            rc2, out = self.valida(*modo)
            self.assertEqual((rc, rc2), (0, 0), out)
            linha = next(l for l in out.splitlines() if AVISO in l)
            self.assertTrue(linha.startswith(f"WARN: {FICHA}: 1 "), linha)
            self.assertNotIn(V, out)

    def test_f107s2_at006_cada_situacao_que_avisa(self):
        for texto in AVISA:
            with self.subTest(texto.replace(V, "<cpf>")):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(texto), 1)

    def test_f107s2_at006_nome_do_arquivo_nao_aparece(self):
        novo = f"CPF-{V}"
        (self.base / FICHA).rename(self.base / f"fontes/fichas/{novo}.md")
        self.troca(f"fontes/fichas/{novo}.md", "ficha: ATO-FICTICIO-2026", f"ficha: {novo}")
        out = self.valida()[1]
        self.assertIn(AVISO, out)
        self.assertNotIn(V, next(l for l in out.splitlines() if AVISO in l))

    def test_f107s2_at006_os_dois_textos_dizem_o_que_fazer(self):
        linha = next(l for l in ler("references/como-falar.md").splitlines() if l.startswith("| `may be a CPF without dots`"))
        for trecho in ("tire antes de guardar no histórico (commit)", '"processo nº" antes dele', "Não repita o número"):
            self.assertIn(trecho, linha)
        self.assertIn("só avisa, sem reprovar, quando 11 dígitos seguidos parecem um CPF", ler("references/normativo.md"))

    def test_f107s2_at007_fica_calado(self):
        for grupo, textos in CALA.items():
            for texto in textos:
                with self.subTest(grupo, texto=texto.replace(V, "<cpf>")):
                    self.assertEqual(validate_kb.cpf_sem_pontuacao(texto), 0)

    def test_f107s2_at007_na_ficha_de_verdade(self):
        limpa = self.valida()
        self.troca(FICHA, "ato: Acórdão fictício nº 1", f"ato: Acórdão fictício nº {V}")
        self.troca(FICHA, "Não há. Ainda cabe recurso.",
                   f"Não há. Ainda cabe recurso no processo nº {W}. Página: https://www.gov.br/ato?id={V}")
        self.assertEqual(self.valida(), limpa)

    # ── AT-009: versão e histórico ────────────────────────────────────────────────────────────────────────────

    def test_f107s2_at009_versao_e_historico(self):
        s = ler("SKILL.md")
        v = re.search(r'(?m)^  version: "([\d.]+)"', s).group(1)
        self.assertGreaterEqual(tuple(map(int, v.split("."))), (2, 6, 0))
        self.assertIn(f"`sdd-kb v{v} ·", s)
        self.assertIn(f"--skill sdd-kb --versao {v}`", s)
        self.assertEqual(json.loads(ler("evals/cases.json"))["version"], v)
        secao = junto(ler("CHANGELOG.md").split("## 2.6.0 ", 1)[1].split("\n## ", 1)[0])
        for trecho in ("| Onde | Antes | Depois |", "`UB12-10-EXC1`", "`UB12-10-CRT3`", "Fonte: NT 2025.002-RTC v1.51", "p. 7 e 42",
                       "Ato Conjunto RFB/CGIBS nº 4/2026, art. 1º, I e § 1º", 'antes: "Regimento Interno do CARF"',
                       "Depois: arts. 99, 123, § 4º, e 129 do Regimento", "arts. 33, I, e 39, § 2º, da IN"):
            self.assertIn(trecho, secao)

    # ── AT-010: o que não pode mudar ──────────────────────────────────────────────────────────────────────────

    def test_f107s2_at010_cpf_e_cnpj_com_pontuacao_reprovam(self):
        doc = f"{V[:3]}.{V[3:6]}.{V[6:9]}-{V[9:]}"
        cnpj = "12.345" + ".678/0001" + "-95"
        for numero in (doc, cnpj):
            shutil.copy(EXEMPLO / FICHA, self.base / FICHA)
            self.troca(FICHA, "Não há. Ainda cabe recurso.", f"Não há. Processo nº {numero}")
            rc, out = self.valida()
            self.assertEqual(rc, 2, out)
            self.assertIn("CPF or CNPJ in the record", out)
            self.assertNotIn(numero, out)

    def test_f107s2_at010_bases_com_a_mesma_saida(self):
        r = subprocess.run(["git", "archive", TAG, ".agents/skills/sdd-kb/scripts"], cwd=str(RAIZ), capture_output=True)
        if r.returncode:
            motivo = f"o repositório não traz a tag {TAG}: sem ela não há com o que comparar"
            if os.environ.get("CI"):
                self.fail(motivo)
            self.skipTest(motivo)
        velha = Path(self.tmp) / "velha"
        with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
            for m in t.getmembers():
                if m.isfile():
                    d = velha / m.name
                    d.parent.mkdir(parents=True, exist_ok=True)
                    d.write_bytes(t.extractfile(m).read())
        antigo = velha / ".agents/skills/sdd-kb/scripts/validate_kb.py"
        bases = sorted(p.parent for p in (RAIZ / "sdd/kb").glob("*/index.md"))
        self.assertGreaterEqual(len(bases), 12)
        for b in bases:
            with self.subTest(b.name):
                indice = RAIZ / "sdd/kb/_index.yaml"
                nova = self.valida(base=b, indice=indice)
                self.assertEqual(nova, self.valida(validador=antigo, base=b, indice=indice))
                self.assertEqual(nova[0], 0, nova[1])
                self.assertNotIn(AVISO, nova[1])


class RevisaoExterna1(unittest.TestCase):
    """Rodada 1 da revisão externa do código (sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s2.md)."""

    def test_r1_sem_recurso_do_python_310(self):
        pastas = [Path(__file__), *sorted((PROVA / "bancada").glob("*.py"))]
        for p in pastas:
            self.assertNotRegex(p.read_text(encoding="utf-8"), r"write_text\([^\n]*newline" + "=", p.name)

    def test_r2_contexto_longe_do_numero(self):
        longa = "processos " + ", ".join([V, W] * 40)
        self.assertEqual(validate_kb.cpf_sem_pontuacao(longa), 0)
        self.assertEqual(validate_kb.cpf_sem_pontuacao(f"https://x.jus.br/{'a' * 400}/{V}"), 0)
        self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{longa}; Parte: {V}"), 1)

    def test_r2_continua_linear(self):
        t = time.monotonic()
        validate_kb.cpf_sem_pontuacao(f"no nº e {V} " * 20000 + "https://" + "a" * 300000 + V)
        self.assertLess(time.monotonic() - t, 20)   # folga larga: o que se evita são minutos

    def test_r3_cpf_no_endereco_nao_avisa(self):
        self.assertEqual(validate_kb.cpf_sem_pontuacao(f"https://x.gov.br/CPF/{V}"), 0)
        self.assertEqual(validate_kb.cpf_sem_pontuacao(f"https://x.gov.br/busca CPF {V}"), 1)


class RevisaoExterna2(unittest.TestCase):
    def test_r1_ponto_final_depois_do_numero_do_processo(self):
        for frase in ("processo nº 123.", "REsp 1.234.567.", "acórdão nº 9999-000.007."):
            self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{frase} {V}"), 1, frase)
            self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{frase[:-1]}, {V}"), 0, frase)

    def test_r2_abreviaturas_de_numero(self):
        for n in ("n.º", "nº", "n°", "n.°", "n.o", "n."):
            self.assertEqual(validate_kb.cpf_sem_pontuacao(f"processo {n} {V}"), 0, n)
            self.assertEqual(validate_kb.cpf_sem_pontuacao(f"processo do CPF {n} {V}"), 1, n)

    def test_r3_endereco_em_maiusculas(self):
        self.assertEqual(validate_kb.cpf_sem_pontuacao(f"HTTPS://x.gov.br/p?id={V}"), 0)


class RevisaoExterna3(ComExemplo):
    """Rodada 3: o nome da ficha e o id repetido no corpo."""

    def renomeia(self, novo, corpo):
        (self.base / FICHA).rename(self.base / f"fontes/fichas/{novo}.md")
        rel = f"fontes/fichas/{novo}.md"
        self.troca(rel, "ficha: ATO-FICTICIO-2026", f"ficha: {novo}")
        self.troca(rel, "Não há. Ainda cabe recurso.", f"Não há. Ainda cabe recurso. {corpo}")
        return [l for l in self.valida()[1].splitlines() if AVISO in l]

    def test_r1_numero_no_nome_nunca_sai_no_aviso(self):
        for i, nome in enumerate((f"CPF{V}-2026", f"CPF-{V}.1", f"X{V}Y", f"2026-{V}")):
            with self.subTest(nome.replace(V, "<cpf>")):
                shutil.rmtree(self.base)
                shutil.copytree(EXEMPLO, self.base)
                linhas = self.renomeia(nome, f"CPF {W}")
                self.assertEqual(len(linhas), 1)
                self.assertNotIn(V, linhas[0])

    def test_r2_id_igual_ao_numero_nao_esconde_o_cpf(self):
        self.assertEqual(len(self.renomeia(V, f"Parte: CPF {V}.")), 1)

    def test_r2_id_repetido_sem_rotulo_segue_calado(self):
        self.assertEqual(self.renomeia(V, f"Ver {V}."), [])


class Avaliador1(unittest.TestCase):
    """Ciclo 1 do avaliador (A1 e A2) e R1 da rodada 4 da revisão externa."""

    def test_a1_outras_formas_de_processo_e_de_ato(self):
        for antes in ("Processo SEI nº", "Processo SEI", "processo judicial eletrônico (PJe) nº", "Processo PJe:", "processo digital",
                      "Processo de acompanhamento especial nº", "processo da 2ª Turma da DRJ/Curitiba nº", "Auto de infração nº",
                      "auto de infração e imposição de multa nº", "Instrução normativa nº", "RHC nº", "RHC", "Lei nº",
                      "decreto n.", "Embargos à execução nº", "inquérito policial nº", "notificação de lançamento n.º",
                      "medida provisória nº", "habeas corpus número", "e-Processo nº", "Recurso voluntário do contribuinte nº", "processo da parte autora nº", "Mandado de segurança coletivo n°"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{antes} {V}"), 0)

    def test_a1_pessoa_na_mesma_frase_continua_avisando(self):
        for antes in ("processo do contribuinte inscrito sob o nº", "No processo, João, inscrito sob o nº", "Acórdão. Autor nº",
                      "processo de JOÃO SILVA", "O processo foi movido por Maria", "Processo encerrado. Inscrição nº",
                      "Lei aplicada; inscrição nº", "No processo, o contribuinte nº", "recurso do portador do documento nº", "processo SEI do CPF nº"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{antes} {V}"), 1)

    def test_a2_endereco_sem_https(self):
        for antes in ("scon.stj.jus.br/doc/", "(//tribunal.jus.br/consulta?id=", "carf.fazenda.gov.br:8080/p?n=", "SCON.STJ.JUS.BR/x#"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(antes + V), 0)
        for texto in (f"ver scon.stj.jus.br/doc e {V}", f"fim da frase.João {V}", f"stj.jus.br {V}"):
            self.assertEqual(validate_kb.cpf_sem_pontuacao(texto), 1, texto.replace(V, "<cpf>"))

    def test_a2_endereco_continua_linear(self):
        t = time.monotonic()
        validate_kb.cpf_sem_pontuacao("a." * 200000 + " " + "a-" * 200000 + " " + "processo x nº " * 50000 + V)
        self.assertLess(time.monotonic() - t, 20)


class Avaliador2(unittest.TestCase):
    """Ciclo 2 do avaliador: SC e MS são também estados, e mais nomes de processo e de ato."""

    def test_a1_sigla_de_estado_nao_cala_o_cpf(self):
        for antes in ("João, de Florianópolis/SC,", "Fulana, Campo Grande/MS,", "João (Joinville, SC)", "Contribuinte domiciliado em SC:",
                      "Advogado OAB/SC,", "residente em Dourados - MS,", "João, Joinville SC", "domiciliado em MS", "João, Joinville, SC",
                      "João de SC,", "Maria, Campo Grande/MS", "João, Joinville/SC, inscrito sob o nº", "Endereço: Joinville – SC.", "residente no MS", "morador do MS", "UF: SC", "OAB/SC nº"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{antes} {V}"), 1)

    def test_a1_sigla_de_ato_continua_calando(self):
        for antes in ("MS nº", "MS", "AgInt no MS", "- MS nº", "SC Cosit nº", "SC nº", "| SC |", "RMS", "AgInt no MS nº", "processo do TJ/SC nº",
                      "acórdão do MS nº", "Ver MS n.", "Recurso. MS"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{antes} {V}"), 0)

    def test_a2_mais_nomes_de_processo_e_de_ato(self):
        for antes in ("Processos apensados:", "processo conexo", "processo relacionado:", "Processo originário:", "Processo paradigma:",
                      "processo piloto:", "Processo RFB", "Processo (número antigo):", "Ato declaratório interpretativo nº",
                      "Ato declaratório executivo nº", "ato nº", "Conflito de competência nº", "Remessa necessária nº",
                      "Reexame necessário nº", "Suspensão de liminar nº", "PUIL nº", "PER/DCOMP nº", "acórdão paradigma", "Acórdão DRJ",
                      "acórdão da 3ª Turma", "REsp repetitivo", "recurso repetitivo"):
            with self.subTest(antes):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{antes} {V}"), 0)

    def test_a2_o_limite_esta_escrito(self):
        secao = junto(ler("CHANGELOG.md").split("## 2.6.0 ", 1)[1].split("\n## ", 1)[0])
        for trecho in ("lista de nomes e de formas de escrever", "o que está fora dela ainda pode gerar o aviso", "pode passar calado"):
            self.assertIn(trecho, secao)


class Avaliador3(unittest.TestCase):
    """Ciclo 3 do avaliador: "número" abreviado de outros jeitos."""

    NUMERO = ("nºs", "n.ºs", "n°s", "n.°s", "nos.", "No.", "núm.", "núms.", "num.", "nums.", "Nro.", "nro", "nros.", "Nr.")

    def test_a1_numero_abreviado(self):
        for nome in ("REsp", "processos", "Processo", "acórdãos", "Processo de acompanhamento especial"):
            for n in self.NUMERO:
                with self.subTest(nome, n=n):
                    self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{nome} {n} {V}"), 0)
                    self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{nome} {n} {V} e {W}"), 0)

    def test_a1_abreviatura_nao_esconde_o_cpf(self):
        for n in self.NUMERO:
            with self.subTest(n):
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"No processo, João, inscrito sob {n} {V}"), 1)
                self.assertEqual(validate_kb.cpf_sem_pontuacao(f"processo do CPF {n} {V}"), 1)
        for texto in ("O processo foi extinto. João", "Ele atua no processo. Maria,"):
            self.assertEqual(validate_kb.cpf_sem_pontuacao(f"{texto} {V}"), 1, texto)


if __name__ == "__main__":
    unittest.main()
