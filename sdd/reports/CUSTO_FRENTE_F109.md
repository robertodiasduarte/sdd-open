# Custo da frente — F109

> Gerado por `sdd/bin/custo-feature.sh --frente F109` em 2027-01-02 17:39 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| HOTFIX_CPF_MANTIDO | 796068 | 365319 | 35621191 | 1807462 | 0.3491 + n/d | ≈31.2030 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 60 | 69126 | 4515210 | 405893 | 0.0000 | 7.2492 |
| ↳ modelo claude · claude-fable-5-2 | 4 | 22550 | 183386 | 158151 | 0.0000 | 3.4691 |
| ↳ modelo claude · claude-opus-5-6 | 56 | 46576 | 4331824 | 247742 | 0.0000 | 3.7800 |
| ↳ arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| design | 8 | 20555 | 933249 | 71887 | 0.0000 | 1.1729 |
| ↳ modelo claude · claude-opus-5-6 | 8 | 20555 | 933249 | 71887 | 0.0000 | 1.1729 |
| build | 226 | 125179 | 23602917 | 842144 | 0.0000 | 13.9622 |
| ↳ modelo claude · claude-opus-5-6 | 226 | 125179 | 23602917 | 842144 | 0.0000 | 13.9622 |
| sem fase | 90 | 45942 | 6413143 | 487538 | 0.0000 | 6.1021 |
| ↳ modelo claude · claude-opus-5-6 | 90 | 45942 | 6413143 | 487538 | 0.0000 | 6.1021 |
| revisão | 795684 | 104517 | 156672 | 0 | 0.3491 + n/d | ≈2.7166 + n/d |
| ↳ modelo codex · gpt-6.1-sol | 435047 | 39729 | 156672 | 0 | 0.0000 | ≈2.3675 |
| ↳ modelo openrouter · ? | 0 | 0 | 0 | 0 | 0.1154 + n/d | 0.1154 + n/d |
| ↳ modelo openrouter · qwen/qwen3.7-plus | 360637 | 64788 | 0 | 0 | 0.2337 | 0.2337 |
| **total** | 796068 | 365319 | 35621191 | 1807462 | 0.3491 + n/d | ≈31.2030 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-fable-5-2 | 4 | 22550 | 183386 | 158151 | 0.0000 | 3.4691 |
| claude | claude-opus-5-6 | 380 | 238252 | 35281133 | 1649311 | 0.0000 | 25.0172 |
| codex | gpt-6.1-sol | 435047 | 39729 | 156672 | 0 | 0.0000 | ≈2.3675 |
| openrouter | ? | 0 | 0 | 0 | 0 | 0.1154 + n/d | 0.1154 + n/d |
| openrouter | qwen/qwen3.7-plus | 360637 | 64788 | 0 | 0 | 0.2337 | 0.2337 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** |  | 796068 | 365319 | 35621191 | 1807462 | 0.3491 + n/d | ≈31.2030 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
