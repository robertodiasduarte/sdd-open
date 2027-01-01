"""Conferência da s3 da F107: AT-001 a AT-009 do DEFINE_KB_ACERTOS_s3.

Uso, da raiz do SDD Open:  python3 -B sdd/reports/evidence/KB_ACERTOS_s3/conferir.py [AT001 AT006 ...]
Os AT-006 a AT-008 leem o Starter gerado: a pasta de SDD_STARTER_CLONE ou ~/rdd-worktrees/sdd-starter-f107.
Sem a pasta, eles reprovam. Nada é gravado nela: tudo roda em cópias na pasta temporária. Sem internet.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ / "tests"))
import test_f41_custo_da_frente as f41   # noqa: E402  (o apoio dos testes de custo)

TAG, STARTER_ANTES = "v2.79.0", "v1.6.2"
CUSTO_S2_ANTES = "b6de63c9"
STARTER = Path(os.environ.get("SDD_STARTER_CLONE") or Path.home() / "rdd-worktrees/sdd-starter-f107")
PAGINA = "https://platform.claude.com/docs/en/about-claude/pricing"
NOVOS = {"claude-opus-5-6": "Claude Opus 5.6", "claude-sonnet-5-6": "Claude Sonnet 5.6"}
# o que a fatia toca, além do que o diff mostrar: com tudo já na main, o diff fica vazio e a lista ainda vale
ARQUIVOS = ["sdd/precos/precos.tsv", "sdd/precos/precos-cache.tsv", "tests/test_f41_custo_da_frente.py",
            "sdd/reports/CUSTO_KB_ACERTOS_s1.md", "sdd/reports/CUSTO_KB_ACERTOS_s2.md"]


def roda(*args: str, cwd: Path = RAIZ) -> tuple[int, str]:
    r = subprocess.run(list(args), cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def git(*args: str, cwd: Path = RAIZ) -> str:
    rc, out = roda("git", *args, cwd=cwd)
    if rc:
        raise AssertionError("git %s: %s" % (" ".join(args), out.strip()))
    return out


def dados(texto: str) -> list[str]:
    return [x for x in texto.splitlines() if x.strip() and not x.startswith("#")]


def clona(origem: Path, destino: Path, ref: str) -> Path:
    git("clone", "-q", str(origem), str(destino))
    git("checkout", "-q", "--detach", ref, cwd=destino)
    return destino


def arvore(pasta: Path) -> dict[str, str]:
    """Caminho → modo e conteúdo (o sha do git) de cada arquivo do commit em que a pasta está."""
    out = git("ls-tree", "-r", "HEAD", cwd=pasta)
    return {ln.split("\t", 1)[1]: ln.split("\t", 1)[0] for ln in out.splitlines()}


def confere_starter(pasta: Path, tmp: Path) -> list[str]:
    """Os problemas do commit em que a pasta está; lista vazia = é a geração da TAG, sem edição à mão."""
    ruins = []
    cab = (pasta / "GERADO.txt").read_text(encoding="utf-8").splitlines()[0]
    if ("sdd-open %s " % TAG) not in cab:
        ruins.append("GERADO.txt: saiu de outra tag (%s)" % cab[:60])
    ref = clona(pasta, tmp / "referencia", STARTER_ANTES)
    rc, out = roda(sys.executable, "-B", "scripts/gerar-starter.py", "--tag", TAG, str(ref))
    if rc:
        return ruins + ["a geração de referência falhou: " + out[-300:]]
    git("add", "-A", cwd=ref)
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "ref", cwd=ref)
    a, b = arvore(ref), arvore(pasta)
    return ruins + ["%s: diferente do gerado" % c for c in sorted(set(a) | set(b)) if a.get(c) != b.get(c)]


class ComStarter(unittest.TestCase):
    def setUp(self):
        self.assertTrue((STARTER / "GERADO.txt").is_file(), "sem o Starter gerado: aponte SDD_STARTER_CLONE")
        self.assertEqual(git("status", "--porcelain", cwd=STARTER), "", "o Starter tem mudança fora do commit")
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = Path(t.name)


class AT001(f41.Base):
    """Nominal dos dois modelos com as tabelas reais: 1 milhão de tokens de cada tipo."""

    def custo_de(self, *modelos: str) -> str:
        for nome in ("precos.tsv", "precos-cache.tsv"):
            self.escreve(self.raiz, "sdd/precos/" + nome, (RAIZ / "sdd/precos" / nome).read_text(encoding="utf-8"))
        self.marcas(("10:00:00", "inicio", "define"), ("10:10:00", "fim", "define"))
        m = 1_000_000
        uso = {"input_tokens": m, "output_tokens": m, "cache_read_input_tokens": m, "cache_creation_input_tokens": m}
        self.escreve(self.cc / "projects" / f41.pasta_claude(self.raiz), "s.jsonl", "".join(json.dumps(
            {"type": "assistant", "timestamp": "2026-12-04T10:0%d:00Z" % (i + 1), "requestId": "r%d" % i,
             "message": {"id": "m%d" % i, "model": x, "usage": uso}}) + "\n" for i, x in enumerate(modelos)))
        rc, out, err = self.feature(precos=False)
        self.assertEqual(rc, 0, out + err)
        return out

    def nominal(self, out: str, modelo: str) -> str:
        return next(c for c in f41.linhas(out) if c[0] == "↳ modelo claude · " + modelo)[7]

    def test_nominal(self):
        out = self.custo_de(*NOVOS)
        self.assertEqual(self.nominal(out, "claude-opus-5-6"), "32.2000", out)
        self.assertEqual(self.nominal(out, "claude-sonnet-5-6"), "16.1000", out)
        self.assertIn("Modelos sem preço: nenhum.", out)


class AT003(AT001):
    """O haiku segue fora: n/d e citado, também ao lado de um modelo com preço."""

    def test_nominal(self):
        out = self.custo_de("claude-haiku-5-5", "claude-opus-5-6")
        self.assertEqual(self.nominal(out, "claude-haiku-5-5"), "n/d", out)
        self.assertEqual(self.nominal(out, "claude-opus-5-6"), "32.2000", out)
        self.assertIn("Modelos sem preço: 1 (claude · claude-haiku-5-5)", out)


class AT002(unittest.TestCase):
    def test_linhas_iguais_a_pagina(self):
        fonte = (AQUI / "fonte-precos.md").read_text(encoding="utf-8")
        cab = next(x for x in fonte.splitlines() if "| Base input tokens |" in x)
        self.assertEqual([c.strip() for c in cab.split("|")][2:-1], [
            "Base input tokens", "5m cache writes", "1h cache writes", "Cache hits and refreshes", "Output tokens"])
        for nome, colunas in (("precos.tsv", (0, 4)), ("precos-cache.tsv", (3, 2))):
            tabela = {x.split("\t")[1]: x.split("\t") for x in dados((RAIZ / "sdd/precos" / nome).read_text(encoding="utf-8"))}
            for modelo, titulo in NOVOS.items():
                ln = next(x for x in fonte.splitlines() if ("| %s |" % titulo) in x)
                valores = [re.match(r"\$([0-9.]+) / MTok", c.strip()).group(1) for c in ln.split("|")[2:-1]]
                self.assertIn(modelo, tabela, nome)
                self.assertEqual(tabela[modelo], ["claude", modelo, valores[colunas[0]], valores[colunas[1]], PAGINA,
                                                  "2026-12-31"], nome)


class AT004(unittest.TestCase):
    def test_linhas_antigas(self):
        for nome in ("precos.tsv", "precos-cache.tsv"):
            antes = dados(git("show", "%s:sdd/precos/%s" % (TAG, nome)))
            agora = dados((RAIZ / "sdd/precos" / nome).read_text(encoding="utf-8"))
            self.assertEqual(len(antes), 7, nome)
            self.assertEqual([x for x in agora if x.split("\t")[1] not in NOVOS], antes, nome)


class AT005(unittest.TestCase):
    def total(self, texto: str) -> list[str]:
        return next(c for c in f41.linhas(texto) if c[0] == "**total**")

    def test_relatorios(self):
        for fatia, ref in (("s1", TAG), ("s2", CUSTO_S2_ANTES)):
            nome = "sdd/reports/CUSTO_KB_ACERTOS_%s.md" % fatia
            antes, agora = self.total(git("show", "%s:%s" % (ref, nome))), (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn("n/d", antes[7], nome)
            self.assertEqual(self.total(agora)[2:6], antes[2:6], nome)
            self.assertRegex(self.total(agora)[7], r"^≈?\d+\.\d{4}$", nome)
            self.assertIn("Modelos sem preço: nenhum.", agora, nome)


class AT006(ComStarter):
    def test_so_a_sdd_kb_mudou(self):
        self.assertEqual(confere_starter(STARTER, self.tmp), [])
        self.assertIn('version: "2.6.0"', (STARTER / "skills/sdd-kb/SKILL.md").read_text(encoding="utf-8"))
        antes, agora = arvore(clona(STARTER, self.tmp / "antes", STARTER_ANTES)), arvore(STARTER)
        skills = {c.split("/")[1] for c in agora if c.startswith("skills/")}
        self.assertEqual(len(skills), 23)
        mudou = {c for c in set(antes) | set(agora) if antes.get(c) != agora.get(c)}
        self.assertEqual({c.split("/")[1] for c in mudou if c.startswith("skills/")}, {"sdd-kb"})
        self.assertEqual({c for c in mudou if not c.startswith("skills/")}, {"GERADO.txt", "tests/test_sdd_kb_normativo.py"})


class AT007(ComStarter):
    """Os comandos da CI do Starter, cada um na sua cópia, ao mesmo tempo."""

    COMANDOS = {
        "gerado": "python3 scripts/check-gerado.py",
        "conteudo": "bash scripts/publish-check.sh",
        "versoes": "python3 scripts/check-versions.py --base %s --base-obrigatoria" % STARTER_ANTES,
        "sintaxe": "python3 -m py_compile skills/*/scripts/*.py scripts/*.py && for f in scripts/*.sh skills/*/scripts/*.sh; "
                   "do bash -n \"$f\" || exit 1; done",
        "testes-skills": "for t in skills/*/tests; do [ -d \"$t\" ] || continue; "
                         "python3 -B -m unittest discover -s \"$t\" -p 'test_*.py' || exit 1; done",
        "testes-raiz": "python3 -B -m unittest discover -s tests -p 'test_*.py'",
        "validador": "bash skills/sdd-kb/scripts/gate.sh",
        "zips": "bash scripts/package.sh && test \"$(ls dist/*.zip | wc -l | tr -d ' ')\" = 23",
    }

    def test_ci_do_starter(self):
        def um(par):
            nome, cmd = par
            return nome, roda("bash", "-c", cmd, cwd=clona(STARTER, self.tmp / nome, "HEAD"))
        with ThreadPoolExecutor(4) as ex:
            ruins = {n: out[-400:] for n, (rc, out) in ex.map(um, self.COMANDOS.items()) if rc}
        self.assertEqual(ruins, {})


class AT008(ComStarter):
    def grava(self, pasta: Path) -> None:
        git("add", "-A", cwd=pasta)
        git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "x", cwd=pasta)

    def test_editado_a_mao(self):
        c = clona(STARTER, self.tmp / "mao", "HEAD")
        alvo = c / "skills/sdd-kb/references/pesquisar.md"
        alvo.write_text(alvo.read_text(encoding="utf-8") + "\nlinha escrita à mão\n", encoding="utf-8")
        self.grava(c)
        self.assertEqual(confere_starter(c, self.tmp), ["skills/sdd-kb/references/pesquisar.md: diferente do gerado"])

    def test_outra_tag(self):
        c = clona(STARTER, self.tmp / "tag", STARTER_ANTES)   # a v1.6.2 saiu da v2.78.2
        ruins = confere_starter(c, self.tmp)
        self.assertTrue(ruins and ruins[0].startswith("GERADO.txt: saiu de outra tag"), ruins[:3])


class AT009(unittest.TestCase):
    def test_nao_publica(self):
        base = git("merge-base", "HEAD", "origin/main").strip()
        nomes = sorted(set(git("diff", "--name-only", base).split("\n")) - {""} | set(ARQUIVOS))
        rc, out = roda(sys.executable, "-B", ".agents/skills/sdd-release/scripts/push-de-papel.py", ".", "--branch", "main", *nomes)
        self.assertIn("RESULTADO: NAO_PUBLICA", out)


if __name__ == "__main__":
    pedidos = sys.argv[1:] or ["AT%03d" % n for n in range(1, 10)]
    falhou = 0
    for at in pedidos:
        r = unittest.TextTestRunner(stream=sys.stderr, verbosity=0).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(globals()[at]))
        ruim = len(r.failures) + len(r.errors)
        falhou += ruim
        if not r.testsRun or r.skipped:
            falhou += 1
        print("%s-%s %s (PASS %d · FAIL %d)" % (at[:2], at[2:], "❌" if ruim or not r.testsRun else "✅",
                                               r.testsRun - ruim, ruim), flush=True)
    sys.exit(1 if falhou else 0)
