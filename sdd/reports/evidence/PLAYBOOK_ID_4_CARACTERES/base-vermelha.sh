#!/bin/bash
# O teste de agora contra o código de antes: cópia de 580027f (git archive, sem .git) + o teste e as fixtures da frente.
# O gate-baseline.sh não serve nesta frente: ele sempre leva o sdd/bin do build para a cópia, e o código daqui é o sdd/bin.
cd "$(git rev-parse --show-toplevel)" || exit 64
W=$(mktemp -d "${TMPDIR:-/tmp}/f50-base.XXXXXX")
git archive 580027f | tar -x -C "$W"
tar -cf - tests/test_playbook_id_4_caracteres.py sdd/fixtures/playbook/regressao | tar -x -C "$W"
cd "$W/tests" && python3 -B -m unittest -v test_playbook_id_4_caracteres > "$W/saida.txt" 2>&1
rc=$?
grep -E '\.\.\. (ok|FAIL|ERROR)$|^Ran |^(OK|FAILED)' "$W/saida.txt"
rm -rf "$W"
exit "$rc"   # o exit do unittest (1 = a base está vermelha), não o do grep
