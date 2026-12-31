#!/usr/bin/env bash
# Verify Gate da s3 da F107: os 9 critérios, os módulos de custo que já existem e o do gerador do Starter.
# Uma classe de teste por processo, 6 ao mesmo tempo. A classe AT005SemRegressao do test_f41_custo_da_frente só chama, em
# sequência, os três módulos da F23: aqui eles rodam direto, classe por classe, e nenhum teste fica de fora.
# Uso, da raiz do SDD Open: bash sdd/reports/evidence/KB_ACERTOS_s3/gate.sh   ·   0 verde · 1 reprovou
set -u
cd "$(dirname "$0")/../../../.." || exit 1
RAIZ="$PWD"; T="$(mktemp -d)" || exit 1
trap 'rm -rf "$T"' EXIT
export RAIZ T
( cd tests && python3 -B - <<'PY'
import unittest
MODULOS = ("test_f41_custo_da_frente", "test_f23_custo", "test_f23b2_papeis", "test_f23b3_revisao", "test_gerar_starter")
def folhas(s):
    for t in s:
        if isinstance(t, unittest.TestSuite):
            yield from folhas(t)
        else:
            yield t
for m in MODULOS:
    nomes = {"%s.%s" % (type(t).__module__, type(t).__qualname__) for t in folhas(unittest.defaultTestLoader.loadTestsFromName(m))}
    if not nomes or any("_FailedTest" in n for n in nomes):
        raise SystemExit("módulo sem teste ou que não carrega: " + m)
    print("\n".join(sorted(nomes - {"test_f41_custo_da_frente.AT005SemRegressao"})))
PY
) >"$T/unidades" || { echo "RESULTADO: REPROVOU"; exit 1; }
{ for n in 007 006 008 001 002 003 004 005 009; do echo "AT$n"; done; cat "$T/unidades"; } | xargs -n 1 -P 6 sh -c '
  case "$0" in
    AT*) python3 -B "$RAIZ/sdd/reports/evidence/KB_ACERTOS_s3/conferir.py" "$0" >"$T/$0.log" 2>&1 ;;
    *) cd "$RAIZ/tests" && python3 -B -m unittest "$0" >"$T/$0.log" 2>&1 ;;
  esac && touch "$T/$0.ok"; exit 0'
grep -h "^AT-" "$T"/AT0*.log | sort
total=0; ruins=0
for u in $(cat "$T/unidades") AT001 AT002 AT003 AT004 AT005 AT006 AT007 AT008 AT009; do
  total=$((total + 1))
  [ -f "$T/$u.ok" ] || { ruins=$((ruins + 1)); echo "── $u"; tail -n 40 "$T/$u.log"; }
done
echo "$total partes, $ruins com falha · $(cat "$T"/test_*.log | sed -n 's/^Ran \([0-9]*\) test.*/\1/p' | awk '{s+=$1} END {print s+0}') testes que já existiam"
if [ "$ruins" = 0 ]; then echo "RESULTADO: VERDE"; else echo "RESULTADO: REPROVOU"; exit 1; fi
