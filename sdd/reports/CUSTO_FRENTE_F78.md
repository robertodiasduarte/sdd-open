# Custo da frente — F78

> Gerado por `sdd/bin/custo-feature.sh --frente F78` em 2026-12-17 21:48 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CARTAO_RETOMADA | 215429 | 274711 | 19236398 | 1334020 | 0.3197 | 17.7630 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 18 | 29547 | 1605601 | 220067 | 0.0000 | 2.6727 |
| ↳ modelo claude · claude-opus-5-5 | 18 | 29547 | 1605601 | 220067 | 0.0000 | 2.6727 |
| design | 6 | 7689 | 976404 | 35526 | 0.0000 | 0.6333 |
| ↳ modelo claude · claude-opus-5-5 | 6 | 7689 | 976404 | 35526 | 0.0000 | 0.6333 |
| build | 168 | 82544 | 12669364 | 817630 | 0.0000 | 10.7265 |
| ↳ modelo claude · claude-opus-5-5 | 168 | 82544 | 12669364 | 817630 | 0.0000 | 10.7265 |
| release | 24 | 10595 | 1736679 | 224621 | 0.0000 | 2.3563 |
| ↳ modelo claude · claude-opus-5-5 | 24 | 10595 | 1736679 | 224621 | 0.0000 | 2.3563 |
| brainstorm | 42 | 14116 | 1758988 | 11387 | 0.0000 | 0.7254 |
| ↳ modelo claude · claude-opus-5-5 | 42 | 14116 | 1758988 | 11387 | 0.0000 | 0.7254 |
| sem fase | 8 | 1651 | 489362 | 24789 | 0.0000 | 0.3292 |
| ↳ modelo claude · claude-opus-5-5 | 8 | 1651 | 489362 | 24789 | 0.0000 | 0.3292 |
| revisão | 215163 | 128569 | 0 | 0 | 0.3197 | 0.3197 + n/d |
| ↳ modelo codex · ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · deepseek/deepseek-v4-pro | 108647 | 96089 | 0 | 0 | 0.2396 | 0.2396 |
| ↳ modelo openrouter · qwen/qwen3.7-plus | 106516 | 32480 | 0 | 0 | 0.0801 | 0.0801 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** | 215429 | 274711 | 19236398 | 1334020 | 0.3197 | 17.7630 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 266 | 146142 | 19236398 | 1334020 | 0.0000 | 17.4434 |
| codex | ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-pro | 108647 | 96089 | 0 | 0 | 0.2396 | 0.2396 |
| openrouter | qwen/qwen3.7-plus | 106516 | 32480 | 0 | 0 | 0.0801 | 0.0801 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** |  | 215429 | 274711 | 19236398 | 1334020 | 0.3197 | 17.7630 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
