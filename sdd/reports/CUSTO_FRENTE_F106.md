# Custo da frente — F106

> Gerado por `sdd/bin/custo-feature.sh --frente F106` em 2027-01-02 14:54 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| SDD_EVAL_REVIEW | 897762 | 636240 | 54231990 | 2158857 | 1.6791 | 15.3529 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 36 | 31804 | 3800624 | 211298 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 36 | 31804 | 3800624 | 211298 | 0.0000 | n/d |
| design | 102 | 129377 | 10782141 | 553155 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 102 | 129377 | 10782141 | 553155 | 0.0000 | n/d |
| build | 226 | 142268 | 25930127 | 1069254 | 0.0000 | 13.6738 + n/d |
| ↳ modelo claude · claude-fable-5-2 | 84 | 69717 | 6606172 | 597700 | 0.0000 | 13.6738 |
| ↳ modelo claude · claude-opus-5-6 | 142 | 72551 | 19323955 | 471554 | 0.0000 | n/d |
| release | 58 | 28783 | 7991377 | 192073 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 58 | 28783 | 7991377 | 192073 | 0.0000 | n/d |
| brainstorm | 78 | 35247 | 5225726 | 91255 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 78 | 35247 | 5225726 | 91255 | 0.0000 | n/d |
| sem fase | 4 | 2823 | 501995 | 41822 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 4 | 2823 | 501995 | 41822 | 0.0000 | n/d |
| revisão | 897258 | 265938 | 0 | 0 | 1.6791 | 1.6791 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 468756 | 211655 | 0 | 0 | 0.0650 | 0.0650 |
| ↳ modelo openrouter · openai/gpt-6.1-sol | 428502 | 54283 | 0 | 0 | 1.6141 | 1.6141 |
| **total** | 897762 | 636240 | 54231990 | 2158857 | 1.6791 | 15.3529 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-fable-5-2 | 84 | 69717 | 6606172 | 597700 | 0.0000 | 13.6738 |
| claude | claude-opus-5-6 | 420 | 300585 | 47625818 | 1561157 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 468756 | 211655 | 0 | 0 | 0.0650 | 0.0650 |
| openrouter | openai/gpt-6.1-sol | 428502 | 54283 | 0 | 0 | 1.6141 | 1.6141 |
| **total** |  | 897762 | 636240 | 54231990 | 2158857 | 1.6791 | 15.3529 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
