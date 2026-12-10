#!/bin/bash
# A conferência desta frente com o gh e a Release de verdade. Uso: desempenho.sh <clone do sdd-open na v2.46.1>
R="$(git rev-parse --show-toplevel)"; PKG="$(cd "$1" && pwd -P)"
. "$R/bin/lib/versao.sh"; . "$R/bin/lib/assinatura.sh"
versao_do_pacote "$PKG"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
echo "pacote: $VERSAO_PKG · arquivos comparados: $(conferiveis "$PKG" | grep -c .)"
time { assinatura_conferir "$VERSAO_PKG" "$T" init; echo "código $? · registro: $ASSINATURA_LINHA"; }
echo "$ASSINATURA_MSG"
echo "# com 1 arquivo alterado fora da lista da F51 (AGENTS.md.tmpl)"
echo plantado >> "$PKG/AGENTS.md.tmpl"
assinatura_conferir "$VERSAO_PKG" "$T" init; echo "código $?"; echo "$ASSINATURA_MSG" | sed "s#$PKG#<pasta>#"
git -C "$PKG" checkout -q -- AGENTS.md.tmpl
