#!/usr/bin/env bash
# investigacao-lint.sh — lint e validade do documento da investigação da frente (sdd/features/INVESTIGACAO_{F}.md).
# O núcleo mora na skill (.agents/skills/sdd-investigar/scripts/investigacao_lint.py), para o mesmo código valer no
# starter, que não tem sdd/bin; este invólucro só acha o Python e o script e repassa os argumentos e o exit.
#
# USO-INICIO
#   investigacao-lint.sh <INVESTIGACAO_F.md>                                    lint
#   investigacao-lint.sh --validade [--ref HEAD] [--hoje AAAA-MM-DD] <arquivo>   o que venceu
#       0 ok / válido · 1 vencido (só --validade) · 2 reprovado, commit ou caminho desconhecido · 64 uso, sem Python
#       ou sem o script da skill
#   Linhas: FALHA <classe>: … · AVISO <classe>: … · VENCIDA I-nn (…) · RESULTADO: · →
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib.

set -u
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if ! sdd_python_pronto; then
  echo "🛑 investigacao-lint: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo.\n' >&2
  exit 64
fi

raiz="$(cd "${_sdd_bin}/../.." && pwd)"
script=""
for c in "${raiz}/.agents/skills/sdd-investigar/scripts/investigacao_lint.py" \
         "${raiz}/.claude/skills/sdd-investigar/scripts/investigacao_lint.py"; do
  if [ -f "${c}" ]; then script="${c}"; break; fi
done
if [ -z "${script}" ]; then
  echo "🛑 investigacao-lint: não achei a skill sdd-investigar (.agents/skills ou .claude/skills)." >&2
  printf 'RESULTADO: ERRO DE USO\n→ rode o init do sdd-open de novo: ele completa as skills que faltam.\n' >&2
  exit 64
fi
exec python3 -B "${script}" "$@"
