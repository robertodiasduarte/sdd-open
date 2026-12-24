# Custo da frente — F97

> Gerado por `sdd/bin/custo-feature.sh --frente F97` em 2026-12-23 23:50 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CI_UMA_BATERIA | 116294 | 233887 | 24662967 | 1662879 | 0.1934 | 0.1934 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 26 | 29883 | 1483345 | 253645 | 0.0000 | n/d |
| ↳ modelo claude · claude-haiku-5-5 | 4 | 11165 | 5515 | 82056 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 22 | 18718 | 1477830 | 171589 | 0.0000 | n/d |
| design | 4 | 9563 | 501117 | 27592 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 4 | 9563 | 501117 | 27592 | 0.0000 | n/d |
| build | 216 | 130190 | 17760058 | 1235792 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 216 | 130190 | 17760058 | 1235792 | 0.0000 | n/d |
| release | 84 | 27505 | 4918447 | 145850 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 84 | 27505 | 4918447 | 145850 | 0.0000 | n/d |
| sem fase | 0 | 0 | 0 | 0 | 0.0000 | 0.0000 |
| revisão | 115964 | 36746 | 0 | 0 | 0.1934 | 0.1934 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 61011 | 32178 | 0 | 0 | 0.0104 | 0.0104 |
| ↳ modelo openrouter · openai/gpt-6.1-sol | 54953 | 4568 | 0 | 0 | 0.1830 | 0.1830 |
| **total** | 116294 | 233887 | 24662967 | 1662879 | 0.1934 | 0.1934 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-haiku-5-5 | 4 | 11165 | 5515 | 82056 | 0.0000 | n/d |
| claude | claude-opus-5-6 | 326 | 185976 | 24657452 | 1580823 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 61011 | 32178 | 0 | 0 | 0.0104 | 0.0104 |
| openrouter | openai/gpt-6.1-sol | 54953 | 4568 | 0 | 0 | 0.1830 | 0.1830 |
| **total** |  | 116294 | 233887 | 24662967 | 1662879 | 0.1934 | 0.1934 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 2 (claude · claude-haiku-5-5; claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
