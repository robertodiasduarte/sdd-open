# HANDOFF: ASSINATURA_SKILLS_BY_RDD

> Ficha da feature, 1 arquivo por feature. Vive no repositório (`sdd/handoffs/HANDOFF_ASSINATURA_SKILLS_BY_RDD.md`), não na memória de nenhum agente. Frente F54 da fila.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS_BY_RDD |
| **Objetivo** | Toda Release do `skills-by-rdd` sai com um atestado de origem, e o aluno confere a skill com o comando e o texto da F51. |
| **Status** | ✅ publicada no `skills-by-rdd` como `v1.12.0` (merge `f3581ac`, run 48370515522), 2026-12-09; assinatura conferida na Release real, sem login |
| **Última sessão** | 2026-12-10 |
| **Branch / pasta** | `f54-assinatura-skills-by-rdd` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f54-assinatura-skills-by-rdd`; o código, em `skills-by-rdd`, branch `f54-assinatura` |
| **Artefatos** | `sdd/archive/ASSINATURA_SKILLS_BY_RDD/` · `sdd/reports/evidence/ASSINATURA_SKILLS_BY_RDD/` · `sdd/releases/ASSINATURA_SKILLS_BY_RDD/` |
| **Verify Gate** | 🟢 0 em `f543380` do `skills-by-rdd` — `SKILLS_BY_RDD=<clone do skills-by-rdd> bash sdd/bin/verify-gate.sh --strict sdd/archive/ASSINATURA_SKILLS_BY_RDD/DEFINE_ASSINATURA_SKILLS_BY_RDD.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-09 · s1 · 1.12.0 · shipado · CONCERNS · deploy real, no repositório skills-by-rdd: PR 2, merge f3581ac, tag v1.12.0, run 48370515522 do release.yml; nada do pacote sdd-open mudou · trilha completa · 026870f
<!-- publicado:fim -->

## Feito

- O `release.yml` cria o atestado antes da Release e publica o `atestado.sigstore.json` e as notas com 1 comando por skill — prova: AT-001 a AT-003.
- O README traz o texto completo da F51 — prova: AT-004.
- Na `v1.12.0`, sem login, os 12 zips passam e os 12 alterados em 1 byte reprovam — prova: `evidence/ASSINATURA_SKILLS_BY_RDD/RELEASE_REAL.log`.
- Release imutável ligada no `skills-by-rdd` antes da `v1.12.0` (OK do Roberto) — prova: `isImmutable: true` na Release.

## Falta

1. ✨ `actions/checkout` v4.4.0 e `softprops/action-gh-release` v2.6.2 pedem Node 20, que o GitHub descontinuou; hoje rodam forçadas no Node 24. Trocar de versão quando houver uma provada com a Release imutável.
2. ✨ O `notas-assinatura.py` é cópia do Starter: mudança no texto curto precisa ser levada à mão.
3. ✅ A Release imutável do `sdd-starter` foi ligada em 2026-12-09, com OK próprio (ficha da F51).
4. Lint, landmines, drift, testes do diff e smokes foram pulados: slots vazios.
5. **Curadoria: na fila** (`sdd/curadoria/fila/ASSINATURA_SKILLS_BY_RDD/20261209T181424Z`): 4 deltas, 2 promoções, 0 candidatos.

Veredito 0d: 🟡 CONCERNS (itens 1 e 4, e o auditor trocado por falta de credencial); nada WAIVED.

## Definition of Done

- [x] Verify Gate verde: 5 ATs, 9 testes (vermelhos em `b774eeb`), 7 mutantes pegos.
- [x] Revisão externa sem achados, com ledger.
- [x] Release `v1.12.0` conferida com `gh attestation verify`, sem login.
- [x] Release imutável ligada no `skills-by-rdd`.

## ⛔ Landmines desta feature

- Revisão externa longa com o Mac na bateria: ele dorme e a conexão do revisor cai sem erro. Rode com `caffeinate -i`.
- Código em outro repositório: o `adversarial-review.sh` só lê o DEFINE e o DESIGN da pasta revisada; sem copiá-los para lá, a revisão roda sem contexto.

## Casos e testes em aberto

- Nenhum teste desta frente está vermelho.

## Eventos

- 2026-12-09 — 1ª revisão perdida com a suspensão do Mac; 2ª parou no auditor sem credencial; 3ª completa, sem achados.
- 2026-12-09 — com o OK do Roberto, Release imutável ligada no `skills-by-rdd`; PR 2 integrado e `v1.12.0` publicada.
- 2026-12-09 — com o OK do Roberto, Release imutável ligada no `sdd-starter` (`enabled: true`); vale da próxima Release em diante.
- 2026-12-10 — frente fechada a pedido do Roberto: branches já integradas (`sdd-open` e `skills-by-rdd`), as 2 pastas de trabalho removidas. Os itens ✨ 1 e 2 de "Falta" ficam como melhorias futuras, sem frente aberta.
