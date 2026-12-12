# Custo da frente — F59

> Gerado por `sdd/bin/custo-feature.sh --frente F59` em 2026-12-12 01:38 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CODIGO_DE_CATALOGO | 156660 | 158249 | 38047280 | 784184 | 0.0242 | ≈16.7053 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 60 | 22904 | 3225596 | 137733 | 0.0000 | 2.2053 |
| ↳ modelo claude · claude-opus-5-5 | 60 | 22904 | 3225596 | 137733 | 0.0000 | 2.2053 |
| design | 44 | 23273 | 4534366 | 61946 | 0.0000 | 1.8681 |
| ↳ modelo claude · claude-opus-5-5 | 44 | 23273 | 4534366 | 61946 | 0.0000 | 1.8681 |
| build | 144 | 47711 | 19399717 | 494400 | 0.0000 | 8.7899 |
| ↳ modelo claude · claude-opus-5-5 | 144 | 47711 | 19399717 | 494400 | 0.0000 | 8.7899 |
| release | 68 | 12775 | 3688097 | 32132 | 0.0000 | 1.2504 |
| ↳ modelo claude · claude-opus-5-5 | 68 | 12775 | 3688097 | 32132 | 0.0000 | 1.2504 |
| sem fase | 64 | 21133 | 7199504 | 57973 | 0.0000 | 2.3266 |
| ↳ modelo claude · claude-opus-5-5 | 64 | 21133 | 7199504 | 57973 | 0.0000 | 2.3266 |
| revisão | 156280 | 30453 | 0 | 0 | 0.0242 | ≈0.2649 + n/d |
| ↳ modelo codex · ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| ↳ modelo codex · gpt-6.1-sol | 53461 | 1790 | 0 | 0 | 0.0000 | ≈0.2407 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 67220 | 17561 | 0 | 0 | 0.0066 | 0.0066 |
| ↳ modelo openrouter · qwen/qwen3.7-plus | 35599 | 11102 | 0 | 0 | 0.0176 | 0.0176 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** | 156660 | 158249 | 38047280 | 784184 | 0.0242 | ≈16.7053 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 380 | 127796 | 38047280 | 784184 | 0.0000 | 16.4403 |
| codex | ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| codex | gpt-6.1-sol | 53461 | 1790 | 0 | 0 | 0.0000 | ≈0.2407 |
| openrouter | deepseek/deepseek-v4-flash | 67220 | 17561 | 0 | 0 | 0.0066 | 0.0066 |
| openrouter | qwen/qwen3.7-plus | 35599 | 11102 | 0 | 0 | 0.0176 | 0.0176 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** |  | 156660 | 158249 | 38047280 | 784184 | 0.0242 | ≈16.7053 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
