#!/usr/bin/env bash
# assinatura-frase.sh — a frase da assinatura para o começo de cada fase (F55, 2ª etapa).
#
#   bash sdd/bin/assinatura-frase.sh [--inicio | --curto] [--raiz <pasta do projeto>]
#
# Lê o registro sdd/open-instalado.txt (gravado pelo sdd-open.sh) e imprime uma linha, que a skill repete como está:
#   🔏 conferida  — com --inicio (o começo da frente: o brainstorm, ou o define sem brainstorm), com o comando verificar;
#                   com --curto (F66, a abertura de toda skill), a forma curta, sem o comando; sem nenhum dos dois, nada
#   ⚠️ não conferida (sem a linha "assinatura: conferida", ou sem registro) — sempre
#   ℹ️ não se aplica — sem registro, no código-fonte do próprio SDD Open (F74; a regra é de lib/codigo-fonte.sh)
# Só repete valores no formato (versão vX.Y.Z, lugar de uma lista fixa, data AAAA-MM-DD): o agente nunca lê texto livre
# vindo do registro. Nunca escreve, nunca usa a rede, nunca pergunta e sempre sai 0. A frase é um lembrete; quem
# confere é o comando verificar do sdd-open.sh.
#
# ⚠️ bash 3.2 (Mac) e Git Bash: sed sem -E com alternância, sem date do GNU.

set -u

RAIZ="."; INICIO=""; CURTO=""
while [ $# -gt 0 ]; do
  case "${1}" in
    --inicio) INICIO=1; shift ;;
    --curto) CURTO=1; shift ;;
    --raiz) RAIZ="${2:-.}"; shift 2 2>/dev/null || shift ;;
    -h|--help) sed -n '2,14p' "${0}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) shift ;;
  esac
done

reg="${RAIZ}/sdd/open-instalado.txt"
conteudo=""
if [ -f "${reg}" ]; then conteudo="$(tr -d '\r' < "${reg}" 2>/dev/null)" || conteudo=""; fi

linha() { printf '%s\n' "${conteudo}" | grep -m1 "^${1}" 2>/dev/null; }

v="$(linha 'versao:' | sed -n 's/^versao: \(v[0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)$/\1/p')"
conferida=""
if [ "$(linha 'assinatura:')" = "assinatura: conferida" ]; then conferida=1; fi
lugar=""; data=""
g="$(linha 'gravado:')"
case "${g}" in
  "gravado: instalação "*|"gravado: atualização "*|"gravado: verificação "*)
    d="${g##* }"
    case "${d}" in
      [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9])
        lugar="${g#gravado: }"; lugar="${lugar%% *}"
        if [ "${g}" = "gravado: ${lugar} ${d}" ]; then lugar="na ${lugar}"; data="${d:8:2}/${d:5:2}/${d:0:4}"; else lugar=""; fi ;;
    esac ;;
esac

if [ -f "${HOME:-/nao-existe}/sdd-open/bin/sdd-open.sh" ]; then
  cmd='bash ~/sdd-open/bin/sdd-open.sh verificar'
else
  cmd='bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh verificar'
fi

if [ -n "${conferida}" ] && [ -n "${v}" ]; then
  if [ -z "${INICIO}" ] && [ -n "${CURTO}" ]; then
    if [ -n "${lugar}" ]; then
      printf '🔏 SDD Open %s · Assinatura RDD conferida %s em %s\n' "${v}" "${lugar}" "${data}"
    else
      printf '🔏 SDD Open %s · Assinatura RDD conferida\n' "${v}"
    fi
    exit 0
  fi
  [ -n "${INICIO}" ] || exit 0
  if [ -n "${lugar}" ]; then
    printf '🔏 Assinatura RDD conferida %s (%s, %s). Para verificar a integridade agora: %s\n' "${lugar}" "${v}" "${data}" "${cmd}"
  else
    printf '🔏 Assinatura RDD conferida (%s). Para verificar a integridade agora: %s\n' "${v}" "${cmd}"
  fi
elif [ -n "${lugar}" ] && [ -n "${v}" ]; then
  printf '⚠️ Assinatura RDD não conferida %s (%s, %s). Para conferir agora: %s\n' "${lugar}" "${v}" "${data}" "${cmd}"
else
  # F74: sem registro, pode ser o código-fonte do SDD Open. Sem a biblioteca (projeto de antes dela), vale o aviso.
  lib="$(cd "$(dirname "${0}")" 2>/dev/null && pwd)/lib/codigo-fonte.sh"
  if [ ! -e "${reg}" ] && [ -f "${lib}" ] && . "${lib}" && eh_codigo_fonte "${RAIZ}"; then
    printf '%s\n' "ℹ️ Código-fonte do SDD Open: a assinatura RDD não se aplica aqui, só no projeto que instala o pacote."
    exit 0
  fi
  printf '⚠️ Assinatura RDD não conferida neste projeto. Para conferir agora: %s\n' "${cmd}"
fi
exit 0
