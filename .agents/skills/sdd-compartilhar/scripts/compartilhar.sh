#!/usr/bin/env bash
# compartilhar.sh — publica na biblioteca do grupo uma base de conhecimento, um estudo de engenharia reversa ou uma
# especificação, a partir de uma cópia limpa. As regras estão em compartilhar.py, ao lado; este arquivo só acha o Python.
#
# USO-INICIO
#   compartilhar.sh preparar --tipo kb_sdd|engenharia_reversa|especificacao --origem CAMINHO [--origem CAMINHO…]
#   compartilhar.sh trocar ID --de TEXTO --por TEXTO      troca na cópia (nome de cliente, valor), palavra inteira
#   compartilhar.sh cortes ID                             a lista inteira do que foi tirado e dos avisos
#   compartilhar.sh resumo ID --titulo T --categoria C [--descricao D]     o cartão de confirmação e o selo
#   compartilhar.sh autorizar ID --selo S [--agente NOME]  o link e o código para a pessoa abrir no navegador
#       --conferi    só depois de um "não sei se publicou", quando a pessoa olhou a biblioteca e o item não está lá
#   compartilhar.sh enviar ID --selo S [--espera SEG]      espera a autorização e publica (espera: 0 a 540, padrão 90)
#   compartilhar.sh descartar ID                          apaga a cópia
#   compartilhar.sh contrato [--comparar ARQUIVO]         a versão do contrato, ou o que muda em outra cópia dele
#       0 feito · 1 recusado, nada foi publicado · 3 indisponível, ou não se sabe se publicou · 5 sem biblioteca
#       configurada · 10 aguardando a autorização (rode enviar de novo) · 64 erro de uso
# USO-FIM
#
# ⚠️ bash 3.2 (o /bin/bash do macOS) · Python 3.9 stdlib.

set -u
_sdd_0="${0//\\//}"   # caminho do Windows (C:\…\x.sh) vira C:/…/x.sh
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_aqui=.; else _sdd_aqui="${_sdd_0%/*}"; fi
# a skill mora em <projeto>/.agents/skills/… (ou na cópia do agente, .claude/skills/…): o pacote está 4 pastas acima
_sdd_bin="${_sdd_aqui}/../../../../sdd/bin"

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

if [ ! -f "${_sdd_bin}/lib/python.sh" ]; then
  echo "🛑 compartilhar: não achei o SDD Open neste projeto (falta sdd/bin/lib/python.sh)." >&2
  printf 'RESULTADO: PAROU\n→ rode o init do sdd-open neste projeto e tente de novo; nada foi lido nem enviado.\n' >&2
  exit 64
fi
. "${_sdd_bin}/lib/python.sh"
sdd_python_exigir
SDD_COMPARTILHAR_BASH="${BASH:-bash}"; export SDD_COMPARTILHAR_BASH
exec python3 -B "${_sdd_aqui}/compartilhar.py" "$@"
