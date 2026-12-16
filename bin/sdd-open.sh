#!/usr/bin/env bash
# sdd-open.sh — instala e mantém o SDD Open num projeto.
#
#   bash <pacote>/bin/sdd-open.sh init  [--vendors a,b,c] [--yes] [--dry-run]
#   bash <pacote>/bin/sdd-open.sh sync  [--vendors a,b,c] [--yes] [--dry-run] [--check]
#   bash <pacote>/bin/sdd-open.sh doctor
#   bash <pacote novo>/bin/sdd-open.sh upgrade [--de <pasta|tag>] [--yes] [--dry-run] [--verbose]
#   bash <pacote>/bin/sdd-open.sh verificar
#
# Fonte única: .agents/skills/sdd-*/ (o que você edita). Adaptadores por vendor são CÓPIAS
# marcadas "sdd-open:generated" — sync as reescreve. sdd/ é território do usuário: sync nunca
# escreve lá.
#
# Vendors: claude (cobre também Grok Build e GLM via Claude Code) · codex · gemini · cursor · kimi
#
# ⚠️ bash 3.2 · sem declare -A · ${VAR} com chaves antes de não-ASCII · exit medido sem pipe.

set -uo pipefail

PKG="$(cd "$(dirname "${0}")/.." && pwd -P)"
# F16: o Python que roda vira python3 (no Windows, python ou py -3); sem a biblioteca, vale a guarda de antes.
if [ -f "${PKG}/sdd/bin/lib/python.sh" ]; then . "${PKG}/sdd/bin/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi   # F16W2: sem a biblioteca, ao menos o UTF-8
. "${PKG}/bin/lib/say.sh"
. "${PKG}/bin/lib/vendors.sh"
. "${PKG}/bin/lib/merge.sh"
. "${PKG}/bin/lib/plan.sh"
. "${PKG}/bin/lib/versao.sh"
. "${PKG}/bin/lib/assinatura.sh"
# F74: sem a biblioteca, nada é código-fonte (o verificar segue como antes)
if [ -f "${PKG}/sdd/bin/lib/codigo-fonte.sh" ]; then . "${PKG}/sdd/bin/lib/codigo-fonte.sh"
else eh_codigo_fonte() { return 1; }; fi

MARCA='sdd-open:generated'
VERBO="${1:-}"; [ $# -gt 0 ] && shift
VENDORS_ARG=""; ASSUME_YES=0; DRY_RUN=0; CHECK=0; VERBOSE=0; DE_ARG=""

ajuda() {
  cat <<'TXT'
sdd-open — Spec-Driven Development agnóstico de agente

  init    prepara o projeto: sdd/, .agents/skills/, AGENTS.md e os adaptadores do seu agente; antes,
          confere a assinatura do pacote como o upgrade
  sync    regenera os adaptadores a partir de .agents/skills/ (sdd/ nunca é tocado)
  doctor  mostra o que está instalado, o que cada agente vai enxergar e se saiu versão nova
  verificar confere se os arquivos do SDD Open neste projeto são iguais aos da versão publicada que ele tem:
          baixa essa versão, confere a assinatura com o gh e compara; não muda nenhum arquivo seu
  upgrade atualiza o projeto para a versão deste pacote: copia o que é do pacote e você não editou,
          lista o que você editou (com a versão nova ao lado) e não commita nada; antes, confere a
          assinatura do pacote na Release (com o gh) e sai 2, sem escrever nada, se ela reprova

  --vendors claude,codex,gemini,cursor,kimi   quais agentes preparar (init) ou regenerar (sync)
  --dry-run                                   mostra o plano e não escreve nada
  --yes                                       aplica sem perguntar
  --check                                     (sync) só verifica se os adaptadores estão em dia
  --verbose                                   lista também o que já está correto
  --de <pasta|tag>                            (upgrade) o pacote da versão que o projeto tem, quando ele não
                                              tem o registro sdd/open-instalado.txt (instalado antes da v2.17.0)

Exemplos:
  bash sdd-open/bin/sdd-open.sh init --vendors codex
  bash sdd-open/bin/sdd-open.sh sync --check
  bash sdd-open/bin/sdd-open.sh upgrade --dry-run
TXT
}

while [ $# -gt 0 ]; do
  case "${1}" in
    --vendors) VENDORS_ARG="${2:-}"; shift 2 ;;
    --vendors=*) VENDORS_ARG="${1#--vendors=}"; shift ;;
    --yes|-y) ASSUME_YES=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --check) CHECK=1; shift ;;
    --verbose|-v) VERBOSE=1; shift ;;
    --de) [ $# -ge 2 ] || die "--de sem valor" "use --de <pasta do pacote antigo> ou --de <tag, ex.: v2.12.1>" 64
          DE_ARG="${2}"; shift 2 ;;
    --de=*) DE_ARG="${1#--de=}"; shift ;;
    -h|--help) ajuda; exit 0 ;;
    *) die "opção desconhecida: ${1}" "rode sem argumentos para ver a ajuda" 64 ;;
  esac
done

case "${VERBO}" in
  ""|help|-h|--help) ajuda; exit 0 ;;
  init|sync|doctor|upgrade|verificar) : ;;
  *) die "verbo desconhecido: ${VERBO}" "use init, sync, doctor, upgrade ou verificar (rode sem argumentos para a ajuda)" 64 ;;
esac

# ── pré-condições (antes de qualquer escrita) ──────────────────────────────────
BASH_MAJOR="${SDD_OPEN_BASH_VERSINFO:-${BASH_VERSINFO[0]}}"   # SDD_OPEN_BASH_VERSINFO = costura de teste
BASH_MINOR="${BASH_VERSINFO[1]:-0}"
if [ "${BASH_MAJOR}" -lt 3 ] || { [ "${BASH_MAJOR}" -eq 3 ] && [ "${BASH_MINOR}" -lt 2 ]; }; then
  die "bash 3.2 ou superior é necessário (encontrado ${BASH_MAJOR}.${BASH_MINOR})" \
      "no Windows use Git Bash ou WSL; no Linux instale o pacote bash" 64
fi

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" \
  || die "este comando precisa de um repositório git" \
         "rode 'git init' aqui, ou entre na pasta do seu projeto" 64

[ -w "${ROOT}" ] || die "sem permissão de escrita em ${ROOT}" \
                        "verifique o dono e as permissões da pasta (ls -ld '${ROOT}')" 1

# ── vendors ────────────────────────────────────────────────────────────────────
config_vendors() { # lê vendors: de sdd/config.yaml, se houver
  [ -f "${ROOT}/sdd/config.yaml" ] || return 0
  sed -n 's/^vendors:[[:space:]]*//p' "${ROOT}/sdd/config.yaml" | head -1 | tr -d '[]" '
}

VENDORS=""
if [ -n "${VENDORS_ARG}" ]; then
  lista="${VENDORS_ARG}"
elif [ "${VERBO}" != "init" ]; then
  lista="$(config_vendors)"
else
  lista=""
fi
if [ -n "${lista}" ]; then
  invalidos=""
  for v in $(vendores_da_lista "${lista}"); do
    case "${v}" in
      __INVALIDO__*) invalidos="${invalidos} ${v#__INVALIDO__}" ;;
      *) VENDORS="${VENDORS} ${v}" ;;
    esac
  done
  [ -z "${invalidos}" ] || die "vendor desconhecido:${invalidos}" \
    "use um ou mais de: ${VENDORS_SUPORTADOS} (separados por vírgula)" 64
fi
if [ "${VERBO}" = "init" ] && [ -z "${VENDORS}" ]; then
  die "init precisa saber para quais agentes preparar o projeto" \
      "passe --vendors com um ou mais de: ${VENDORS_SUPORTADOS}" 64
fi
# sync com o conjunto de vendors VAZIO degradava em silêncio (kimi R1, review pré-release): a lista
# do AGENTS.md saía vazia, nenhum adaptador era conferido e o --check seguinte dizia EM DIA.
if [ "${VERBO}" = "sync" ] && [ -z "${VENDORS}" ]; then
  die "sync não sabe para quais agentes sincronizar: sem --vendors e sem a linha 'vendors:' em sdd/config.yaml" \
      "passe --vendors com um ou mais de: ${VENDORS_SUPORTADOS} — ou restaure a linha 'vendors: <lista>' em sdd/config.yaml (init a grava)" 64
fi

# init repetido (sdd/ já existe): os vendors passam a ser a UNIÃO dos já configurados com os
# pedidos agora — o bloco do AGENTS.md e o config saem coerentes (avaliador, ciclo 1).
if [ "${VERBO}" = "init" ] && [ -f "${ROOT}/sdd/config.yaml" ]; then
  atuais="$(config_vendors)"
  # tr, não paste: sem o paste no PATH a lista esvaziava em silêncio e o init terminava INSTALADO sem vendor.
  VENDORS=" $(printf '%s\n%s\n' "$(printf '%s' "${atuais}" | tr ',' '\n')" "$(printf '%s' "${VENDORS}" | tr ' ' '\n')" | grep -v '^$' | awk '!seen[$0]++' | tr '\n' ' ')"
  VENDORS="${VENDORS% }"
fi

vendor_pedido() { case " ${VENDORS} " in *" ${1} "*) return 0 ;; *) return 1 ;; esac; }

# ── fonte das skills ───────────────────────────────────────────────────────────
# init copia do pacote para o projeto; sync parte do que está no projeto (é o que o usuário edita).
FONTE_SKILLS="${ROOT}/.agents/skills"
[ "${VERBO}" = "init" ] && FONTE_PKG_SKILLS="${PKG}/.agents/skills"

skills_da_fonte() { # imprime os nomes das skills do pacote (sdd-* e a ux-review-builder) presentes na fonte indicada
  local base="${1}" d
  for d in "${base}"/sdd-*/ "${base}"/ux-review-builder/; do
    [ -d "${d}" ] || continue
    basename "${d}"
  done
}

# ── cabeçalho GENERATED ────────────────────────────────────────────────────────
# Cada cópia carrega 2 linhas com o token sdd-open:generated, na sintaxe de comentário da
# linguagem do arquivo — um .py com cabeçalho HTML deixava de compilar. O formato vem de UMA
# tabela (perfil_arquivo): o escritor renderiza a partir dela e o verificador do --check lê o
# verificador dela. "Em dia" = igual byte a byte ao que o escritor renderiza agora.
# .json e binários (imagem, fonte, pdf, zip, ou qualquer arquivo com byte NUL) não têm comentário:
# a cópia sai sem cabeçalho, idêntica à fonte.

# F16W2: no Git Bash do Windows cada processo (e cada $(…), um fork) custa 10 a 20 ms, e o init copia ~600 arquivos.
# As funções por arquivo usam builtins do bash em locale C (bytes, como o tr e o head de antes) e devolvem o
# resultado em variável global, sem $(…); a regra de cada uma não mudou (tests/test_f16w2_processos.py renderiza o
# pacote inteiro com a versão de antes e a de agora e compara byte a byte).
extensao_de() { # $1=caminho → EXT_DE = extensão minúscula (só ASCII, como o tr em locale C) do basename, ou vazio
  local LC_ALL=C b="${1##*/}" e o="" c p U=ABCDEFGHIJKLMNOPQRSTUVWXYZ L=abcdefghijklmnopqrstuvwxyz
  EXT_DE=""
  case "${b}" in *.*) e="${b##*.}" ;; *) return 0 ;; esac
  while [ -n "${e}" ]; do
    c="${e:0:1}"; e="${e:1}"
    case "${c}" in [ABCDEFGHIJKLMNOPQRSTUVWXYZ]) p="${U%%"${c}"*}"; c="${L:${#p}:1}" ;; esac
    o="${o}${c}"
  done
  EXT_DE="${o}"
}
extensao() { extensao_de "${1}"; printf '%s\n' "${EXT_DE}"; }   # $1=caminho → extensão minúscula, ou vazio

tem_bom() { local LC_ALL=C h=""; IFS= read -r -n 3 h < "${1}" 2>/dev/null; [ "${h}" = $'\xef\xbb\xbf' ]; }   # BOM UTF-8 no byte 0
sem_bom() { if tem_bom "${1}"; then tail -c +4 "${1}"; else cat "${1}"; fi; }

# 0 quando há byte NUL: o read com delimitador NUL só sai 0 se achar um antes do fim do arquivo.
eh_binario() { local LC_ALL=C x; IFS= read -r -d '' x < "${1}" 2>/dev/null; }

eh_coding_py() { # $1=linha → 0 se é declaração de encoding do PEP 263 (# … coding: x / coding=x)
  # Regex do próprio PEP 263: sem nome de encoding (`# coding:` sozinho) não é declaração.
  local re='^[[:space:]]*#.*coding[:=][[:space:]]*[-_.a-zA-Z0-9]+'
  [[ "${1}" =~ ${re} ]]
}

# ÚNICA tabela do formato das cópias. Extensão de código decide o estilo; md e desconhecidas
# olham a linha 1 (frontmatter `---` ou shebang). As linhas lidas vêm sem BOM e sem \r (Windows).
# <manter> = quantas linhas do topo a linguagem exige que fiquem no topo: shebang, frontmatter e,
# no .py, a declaração de encoding (PEP 263: só vale na linha 1 ou 2). O cabeçalho entra depois delas.
perfil_arquivo() { # $1=fonte → "<estilo> <manter> <verificador> <bom>"
  perfil_calcula "${1}"
  printf '%s %s %s %s\n' "${P_ESTILO}" "${P_MANTER}" "${P_VERIF}" "${P_BOM}"
}
perfil_calcula() { # $1=fonte → P_ESTILO P_MANTER P_VERIF P_BOM (sem subshell: F16W2)
  # Bytes, não caracteres: num terminal UTF-8, uma fonte Latin-1 fazia o tr recusar a linha e o regex
  # do bash não casar — a cópia mudava conforme o locale de quem roda. C só dentro desta função.
  local LC_ALL=C; export LC_ALL
  local l1="" l2="" t1 n resto ext estilo="" verif="-" manter=0 bom=0
  tem_bom "${1}" && bom=1
  # 1ª e 2ª linhas pelo read (o BOM sai do começo; \r sai como no tr -d de antes)
  { IFS= read -r l1 || :; IFS= read -r l2 || :; } < "${1}" 2>/dev/null
  [ "${bom}" = 1 ] && l1="${l1#$'\xef\xbb\xbf'}"
  l1="${l1//$'\r'/}"; l2="${l2//$'\r'/}"
  extensao_de "${1}"; ext="${EXT_DE}"
  case "${ext}" in
    py)             estilo=hash;  verif=python ;;
    rb)             estilo=hash;  verif=ruby ;;
    sh|bash)        estilo=hash;  verif=bash ;;
    yaml|yml|toml|ps1|psm1) estilo=hash ;;
    js|mjs|cjs)     estilo=slash; verif=node ;;
    ts)             estilo=slash ;;
    css)            estilo=block ;;
    sql)            estilo=dash ;;
    json)           estilo=none;  verif=json ;;
    xml|svg)        estilo=html;  verif=xml ;;
    png|jpg|jpeg|gif|webp|ico|pdf|zip|gz|tgz|woff|woff2|ttf|otf) estilo=none ;;
  esac
  # Qualquer arquivo com byte NUL é binário para o cabeçalho, mesmo com extensão conhecida (XML em
  # UTF-16, por exemplo): cópia byte a byte. O verificador da extensão continua valendo.
  if [ "${estilo}" != "none" ] && eh_binario "${1}"; then estilo=none; fi
  case "${l1}" in
    '#!'*) manter=1; [ -n "${estilo}" ] || estilo=hash
           # bash -n só julga bash/sh: um .sh com #!/bin/zsh não pode ser acusado de não compilar.
           if [ "${verif}" = "bash" ]; then
             case "${l1}" in *bash*|*/sh|*/sh\ *|*' sh'|*' sh '*) : ;; *) verif="-" ;; esac
           fi ;;
  esac
  # PEP 263: a declaração de encoding vale na linha 1, ou na 2 quando a linha 1 é só comentário
  # (shebang incluso) ou vazia. Onde valer, ela e o que vem antes dela ficam no topo. O magic comment
  # do Ruby (`# encoding:`/`# coding:`) tem a mesma regra de posição e o mesmo regex casa os dois.
  if [ "${ext}" = "py" ] || [ "${ext}" = "rb" ]; then
    t1="${l1#"${l1%%[![:space:]]*}"}"
    if eh_coding_py "${l1}"; then manter=1
    else case "${t1}" in ''|'#'*) eh_coding_py "${l2}" && manter=2 ;; esac; fi
  fi
  # CSS: o @charset só é reconhecido nos primeiros bytes do arquivo. Se a linha dele continua com
  # conteúdo (um comentário aberto, por exemplo), não há ponto seguro: cópia byte a byte.
  if [ "${ext}" = "css" ]; then
    case "${l1}" in
      '@charset'*';'*)
        resto="${l1#*;}"; resto="${resto#"${resto%%[![:space:]]*}"}"
        if [ -n "${resto}" ]; then estilo=none; else manter=1; fi ;;
      '@charset'*) estilo=none ;;
    esac
  fi
  if [ -z "${estilo}" ]; then
    if [ "${l1}" = "---" ]; then estilo=hash; manter=1; else estilo=html; fi
  fi
  # XML (svg, plist, xsd…): a declaração <?xml ?> só vale no início — o comentário entra na linha
  # seguinte ao "?>" que a fecha (que pode estar adiante). Se a linha do "?>" continua com conteúdo
  # (<root><![CDATA[ …), não há ponto seguro para o comentário: cópia byte a byte, sem cabeçalho.
  if [ "${estilo}" = "html" ]; then
    case "${l1}" in
      '<?xml'*)
        n="$(sem_bom "${1}" | awk '/\?>/ {print NR; exit}')"
        if [ -n "${n}" ]; then
          resto="$(sem_bom "${1}" | sed -n "${n}p" | tr -d '\r')"; resto="${resto#*\?>}"
          resto="${resto#"${resto%%[![:space:]]*}"}"
          if [ -n "${resto}" ]; then estilo=none; else manter="${n}"; fi
        fi ;;
    esac
  fi
  P_ESTILO="${estilo}"; P_MANTER="${manter}"; P_VERIF="${verif}"; P_BOM="${bom}"
}

linha_marca() { # $1=estilo $2=texto (o caminho vem do disco: o que fecharia o comentário é desarmado)
  # Cabeçalho 100% ASCII, inclusive o caminho: byte fora de ASCII vira '?'. Um .py com
  # `# coding: ascii` numa pasta com acento deixava de compilar pela cópia (V5-R1@codex).
  local LC_ALL=C t="${2}"; t="${t//[^ -~]/?}"   # sem tr (F16W2): em locale C, byte a byte como antes
  # Contrabarra também vira '?': com `# coding: unicode_escape`, um \n do caminho viraria quebra de linha
  # e o resto do comentário, código (R2@codex, volta 7).
  t="${t//\\/?}"
  case "${1}" in
    hash)  t="${t//coding:/coding :}"; t="${t//coding=/coding =}"   # caminho não vira declaração PEP 263
           printf '# %s\n' "${t}" ;;
    slash) printf '// %s\n' "${t}" ;;
    block) while :; do case "${t}" in *'*/'*) t="${t//\*\//* /}" ;; *) break ;; esac; done
           printf '/* %s */\n' "${t}" ;;
    dash)  printf -- '-- %s\n' "${t}" ;;
    html)  while :; do case "${t}" in *--*) t="${t//--/- -}" ;; *) break ;; esac; done   # XML proíbe -- em comentário
           printf '<!-- %s -->\n' "${t}" ;;
  esac
}

renderizar_gerado() { # $1=fonte $2=skill $3=arquivo-relativo [$4=prefixo da fonte] → conteúdo exato da cópia no stdout
  local LC_ALL=C; export LC_ALL   # idem perfil_arquivo: o caminho e as linhas mantidas são bytes
  local estilo manter bom
  # Prefixo default: a skill do projeto. Os adaptadores de hook vêm de bin/adapters/<vendor>/ do PACOTE —
  # caminho que não existe no projeto, por isso o cabeçalho diz de onde ele vem.
  local prefixo="${4:-.agents/skills}" sufixo=""
  [ -n "${4:-}" ] && sufixo=" (pacote sdd-open)"
  perfil_calcula "${1}"; estilo="${P_ESTILO}"; manter="${P_MANTER}"; bom="${P_BOM}"
  if [ "${estilo}" = "none" ]; then cat "${1}"; return; fi
  [ "${bom}" = "1" ] && printf '\357\273\277'
  # printf '%s\n' garante o \n depois das linhas mantidas mesmo num arquivo sem \n final.
  if [ "${manter}" -gt 0 ]; then
    if [ "${bom}" = "1" ]; then printf '%s\n' "$(tail -c +4 "${1}" | head -n "${manter}")"
    else printf '%s\n' "$(head -n "${manter}" "${1}")"; fi
  fi
  # O caminho vem do disco e entra num comentário de outra linguagem: só [A-Za-z0-9._/-] passa, o resto vira
  # '?'. Um codec da fonte (utf-7, unicode_escape) ou um fechador de comentário no nome não vira código (V8-R1).
  local caminho="${prefixo}/${2}/${3}"; caminho="${caminho//[^A-Za-z0-9._\/-]/?}"
  linha_marca "${estilo}" "${MARCA} - fonte: ${caminho}${sufixo}"
  linha_marca "${estilo}" "${MARCA} - sync reescreve este arquivo; edite a fonte e rode sync"
  if [ "${bom}" = "1" ]; then tail -c +4 "${1}" | tail -n +"$((manter + 1))"
  elif [ "${manter}" = 0 ]; then cat "${1}"
  else tail -n +"$((manter + 1))" "${1}"; fi
}

mesmo_bit_x() { local a=0 b=0; [ -x "${1}" ] && a=1; [ -x "${2}" ] && b=1; [ "${a}" = "${b}" ]; }

escrever_gerado() { # $1=fonte $2=destino $3=skill $4=arquivo-relativo [$5=prefixo da fonte]
  local fonte="${1}" dest="${2}" existia=""
  [ -d "${dest%/*}" ] || mkdir -p "${dest%/*}" || return 1
  [ -e "${dest}" ] && existia=1
  renderizar_gerado "${fonte}" "${3}" "${4}" "${5:-}" > "${dest}" || return 1
  # Shebang preservado só serve para ./script se o bit de execução vier junto. Sem bit na fonte, o chmod a-x só
  # na cópia que já existia (a nova nasce sem bit nenhum): um processo a menos por arquivo no init (F16W2).
  if [ -x "${fonte}" ]; then chmod +x "${dest}" || return 1
  elif [ -n "${existia}" ]; then chmod a-x "${dest}" || return 1; fi
}

# Sob pipefail, o cmp -s só fecha o pipe cedo (SIGPIPE no render) quando JÁ achou diferença, então o
# resultado continua certo. Mas o printf do render escreveria "write error: Broken pipe" no terminal, 1 linha
# por cópia divergente (avaliador ciclo 6: 40–80 linhas no 1º sync pós-upgrade). O stderr desse render é
# descartado: ele só compara. A escrita de verdade (escrever_gerado) não passa por pipe e mostra os erros reais.
gerado_em_dia() { # $1=fonte $2=destino $3=skill $4=arquivo-relativo [$5=prefixo] → 0 se idêntico ao render atual
  [ -f "${2}" ] || return 1
  renderizar_gerado "${1}" "${3}" "${4}" "${5:-}" 2>/dev/null | cmp -s - "${2}" || return 1
  mesmo_bit_x "${1}" "${2}"
}

# Verificador de sintaxe do --check, sem efeito colateral (compile() não grava __pycache__). O python
# roda com -I (isolado): sem o diretório atual no sys.path, um json.py ou xml/ do projeto não é importado
# nem executado pelo --check (R2@codex, volta 6). Pelo mesmo motivo node e ruby rodam sem NODE_OPTIONS/RUBYOPT:
# um --require herdado (o Yarn PnP usa) faria o node --check executar módulo do projeto (R1@codex, volta 7).
compila() { # $1=arquivo $2=verificador do perfil → 0 compila · 1 não compila · 2 sem verificador
  case "${2}" in
    python) sdd_python_pronto || return 2
            python3 -I -c 'import sys; compile(open(sys.argv[1],"rb").read(), sys.argv[1], "exec")' "${1}" >/dev/null 2>&1 || return 1 ;;
    bash)   bash -n "${1}" >/dev/null 2>&1 || return 1 ;;
    node)   command -v node >/dev/null 2>&1 || return 2
            env -u NODE_OPTIONS node --check "${1}" >/dev/null 2>&1 || return 1 ;;
    ruby)   command -v ruby >/dev/null 2>&1 || return 2
            env -u RUBYOPT ruby -c "${1}" >/dev/null 2>&1 || return 1 ;;
    json)   if command -v jq >/dev/null 2>&1; then jq empty "${1}" >/dev/null 2>&1 || return 1
            elif sdd_python_pronto; then python3 -I -m json.tool "${1}" >/dev/null 2>&1 || return 1
            else return 2; fi ;;
    xml)    sdd_python_pronto || return 2
            python3 -I -c 'import sys, xml.etree.ElementTree as E; E.parse(sys.argv[1])' "${1}" >/dev/null 2>&1 || return 1 ;;
    *)      return 2 ;;
  esac
  return 0
}

nome_verificador() { # $1=verificador do perfil → o comando que a pessoa roda à mão
  case "${1}" in python) printf 'python3' ;; bash) printf 'bash -n' ;; node) printf 'node --check' ;; json) printf 'jq (ou python3 -m json.tool)' ;; xml) printf 'python3 (xml)' ;; ruby) printf 'ruby -c' ;; esac
}

# ── plano ──────────────────────────────────────────────────────────────────────
plano_reset
declare_alvos_skills() { # $1=diretório destino (.claude/skills | .cursor/skills) $2=modo plan|apply|check
  local destdir="${1}" modo="${2}" skill f rel dest alvo _estilo _manter verif _bom rc
  for skill in $(skills_da_fonte "${FONTE_SKILLS}"); do
    while IFS= read -r f; do
      [ -n "${f}" ] || continue
      rel="${f#${FONTE_SKILLS}/${skill}/}"
      dest="${ROOT}/${destdir}/${skill}/${rel}"
      alvo="${destdir}/${skill}/${rel}"
      case "${modo}" in
        plan)  if gerado_em_dia "${f}" "${dest}" "${skill}" "${rel}"; then plano_estado "${alvo}" emdia
               elif [ -e "${dest}" ]; then plano_estado "${alvo}" atualizar
               else plano_estado "${alvo}" novo; fi ;;
        apply) gerado_em_dia "${f}" "${dest}" "${skill}" "${rel}" || escrever_gerado "${f}" "${dest}" "${skill}" "${rel}" || return 1 ;;
        check)
          if [ ! -e "${dest}" ]; then
            printf '%s (ausente: rode sync)\n' "${alvo}"; DIVERGENTES=$((DIVERGENTES + 1))
          elif ! gerado_em_dia "${f}" "${dest}" "${skill}" "${rel}"; then
            printf '%s (desatualizado: rode sync)\n' "${alvo}"; DIVERGENTES=$((DIVERGENTES + 1))
          else
            # Em dia byte a byte. O verificador ainda pode achar a cópia quebrada: ou a fonte já
            # nasce quebrada (o autor conserta) ou o render está errado (bug do sdd-open).
            read -r _estilo _manter verif _bom <<PERFIL
$(perfil_arquivo "${f}")
PERFIL
            compila "${dest}" "${verif}"; rc=$?
            if [ "${rc}" = "1" ]; then
              if compila "${f}" "${verif}"; then
                printf '%s (a cópia gerada não compila com %s, mas a fonte compila: bug do sdd-open — abra uma issue)\n' "${alvo}" "$(nome_verificador "${verif}")"
              else
                printf '%s (a fonte .agents/skills/%s/%s não compila com %s: corrija a fonte; sync não resolve)\n' "${alvo}" "${skill}" "${rel}" "$(nome_verificador "${verif}")"
              fi
              DIVERGENTES=$((DIVERGENTES + 1))
            elif [ "${rc}" = "2" ] && [ "${verif}" != "-" ]; then
              detalhe "sem $(nome_verificador "${verif}" | cut -d' ' -f1): ${alvo} conferido só byte a byte"
            fi
          fi ;;
      esac
    done <<EOF
$(find "${FONTE_SKILLS}/${skill}" -type f 2>/dev/null | sort)
EOF
  done
}

# Adaptadores de hook do vendor (bin/adapters/<vendor>/* do PACOTE, no init e no sync): cópias em <destdir>
# com o mesmo cabeçalho sdd-open:generated. O nome da ferramenta do vendor mora só nesses arquivos e no gerado.
declare_alvos_adaptadores() { # $1=vendor $2=diretório destino (.claude/hooks) $3=modo plan|apply|check
  local vendor="${1}" destdir="${2}" modo="${3}" f rel dest alvo _estilo _manter verif _bom rc
  for f in "${PKG}/bin/adapters/${vendor}"/*; do
    [ -f "${f}" ] || continue
    rel="$(basename "${f}")"; dest="${ROOT}/${destdir}/${rel}"; alvo="${destdir}/${rel}"
    case "${modo}" in
      plan)  if gerado_em_dia "${f}" "${dest}" "${vendor}" "${rel}" bin/adapters; then plano_estado "${alvo}" emdia
             elif [ -e "${dest}" ]; then plano_estado "${alvo}" atualizar
             else plano_estado "${alvo}" novo; fi ;;
      apply) gerado_em_dia "${f}" "${dest}" "${vendor}" "${rel}" bin/adapters \
               || escrever_gerado "${f}" "${dest}" "${vendor}" "${rel}" bin/adapters || return 1 ;;
      check)
        if [ ! -e "${dest}" ]; then
          printf '%s (ausente: rode sync)\n' "${alvo}"; DIVERGENTES=$((DIVERGENTES + 1))
        elif ! gerado_em_dia "${f}" "${dest}" "${vendor}" "${rel}" bin/adapters; then
          printf '%s (desatualizado: rode sync)\n' "${alvo}"; DIVERGENTES=$((DIVERGENTES + 1))
        else
          read -r _estilo _manter verif _bom <<PERFIL
$(perfil_arquivo "${f}")
PERFIL
          compila "${dest}" "${verif}"; rc=$?
          if [ "${rc}" = "1" ]; then
            printf '%s (a cópia gerada não compila com %s; a fonte é bin/adapters/%s/%s do pacote — abra uma issue)\n' \
              "${alvo}" "$(nome_verificador "${verif}")" "${vendor}" "${rel}"
            DIVERGENTES=$((DIVERGENTES + 1))
          fi
        fi ;;
    esac
  done
}

CORPO_AGENTS="$(mktemp)"; trap 'rm -f "${CORPO_AGENTS}"' EXIT
# F18/F20: a linha {{SEGURANCA}} do template vira as regras de maior risco da stack do projeto, lidas do catálogo do
# PACOTE pelo leitor das fichas (seguranca-varredura.sh --agents), mais o ponteiro para a sdd-seguranca. Sem Python,
# sem o catálogo ou com o leitor falhando, fica só o ponteiro, e o ⚠️ diz por quê (o caminho reserva nunca é calado).
SEG_PONTEIRO='- Antes de construir, rode `bash sdd/bin/seguranca-varredura.sh --regras` e siga as regras de segurança da stack deste projeto; a skill `sdd-seguranca` explica cada uma, tem a lista de conferência antes de publicar e o modo incidente (chave vazou, tabela ficou aberta).'
gerar_corpo_agents() {
  local regras motivo="" cat_pkg="${PKG}/.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md"
  regras="$(mktemp)"
  if [ ! -f "${cat_pkg}" ]; then motivo="o catálogo da sdd-seguranca não está no pacote"
  # Sem `2>/dev/null`: o sdd_python_pronto diz a causa uma vez por processo; calada aqui, ela sumiria do doctor e do
  # die dos adaptadores que vêm depois (raio de impacto da F18/F20).
  elif ! sdd_python_pronto; then motivo="sem Python 3.9 para ler o catálogo"
  elif ! bash "${PKG}/sdd/bin/seguranca-varredura.sh" --agents --raiz "${ROOT}" --catalogo "${cat_pkg}" > "${regras}" 2>"${regras}.err" \
       || ! grep -q . "${regras}"; then
    # a causa que o leitor deu (slot inválido, catálogo ilegível), não um "falhou" genérico
    motivo="o leitor do catálogo falhou: $(sed -n 's/^🛑 seguranca-varredura: //p' "${regras}.err" | head -1)"
  fi
  rm -f "${regras}.err"
  if [ -n "${motivo}" ]; then
    printf '%s\n' "${SEG_PONTEIRO}" > "${regras}"
    warn "AGENTS.md: regras de segurança da stack fora (${motivo}) — o ponteiro para a sdd-seguranca ficou"
  fi
  local qualidade; qualidade="$(mktemp)"
  gerar_qualidade_agents "${qualidade}"
  sed -e "s|{{VENDORS}}|$(printf '%s' "${VENDORS}" | sed 's/^ *//; s/ /, /g')|g" \
      -e '/^{{SEGURANCA}}$/{' -e "r ${regras}" -e 'd' -e '}' \
      -e '/^{{QUALIDADE}}$/{' -e "r ${qualidade}" -e 'd' -e '}' "${PKG}/AGENTS.md.tmpl" > "${CORPO_AGENTS}"
  rm -f "${regras}" "${qualidade}"
}

# F30: a linha {{QUALIDADE}} do template vira as regras de qualidade (as gerais e as da stack do projeto), lidas do
# catálogo do PACOTE pelo único leitor dele (qualidade-regras.sh --agents), mais o ponteiro. No mesmo molde da
# segurança: sem Python, sem o catálogo ou com o leitor falhando, fica só o ponteiro, e o ⚠️ diz por quê.
QUA_PONTEIRO='- Antes de cada tarefa, rode `bash sdd/bin/qualidade-regras.sh --regras` e siga as regras de qualidade da stack deste projeto; o lint e a checagem de tipos do projeto (`project.lint_cmd` e `project.typecheck_cmd` em `sdd/config.yaml`) conferem o que dá para medir.'
gerar_qualidade_agents() { # $1 = arquivo de saída com as linhas do bloco
  local saida="${1}" motivo="" cat_pkg="${PKG}/.agents/skills/sdd-build/web/references/CATALOGO_QUALIDADE.md"
  if [ ! -f "${cat_pkg}" ]; then motivo="o catálogo de qualidade da sdd-build não está no pacote"
  elif ! sdd_python_pronto; then motivo="sem Python 3.9 para ler o catálogo"   # sem 2>/dev/null (LM-019)
  elif ! bash "${PKG}/sdd/bin/qualidade-regras.sh" --agents --raiz "${ROOT}" --catalogo "${cat_pkg}" > "${saida}" 2>"${saida}.err" \
       || ! grep -q . "${saida}"; then
    motivo="o leitor do catálogo falhou: $(sed -n 's/^🛑 qualidade-regras: //p' "${saida}.err" | head -1)"
  fi
  rm -f "${saida}.err"
  if [ -n "${motivo}" ]; then
    printf '%s\n' "${QUA_PONTEIRO}" > "${saida}"
    warn "AGENTS.md: regras de qualidade da stack fora (${motivo}) — o ponteiro para as regras de qualidade ficou"
  fi
}

agents_md_checar() { # valida marcadores sem escrever (mesmas regras do merge: linha inteira, 1 par, ordem)
  local dest="${ROOT}/AGENTS.md" n_abre n_fecha l_abre l_fecha
  [ -f "${dest}" ] || return 0
  n_abre=$(grep -cE "^${ABRE}"$'\r'"?\$" "${dest}" || true); n_fecha=$(grep -cE "^${FECHA}"$'\r'"?\$" "${dest}" || true)
  if [ "${n_abre}" -ne "${n_fecha}" ] || [ "${n_abre}" -gt 1 ]; then
    die "AGENTS.md: marcadores ${ABRE} desbalanceados ou duplicados (${n_abre} abertura, ${n_fecha} fechamento, contando só linhas inteiras)" \
        "deixe exatamente um par de marcadores, cada um sozinho na linha, e rode de novo — nada foi alterado" 65
  fi
  if [ "${n_abre}" -eq 1 ]; then
    l_abre=$(grep -nE "^${ABRE}"$'\r'"?\$" "${dest}" | cut -d: -f1); l_fecha=$(grep -nE "^${FECHA}"$'\r'"?\$" "${dest}" | cut -d: -f1)
    [ "${l_fecha}" -gt "${l_abre}" ] || die "AGENTS.md: marcador de fechamento (linha ${l_fecha}) não vem DEPOIS da abertura (linha ${l_abre})" \
        "corrija a ordem dos marcadores e rode de novo — nada foi alterado" 65
  fi
}

# Destinos que serão escritos precisam ser graváveis ANTES da primeira escrita (codex P2):
# a raiz gravável não prova que AGENTS.md ou .gemini/settings.json são.
# Escopado ao PLANO (kimi R2): só os destinos que este verbo, para estes vendors, escreveria —
# `.cursor/skills` somente-leitura não barra `init --vendors codex`; `sync` nunca toca sdd/config.yaml.
destinos_checar() {
  local d arquivos="AGENTS.md" dirs=""
  if [ "${VERBO}" = "init" ]; then arquivos="${arquivos} sdd/config.yaml"; dirs="${dirs} sdd .agents/skills"; fi
  vendor_pedido claude && { arquivos="${arquivos} CLAUDE.md .claude/settings.json"; dirs="${dirs} .claude/skills .claude/hooks"; }
  vendor_pedido cursor && dirs="${dirs} .cursor/skills"
  vendor_pedido gemini && { arquivos="${arquivos} GEMINI.md .gemini/settings.json"; dirs="${dirs} .gemini"; }
  for d in ${arquivos}; do
    [ -e "${ROOT}/${d}" ] && [ ! -w "${ROOT}/${d}" ] && die "sem permissão de escrita em ${d}" \
      "verifique o dono e as permissões (ls -l '${ROOT}/${d}') — nada foi alterado" 1
  done
  for d in ${dirs}; do
    [ -d "${ROOT}/${d}" ] && [ ! -w "${ROOT}/${d}" ] && die "sem permissão de escrita em ${d}/" \
      "verifique o dono e as permissões (ls -ld '${ROOT}/${d}') — nada foi alterado" 1
  done
  return 0
}

# Adaptadores ÓRFÃOS: skill que sumiu da fonte mas continua copiada no vendor. sync nunca
# apaga (território do usuário); sinaliza em --check e avisa no sync (kimi R2).
orfaos_listar() { # $1=destdir → imprime paths órfãos
  local destdir="${1}" d nome
  for d in "${ROOT}/${destdir}"/sdd-*/ "${ROOT}/${destdir}"/ux-review-builder/; do
    [ -d "${d}" ] || continue
    nome="$(basename "${d}")"
    [ -d "${FONTE_SKILLS}/${nome}" ] || printf '%s/%s (órfão: a fonte .agents/skills/ não tem mais esta skill)\n' "${destdir}" "${nome}"
  done
}

GEMINI_MD_CORPO='As instruções deste projeto estão em AGENTS.md (carregado via context.fileName em .gemini/settings.json).'
gemini_md_em_dia() { [ -f "${ROOT}/GEMINI.md" ] && [ "$(cat "${ROOT}/GEMINI.md")" = "${GEMINI_MD_CORPO}" ]; }

gemini_settings_checar() {
  local dest="${ROOT}/.gemini/settings.json" saida
  # python3 é pré-condição do adaptador gemini: checar ANTES de qualquer escrita (o DESIGN
  # promete "nada foi alterado"; o avaliador viu init escrever sdd/ e depois morrer — ciclo 2).
  sdd_python_pronto || die "o adaptador gemini precisa de python3 para editar .gemini/settings.json com segurança" \
    "instale python3 ou rode sem o vendor gemini — nada foi alterado" 64
  [ -f "${dest}" ] || return 0
  saida=$(python3 -I -c 'import json,sys; sys.stdout.reconfigure(encoding="utf-8", newline="\n")   # F16W2
try:
    json.load(open(sys.argv[1], encoding="utf-8"))
except json.JSONDecodeError as e:
    print(f"{e.lineno}: {e.msg}"); sys.exit(66)' "${dest}" 2>&1) || \
    die ".gemini/settings.json não é JSON válido (linha ${saida})" \
        "corrija ou renomeie o arquivo e rode de novo — nada foi alterado" 66
}

# .claude/settings.json: python3 é pré-condição do adaptador claude (guards e merge), checada ANTES de
# qualquer escrita, como no Gemini; JSON inválido também para tudo antes de escrever.
claude_settings_checar() {
  local dest="${ROOT}/.claude/settings.json" saida
  sdd_python_pronto || die "o adaptador claude precisa de python3 para editar .claude/settings.json com segurança e para os guards de .claude/hooks/" \
    "instale python3 ou rode sem o vendor claude — nada foi alterado" 64
  [ -f "${dest}" ] || return 0
  # Sintaxe E forma (topo objeto, hooks objeto, PreToolUse lista): o merge recusaria depois de sdd/, skills e
  # core.hooksPath já gravados, e "nada foi alterado" seria falso (avaliador do build, ciclo 1).
  saida=$(python3 -I -c 'import json,sys; sys.stdout.reconfigure(encoding="utf-8", newline="\n")   # F16W2
try:
    d = json.load(open(sys.argv[1], encoding="utf-8"))
except json.JSONDecodeError as e:
    print(f"{e.lineno}: {e.msg}"); sys.exit(66)
if not isinstance(d, dict):
    print("1: o topo do arquivo não é um objeto"); sys.exit(66)
h = d.get("hooks", {})
if not isinstance(h, dict):
    print("1: a chave hooks não é um objeto"); sys.exit(66)
if not isinstance(h.get("PreToolUse", []), list):
    print("1: hooks.PreToolUse não é uma lista"); sys.exit(66)' "${dest}" 2>&1) || \
    die ".claude/settings.json não é JSON válido (linha ${saida})" \
        "corrija ou renomeie o arquivo e rode de novo — nada foi alterado" 66
}

# ── hooks de git (sdd/hooks) ────────────────────────────────────────────────────
MARCA_HIGIENE='# sdd-higiene-dado: alarme de commit (pre-commit)'
HOOKS_ESTADO=""   # calculado em planejar (init)

# O arquivo de hook legado é SEMPRE <git-common-dir>/hooks/pre-commit: `git rev-parse --git-path
# hooks/pre-commit` segue o core.hooksPath e, com o dispatcher ligado, apontaria para ele mesmo.
hook_legado() {
  local common; common="$(git rev-parse --git-common-dir 2>/dev/null)"
  case "${common}" in /*|[A-Za-z]:[\\/]*) ;; *) common="${ROOT}/${common}" ;; esac   # C:/… do git no Windows (F16W2)
  printf '%s/hooks/pre-commit' "${common}"
}

# 0 quando $1 é sdd/hooks relativo, ou um caminho absoluto que resolve (links simbólicos inclusos: /tmp
# no macOS) para <raiz>/sdd/hooks. O alarme.sh da higiene usa o mesmo critério para a raiz atual; o caso de outra
# worktree (abaixo) ainda não está nele, que segue dizendo "outro gerenciador" (pendência registrada na F22).
# F22: também o sdd/hooks de OUTRA worktree do mesmo repositório (as worktrees dividem o .git/config, e um
# core.hooksPath absoluto gravado numa vale para todas); essa worktree fica em HOOKS_OUTRA_WT.
HOOKS_OUTRA_WT=""
hooks_path_e_nosso() {
  local hp="${1%/}" w; hp="${hp#./}"   # o git aceita sdd/hooks/ e ./sdd/hooks (edição manual): são o mesmo lugar
  HOOKS_OUTRA_WT=""
  [ "${hp}" = "sdd/hooks" ] && return 0
  # F16W2: absoluto também na forma do Windows (C:\… ou C:/…); -ef compara a pasta pelo sistema de arquivos (link,
  # /tmp do macOS, /c/… × C:/… e o nome curto RUNNER~1 do Windows dão a mesma pasta)
  case "${hp}" in /*|[A-Za-z]:[\\/]*) [ -d "${hp}" ] || return 1 ;; *) return 1 ;; esac
  [ "${hp}" -ef "${ROOT}/sdd/hooks" ] && return 0
  while IFS= read -r w; do
    case "${w}" in "worktree "*) w="${w#worktree }" ;; *) continue ;; esac
    if [ -d "${w}/sdd/hooks" ] && [ "${hp}" -ef "${w}/sdd/hooks" ]; then HOOKS_OUTRA_WT="${w}"; return 0; fi
  done <<WT
$(git worktree list --porcelain 2>/dev/null)
WT
  return 1
}

# 0 quando o pre-commit $1, de outro gerenciador, já chama o nosso: uma linha que, sem o recuo, COMEÇA pela
# LINHA_ACRESCENTAR (o que o doctor manda acrescentar). A linha comentada, a que só a cita depois de um #
# (`echo x # bash sdd/hooks/…`) e a que a imprime entre aspas (`echo "rode bash sdd/hooks/…"`) não começam
# por ela e não rodam nada nosso. Um processo só (awk), sem pipe: sob pipefail, um `grep -q` que fecha o pipe cedo
# daria falso negativo. Limite declarado (docs/hooks.md): é leitura de texto, não execução — um `exit` antes da
# linha, ou a linha dentro de um heredoc, ainda enganam o diagnóstico; a guarda de verdade é o hook rodar.
chama_o_nosso() {
  [ -f "$1" ] || return 1
  awk -v l="${LINHA_ACRESCENTAR}" '{ t = $0; sub(/^[[:space:]]+/, "", t); if (index(t, l) == 1) achou = 1 }
    END { exit !achou }' "$1" 2>/dev/null
}

# 0 quando a pasta $1 tem o desenho do husky v9: o stub pre-commit gerado CARREGA o ajudante h
# (`. "$(dirname "$0")/h"`), que roda o script de mesmo nome na pasta-mãe (.husky/pre-commit). Só então a
# linha é procurada lá.
stubs_do_husky() {
  [ -f "$1/h" ] && [ -f "$1/pre-commit" ] \
    && awk '{ t = $0; sub(/^[[:space:]]+/, "", t) } t ~ /^\.[[:space:]]/ && t ~ /\/h"?[[:space:]]*$/ { achou = 1 } END { exit !achou }' "$1/pre-commit" 2>/dev/null
}

# ENCADEADO <hook que o git executa>TAB<arquivo com a linha>: no husky v9 (core.hooksPath = .husky/_) o git
# executa o stub gerado .husky/_/pre-commit, que delega a .husky/pre-commit — é lá que a pessoa põe a linha
# (reconhecido pelo desenho da pasta, stubs_do_husky, não pelo nome).
hooks_estado() { # → LIVRE | LIGADO | HIGIENE | ENCADEADO <executado>\t<com a linha> | OUTRO <descrição>
  local hp legado pc linha=""
  hp="$(git config --get core.hooksPath 2>/dev/null || true)"
  # O git expande ~/ ao executar o hook (~/.githooks não é <raiz>/~/.githooks). À mão, e não com
  # `git config --type=path`: num git anterior ao 2.18 o --type falha, o hp sairia vazio e o init
  # tomaria o core.hooksPath de outro gerenciador como livre.
  case "${hp}" in "~") hp="${HOME}" ;; "~/"*) hp="${HOME}/${hp#\~/}" ;; esac
  legado="$(hook_legado)"
  # LIGADO, ou LIGADO<TAB><worktree> quando o sdd/hooks é o de outra worktree do mesmo repositório (F22)
  if [ -n "${hp}" ] && hooks_path_e_nosso "${hp}"; then
    if [ -n "${HOOKS_OUTRA_WT}" ]; then printf 'LIGADO\t%s\n' "${HOOKS_OUTRA_WT}"; else printf 'LIGADO\n'; fi
  elif [ -n "${hp}" ]; then
    pc="${hp%/}/pre-commit"; case "${pc}" in /*|[A-Za-z]:[\\/]*) ;; *) pc="${ROOT}/${pc}" ;; esac
    if chama_o_nosso "${pc}"; then linha="${pc}"
    else
      stubs_do_husky "$(dirname "${pc}")" && chama_o_nosso "$(dirname "$(dirname "${pc}")")/pre-commit" \
        && linha="$(dirname "$(dirname "${pc}")")/pre-commit"
    fi
    if [ -n "${linha}" ]; then printf 'ENCADEADO %s\t%s\n' "${pc}" "${linha}"
    else printf 'OUTRO core.hooksPath = %s (husky, lefthook ou outro gerenciador)\n' "${hp}"; fi
  elif [ -f "${legado}" ] && grep -qF "${MARCA_HIGIENE}" "${legado}"; then printf 'HIGIENE\n'
  elif chama_o_nosso "${legado}"; then printf 'ENCADEADO %s\t%s\n' "${legado}" "${legado}"
  elif [ -f "${legado}" ]; then printf 'OUTRO um pre-commit em %s\n' "${legado}"
  else printf 'LIVRE\n'; fi
}

hooks_executaveis() { [ -x "${ROOT}/sdd/hooks/pre-commit" ] && [ -x "${ROOT}/sdd/hooks/pre-push" ]; }

# 0 quando HEAD está em project.default_branch e origin/<branch> existe: o pre-commit (H6) recusaria
# o commit da própria instalação, e a linha final do init diz como contornar.
na_branch_padrao_com_remoto() {
  local b db
  db="$(sed -n '/^project:/,/^[^[:space:]#]/ s/^[[:space:]]*default_branch:[[:space:]]*//p' "${ROOT}/sdd/config.yaml" 2>/dev/null \
    | head -1 | sed 's/[[:space:]]*#.*$//' | tr -d '"'"'"' ')"
  [ -n "${db}" ] || db=main
  b="$(git symbolic-ref --quiet --short HEAD 2>/dev/null)" || return 1
  [ "${b}" = "${db}" ] && git rev-parse --verify --quiet "refs/remotes/origin/${db}" >/dev/null 2>&1
}

LINHA_ACRESCENTAR='bash sdd/hooks/pre-commit || exit 1'

# Arquivos do pacote que sustentam as skills (bin, hooks, templates, playbook, config) e faltam em sdd/
# do projeto — relativos a sdd/. Vazio = árvore completa. Fixtures ficam fora (exemplos, apagáveis).
sdd_faltantes() {
  local rel
  # shellcheck disable=SC2086 # a lista é de palavras fixas (bin/lib/versao.sh), a mesma que o registro cobre
  ( cd "${PKG}/sdd" && find ${SDD_ENTRADAS_PACOTE} -type f 2>/dev/null | sort ) | while IFS= read -r rel; do
    [ -e "${ROOT}/sdd/${rel}" ] || printf '%s\n' "${rel}"
  done
  [ -f "${ROOT}/sdd/config.yaml" ] || printf 'config.yaml\n'
}

# metadata.version do frontmatter de uma SKILL.md (vazio se não houver).
versao_skill() {
  sed -n "2,/^---\$/ s/^ *version: *[\"']*\([0-9][0-9.]*\)[\"']*.*\$/\1/p" "$1" | head -1
}

# versao_menor A B: sai 0 se A < B (X.Y.Z, campo a campo); A vazia conta como 0.0.0.
versao_menor() {
  awk -v a="${1:-0.0.0}" -v b="$2" 'BEGIN { split(a, x, "."); split(b, y, ".")
    for (i = 1; i <= 3; i++) { if (x[i] + 0 < y[i] + 0) exit 0; if (x[i] + 0 > y[i] + 0) exit 1 }
    exit 1 }'
}

planejar() {
  destinos_checar
  # bloco do AGENTS.md
  gerar_corpo_agents; agents_md_checar
  if [ ! -f "${ROOT}/AGENTS.md" ]; then plano_estado "AGENTS.md" novo
  elif agents_md_em_dia "${ROOT}/AGENTS.md" "${CORPO_AGENTS}"; then plano_estado "AGENTS.md (bloco sdd-open)" emdia
  else plano_estado "AGENTS.md (só o bloco entre os marcadores)" atualizar; fi

  if [ "${VERBO}" = "init" ]; then
    if [ ! -d "${ROOT}/sdd" ]; then plano_estado "sdd/ (templates, fixtures, bin, hooks, playbook, config)" novo
      versao_do_pacote "${PKG}"
      [ "${VERSAO_PKG}" != "desconhecida" ] && tem_sha256 \
        && plano_estado "${REGISTRO_REL} (registro da versão ${VERSAO_PKG}: o upgrade o usa para saber o que você editou)" novo
    else
      n_falt=$(sdd_faltantes | grep -c . || true)
      if [ "${n_falt}" = "0" ]; then plano_estado "sdd/ (já existe — não será tocado)" emdia
      else plano_estado "sdd/ (já existe — completar ${n_falt} arquivo(s) do pacote ausente(s); o que existe não será tocado)" atualizar; fi
    fi
    # Hooks de git: a linha do plano diz o EFEITO (é o único aviso que o aluno recebe de que o projeto
    # passa a recusar commits). Alarme alheio nunca é desligado: só a linha para acrescentar a ele.
    HOOKS_ESTADO="$(hooks_estado)"
    case "${HOOKS_ESTADO}" in
      LIGADO*) plano_estado "core.hooksPath = sdd/hooks" emdia ;;
      ENCADEADO*) plano_estado "hooks encadeados (${HOOKS_ESTADO#*$'\t'} chama sdd/hooks/pre-commit)" emdia ;;
      LIVRE|HIGIENE) plano_estado "core.hooksPath = sdd/hooks — 5 regras + relatório + alarme passam a conferir cada commit (teto do arquivo de contexto, credencial, playbook, byte NUL, branch padrão); git commit --no-verify pula uma vez" novo ;;
      OUTRO*)
        warn "hooks do open não ligados: já existe ${HOOKS_ESTADO#OUTRO }. Nada foi alterado nele."
        warn "para ter as 5 regras + relatório, acrescente a ele a linha: ${LINHA_ACRESCENTAR}" ;;
    esac
    for skill in $(skills_da_fonte "${FONTE_PKG_SKILLS}"); do
      if [ -d "${FONTE_SKILLS}/${skill}" ]; then plano_estado ".agents/skills/${skill} (já existe — fonte do usuário, não será tocada)" emdia
      else plano_estado ".agents/skills/${skill}" novo; fi
    done
  fi

  vendor_pedido claude && {
    claude_settings_checar
    if [ -f "${ROOT}/CLAUDE.md" ] && grep -qF '@AGENTS.md' "${ROOT}/CLAUDE.md"; then plano_estado "CLAUDE.md" emdia
    elif [ -f "${ROOT}/CLAUDE.md" ]; then plano_estado "CLAUDE.md (acrescentar @AGENTS.md)" atualizar
    else plano_estado "CLAUDE.md" novo; fi
    declare_alvos_adaptadores claude ".claude/hooks" plan
    if claude_settings_em_dia "${ROOT}/.claude/settings.json"; then plano_estado ".claude/settings.json" emdia
    elif [ -f "${ROOT}/.claude/settings.json" ]; then plano_estado ".claude/settings.json (hooks += 2 guards do sdd-open)" atualizar
    else plano_estado ".claude/settings.json" novo; fi
  }
  vendor_pedido gemini && {
    gemini_settings_checar
    if gemini_md_em_dia; then plano_estado "GEMINI.md" emdia
    elif [ -f "${ROOT}/GEMINI.md" ]; then plano_estado "GEMINI.md (conteúdo divergente)" atualizar
    else plano_estado "GEMINI.md" novo; fi
    if gemini_settings_em_dia "${ROOT}/.gemini/settings.json"; then plano_estado ".gemini/settings.json" emdia
    elif [ -f "${ROOT}/.gemini/settings.json" ]; then plano_estado ".gemini/settings.json (context.fileName += AGENTS.md)" atualizar
    else plano_estado ".gemini/settings.json" novo; fi
  }
  # cópias de skills só fazem sentido quando a fonte já existe (no init, será criada antes)
  local fonte_para_plano="${FONTE_SKILLS}"
  [ "${VERBO}" = "init" ] && [ ! -d "${FONTE_SKILLS}" ] && fonte_para_plano="${FONTE_PKG_SKILLS}"
  FONTE_SKILLS_SAVE="${FONTE_SKILLS}"; FONTE_SKILLS="${fonte_para_plano}"
  vendor_pedido claude && declare_alvos_skills ".claude/skills" plan
  vendor_pedido cursor && declare_alvos_skills ".cursor/skills" plan
  FONTE_SKILLS="${FONTE_SKILLS_SAVE}"
  for v in codex kimi; do vendor_pedido "${v}" && detalhe "= ${v}: nada a gerar ($(vendor_nativo_motivo "${v}"))"; done
}

# F22: grava o registro com a versão do pacote e a impressão do conteúdo DO PACOTE de cada instalável. Sem versão
# conhecida ou sem ferramenta de sha256, não grava (o doctor diz por quê); nunca derruba o init por isso.
registro_do_init() {
  local imp
  versao_do_pacote "${PKG}"
  [ "${VERSAO_PKG}" != "desconhecida" ] || return 0
  tem_sha256 || return 0
  imp="$(instalaveis "${PKG}" | impressoes "${PKG}")" || { warn "não consegui calcular as impressões do pacote: o registro de versão não foi gravado"; return 0; }
  printf '%s\n' "${imp}" | registro_escrever "${ROOT}/${REGISTRO_REL}" "${VERSAO_PKG}" "${ASSINATURA_LINHA}" instalação \
    || die "${falha_escrita} (${REGISTRO_REL})" "verifique permissões e espaço em disco; rode init de novo" 1
}

# F51 e F55: a assinatura do pacote, antes do [y/N] (o --dry-run também mostra). Reprovou ⇒ sai 2 sem escrever nada; sem
# gh, gh antigo, sem rede ou versão sem Release ⇒ avisa em 1 linha e segue.
assinatura_aplicar() { # VERSAO PASTA_TEMPORARIA VERBO
  local rc=0
  assinatura_conferir "${1}" "${2}" "${3}" || rc=$?
  if [ "${rc}" = 2 ]; then rm -rf "${2}"; die "${ASSINATURA_MSG}" "${ASSINATURA_CONSERTO}" 2; fi
  printf '%s\n' "${ASSINATURA_MSG}"
  if [ -n "${ASSINATURA_CONSERTO}" ]; then printf '→ %s\n' "${ASSINATURA_CONSERTO}"; fi
}

assinatura_do_init() {
  local tmp
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/sdd-init.XXXXXX" 2>/dev/null)" \
    || die "sem pasta temporária para conferir a assinatura" "confira o TMPDIR e rode de novo; nada foi escrito" 1
  versao_do_pacote "${PKG}"
  assinatura_aplicar "${VERSAO_PKG}" "${tmp}" init
  rm -rf "${tmp}"
}

aplicar() {
  # Toda escrita checa o exit: uma cópia que falha no meio NÃO pode terminar em INSTALADO
  # (kimi R1 / codex P2, review pós-build). O pré-check de destinos roda no plano.
  local falha_escrita="falha ao escrever no projeto — instalação incompleta"
  if [ "${VERBO}" = "init" ]; then
    # sdd/ é território do usuário: init NUNCA sobrescreve o que existe, mas COMPLETA o que falta
    # (grok A1, review pré-release): um init interrompido deixava sdd/ oco e o retry recomendado pelo
    # próprio die pulava todas as cópias por ver o diretório — e terminava INSTALADO.
    primeira_vez=1; [ -d "${ROOT}/sdd" ] && primeira_vez=0
    mkdir -p "${ROOT}/sdd/features" "${ROOT}/sdd/reports" "${ROOT}/sdd/reviews" "${ROOT}/sdd/releases" \
             "${ROOT}/sdd/handoffs" "${ROOT}/sdd/contexto" "${ROOT}/sdd/templates" "${ROOT}/sdd/fixtures" "${ROOT}/sdd/bin" \
             "${ROOT}/sdd/hooks" \
      || die "${falha_escrita} (mkdir sdd/)" "verifique permissões e espaço em disco; rode init de novo" 1
    # fixtures são exemplos: copiadas só na 1ª instalação (o usuário pode apagá-las de propósito).
    if [ "${primeira_vez}" = "1" ]; then
      cp -R "${PKG}/sdd/fixtures/." "${ROOT}/sdd/fixtures/" || die "${falha_escrita} (sdd/fixtures)" "verifique permissões e espaço em disco; rode init de novo" 1
    fi
    faltantes="$(sdd_faltantes)"
    if [ -n "${faltantes}" ]; then
      printf '%s\n' "${faltantes}" | while IFS= read -r rel; do
        [ -n "${rel}" ] || continue
        if [ "${rel}" = "config.yaml" ]; then
          # vendors: é um placeholder no example; init o PREENCHE (a única diferença entre os 2 arquivos).
          cp "${PKG}/sdd/config.example.yaml" "${ROOT}/sdd/config.yaml" || exit 1
        elif [ "${rel}" = "invariants.md" ] && ! printf '%s\n' "${faltantes}" | grep -x 'playbook.md' >/dev/null; then
          # O registro do pacote classifica as landmines do playbook DO PACOTE. Num projeto que já tem o seu
          # playbook (o init nunca o sobrescreve), ele apontaria para uma landmine que pode não existir ou ser
          # outra: entra só o esqueleto, sem nenhuma linha de invariante, e a 1ª curadoria classifica as do projeto.
          grep -v '^- \[' "${PKG}/sdd/invariants.md" > "${ROOT}/sdd/invariants.md" || exit 1
        else
          mkdir -p "$(dirname "${ROOT}/sdd/${rel}")" && cp "${PKG}/sdd/${rel}" "${ROOT}/sdd/${rel}" || exit 1
        fi
      done || die "${falha_escrita} (sdd/)" "verifique permissões e espaço em disco; rode init de novo — ele completa só o que falta" 1
    fi
    # init repetido (sdd/ já existia) com vendors novos: MESCLAR na linha vendors: do config, senão
    # sync/--check seguem olhando só os vendors do primeiro init (achado do avaliador, ciclo 1).
    if [ -f "${ROOT}/sdd/config.yaml" ]; then
      uniao="$(printf '%s' "${VENDORS}" | sed 's/^ *//; s/ /,/g')"
      if grep -q '^vendors:' "${ROOT}/sdd/config.yaml"; then
        sed -e "s|^vendors:.*|vendors: ${uniao}|" "${ROOT}/sdd/config.yaml" > "${ROOT}/sdd/config.yaml.sddtmp" && mv "${ROOT}/sdd/config.yaml.sddtmp" "${ROOT}/sdd/config.yaml" \
          || die "${falha_escrita} (sdd/config.yaml)" "verifique permissões; rode init de novo" 1
      else
        printf 'vendors: %s\n' "${uniao}" >> "${ROOT}/sdd/config.yaml" || die "${falha_escrita} (sdd/config.yaml)" "verifique permissões; rode init de novo" 1
      fi
    fi
    mkdir -p "${FONTE_SKILLS}" || die "${falha_escrita} (.agents/skills)" "verifique permissões; rode init de novo" 1
    for skill in $(skills_da_fonte "${FONTE_PKG_SKILLS}"); do
      [ -d "${FONTE_SKILLS}/${skill}" ] || cp -R "${FONTE_PKG_SKILLS}/${skill}" "${FONTE_SKILLS}/${skill}" \
        || die "${falha_escrita} (.agents/skills/${skill})" "verifique permissões; rode init de novo" 1
    done
    # Hooks: bit de execução (o git ignora em silêncio um hook sem ele; um checkout no Windows pode
    # perdê-lo) e core.hooksPath, só quando não há alarme alheio. O alarme da higiene já instalado em
    # .git/hooks migra para o dispatcher (sdd.higieneDado=on); o arquivo antigo fica, inerte.
    for h in pre-commit pre-push; do
      [ -f "${ROOT}/sdd/hooks/${h}" ] && { chmod +x "${ROOT}/sdd/hooks/${h}" || die "${falha_escrita} (chmod sdd/hooks/${h})" "verifique permissões; rode init de novo" 1; }
    done
    case "${HOOKS_ESTADO}" in
      LIVRE|HIGIENE)
        git config core.hooksPath sdd/hooks || die "${falha_escrita} (core.hooksPath)" "verifique a permissão de .git/config; rode init de novo" 1
        if [ "${HOOKS_ESTADO}" = "HIGIENE" ]; then
          git config sdd.higieneDado on || die "${falha_escrita} (sdd.higieneDado)" "verifique a permissão de .git/config; rode init de novo" 1
          warn "alarme da sdd-higiene-dado migrado: continua ligado, agora pelos hooks do projeto (sdd/hooks). Para desligar: bash .agents/skills/sdd-higiene-dado/scripts/alarme.sh desinstalar"
        fi ;;
    esac
    # F22: o registro (sdd/open-instalado.txt) só na 1ª instalação. Num projeto que já tinha sdd/, os arquivos podem
    # ser de outra versão: impressões do pacote novo sobre eles fariam o upgrade tomá-los por edição.
    if [ "${primeira_vez}" = "1" ]; then registro_do_init; fi
  fi

  merge_agents_md "${ROOT}/AGENTS.md" "${CORPO_AGENTS}" || die "${falha_escrita} (AGENTS.md)" "verifique permissões; rode de novo" 1

  vendor_pedido claude && {
    if [ ! -f "${ROOT}/CLAUDE.md" ]; then printf '@AGENTS.md\n' > "${ROOT}/CLAUDE.md" || die "${falha_escrita} (CLAUDE.md)" "verifique permissões; rode de novo" 1
    elif ! grep -qF '@AGENTS.md' "${ROOT}/CLAUDE.md"; then printf '%s\n' '' '@AGENTS.md' >> "${ROOT}/CLAUDE.md" || die "${falha_escrita} (CLAUDE.md)" "verifique permissões; rode de novo" 1; fi
    declare_alvos_skills ".claude/skills" apply || die "${falha_escrita} (.claude/skills)" "verifique permissões; rode de novo" 1
    for o in $(orfaos_listar ".claude/skills" | cut -d' ' -f1); do warn "adaptador órfão mantido (sync nunca apaga): ${o} — remova à mão se não quiser mais a skill"; done
    declare_alvos_adaptadores claude ".claude/hooks" apply || die "${falha_escrita} (.claude/hooks)" "verifique permissões; rode de novo" 1
    merge_claude_settings "${ROOT}/.claude/settings.json"
  }
  vendor_pedido cursor && {
    declare_alvos_skills ".cursor/skills" apply || die "${falha_escrita} (.cursor/skills)" "verifique permissões; rode de novo" 1
    for o in $(orfaos_listar ".cursor/skills" | cut -d' ' -f1); do warn "adaptador órfão mantido (sync nunca apaga): ${o} — remova à mão se não quiser mais a skill"; done
  }
  vendor_pedido gemini && {
    gemini_md_em_dia || printf '%s\n' "${GEMINI_MD_CORPO}" > "${ROOT}/GEMINI.md" || die "${falha_escrita} (GEMINI.md)" "verifique permissões; rode de novo" 1
    merge_gemini_settings "${ROOT}/.gemini/settings.json"
  }
  return 0
}

# F73: o pacote está atrás da última publicada? Antes de escrever qualquer coisa (upgrade e init), também com --dry-run.
# A consulta é a do doctor (versao-nova.sh do pacote: anônima, 5 s, desligável). 10 ⇒ para com exit 64, nada escrito;
# 20 ⇒ uma linha ℹ️ e segue; 30 e 0 ⇒ segue calado. Pacote sem versao-nova.sh ou de versão desconhecida ⇒ segue.
pacote_em_dia() { # $1=verbo
  local v rc cmd
  [ "${VERSAO_PKG}" != "desconhecida" ] && [ -f "${PKG}/sdd/bin/versao-nova.sh" ] || return 0
  v="$("${BASH}" "${PKG}/sdd/bin/versao-nova.sh" --raiz "${ROOT}" --atual "${VERSAO_PKG}" --curto 2>/dev/null)"; rc=$?
  case "${rc}" in
    10)
      if raiz_de_clone "${PKG}"; then
        cmd="git -C $(para_colar "${PKG}") fetch, depois git -C $(para_colar "${PKG}") checkout publicada, depois git -C $(para_colar "${PKG}") pull, depois rode o mesmo comando de novo"
      else
        cmd="baixe o pacote em ${SDD_RELEASES_URL}/tag/${v} e rode o mesmo comando da pasta nova"
      fi
      die "este pacote (${VERSAO_PKG}) está atrás da última versão publicada (${v}): o ${1} instalaria a versão velha. Nada foi escrito." \
          "${cmd} · para seguir com este pacote assim mesmo: SDD_OPEN_CHECK_UPDATES=0" 64 ;;
    20) info "versão do pacote: não conferida — ${v:-sem resposta}; o ${1} segue" ;;
  esac
  return 0
}

# F22: a versão do projeto (registro) e a do pacote numa linha; se saiu versão nova, uma 2ª linha com o caminho. A
# consulta é do versao-nova.sh DO PACOTE (vale também para projeto instalado antes dele), com teto de 5 s; sem rede
# é informação (ℹ️), nunca atenção. O exit do doctor não muda em nenhum caso.
doctor_versao() {
  local vp vk reg="${ROOT}/${REGISTRO_REL}" linha atual saida rc cmd
  versao_do_pacote "${PKG}"; vk="${VERSAO_PKG}"
  # projeto sem o SDD Open: o caminho é o init, não o upgrade (revisão do código, rodada 3, R2)
  if [ ! -d "${ROOT}/sdd" ]; then info "versão: o SDD Open não está instalado neste projeto · pacote ${vk} — rode init"; return 0; fi
  vp="$(registro_versao "${reg}")"
  if [ -n "${vp}" ]; then linha="versão: projeto ${vp} · pacote ${vk}"; atual="${vp}"
  else
    linha="versão: projeto sem registro de versão (instalado antes da v2.17.0, ou o registro foi apagado) · pacote ${vk}"
    [ -f "${reg}" ] && linha="versão: o registro ${REGISTRO_REL} não tem a linha versao: · pacote ${vk}"
    atual="${vk}"
  fi
  if [ "${atual}" = "desconhecida" ]; then
    info "${linha}"; info "versão nova: não conferida — não sei a versão deste pacote (baixe pela Release ou rode do clone)"; return 0
  fi
  if [ ! -f "${PKG}/sdd/bin/versao-nova.sh" ]; then saida="o pacote está sem sdd/bin/versao-nova.sh"; rc=20
  else saida="$("${BASH}" "${PKG}/sdd/bin/versao-nova.sh" --raiz "${ROOT}" --atual "${atual}" --curto 2>/dev/null)"; rc=$?; fi
  if [ "${rc}" = 0 ]; then linha="${linha} · última publicada ${saida}"; fi
  if [ -n "${vp}" ]; then ok "${linha}"
  else info "${linha} — o 1º upgrade pede --de <a versão que o projeto tem>"
       tem_sha256 || info "sem sha256sum, shasum nem python3: o registro de versão não pode ser gravado"; fi
  case "${rc}" in
    0) : ;;
    10)
      if [ -d "${PKG}/.git" ] || [ -f "${PKG}/.git" ]; then
        cmd="$(para_colar "${PKG}")"
        cmd="git -C ${cmd} fetch, depois git -C ${cmd} checkout publicada, depois git -C ${cmd} pull, depois bash $(para_colar "${PKG}/bin/sdd-open.sh") upgrade --dry-run (mostra o plano sem escrever)"
      else
        cmd="baixe o pacote em ${SDD_RELEASES_URL}/tag/${saida}, depois bash <pasta do pacote novo>/bin/sdd-open.sh upgrade --dry-run (mostra o plano sem escrever)"
      fi
      # sem registro, a versão do projeto não é conhecida: compara com a do pacote e diz isso (revisão, rodada 2, R2)
      if [ -n "${vp}" ]; then
        warn "saiu a ${saida} (seu projeto está na ${atual%%-*}) — veja como atualizar: ${SDD_RELEASES_URL}/tag/${saida}"
      else
        warn "saiu a ${saida} (este pacote está na ${atual%%-*}; a versão do projeto não está registrada) — veja como atualizar: ${SDD_RELEASES_URL}/tag/${saida}"
      fi
      printf '→ %s\n' "${cmd}" >&2 ;;
    30) info "versão nova: checagem desligada (${saida})" ;;
    *) info "versão nova: não conferida — ${saida:-o script de versão saiu ${rc}} (o resto do diagnóstico vale)" ;;
  esac
  return 0
}

doctor() {
  local v bin st n_falt pyv=ausente
  say "sdd-open doctor — projeto: ${ROOT}"
  # Fora de $(…): num subshell, o "dito uma vez" do sdd_python_pronto se perde e o aviso repete (F16, rodada 4, R4).
  if sdd_python_pronto; then pyv="$(python3 -I -c 'import sys;sys.stdout.write(".".join(map(str,sys.version_info[:2])))' 2>/dev/null)" || pyv=ausente; fi
  printf '  bash %s.%s · git %s · python3 %s\n' "${BASH_VERSINFO[0]}" "${BASH_VERSINFO[1]}" \
    "$(git --version 2>/dev/null | sed 's/git version //')" "${pyv:-ausente}"
  doctor_versao
  if [ -d "${ROOT}/sdd" ]; then
    n_falt=$(sdd_faltantes | grep -c . || true)
    if [ "${n_falt}" = "0" ]; then ok "sdd/ presente ($(ls "${ROOT}/sdd/features" 2>/dev/null | wc -l | tr -d ' ') feature(s) em sdd/features/)"
    else warn "sdd/ incompleto — ${n_falt} arquivo(s) do pacote ausente(s), ex.: sdd/$(sdd_faltantes | head -1) — rode init de novo (completa sem tocar o que existe)"; fi
  else warn "sdd/ ausente — rode init"; fi
  [ -f "${ROOT}/AGENTS.md" ] && grep -qF "${ABRE}" "${ROOT}/AGENTS.md" && ok "AGENTS.md com o bloco sdd-open" \
                             || warn "AGENTS.md sem o bloco sdd-open — rode init ou sync"
  [ -d "${FONTE_SKILLS}" ] && ok ".agents/skills/ com $(skills_da_fonte "${FONTE_SKILLS}" | wc -l | tr -d ' ') skill(s) do pacote" \
                            || warn ".agents/skills/ ausente"
  # Hooks de git: ligados (hooksPath + bit de execução) ou um ⚠️ por causa, cada um com o comando.
  local he h com
  he="$(hooks_estado)"
  case "${he}" in
    LIGADO$'\t'*)
      # F22: o core.hooksPath aponta para o sdd/hooks de outra worktree deste repositório: são aqueles que rodam
      h="${he#*$'\t'}"
      if [ -x "${h}/sdd/hooks/pre-commit" ] && [ -x "${h}/sdd/hooks/pre-push" ]; then
        ok "hooks ligados (pelo sdd/hooks de outra worktree deste repositório: ${h})"
      else
        warn "hooks: o core.hooksPath aponta para o sdd/hooks de outra worktree (${h}), e lá falta o pre-commit ou o pre-push com permissão de execução — rode init naquela worktree"
      fi ;;
    LIGADO)
      if hooks_executaveis; then
        ok "hooks ligados (sdd/hooks: pre-commit com 5 regras + relatório + alarme da higiene $(git config --get sdd.higieneDado 2>/dev/null || echo off), pre-push)"
      else
        for h in pre-commit pre-push; do
          if [ ! -f "${ROOT}/sdd/hooks/${h}" ]; then warn "hooks: sdd/hooks/${h} ausente — rode init (completa sdd/hooks)"
          elif [ ! -x "${ROOT}/sdd/hooks/${h}" ]; then warn "hooks: sdd/hooks/${h} sem permissão de execução (o git o ignora em silêncio) — rode: chmod +x sdd/hooks/${h}"; fi
        done
      fi ;;
    ENCADEADO*)
      # O git ignora em silêncio um hook sem bit de execução; o `bash sdd/hooks/pre-commit` dispensa o dele,
      # mas não a existência do arquivo.
      h="${he#ENCADEADO }"; h="${h%%$'\t'*}"; com="${he#*$'\t'}"
      if [ ! -x "${h}" ]; then warn "hooks: ${h} (o hook que o git executa) está sem permissão de execução e o git o ignora em silêncio — rode: chmod +x ${h}"
      elif [ ! -f "${ROOT}/sdd/hooks/pre-commit" ]; then warn "hooks: ${com} chama sdd/hooks/pre-commit, que está ausente — rode init (completa sdd/hooks)"
      else ok "hooks encadeados (${com} chama sdd/hooks/pre-commit: 5 regras + relatório + alarme da higiene $(git config --get sdd.higieneDado 2>/dev/null || echo off))"; fi ;;
    OUTRO*) warn "hooks do open não ligados: já existe ${he#OUTRO }. Para ter as 5 regras + relatório, acrescente a ele a linha: ${LINHA_ACRESCENTAR}" ;;
    *) warn "hooks do open não ligados (core.hooksPath vazio) — rode init" ;;
  esac
  local lista_doc="${VENDORS}"; [ -z "${lista_doc}" ] && lista_doc="${VENDORS_SUPORTADOS}"
  for v in ${lista_doc}; do
    bin="$(vendor_binario "${v}")"
    if command -v "${bin}" >/dev/null 2>&1; then st="CLI encontrado"; else st="CLI não encontrado no PATH"; fi
    case "${v}" in
      codex|kimi) ok "${v}: nativo — nada a gerar ($(vendor_nativo_motivo "${v}")) · ${st}" ;;
      claude) if [ ! -d "${ROOT}/.claude/skills" ]; then warn "claude: adaptador não gerado — rode sync --vendors claude"
              elif [ -f "${ROOT}/.claude/hooks/sdd-report-guard.py" ] && [ -f "${ROOT}/.claude/hooks/sdd-avaliador-guard.py" ] \
                   && sdd_python_pronto && claude_settings_em_dia "${ROOT}/.claude/settings.json"; then
                ok "claude: gerado (.claude/skills · CLAUDE.md · .claude/hooks + settings.json) · ${st} · cobre também Grok Build e GLM"
              else warn "claude: adaptador incompleto (guards de .claude/hooks ou .claude/settings.json; exige python3) — rode sync --vendors claude"; fi ;;
      cursor) if [ -d "${ROOT}/.cursor/skills" ]; then ok "cursor: gerado (.cursor/skills) · ${st}"
              else warn "cursor: adaptador não gerado — rode sync --vendors cursor"; fi ;;
      gemini) if [ -f "${ROOT}/GEMINI.md" ] && gemini_settings_em_dia "${ROOT}/.gemini/settings.json"; then ok "gemini: gerado (GEMINI.md · .gemini/settings.json) · ${st}"
              else warn "gemini: adaptador incompleto — rode sync --vendors gemini"; fi ;;
    esac
  done
  # F17b: a ux-review-builder também é do pacote (o init a copia); a do starter traz agents/openai.yaml como as sdd-*
  # (um `ls a b` sai ≠ 0 quando um dos dois falta, mesmo com o outro presente: confere arquivo por arquivo)
  local _starter="" _y
  for _y in "${ROOT}"/.agents/skills/sdd-*/agents/openai.yaml "${ROOT}"/.agents/skills/ux-review-builder/agents/openai.yaml \
            "${ROOT}"/.claude/skills/sdd-*/agents/openai.yaml "${ROOT}"/.claude/skills/ux-review-builder/agents/openai.yaml; do
    if [ -f "${_y}" ]; then _starter=1; fi
  done
  if [ -n "${_starter}" ]; then
    warn "skills do sdd-starter detectadas no mesmo projeto: os nomes (sdd-* e ux-review-builder) colidem — use um ou outro por projeto"
  fi
  # Pacote mais novo que o projeto: init nunca sobrescreve .agents/skills/<skill> nem sdd/bin/*, então
  # quem já instalou continua com a versão velha sem saber. Só aponta; quem apaga é a pessoa.
  local s vp vq f rel atrasados=0 pkg_skills="${PKG}/.agents/skills" upg mesma=""
  upg="rode o upgrade (ele copia o que é do pacote e não toca no que você editou)"
  # F22: projeto já na versão deste pacote (registro): o que difere é edição sua, que o upgrade nunca toca
  vp="$(registro_versao "${ROOT}/${REGISTRO_REL}")"; versao_do_pacote "${PKG}"
  if [ -n "${vp}" ] && [ "${VERSAO_PKG}" != "desconhecida" ] \
     && [ "$(versao_chave "${vp}")" = "$(versao_chave "${VERSAO_PKG}")" ]; then mesma=1; fi
  # pacote mais velho que o projeto: o upgrade dele recusa (64); o conselho é atualizar o pacote (revisão, rodada 4, R2)
  if [ -n "${vp}" ] && [ "${VERSAO_PKG}" != "desconhecida" ] && versao_pacote_menor "${VERSAO_PKG}" "${vp}"; then
    upg="este pacote (${VERSAO_PKG}) é mais velho que o projeto (${vp}): atualize o pacote (git pull no clone) e rode o doctor dele"
    # F55: o projeto veio da main logo depois da versão deste pacote; a mesma comparação do upgrade diz qual é a saída
    if da_main "${VERSAO_PKG}" "${vp}" && tem_sha256; then
      if [ "$(registro_impressoes "${ROOT}/${REGISTRO_REL}" | LC_ALL=C sort)" = "$(instalaveis "${PKG}" | impressoes "${PKG}" | LC_ALL=C sort)" ]; then
        mesma=1
        info "este projeto foi instalado pela main — para passar à ${VERSAO_PKG} publicada: bash $(para_colar "${PKG}/bin/sdd-open.sh") upgrade"
      else
        upg="este projeto foi instalado pela main e tem arquivos que ainda não saíram numa versão publicada: quando sair a próxima versão, repita os comandos de atualizar"
      fi
    fi
  fi
  for s in $(skills_da_fonte "${pkg_skills}"); do
    if [ ! -f "${FONTE_SKILLS}/${s}/SKILL.md" ]; then
      # Projeto atualizado só com sync: a skill nova do pacote não chega (o AGENTS.md já pode apontar para ela).
      [ -d "${FONTE_SKILLS}" ] && { warn "${s} está no pacote e não no projeto — ${upg}"; atrasados=$((atrasados + 1)); }
      continue
    fi
    vq="$(versao_skill "${pkg_skills}/${s}/SKILL.md")"; vp="$(versao_skill "${FONTE_SKILLS}/${s}/SKILL.md")"
    [ -n "${vq}" ] && versao_menor "${vp}" "${vq}" || continue
    if [ -n "${mesma}" ]; then
      warn "${s} ${vp:-sem versão} no projeto, ${vq} no pacote — a skill tem edição sua, que o upgrade não toca: a do pacote está em ${pkg_skills}/${s}/ para comparar; para voltar à do pacote, apague o arquivo editado e rode o upgrade"
    else warn "${s} ${vp:-sem versão} no projeto, ${vq} no pacote — ${upg}"; fi
    atrasados=$((atrasados + 1))
  done
  for f in "${PKG}"/sdd/bin/* "${PKG}"/sdd/bin/adapters/* "${PKG}"/sdd/bin/lib/*; do
    rel="${f#"${PKG}"/sdd/}"
    [ -f "${f}" ] && [ -f "${ROOT}/sdd/${rel}" ] || continue
    cmp -s "${f}" "${ROOT}/sdd/${rel}" && continue
    if [ -n "${mesma}" ]; then
      warn "sdd/${rel} difere do pacote — é edição sua, que o upgrade não toca; para voltar à do pacote, apague o arquivo e rode o upgrade"
    else warn "sdd/${rel} difere do pacote — ${upg}"; fi
    atrasados=$((atrasados + 1))
  done
  [ "${atrasados}" = "0" ] && ok "skills e sdd/bin/ em dia com o pacote"
  # Segredo já salvo no git (.env, .pfx, .p12, .pem com chave privada): o checar.sh do PACOTE, que casa
  # com esta versão da CLI, no modo --segredo — só leitura e sem rede, porque o doctor roda em todo init.
  local checar="${PKG}/.agents/skills/sdd-checar-ambiente/scripts/checar.sh" saida rc l
  if [ ! -f "${checar}" ]; then
    warn "pacote incompleto: .agents/skills/sdd-checar-ambiente/scripts/checar.sh ausente — baixe o sdd-open de novo"
  else
    saida="$(cd "${ROOT}" && "${BASH}" "${checar}" --segredo 2>&1)"; rc=$?
    case "${rc}" in
      0) ok "nenhum segredo salvo no git (.env, .pfx, .p12, .pem com chave privada)" ;;
      1) printf '%s\n' "${saida}" | while IFS= read -r l; do
           case "${l}" in
             '- '*) warn "${l#- }" ;;
             ''|'🔴 '*) : ;;
             *) printf '      %s\n' "${l#  }" >&2 ;;   # comando, medida, ou resto de um nome com quebra de linha
           esac
         done ;;
      *) warn "não consegui conferir segredo salvo no git (checar.sh saiu ${rc})" ;;
    esac
  fi
}

# ── upgrade (F22) ──────────────────────────────────────────────────────────────
# Do pacote NOVO, de dentro do projeto. Classifica cada instalável do MANIFEST.txt novo pela impressão do arquivo do
# projeto (p), do pacote novo (n) e da instalação anterior (a, do registro ou do pacote de --de):
#   ausente ⇒ novo (copia) · p = n ⇒ igual · p = a ⇒ intacto (copia) · senão ⇒ editado (nunca tocado: a versão nova
#   vai para sdd/upgrade/<vN>/<caminho>.novo, com o .diff) · do registro e fora do MANIFEST novo ⇒ saiu (só lista).
# O registro é regravado por último: uma falha no meio deixa o antigo, e rodar de novo retoma (o copiado vira igual).
# Nunca roda git add, git commit nem git stash. Os arquivos de trabalho ficam numa pasta própria do TMPDIR (mktemp).

# upgrade_nomes ARQUIVO: um caminho por linha, recuado; até 10 (todos com --verbose), depois "e mais N".
upgrade_nomes() {
  local n=0 total f
  total="$(grep -c . "${1}" 2>/dev/null || true)"
  while IFS= read -r f; do
    [ -n "${f}" ] || continue
    n=$((n + 1))
    if [ "${VERBOSE}" != "1" ] && [ "${n}" -gt 10 ]; then printf '    e mais %s\n' "$((total - 10))"; break; fi
    printf '    %s\n' "${f}"
  done < "${1}"
}

upgrade() {
  local reg="${ROOT}/${REGISTRO_REL}" vk vp de_dir="" tmp f d n_igual n_novo n_intacto n_edit n_saiu n_edit_mesclar n_seu
  local bate_ok bate_tot dest_up saida_sync rc_sync
  local falha="falha ao escrever no projeto — o registro de versão não foi mudado; rode o upgrade de novo, ele retoma do ponto em que parou"
  { [ -d "${ROOT}/sdd" ] && [ -d "${FONTE_SKILLS}" ]; } \
    || die "este projeto não tem o SDD Open instalado (falta sdd/ ou .agents/skills/)" \
           "rode o init primeiro: bash ${PKG}/bin/sdd-open.sh init --vendors <o seu agente>" 64
  versao_do_pacote "${PKG}"; vk="${VERSAO_PKG}"
  [ "${vk}" != "desconhecida" ] || die "não sei a versão deste pacote (sem VERSION carimbado, não é um clone e a pasta não se chama sdd-open-vX.Y.Z)" \
    "baixe o pacote pela Release (${SDD_RELEASES_URL}) ou rode o upgrade do clone (git clone -b publicada ${SDD_REMOTO_PADRAO})" 64
  tem_sha256 || die "sem sha256sum, shasum nem python3: não consigo comparar os arquivos" \
    "instale um deles (o Git Bash já traz o sha256sum) e rode de novo" 64
  pacote_em_dia upgrade
  # Pasta de trabalho de upgrade anterior com mais de 1 dia é sobra (como o calço do python.sh): sai antes da nova.
  find "${TMPDIR:-/tmp}" -maxdepth 1 -type d -name 'sdd-upgrade.*' -mmin +1440 -exec rm -rf {} + 2>/dev/null || :
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/sdd-upgrade.XXXXXX" 2>/dev/null)" \
    || die "sem pasta temporária para o upgrade" "confira o TMPDIR e rode de novo; nada foi escrito" 1
  : > "${tmp}/antigo"

  # 1. a instalação anterior: o pacote de --de (pasta, ou tag do clone), ou o registro
  if [ -n "${DE_ARG}" ]; then
    if versao_exata "${DE_ARG}"; then
      # a forma tag só vale com o pacote na raiz de um clone: o git sobe de pasta, e um pacote extraído dentro de
      # outro repositório acharia as tags dele (revisão do código, rodada 3, R1)
      raiz_de_clone "${PKG}" \
        || die "--de ${DE_ARG}: a forma tag precisa do pacote num clone do sdd-open, e ${PKG} não é a raiz de um" \
               "passe --de com a pasta do pacote antigo (sdd-open-vX.Y.Z), baixada da Release; nada foi escrito" 64
      (cd "${PKG}" && git rev-parse -q --verify "refs/tags/${DE_ARG}") >/dev/null 2>&1 \
        || die "a tag ${DE_ARG} não existe no clone do pacote (${PKG})" \
               "rode git -C $(para_colar "${PKG}") fetch --tags e tente de novo, ou passe --de com a pasta do pacote antigo; nada foi escrito" 64
      mkdir "${tmp}/de" && (cd "${PKG}" && git archive "${DE_ARG}") | tar -x -C "${tmp}/de" \
        || die "não consegui montar o pacote ${DE_ARG} a partir do clone" "passe --de com a pasta do pacote antigo; nada foi escrito" 1
      de_dir="${tmp}/de"; vp="${DE_ARG}"
      [ -f "${de_dir}/MANIFEST.txt" ] || die "--de ${DE_ARG}: essa tag não tem o MANIFEST.txt de um pacote do sdd-open" \
        "passe --de com a pasta do pacote antigo, ou a tag da versão que o projeto tem; nada foi escrito" 64
    elif [ -d "${DE_ARG}" ]; then
      de_dir="$(cd "${DE_ARG}" && pwd -P)"
      [ -f "${de_dir}/MANIFEST.txt" ] || die "--de ${DE_ARG} não é um pacote do sdd-open (sem MANIFEST.txt)" \
        "aponte --de para a pasta do pacote da versão que o projeto tem; nada foi escrito" 64
      versao_do_pacote "${de_dir}"; vp="${VERSAO_PKG}"
      [ "${vp}" != "desconhecida" ] || die "não sei a versão do pacote em --de ${DE_ARG} (sem VERSION, não é um clone e a pasta não se chama sdd-open-vX.Y.Z)" \
        "use a forma tag (--de vX.Y.Z, com o clone do pacote) ou monte a pasta com o nome da versão: git -C ~/sdd-open archive --prefix=sdd-open-vX.Y.Z/ vX.Y.Z | tar -x -C <pasta>; nada foi escrito" 64
    else
      die "--de ${DE_ARG}: não é uma pasta nem uma tag vX.Y.Z" \
        "passe --de com a pasta do pacote antigo ou com a tag da versão que o projeto tem (ex.: --de v2.12.1); nada foi escrito" 64
    fi
    instalaveis "${de_dir}" | impressoes "${de_dir}" > "${tmp}/antigo" \
      || die "não consegui calcular as impressões do pacote em --de" "confira a pasta e rode de novo; nada foi escrito" 1
  elif vp="$(registro_versao "${reg}")" && [ -n "${vp}" ]; then
    registro_impressoes "${reg}" > "${tmp}/antigo"
  else
    die "este projeto não tem o registro de versão (foi instalado antes da v2.17.0, ou o registro foi apagado); para separar o que é do pacote do que você editou, preciso do pacote da versão que ele tem" \
      "com o clone do pacote: bash ${PKG}/bin/sdd-open.sh upgrade --de vX.Y.Z (a versão que o projeto tem) · sem o clone: baixe a Release dessa versão (${SDD_RELEASES_URL}), extraia e rode upgrade --de <pasta extraída> · não sabe a versão? veja a mensagem do commit que instalou o SDD Open (git log --reverse --oneline -- sdd/playbook.md | head -1) ou a Release que você baixou; nada foi escrito" 64
  fi
  instalaveis "${PKG}" | impressoes "${PKG}" > "${tmp}/novo" \
    || die "não consegui calcular as impressões deste pacote" "confira o pacote e rode de novo; nada foi escrito" 1
  # F55: projeto instalado pela main logo depois da versão deste pacote. Com os mesmos arquivos, só o registro muda; com
  # arquivos ainda não publicados, o caminho é a próxima versão. Todo outro pacote mais velho continua recusado.
  local veio_da_main=""
  if [ -z "${DE_ARG}" ] && da_main "${vk}" "${vp}"; then
    if ! mesmas_impressoes "${tmp}/antigo" "${tmp}/novo"; then
      die "este projeto foi instalado pela main e tem arquivos que ainda não saíram numa versão publicada (projeto ${vp}, pacote ${vk}). Nada foi escrito." \
        "não precisa fazer nada agora: quando sair a próxima versão, repita os comandos de atualizar." 64
    fi
    veio_da_main=1
  fi
  if [ -z "${veio_da_main}" ] && versao_pacote_menor "${vk}" "${vp}"; then
    die "este pacote (${vk}) é mais velho que o projeto (${vp})" "rode o upgrade do pacote mais novo: o upgrade não rebaixa; nada foi escrito" 64
  fi
  # com --de, o registro que já existe também vale: o upgrade não o rebaixa (revisão do código, rodada 6, R1)
  local vreg; vreg="$(registro_versao "${reg}")"
  if [ -n "${DE_ARG}" ] && [ -n "${vreg}" ] && versao_pacote_menor "${vk}" "${vreg}"; then
    die "este pacote (${vk}) é mais velho que o registro do projeto (${vreg})" "rode o upgrade do pacote mais novo: o upgrade não rebaixa; nada foi escrito" 64
  fi

  # 2. classificação, numa passada só
  # if, não `[ ] && printf`: com pipefail, um último arquivo ausente faria o laço sair 1 e derrubar o upgrade
  cut -c67- "${tmp}/novo" | while IFS= read -r f; do if [ -f "${ROOT}/${f}" ]; then printf '%s\n' "${f}"; fi; done \
    | impressoes "${ROOT}" > "${tmp}/proj" \
    || die "não consegui calcular as impressões dos arquivos do projeto" "confira as permissões de leitura e rode de novo; nada foi escrito" 1
  # Fim de linha: num checkout com core.autocrlf=true (o padrão do Git para Windows) num projeto sem eol=lf, o arquivo
  # vem com CRLF e a impressão não bate com nada. Para esses (poucos), uma 2ª impressão sem o \r decide: se bate com o
  # pacote, não é edição. Arquivo LF tem a mesma impressão nas duas; edição de verdade continua editada.
  awk -v A="${tmp}/antigo" -v N="${tmp}/novo" -v P="${tmp}/proj" '
    function ler(arq, m,   l) { while ((getline l < arq) > 0) m[substr(l, 67)] = substr(l, 1, 64); close(arq) }
    BEGIN { ler(A, a); ler(N, nv); ler(P, pj)
            for (f in pj) if (pj[f] != nv[f] && !((f in a) && pj[f] == a[f])) print f }' > "${tmp}/suspeitos" \
    || die "não consegui classificar os arquivos" "rode de novo; nada foi escrito" 1
  if [ -s "${tmp}/suspeitos" ]; then
    while IFS= read -r f; do
      if h="$(tr -d '\r' < "${ROOT}/${f}" | sha256_entrada)"; then printf '%s  %s\n' "${h}" "${f}"; fi
    done < "${tmp}/suspeitos" > "${tmp}/sem_cr"
    awk 'FILENAME == ARGV[1] { s[substr($0, 67)] = substr($0, 1, 64); next }
         { k = substr($0, 67); if (k in s) print s[k] "  " k; else print }' "${tmp}/sem_cr" "${tmp}/proj" > "${tmp}/proj2" \
      && mv -f "${tmp}/proj2" "${tmp}/proj" \
      || die "não consegui classificar os arquivos" "rode de novo; nada foi escrito" 1
  fi
  awk -v A="${tmp}/antigo" -v N="${tmp}/novo" -v P="${tmp}/proj" -v D="${tmp}" '
    function ler(arq, m, guarda,   l, k) {
      while ((getline l < arq) > 0) { k = substr(l, 67); m[k] = substr(l, 1, 64); if (guarda) ordem[++n] = k }
      close(arq)
    }
    BEGIN {
      ler(A, a, 0); ler(N, nv, 1); ler(P, pj, 0)
      for (i = 1; i <= n; i++) {
        f = ordem[i]
        if (!(f in pj)) c = "novo"; else if (pj[f] == nv[f]) c = "igual"
        else if ((f in a) && pj[f] == a[f]) c = "intacto"
        else if ((f in a) && a[f] == nv[f]) c = "seu"      # editado por você, e o pacote não mudou: nada a mesclar
        else c = "editado"
        print f > (D "/c_" c)
      }
      for (f in a) {
        if (!(f in nv)) print f > (D "/c_saiu_todos")
        if (f in pj) { tot++; if (pj[f] == a[f]) ok++ }
      }
      printf "%d %d\n", ok, tot > (D "/bate")
    }' || die "não consegui classificar os arquivos" "rode de novo; nada foi escrito" 1
  for f in igual novo intacto editado seu saiu_todos; do : >> "${tmp}/c_${f}"; done
  sort "${tmp}/c_saiu_todos" | while IFS= read -r f; do [ -f "${ROOT}/${f}" ] && printf '%s\n' "${f}"; done > "${tmp}/c_saiu"
  n_igual="$(grep -c . "${tmp}/c_igual" || true)"; n_novo="$(grep -c . "${tmp}/c_novo" || true)"
  n_intacto="$(grep -c . "${tmp}/c_intacto" || true)"; n_edit="$(grep -c . "${tmp}/c_editado" || true)"
  n_saiu="$(grep -c . "${tmp}/c_saiu" || true)"; n_seu="$(grep -c . "${tmp}/c_seu" || true)"
  # Mesma versão: o que difere é edição sua sobre o mesmo pacote; não há versão nova para pôr ao lado.
  if [ "$(versao_chave "${vk}")" = "$(versao_chave "${vp}")" ]; then n_edit_mesclar=0; else n_edit_mesclar="${n_edit}"; fi

  # 3. o plano (U4)
  say "upgrade ${vp} → ${vk} — plano"
  if [ -n "${veio_da_main}" ]; then info "versão: este projeto foi instalado pela main, com os mesmos arquivos da ${vk} publicada; só o registro muda."; fi
  printf '= %s iguais ao pacote novo (nada a fazer)\n' "${n_igual}"
  if [ "${VERBOSE}" = "1" ]; then upgrade_nomes "${tmp}/c_igual"; fi
  if [ "${n_novo}" != 0 ]; then printf '+ %s novos (copiar)\n' "${n_novo}"; upgrade_nomes "${tmp}/c_novo"; fi
  if [ "${n_intacto}" != 0 ]; then printf '~ %s do pacote, sem edição sua (atualizar)\n' "${n_intacto}"; upgrade_nomes "${tmp}/c_intacto"; fi
  if [ "${n_seu}" != 0 ]; then printf '= %s editados por você que o pacote não mudou (nada a mesclar)\n' "${n_seu}"; upgrade_nomes "${tmp}/c_seu"; fi
  if [ "${n_edit}" != 0 ]; then printf '⚠️  %s editados por você — não serão tocados\n' "${n_edit}"; upgrade_nomes "${tmp}/c_editado"; fi
  if [ "${n_saiu}" != 0 ]; then printf '⚠️  %s saíram do pacote — não serão apagados\n' "${n_saiu}"; upgrade_nomes "${tmp}/c_saiu"; fi
  if [ ! -f "${reg}" ] || [ -n "${DE_ARG}" ]; then printf '+ %s (registro da versão %s)\n' "${REGISTRO_REL}" "${vk}"; fi
  if [ -n "${DE_ARG}" ]; then
    read -r bate_ok bate_tot < "${tmp}/bate"
    if [ "${bate_tot:-0}" -gt 0 ] && [ $((bate_ok * 2)) -lt "${bate_tot}" ]; then
      printf '⚠️  a pasta --de (%s) não parece a versão deste projeto: só %s de %s arquivos batem\n' "${vp}" "${bate_ok}" "${bate_tot}"
    fi
  fi
  # EM DIA só na mesma versão: um pacote novo que não mudou nenhum instalável ainda regrava a versão do registro
  # (senão o aviso de versão nova não sai nunca).
  if [ $((n_novo + n_intacto + n_edit_mesclar)) = 0 ] && [ -f "${reg}" ] && [ -z "${DE_ARG}" ] \
     && [ "$(versao_chave "${vk}")" = "$(versao_chave "${vp}")" ]; then
    resultado "EM DIA" "nada a fazer: o projeto já tem tudo o que o pacote ${vk} entrega."; return 0
  fi
  if [ -f "${reg}" ] && [ -z "${DE_ARG}" ] && [ "$(versao_chave "${vk}")" != "$(versao_chave "${vp}")" ]; then
    printf '~ %s (registro: %s → %s)\n' "${REGISTRO_REL}" "${vp}" "${vk}"
  fi
  assinatura_aplicar "${vk}" "${tmp}" upgrade
  printf 'Nada que você editou será tocado. Nada será commitado.\n'
  if [ "${DRY_RUN}" = "1" ]; then resultado "DRY-RUN" "nada foi escrito; rode sem --dry-run para aplicar."; return 0; fi
  confirmar

  # 4. cópia do que é do pacote e você não editou (cada arquivo por um .sddtmp ao lado e mv: nunca pela metade)
  cat "${tmp}/c_novo" "${tmp}/c_intacto" | while IFS= read -r f; do
    [ -n "${f}" ] || continue
    d="${ROOT}/${f%/*}"
    { [ -d "${d}" ] || mkdir -p "${d}"; } && cp "${PKG}/${f}" "${ROOT}/${f}.sddtmp" && mv -f "${ROOT}/${f}.sddtmp" "${ROOT}/${f}" \
      || { printf '🛑 não consegui escrever %s\n' "${f}" >&2; exit 1; }
  done || die "${falha}" "confira as permissões e o espaço em disco" 1
  # 5. a versão nova de cada editado, ao lado, para você mesclar quando quiser
  dest_up="sdd/upgrade/${vk}"
  if [ "${n_edit_mesclar}" != 0 ]; then
    # o laço lê de um arquivo (roda neste shell): a falha vira o die abaixo, com RESULTADO: ERRO e como retomar
    local falhou=""
    while IFS= read -r f; do
      [ -n "${f}" ] || continue
      d="${ROOT}/${dest_up}/${f}"
      { mkdir -p "${d%/*}" && cp "${PKG}/${f}" "${d}.novo"; } || { falhou="não consegui escrever ${dest_up}/${f}.novo"; break; }
      diff -u "${ROOT}/${f}" "${d}.novo" > "${d}.diff"
      [ $? -le 1 ] || { falhou="o diff de ${f} falhou"; break; }
      if [ -n "${de_dir}" ] && [ -f "${de_dir}/${f}" ]; then
        diff -u "${de_dir}/${f}" "${PKG}/${f}" > "${d}.pacote.diff"
        [ $? -le 1 ] || { falhou="o diff de ${f} falhou"; break; }
      fi
    done < "${tmp}/c_editado"
    [ -z "${falhou}" ] || die "${falhou} — ${falha}" "confira as permissões e o espaço em disco" 1
  fi
  # 6. por último, o registro
  registro_escrever "${reg}" "${vk}" "${ASSINATURA_LINHA}" atualização < "${tmp}/novo" || die "${falha}" "confira as permissões de ${REGISTRO_REL}" 1
  ok "copiados: ${n_novo} novo(s) e ${n_intacto} do pacote sem edição sua · registro ${REGISTRO_REL} na ${vk}"

  # 7. adaptadores (sync) e diagnóstico
  if [ -n "$(config_vendors)" ]; then
    saida_sync="$("${BASH}" "${PKG}/bin/sdd-open.sh" sync --yes 2>&1)"; rc_sync=$?
    if [ "${rc_sync}" = 0 ]; then ok "adaptadores regenerados (sync)"; detalhe "${saida_sync}"
    else printf '%s\n' "${saida_sync}" >&2; warn "o sync saiu ${rc_sync}: rode bash ${PKG}/bin/sdd-open.sh sync e veja o que ele diz"; fi
  else
    warn "sem a linha vendors: em sdd/config.yaml, os adaptadores não foram regenerados — rode: bash ${PKG}/bin/sdd-open.sh sync --vendors <o seu agente>"
  fi
  doctor

  # 8. fecho (U5)
  if [ "${n_edit_mesclar}" != 0 ]; then
    while IFS= read -r f; do
      [ -n "${f}" ] || continue
      warn "${f} — editado por você; a versão nova está em ${dest_up}/${f}.novo e o que mudou em ${dest_up}/${f}.diff"
    done < "${tmp}/c_editado"
    resultado "ATUALIZADO, ${n_edit_mesclar} PARA MESCLAR" "confira com git status e commite numa frente (o upgrade não commita); os arquivos para mesclar ficam em ${dest_up}/ para quando quiser, e a pasta pode ser apagada depois (não precisa ir para o git)."
  else
    resultado "ATUALIZADO" "confira com git status e commite numa frente (o upgrade não commita)."
  fi
  return 0
}

# F55, 2ª etapa: o projeto é igual ao publicado? Baixa e confere a Release da versão do registro e compara com ela os
# instaláveis do pacote publicado (a lista vem do pacote conferido, não do registro, que está em prova). Tudo igual ⇒
# regrava só as linhas assinatura: e gravado: do registro. Nunca escreve outra coisa no projeto.
# 0 CONFERIDO · 1 DIFERENTE · 2 REPROVOU · 20 NÃO CONFERIDO, ou NÃO SE APLICA no código-fonte do SDD Open (F74)
verificar() {
  local reg="${ROOT}/${REGISTRO_REL}" vp tmp rc=0 dif n f h
  printf '▶ sdd-open verificar — projeto: %s\n' "${ROOT}"
  vp="$(registro_versao "${reg}")"
  if [ -z "${vp}" ] && eh_codigo_fonte "${ROOT}"; then
    printf 'ℹ️  assinatura: não se aplica — esta pasta é o código-fonte do SDD Open, não um projeto que o instalou. Nada foi escrito.\n'
    resultado "NÃO SE APLICA" "não precisa fazer nada aqui; para conferir uma instalação, rode o verificar na pasta do projeto"; return 20
  fi
  if [ -z "${vp}" ]; then
    printf '⚠️  assinatura: não conferida — este projeto não tem o registro de versão (%s); nada foi escrito no projeto.\n' "${REGISTRO_REL}"
    resultado "NÃO CONFERIDO" "rode o doctor: ele diz como fazer o 1º upgrade, e rode o verificar de novo"; return 20
  fi
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/sdd-verificar.XXXXXX" 2>/dev/null)" \
    || die "sem pasta temporária para conferir a assinatura" "confira o TMPDIR e rode de novo; nada foi escrito" 1
  assinatura_conferir "${vp}" "${tmp}" verificar || rc=$?
  if [ "${rc}" = 2 ]; then
    rm -rf "${tmp}"
    printf '🛑 %s\n' "${ASSINATURA_MSG}"
    resultado "REPROVOU" "${ASSINATURA_CONSERTO}"; return 2
  fi
  printf '%s\n' "${ASSINATURA_MSG}"
  if [ -z "${ASSINATURA_PUB}" ]; then
    rm -rf "${tmp}"
    resultado "NÃO CONFERIDO" "${ASSINATURA_CONSERTO:+${ASSINATURA_CONSERTO}, e }rode o verificar de novo"; return 20
  fi
  # os instaláveis do publicado: falta no projeto ⇒ falta; impressão diferente, também sem \r (checkout CRLF) ⇒ mudou
  # o pacote assinado sem a lista de instaláveis nunca vira "0 arquivos iguais": é o pacote que não abriu (2, como na F51)
  if ! instalaveis "${ASSINATURA_PUB}" > "${tmp}/lista" || [ ! -s "${tmp}/lista" ] \
     || ! impressoes "${ASSINATURA_PUB}" < "${tmp}/lista" > "${tmp}/pub"; then
    rm -rf "${tmp}"
    printf '🛑 assinatura: não consegui abrir o pacote %s baixado para comparar com este projeto. Nada foi escrito no projeto.\n' "${vp}"
    resultado "REPROVOU" "confira o espaço em disco e rode de novo"; return 2
  fi
  : > "${tmp}/dif"
  while IFS= read -r f; do
    [ -n "${f}" ] || continue
    if [ ! -f "${ROOT}/${f}" ] || [ -L "${ROOT}/${f}" ]; then printf 'falta: %s\n' "${f}" >> "${tmp}/dif"; continue; fi
    printf '%s\n' "${f}" >> "${tmp}/existem"
  done < "${tmp}/lista"
  if [ -s "${tmp}/existem" ]; then
    impressoes "${ROOT}" < "${tmp}/existem" > "${tmp}/proj" \
      || { rm -rf "${tmp}"; die "não consegui ler os arquivos do projeto" "confira as permissões de leitura e rode de novo; nada foi escrito" 1; }
    awk -v P="${tmp}/pub" 'BEGIN { while ((getline l < P) > 0) pub[substr(l, 67)] = substr(l, 1, 64) }
      { k = substr($0, 67); if (pub[k] != substr($0, 1, 64)) print k }' "${tmp}/proj" > "${tmp}/suspeitos"
    while IFS= read -r f; do
      [ -n "${f}" ] || continue
      h="$(tr -d '\r' < "${ROOT}/${f}" | sha256_entrada)" || h=""
      if [ "${h}  ${f}" != "$(grep -F "  ${f}" "${tmp}/pub" | awk -v k="${f}" 'substr($0, 67) == k' | head -1)" ]; then
        printf 'mudou: %s\n' "${f}" >> "${tmp}/dif"
      fi
    done < "${tmp}/suspeitos"
  fi
  dif="$(LC_ALL=C sort -t: -k2 "${tmp}/dif")"
  if [ -n "${dif}" ]; then
    n="$(printf '%s\n' "${dif}" | grep -c .)"
    printf '⚠️  %s arquivo(s) do SDD Open neste projeto diferem da %s publicada:\n' "${n}" "${vp}"
    printf '%s\n' "${dif}" | head -10 | sed 's/^/  /'
    if [ "${n}" -gt 10 ]; then printf '  e mais %s\n' "$((n - 10))"; fi
    f="$(printf '%s\n' "${dif}" | head -1 | sed 's/^[a-z]*: //')"
    rm -rf "${tmp}"
    resultado "DIFERENTE" "se foi você ou o seu agente que mudou, está tudo certo: o upgrade guarda as suas edições. Se não reconhece a mudança, veja quem mudou e quando: git log -p -- $(para_colar "${f}"). Nada foi escrito no projeto."
    return 1
  fi
  n="$(grep -c . "${tmp}/lista")"
  rm -rf "${tmp}"
  registro_marcar "${reg}" conferida verificação \
    || die "não consegui regravar ${REGISTRO_REL}" "confira as permissões e rode de novo" 1
  ok "os ${n} arquivos do SDD Open neste projeto são iguais aos da ${vp} publicada."
  resultado "CONFERIDO" 'o registro foi atualizado: as skills passam a mostrar "Assinatura RDD conferida na verificação".'
  return 0
}

# ── execução ───────────────────────────────────────────────────────────────────
case "${VERBO}" in
  upgrade)
    upgrade; exit $? ;;
  verificar)
    verificar; exit $? ;;
  doctor)
    doctor; resultado "DIAGNÓSTICO CONCLUÍDO" "se algum item está ⚠️, a linha diz qual comando resolve."; exit 0 ;;
  sync)
    [ -d "${FONTE_SKILLS}" ] || die ".agents/skills/ não existe neste projeto" "rode init primeiro" 64
    if [ "${CHECK}" = "1" ]; then
      DIVERGENTES=0
      vendor_pedido claude && {
        declare_alvos_skills ".claude/skills" check
        orfaos_listar ".claude/skills" | while IFS= read -r o; do [ -n "${o}" ] && printf '%s\n' "${o}"; done
        n_orf=$(orfaos_listar ".claude/skills" | grep -c . || true); DIVERGENTES=$((DIVERGENTES + n_orf))
        { [ -f "${ROOT}/CLAUDE.md" ] && grep -qF '@AGENTS.md' "${ROOT}/CLAUDE.md"; } || { printf 'CLAUDE.md (sem a linha @AGENTS.md)\n'; DIVERGENTES=$((DIVERGENTES + 1)); }
        declare_alvos_adaptadores claude ".claude/hooks" check
        claude_settings_em_dia "${ROOT}/.claude/settings.json" || { printf '.claude/settings.json (guards do sdd-open fora de hooks.PreToolUse)\n'; DIVERGENTES=$((DIVERGENTES + 1)); }
      }
      vendor_pedido cursor && {
        declare_alvos_skills ".cursor/skills" check
        orfaos_listar ".cursor/skills" | while IFS= read -r o; do [ -n "${o}" ] && printf '%s\n' "${o}"; done
        n_orf=$(orfaos_listar ".cursor/skills" | grep -c . || true); DIVERGENTES=$((DIVERGENTES + n_orf))
      }
      vendor_pedido gemini && {
        gemini_md_em_dia || { printf 'GEMINI.md (ausente ou conteúdo divergente)\n'; DIVERGENTES=$((DIVERGENTES + 1)); }
        gemini_settings_em_dia "${ROOT}/.gemini/settings.json" || { printf '.gemini/settings.json (AGENTS.md fora de context.fileName)\n'; DIVERGENTES=$((DIVERGENTES + 1)); }
      }
      gerar_corpo_agents
      agents_md_em_dia "${ROOT}/AGENTS.md" "${CORPO_AGENTS}" || { printf 'AGENTS.md (bloco sdd-open)\n'; DIVERGENTES=$((DIVERGENTES + 1)); }
      if [ "${DIVERGENTES}" = "0" ]; then resultado "EM DIA" "todos os adaptadores refletem .agents/skills/."; exit 0; fi
      resultado "DIVERGENTE (${DIVERGENTES})" "os arquivos acima são gerados: edite a fonte em .agents/skills/ e rode sync; edições neles são sobrescritas. Órfãos não são apagados: remova à mão."
      exit 1
    fi ;;
esac

if [ "${VERBO}" = "init" ]; then versao_do_pacote "${PKG}"; pacote_em_dia init; fi
say "${VERBO} — plano"
planejar
plano_resumo
if ! plano_tem_mudanca; then
  [ "${VERBO}" = "init" ] && doctor
  resultado "EM DIA" "nada a fazer."; exit 0
fi
if [ "${VERBO}" = "init" ]; then assinatura_do_init; fi
if [ "${DRY_RUN}" = "1" ]; then resultado "DRY-RUN" "nada foi escrito; rode sem --dry-run para aplicar."; exit 0; fi
confirmar
aplicar
if [ "${VERBO}" = "init" ]; then
  doctor
  dica="abra seu agente e peça a fase Define (ex.: /sdd-define ou /skill:sdd-define)."
  # Na branch padrão com remoto, o pre-commit recém-ligado (H6) recusaria o commit da própria instalação.
  case "$(hooks_estado)" in LIGADO*|ENCADEADO*) hooks_ativos=1 ;; *) hooks_ativos=0 ;; esac
  if [ "${hooks_ativos}" = 1 ] && na_branch_padrao_com_remoto; then
    dica="leve a instalação para uma branch nova antes de commitar (a branch padrão já tem remoto e o hook recusa commit direto): git switch -c sdd-open-init · depois, ${dica}"
  fi
  resultado "INSTALADO" "${dica}"
else
  resultado "SINCRONIZADO" "adaptadores regenerados a partir de .agents/skills/."
fi
