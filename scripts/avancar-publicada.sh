#!/usr/bin/env bash
# avancar-publicada.sh — leva a branch `publicada` do remoto origin ao commit de uma versão que já tem Release.
#
# Os comandos de instalar e de atualizar dos documentos usam essa branch: ela só pode apontar para versão publicada. Quem
# chama é o último passo do release.yml, depois da Release. Só avança, nunca reescreve a história da branch.
#
# USO-INICIO
#   avancar-publicada.sh vX.Y.Z
#       0 a branch foi criada ou avançou, ou já estava nesta versão ou numa posterior (não mexe)
#       1 não avançou: remoto sem resposta, push recusado ou história diferente; a linha ::error:: diz o que fazer
#       64 uso (sem a versão, ou a tag não existe neste clone)
# USO-FIM
#
# ⚠️ bash 3.2 · o clone precisa da história inteira (fetch-depth: 0).

set -u -o pipefail

case "${1:-}" in
  -h|--help)
    sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'
    exit 0 ;;
esac

REF=refs/heads/publicada
falha() { printf '::error::a branch publicada não avançou: %s\n' "${1}"; exit 1; }

tag="${1:-}"
[[ "${tag}" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "🛑 avancar-publicada: passe a versão, como v2.46.1." >&2; exit 64; }
sha="$(git rev-parse -q --verify "refs/tags/${tag}^{commit}")" \
  || { echo "🛑 avancar-publicada: a tag ${tag} não existe neste clone." >&2; exit 64; }
manual="git push origin ${sha}:${REF}"

# a maior versão vX.Y.Z entre as linhas da entrada (sem sort -V, que o bash do macOS não garante)
maior() { grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -t. -k1.2,1n -k2,2n -k3,3n | tail -1; }

# Lê a ponta da branch e tenta avançar. 0 = está certa; 1 = o push foi recusado; o resto encerra com falha.
avancar() {
  local rc=0 atual na_ponta
  # 2 = o remoto respondeu e a branch não existe; qualquer outro código é falha de leitura, nunca "não existe".
  atual="$(git ls-remote --exit-code origin "${REF}")" || rc=$?
  case "${rc}" in
    0) atual="${atual%%[[:space:]]*}" ;;
    2) atual="" ;;
    *) falha "não consegui ler o remoto. Rode à mão: ${manual}" ;;
  esac
  if [ -n "${atual}" ]; then
    git fetch -q origin "${REF}" || falha "não consegui baixar a branch. Rode à mão: ${manual}"
    # Pelo número antes da história: uma versão menor pode sair de um commit mais novo, ou de outra linha.
    na_ponta="$(git tag --points-at "${atual}" | maior)"
    if { [ -n "${na_ponta}" ] && [ "$(printf '%s\n' "${na_ponta}" "${tag}" | maior)" = "${na_ponta}" ]; } \
       || git merge-base --is-ancestor "${sha}" "${atual}"; then
      echo "::notice::a publicada já está na ${tag} ou numa versão posterior (${na_ponta:-${atual}}): nada a fazer"
      return 0
    fi
    git merge-base --is-ancestor "${atual}" "${sha}" \
      || falha "ela tem commits que a ${tag} não tem (${atual}). Veja quais são: git log ${sha}..${atual}"
  fi
  # Só envia se a ponta ainda for a lida acima (vazio = a branch ainda não existe): uma versão maior que chegasse no meio
  # seria trocada por esta. Não reescreve nada: a história já foi conferida contra essa mesma ponta.
  git push --force-with-lease="${REF}:${atual}" origin "${sha}:${REF}" || return 1
  echo "::notice::a publicada está na ${tag} (${sha})"
}

# Recusado: outra versão pode ter avançado entre a leitura e o push. Relê e tenta mais 1 vez.
avancar || avancar || falha "o GitHub recusou o envio. Rode à mão: ${manual}"
