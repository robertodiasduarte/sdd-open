# Ledger da revisão — F33_ROADMAP

Rodada D1 (DESIGN): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `openrouter:qwen/qwen3.7-plus`
(diversidade: modelo). O revisor aprovou em 22 s sem achados; o script avisa que isso não conta como revisão.
Rodada D2 (DESIGN): revisor em contexto fresco (subagente da mesma sessão, sem a conversa; diversidade nenhuma),
sem pasta EXTERNAL_REVIEW: os 8 achados (R1 a R8, todos aplicados) estão no Advisor Ledger do DESIGN.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | `sdd/bin/trilha.sh:43` recusa nome que começa por `_`; DESIGN Decision 7 | nao | EXTERNAL_REVIEW_20261129-095503 |

Rodada 1 (código): mesmo par, revisor e auditor sem achados (US$ 0,12). Lida como rasa, como a D1: a revisão do código
em contexto fresco (subagente) segue no BUILD_REPORT.

sem achados: rodada=1 EXTERNAL_REVIEW_20261129-101258
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 2 (código, depois dos consertos C1 a C10 da revisão em contexto fresco): mesmo par, US$ 0,13.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | teste: `test_r1_rodada2_ledger_sem_data_dentro_usa_a_data_do_nome` (falha no código anterior); ordem pela data do nome quando falta `data:` | nao | EXTERNAL_REVIEW_20261129-114733 |
| R2 | LOW | APLICADA | rodada=2 | `sdd/bin/roadmap.sh` `conserto_pequeno`: `OSError` ⇒ não é conserto pequeno | nao | EXTERNAL_REVIEW_20261129-114733 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | DEFINE AT-005 dá 20 ao `proximo` e 2 ao `lint`; o `estado` avisa e tira o ▶ (C10, `test_c10_estado_sem_seta_quando_o_proximo_bloqueia`) | nao | EXTERNAL_REVIEW_20261129-114733 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 3 (código final): revisor sem achados; o auditor trouxe 1 novo, medido e rebatido. US$ 0,13.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | medido: commit às 23:30 -0300, `git log --format=%cd --date=format:%d/%m` dá `06/11` com TZ=UTC, Asia/Tokyo e America/Sao_Paulo (o `format:` usa o fuso do commit; só o `format-local:` usa o da máquina) | nao | EXTERNAL_REVIEW_20261129-115442 |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 4 (o conserto do print do teste, depois do CI vermelho da v2.31.0): mesmo par, US$ 0,39.

sem achados: rodada=4 EXTERNAL_REVIEW_20261129-142732
revisor2: dispensado rodada=4 — sem superfície de risco
