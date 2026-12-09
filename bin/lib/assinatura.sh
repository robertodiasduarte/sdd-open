#!/usr/bin/env bash
# assinatura.sh — a conferência do atestado de origem do pacote, chamada pelo upgrade (F51, DESIGN Decision 4).
# Carregado pelo sdd-open.sh. Não escreve no projeto: baixa para dentro da pasta temporária do upgrade e só lê.
#
# O atestado (Sigstore, criado pelo workflow de release do sdd-open antes da Release) cobre o .tar.gz; o upgrade roda
# de uma pasta (clone ou pacote extraído). Por isso: baixa o .tar.gz e o atestado da Release da versão do pacote,
# confere com o gh (sem login, por --bundle), e só então extrai e compara a impressão de cada instalável com a da pasta.
#
# assinatura_conferir VK TMP  (TMP/novo já tem as impressões da pasta: instalaveis | impressoes)
#   0  conferida, ou não conferida (sem gh, gh antigo, sem rede, versão sem Release): ASSINATURA_LINHA e
#      ASSINATURA_MSG preenchidas; o upgrade segue
#   2  reprovou (a assinatura não confere, ou a pasta difere do publicado): ASSINATURA_MSG e ASSINATURA_CONSERTO
# Decide pelo código de saída do gh, nunca pelo texto: fora da tela ele não imprime nada (prova da F51).
#
# ⚠️ bash 3.2 · sem declare -A · ${VAR} com chaves antes de não-ASCII.

SDD_DL_PADRAO="https://github.com/robertodiasduarte/sdd-open/releases/download"
SDD_REPO_OFICIAL="robertodiasduarte/sdd-open"
SDD_SIGNER="robertodiasduarte/sdd-open/.github/workflows/release.yml"

ASSINATURA_LINHA=""; ASSINATURA_MSG=""; ASSINATURA_CONSERTO=""

# não conferida: o motivo curto vai para o registro; a frase e o conserto, para a tela.
assinatura_nao() { # $1=motivo curto  $2=frase  $3=conserto (pode ser vazio)
  ASSINATURA_LINHA="não conferida (${1})"
  ASSINATURA_MSG="⚠️  assinatura: não conferida — ${2}; o upgrade segue."
  ASSINATURA_CONSERTO="${3}"
}

assinatura_conferir() {
  local vk="${1}" d="${2}/assinatura" base="${SDD_OPEN_DL_BASE:-${SDD_DL_PADRAO}}" ajuda rc rem dif n
  ASSINATURA_LINHA=""; ASSINATURA_MSG=""; ASSINATURA_CONSERTO=""
  case "${vk}" in
    *-*-g*)
      assinatura_nao "versão sem Release" "a versão ${vk} do clone não tem Release" \
        "para conferir, use uma versão publicada: git -C ${PKG} checkout ${vk%%-*}"
      return 0 ;;
  esac
  if ! command -v gh >/dev/null 2>&1; then
    assinatura_nao "sem gh" "o gh não está instalado" \
      "para conferir nas próximas: brew install gh (Mac) ou winget install --id GitHub.cli -e (Windows)"
    return 0
  fi
  ajuda="$(gh attestation verify --help 2>&1)" || :
  case "${ajuda}" in
    *--bundle*--signer-workflow*|*--signer-workflow*--bundle*) : ;;
    *) assinatura_nao "gh antigo" "o gh instalado não tem a conferência por arquivo" \
         "atualize: brew upgrade gh (Mac) ou winget upgrade --id GitHub.cli -e (Windows)"
       return 0 ;;
  esac
  if ! command -v curl >/dev/null 2>&1 || ! mkdir -p "${d}"; then
    assinatura_nao "sem rede" "não consegui baixar o pacote da Release (sem internet?)" ""
    return 0
  fi
  printf '… assinatura: conferindo o pacote %s (baixa 2 MB da Release)\n' "${vk}"
  # Os 2 arquivos antes do gh (revisão D1, N1): falha de download nunca é reprovação.
  for rem in "sdd-open-${vk}.tar.gz" atestado.sigstore.json; do
    curl -fsSL --max-time 60 -o "${d}/${rem}" "${base}/${vk}/${rem}" 2>/dev/null; rc=$?
    if [ "${rc}" != 0 ]; then
      if [ "${rc}" = 22 ]; then
        assinatura_nao "versão sem Release" "a versão ${vk} não tem Release com o pacote e o atestado" ""
      else
        assinatura_nao "sem rede" "não consegui baixar o pacote da Release (sem internet?)" ""
      fi
      rm -rf "${d}"; return 0
    fi
  done
  if ! gh attestation verify "${d}/sdd-open-${vk}.tar.gz" --repo "${SDD_REPO_OFICIAL}" --bundle "${d}/atestado.sigstore.json" \
       --signer-workflow "${SDD_SIGNER}" >/dev/null 2>&1; then
    ASSINATURA_MSG="assinatura: o pacote baixado da Release ${vk} não confere com a assinatura. Nada foi escrito no projeto."
    ASSINATURA_CONSERTO="tente de novo em alguns minutos; se repetir, não atualize e avise em github.com/${SDD_REPO_OFICIAL}/issues"
    rm -rf "${d}"; return 2
  fi
  # só depois de conferido: extrai dentro da pasta temporária e compara as impressões dos instaláveis
  mkdir -p "${d}/x" && tar -xzf "${d}/sdd-open-${vk}.tar.gz" -C "${d}/x" 2>/dev/null \
    && instalaveis "${d}/x/sdd-open-${vk}" | impressoes "${d}/x/sdd-open-${vk}" > "${d}/pub" \
    || { assinatura_nao "sem rede" "o pacote baixado não abriu" ""; rm -rf "${d}"; return 0; }
  dif="$(awk -v P="${d}/pub" '
    BEGIN { while ((getline l < P) > 0) pub[substr(l, 67)] = substr(l, 1, 64) }
    { k = substr($0, 67); if (!(k in pub) || pub[k] != substr($0, 1, 64)) print k; seen[k] = 1 }
    END { for (k in pub) if (!(k in seen)) print k }' "${2}/novo" | sort)"
  if [ -n "${dif}" ]; then
    n="$(printf '%s\n' "${dif}" | grep -c .)"
    ASSINATURA_MSG="assinatura: ${n} arquivo(s) da pasta ${PKG} diferem do pacote publicado ${vk} ($(printf '%s\n' "${dif}" | head -3 | paste -sd, - | sed 's/,/, /g')). Nada foi escrito no projeto."
    ASSINATURA_CONSERTO="se você não mexeu nessa pasta, não a use: baixe o pacote de novo em ${SDD_RELEASES_URL}/tag/${vk}. Se mexeu de propósito, desfaça: git -C ${PKG} status mostra o que mudou."
    rm -rf "${d}"; return 2
  fi
  ASSINATURA_LINHA="conferida"
  ASSINATURA_MSG="✅ assinatura: o pacote ${vk} é o publicado em github.com/${SDD_REPO_OFICIAL}, sem alteração"
  rm -rf "${d}"; return 0
}
