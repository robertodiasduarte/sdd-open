# Custo da frente — F53

> Gerado por `sdd/bin/custo-feature.sh --frente F53` em 2026-12-12 00:20 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CARTEIRA_DE_FRENTES | 744370 | 393169 | 72153684 | 1093866 | 0.0326 | ≈30.7657 |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 52 | 28758 | 3705937 | 132777 | 0.0000 | 2.3788 |
| ↳ modelo claude · claude-opus-5-5 | 52 | 28758 | 3705937 | 132777 | 0.0000 | 2.3788 |
| design | 72 | 33176 | 10433698 | 61337 | 0.0000 | 3.2412 |
| ↳ modelo claude · claude-opus-5-5 | 72 | 33176 | 10433698 | 61337 | 0.0000 | 3.2412 |
| build | 480 | 168881 | 44702219 | 541424 | 0.0000 | 16.6514 |
| ↳ modelo claude · claude-opus-5-5 | 480 | 168881 | 44702219 | 541424 | 0.0000 | 16.6514 |
| release | 42 | 11979 | 5071052 | 25906 | 0.0000 | 1.4612 |
| ↳ modelo claude · claude-opus-5-5 | 42 | 11979 | 5071052 | 25906 | 0.0000 | 1.4612 |
| ux-review | 8 | 10558 | 925456 | 13694 | 0.0000 | 0.5058 |
| ↳ modelo claude · claude-opus-5-5 | 8 | 10558 | 925456 | 13694 | 0.0000 | 0.5058 |
| sem fase | 64 | 25283 | 7170042 | 318728 | 0.0000 | 4.4897 |
| ↳ modelo claude · claude-opus-5-5 | 64 | 25283 | 7170042 | 318728 | 0.0000 | 4.4897 |
| revisão | 743652 | 114534 | 145280 | 0 | 0.0326 | ≈2.0375 |
| ↳ modelo codex · gpt-6.1-sol | 388471 | 28131 | 145280 | 0 | 0.0000 | ≈2.0049 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 355181 | 86403 | 0 | 0 | 0.0326 | 0.0326 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** | 744370 | 393169 | 72153684 | 1093866 | 0.0326 | ≈30.7657 |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 718 | 278635 | 72008404 | 1093866 | 0.0000 | 28.7281 |
| codex | gpt-6.1-sol | 388471 | 28131 | 145280 | 0 | 0.0000 | ≈2.0049 |
| openrouter | deepseek/deepseek-v4-flash | 355181 | 86403 | 0 | 0 | 0.0326 | 0.0326 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** |  | 744370 | 393169 | 72153684 | 1093866 | 0.0326 | ≈30.7657 |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: nenhum.
Fora da conta: 0.
