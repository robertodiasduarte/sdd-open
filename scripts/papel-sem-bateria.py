#!/usr/bin/env python3
"""papel-sem-bateria.py — este push na main só mexe em papel da fila, ou a bateria do publish-gate.yml precisa rodar?

Cada gravação da fila é um push, e a bateria inteira (18 máquinas) não lê esse texto. Ela só é pulada quando TODOS os
commits do push, um por um, só criam ou alteram papel neutro: os .md que o roadmap-gravar.sh escreve e que nenhum teste lê
nem o pacote leva. A diferença entre as pontas não basta: esconderia o código que um commit põe e o seguinte tira.

USO-INICIO
  papel-sem-bateria.py [--limite 60]     (segundos por comando do git)
USO-FIM
Lê GITHUB_EVENT_NAME, GITHUB_SHA e ANTES (o github.event.before); grava pular=sim ou pular=nao em GITHUB_OUTPUT. Na dúvida,
pular=nao: o pior caso é testar à toa, nunca deixar código sem teste.
Exit: 0 sempre que decidiu (nos dois sentidos) · 64 uso. Só stdlib, Python >= 3.9.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys

# Lista de permissão: o que não está aqui é código. Em bytes, porque nome de arquivo no git não tem codificação.
PAPEL = re.compile(rb"sdd/(ROADMAP|TESE)\.md"
                   rb"|sdd/(frentes|contas|fatias|decisoes|apontamentos|investigacoes|anexos)/(.+/)?"
                   rb"(?!(?i:DEFINE_))[^/\n]+\.md")   # a bateria mede todo DEFINE_*.md debaixo de sdd/
# Um teste lê: mudar um destes muda o resultado da bateria. A caixa não conta: no macOS e no Windows seria o mesmo arquivo.
LIDO_POR_TESTE = {b"sdd/anexos/F87/gabarito-positivos-s2.md", b"sdd/anexos/F103/gabarito-s2.md"}
COMMIT = re.compile(r"[0-9a-f]{40}")
REGISTRO = re.compile(rb":[0-7]{6} ([0-7]{6}) [0-9a-f]+ [0-9a-f]+ ([A-Z])[0-9]*")


class Duvida(Exception):
    """O motivo para o push rodar tudo."""


def git(args: list[str], limite: float, entrada: bytes = b"", falha: str = "") -> bytes:
    try:
        r = subprocess.run([shutil.which("git") or "git"] + args, capture_output=True, input=entrada, timeout=limite)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Duvida("o git não respondeu (%s)" % type(e).__name__)
    if r.returncode != 0:
        raise Duvida(falha or "git %s saiu %d" % (args[0], r.returncode))
    return r.stdout


def mudancas(antes: str, sha: str, limite: float) -> tuple[int, list[tuple[str, str, bytes]]]:
    """(quantos commits o push traz, [(estado, modo novo, caminho)] de cada um deles)."""
    git(["merge-base", "--is-ancestor", antes, sha], limite,
        falha="o commit anterior não está no clone ou não é ancestral deste (push forçado?)")
    commits = git(["rev-list", "%s..%s" % (antes, sha)], limite)
    # -m: o merge aparece contra cada pai. --no-renames: código renomeado para papel sai como apagado e criado.
    # --ignore-submodules=none: sem ele, um .gitmodules com ignore=all esconderia a troca do submódulo.
    campos = git(["diff-tree", "--stdin", "-r", "-m", "--root", "--no-commit-id", "--no-renames",
                  "--ignore-submodules=none", "--raw", "-z"], limite, commits).split(b"\0")
    if campos.pop() != b"" or len(campos) % 2:
        raise Duvida("resposta ilegível do git diff-tree")
    achadas = []
    for cabeca, caminho in zip(campos[::2], campos[1::2]):
        m = REGISTRO.fullmatch(cabeca)
        if not m:
            raise Duvida("resposta ilegível do git diff-tree")
        achadas.append((m.group(2).decode("ascii"), m.group(1).decode("ascii"), caminho))
    return len(commits.split()), achadas


def papel_neutro(estado: str, modo: str, caminho: bytes) -> bool:
    """Arquivo comum criado ou alterado, da lista. Apagar, trocar por link ou marcar como executável é código."""
    return (estado in ("A", "M") and modo == "100644"
            and PAPEL.fullmatch(caminho) is not None
            and caminho.lower() not in {c.lower() for c in LIDO_POR_TESTE})


def escapado(caminho: bytes) -> str:
    """O nome numa linha só e em ASCII: quebra de linha num nome de arquivo forjaria um comando do Actions no log."""
    return ascii(caminho.decode("utf-8", "backslashreplace")).replace("%", "%25")


def decide(limite: float) -> tuple[bool, str]:
    """(a bateria é pulada?, a frase do aviso)."""
    if os.environ.get("GITHUB_EVENT_NAME") != "push":
        return False, "esta execução não é de push: roda a bateria inteira"
    sha, antes = os.environ.get("GITHUB_SHA", ""), os.environ.get("ANTES", "")
    if not COMMIT.fullmatch(sha):
        raise Duvida("GITHUB_SHA ausente ou inválido")
    if not COMMIT.fullmatch(antes) or not antes.strip("0"):
        raise Duvida("o commit anterior ao push veio ausente, zerado ou inválido")
    commits, achadas = mudancas(antes, sha, limite)
    if not achadas:
        raise Duvida("o push não traz arquivo nenhum")
    for estado, modo, caminho in achadas:
        if not papel_neutro(estado, modo, caminho):
            return False, "o push mexe no que não é papel da fila (%s, estado %s, modo %s): roda a bateria inteira" % (
                escapado(caminho), estado, modo)
    return True, "só papel da fila: %d arquivo(s) em %d commit(s); a bateria não roda, a varredura dos documentos roda" % (
        len({c for _, _, c in achadas}), commits)


def main() -> int:
    p = argparse.ArgumentParser(prog="papel-sem-bateria.py",
                                description="Decide se o push é só papel da fila e dispensa a bateria.")
    p.add_argument("--limite", type=float, default=60, help="segundos por comando do git")
    try:
        a = p.parse_args()
    except SystemExit as e:
        return 64 if e.code else 0
    try:
        pular, frase = decide(a.limite)
    except Duvida as e:
        pular, frase = False, "na dúvida, roda a bateria inteira: %s" % e
    destino = os.environ.get("GITHUB_OUTPUT")
    if destino:
        with open(destino, "a", encoding="utf-8", newline="\n") as f:
            f.write("pular=%s\n" % ("sim" if pular else "nao"))
    print("::notice::" + frase)
    print("RESULTADO: " + ("PULAR" if pular else "RODAR TUDO"))
    print("→ " + ("confira o job da varredura dos documentos." if pular else "esta execução roda todos os testes."))
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, a saída num pipe é cp1252 com \r\n
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
