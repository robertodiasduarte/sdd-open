# Custo da frente — F75

> Gerado por `sdd/bin/custo-feature.sh --frente F75` em 2026-12-17 16:56 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CHAVE_SEM_ECO_E_TESTES_DE_DATA | 222747 | 345630 | 17764808 | 1010289 | 0.3023 | 15.5577 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 14 | 11630 | 905578 | 143725 | 0.0000 | 1.5636 |
| ↳ modelo claude · claude-opus-5-5 | 14 | 11630 | 905578 | 143725 | 0.0000 | 1.5636 |
| design | 24 | 18465 | 2913670 | 31286 | 0.0000 | 1.2024 |
| ↳ modelo claude · claude-opus-5-5 | 24 | 18465 | 2913670 | 31286 | 0.0000 | 1.2024 |
| build | 56 | 25288 | 7988396 | 77176 | 0.0000 | 2.7211 |
| ↳ modelo claude · claude-opus-5-5 | 56 | 25288 | 7988396 | 77176 | 0.0000 | 2.7211 |
| release | 60 | 27700 | 3006144 | 330026 | 0.0000 | 3.7957 |
| ↳ modelo claude · claude-opus-5-5 | 60 | 27700 | 3006144 | 330026 | 0.0000 | 3.7957 |
| sem fase | 46 | 33626 | 2951020 | 428076 | 0.0000 | 4.6875 |
| ↳ modelo claude · claude-opus-5-5 | 46 | 33626 | 2951020 | 428076 | 0.0000 | 4.6875 |
| revisão | 222547 | 228921 | 0 | 0 | 0.3023 | 1.5874 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 96352 | 26874 | 0 | 0 | 0.0000 | 1.2851 |
| ↳ modelo codex · ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · ? | 0 | 0 | 0 | 0 | 0.0127 | 0.0127 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 67716 | 2797 | 0 | 0 | 0.0066 | 0.0066 |
| ↳ modelo openrouter · z-ai/glm-5.3 | 58479 | 199250 | 0 | 0 | 0.2830 | 0.2830 |
| **total** | 222747 | 345630 | 17764808 | 1010289 | 0.3023 | 15.5577 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 96552 | 143583 | 17764808 | 1010289 | 0.0000 | 15.2554 |
| codex | ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| openrouter | ? | 0 | 0 | 0 | 0 | 0.0127 | 0.0127 |
| openrouter | deepseek/deepseek-v4-flash | 67716 | 2797 | 0 | 0 | 0.0066 | 0.0066 |
| openrouter | z-ai/glm-5.3 | 58479 | 199250 | 0 | 0 | 0.2830 | 0.2830 |
| **total** |  | 222747 | 345630 | 17764808 | 1010289 | 0.3023 | 15.5577 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
