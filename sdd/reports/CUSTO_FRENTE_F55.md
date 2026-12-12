# Custo da frente — F55

> Gerado por `sdd/bin/custo-feature.sh --frente F55` em 2026-12-12 16:15 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| ASSINATURA_NA_INSTALACAO | — | — | — | — | n/d | n/d |
| ASSINATURA_INSTALACAO | 605185 | 405364 | 45574561 | 2240445 | 0.0269 | ≈35.3316 |
| ASSINATURA_VERIFICAR | 710876 | 341388 | 73162035 | 1154672 | 0.0196 + n/d | ≈31.4086 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 100 | 45258 | 6871825 | 330208 | 0.0000 | 4.9216 |
| ↳ modelo claude · claude-opus-5-5 | 100 | 45258 | 6871825 | 330208 | 0.0000 | 4.9216 |
| design | 216 | 92558 | 26853281 | 343152 | 0.0000 | 9.9679 |
| ↳ modelo claude · claude-opus-5-5 | 216 | 92558 | 26853281 | 343152 | 0.0000 | 9.9679 |
| build | 182 | 83897 | 17095441 | 268572 | 0.0000 + n/d | 7.2463 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 182 | 83897 | 17095441 | 268572 | 0.0000 | 7.2463 |
| ↳ modelo — · sem modelo | 0 | 0 | 0 | 0 | n/d | n/d |
| release | 260 | 114462 | 18612116 | 1002715 | 0.0000 | 14.0344 |
| ↳ modelo claude · claude-opus-5-5 | 260 | 114462 | 18612116 | 1002715 | 0.0000 | 14.0344 |
| brainstorm | 50 | 19346 | 1831762 | 17136 | 0.0000 | 0.8906 |
| ↳ modelo claude · claude-opus-5-5 | 50 | 19346 | 1831762 | 17136 | 0.0000 | 0.8906 |
| ux-review | 6 | 11438 | 546645 | 52178 | 0.0000 + n/d | 0.7555 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 6 | 11438 | 546645 | 52178 | 0.0000 | 0.7555 |
| ↳ modelo — · sem modelo | 0 | 0 | 0 | 0 | n/d | n/d |
| sem fase | 614 | 215297 | 46630486 | 1381156 | 0.0000 | 24.6838 |
| ↳ modelo claude · claude-opus-5-5 | 614 | 215297 | 46630486 | 1381156 | 0.0000 | 24.6838 |
| revisão | 1314633 | 164496 | 295040 | 0 | 0.0465 + n/d | ≈4.2401 + n/d |
| ↳ modelo claude · claude-fable-5-2 | 34543 | 1122 | 0 | 0 | 0.0000 | 0.5516 |
| ↳ modelo codex · gpt-6.1-sol | 696988 | 53007 | 295040 | 0 | 0.0000 | ≈3.6420 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 583102 | 110367 | 0 | 0 | 0.0465 + n/d | 0.0465 + n/d |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0000 |
| **total** | 1316061 | 746752 | 118736596 | 3395117 | 0.0465 + n/d | ≈66.7402 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-fable-5-2 | 34543 | 1122 | 0 | 0 | 0.0000 | 0.5516 |
| claude | claude-opus-5-5 | 1428 | 582256 | 118441556 | 3395117 | 0.0000 | 62.5001 |
| codex | gpt-6.1-sol | 696988 | 53007 | 295040 | 0 | 0.0000 | ≈3.6420 |
| openrouter | deepseek/deepseek-v4-flash | 583102 | 110367 | 0 | 0 | 0.0465 + n/d | 0.0465 + n/d |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0000 |
| **total** |  | 1316061 | 746752 | 118736596 | 3395117 | 0.0465 + n/d | ≈66.7402 + n/d |

Features com relatório: 2 de 3.
Features sem relatório: 1 (ASSINATURA_NA_INSTALACAO).
Modelos sem preço: nenhum.
Fora da conta: 0.
