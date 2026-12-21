# Ledger da revisão — SDD_DESIGN_CONFERIDO_s1

Revisão do DESIGN (rodadas D): revisor codex, auditor openrouter:deepseek/deepseek-v4-flash, diversidade vendor. A
revisão do DESIGN é dispensável pela regra (2 arquivos novos) e foi feita como primeiro caso real da fatia.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN 1.1, Decisions 5 e 6: HIGH sem veredito ou com outro valor também barra | nao | EXTERNAL_REVIEW_20261221-065153 |
| N1 | HIGH | APLICADA | rodada=D1 | DEFINE 1.1, AT-008 e a regra da trava; DESIGN 1.1, Decision 6: advisor-ledger é o registro da transição | nao | EXTERNAL_REVIEW_20261221-065153 |

revisor2: dispensado rodada=D1 — sem superfície de risco
sem achados: rodada=D2 EXTERNAL_REVIEW_20261221-065443
revisor2: dispensado rodada=D2 — sem superfície de risco
concluída: rodada=D2 design_sha256=0c13ceec8db49f7784905d05c4bf3acad828f832efefd16701f7c49c759d8256 EXTERNAL_REVIEW_20261221-065443

Revisão do código (passo 5c, rodadas numéricas): revisor codex, auditor openrouter:deepseek/deepseek-v4-flash, desempate
claude no R1 (refutado), diversidade vendor.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | tests/test_f88_design_conferido.py: FRASE_ESCONDIDA é a fixture do AT-011 (S18 aplicado no DEFINE), que prova a frase dentro da cerca; o desempate refutou | nao | EXTERNAL_REVIEW_20261221-072820 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at008_conclusao_de_exemplo_em_cerca_longa_nao_vale` (evidence/SDD_DESIGN_CONFERIDO_s1/REVISAO-R2.antes.log vermelho, REVISAO-R2.log verde); sdd/bin/sdd-fluxo.sh sem_cerca linha a linha | sim | EXTERNAL_REVIEW_20261221-072820 |
| R3 | MED | REBATIDA_EVIDENCIA | rodada=1 | `git ls-files sdd/config.yaml` vazio: o arquivo é local e não está em commit nenhum; a revisão leu a pasta de trabalho | nao | EXTERNAL_REVIEW_20261221-072820 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | sdd/bin/adversarial-review.sh:738: DOC_SDD casa `/DESIGN_` em qualquer ponto; `./sdd/features/DESIGN_X.md` e `./DESIGN_X.md` dão True | nao | EXTERNAL_REVIEW_20261221-072820 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | sdd/bin/sdd-fluxo.sh highs_abertos: `len(c) < 4` é conferido antes de ler c[0] a c[3] | nao | EXTERNAL_REVIEW_20261221-072820 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 42 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=2 | o mesmo R3 da rodada 1: `git ls-files sdd/config.yaml` vazio, arquivo local fora de commit | nao | EXTERNAL_REVIEW_20261221-073355 |
| R2 | MED | APLICADA | rodada=2 | teste: `test_at005_ledger_terminando_em_cerca_aberta_nao_recebe_conclusao` (REVISAO-r2-R2.antes.log vermelho, REVISAO-r2-R2.log verde); o loop sai 64 sem gravar; a falha antiga era segura (o seguir parava) | nao | EXTERNAL_REVIEW_20261221-073355 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 42 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R1 da rodada 1: FRASE_ESCONDIDA é a fixture do AT-011; o desempate refutou de novo | nao | EXTERNAL_REVIEW_20261221-140022 |
| R2 | HIGH | APLICADA | rodada=3 | teste: `test_at008_linha_dentro_de_outro_campo_nao_vale` (REVISAO-r3-R2.antes.log vermelho, REVISAO-r3-R2.log verde); sdd/bin/sdd-fluxo.sh: a trava só lê o campo da raiz do ledger | sim | EXTERNAL_REVIEW_20261221-140022 |
| R3 | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R3 da rodada 1: `git ls-files sdd/config.yaml` vazio, arquivo local fora de commit | nao | EXTERNAL_REVIEW_20261221-140022 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | sdd/bin/sdd-fluxo.sh loop com --rodada D1 e achado aberto roda, sai 10 e manda para --rodada D2 (tests/test_f88_design_conferido.py:396) | nao | EXTERNAL_REVIEW_20261221-140022 |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 47 arquivos (limiar 8))

Teto (D4), 2026-12-21: Roberto decidiu não fazer a 4ª rodada. O conserto do R2 da rodada 3 (1 linha no sdd-fluxo.sh) vai à
publicação coberto por teste, sem a 2ª opinião de outro modelo.
