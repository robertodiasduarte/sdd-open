# Custo da frente — F23

> Gerado por `sdd/bin/custo-feature.sh --frente F23` em 2026-12-05 18:59 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| F23_ECONOMIA_MENSURAVEL | 795315 | 550436 | 149412819 | 1433089 | 0.0871 + n/d | 56.2403 + n/d |
| F23B2_MODELO_POR_PAPEL | 1144631 | 827145 | 168414847 | 2520502 | 0.0000 | 75.1495 + n/d |
| F23B3_CADEIA_REVISAO | 756251 | 615342 | 206389938 | 1526683 | 0.0000 | 76.0834 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 76 | 45500 | 5608176 | 170254 | 0.0000 | 3.3940 |
| ↳ modelo claude · claude-opus-5-5 | 76 | 45500 | 5608176 | 170254 | 0.0000 | 3.3940 |
| design | 86 | 56787 | 11766482 | 112895 | 0.0000 | 4.3925 |
| ↳ modelo claude · claude-opus-5-5 | 86 | 56787 | 11766482 | 112895 | 0.0000 | 4.3925 |
| build | 1006 | 470073 | 118444015 | 2174516 | 0.0000 | 50.4904 |
| ↳ modelo claude · claude-opus-5-5 | 1006 | 470073 | 118444015 | 2174516 | 0.0000 | 50.4904 |
| release | 132 | 30806 | 30446790 | 55376 | 0.0000 | 7.1490 |
| ↳ modelo claude · claude-opus-5-5 | 132 | 30806 | 30446790 | 55376 | 0.0000 | 7.1490 |
| sem fase | 14 | 6656 | 2100104 | 7461 | 0.0000 | 0.6129 |
| ↳ modelo claude · claude-opus-5-5 | 14 | 6656 | 2100104 | 7461 | 0.0000 | 0.6129 |
| sem divisão por fase | 2088 | 842750 | 355757317 | 2959772 | 0.0000 | 111.6930 |
| ↳ modelo claude · claude-opus-5-5 | 2088 | 842750 | 355757317 | 2959772 | 0.0000 | 111.6930 |
| revisão | 2692795 | 540351 | 94720 | 0 | 0.0871 + n/d | 29.7414 + n/d |
| ↳ modelo — · sem modelo | 2692795 | 540351 | 94720 | 0 | 0.0871 + n/d | 29.7414 + n/d |
| **total** | 2696197 | 1992923 | 524217604 | 5480274 | 0.0871 + n/d | 207.4732 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 3402 | 1452572 | 524122884 | 5480274 | 0.0000 | 177.7318 |
| — | sem modelo | 2692795 | 540351 | 94720 | 0 | 0.0871 + n/d | 29.7414 + n/d |
| **total** |  | 2696197 | 1992923 | 524217604 | 5480274 | 0.0871 + n/d | 207.4732 + n/d |

Features com relatório: 3 de 3.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 3 (CUSTO_F23_ECONOMIA_MENSURAVEL.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F23B2_MODELO_POR_PAPEL.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_F23B3_CADEIA_REVISAO.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo).
