# Custo da frente — F73

> Gerado por `sdd/bin/custo-feature.sh --frente F73` em 2026-12-15 06:14 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| UPGRADE_PROJETO_ATRASADO | 304042 | 449181 | 94374290 | 3981984 | 0.0197 | ≈58.8876 |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 54 | 22701 | 4093584 | 129839 | 0.0000 | 2.3117 |
| ↳ modelo claude · claude-opus-5-5 | 54 | 22701 | 4093584 | 129839 | 0.0000 | 2.3117 |
| design | 24 | 14483 | 2815210 | 34737 | 0.0000 | 1.1307 |
| ↳ modelo claude · claude-opus-5-5 | 24 | 14483 | 2815210 | 34737 | 0.0000 | 1.1307 |
| release | 232 | 65006 | 18655732 | 879148 | 0.0000 | 12.0654 |
| ↳ modelo claude · claude-opus-5-5 | 232 | 65006 | 18655732 | 879148 | 0.0000 | 12.0654 |
| brainstorm | 32 | 13842 | 2111082 | 36834 | 0.0000 | 0.9939 |
| ↳ modelo claude · claude-opus-5-5 | 32 | 13842 | 2111082 | 36834 | 0.0000 | 0.9939 |
| sem fase | 998 | 249105 | 66666170 | 2901426 | 0.0000 | 41.5307 |
| ↳ modelo claude · claude-opus-5-5 | 998 | 249105 | 66666170 | 2901426 | 0.0000 | 41.5307 |
| revisão | 302702 | 84044 | 32512 | 0 | 0.0197 | ≈0.8552 |
| ↳ modelo codex · gpt-6.1-sol | 166994 | 10738 | 32512 | 0 | 0.0000 | ≈0.8355 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 135708 | 73306 | 0 | 0 | 0.0197 | 0.0197 |
| **total** | 304042 | 449181 | 94374290 | 3981984 | 0.0197 | ≈58.8876 |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 1340 | 365137 | 94341778 | 3981984 | 0.0000 | 58.0324 |
| codex | gpt-6.1-sol | 166994 | 10738 | 32512 | 0 | 0.0000 | ≈0.8355 |
| openrouter | deepseek/deepseek-v4-flash | 135708 | 73306 | 0 | 0 | 0.0197 | 0.0197 |
| **total** |  | 304042 | 449181 | 94374290 | 3981984 | 0.0197 | ≈58.8876 |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
