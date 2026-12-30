#!/usr/bin/env python3
"""gerar-motor-revisao.py — copia scripts/motor_revisao.py para dentro de cada skill de revisão.

Uso:
  gerar-motor-revisao.py [--raiz <raiz do Open>]
      copia os bytes da fonte para .agents/skills/<skill>/scripts/motor_revisao.py de cada skill da lista e regrava,
      na entrada da skill, a única linha MOTOR_SHA256 = "<sha256 da fonte, em 8 grupos de 8 separados por hífen>".
  gerar-motor-revisao.py --conferir [--raiz <raiz do Open>]
      não grava: sai 1 listando cada skill cuja cópia difere da fonte ou cuja linha MOTOR_SHA256 não é o sha da fonte.

A cópia não leva cabeçalho nem marca de origem: é igual à fonte, byte a byte (LM-022). O aviso "não edite a cópia"
está na docstring da própria fonte. Exit: 0 ok · 1 divergência · 64 uso.
"""
import hashlib
import os
import re
import sys

SKILLS = (("sdd-nbc-review", "nbc_review.py"), ("sdd-rtc-review", "rtc_review.py"),
          ("sdd-irpf-review", "irpf_review.py"))
RE_LINHA_SHA = re.compile(r'^MOTOR_SHA256 = "[^"\n]*"$', re.M)


def agrupado(sha):
    """O sha256 em 8 grupos de 8, separados por hífen: nenhum trecho com 11 dígitos seguidos, que o publish-gate barra
    (LM-012). A entrada tira os hífens antes de comparar."""
    return "-".join(sha[i:i + 8] for i in range(0, len(sha), 8))


def ler_bytes(caminho):
    try:
        with open(caminho, "rb") as f:
            return f.read()
    except OSError:
        return None


def copia(raiz, skill):
    return os.path.join(raiz, ".agents", "skills", skill, "scripts", "motor_revisao.py")


def entrada(raiz, skill, script):
    return os.path.join(raiz, ".agents", "skills", skill, "scripts", script)


def sha_na_entrada(raiz, skill, script):
    texto = ler_bytes(entrada(raiz, skill, script))
    if texto is None:
        return None
    achadas = RE_LINHA_SHA.findall(texto.decode("utf-8"))
    if len(achadas) != 1:
        return None
    return achadas[0].split('"')[1].replace("-", "")


def divergentes(raiz, fonte, sha):
    return [s for s, e in SKILLS if ler_bytes(copia(raiz, s)) != fonte or sha_na_entrada(raiz, s, e) != sha]


def main(argv):
    args = list(argv)
    conferir = "--conferir" in args
    if conferir:
        args.remove("--conferir")
    raiz = "."
    if "--raiz" in args:
        i = args.index("--raiz")
        if i + 1 >= len(args):
            print("uso: gerar-motor-revisao.py [--conferir] [--raiz <raiz>]", file=sys.stderr)
            return 64
        raiz = args[i + 1]
        del args[i:i + 2]
    if args:
        print("uso: gerar-motor-revisao.py [--conferir] [--raiz <raiz>]", file=sys.stderr)
        return 64
    fonte = ler_bytes(os.path.join(raiz, "scripts", "motor_revisao.py"))
    if fonte is None:
        print("RESULTADO: FONTE AUSENTE (scripts/motor_revisao.py)")
        return 64
    sha = hashlib.sha256(fonte).hexdigest()
    if conferir:
        ruins = divergentes(raiz, fonte, sha)
        for s in ruins:
            print(f"  → {s}: a cópia do motor ou a linha MOTOR_SHA256 da entrada difere da fonte; rode o gerador")
        print("RESULTADO: " + (f"MOTOR DIVERGENTE — {len(ruins)} skill(s)" if ruins else
                               f"MOTOR IGUAL — {len(SKILLS)} skills"))
        return 1 if ruins else 0
    for s, e in SKILLS:
        cam_entrada = entrada(raiz, s, e)
        texto = ler_bytes(cam_entrada)
        if texto is None:
            print(f"RESULTADO: ENTRADA AUSENTE ({s}/scripts/{e})")
            return 64
        texto = texto.decode("utf-8")
        if len(RE_LINHA_SHA.findall(texto)) != 1:
            print(f"RESULTADO: ENTRADA SEM A LINHA MOTOR_SHA256 ({s}/scripts/{e})")
            return 64
        novo = RE_LINHA_SHA.sub(f'MOTOR_SHA256 = "{agrupado(sha)}"', texto)
        if novo != texto:
            with open(cam_entrada, "w", encoding="utf-8", newline="") as f:
                f.write(novo)
        if ler_bytes(copia(raiz, s)) != fonte:
            with open(copia(raiz, s), "wb") as f:
                f.write(fonte)
        print(f"  → {s}: motor copiado e MOTOR_SHA256 gravado")
    print(f"RESULTADO: MOTOR GERADO — {len(SKILLS)} skills")
    return 0


if __name__ == "__main__":
    # F16W2: no Windows, o stdout num pipe é cp1252 e o print troca \n por \r\n. Saída em UTF-8 e \n, sempre.
    for _canal in (sys.stdout, sys.stderr):
        try:
            _canal.reconfigure(encoding="utf-8", errors="replace", newline="\n")
        except (AttributeError, ValueError):
            pass
    sys.exit(main(sys.argv[1:]))
