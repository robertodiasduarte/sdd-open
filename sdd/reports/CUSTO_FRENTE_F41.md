# Custo da frente — F41

> Gerado por `sdd/bin/custo-feature.sh --frente F41` em 2026-12-05 18:59 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F41_CUSTO_DA_FRENTE | 597669 | 395218 | 86799065 | 1126673 | 0.0262 + n/d | 34.1226 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 |
| ↳ modelo claude · claude-opus-5-5 | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 |
| design | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 |
| ↳ modelo claude · claude-opus-5-5 | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 |
| build | 410 | 128184 | 33637140 | 511863 | 0.0000 | 13.3877 |
| ↳ modelo claude · claude-opus-5-5 | 410 | 128184 | 33637140 | 511863 | 0.0000 | 13.3877 |
| release | 316 | 78013 | 30528079 | 281713 | 0.0000 | 9.9208 |
| ↳ modelo claude · claude-opus-5-5 | 316 | 78013 | 30528079 | 281713 | 0.0000 | 9.9208 |
| sem fase | 122 | 35445 | 9396736 | 79036 | 0.0000 | 3.2210 |
| ↳ modelo claude · claude-opus-5-5 | 122 | 35445 | 9396736 | 79036 | 0.0000 | 3.2210 |
| revisão | 596685 | 58139 | 95872 | 0 | 0.0262 + n/d | 1.0231 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 121131 | 1743 | 0 | 0 | 0.0000 | 0.9969 |
| ↳ modelo codex · gpt-6.1-sol | 282139 | 27152 | 95872 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 193415 | 29244 | 0 | 0 | 0.0262 + n/d | 0.0262 + n/d |
| **total** | 597669 | 395218 | 86799065 | 1126673 | 0.0262 + n/d | 34.1226 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 122115 | 338822 | 86703193 | 1126673 | 0.0000 | 34.0964 |
| codex | gpt-6.1-sol | 282139 | 27152 | 95872 | 0 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 193415 | 29244 | 0 | 0 | 0.0262 + n/d | 0.0262 + n/d |
| **total** |  | 597669 | 395218 | 86799065 | 1126673 | 0.0262 + n/d | 34.1226 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 1 (codex · gpt-6.1-sol) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
