#!/usr/bin/env bash
# seguranca-motor.sh — a nota de segurança do app (0 a 10), medida no próprio projeto, sem chamar nenhum serviço.
#
# Camada 1: o histórico inteiro do git (gitleaks), as dependências com falha conhecida (osv-scanner) e o código que vai
# ao navegador. Camada 2: o banco montado a partir de supabase/migrations num Postgres temporário, lido pelo catálogo.
# A nota sai de uma régua em código; o que não foi testado baixa o teto e nunca vira "sem problema".
#
# USO-INICIO
#   seguranca-motor.sh [--contexto local|actions-oidc] [--saida DIR] [--raiz DIR]
#       --contexto  local (padrão): rodada de estudo; as exceções do repositório (.gitleaksignore, allowlist,
#                   osv-scanner.toml, gitleaks:allow) valem e o relatório avisa quantas a rodada oficial vai ignorar.
#                   actions-oidc: rodada oficial; só a configuração do motor vale e as exceções são contadas no resumo.
#       --saida     pasta dos arquivos (padrão: sdd/reports/seguranca da raiz): RELATORIO.md (o anterior fica em
#                   RELATORIO.anterior.md), resumo.json (contrato rdd.seguranca.resumo/1) e evidencia-camada-N.json.
#       --raiz      pasta do projeto (padrão: o repositório git da pasta atual).
#       --ajuda     este texto.
#   0 SEM ACHADO GRAVE · 1 ACHADOS GRAVES (crítico ou alto) · 3 INCONCLUSIVO (nenhuma camada testada) · 64 ERRO DE USO
#   Precisa de git e Python 3.9; gitleaks, osv-scanner e Postgres (initdb e pg_ctl) quando houver: o que faltar vira
#   camada "não testada" ou "parcial", com o comando que resolve.
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · núcleo em Python 3.9 stdlib (seguranca-motor.py, ao lado deste arquivo).

set -u
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi

case "${1:-}" in
  --ajuda|-h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if ! sdd_python_pronto; then
  echo "🛑 seguranca-motor: python3 não encontrado no PATH." >&2
  printf 'RESULTADO: ERRO DE USO\n→ instale o Python 3 (3.9 ou mais novo) e rode de novo; nada foi conferido.\n' >&2
  exit 64
fi

# -I: nem a pasta atual nem PYTHON* entram no caminho de módulos; um json.py plantado no projeto auditado não roda
exec python3 -I -B "${_sdd_bin}/seguranca-motor.py" "$@"
