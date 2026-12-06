# Custo da frente — F39

> Gerado por `sdd/bin/custo-feature.sh --frente F39` em 2026-12-05 18:59 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F39_CONSERTOS_SEGURANCA_SKILL_APP | — | — | — | — | n/d | n/d |
| F39_CONSERTOS_SEGURANCA | 1125442 | 706462 | 100358903 | 2035378 | 0.0484 | 35.2850 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| sem divisão por fase | 1252 | 452771 | 100221687 | 2035378 | 0.0000 | 30.6257 |
| ↳ modelo claude · claude-opus-5-5 | 422 | 129094 | 46726747 | 491847 | 0.0000 | 15.8637 |
| ↳ modelo claude · claude-sonnet-5-5 | 830 | 323677 | 53494940 | 1543531 | 0.0000 | 14.7620 |
| revisão | 1124190 | 253691 | 137216 | 0 | 0.0484 | 4.6593 + n/d |
| ↳ modelo — · sem modelo | 1124190 | 253691 | 137216 | 0 | 0.0484 | 4.6593 + n/d |
| **total** | 1125442 | 706462 | 100358903 | 2035378 | 0.0484 + n/d | 35.2850 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 422 | 129094 | 46726747 | 491847 | 0.0000 | 15.8637 |
| claude | claude-sonnet-5-5 | 830 | 323677 | 53494940 | 1543531 | 0.0000 | 14.7620 |
| — | sem modelo | 1124190 | 253691 | 137216 | 0 | 0.0484 | 4.6593 + n/d |
| **total** |  | 1125442 | 706462 | 100358903 | 2035378 | 0.0484 + n/d | 35.2850 + n/d |

Features com relatório: 1 de 2.
Features sem relatório: 1 (F39_CONSERTOS_SEGURANCA_SKILL_APP).
Modelos sem preço: nenhum.
Fora da conta: 1 (CUSTO_F39_CONSERTOS_SEGURANCA.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo).
