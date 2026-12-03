# Trocas da sdd-checar-ambiente para o starter: as skills se atualizam pelo npx, não pelo init.

## scripts/checar.sh
<<<< antes
               "git init, rode o init do sdd-open de novo (ele traz a skill sdd-iniciar-repo, que falta ao lado desta) e peça a sdd-iniciar-repo"
====
               "a skill sdd-iniciar-repo faz isso; atualize as skills: npx skills add robertodiasduarte/sdd-starter -a <claude-code ou codex> -g -y"
>>>> depois

## SKILL.md
<<<< antes
**8. Revisores da revisão adversarial** (só no modo normal, e só em projeto com `sdd/bin/adversarial-review.sh`)
- `review.revisor1` ou `review.auditor` vazios no `sdd/config.yaml` **e** no `git config` deste computador
  (`git config --get sdd.revisor1`, `sdd.auditor`) ⇒ ⚠️ "Os revisores da revisão adversarial não estão configurados —
  sem eles, a publicação pede para seguir sem revisão.", com a skill `sdd-configurar-revisores`.
- Revisor ou auditor no OpenRouter e a chave fora do ambiente (`[ -z "${OPENROUTER_API_KEY:-}" ]`, só a existência;
  nunca `echo`, `env` ou `ps`) ⇒ ⚠️ com a mesma skill. **Nunca 🔴**: a revisão se dispensa com motivo.
====
>>>> depois

## scripts/checar.sh
<<<< antes
# ── 8. revisores da revisão adversarial (F28) ────────────────────────────────
# Só em projeto com a revisão do SDD Open (o starter não tem). Nunca 🔴: a revisão se dispensa com motivo. A chave do
# OpenRouter só tem a existência testada; o valor nunca é lido. O slot do time (sdd/config.yaml) vence o git config.
revisor_de() {   # $1 = revisor1 | auditor
  local v
  v="$(awk -v k="$1" '
    /^[^[:space:]#]/ { dentro = ($0 ~ /^review:[[:space:]]*(#.*)?$/); next }
    dentro && $0 ~ "^[[:space:]]+" k ":" { sub("^[[:space:]]+" k ":[[:space:]]*", ""); sub(/[[:space:]]+#.*$/, ""); sub(/[[:space:]]+$/, "");
                                          gsub(/^["'\'']|["'\'']$/, ""); print; exit }' "${RAIZ}/sdd/config.yaml" 2>/dev/null)"
  [ -n "${v}" ] || v="$(git -C "${RAIZ}" config --get "sdd.$1" 2>/dev/null)"
  printf '%s' "${v}"
}
if [ -f "${RAIZ}/sdd/bin/adversarial-review.sh" ]; then
  REV1="$(revisor_de revisor1)"; AUD1="$(revisor_de auditor)"
  if [ -z "${REV1}" ] || [ -z "${AUD1}" ]; then
    add_arrumar "Os revisores da revisão adversarial não estão configurados — sem eles, a publicação pede para seguir sem revisão." \
                "peça ao agente: use a skill sdd-configurar-revisores (ela conduz passo a passo)"
  fi
  case "${REV1},${AUD1}" in
    *openrouter*)
      if [ -z "${OPENROUTER_API_KEY:-}" ]; then
        add_arrumar "A revisão adversarial usa o OpenRouter e a chave dele (OPENROUTER_API_KEY) não está no ambiente deste agente — a revisão vai parar por credencial." \
                    "peça ao agente: use a skill sdd-configurar-revisores (ela confere se a chave está gravada e diz o que falta)"
      fi ;;
  esac
fi
====
# (No starter não há revisão adversarial: o aviso dos revisores é só do SDD Open.)
>>>> depois

## SKILL.md
<<<< antes
- **Frente sem linha no roadmap** (só com `sdd/bin/roadmap.sh` no projeto; o `lint` saindo 11, sem a fila ⇒ nada): o
  `checar.sh` roda `roadmap.sh lint` e marca cada frente que ele acusa sem linha, com a skill `sdd-roadmap`; fila com erro ⇒
  um item com `bash sdd/bin/roadmap.sh lint`. Nunca 🔴.
- Se existir `sdd/config.yaml` no checkout principal (a primeira linha de
====
- Se existir `sdd/config.yaml` no checkout principal (a primeira linha de
>>>> depois

## scripts/checar.sh
<<<< antes
FRENTES_LISTA=""   # "<pasta>\t<branch>" de cada frente que existe no disco (lida no 4b)
wt=""; br=""; prunable=0
====
wt=""; br=""; prunable=0
>>>> depois

## scripts/checar.sh
<<<< antes
      if [ "${prunable}" -eq 0 ] && [ -d "${wt}" ] && [ -n "${br}" ]; then
        FRENTES_LISTA="${FRENTES_LISTA}${wt}	${br}
"
      fi
      if [ "${prunable}" -eq 1 ] || [ ! -d "${wt}" ]; then
====
      if [ "${prunable}" -eq 1 ] || [ ! -d "${wt}" ]; then
>>>> depois

## scripts/checar.sh
<<<< antes
# ── 4b. frentes sem linha na fila de frentes (F33 S2) ────────────────────────
# Só em projeto com o sdd/bin/roadmap.sh do SDD Open. Sem a fila (sdd/ROADMAP.md na branch padrão) o lint sai 11 e nada
# muda aqui. A linha do lint é procurada pelo trecho ASCII "worktree sem linha na fila: <branch> (" (LM-059: emoji no
# grep do Git Bash do Windows); o contrato da linha está em sdd/WORKFLOW_CONTRACTS.yaml (roadmap › linha_da_checar).
if [ -f "${RAIZ}/sdd/bin/roadmap.sh" ]; then
  RM_SAIDA="$("${BASH}" "${RAIZ}/sdd/bin/roadmap.sh" lint --raiz "${RAIZ}" 2>&1 </dev/null)"; RM_RC=$?
  if [ "${RM_RC}" -eq 2 ]; then
    add_arrumar "A fila de frentes (sdd/ROADMAP.md) tem erro de escrita — sem ela certa, o roadmap não diz a ordem das frentes." \
                "bash sdd/bin/roadmap.sh lint (mostra a linha e o conserto)"
  elif [ "${RM_RC}" -eq 0 ]; then
    while IFS='	' read -r rm_wt rm_br; do
      [ -n "${rm_br}" ] || continue
      if printf '%s\n' "${RM_SAIDA}" | LC_ALL=C grep -qF "worktree sem linha na fila: ${rm_br} ("; then
        add_arrumar "A frente ${rm_wt} (branch ${rm_br}) está sem linha no roadmap (sdd/ROADMAP.md)." \
                    "peça ao agente: use a skill sdd-roadmap para incluir a frente na fila (ou feche a worktree)"
      fi
    done <<EOF_RM
${FRENTES_LISTA}
EOF_RM
  fi
fi

# ── 5. ferramentas do projeto
====
# ── 5. ferramentas do projeto
>>>> depois

## SKILL.md
<<<< antes
skill do SDD duplicada e skill de terceiro sem conferência.
====
skill do SDD duplicada (global e no projeto).
>>>> depois

## SKILL.md
<<<< antes
linter que falta, skill de terceiro sem conferência.
====
linter que falta.
>>>> depois

## SKILL.md
<<<< antes
**9. Skills de terceiros sem conferência** (só no modo normal, e só em projeto com `sdd/bin/seguranca-skill.py`)
- O `checar.sh` roda `python3 -I -B sdd/bin/seguranca-skill.py --pendentes`, que olha as mesmas pastas de skills do item 7
  (também a skill em subpasta, como a auditoria acha)
  e compara cada skill de terceiro (nome fora de `sdd-*` e `ux-review-builder`) com o registro de conferência
  (`~/.sdd/skills-conferidas.tsv`, gravado pelo auditor, nunca por esta skill). Skill nova, alterada desde a última
  conferência ou conferida por versão antiga do auditor ("reconferir") ⇒ **uma** linha ⚠️ com quantas, até 10 nomes ("e mais N") e o pedido `/sdd-seguranca skill <pasta>`.
  Nunca 🔴: a linha some quando cada skill é conferida na versão atual. Skill cuja conferência mais recente deu "não
  instale" e que continua instalada ⇒ **outra** linha ⚠️, "conferida(s) e reprovada(s)", com o que fazer (tirar a skill e
  trocar as chaves). Sem Python 3.9, o item não aparece.

====
>>>> depois

## scripts/checar.sh
<<<< antes
# ── 9. skills de terceiros sem conferência (F36 S4) ──────────────────────────
# Só em projeto com o auditor do SDD Open (o starter não tem). Só lê: quem grava o registro de conferência
# (~/.sdd/skills-conferidas.tsv) é o próprio auditor. Uma linha ⚠️ até a versão atual de cada skill ser conferida;
# nunca 🔴. Sem um Python 3.9 que rode, o item não aparece.
if [ -f "${RAIZ}/sdd/bin/seguranca-skill.py" ]; then
  [ -f "${RAIZ}/sdd/bin/lib/python.sh" ] && . "${RAIZ}/sdd/bin/lib/python.sh"
  if tem python3 && python3 -B -c 'import sys; sys.exit(sys.version_info < (3, 9))' >/dev/null 2>&1; then
    PEND_RC=0
    PEND="$(cd "${RAIZ}" && python3 -I -B sdd/bin/seguranca-skill.py --pendentes 2>/dev/null </dev/null)" || PEND_RC=$?
    PEND_N="$(printf '%s\n' "${PEND}" | grep -c '^pendente: ')"
    # só com saída 1 E linhas de pendência: um Python que quebra também sai 1 (revisão, rodada 1)
    if [ "${PEND_RC}" -eq 1 ] && [ "${PEND_N}" -gt 0 ]; then
      # o nome pode ter espaço: tira o prefixo e tudo a partir de " (nova) ", " (alterada) " ou " (reconferir) "
      PEND_NOMES="$(printf '%s\n' "${PEND}" | grep '^pendente: ' \
                    | sed 's/^pendente: //; s/ (nova) .*$//; s/ (alterada) .*$//; s/ (reconferir) .*$//' \
                    | head -10 | awk 'NR > 1 { printf ", " } { printf "%s", $0 }')"
      [ "${PEND_N}" -gt 10 ] && PEND_NOMES="${PEND_NOMES} e mais $((PEND_N - 10))"
      add_arrumar "${PEND_N} skill(s) de terceiros sem conferência de segurança válida (nova, alterada ou conferida por versão antiga do auditor): ${PEND_NOMES}" \
                  "peça ao agente: /sdd-seguranca skill <pasta da skill>   (ou: python3 -I sdd/bin/seguranca-skill.py <pasta>)"
    fi
    # conferida e reprovada ("não instale") e instalada mesmo assim: linha própria, até ser tirada (F39, AT-004)
    REPR_N="$(printf '%s\n' "${PEND}" | grep -c '^reprovada: ')"
    if [ "${PEND_RC}" -eq 1 ] && [ "${REPR_N}" -gt 0 ]; then
      REPR_NOMES="$(printf '%s\n' "${PEND}" | grep '^reprovada: ' | sed 's/^reprovada: //; s/ (conferida e reprovada) .*$//' \
                    | head -10 | awk 'NR > 1 { printf ", " } { printf "%s", $0 }')"
      [ "${REPR_N}" -gt 10 ] && REPR_NOMES="${REPR_NOMES} e mais $((REPR_N - 10))"
      add_arrumar "${REPR_N} skill(s) de terceiros conferida(s) e reprovada(s) (o auditor disse \"não instale\") ainda instalada(s): ${REPR_NOMES}" \
                  "tire a skill (apague a pasta dela) e troque as chaves que ela pode ter lido"
    fi
  fi
fi
====
# (No starter não há o auditor de skills de terceiros: o aviso é só do SDD Open.)
>>>> depois
