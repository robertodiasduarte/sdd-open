#!/usr/bin/env bash
# sdd-higiene-dado: alarme de commit (pre-commit)
# Instalado pela skill sdd-higiene-dado (SDD Open by RDD) com o OK de quem usa este computador.
#
# Recusa o commit quando o que está indo para o git contém:
#   - chave secreta de serviço (Supabase, OpenAI e parecidas, Stripe, GitHub, AWS, chave privada), nas linhas
#     adicionadas; chave pública (anon, sb_publishable_) passa. O valor nunca aparece na mensagem;
#   - CPF ou CNPJ com dígito verificador válido (com ou sem pontuação), nas linhas adicionadas;
#   - arquivo de senhas (.env, .env.*; exceto .env.example e .env.sample);
#   - certificado com chave privada (.pfx, .p12, ou .pem que contém PRIVATE KEY);
#   - planilha nova (.xlsx, .xls, .ods, .csv), de qualquer tamanho.
#
# USO-INICIO
#   pre-commit.sh                          confere tudo o que está acima (é assim que o git o chama)
#   pre-commit.sh --so-chaves              só a chave secreta (os hooks do sdd-open, com o alarme desligado)
#   pre-commit.sh --dispensado ARQ LINHA   0 quando a linha do arquivo preparado, ou a de cima, traz a dispensa
#   pre-commit.sh --mascarar               repete a entrada com toda chave mascarada (o hook do sdd-open usa nas mensagens)
#   0 nada achado · 1 commit recusado (ou a conferência não rodou) · 64 erro de uso
# USO-FIM
# Chave falsa, de teste: na linha, ou na de cima, escreva  sdd-seguranca: aceito S11 — <motivo>
# Para pular só um commit, depois de conferir: git commit --no-verify
# Para remover este alarme: apague este arquivo (o caminho aparece na mensagem de recusa).
#
# Só lê o que está no stage; não altera nada. Requer bash, git e awk (macOS, Linux, Git Bash).

set -u

ACHADOS=""
NOMES=$'\n'
# Em duas partes: o gerador do starter reescreve o caminho inteiro de uma skill, e o endereço no GitHub sairia quebrado.
ROTEIRO="sdd-seguranca/references/TROCA_DE_CHAVE.md"
ROTEIRO=".agents/skills/${ROTEIRO}"
achado() { ACHADOS="${ACHADOS}  $1"$'\n'; }

# A dispensa vale com um motivo de 3 ou mais caracteres, como no segredos.py da sdd-release.
AWK_DISPENSA='
function dispensa(s) {
  if (!match(s, /sdd-seguranca:[ \t]*aceito[ \t]+S11[ \t]*(—|-)/)) return 0
  s = substr(s, RSTART + RLENGTH); sub(/(\*\/|-->).*$/, "", s)
  if (s ~ /^[ \t]*<motivo>/) return 0
  gsub(/[ \t\r]/, "", s); gsub(/[\200-\277]/, "", s)   # conta letras, não bytes: "já" são 2
  return length(s) >= 3
}
'

# As chaves secretas: tradução da expressão da ficha S11 do CATALOGO_SEGURANCA.md (sdd-seguranca) para o awk, que não
# tem \b nem (?=…): a fronteira e o dígito do sk- são conferidos no programa. tests/test_f60_chave_secreta.py refaz a
# tradução e reprova a cópia diferente: mude a ficha, não esta linha. Num here-doc, que não processa as aspas.
IFS= read -r CHAVES_RE <<'FIM_RE'
-----BEGIN [A-Z ]*PRIVATE KEY-----|sk-(proj-|svcacct-|admin-)?[A-Za-z0-9_-]{32,}|[rs]k_live_[A-Za-z0-9]{16,}|gh[posu]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|A[KS]IA[0-9A-Z]{16}|sb_secret_[A-Za-z0-9_-]{20,}|eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]*(InNlcnZpY2Vfcm9sZS|ic2VydmljZV9yb2xlI|JzZXJ2aWNlX3JvbGUi)[A-Za-z0-9_-]*\.[A-Za-z0-9_-]{10,}|SERVICE_ROLE[A-Z_]*['"]?[[:space:]]*[:=][[:space:]]*['"]?eyJ[A-Za-z0-9_-]{10,}
FIM_RE

# Achar e mascarar: o mesmo código para o conteúdo do commit e para o --mascarar.
AWK_CHAVES='
# [classe]{n,} e [classe]{n} viram repetição escrita: o mawk do Ubuntu e do Debian não lê o intervalo.
function expande(r,   o, a, q, c, n, m, i, k) {
  o = ""
  while (match(r, /\{[0-9]+,?\}/)) {
    q = substr(r, RSTART + 1, RLENGTH - 2); a = substr(r, 1, RSTART - 1); r = substr(r, RSTART + RLENGTH)
    k = length(a); while (k > 0 && substr(a, k, 1) != "[") k--
    c = substr(a, k); n = q + 0; m = ""; for (i = 1; i < n; i++) m = m c
    o = o a m (q ~ /,/ ? c "*" : "")
  }
  return o r
}
# A próxima chave de s a partir do caractere i: começo em CI, tamanho em CT; 0 quando não há.
function proxima(s, i,   v, p, d, r) {
  r = substr(s, i)
  while (match(r, CHAVES)) {
    v = substr(r, RSTART, RLENGTH); d = substr(r, RSTART + RLENGTH, 1); i += RSTART - 1
    p = (i > 1) ? substr(s, i - 1, 1) : ""
    if (!((v ~ /^[a-zA]/ && p ~ /[A-Za-z0-9_]/) || (v ~ /^sk-/ && v !~ /[0-9]/) || (v ~ /^A[KS]IA/ && d ~ /[A-Za-z0-9_]/))) {
      CI = i; CT = length(v); return 1
    }
    i++; r = substr(s, i)
  }
  return 0
}
# O único lugar que escreve uma chave: o começo público, "…" e os 4 últimos (só com 16 ou mais depois do começo).
function mascara(v,   p) {
  if (v ~ /^-----BEGIN/) return v "…"
  p = ""
  if (match(v, /^(sk-(proj-|svcacct-|admin-)?|[rs]k_live_|gh[posu]_|github_pat_|A[KS]IA|sb_secret_|eyJ|SERVICE_ROLE[^.]*eyJ)/)) p = substr(v, 1, RLENGTH)
  v = substr(v, length(p) + 1)
  return p "…" (length(v) >= 16 ? substr(v, length(v) - 3) : "")
}
function tipo_de(v) {
  if (v ~ /^sb_secret_/) return "chave secreta do Supabase"
  if (v ~ /^(eyJ|SERVICE_ROLE)/) return "chave service_role do Supabase"
  if (v ~ /^sk-/) return "chave sk- (OpenAI e parecidas)"
  if (v ~ /^[rs]k_live_/) return "chave secreta do Stripe"
  if (v ~ /^g/) return "chave de acesso do GitHub"
  if (v ~ /^A/) return "chave de acesso da AWS"
  return "chave privada (PEM)"
}
function limpa(s,   o, i) {   # o nome do arquivo também pode trazer uma chave
  o = ""; i = 1
  while (proxima(s, i)) {   # SERVICE_ROLE…=eyJ… casa só com o cabeçalho do JWT: as outras duas partes vão junto
    if (substr(s, CI) ~ /^SERVICE_ROLE/ && match(substr(s, CI + CT), /^\.[A-Za-z0-9_-]+(\.[A-Za-z0-9_-]+)?/)) CT += RLENGTH
    o = o substr(s, i, CI - i) mascara(substr(s, CI, CT)); i = CI + CT
  }
  return o substr(s, i)
}
'

SO_CHAVES=""
case "${1:-}" in
  "") ;;
  --so-chaves) SO_CHAVES=1 ;;
  --dispensado)
    [ $# -eq 3 ] || { echo "Uso: pre-commit.sh --dispensado ARQ LINHA" >&2; exit 64; }
    git show ":$2" 2>/dev/null | HD_LINHA="$3" LC_ALL=C awk "${AWK_DISPENSA}"'
      BEGIN { n = ENVIRON["HD_LINHA"] + 0; r = 1 }
      NR == n - 1 || NR == n { if (dispensa($0)) r = 0 }
      END { exit r }'
    exit $? ;;
  --mascarar)
    HD_CHAVES="${CHAVES_RE}" LC_ALL=C awk "${AWK_CHAVES}"'BEGIN { CHAVES = expande(ENVIRON["HD_CHAVES"]) } { print limpa($0) }'
    exit $? ;;
  *) echo "Uso: pre-commit.sh [--so-chaves | --mascarar | --dispensado ARQ LINHA]" >&2; exit 64 ;;
esac


# ── 1. pelo nome do arquivo ──────────────────────────────────────────────────
# --no-renames: arquivo renomeado aparece como novo (A), então é conferido de novo.
[ -n "${SO_CHAVES}" ] || while IFS= read -r -d '' status && IFS= read -r -d '' arq; do
  # F16W2: nome sem basename/tr (2 processos por arquivo pesam no Git Bash); a caixa, pelo nocasematch do case
  base="${arq##*/}"
  while [ "${base%$'\n'}" != "${base}" ]; do base="${base%$'\n'}"; done   # o \n do fim sai, como no $(basename)
  motivo=""
  shopt -s nocasematch
  case "${base}" in
    .env.example|.env.sample) ;;
    .env|.env.*) motivo="arquivo de senhas (.env)" ;;
    *.pfx|*.p12) motivo="certificado digital com chave privada (ex.: certificado A1)" ;;
    *.pem) git show ":${arq}" 2>/dev/null | grep -q "PRIVATE KEY" && motivo="chave privada (.pem com PRIVATE KEY)" ;;
    *.xlsx|*.xls|*.ods|*.csv) [ "${status}" = "A" ] && motivo="planilha nova (pode conter dado de cliente)" ;;
  esac
  shopt -u nocasematch
  if [ -n "${motivo}" ]; then
    achado "${arq}: ${motivo}"
    NOMES="${NOMES}${arq}"$'\n'
  fi
done < <(git diff --cached --name-status -z --no-renames --diff-filter=ACM)
if [ -n "${ACHADOS}" ]; then   # o nome do arquivo pode trazer uma chave; sem o awk, a recusa sai sem o nome
  ACHADOS="$(set -o pipefail; printf '%s' "${ACHADOS}" | HD_CHAVES="${CHAVES_RE}" LC_ALL=C awk "${AWK_CHAVES}"'BEGIN { CHAVES = expande(ENVIRON["HD_CHAVES"]) } { print limpa($0) }' 2>/dev/null)" \
    && [ -n "${ACHADOS}" ] || ACHADOS="  arquivo recusado pelo nome (não consegui mostrar qual: o awk falhou)"
  ACHADOS="${ACHADOS}"$'\n'
fi

# ── 2. chave secreta e CPF/CNPJ nas linhas adicionadas ───────────────────────────────────────
# Só arquivos de texto (o git marca binário como "Binary files differ" e não mostra linhas).
# Pesos do dígito verificador calculados por fórmula, não escritos como sequência de dígitos.
# LC_ALL=C: CSV exportado do Excel no Windows vem em Latin-1; num terminal UTF-8 o awk
# pararia no primeiro acento e o CPF desse arquivo passaria sem alarme.
# -U1: a linha de cima traz a dispensa e o cabeçalho da chave privada; linha de contexto nunca vira achado sozinha.
CONTEUDO="$(set -o pipefail
git -c core.quotePath=false diff --cached -U1 --no-color --no-renames --no-ext-diff --no-textconv \
  --src-prefix=a/ --dst-prefix=b/ --diff-filter=ACM 2>/dev/null \
| HD_NOMES="${NOMES}" HD_SO_CHAVES="${SO_CHAVES}" HD_CHAVES="${CHAVES_RE}" LC_ALL=C awk "${AWK_DISPENSA}${AWK_CHAVES}"'
function acusa(n, v) {
  print limpa(arq) ":" n ": " tipo_de(v) " " mascara(v)
}
function corpo_pem(s) { return s ~ CORPO }
# Uma linha do arquivo novo; nova = 1 quando este commit a acrescenta.
function confere(s, nova,   i, v) {
  if (pem && corpo_pem(s) && (pem_nova || nova)) { if (!pem_aceita) acusa(linha - 1, pem_v) }
  pem = 0
  if (s ~ /sk-|[rs]k_live_|gh[posu]_|github_pat_|AKIA|ASIA|sb_secret_|eyJ|PRIVATE KEY/) {
    aceita = dispensa(s) || dispensa(cima); i = 1
    while (proxima(s, i)) {
      v = substr(s, CI, CT); i = CI + CT
      if (v ~ /^-----BEGIN/) {   # só o cabeçalho é documentação: vale com o corpo na mesma linha ou na de baixo
        if (corpo_pem(substr(s, i))) { if (nova && !aceita) acusa(linha, v) }
        else { pem = 1; pem_nova = nova; pem_aceita = aceita; pem_v = v }
      } else if (nova && !aceita) acusa(linha, v)
    }
  }
  cima = s
}
function repetido(s,   i) { for (i = 2; i <= length(s); i++) if (substr(s, i, 1) != substr(s, 1, 1)) return 0; return 1 }
function cpf_ok(s,   i, t, r) {
  if (repetido(s)) return 0
  t = 0; for (i = 1; i <= 9; i++) t += substr(s, i, 1) * (11 - i)
  r = (t * 10) % 11; if (r == 10) r = 0; if (r != substr(s, 10, 1) + 0) return 0
  t = 0; for (i = 1; i <= 10; i++) t += substr(s, i, 1) * (12 - i)
  r = (t * 10) % 11; if (r == 10) r = 0; return r == substr(s, 11, 1) + 0
}
function cnpj_ok(s,   i, t, r, w) {
  if (repetido(s)) return 0
  t = 0; for (i = 1; i <= 12; i++) { w = (i <= 4) ? 6 - i : 14 - i; t += substr(s, i, 1) * w }
  r = t % 11; r = (r < 2) ? 0 : 11 - r; if (r != substr(s, 13, 1) + 0) return 0
  t = 0; for (i = 1; i <= 13; i++) { w = (i <= 5) ? 7 - i : 15 - i; t += substr(s, i, 1) * w }
  r = t % 11; r = (r < 2) ? 0 : 11 - r; return r == substr(s, 14, 1) + 0
}
BEGIN {
  SO_CHAVES = ENVIRON["HD_SO_CHAVES"]; CHAVES = expande(ENVIRON["HD_CHAVES"])
  CORPO = expande("^([[:space:]]|\\\\n|\\\\r)*[A-Za-z0-9+/=]{40,}")
  D2 = "[0-9][0-9]"; D3 = "[0-9][0-9][0-9]"; D4 = "[0-9][0-9][0-9][0-9]"
  CPF_M = "^" D3 "\\." D3 "\\." D3 "-" D2 "$"
  CNPJ_M = "^" D2 "\\." D3 "\\." D3 "/" D4 "-" D2 "$"
  n = split(ENVIRON["HD_NOMES"], l, "\n"); for (i = 1; i <= n; i++) if (l[i] != "") pular[l[i]] = 1
}
# Cabeçalho de arquivo só entre "diff --git" e o primeiro "@@": uma linha de conteúdo que
# comece com "++ " não é confundida com o nome do arquivo.
/^diff --git / { cab = 1; next }
cab && /^\+\+\+ / { arq = substr($0, 5); sub(/\t$/, "", arq); sub(/^b\//, "", arq); next }
/^@@ / { cab = 0; split($3, h, ","); linha = substr(h[1], 2) + 0; cima = ""; pem = 0; next }
cab || /^[-\\]/ { next }
# Arquivo já recusado pelo nome também tem a chave apontada; só o .pem não, porque a recusa dele já é a chave.
function pula_chave() { return (arq in pular) && tolower(arq) ~ /\.pem$/ }
!/^\+/ { if (!pula_chave()) confere(substr($0, 2), 0); linha++; next }
{
  if (!pula_chave()) confere(substr($0, 2), 1)
  if (!SO_CHAVES && !(arq in pular)) {
    n = split(substr($0, 2), tok, /[^0-9A-Za-z.\/_-]+/)
    for (i = 1; i <= n; i++) {
      t = tok[i]; sub(/^[.\/-]+/, "", t); sub(/[.\/-]+$/, "", t)
      tipo = ""
      if (t ~ CPF_M || t ~ CNPJ_M) { d = t; gsub(/[^0-9]/, "", d) }
      else if (t ~ /^[0-9]+$/) d = t
      else continue
      if (length(d) == 11 && cpf_ok(d)) tipo = "CPF " substr(d, 1, 3) ".***.***-" substr(d, 10, 2)
      else if (length(d) == 14 && cnpj_ok(d)) tipo = "CNPJ " substr(d, 1, 2) ".***.***/****-" substr(d, 13, 2)
      if (tipo != "") {
        qtd[arq]++
        if (qtd[arq] <= 3) print arq ":" linha ": " tipo
        else if (qtd[arq] == 4) print arq ": (mais números no mesmo arquivo)"
      }
    }
  }
  linha++
}
')"
RC=$?
[ "${RC}" -eq 0 ] || achado "não consegui conferir o conteúdo deste commit (o git ou o awk saiu ${RC}); sem a conferência, ele não passa"
[ -f "${ROTEIRO}" ] || ROTEIRO="https://github.com/robertodiasduarte/sdd-open/blob/main/${ROTEIRO}"   # alarme sem o pacote ao lado
TEM_CHAVE=""
case "${CONTEUDO}" in *": chave "*) TEM_CHAVE=1 ;; esac
[ -n "${CONTEUDO}" ] && while IFS= read -r l; do achado "${l}"; done <<< "${CONTEUDO}"

[ -z "${ACHADOS}" ] && exit 0

# Como desinstalar depende de onde o alarme mora. Com core.hooksPath definido, ele roda pelo dispatcher do
# sdd-open (sdd/hooks) e sai por `alarme.sh desinstalar`; sem hooksPath, é o arquivo em <git-common-dir>/hooks.
# Nunca `git rev-parse --git-path hooks/pre-commit`: ele segue o core.hooksPath e o `rm` apagaria o dispatcher.
if [ -n "$(git config --get core.hooksPath 2>/dev/null || true)" ]; then
  DESINSTALAR='Para desinstalar o alarme: bash .agents/skills/sdd-higiene-dado/scripts/alarme.sh desinstalar'
else
  COMMON="$(git rev-parse --git-common-dir 2>/dev/null)"
  case "${COMMON}" in /*|[A-Za-z]:[\\/]*) ;; *) COMMON="$(git rev-parse --show-toplevel)/${COMMON}" ;; esac
  DESINSTALAR="Para desinstalar o alarme: rm \"${COMMON}/hooks/pre-commit\""
fi
{
  printf '\nsdd-higiene-dado: commit recusado. Encontrei o que não deveria ir para o git:\n\n'
  printf '%s\n' "${ACHADOS}"
  cat <<'TXT'
Por que importa: o que entra no git fica no histórico e vai junto em todo push.
Apagar depois não desfaz: quem já copiou o repositório continua com o dado.

TXT
  if [ -n "${TEM_CHAVE}" ]; then
    cat <<TXT
Chave secreta:
  1. Tire o valor do arquivo e leia-o de uma variável de ambiente.
  2. A chave já saiu deste computador (push, conversa, print)? Apagar não basta: revogue ou troque a chave,
     atualize a variável, publique de novo e confira que a antiga parou.
     Passo a passo: ${ROTEIRO}
  3. É chave falsa, de teste? Na linha, ou na de cima: sdd-seguranca: aceito S11 — <motivo>
  Agente de IA: não mostre o valor e não escreva a dispensa sem o OK explícito da pessoa.

TXT
  fi
  cat <<'TXT'
Como corrigir:
  1. Tire o arquivo deste commit:      git restore --staged "<arquivo>"
  2. Se ele nunca deve ir para o git:  echo "<arquivo>" >> .gitignore
  3. Se o dado é necessário, use um fictício ou anonimizado.

Se você conferiu e o dado é fictício ou autorizado, grave mesmo assim:
  git commit --no-verify
Isso pula o alarme só neste commit. Agente de IA: não use --no-verify sem o OK
explícito da pessoa.

TXT
  [ -n "${SO_CHAVES}" ] || printf '%s\n\n' "${DESINSTALAR}"
} >&2
exit 1
