# Custo da frente — F51

> Gerado por `sdd/bin/custo-feature.sh --frente F51` em 2026-12-09 17:02 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| ASSINATURA_SKILLS | 135260 | 251033 | 55020750 | 583406 | 0.0089 | ≈20.5266 |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 150 | 62495 | 9480187 | 195040 | 0.0000 | 4.7069 |
| ↳ modelo claude · claude-opus-5-5 | 150 | 62495 | 9480187 | 195040 | 0.0000 | 4.7069 |
| design | 46 | 23578 | 6678194 | 41749 | 0.0000 | 2.1414 |
| ↳ modelo claude · claude-opus-5-5 | 46 | 23578 | 6678194 | 41749 | 0.0000 | 2.1414 |
| build | 224 | 76071 | 17335285 | 192573 | 0.0000 | 6.5300 |
| ↳ modelo claude · claude-opus-5-5 | 224 | 76071 | 17335285 | 192573 | 0.0000 | 6.5300 |
| release | 164 | 38782 | 17639478 | 90735 | 0.0000 | 5.0301 |
| ↳ modelo claude · claude-opus-5-5 | 164 | 38782 | 17639478 | 90735 | 0.0000 | 5.0301 |
| ux-review | 2 | 12318 | 217509 | 6478 | 0.0000 | 0.3417 |
| ↳ modelo claude · claude-opus-5-5 | 2 | 12318 | 217509 | 6478 | 0.0000 | 0.3417 |
| sem fase | 28 | 10784 | 3632081 | 56831 | 0.0000 | 1.3969 |
| ↳ modelo claude · claude-opus-5-5 | 28 | 10784 | 3632081 | 56831 | 0.0000 | 1.3969 |
| revisão | 134646 | 27005 | 38016 | 0 | 0.0089 | ≈0.3798 |
| ↳ modelo codex · gpt-6.1-sol | 70956 | 5295 | 38016 | 0 | 0.0000 | ≈0.3709 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 63690 | 21710 | 0 | 0 | 0.0089 | 0.0089 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0002 |
| **total** | 135260 | 251033 | 55020750 | 583406 | 0.0089 | ≈20.5266 |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 614 | 224028 | 54982734 | 583406 | 0.0000 | 20.1470 |
| codex | gpt-6.1-sol | 70956 | 5295 | 38016 | 0 | 0.0000 | ≈0.3709 |
| openrouter | deepseek/deepseek-v4-flash | 63690 | 21710 | 0 | 0 | 0.0089 | 0.0089 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0002 |
| **total** |  | 135260 | 251033 | 55020750 | 583406 | 0.0089 | ≈20.5266 |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
