# Custo da frente — F80

> Gerado por `sdd/bin/custo-feature.sh --frente F80` em 2026-12-23 12:58 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| SDD_COMPARTILHAR | 2733724 | 1030158 | 92209541 | 5465878 | 0.3557 | ≈11.2849 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 26 | 30638 | 1851567 | 300655 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 26 | 30638 | 1851567 | 300655 | 0.0000 | n/d |
| design | 14 | 20693 | 1647369 | 133441 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 14 | 20693 | 1647369 | 133441 | 0.0000 | n/d |
| build | 256 | 214588 | 26938609 | 1421580 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 256 | 214588 | 26938609 | 1421580 | 0.0000 | n/d |
| release | 254 | 108897 | 20727117 | 1429493 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 254 | 108897 | 20727117 | 1429493 | 0.0000 | n/d |
| brainstorm | 12 | 21835 | 1190172 | 153874 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 12 | 21835 | 1190172 | 153874 | 0.0000 | n/d |
| ux-review | 6 | 7561 | 485281 | 18988 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 6 | 7561 | 485281 | 18988 | 0.0000 | n/d |
| sem fase | 400 | 437578 | 39257682 | 2007847 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 400 | 437578 | 39257682 | 2007847 | 0.0000 | n/d |
| revisão | 2732756 | 188368 | 111744 | 0 | 0.3557 | ≈11.2849 |
| ↳ modelo claude · claude-opus-5-5 | 774926 | 7339 | 0 | 0 | 0.0000 | 6.6699 |
| ↳ modelo codex · gpt-6.1-sol | 737194 | 85878 | 111744 | 0 | 0.0000 | ≈4.2593 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 689003 | 30197 | 0 | 0 | 0.0663 | 0.0663 |
| ↳ modelo openrouter · qwen/qwen3.7-plus | 531633 | 64954 | 0 | 0 | 0.2894 | 0.2894 |
| **total** | 2733724 | 1030158 | 92209541 | 5465878 | 0.3557 | ≈11.2849 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-opus-5-5 | 774926 | 7339 | 0 | 0 | 0.0000 | 6.6699 |
| claude | claude-opus-5-6 | 968 | 841790 | 92097797 | 5465878 | 0.0000 | n/d |
| codex | gpt-6.1-sol | 737194 | 85878 | 111744 | 0 | 0.0000 | ≈4.2593 |
| openrouter | deepseek/deepseek-v4-flash | 689003 | 30197 | 0 | 0 | 0.0663 | 0.0663 |
| openrouter | qwen/qwen3.7-plus | 531633 | 64954 | 0 | 0 | 0.2894 | 0.2894 |
| **total** |  | 2733724 | 1030158 | 92209541 | 5465878 | 0.3557 | ≈11.2849 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
