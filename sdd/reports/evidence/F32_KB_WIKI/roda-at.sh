#!/usr/bin/env bash
# uso: roda-at.sh <AT-nnn> <saida.log> <Classe> [Classe…] — 1ª linha $ comando, saída, contagem, [exit=]
at="$1"; out="$2"; shift 2
alvos=""; for c in "$@"; do alvos="$alvos test_f32_kb_wiki.$c"; done
cmd="cd tests && /usr/bin/python3 -B -m unittest -v$alvos"
{
  echo "\$ $cmd"
  saida="$(cd tests && /usr/bin/python3 -B -m unittest -v $alvos 2>&1)"; rc=$?
  printf '%s\n' "$saida"
  n=$(printf '%s\n' "$saida" | grep -oE '^Ran [0-9]+' | grep -oE '[0-9]+'); n=${n:-0}
  f=$(printf '%s\n' "$saida" | grep -oE '(failures|errors)=[0-9]+' | grep -oE '[0-9]+' | paste -sd+ - | bc); f=${f:-0}
  echo "$at (PASS $((n - f)) · FAIL $f)"
  echo "[exit=$rc]"
} > "$out"
tail -2 "$out"
