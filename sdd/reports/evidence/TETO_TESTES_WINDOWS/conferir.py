#!/usr/bin/env python3
"""Conferência da F105: a suíte inteira continua rodando (contagem) e a execução real no Windows coube no tempo (windows).

Uso, de qualquer pasta (só leitura do repositório; o que é temporário vai para a pasta temporária; sem internet):
  python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py contagem          AT-001, AT-002 e AT-006
  python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py windows [PASTA]   AT-004 (padrão: DEPOIS/, ao lado deste script)
  python3 -B sdd/reports/evidence/TETO_TESTES_WINDOWS/conferir.py autoteste         AT-005: recusa cada evidência ruim, com o motivo

A PASTA da evidência tem:
  COMMIT.txt                  o commit medido, com 12 caracteres (nunca o id da execução: LM-012)
  fatias.tsv                  fatia, conclusao (a do GitHub: success) e segundos (a duração do job)
  fatia-01.tsv a fatia-16.tsv os resumo.tsv dos artefatos testes-windows-fatia-N
Exit: 0 tudo certo · 1 alguma conferência reprovou · 64 uso.
"""
from __future__ import annotations

import json
import math
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
ANTES = "42a5967c"                        # o commit de onde a frente saiu
MODULO_DA_FRENTE = "test_testes_por_modulo"
SCRIPT = "scripts/testes-por-modulo.py"
MEDIDOS = (SCRIPT, "tests/")              # mudou um deles, a medição não vale mais (AT-005)
WORKFLOWS = ".github/workflows/"
FATIAS, TETO_GRUPO, TETO_FATIA = 16, 400, 2100   # fatias; segundos por grupo e por fatia, inclusive
CAB_FATIAS = ["fatia", "conclusao", "segundos"]
CAB_GRUPOS = ["unidade", "estado", "testes", "falhas", "erros", "pulados", "segundos"]
PROCESSOS = 4                             # ao mesmo tempo

# Roda num processo próprio por árvore: importa os testes de lá. Com "partes", lê também o que o script põe em cada parte,
# aberto pelo unittest (o alvo pode ser a classe inteira).
LEITOR = r"""
import contextlib, importlib.util, io, json, sys, unittest
raiz, modo = sys.argv[1:]
def folhas(s):
    for t in s:
        if isinstance(t, unittest.TestSuite):
            yield from folhas(t)
        else:
            yield t
def ids(s):
    return [t.id() for t in folhas(s)]
partes = []
with contextlib.redirect_stdout(io.StringIO()):
    suite = sorted(set(ids(unittest.TestLoader().discover(raiz + "/tests", "test_*.py"))))
    if modo == "partes":
        spec = importlib.util.spec_from_file_location("testes_por_modulo", raiz + "/scripts/testes-por-modulo.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        from pathlib import Path
        for nome, alvos, _ in m.unidades(Path(raiz) / "tests"):
            partes.append([nome, [i for a in alvos for i in ids(unittest.TestLoader().loadTestsFromName(a))]])
print(json.dumps({"suite": suite, "partes": partes}))
"""


class Falha(Exception):
    """A conferência não conseguiu ler o que precisa: reprova, com o motivo."""


def roda(args: list, cwd: Path) -> str:
    # sem as GIT_* de quem chama: dentro de um hook, elas apontariam para outro repositório
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["PYTHONIOENCODING"] = "utf-8"
    r = subprocess.run([str(a) for a in args], cwd=str(cwd), env=env, stdin=subprocess.DEVNULL, capture_output=True,
                       encoding="utf-8", errors="replace")
    if r.returncode:
        fim = (r.stderr.strip() or r.stdout.strip() or "sem mensagem").splitlines()[-1]
        raise Falha("%s saiu %d: %s" % (" ".join(str(a) for a in args[:3]), r.returncode, fim))
    return r.stdout


def git(raiz: Path, *args) -> str:
    return roda(["git", *args], raiz)


def python(raiz: Path, *args) -> str:
    return roda([sys.executable, "-B", *args], raiz)


def resumir(itens, maximo: int = 5) -> str:
    itens = list(itens)
    return ", ".join(map(str, itens[:maximo])) + (" e mais %d" % (len(itens) - maximo) if len(itens) > maximo else "")


def mudancas(raiz: Path, desde: str, *caminhos) -> list:
    """O que mudou desde o commit até a árvore de trabalho, com o que ainda está fora do git."""
    return sorted(set(git(raiz, "diff", "--name-only", desde, "--", *caminhos).splitlines() +
                      git(raiz, "ls-files", "--others", "--exclude-standard", "--", *caminhos).splitlines()))


def fatia_do_script(raiz: Path, i: int) -> list:
    return python(raiz, SCRIPT, "--lista", "--fatia", "%d/%d" % (i, FATIAS)).splitlines()


# ── contagem: AT-001, AT-002 e AT-006 ────────────────────────────────────────────────────────────────────────

def ler_arvore(raiz: Path, modo: str) -> dict:
    lido = json.loads(python(raiz, "-c", LEITOR, raiz, modo).splitlines()[-1])
    quebrados = [i.rsplit(".", 1)[-1] for i in lido["suite"] if i.startswith("unittest.")]
    if quebrados:
        raise Falha("módulo de teste que não importa: " + resumir(quebrados))
    return lido


def ids_do_commit(commit: str, tmp: Path) -> set:
    pasta, pacote = tmp / commit, tmp / (commit + ".tar")
    git(RAIZ, "archive", "--format=tar", "-o", pacote, commit)
    pasta.mkdir()
    with tarfile.open(str(pacote)) as t:
        t.extractall(str(pasta), **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
    return set(ler_arvore(pasta, "ids")["suite"])


def julgar_ids(antes: set, agora: set, na_main: set) -> list:
    motivos = []
    sumiram = sorted(antes - agora)
    if sumiram:
        motivos.append("%d teste(s) do commit %s sumiram: %s" % (len(sumiram), ANTES, resumir(sumiram)))
    estranhos = sorted(i for i in agora - antes - na_main if i.split(".", 1)[0] != MODULO_DA_FRENTE)
    if estranhos:
        motivos.append("%d teste(s) novo(s) que não são desta frente nem da main: %s" % (len(estranhos), resumir(estranhos)))
    return motivos


def julgar_divisao(suite: set, partes: list, fatias: list, de_novo: list) -> list:
    """partes = [(nome, ids)]; fatias e de_novo = as 16 listas de nomes, pedidas 2 vezes."""
    motivos = []
    vezes = Counter(i for _, ids in partes for i in ids)
    for frase, ids in (("em mais de uma parte", [i for i, n in vezes.items() if n > 1]),
                       ("em nenhuma parte", suite - set(vezes)),
                       ("numa parte, mas fora da suíte", set(vezes) - suite)):
        if ids:
            motivos.append("%d teste(s) %s: %s" % (len(ids), frase, resumir(sorted(ids))))
    nomes = {n for n, _ in partes}
    vezes = Counter(n for f in fatias for n in f)
    for frase, sobra in (("em mais de uma fatia", [n for n, k in vezes.items() if k > 1]),
                         ("em nenhuma fatia", nomes - set(vezes)),
                         ("numa fatia, mas fora da divisão", set(vezes) - nomes)):
        if sobra:
            motivos.append("%d parte(s) %s: %s" % (len(sobra), frase, resumir(sorted(sobra))))
    mudou = [i for i, (a, b) in enumerate(zip(fatias, de_novo), 1) if a != b]
    if mudou:
        motivos.append("a divisão não é estável: pedida 2 vezes, mudou na fatia " + resumir(mudou))
    return motivos


def julgar_job(nome: str, texto: str) -> list:
    """Os 3 números do job testes-windows, fora dos comentários."""
    linhas = [ln for ln in texto.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    job = re.search(r"(?ms)^  testes-windows:$(.*?)(?=^  \S|\Z)", "\n".join(linhas))
    if not job:
        return ["%s: não achei o job testes-windows" % nome]
    motivos = []
    for frase, padrao, certo in (
            ("teto de 600 s por grupo", r"--teto-unidade (\S+)", ["600"]),
            ("45 min por fatia", r"(?m)^    timeout-minutes: (\S+)", ["45"]),
            ("16 fatias na matriz", r"(?m)^        fatia: \[(.*?)\]", [", ".join(map(str, range(1, FATIAS + 1)))]),
            ("16 fatias no comando", r'--fatia "\$\{\{ matrix\.fatia \}\}/(\d+)"', [str(FATIAS)])):
        achado = re.findall(padrao, job.group(1))
        if achado != certo:
            motivos.append("%s: o job testes-windows perdeu: %s (achei %s)" % (nome, frase, resumir(achado) or "nada"))
    return motivos


def contagem() -> list:
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(max_workers=PROCESSOS) as ex:
        tmp = Path(t)
        agora = ex.submit(ler_arvore, RAIZ, "partes")
        antes = ex.submit(ids_do_commit, ANTES, tmp)
        base = ex.submit(lambda: git(RAIZ, "merge-base", "HEAD", "origin/main").strip())
        na_main = ex.submit(lambda: ids_do_commit(base.result(), tmp))
        listas = [ex.submit(fatia_do_script, RAIZ, i) for _ in range(2) for i in range(1, FATIAS + 1)]

        def at001():
            a, d = antes.result(), set(agora.result()["suite"])
            return julgar_ids(a, d, na_main.result()), "%d testes no commit %s, %d agora, nenhum perdido" % (len(a), ANTES, len(d))

        def at002():
            lido, fatias = agora.result(), [f.result() for f in listas]
            suite, partes = set(lido["suite"]), lido["partes"]
            return (julgar_divisao(suite, partes, fatias[:FATIAS], fatias[FATIAS:]),
                    "%d testes em %d partes e %d fatias, cada um uma vez, iguais nas 2 leituras" % (len(suite), len(partes), FATIAS))

        def at006():
            motivos = []
            mudou = mudancas(RAIZ, base.result(), WORKFLOWS)
            if mudou:
                motivos.append("%s mudou nesta frente: %s" % (WORKFLOWS, resumir(mudou)))
            for nome in ("publish-gate.yml", "release.yml"):
                motivos += julgar_job(nome, (RAIZ / WORKFLOWS / nome).read_text(encoding="utf-8"))
            return motivos, "600 s por grupo, 45 min por fatia, 16 fatias; workflows sem mudança"

        return [(at, *julgado(f)) for at, f in (("AT-001", at001), ("AT-002", at002), ("AT-006", at006))]


# ── windows: AT-004 ──────────────────────────────────────────────────────────────────────────────────────────

def ler_tsv(arquivo: Path, cabecalho: list) -> list:
    """As linhas de dados. Aceita LF e CRLF (LM-048)."""
    if not arquivo.is_file():
        raise Falha("falta o arquivo %s" % arquivo.name)
    linhas = re.sub(r"\r+\n", "\n", arquivo.read_bytes().decode("utf-8", errors="replace")).rstrip("\n").split("\n")
    tabela = [ln.split("\t") for ln in linhas]
    if tabela[0] != cabecalho:
        raise Falha("%s não começa pelo cabeçalho esperado (%s)" % (arquivo.name, " ".join(cabecalho)))
    for n, campos in enumerate(tabela[1:], 2):
        if len(campos) != len(cabecalho):
            raise Falha("%s, linha %d: esperava %d colunas" % (arquivo.name, n, len(cabecalho)))
    return tabela[1:]


def segundos(texto: str, onde: str) -> float:
    try:
        v = float(texto)
    except ValueError:
        v = math.nan
    if not math.isfinite(v) or v < 0:   # nan passaria calado por qualquer limite
        raise Falha("%s: tempo que não é número: %r" % (onde, texto))
    return v


def julgar_commit(pasta: Path, raiz: Path) -> list:
    arquivo = pasta / "COMMIT.txt"
    if not arquivo.is_file():
        return ["falta o arquivo COMMIT.txt"]
    commit = arquivo.read_text(encoding="utf-8", errors="replace").strip()
    if not re.fullmatch(r"[0-9a-f]{12}", commit):
        return ["COMMIT.txt não traz um commit de 12 caracteres"]
    try:
        git(raiz, "rev-parse", "--verify", "--quiet", commit + "^{commit}")
    except Falha:
        return ["o commit medido %s não existe neste clone" % commit]
    mudou = mudancas(raiz, commit, *MEDIDOS)
    return ["mudou depois do commit medido %s: %s" % (commit, resumir(mudou))] if mudou else []


def julgar_fatias(pasta: Path) -> tuple:
    """(motivos, pior tempo, fatia do pior tempo)."""
    motivos, vistas, pior = [], [], (0.0, 0)
    for fatia, conclusao, tempo in ler_tsv(pasta / "fatias.tsv", CAB_FATIAS):
        vistas.append(fatia)
        if conclusao != "success":
            motivos.append("a fatia %s não está verde: %s" % (fatia, conclusao or "sem conclusão"))
        try:
            s = segundos(tempo, "fatias.tsv, fatia " + fatia)
        except Falha as e:
            motivos.append(str(e))
            continue
        pior = max(pior, (s, fatia), key=lambda p: p[0])
        if s > TETO_FATIA:
            motivos.append("a fatia %s levou %g s, acima de %d s" % (fatia, s, TETO_FATIA))
    esperadas = [str(i) for i in range(1, FATIAS + 1)]
    for frase, nums in (("falta a fatia", [f for f in esperadas if f not in vistas]),
                        ("repete a fatia", [f for f, n in Counter(vistas).items() if n > 1]),
                        ("traz fatia que não existe:", [f for f in vistas if f not in esperadas])):
        if nums:
            motivos.append("fatias.tsv %s %s" % (frase, resumir(nums, FATIAS)))
    return motivos, pior[0], pior[1]


def julgar_grupos(arquivo: Path, esperados: list) -> tuple:
    """(motivos, pior tempo, grupo do pior tempo) de uma fatia."""
    motivos, vistos, pior = [], [], (0.0, "")
    for campos in ler_tsv(arquivo, CAB_GRUPOS):
        nome, estado = campos[:2]
        vistos.append(nome)
        if estado != "OK":
            motivos.append("%s: o grupo %s não está OK: %s" % (arquivo.name, nome, estado or "sem estado"))
        try:
            s = segundos(campos[-1], "%s, %s" % (arquivo.name, nome))
        except Falha as e:
            motivos.append(str(e))
            continue
        pior = max(pior, (s, nome), key=lambda p: p[0])
        if s > TETO_GRUPO:
            motivos.append("%s: o grupo %s levou %g s, acima de %d s" % (arquivo.name, nome, s, TETO_GRUPO))
    if sorted(vistos) != sorted(esperados):
        falta, sobra = Counter(esperados) - Counter(vistos), Counter(vistos) - Counter(esperados)
        motivos.append("%s: os grupos não são os que o script monta agora (falta: %s; sobra: %s)"
                       % (arquivo.name, resumir(sorted(falta), 3) or "nada", resumir(sorted(sobra), 3) or "nada"))
    return motivos, pior[0], pior[1]


def julgar_windows(pasta: Path, raiz: Path, grupos: list) -> tuple:
    """(motivos, resumo). grupos = o que o script monta agora em cada uma das 16 fatias."""
    if not pasta.is_dir():
        return ["a pasta da evidência não existe: %s" % pasta.name], ""
    motivos = julgar_commit(pasta, raiz)
    pior_fatia, pior_grupo = (0.0, 0), (0.0, "")
    try:
        m, *pior_fatia = julgar_fatias(pasta)
        motivos += m
    except Falha as e:
        motivos.append(str(e))
    for i, esperados in enumerate(grupos, 1):
        try:
            m, *pior = julgar_grupos(pasta / ("fatia-%02d.tsv" % i), esperados)
        except Falha as e:
            motivos.append(str(e))
            continue
        motivos += m
        pior_grupo = max(pior_grupo, pior, key=lambda p: p[0])
    return motivos, "pior grupo: %s, %.0f s (limite %d); pior fatia: a %s, %.1f min (limite %d)" % (
        pior_grupo[1], pior_grupo[0], TETO_GRUPO, pior_fatia[1], pior_fatia[0] / 60, TETO_FATIA // 60)


def grupos_de_agora(raiz: Path) -> list:
    with ThreadPoolExecutor(max_workers=PROCESSOS) as ex:
        return list(ex.map(lambda i: fatia_do_script(raiz, i), range(1, FATIAS + 1)))


def windows(pasta: Path) -> list:
    return [("AT-004", *julgado(lambda: julgar_windows(pasta, RAIZ, grupos_de_agora(RAIZ))))]


# ── autoteste: AT-005 ────────────────────────────────────────────────────────────────────────────────────────

def montar_repo(raiz: Path) -> list:
    """Um repositório de verdade, com o script e este arquivo no lugar deles, 17 testes de mentira e a evidência nos limites
    exatos (400 s e 2100 s), uma das tabelas em CRLF. Devolve os grupos de cada fatia."""
    (raiz / "scripts").mkdir(parents=True)
    (raiz / "tests").mkdir()
    shutil.copy(str(RAIZ / SCRIPT), str(raiz / SCRIPT))
    for i in range(FATIAS + 1):
        (raiz / "tests" / ("test_m%02d.py" % i)).write_text(
            "import unittest\nclass T(unittest.TestCase):\n    def test_a(self): pass\n", encoding="utf-8")
    pasta = raiz / AQUI.relative_to(RAIZ) / "DEPOIS"
    pasta.mkdir(parents=True)
    shutil.copy(str(Path(__file__).resolve()), str(pasta.parent / "conferir.py"))
    git(raiz, "init", "-q")
    gravar(raiz)
    grupos = grupos_de_agora(raiz)
    (pasta / "COMMIT.txt").write_text(git(raiz, "rev-parse", "HEAD")[:12] + "\n", encoding="utf-8")
    (pasta / "fatias.tsv").write_bytes(("\t".join(CAB_FATIAS) + "\n" + "".join(
        "%d\tsuccess\t%d\n" % (i, TETO_FATIA) for i in range(1, FATIAS + 1))).encode())
    for i, nomes in enumerate(grupos, 1):
        fim = "\r\n" if i == 2 else "\n"
        (pasta / ("fatia-%02d.tsv" % i)).write_bytes((fim.join(["\t".join(CAB_GRUPOS)] + [
            "%s\tOK\t1\t0\t0\t0\t%d.0" % (n, TETO_GRUPO) for n in nomes]) + fim).encode())
    return grupos


def gravar(raiz: Path) -> None:
    git(raiz, "add", "scripts", "tests")
    git(raiz, "-c", "user.name=autoteste", "-c", "user.email=autoteste@example.invalid", "-c", "commit.gpgsign=false",
        "-c", "core.hooksPath=" + os.devnull, "commit", "-q", "-m", "autoteste")


def troca(arquivo: str, de: str, para: str):
    def estraga(pasta: Path, raiz: Path) -> None:
        alvo = pasta / arquivo
        texto = alvo.read_bytes().decode("utf-8")
        if de not in texto:
            raise Falha("caso do autoteste sem efeito: %r não está em %s" % (de, arquivo))
        alvo.write_bytes(texto.replace(de, para, 1).encode("utf-8"))
    return estraga


def apaga(arquivo: str):
    return lambda pasta, raiz: (pasta / arquivo).unlink()


def acrescenta(caminho: str, commit: bool):
    def estraga(pasta: Path, raiz: Path) -> None:
        with open(str(raiz / caminho), "a", encoding="utf-8", newline="\n") as f:
            f.write("\n# mudou\n")
        if commit:
            gravar(raiz)
    return estraga


def troca_grupos(pasta: Path, raiz: Path) -> None:
    """A mesma suíte, repartida de outro jeito: as tabelas de duas fatias trocadas."""
    a, b = (pasta / "fatia-03.tsv"), (pasta / "fatia-04.tsv")
    ta, tb = a.read_bytes(), b.read_bytes()
    a.write_bytes(tb)
    b.write_bytes(ta)


def commit_que_nao_existe(pasta: Path, raiz: Path) -> None:
    (pasta / "COMMIT.txt").write_text("abcdef" * 2 + "\n", encoding="utf-8")


DIVISAO_MUDOU = "os grupos não são os que o script monta agora"
MUDOU = "mudou depois do commit medido"
# (caso, o que estraga, a frase do motivo; None = tem de passar)
CASOS_WINDOWS = (
    ("evidência boa, nos limites exatos", lambda pasta, raiz: None, None),
    ("mudança fora do script e de tests/", acrescenta("outro.txt", False), None),
    ("sem a pasta", lambda pasta, raiz: shutil.rmtree(str(pasta)), "a pasta da evidência não existe"),
    ("sem COMMIT.txt", apaga("COMMIT.txt"), "falta o arquivo COMMIT.txt"),
    ("COMMIT.txt com 7 caracteres", lambda pasta, raiz: (pasta / "COMMIT.txt").write_text("abcdef1\n", encoding="utf-8"),
     "não traz um commit de 12 caracteres"),
    ("commit que não está no clone", commit_que_nao_existe, "não existe neste clone"),
    ("sem fatias.tsv", apaga("fatias.tsv"), "falta o arquivo fatias.tsv"),
    ("fatias.tsv sem uma fatia", troca("fatias.tsv", "7\tsuccess\t2100\n", ""), "fatias.tsv falta a fatia 7"),
    ("fatias.tsv com fatia repetida", troca("fatias.tsv", "7\tsuccess\t2100\n", "7\tsuccess\t2100\n" * 2),
     "fatias.tsv repete a fatia 7"),
    ("fatias.tsv com fatia a mais", troca("fatias.tsv", "16\tsuccess\t2100\n", "16\tsuccess\t2100\n17\tsuccess\t9\n"),
     "fatia que não existe: 17"),
    ("fatia vermelha", troca("fatias.tsv", "5\tsuccess", "5\tfailure"), "a fatia 5 não está verde: failure"),
    ("fatia cancelada", troca("fatias.tsv", "5\tsuccess", "5\tcancelled"), "a fatia 5 não está verde: cancelled"),
    ("fatia lenta", troca("fatias.tsv", "5\tsuccess\t2100", "5\tsuccess\t2101"), "a fatia 5 levou 2101 s"),
    ("fatia sem tempo", troca("fatias.tsv", "5\tsuccess\t2100", "5\tsuccess\tnan"), "tempo que não é número"),
    ("sem a tabela de uma fatia", apaga("fatia-07.tsv"), "falta o arquivo fatia-07.tsv"),
    ("tabela sem cabeçalho", troca("fatia-07.tsv", "unidade\testado", "x"), "cabeçalho esperado"),
    ("tabela cortada", troca("fatia-07.tsv", "\t0\t400.0", ""), "esperava 7 colunas"),
    ("grupo que bateu no teto", troca("fatia-07.tsv", "\tOK\t", "\tTETO\t"), "não está OK: TETO"),
    ("grupo lento", troca("fatia-07.tsv", "400.0", "400.1"), "levou 400.1 s, acima de 400 s"),
    ("grupo sem tempo", troca("fatia-07.tsv", "400.0", "nan"), "tempo que não é número"),
    ("grupos de outra divisão", troca_grupos, DIVISAO_MUDOU),
    ("fatia sem nenhum grupo", lambda pasta, raiz: (pasta / "fatia-07.tsv").write_text("\t".join(CAB_GRUPOS) + "\n", encoding="utf-8"),
     DIVISAO_MUDOU),
    ("script mudado num commit novo", acrescenta(SCRIPT, True), MUDOU),
    ("teste mudado e ainda sem commit", acrescenta("tests/test_m03.py", False), MUDOU),
    ("teste apagado", lambda pasta, raiz: (raiz / "tests/test_m03.py").unlink(), MUDOU),
    ("teste novo, ainda fora do git", acrescenta("tests/test_novo.py", False), MUDOU),
)


def casos_da_contagem() -> list:
    """(caso, motivos, frase): as regras do contagem, com entradas de mentira."""
    a, b, c = "test_a.T.test_1", "test_a.T.test_2", "test_b.T.test_1"
    suite, partes, fatias = {a, b, c}, [("test_a.T", [a, b]), ("test_b.T", [c])], [["test_a.T"], ["test_b.T"]]
    job = (RAIZ / WORKFLOWS / "publish-gate.yml").read_text(encoding="utf-8")
    novo = MODULO_DA_FRENTE + ".T.test_1"
    return [
        ("ids iguais, mais os da frente e os da main", julgar_ids({a}, {a, c, novo}, {a, c}), None),
        ("teste perdido", julgar_ids({a, b}, {a}, {a, b}), "sumiram: " + b),
        ("teste novo de fora da frente", julgar_ids({a}, {a, c}, {a}), "nem da main: " + c),
        ("divisão boa", julgar_divisao(suite, partes, fatias, fatias), None),
        ("teste em duas partes", julgar_divisao(suite, [partes[0], ("test_b.T", [c, a])], fatias, fatias), "em mais de uma parte: " + a),
        ("teste sem parte", julgar_divisao(suite, [("test_a.T", [a]), partes[1]], fatias, fatias), "em nenhuma parte: " + b),
        ("parte com teste de fora", julgar_divisao({a, b}, partes, fatias, fatias), "fora da suíte: " + c),
        ("parte em duas fatias", julgar_divisao(suite, partes, [["test_a.T"], ["test_a.T", "test_b.T"]], [["test_a.T"], ["test_a.T", "test_b.T"]]),
         "em mais de uma fatia: test_a.T"),
        ("parte sem fatia", julgar_divisao(suite, partes, [["test_a.T"], []], [["test_a.T"], []]), "em nenhuma fatia: test_b.T"),
        ("divisão que muda", julgar_divisao(suite, partes, fatias, fatias[::-1]), "não é estável"),
        ("job sem mudança", julgar_job("x.yml", job), None),
        ("teto trocado", julgar_job("x.yml", job.replace("--teto-unidade 600", "--teto-unidade 900")), "teto de 600 s"),
        ("limite da fatia trocado", julgar_job("x.yml", job.replace("timeout-minutes: 45", "timeout-minutes: 60")), "45 min por fatia"),
        ("fatia a menos na matriz", julgar_job("x.yml", job.replace("14, 15, 16]", "14, 15]")), "16 fatias na matriz"),
        ("divisor trocado", julgar_job("x.yml", job.replace("matrix.fatia }}/16\" --teto", "matrix.fatia }}/15\" --teto")), "16 fatias no comando"),
        ("sem o job", julgar_job("x.yml", "jobs:\n  outro:\n"), "não achei o job"),
    ]


def problema(motivos: list, frase) -> str:
    """Vazio = o caso saiu como devia: o bom sem motivo nenhum, o ruim só com o motivo dele."""
    if frase is None:
        return "devia passar e reprovou: " + resumir(motivos) if motivos else ""
    if not motivos:
        return "devia reprovar e passou"
    return "" if all(frase in m for m in motivos) else "esperava só %r, veio: %s" % (frase, resumir(motivos))


def pela_linha_de_comando(raiz: Path) -> tuple:
    r = subprocess.run([sys.executable, "-B", str(raiz / AQUI.relative_to(RAIZ) / "conferir.py"), "windows"], cwd=str(raiz),
                       stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def autoteste() -> list:
    def julgar():
        with tempfile.TemporaryDirectory() as t:
            molde = Path(t) / "molde"
            grupos = montar_repo(molde)
            pasta_relativa = AQUI.relative_to(RAIZ) / "DEPOIS"

            def caso(item):
                n, (nome, estraga, frase) = item
                raiz = Path(t) / ("caso%02d" % n)
                shutil.copytree(str(molde), str(raiz))
                estraga(raiz / pasta_relativa, raiz)
                return nome, problema(julgar_windows(raiz / pasta_relativa, raiz, grupos)[0], frase)

            with ThreadPoolExecutor(max_workers=PROCESSOS) as ex:
                feitos = list(ex.map(caso, enumerate(CASOS_WINDOWS)))
            feitos += [(nome, problema(motivos, frase)) for nome, motivos, frase in casos_da_contagem()]
            # o comando de verdade: exit 0 com a evidência boa e 1, com o motivo na tela, com a ruim
            rc, tela = pela_linha_de_comando(molde)
            feitos.append(("comando com a evidência boa", "" if rc == 0 and "AT-004 ✅" in tela else "saiu %d: %s" % (rc, tela)))
            acrescenta("tests/test_novo.py", False)(molde / pasta_relativa, molde)
            rc, tela = pela_linha_de_comando(molde)
            feitos.append(("comando com a evidência vencida",
                           "" if rc == 1 and "AT-004 ❌" in tela and MUDOU in tela else "saiu %d: %s" % (rc, tela)))
        return ["%s: %s" % (nome, p) for nome, p in feitos if p], "%d casos, cada um com o resultado e o motivo certos" % len(feitos)
    return [("AT-005", *julgado(julgar))]


# ── saída ────────────────────────────────────────────────────────────────────────────────────────────────────

def julgado(f) -> tuple:
    """(motivos, resumo) de uma conferência; o que não deu para ler vira motivo."""
    try:
        return f()
    except (Falha, OSError, ValueError) as e:
        return [str(e) or type(e).__name__], ""


def main(argv: list) -> int:
    if argv == ["contagem"]:
        resultado = contagem()
    elif argv == ["autoteste"]:
        resultado = autoteste()
    elif argv[:1] == ["windows"] and len(argv) <= 2 and not any(a.startswith("-") for a in argv):
        resultado = windows(Path(argv[1]) if len(argv) == 2 else AQUI / "DEPOIS")
    else:
        print((__doc__ or "").split("\n\n", 1)[1].rstrip(), file=sys.stderr)
        print("RESULTADO: ERRO DE USO", file=sys.stderr)
        return 64
    for at, motivos, resumo in resultado:
        print("%s ❌ %s" % (at, "; ".join(motivos)) if motivos else "%s ✅ %s" % (at, resumo))
    ruim = any(motivos for _, motivos, _ in resultado)
    print("RESULTADO: " + ("VERMELHO" if ruim else "VERDE"))
    return 1 if ruim else 0


if __name__ == "__main__":
    for _canal in (sys.stdout, sys.stderr):   # o ✅ não pode quebrar num terminal cp1252 (LM-015)
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
