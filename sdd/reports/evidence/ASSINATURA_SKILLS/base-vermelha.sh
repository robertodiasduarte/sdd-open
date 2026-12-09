#!/usr/bin/env bash
# base-vermelha.sh — evidência por AT da F51, antes e depois, com o MESMO comando na 1ª linha dos 2 logs.
#   sem argumento: código de ANTES (070e182, o commit do DESIGN) → AT-nnn.antes.log
#   --depois:      código de HEAD                                 → AT-nnn.log
# A cópia é `git archive` sem .git (LM-006); no antes, o teste final (tests/test_f51_assinatura.py) e a infraestrutura
# de teste (tests/apoio.py) do build vão por cima. Cada log termina com o exit DO UNITTEST (nunca de um filtro).
# AT-010 (shall continue to): as 5 suítes antigas.
# Uso: bash sdd/reports/evidence/ASSINATURA_SKILLS/base-vermelha.sh [--depois]   (da raiz do repositório)
set -u
E="sdd/reports/evidence/ASSINATURA_SKILLS"
if [ "${1:-}" = "--depois" ]; then REF="$(git rev-parse --short HEAD)"; SUF=""; QUANDO="HEAD ${REF}"
else REF=070e182; SUF=".antes"; QUANDO="${REF}, antes do código"; fi
C="$(mktemp -d)"; trap 'rm -rf "${C}"' EXIT
git archive "${REF}" | tar -x -C "${C}"
[ -n "${SUF}" ] && cp tests/test_f51_assinatura.py tests/apoio.py "${C}/tests/"
for c in AT001_ReleaseDoSddOpen AT002_ReleaseDoStarter AT003_FalhaNoAtestadoNaoPublica AT004_Conferida \
         AT005_Reprovada AT006_NaoConferida AT007_ComandoDoReadmeDeVerdade AT008_TextoDoAluno AT009_Notas; do
  n="${c:2:3}"
  {
    echo "\$ cd tests && python3 -B -m unittest -v test_f51_assinatura.${c}"
    echo "# cópia de ${QUANDO}, sem .git"
    (cd "${C}/tests" && python3 -B -m unittest -v "test_f51_assinatura.${c}" 2>&1); rc=$?
    echo "[exit=${rc}]"
  } > "${E}/AT-${n}${SUF}.log"
done
S5="test_f22_upgrade.py test_f22_versao.py test_sdd_open.py test_f17c_gerador.py test_f26_marca_starter.py"
{
  echo "\$ for s in ${S5}; do python3 -B -m unittest discover -s tests -p \$s || rc=1; done"
  echo "# cópia de ${QUANDO}, sem .git"
  rc=0
  for s in ${S5}; do (cd "${C}" && python3 -B -m unittest discover -s tests -p "${s}" 2>&1) || rc=1; done
  echo "[exit=${rc}]"
} > "${E}/AT-010${SUF}.log"
for f in "${E}"/AT-0*"${SUF}".log; do case "${f}" in *.sabotagem.log) continue;; esac; [ -n "${SUF}" ] || case "${f}" in *.antes.log) continue;; esac; printf '%s %s\n' "${f##*/}" "$(tail -1 "${f}")"; done
