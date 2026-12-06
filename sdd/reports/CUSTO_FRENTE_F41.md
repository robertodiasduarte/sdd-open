# Custo da frente — F41

> Gerado por `sdd/bin/custo-feature.sh --frente F41` em 2026-12-06 04:30 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F41_CUSTO_DA_FRENTE | 1271785 | 796750 | 146936852 | 2178202 | 0.0756 + n/d | 59.3419 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 188 | 114417 | 14490625 | 444959 | 0.0000 | 8.7469 |
| ↳ modelo claude · claude-opus-5-5 | 188 | 114417 | 14490625 | 444959 | 0.0000 | 8.7469 |
| design | 52 | 46352 | 6612446 | 66685 | 0.0000 | 2.7832 |
| ↳ modelo claude · claude-opus-5-5 | 52 | 46352 | 6612446 | 66685 | 0.0000 | 2.7832 |
| build | 604 | 219251 | 58754626 | 728407 | 0.0000 | 21.9656 |
| ↳ modelo claude · claude-opus-5-5 | 604 | 219251 | 58754626 | 728407 | 0.0000 | 21.9656 |
| release | 552 | 141333 | 50329086 | 414554 | 0.0000 | 16.2111 |
| ↳ modelo claude · claude-opus-5-5 | 552 | 141333 | 50329086 | 414554 | 0.0000 | 16.2111 |
| sem fase | 192 | 53043 | 16560885 | 523597 | 0.0000 | 8.5626 |
| ↳ modelo claude · claude-opus-5-5 | 192 | 53043 | 16560885 | 523597 | 0.0000 | 8.5626 |
| revisão | 1270197 | 222354 | 189184 | 0 | 0.0756 + n/d | 1.0725 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 121131 | 1743 | 0 | 0 | 0.0000 | 0.9969 |
| ↳ modelo codex · gpt-6.1-sol | 665198 | 71272 | 189184 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 483868 | 149339 | 0 | 0 | 0.0756 + n/d | 0.0756 + n/d |
| **total** | 1271785 | 796750 | 146936852 | 2178202 | 0.0756 + n/d | 59.3419 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 122719 | 576139 | 146747668 | 2178202 | 0.0000 | 59.2663 |
| codex | gpt-6.1-sol | 665198 | 71272 | 189184 | 0 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 483868 | 149339 | 0 | 0 | 0.0756 + n/d | 0.0756 + n/d |
| **total** |  | 1271785 | 796750 | 146936852 | 2178202 | 0.0756 + n/d | 59.3419 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 1 (codex · gpt-6.1-sol) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
