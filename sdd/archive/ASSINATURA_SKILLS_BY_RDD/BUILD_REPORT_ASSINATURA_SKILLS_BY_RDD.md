# BUILD REPORT: ASSINATURA_SKILLS_BY_RDD, assinatura das Releases do skills-by-rdd

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS_BY_RDD (F54) |
| **Date** | 2026-12-09 |
| **DEFINE** | [DEFINE_ASSINATURA_SKILLS_BY_RDD.md](../features/DEFINE_ASSINATURA_SKILLS_BY_RDD.md) |
| **DESIGN** | [DESIGN_ASSINATURA_SKILLS_BY_RDD.md](../features/DESIGN_ASSINATURA_SKILLS_BY_RDD.md) |
| **Status** | Complete |

---

## Summary

A receita da F51 no `skills-by-rdd` (branch `f54-assinatura`, `f543380`): o `release.yml` cria o atestado sobre o
`SHA256SUMS.txt` antes da Release e publica o `atestado.sigstore.json`; as notas trazem 1 comando por skill; o README
troca "Verificar o download" pelo texto completo da F51; os testes rodam no CI e antes de cada Release.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| as do DESIGN | LM-001, LM-002, LM-003, LM-058 | ✔ tratado | mutantes, testes vermelhos antes, commit antes da revisão, `test -f` no gate |

---

## Candidatos ao playbook

nenhum candidato

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 5 arquivos, receita pronta |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo até a Release (Roberto, 09/12/2026) |
| Refatorar | ligado; nada a refatorar |

---

## Drift detectado

nenhum

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_assinatura.py` (skills-by-rdd) | ✅ |
| `scripts/notas-assinatura.py` (skills-by-rdd; idêntico ao do Starter, conferido com `cmp`) | ✅ |

---

## Verification Results

lint: slot vazio (os 2 repositórios não têm `project.lint_cmd`)
tipos: slot vazio

---

## Qualidade (avisos)

não medido: o `metricas-diff.sh` lê o diff deste repositório, e o código está no `skills-by-rdd`.

---

## Contrato de aceite

N.A. (1 camada): workflow, script e texto; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | atestado sobre o `SHA256SUMS.txt` antes da Release, publicado junto | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-001.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-001.log` |
| AT-002 | atestado falhou: nenhuma Release (7 mutantes) | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-002.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-002.log` |
| AT-003 | notas com 1 comando por arquivo, resposta, falsos alarmes e link | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-003.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-003.log` |
| AT-004 | README com o texto em ordem, sem prometer segurança | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-004.antes.log` (vermelho) | true | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-004.log` |
| AT-005 | as checagens de hoje e um zip por skill | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-005.antes.log` (verde, shall continue to) | true | `evidence/ASSINATURA_SKILLS_BY_RDD/AT-005.log` |

Os logs saem do `evidence/ASSINATURA_SKILLS_BY_RDD/evidencia.sh`: `antes` numa cópia de `b774eeb` com o teste final, depois numa cópia da branch.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/ASSINATURA_SKILLS_BY_RDD/verify_gate.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada)

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ASSINATURA_SKILLS_BY_RDD.md`: revisor e auditor sem achados; diversidade de vendor.

---

## Segurança

nenhum item recusado ou adiado no Define.

---

## Final Status

### Overall: ✅ COMPLETE

A prova na Release real (12 zips conferidos sem login, 1 alterado reprovando) é da fase Release.

---

## Next Step

**Ready for:** `/sdd-release ASSINATURA_SKILLS_BY_RDD`
