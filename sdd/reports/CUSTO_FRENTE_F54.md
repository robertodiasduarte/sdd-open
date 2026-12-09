# Custo da frente — F54

> Gerado por `sdd/bin/custo-feature.sh --frente F54` em 2026-12-09 18:14 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| ASSINATURA_SKILLS_BY_RDD | 71487 | 46044 | 6155650 | 314006 | 0.0000 + n/d | ≈5.0208 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 18 | 15191 | 1084367 | 132936 | 0.0000 | 1.5843 |
| ↳ modelo claude · claude-opus-5-5 | 18 | 15191 | 1084367 | 132936 | 0.0000 | 1.5843 |
| design | 4 | 4367 | 406796 | 52257 | 0.0000 | 0.5868 |
| ↳ modelo claude · claude-opus-5-5 | 4 | 4367 | 406796 | 52257 | 0.0000 | 0.5868 |
| build | 20 | 9285 | 2181393 | 24825 | 0.0000 | 0.8207 |
| ↳ modelo claude · claude-opus-5-5 | 20 | 9285 | 2181393 | 24825 | 0.0000 | 0.8207 |
| release | 36 | 11001 | 2283743 | 99807 | 0.0000 | 1.4754 |
| ↳ modelo claude · claude-opus-5-5 | 36 | 11001 | 2283743 | 99807 | 0.0000 | 1.4754 |
| sem fase | 4 | 1222 | 176183 | 4181 | 0.0000 | 0.0931 |
| ↳ modelo claude · claude-opus-5-5 | 4 | 1222 | 176183 | 4181 | 0.0000 | 0.0931 |
| revisão | 71405 | 4978 | 23168 | 0 | 0.0000 + n/d | ≈0.4606 + n/d |
| ↳ modelo claude · claude-opus-5-5 | 21221 | 2788 | 0 | 0 | 0.0000 | 0.2224 |
| ↳ modelo codex · gpt-6.1-sol | 50184 | 2190 | 23168 | 0 | 0.0000 | ≈0.2382 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 0 | 0 | 0 | 0 | n/d | n/d |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** | 71487 | 46044 | 6155650 | 314006 | 0.0000 + n/d | ≈5.0208 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 21303 | 43854 | 6132482 | 314006 | 0.0000 | 4.7827 |
| codex | gpt-6.1-sol | 50184 | 2190 | 23168 | 0 | 0.0000 | ≈0.2382 |
| openrouter | deepseek/deepseek-v4-flash | 0 | 0 | 0 | 0 | n/d | n/d |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** |  | 71487 | 46044 | 6155650 | 314006 | 0.0000 + n/d | ≈5.0208 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
