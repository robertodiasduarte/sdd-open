# Custo da frente — F36

> Gerado por `sdd/bin/custo-feature.sh --frente F36` em 2026-12-05 18:59 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F36_SEGURANCA_APP | 1093263 | 555155 | 153117375 | 1847605 | 0.0225 + n/d | 59.7237 + n/d |
| F36S3_SEGURANCA_APP_CONSERTOS | — | — | — | — | n/d | n/d |
| F36S4_AUDITAR_SKILLS | 742915 | 475916 | 77022798 | 1428638 | 0.0521 + n/d | 36.8256 + n/d |
| F36S5_SEGURANCA_APP_DIDATICO | 710884 | 483033 | 101247723 | 1459433 | 0.0260 | 39.8836 + n/d |
| F36S6_SEGURANCA_APP_CONTINUO | 566266 | 371248 | 40718717 | 583820 | 0.0643 | 1.8048 + n/d |
| F36S7_SKILLS_ALERTAS_SNYK | 2025863 | 840301 | 110552996 | 1663358 | 0.1284 | 10.8243 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 158 | 115293 | 13905918 | 301947 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 158 | 115293 | 13905918 | 301947 | 0.0000 | n/d |
| design | 58 | 37932 | 8213051 | 76677 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 58 | 37932 | 8213051 | 76677 | 0.0000 | n/d |
| build | 528 | 161174 | 55125044 | 456814 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 528 | 161174 | 55125044 | 456814 | 0.0000 | n/d |
| release | 646 | 168083 | 60363650 | 1256247 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 646 | 168083 | 60363650 | 1256247 | 0.0000 | n/d |
| brainstorm | 54 | 25080 | 1873393 | 29602 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 54 | 25080 | 1873393 | 29602 | 0.0000 | n/d |
| sem fase | 88 | 49703 | 11460289 | 125891 | 0.0000 | n/d |
| ↳ modelo — · sem modelo | 88 | 49703 | 11460289 | 125891 | 0.0000 | n/d |
| sem divisão por fase | 3096 | 1097318 | 331143928 | 4735676 | 0.0000 | 123.2148 |
| ↳ modelo claude · claude-opus-5-5 | 2914 | 1064801 | 318501740 | 4418573 | 0.0000 | 120.3566 |
| ↳ modelo claude · claude-sonnet-5-5 | 182 | 32517 | 12642188 | 317103 | 0.0000 | 2.8582 |
| revisão | 5134563 | 1071070 | 574336 | 0 | 0.2933 + n/d | 25.8472 + n/d |
| ↳ modelo — · sem modelo | 5134563 | 1071070 | 574336 | 0 | 0.2933 + n/d | 25.8472 + n/d |
| **total** | 5139191 | 2725653 | 482659609 | 6982854 | 0.2933 + n/d | 149.0620 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 2914 | 1064801 | 318501740 | 4418573 | 0.0000 | 120.3566 |
| claude | claude-sonnet-5-5 | 182 | 32517 | 12642188 | 317103 | 0.0000 | 2.8582 |
| — | sem modelo | 5136095 | 1628335 | 151515681 | 2247178 | 0.2933 + n/d | 25.8472 + n/d |
| **total** |  | 5139191 | 2725653 | 482659609 | 6982854 | 0.2933 + n/d | 149.0620 + n/d |

Features com relatório: 5 de 6.
Features sem relatório: 1 (F36S3_SEGURANCA_APP_CONSERTOS).
Modelos sem preço: nenhum.
Fora da conta: 3 (CUSTO_F36_SEGURANCA_APP.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F36S4_AUDITAR_SKILLS.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F36S5_SEGURANCA_APP_DIDATICO.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo).
