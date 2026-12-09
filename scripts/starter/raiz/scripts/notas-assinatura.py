#!/usr/bin/env python3
"""Escreve, no stdout, a versão curta do texto "Conferir esta versão" para as notas de uma Release (F51).

Uso (nos workflows de release, depois do atestado e antes de criar a Release):
  python3 notas-assinatura.py --repo <dono/repo> --readme <url da seção do README> [--tar] dist/SHA256SUMS.txt

Uma linha de comando por arquivo listado no SHA256SUMS.txt, na mesma ordem. O texto é o aprovado na UX review da F51
(sdd/reviews/UX_REVIEW_ASSINATURA_SKILLS.md, no sdd-open): mudar a redação aqui é mudar a revisão.
--tar troca o falso alarme do navegador (o .tar.gz não é descompactado pelo navegador; vira pasta quando o aluno extrai).
Exit: 0 escrito · 1 SHA256SUMS.txt vazio ou com linha que não é "<sha256>  <arquivo>" · 64 uso.
Só biblioteca padrão. Mora em scripts/starter/raiz/scripts/ do sdd-open, que o gerar-starter.py copia para o Starter.
"""
from __future__ import annotations

import argparse
import re
import sys

LINHA = re.compile(r"^[0-9a-f]{64} [ *](\S.*)$")


def arquivos(caminho: str) -> list[str]:
    nomes = []
    with open(caminho, encoding="utf-8") as f:
        for n, l in enumerate(f, 1):
            l = l.rstrip("\r\n")
            if not l.strip():
                continue
            m = LINHA.match(l)
            if not m:
                raise ValueError("linha %d do %s não é '<sha256>  <arquivo>': %r" % (n, caminho, l[:80]))
            nomes.append(m.group(1))
    if not nomes:
        raise ValueError("%s não lista nenhum arquivo" % caminho)
    return nomes


def notas(nomes: list[str], repo: str, readme: str, tar: bool) -> str:
    cmds = "\n".join("gh attestation verify %s --repo %s --bundle atestado.sigstore.json" % (n, repo) for n in nomes)
    if tar:
        pasta = "virou uma pasta (confira o `.tar.gz`, não a pasta)"
        source = "\"Source code\" (não é assinado: baixe o `.tar.gz` com o nome da versão)"
    else:
        pasta = "virou uma pasta (o navegador descompactou: baixe com o botão direito → \"Baixar arquivo vinculado\")"
        source = "\"Source code\" (não é assinado: baixe o arquivo com o nome da skill)"
    return (
        "### 🔏 Conferir esta versão\n\n"
        "Baixe também o `atestado.sigstore.json` (abaixo) para a mesma pasta. Com o `gh` instalado, no terminal, "
        "nessa pasta, um comando por arquivo:\n\n"
        "```\n%s\n```\n\n"
        "Resposta esperada: `✓ Verification succeeded!`. Qualquer outra: não use o arquivo.\n\n"
        "Falsos alarmes: %s · zip recompactado (confira o original baixado daqui) · %s.\n\n"
        "O que é a assinatura, por que importa e como instalar o `gh`: %s\n"
    ) % (cmds, pasta, source, readme)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--readme", required=True)
    ap.add_argument("--tar", action="store_true")
    ap.add_argument("sums")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 64 if e.code else 0
    try:
        nomes = arquivos(a.sums)
    except (OSError, ValueError) as e:
        print("🛑 notas-assinatura: %s" % e, file=sys.stderr)
        return 1
    sys.stdout.write(notas(nomes, a.repo, a.readme, a.tar))
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n: o 🔏 e o ✓ quebrariam o script.
    # Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
