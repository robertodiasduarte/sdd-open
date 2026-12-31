# Ledger da revisão — KB_ACERTOS_s3

Revisão do código (rodada 1), sobre o diff inteiro da frente: revisor codex (gpt-6.1-sol), auditor openrouter:qwen/qwen3.7-plus. O programa da revisão não envia `sdd/reports/`, e os três achados dizem que faltam arquivos que moram ali. Eles estão no projeto, e o teste final rodou com eles. No conteúdo do conferidor, lido pelo anexo, nenhum defeito foi apontado.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/reports/evidence/KB_ACERTOS_s3/gate.sh` e `sdd/reports/evidence/KB_ACERTOS_s3/conferir.py` existem desde o commit 4fce9766; o teste final rodou por eles: `sdd/reports/evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log`, 55 partes, 0 com falha | nao | EXTERNAL_REVIEW_20261231-200619 | — |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=1 | os dois relatórios foram refeitos no commit 65dfd3be; o AT-005 passa em `sdd/reports/evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log` | nao | EXTERNAL_REVIEW_20261231-200619 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/reports/evidence/KB_ACERTOS_s3/fonte-precos.md` existe desde o commit 7ed6c839; o AT-002 lê o arquivo e passa em `sdd/reports/evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log` | nao | EXTERNAL_REVIEW_20261231-200619 | — |

revisor2: dispensado rodada=1 — sem superfície de risco
