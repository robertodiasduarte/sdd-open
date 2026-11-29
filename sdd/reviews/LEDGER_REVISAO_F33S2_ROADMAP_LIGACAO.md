# Ledger da revisão — F33S2_ROADMAP_LIGACAO

Rodada D1 (DESIGN): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `openrouter:qwen/qwen3.7-plus`
(diversidade: modelo; US$ 0,02 na OpenRouter). Um achado só, fora de foco (julgou o DESIGN como o código): lida como
rasa. Rodada D2 (DESIGN): revisor em contexto fresco (subagente sem a conversa; diversidade nenhuma), sem pasta
EXTERNAL_REVIEW: os 11 achados estão no Advisor Ledger do DESIGN.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | revisão de DESIGN; o código nasce no Build (DESIGN, File Manifest) | nao | EXTERNAL_REVIEW_20261129-161953 |

revisor2: dispensado rodada=D1 — sem superfície de risco

Rodada 1 (código): mesmo par, US$ 0,06. Um achado médio, rebatido com evidência. A revisão do código em contexto fresco
(subagente que executou casos; diversidade nenhuma; sem pasta EXTERNAL_REVIEW) achou 8 defeitos, todos consertados com
teste (BUILD_REPORT, Advisor Ledger); os testes novos falham contra `187015b` (`REVISAO-CODIGO.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=1 | `sdd/bin/roadmap.sh:582` (`encerrada` exige `not disco`): a descartada com worktree aberta fica aberta; travado em `AT005_K5.test_descartada_com_worktree_aberta_continua_bloqueando` | nao | EXTERNAL_REVIEW_20261129-164549 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 36 arquivos (limiar 8))

Rodada 2 (código, depois dos consertos da revisão fresca): mesmo par, US$ 0,05.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `tests/test_f33_roadmap.py` sem mudança e verde (42 testes, `AT-010.antes.log` e `GATE.log`): nenhum caso da S1 tem frente sem começar acima de uma aberta; o item 3 do manifest do DESIGN passou a "Keep" (1.2) | nao | EXTERNAL_REVIEW_20261129-170355 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 36 arquivos (limiar 8))

Rodada 3 (código final da rodada 2): mesmo par, US$ 0,05. O revisor não achou nada; o auditor achou 1 (N1).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=3 | só o `mover` compara a ordem; os outros verbos, o conteúdo do bloco; `AT003_PushRecusado.test_editar_com_frente_incluida_por_outra_sessao_grava_as_duas` falha contra `4cd8be5` (`REVISAO-RODADA3.antes.log`) | nao | EXTERNAL_REVIEW_20261129-170859 |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 36 arquivos (limiar 8))

Rodada 4 (código com o conserto do N1): o revisor não achou nada; o auditor passou do teto de 15 min (exit 67).

sem resultado: rodada=4 EXTERNAL_REVIEW_20261129-171532 — auditor openrouter:qwen/qwen3.7-plus passou do teto de tempo (exit 67)

Rodada 5 (o mesmo código, de novo): mesmo par, US$ 0,17; revisor e auditor sem achados. Lida como a conferência do
conserto de 10 linhas do N1, sobre um código que a revisão fresca já atacou executando casos.

sem achados: rodada=5 EXTERNAL_REVIEW_20261129-173205
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 36 arquivos (limiar 8))

Rodada 6 (código depois do 1º Verify Gate: 2 versões fixadas em testes): o revisor terminou; o auditor qwen passou do
teto de novo (exit 67).

sem resultado: rodada=6 EXTERNAL_REVIEW_20261129-182757 — auditor openrouter:qwen/qwen3.7-plus passou do teto de tempo (exit 67)

Rodada 7 (o mesmo código): revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `claude` (diversidade: vendor; o auditor
pela assinatura, US$ 1,20 nominal); sem achados. É a revisão conferida desta versão do código.

sem achados: rodada=7 EXTERNAL_REVIEW_20261129-183114
revisor2: dispensado rodada=7 — sem superfície de risco (regra antiga: 38 arquivos (limiar 8))
