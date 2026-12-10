#!/usr/bin/env bash
# Grava a evidência de cada AT, rodando a classe dele numa cópia do pacote (git archive).
#   evidencia.sh antes    código de 0e52a34 (antes da frente) com o teste final → AT-nnn.antes.log
#   evidencia.sh depois   código de HEAD → AT-nnn.log
set -u
R="$(git rev-parse --show-toplevel)"; E="$R/sdd/reports/evidence/ASSINATURA_INSTALACAO"
C="$(mktemp -d)"; trap 'rm -rf "$C"' EXIT
case "${1:-}" in
  antes) git -C "$R" archive 0e52a34 | tar -x -C "$C"; suf=.antes.log
         for f in test_f55_assinatura_instalacao.py apoio.py; do git -C "$R" show "HEAD:tests/$f" > "$C/tests/$f"; done ;;
  depois) git -C "$R" archive HEAD | tar -x -C "$C"; suf=.log ;;
  *) echo "uso: evidencia.sh antes|depois" >&2; exit 64 ;;
esac
cd "$C" || exit 1
for n in 001 002 003 004 005 006 007 008 009 010 011; do
  cmd="python3 -B -m unittest discover -s tests -p test_f55_assinatura_instalacao.py -k AT$n"
  { echo "\$ $cmd"; $cmd 2>&1 | sed -e "s#$HOME#~#g" -e 's#/private/var/folders/[^ ]*/T/#<tmp>/#g' | cut -c1-300 | tail -40; echo "[exit=${PIPESTATUS[0]}]"; } > "$E/AT-$n$suf"
  echo "AT-$n $(tail -1 "$E/AT-$n$suf")"
done
