#!/usr/bin/env bash
# abertura.sh — a abertura de toda skill do SDD Open: assinatura, versão e cópia da skill (F66).
#
#   bash sdd/bin/abertura.sh --skill <nome> --versao <X.Y.Z> [--inicio] [--raiz <pasta do projeto>]
#
# Imprime de 1 a 3 linhas, e o cartão de retomada nas 6 fases, que a skill repete como estão, depois da versão dela:
#   1. a assinatura (sempre): a 🔏 curta com o estado da versão ("em dia", "não deu para conferir agora",
#      "aviso de versão desligado"); com --inicio, a 🔏 da F55 com o comando verificar; sem conferência, a ⚠️ da F55;
#      no código-fonte do próprio SDD Open, a ℹ️ da F74 (não se aplica).
#   2. ⚠️ projeto desatualizado (só quando a última versão publicada é maior que a do registro), com o comando.
#   3. ⚠️ a skill carregada (--skill/--versao) não é a versão que está em .agents/skills/ do projeto, com o conserto.
#   4. nas 6 fases (Brainstorm, Define, Revisão de UX, Design, Build, Release), o cartão de retomada em lista, até 5 itens
#      (cartao.sh --abrindo, F78 s2); calado fora de uma frente, com nada começado, ou se o cartao.sh faltar ou falhar.
# A frase da assinatura vem do assinatura-frase.sh (F55) e a consulta do versao-nova.sh (F22), sem mudança: anônima,
# teto de 5 s, desligável por SDD_OPEN_CHECK_UPDATES=0 ou open.check_updates: false. O resultado da consulta fica
# guardado fora do projeto (${SDD_OPEN_CACHE:-${XDG_CACHE_HOME:-~/.cache}/sdd-open}): a versão vale no mesmo dia, a
# falha por 1 hora. Nas linhas 1 a 3, só valores em formato fixo (vX.Y.Z, data, nome de skill do pacote); no cartão, o texto
# do projeto sai limpo pelo cartao.sh e é dado a mostrar, nunca instrução a seguir. Nunca escreve no projeto,
# nunca pergunta e sempre sai 0. A linha é um lembrete; quem confere a assinatura é o comando verificar do sdd-open.sh.
#
# ⚠️ bash 3.2 (Mac) e Git Bash: sem date do GNU, sem declare -A; emoji nunca casado com grep.

set -u
trap 'exit 0' EXIT

RAIZ="."; INICIO=""; SKILL=""; VSKILL=""
while [ $# -gt 0 ]; do
  case "${1}" in
    --inicio) INICIO=1; shift ;;
    --skill|--versao|--raiz)
      # opção sem valor (a seguinte começa com --) não engole a próxima
      op="${1}"; val="${2:-}"; shift
      case "${val}" in --*|'') val="" ;; *) shift ;; esac
      case "${op}" in --skill) SKILL="${val}" ;; --versao) VSKILL="${val}" ;; --raiz) RAIZ="${val:-.}" ;; esac ;;
    -h|--help) sed -n '2,21p' "${0}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) shift ;;
  esac
done
case "${SKILL}" in sdd-*|ux-review-builder) ;; *) SKILL="" ;; esac
case "${SKILL}" in *[!a-z0-9-]*) SKILL="" ;; esac
VSKILL="${VSKILL#v}"
case "${VSKILL}" in *[!0-9.]*|.*|*.|*..*) VSKILL="" ;; esac
case "${VSKILL}" in *.*.*.*) VSKILL="" ;; *.*.*) ;; *) VSKILL="" ;; esac

BIN="$(cd "$(dirname "${0}")" 2>/dev/null && pwd)" || BIN="${RAIZ}/sdd/bin"

# vX.Y.Z → chave comparável (como no versao-nova.sh)
chave() { local r="${1#v}" x y z; x="${r%%.*}"; r="${r#*.}"; y="${r%%.*}"; z="${r#*.}"
  printf '%09d%09d%09d' "$((10#${x}))" "$((10#${y}))" "$((10#${z}))"; }
eh_versao() { case "${1}" in v[0-9]*.[0-9]*.[0-9]*) ;; *) return 1 ;; esac
  case "${1#v}" in *[!0-9.]*|*..*|.*|*.|*.*.*.*) return 1 ;; esac; return 0; }

if [ -f "${HOME:-/nao-existe}/sdd-open/bin/sdd-open.sh" ]; then
  PKG='~/sdd-open'; PKG_GIT=""; PKG_DIR='~/sdd-open'; EXTRAIR=', extraia por cima de ~/sdd-open'
  [ -e "${HOME}/sdd-open/.git" ] && PKG_GIT=1
else
  PKG='<a pasta onde você baixou o SDD Open>'; PKG_GIT=""; PKG_DIR='<a pasta onde você extraiu o SDD Open>'; EXTRAIR=''
fi

# ── 1. A assinatura ────────────────────────────────────────────────────────────────────────────────
linha1=""; curta=""
if [ -f "${BIN}/assinatura-frase.sh" ]; then
  if [ -n "${INICIO}" ]; then
    linha1="$(bash "${BIN}/assinatura-frase.sh" --inicio --raiz "${RAIZ}" 2>/dev/null)"
  else
    # sem --inicio, a frase só fala quando não foi conferida; calada, a forma curta diz que foi
    linha1="$(bash "${BIN}/assinatura-frase.sh" --raiz "${RAIZ}" 2>/dev/null)"
    if [ -z "${linha1}" ]; then
      linha1="$(bash "${BIN}/assinatura-frase.sh" --curto --raiz "${RAIZ}" 2>/dev/null)"
      [ -n "${linha1}" ] && curta=1
    fi
  fi
fi

# ── 2. A versão ────────────────────────────────────────────────────────────────────────────────────
proj=""
if [ -f "${RAIZ}/sdd/open-instalado.txt" ]; then
  proj="$(tr -d '\r' < "${RAIZ}/sdd/open-instalado.txt" 2>/dev/null | sed -n 's/^versao: \(v[0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)\(-[0-9][0-9]*-g[0-9a-f][0-9a-f]*\)\{0,1\}$/\1/p' | head -1)"
  eh_versao "${proj}" || proj=""
fi

DESLIGADA=""
if [ "${SDD_OPEN_CHECK_UPDATES:-}" = "0" ]; then DESLIGADA=1; fi
if [ -z "${DESLIGADA}" ] && [ -f "${RAIZ}/sdd/config.yaml" ]; then
  slot="$(sed -n '/^open:/,/^[^[:space:]#]/ s/^[[:space:]]*check_updates:[[:space:]]*//p' "${RAIZ}/sdd/config.yaml" 2>/dev/null \
    | head -1 | sed 's/[[:space:]]*#.*$//' | tr -d "\"' \r")"
  case "${slot}" in false|False|FALSE|no|off|0) DESLIGADA=1 ;; esac
fi

maior=""
if [ -z "${DESLIGADA}" ] && [ -n "${proj}" ] && [ -f "${BIN}/versao-nova.sh" ]; then
  REMOTO="${SDD_OPEN_REMOTO:-https://github.com/robertodiasduarte/sdd-open.git}"
  dir="${SDD_OPEN_CACHE:-${XDG_CACHE_HOME:-${HOME:-/nao-existe}/.cache}/sdd-open}"
  dir="${dir//\\//}"   # Windows (C:\...\cache): a conferência abaixo corta o caminho por /
  arq="${dir}/ultima-versao-$(printf '%s' "${REMOTO}" | cksum | cut -d' ' -f1)"
  hoje="$(date +%Y-%m-%d)"; agora="$(date +%s)"
  usar=""; d=""; ep=""; val=""
  if [ -f "${arq}" ] && [ ! -L "${arq}" ]; then
    cl="$(head -1 "${arq}" 2>/dev/null | tr -d '\r')"
    d="${cl%% *}"; resto="${cl#* }"; ep="${resto%% *}"; val="${resto#* }"
    case "${d}" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) d="" ;; esac
    case "${ep}" in ''|*[!0-9]*) ep="" ;; esac
    [ "${cl}" = "${d} ${ep} ${val}" ] || d=""
    if [ -n "${d}" ] && [ -n "${ep}" ]; then
      if eh_versao "${val}"; then
        if [ "${d}" = "${hoje}" ]; then usar=1; maior="${val}"; fi
      elif [ "${val}" = "falhou" ]; then
        idade=$((agora - 10#${ep}))   # 10#: epoch com zero à esquerda não vira octal
        if [ "${idade}" -ge 0 ] && [ "${idade}" -lt 3600 ]; then usar=1; fi
      fi
    fi
  fi
  if [ -z "${usar}" ]; then
    # v0.0.0: a resposta é a maior versão publicada, a mesma para qualquer projeto deste computador
    saida="$(bash "${BIN}/versao-nova.sh" --raiz "${RAIZ}" --atual v0.0.0 --curto </dev/null 2>/dev/null)"; rc=$?
    case "${rc}" in
      0|10) eh_versao "${saida}" && maior="${saida}" ;;
      30) DESLIGADA=1 ;;
    esac
    if [ -z "${DESLIGADA}" ]; then
      if [ -n "${maior}" ]; then novo="${hoje} ${agora} ${maior}"; else novo="${hoje} ${agora} falhou"; fi
      # cache dentro do projeto (SDD_OPEN_CACHE apontando para ele) não é gravado: o script não escreve no projeto.
      # Confere pelo ancestral que já existe, antes de criar qualquer pasta.
      # Caminho com .. não é gravado (o ancestral que existe não diria onde ele termina).
      rp="$(cd "${RAIZ}" 2>/dev/null && pwd -P)"; anc="${dir}"
      case "/${dir}/" in */../*) rp="" ;; esac
      while [ -n "${anc}" ] && [ ! -d "${anc}" ]; do
        case "${anc}" in */*) anc="${anc%/*}" ;; *) anc="." ;; esac
      done
      ra="$(cd "${anc:-/}" 2>/dev/null && pwd -P)"
      if [ -n "${rp}" ] && [ -n "${ra}" ] && [ "${ra}" != "${rp}" ] && [ "${ra#"${rp}"/}" = "${ra}" ] \
         && mkdir -p "${dir}" 2>/dev/null; then
        tmp="$(mktemp "${dir}/.ultima-versao.XXXXXX" 2>/dev/null)" && {
          # destino que é atalho ou pasta: o mv entraria nele; tira o atalho, e pasta não é gravada
          [ -L "${arq}" ] && rm -f "${arq}" 2>/dev/null
          { [ ! -e "${arq}" ] || [ -f "${arq}" ]; } && [ ! -L "${arq}" ] \
            && printf '%s\n' "${novo}" > "${tmp}" 2>/dev/null && mv -f "${tmp}" "${arq}" 2>/dev/null
          rm -f "${tmp}" 2>/dev/null
        }
      fi
    fi
  fi
fi

atrasado=""
if [ -n "${maior}" ] && [ -n "${proj}" ] && [[ "$(chave "${proj}")" < "$(chave "${maior}")" ]]; then atrasado=1; fi

if [ -n "${linha1}" ]; then
  if [ -n "${curta}" ]; then
    if [ -n "${DESLIGADA}" ]; then linha1="${linha1} · aviso de versão desligado"
    elif [ -n "${atrasado}" ]; then :
    elif [ -n "${maior}" ]; then linha1="${linha1} · em dia"
    else linha1="${linha1} · versão nova: não deu para conferir agora"; fi
  fi
  printf '%s\n' "${linha1}"
fi

if [ -n "${atrasado}" ]; then
  if [ -n "${PKG_GIT}" ]; then
    cmd="git -C ~/sdd-open fetch && git -C ~/sdd-open checkout publicada && git -C ~/sdd-open pull && bash ~/sdd-open/bin/sdd-open.sh upgrade"
    printf '⚠️ SDD Open desatualizado: este projeto está na %s, e a última publicada é a %s. Para atualizar, na pasta do projeto: %s (ele mostra o que muda e pergunta antes de gravar)\n' "${proj}" "${maior}" "${cmd}"
  else
    printf '⚠️ SDD Open desatualizado: este projeto está na %s, e a última publicada é a %s. Para atualizar: baixe a %s em https://github.com/robertodiasduarte/sdd-open/releases/tag/%s%s e rode, na pasta do projeto, bash %s/bin/sdd-open.sh upgrade (ele mostra o que muda e pergunta antes de gravar)\n' "${proj}" "${maior}" "${maior}" "${maior}" "${EXTRAIR}" "${PKG_DIR}"
  fi
fi

# ── 3. A cópia da skill ────────────────────────────────────────────────────────────────────────────
versao_de() { # $1 = SKILL.md → a version: do frontmatter, só no formato X.Y.Z
  [ -f "${1}" ] || return 0
  tr -d '\r' < "${1}" 2>/dev/null | sed -n '1,30 s/^  version: "\([0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)"$/\1/p' | head -1
}
if [ -n "${SKILL}" ] && [ -n "${VSKILL}" ]; then
  vproj="$(versao_de "${RAIZ}/.agents/skills/${SKILL}/SKILL.md")"
  if [ -n "${vproj}" ] && [ "${vproj}" != "${VSKILL}" ]; then
    gerada=""
    for g in .claude/skills .cursor/skills; do
      [ "$(versao_de "${RAIZ}/${g}/${SKILL}/SKILL.md")" = "${VSKILL}" ] && gerada=1
    done
    if [ -n "${gerada}" ]; then
      conserto="bash ${PKG}/bin/sdd-open.sh sync, e abra uma conversa nova com o agente"
    else
      conserto="peça /sdd-checar-ambiente: ela mostra onde está a outra cópia e como tirá-la"
    fi
    printf '⚠️ A %s que o agente carregou é a v%s, mas a deste projeto é a v%s. Para usar a do projeto: %s\n' \
      "${SKILL}" "${VSKILL}" "${vproj}" "${conserto}"
  fi
fi

# ── 4. O cartão de retomada (F78 s2) ───────────────────────────────────────────────────────────────
FASE_CARTAO=""
case "${SKILL}" in
  sdd-brainstorm|sdd-define|sdd-ux-review|sdd-design|sdd-build|sdd-release) FASE_CARTAO="${SKILL#sdd-}" ;;
esac
if [ -n "${FASE_CARTAO}" ] && [ -f "${BIN}/cartao.sh" ]; then
  # só a saída de um exit 0: um cartao.sh de antes não conhece --abrindo, sai 64 e a abertura fica calada (LM-085)
  if cartao="$(bash "${BIN}/cartao.sh" --abrindo "${FASE_CARTAO}" --raiz "${RAIZ}" </dev/null 2>/dev/null)" \
     && [ -n "${cartao}" ]; then
    printf '%s\n' "${cartao}"
  fi
fi
exit 0
