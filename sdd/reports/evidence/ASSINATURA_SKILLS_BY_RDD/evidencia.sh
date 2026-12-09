#!/usr/bin/env bash
# Grava a evidência por AT: base-vermelha numa cópia de b774eeb com o teste final; depois, numa cópia do HEAD da frente.
# Uso: evidencia.sh <clone do skills-by-rdd> <ref da frente>
set -u
E="$(cd "$(dirname "$0")" && pwd)"; R="$1"; REF="$2"; T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
mkdir "$T/antes" "$T/depois"
git -C "$R" archive b774eeb | tar -x -C "$T/antes"
git -C "$R" archive "$REF" | tar -x -C "$T/depois"
mkdir -p "$T/antes/tests"; cp "$T/depois/tests/test_assinatura.py" "$T/antes/tests/"
roda() { # <pasta> <log> <comando>
  ( cd "$T/$1" && { printf '$ %s\n' "$3"; bash -c "$3" 2>&1; printf '[exit=%s]\n' "$?"; } ) | sed "s#$T/$1/##g; s#$T/$1##g" > "$E/$2"
  echo "$2 $(tail -1 "$E/$2")"; }
for p in "001 AT001_AtestadoAntesDaRelease" "002 AT002_FalhaNoAtestadoNaoPublica" "003 AT003_Notas" "004 AT004_TextoDoAluno"; do
  set -- $p; c="python3 -B -m unittest discover -s tests -k $2"
  roda antes "AT-$1.antes.log" "$c"; roda depois "AT-$1.log" "$c"
done
c='bash scripts/publish-check.sh && python3 -B scripts/heranca-check.py && bash scripts/package.sh'
roda antes AT-005.antes.log "$c"; roda depois AT-005.log "$c"
