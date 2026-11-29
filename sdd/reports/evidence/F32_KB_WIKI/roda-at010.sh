#!/usr/bin/env bash
# AT-010: suíte inteira numa cópia de git archive HEAD, publish-gate em modo CI e check-versions — 1ª linha $ comando
out="$1"
cmd='T=$(mktemp -d) && git archive HEAD | tar -x -C $T && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $T && /usr/bin/python3 scripts/check-versions.py --base origin/main && cd $T && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p "test_*.py"'
{ echo "\$ $cmd"; bash -c "$cmd" 2>&1; rc=$?; echo "[exit=$rc]"; } > "$out"
tail -4 "$out"
