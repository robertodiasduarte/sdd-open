# Custo da frente — F108

> Gerado por `sdd/bin/custo-feature.sh --frente F108` em 2027-01-01 18:20 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| REVISORES_ECONOMICOS | 501699 | 242445 | 24974460 | 1493068 | 0.0000 + n/d | ≈26.4784 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| fora das fases | 501699 | 242445 | 24974460 | 1493068 | 0.0000 + n/d | ≈26.4784 + n/d |
| ↳ modelo — · sem modelo | 501699 | 242445 | 24974460 | 1493068 | 0.0000 + n/d | ≈26.4784 + n/d |
| **total** | 501699 | 242445 | 24974460 | 1493068 | 0.0000 + n/d | ≈26.4784 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-fable-5-2 | 18 | 16774 | 1161711 | 180243 | 0.0000 | 3.7873 |
| claude | claude-opus-5-5 | 254809 | 36075 | 0 | 0 | 0.0000 | 2.7162 |
| claude | claude-opus-5-6 | 272 | 175664 | 23779469 | 1312825 | 0.0000 | 18.7729 |
| codex | gpt-6.1-sol | 246600 | 13932 | 33280 | 0 | 0.0000 | ≈1.2020 |
| — | sem modelo | 0 | 0 | 0 | 0 | n/d | n/d |
| **total** |  | 501699 | 242445 | 24974460 | 1493068 | 0.0000 + n/d | ≈26.4784 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 3 (CUSTO_REVISORES_ECONOMICOS.md: linha fora do molde ignorada; CUSTO_REVISORES_ECONOMICOS.md: as linhas por modelo não fecham com o total: a diferença vai para sem modelo; CUSTO_REVISORES_ECONOMICOS.md: linha fora do molde: a feature entra em fora das fases).
