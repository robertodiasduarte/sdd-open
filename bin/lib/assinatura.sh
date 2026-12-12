#!/usr/bin/env bash
# assinatura.sh — a conferência do atestado de origem do pacote, chamada pelo upgrade (F51) e pelo init (F55).
# Carregado pelo sdd-open.sh. Não escreve no projeto: baixa para dentro da pasta temporária de quem chama e só lê.
#
# O atestado (Sigstore, criado pelo workflow de release do sdd-open antes da Release) cobre o .tar.gz; o sdd-open.sh roda
# de uma pasta (clone ou pacote extraído). Por isso: baixa o .tar.gz e o atestado da Release da versão do pacote,
# confere com o gh (sem login, por --bundle), e só então extrai e compara com a pasta tudo o que pode chegar ao projeto.
#
# assinatura_conferir VK TMP VERBO  (VERBO: init, upgrade ou verificar; init e upgrade só mudam as palavras)
#   0  conferida, ou não conferida (sem gh, gh antigo, sem rede, versão sem Release): ASSINATURA_LINHA e
#      ASSINATURA_MSG preenchidas; quem chama segue. No verificar (F55, 2ª etapa), conferida não compara a pasta do
#      pacote: o pacote extraído fica em ASSINATURA_PUB, dentro de TMP, e quem chama o compara com o projeto
#   2  reprovou (a assinatura não confere, a pasta difere do publicado, ou o pacote assinado não abriu): ASSINATURA_MSG e ASSINATURA_CONSERTO
# Decide pelo código de saída do gh, nunca pelo texto: fora da tela ele não imprime nada (prova da F51).
#
# ⚠️ bash 3.2 · sem declare -A · ${VAR} com chaves antes de não-ASCII.

SDD_DL_PADRAO="https://github.com/robertodiasduarte/sdd-open/releases/download"
SDD_REPO_OFICIAL="robertodiasduarte/sdd-open"
SDD_SIGNER="robertodiasduarte/sdd-open/.github/workflows/release.yml"

ASSINATURA_LINHA=""; ASSINATURA_MSG=""; ASSINATURA_CONSERTO=""; ASSINATURA_PUB=""

ASSINATURA_SEGUE="o upgrade segue"

# para_colar CAMINHO → o caminho pronto para colar no terminal: entre aspas simples quando tem espaço, acento ou outro
# sinal (a pasta pessoal do Windows costuma ter). Não usa printf %q: no bash 3.2 ele troca o acento por \303\255.
# No Git Bash, o caminho com apóstrofo sai como C:/…: ali o /c/… não é traduzido, e o git não acha a pasta.
para_colar() {
  local p="${1}" q="'\\''"
  case "${p}" in *\'*) if command -v cygpath >/dev/null 2>&1; then p="$(cygpath -m "${p}")"; fi ;; esac
  local LC_ALL=C
  case "${p}" in
    *[!A-Za-z0-9_./~:+-]*) printf "'%s'" "${p//\'/${q}}" ;;
    *) printf '%s' "${p}" ;;
  esac
}

# conferiveis PACOTE → o caminho de todo arquivo que o init ou o upgrade pode levar ao projeto, um por linha. Pelo disco e
# não pelo MANIFEST.txt: o init copia pastas inteiras, e um arquivo plantado fora da lista iria junto (F55, Decision 2).
# O código do find não decide nada: com uma entrada apagada ou sem permissão ele sai 1, e a falta aparece na comparação.
# A pasta que não dá para abrir entra na lista como ela mesma: esconderia arquivos, e o pacote não tem nenhuma assim.
conferiveis() {
  ( cd "${1}" 2>/dev/null || exit 1
    local e
    set -- AGENTS.md.tmpl MANIFEST.txt bin sdd/fixtures sdd/config.example.yaml .agents/skills/ux-review-builder
    for e in ${SDD_ENTRADAS_PACOTE}; do set -- "$@" "sdd/${e}"; done
    for e in .agents/skills/sdd-*; do set -- "$@" "${e}"; done
    # a lista tem 1 caminho por linha: um nome com quebra de linha se passaria por outros, e o pacote não tem nenhum
    if find "$@" -name $'*\n*' 2>/dev/null | grep . >/dev/null; then echo "(nome de arquivo com quebra de linha)"; fi
    find "$@" ! \( -type f -name .DS_Store \) 2>/dev/null | while IFS= read -r e; do
      if [ -L "${e}" ] || [ ! -d "${e}" ] || [ ! -r "${e}" ] || [ ! -x "${e}" ]; then printf '%s\n' "${e}"; fi
    done | LC_ALL=C sort
    exit 0 )
}

# conferiveis_impressoes PACOTE → "<sha256>  <caminho>" de cada conferível. O que não é arquivo comum legível (atalho,
# sem permissão) sai com uma marca no lugar do sha256: difere sempre, em vez de escapar da comparação.
conferiveis_impressoes() {
  local lista f
  lista="$(conferiveis "${1}")" || return 1
  printf '%s\n' "${lista}" | while IFS= read -r f; do
    if [ -f "${1}/${f}" ] && [ ! -L "${1}/${f}" ] && [ -r "${1}/${f}" ]; then printf '%s\n' "${f}"; fi
  done | impressoes "${1}" || return 1
  printf '%s\n' "${lista}" | while IFS= read -r f; do
    if [ ! -f "${1}/${f}" ] || [ -L "${1}/${f}" ] || [ ! -r "${1}/${f}" ]; then printf '%064d  %s\n' 0 "${f}"; fi
  done
}

# não conferida: o motivo curto vai para o registro; a frase e o conserto, para a tela.
assinatura_nao() { # $1=motivo curto  $2=frase  $3=conserto (pode ser vazio)
  ASSINATURA_LINHA="não conferida (${1})"
  ASSINATURA_MSG="⚠️  assinatura: não conferida — ${2}; ${ASSINATURA_SEGUE}."
  ASSINATURA_CONSERTO="${3}"
}

assinatura_conferir() {
  local vk="${1}" d="${2}/assinatura" verbo="${3}" base="${SDD_OPEN_DL_BASE:-${SDD_DL_PADRAO}}" ajuda rc rem dif n
  local nao="não atualize" repita="repita o upgrade" pasta
  pasta="$(para_colar "${PKG}")"; ASSINATURA_SEGUE="o upgrade segue"
  if [ "${verbo}" = init ]; then
    ASSINATURA_SEGUE="a instalação segue"; nao="não instale"; repita="repita o init (se ele já instalou, rode o upgrade)"
  elif [ "${verbo}" = verificar ]; then
    ASSINATURA_SEGUE="nada foi escrito no projeto"
  fi
  ASSINATURA_LINHA=""; ASSINATURA_MSG=""; ASSINATURA_CONSERTO=""; ASSINATURA_PUB=""
  case "${vk}" in
    desconhecida)
      assinatura_nao "versão desconhecida" "não sei a versão deste pacote" "baixe o pacote pelos comandos de instalar do README"
      return 0 ;;
    *-*-g*)
      if [ "${verbo}" = verificar ]; then
        assinatura_nao "versão sem Release" "a versão ${vk} deste projeto não tem Release" \
          "atualize pelos comandos de atualizar do README"
        return 0
      fi
      assinatura_nao "versão sem Release" "a versão ${vk} do clone não tem Release" \
        "para usar a versão publicada: git -C ${pasta} fetch, depois git -C ${pasta} checkout publicada, depois git -C ${pasta} pull, e ${repita}"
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
  if ! tem_sha256; then
    assinatura_nao "sem sha256" "não achei sha256sum, shasum nem python3 para comparar os arquivos" \
      "instale um deles (o Git Bash já traz o sha256sum)"
    return 0
  fi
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
    ASSINATURA_CONSERTO="tente de novo em alguns minutos; se repetir, ${nao} e avise em github.com/${SDD_REPO_OFICIAL}/issues"
    [ "${verbo}" != verificar ] || ASSINATURA_CONSERTO="tente de novo em alguns minutos; se repetir, avise em github.com/${SDD_REPO_OFICIAL}/issues"
    rm -rf "${d}"; return 2
  fi
  # Daqui em diante a pasta do aluno é que está em prova: o que impede a comparação para (2), nunca "não conferida".
  # só depois de conferido: extrai dentro da pasta temporária e compara tudo o que pode chegar ao projeto
  mkdir -p "${d}/x" && tar -xzf "${d}/sdd-open-${vk}.tar.gz" -C "${d}/x" 2>/dev/null \
    && conferiveis_impressoes "${d}/x/sdd-open-${vk}" > "${d}/pub" && [ -s "${d}/pub" ] \
    || { ASSINATURA_MSG="assinatura: não consegui abrir o pacote ${vk} baixado para comparar com a pasta ${PKG}. Nada foi escrito no projeto."
         ASSINATURA_CONSERTO="confira o espaço em disco e rode de novo"
         rm -rf "${d}"; return 2; }
  if [ "${verbo}" = verificar ]; then
    ASSINATURA_PUB="${d}/x/sdd-open-${vk}"; ASSINATURA_LINHA="conferida"
    ASSINATURA_MSG="✅ assinatura: o pacote ${vk} é o publicado em github.com/${SDD_REPO_OFICIAL}, sem alteração"
    return 0
  fi
  conferiveis_impressoes "${PKG}" > "${d}/pasta" || :
  dif="$(awk -v P="${d}/pub" '
    BEGIN { while ((getline l < P) > 0) pub[substr(l, 67)] = substr(l, 1, 64) }
    { k = substr($0, 67); if (!(k in pub) || pub[k] != substr($0, 1, 64) || (k in seen)) print k; seen[k] = 1 }
    END { for (k in pub) if (!(k in seen)) print k }' "${d}/pasta" | LC_ALL=C sort -u)"
  if [ -n "${dif}" ]; then
    n="$(printf '%s\n' "${dif}" | grep -c .)"
    ASSINATURA_MSG="assinatura: ${n} arquivo(s) da pasta ${PKG} diferem do pacote publicado ${vk} ($(printf '%s\n' "${dif}" | head -3 | paste -sd, - | sed 's/,/, /g')). Nada foi escrito no projeto."
    ASSINATURA_CONSERTO="se você não mexeu nessa pasta, não a use: baixe o pacote de novo em ${SDD_RELEASES_URL}/tag/${vk}. Se mexeu de propósito, desfaça: git -C ${pasta} status --ignored mostra o que mudou."
    # só sobra do Python (alguém rodou um script dentro da pasta): reprova do mesmo jeito, porque um .pyc plantado roda no
    # lugar do .py, mas o conserto é apagar a sobra
    if ! printf '%s\n' "${dif}" | grep -v '/__pycache__/' >/dev/null; then
      ASSINATURA_CONSERTO="são sobras do Python, de quando um script rodou nessa pasta. Apague: find ${pasta} -name __pycache__ -type d -prune -exec rm -rf {} +, e rode de novo"
    fi
    rm -rf "${d}"; return 2
  fi
  ASSINATURA_LINHA="conferida"
  ASSINATURA_MSG="✅ assinatura: o pacote ${vk} é o publicado em github.com/${SDD_REPO_OFICIAL}, sem alteração"
  rm -rf "${d}"; return 0
}
