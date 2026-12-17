# Custo da frente — F74

> Gerado por `sdd/bin/custo-feature.sh --frente F74` em 2026-12-17 10:53 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| AVISO_ASSINATURA_CODIGO_FONTE | 50505 | 252830 | 29099340 | 1641605 | 0.0979 | 22.6559 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 20 | 16015 | 1857120 | 135927 | 0.0000 | 1.7792 |
| ↳ modelo claude · claude-opus-5-5 | 20 | 16015 | 1857120 | 135927 | 0.0000 | 1.7792 |
| design | 2 | 363 | 303049 | 1331 | 0.0000 | 0.0785 |
| ↳ modelo claude · claude-opus-5-5 | 2 | 363 | 303049 | 1331 | 0.0000 | 0.0785 |
| build | 104 | 49339 | 5970832 | 346908 | 0.0000 | 4.9566 |
| ↳ modelo claude · claude-opus-5-5 | 104 | 49339 | 5970832 | 346908 | 0.0000 | 4.9566 |
| release | 102 | 33394 | 7155103 | 456516 | 0.0000 | 5.7514 |
| ↳ modelo claude · claude-opus-5-5 | 102 | 33394 | 7155103 | 456516 | 0.0000 | 5.7514 |
| brainstorm | 4 | 8187 | 477939 | 6726 | 0.0000 | 0.3132 |
| ↳ modelo claude · claude-opus-5-5 | 4 | 8187 | 477939 | 6726 | 0.0000 | 0.3132 |
| sem fase | 170 | 72884 | 13335297 | 694197 | 0.0000 | 9.6790 |
| ↳ modelo claude · claude-opus-5-5 | 170 | 72884 | 13335297 | 694197 | 0.0000 | 9.6790 |
| revisão | 50103 | 72648 | 0 | 0 | 0.0979 | 0.0979 + n/d |
| ↳ modelo codex · ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 25992 | 7873 | 0 | 0 | 0.0029 | 0.0029 |
| ↳ modelo openrouter · z-ai/glm-5.3 | 24111 | 64775 | 0 | 0 | 0.0950 | 0.0950 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** | 50505 | 252830 | 29099340 | 1641605 | 0.0979 | 22.6559 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 402 | 180182 | 29099340 | 1641605 | 0.0000 | 22.5579 |
| codex | ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 25992 | 7873 | 0 | 0 | 0.0029 | 0.0029 |
| openrouter | z-ai/glm-5.3 | 24111 | 64775 | 0 | 0 | 0.0950 | 0.0950 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** |  | 50505 | 252830 | 29099340 | 1641605 | 0.0979 | 22.6559 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
