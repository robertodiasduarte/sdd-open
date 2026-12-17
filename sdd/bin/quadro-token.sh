#!/usr/bin/env bash
# quadro-token.sh — guarda o token de publicação do quadro de frentes num arquivo do usuário, fora do projeto, sem que
# ele apareça na tela, no histórico do terminal ou na conversa com o agente. Quem roda é a pessoa, numa janela de
# terminal dela (nunca o agente). Doc: docs/fronts-queue.md (Publicar o quadro). Desenho: DESIGN_F42_QUADRO_TOKEN_ARQUIVO.
#
# USO-INICIO
#   quadro-token.sh guardar <nome>    pede o token (ele não aparece enquanto você cola) e grava em
#                                     ${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<nome>, pasta 700 e arquivo 600;
#                                     só roda num terminal (com o agente, sai 64 sem gravar)
#   quadro-token.sh conferir <nome>   diz se o token está guardado, sem nunca mostrar o valor
#       nome: o apelido do projeto na plataforma: a-z, 0-9 e hífen, começando por letra ou número, até 40 caracteres
#       o roadmap-publicar.sh lê o arquivo do nome que está no slot roadmap.publicar_token (ou no git config
#       sdd.quadro-token) e entrega o valor ao comando de envio na variável SDD_QUADRO_TOKEN
#   Exit do guardar: 0 gravado · 1 nada gravado (token vazio ou com espaço, aspas ou outro caractere inesperado,
#     ou terminal que não esconde o que se digita)
#     · 64 uso, sem terminal, ou o arquivo ou a pasta é um atalho (link simbólico)
#   Exit do conferir: 0 guardado · 1 não guardado, ou guardado com um valor que o publicador recusa · 2 o arquivo
#     ou a pasta pode ser lido por outros usuários (chmod 600 ou 700) · 64 uso
# USO-FIM
#
# Por que assim: um "export TOKEN=…" no perfil do terminal não chega a toda sessão do agente (sessão aberta antes, app
# de janela, Windows), e quem o grava costuma ser a IA, que assim vê o valor. Aqui o token é lido com a exibição
# do terminal desligada e escrito com o printf embutido do bash (sem processo novo, sem argumento visível), num arquivo
# que só o dono lê.
# ⚠️ bash 3.2 (o /bin/bash do macOS) · sem Python.

set -u

uso() {
  echo "🛑 quadro-token: $1" >&2
  printf 'RESULTADO: ERRO DE USO\n→ %s\n' "${2:-rode quadro-token.sh --help para ver o uso; nada foi gravado.}" >&2
  exit 64
}

case "${1:-}" in
  -h|--help) sed -n '/^# USO-INICIO$/,/^# USO-FIM$/p' "$0" | sed '1d;$d;s/^# \{0,1\}//'; exit 0 ;;
  guardar|conferir) verbo="$1" ;;
  "") uso "falta o verbo (guardar ou conferir)." ;;
  *) uso "verbo desconhecido: $1 (use guardar ou conferir)." ;;
esac
[ "$#" -eq 2 ] || uso "o ${verbo} recebe só o nome do token (o valor é pedido depois que o comando começa)."
nome="$2"
case "${nome}" in
  ""|*[!a-z0-9-]*|-*) uso "nome inválido: use a-z, 0-9 e hífen, começando por letra ou número." ;;
esac
[ "${#nome}" -le 40 ] || uso "nome com mais de 40 caracteres."

base="${XDG_CONFIG_HOME:-}"
if [ -z "${base}" ]; then
  [ -n "${HOME:-}" ] || uso "a variável HOME está vazia: não sei onde fica a sua pasta de usuário."
  base="${HOME}/.config"
fi
pasta="${base}/sdd/quadro"
arquivo="${pasta}/${nome}"
windows=0
case "$(uname -s 2>/dev/null)" in MINGW*|MSYS*|CYGWIN*) windows=1 ;; esac

aberto() {   # 0 quando o grupo ou outros têm algum bit de permissão no arquivo (ou na pasta: -d)
  [ "${windows}" = 1 ] && return 1
  m="$(ls -lnd "$1" 2>/dev/null | cut -c5-10)"
  [ -n "${m}" ] && [ "${m}" != "------" ]
}

if [ "${verbo}" = conferir ]; then
  if [ -L "${base}/sdd" ] || [ -L "${pasta}" ]; then   # revisão R2: o modo de um atalho não é o da pasta
    echo "⚠️ a pasta do token é um atalho para outra pasta: o publicador não a usa."
    echo "→ apague o atalho e rode, num terminal seu: bash sdd/bin/quadro-token.sh guardar ${nome}"
    exit 1
  fi
  if [ -L "${arquivo}" ]; then
    echo "⚠️ o token ${nome} é um atalho para outro arquivo: o publicador não o usa."
    echo "→ apague o atalho e rode, num terminal seu: bash sdd/bin/quadro-token.sh guardar ${nome}"
    exit 1
  fi
  if [ ! -f "${arquivo}" ] || [ ! -s "${arquivo}" ]; then   # revisão R2 (rodada 4): um FIFO não é token guardado
    echo "ℹ️ o token ${nome} não está guardado neste computador."
    echo "→ rode, num terminal seu: bash sdd/bin/quadro-token.sh guardar ${nome}"
    exit 1
  fi
  for p in "${base}/sdd" "${pasta}"; do   # revisão R1/N3 e N1 (rodada 4): pasta aberta deixa trocar o arquivo
    if [ -d "${p}" ] && aberto "${p}"; then
      echo "⚠️ a pasta do token (${p}) pode ser lida ou alterada por outros usuários."
      echo "→ rode: chmod 700 ${p}"
      exit 2
    fi
  done
  if aberto "${arquivo}"; then
    echo "⚠️ o token ${nome} está guardado, mas o arquivo pode ser lido por outros usuários."
    echo "→ rode: chmod 600 ${arquivo}"
    exit 2
  fi
  # revisão R3@claude (rodada 5): a mesma regra do publicador (até 4096 bytes, só os caracteres de um token), sem ler o
  # valor para uma variável: o tr apaga os caracteres válidos e o que sobra é contado
  if [ ! -r "${arquivo}" ]; then   # revisão R2@claude (rodada 6): ilegível para o dono = o publicador não o lê
    echo "⚠️ o token ${nome} está guardado, mas o arquivo não pode ser lido nem por você."
    echo "→ rode: chmod 600 ${arquivo}"
    exit 1
  fi
  tamanho="$(wc -c < "${arquivo}" | tr -d ' ')"
  sobra="$(LC_ALL=C tr -d 'A-Za-z0-9._~+/=\r\n-' < "${arquivo}" | wc -c | tr -d ' ')"
  # revisão R1 (rodada 6): quebra de linha só no fim, como o publicador (rstrip e depois só caracteres de token)
  forma=0
  LC_ALL=C awk 'NR == 1 { if ($0 !~ /^[A-Za-z0-9._~+\/=-]+\r*$/) ruim = 1; next }
                $0 !~ /^\r*$/ { ruim = 1 }
                END { exit ruim }' "${arquivo}" || forma=1
  if [ "${tamanho}" -gt 4096 ] || [ "${sobra}" != 0 ] || [ "${forma}" != 0 ]; then
    echo "⚠️ o token ${nome} está guardado, mas o publicador o recusa: é grande demais, tem espaço, quebra de linha"
    echo "   no meio ou outro caractere que um token não tem."
    echo "→ rode, num terminal seu: bash sdd/bin/quadro-token.sh guardar ${nome}"
    exit 1
  fi
  echo "✅ o token ${nome} está guardado (o valor não foi mostrado)."
  exit 0
fi

if [ ! -t 0 ]; then
  echo "🛑 Rode este comando numa janela de terminal sua, não pelo agente: o token não pode passar pela conversa." >&2
  printf 'RESULTADO: ERRO DE USO\n→ abra o Terminal, entre na pasta do projeto e rode o mesmo comando. Nada foi gravado.\n' >&2
  exit 64
fi
for p in "${base}/sdd" "${pasta}" "${arquivo}"; do
  [ -L "${p}" ] && uso "${p} é um atalho (link simbólico): o token iria parar em outro lugar." \
    "apague o atalho e rode o mesmo comando. Nada foi gravado."
done

if [ -d "${arquivo}" ]; then   # revisão R2: o mv poria o token dentro da pasta e diria que gravou
  echo "Nada foi gravado: ${arquivo} é uma pasta, não um arquivo."
  echo "→ apague essa pasta (se for sua e estiver vazia) e rode o mesmo comando."
  exit 1
fi

# A exibição é desligada ANTES da frase: o read -s só a desliga quando começa, e o que fosse colado nesse intervalo
# aparecia na tela (F75). O trap a devolve em qualquer saída: no bash 3.2, um Ctrl-C no meio do read a deixava desligada.
exibicao=""
exibicao_volta() { [ -z "${exibicao}" ] || stty "${exibicao}" 2>/dev/null; exibicao=""; }
trap exibicao_volta EXIT
if ! exibicao="$(stty -g 2>/dev/null)" || [ -z "${exibicao}" ] || ! stty -echo 2>/dev/null; then
  echo "Nada foi gravado: não consegui esconder o que você digita neste terminal, e o token apareceria na tela."
  echo "→ abra outra janela de terminal e rode o mesmo comando."
  exit 1
fi
printf 'Cole o token do quadro (%s) e tecle Enter (ele não aparece enquanto você cola): ' "${nome}"
IFS= read -rs T
exibicao_volta
printf '\n'
case "${T}" in
  "") echo "Nada foi gravado: o token veio vazio."; exit 1 ;;
  *[!A-Za-z0-9._~+/=-]*)
    unset T
    echo "Nada foi gravado: o token tem espaço, aspas ou outro caractere que um token não tem."
    echo "→ copie o token de novo (o botão de copiar da página) e rode este comando outra vez."
    exit 1 ;;
esac
if [ "${#T}" -ge 4096 ]; then   # revisão R1@codex (rodada 5): o publicador recusa mais de 4096 bytes
  unset T
  echo "Nada foi gravado: o texto colado é grande demais para ser um token."
  exit 1
fi

umask 077
mkdir -p "${pasta}" || { unset T; echo "Nada foi gravado: não consegui criar ${pasta}."; exit 1; }
chmod 700 "${base}/sdd" "${pasta}" 2>/dev/null
for p in "${base}/sdd" "${pasta}"; do   # revisão R1: o chmod pode falhar (pasta de outro usuário); confira o resultado
  if aberto "${p}"; then
    unset T
    echo "Nada foi gravado: a pasta ${p} pode ser lida ou alterada por outros usuários e não consegui fechá-la."
    echo "→ rode: chmod 700 ${p} (se ela não for sua, apague-a ou use outra XDG_CONFIG_HOME) e o mesmo comando."
    exit 1
  fi
done
novo="${pasta}/.${nome}.novo.$$"
rm -f "${novo}"
printf '%s\n' "${T}" > "${novo}" || { unset T; rm -f "${novo}"; echo "Nada foi gravado: não consegui escrever em ${pasta}."; exit 1; }
unset T
chmod 600 "${novo}" 2>/dev/null
mv -f "${novo}" "${arquivo}" || { rm -f "${novo}"; echo "Nada foi gravado: não consegui trocar ${arquivo}."; exit 1; }

case "${arquivo}" in "${HOME:-/nenhum}"/*) mostra="~/${arquivo#"${HOME}"/}" ;; *) mostra="${arquivo}" ;; esac
echo "✅ Token gravado em ${mostra} (o valor não foi mostrado)."
echo "→ No sdd/config.yaml do projeto, ponha publicar_token: \"${nome}\" na seção roadmap (ou rode"
echo "  git config sdd.quadro-token ${nome}) e use \$SDD_QUADRO_TOKEN no comando de envio."
exit 0
