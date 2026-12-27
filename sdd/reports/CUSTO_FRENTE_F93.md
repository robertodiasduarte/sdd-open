# Custo da frente — F93

> Gerado por `sdd/bin/custo-feature.sh --frente F93` em 2026-12-27 21:37 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| KB_DEGRAU_DECISAO_JUDICIAL | 584110 | 480954 | 63866016 | 4620299 | 0.8415 | 0.8415 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 76 | 92735 | 5202851 | 608630 | 0.0000 | n/d |
| ↳ modelo claude · claude-haiku-5-5 | 30 | 33729 | 726621 | 299344 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 46 | 59006 | 4476230 | 309286 | 0.0000 | n/d |
| design | 76 | 70744 | 8841672 | 307111 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 76 | 70744 | 8841672 | 307111 | 0.0000 | n/d |
| release | 32 | 15593 | 3897686 | 131748 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 32 | 15593 | 3897686 | 131748 | 0.0000 | n/d |
| revisao | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d |
| sem fase | 572 | 199927 | 37607231 | 3138068 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 572 | 199927 | 37607231 | 3138068 | 0.0000 | n/d |
| revisão | 583270 | 57501 | 0 | 0 | 0.8415 | 0.8415 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 305797 | 45858 | 0 | 0 | 0.0315 | 0.0315 |
| ↳ modelo openrouter · openai/gpt-6.1-sol | 277473 | 11643 | 0 | 0 | 0.8100 | 0.8100 |
| **total** | 584110 | 480954 | 63866016 | 4620299 | 0.8415 | 0.8415 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-haiku-5-5 | 30 | 33729 | 726621 | 299344 | 0.0000 | n/d |
| claude | claude-opus-5-6 | 810 | 389724 | 63139395 | 4320955 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 305797 | 45858 | 0 | 0 | 0.0315 | 0.0315 |
| openrouter | openai/gpt-6.1-sol | 277473 | 11643 | 0 | 0 | 0.8100 | 0.8100 |
| **total** |  | 584110 | 480954 | 63866016 | 4620299 | 0.8415 | 0.8415 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 2 (claude · claude-haiku-5-5; claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
