#!/usr/bin/env python3
"""bateria-da-main.py — a execução da main do release.yml testa e publica, ou deixa isso para a execução da tag?

Quem publica envia a main e a tag vX.Y.Z no mesmo push, e cada uma dispara o release.yml: sem esta conta, a bateria
inteira roda duas vezes sobre o mesmo código. A main só para quando a execução da maior tag vX.Y.Z do commit EXISTE e
está na fila, rodando ou terminou em verde. A tag sozinha não basta: o GitHub não dispara nada quando mais de três tags
sobem juntas, nem para a tag criada pelo próprio job `release` (GITHUB_TOKEN), e a versão ficaria sem Release.

USO-INICIO
  bateria-da-main.py [--espera 60] [--intervalo 10] [--limite 15]     (segundos: total, entre consultas, por consulta)
USO-FIM
Lê GITHUB_REF_TYPE e GITHUB_SHA; grava pular=sim ou pular=nao em GITHUB_OUTPUT. Na dúvida, pular=nao: o pior caso é
testar duas vezes, nunca ficar sem Release.
Exit: 0 sempre que decidiu (nos dois sentidos) · 64 uso. Só stdlib, Python >= 3.9.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

VERSAO = re.compile(r"v([0-9]+)\.([0-9]+)\.([0-9]+)")
VIVA = {"queued", "in_progress", "pending", "requested", "waiting"}
ENDERECO = re.compile(r"https://\S+")
CAMPOS = "headSha,headBranch,event,status,conclusion,url"


class Duvida(Exception):
    """O motivo para a main rodar tudo."""


def roda(cmd: list[str], limite: float) -> str:
    try:
        r = subprocess.run([shutil.which(cmd[0]) or cmd[0]] + cmd[1:], capture_output=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=limite)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Duvida("%s não respondeu (%s)" % (cmd[0], type(e).__name__))
    if r.returncode != 0:
        raise Duvida("%s saiu %d" % (cmd[0], r.returncode))
    return r.stdout


def maior_tag(sha: str, limite: float) -> str:
    """A maior vX.Y.Z do commit, a mesma que o next-version.sh publicaria; "" sem nenhuma."""
    achadas = [m for m in map(VERSAO.fullmatch, roda(["git", "tag", "--points-at", sha], limite).split()) if m]
    return max(achadas, key=lambda m: tuple(map(int, m.groups()))).group(0) if achadas else ""


def execucao_da_tag(tag: str, sha: str, limite: float) -> str:
    """O endereço da execução da tag que testa e publica este commit. Sem uma que sirva, Duvida."""
    saida = roda(["gh", "run", "list", "--workflow", "release.yml", "--branch", tag, "--event", "push", "--commit", sha,
                  "--limit", "20", "--json", CAMPOS], limite)
    try:
        lidas = json.loads(saida)
    except ValueError:
        raise Duvida("resposta ilegível do gh")
    if not isinstance(lidas, list):
        raise Duvida("resposta ilegível do gh")
    # o filtro do gh é conferido aqui: execução de outro commit, tag ou evento não publica esta versão
    dela = [r for r in lidas if isinstance(r, dict)
            and (r.get("headSha"), r.get("headBranch"), r.get("event")) == (sha, tag, "push")]
    for r in dela:
        viva = r.get("status") in VIVA or (r.get("status"), r.get("conclusion")) == ("completed", "success")
        url = str(r.get("url"))
        if viva and ENDERECO.fullmatch(url):
            return url
    motivo = "não está na fila, rodando nem verde, ou veio sem endereço" if dela else "não apareceu"
    raise Duvida("a execução da tag %s %s" % (tag, motivo))


def decide(a: argparse.Namespace) -> tuple[bool, str]:
    """(a main para?, a frase do aviso)."""
    if os.environ.get("GITHUB_REF_TYPE") != "branch":
        return False, "execução de tag: testa e publica"
    sha = os.environ.get("GITHUB_SHA", "")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise Duvida("GITHUB_SHA ausente ou inválido")
    tag = maior_tag(sha, a.limite)
    if not tag:
        return False, "commit sem tag vX.Y.Z: a main testa e publica o próximo patch"
    fim = time.monotonic() + a.espera
    limite = a.limite
    while True:
        try:
            url = execucao_da_tag(tag, sha, limite)
            return True, "a execução da tag %s testa e publica este commit; acompanhe por ela: %s" % (tag, url)
        except Duvida:
            if time.monotonic() + a.intervalo >= fim:
                raise
        time.sleep(a.intervalo)
        limite = min(a.limite, max(1.0, fim - time.monotonic()))


def saida_utf8() -> None:
    """No Windows, a saída padrão é cp1252 com CRLF."""
    for canal in (sys.stdout, sys.stderr):
        try:
            canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):   # trocada por quem chamou (um teste, por exemplo)
            continue


def main() -> int:
    saida_utf8()
    p = argparse.ArgumentParser(prog="bateria-da-main.py", description="Decide se a execução da main testa ou deixa para a da tag.")
    p.add_argument("--espera", type=float, default=60, help="segundos, no total, à espera da execução da tag")
    p.add_argument("--intervalo", type=float, default=10, help="segundos entre duas consultas")
    p.add_argument("--limite", type=float, default=15, help="segundos por consulta")
    try:
        a = p.parse_args()
    except SystemExit as e:
        return 64 if e.code else 0
    try:
        pular, frase = decide(a)
    except Duvida as e:
        pular, frase = False, "na dúvida, a main roda tudo: %s" % e
    destino = os.environ.get("GITHUB_OUTPUT")
    if destino:
        with open(destino, "a", encoding="utf-8", newline="\n") as f:
            f.write("pular=%s\n" % ("sim" if pular else "nao"))
    print("::notice::" + frase)
    print("RESULTADO: " + ("PULAR" if pular else "RODAR TUDO"))
    print("→ " + ("siga a execução da tag; a main verde não prova a Release." if pular else "esta execução testa e publica."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
