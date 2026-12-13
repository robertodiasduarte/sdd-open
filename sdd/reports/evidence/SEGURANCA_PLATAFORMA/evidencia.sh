#!/usr/bin/env bash
# Grava a evidência por AT da F63: "antes" numa cópia de 0bf7fe5 (o DESIGN, sem código) só com a ponte final
# (as provas em Node e as fixtures também são produto do Build);
# "depois" numa cópia do commit da frente. Uso: evidencia.sh <ref da frente>   (rode da raiz do repositório)
set -u
E="$(cd "$(dirname "$0")" && pwd)"; REF="${1:-HEAD}"; T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
mkdir "$T/antes" "$T/depois"
git archive 0bf7fe5 | tar -x -C "$T/antes"
git archive "$REF" | tar -x -C "$T/depois"
cp "$T/depois/tests/test_f63_seguranca_plataforma.py" "$T/antes/tests/"
roda() { # <pasta> <log> <comando>
  ( cd "$T/$1" && { printf '$ %s\n' "$3"; bash -c "$3" 2>&1; printf '[exit=%s]\n' "$?"; } ) | sed "s#$T/$1/##g; s#$T/$1##g" > "$E/$2"
  echo "$2 $(tail -1 "$E/$2")"; }
for n in 001 002 003 004 005 006 007 008 009 010; do
  c="python3 -B -m unittest discover -s tests -p test_f63_seguranca_plataforma.py -k AT$n"
  roda antes "AT-$n.antes.log" "$c"; roda depois "AT-$n.log" "$c"
done
