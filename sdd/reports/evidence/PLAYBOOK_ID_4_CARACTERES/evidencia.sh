#!/bin/bash
# uso: SUF=antes bash evidencia.sh (grava AT-nnn.antes.log) · sem SUF grava AT-nnn.log
cd "$(git rev-parse --show-toplevel)" || exit 64
E=sdd/reports/evidence/PLAYBOOK_ID_4_CARACTERES
for par in "001 AT001DepoisDo999" "002 AT002Fronteiras" "003 AT003LintMistura" "004 AT004CuradorAceitaONovo" "005 AT005IdInvalido" "006 AT006LintsDeDocumento" "007 AT007Esgotado" "008 AT008SemRegressao"; do
  set -- $par
  cmd="python3 -B -m unittest test_playbook_id_4_caracteres.$2"
  log="$E/AT-$1${SUF:+.$SUF}.log"
  { echo "\$ (cd tests && $cmd)"; (cd tests && $cmd) 2>&1; rc=$?; echo "[exit=$rc]"; } > "$log" 2>&1
  tail -1 "$log" | sed "s/^/AT-$1 /"
done
