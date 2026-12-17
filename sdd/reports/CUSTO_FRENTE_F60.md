# Custo da frente — F60

> Gerado por `sdd/bin/custo-feature.sh --frente F60` em 2026-12-17 12:28 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| CHAVE_SECRETA_NO_COMMIT | 857891 | 620274 | 35409453 | 2098326 | 0.5627 + n/d | 48.5210 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 24 | 15133 | 1905252 | 148990 | 0.0000 | 1.8757 |
| ↳ modelo claude · claude-opus-5-5 | 24 | 15133 | 1905252 | 148990 | 0.0000 | 1.8757 |
| design | 78 | 60501 | 4750576 | 291343 | 0.0000 | 6.8027 + n/d |
| ↳ modelo claude · claude-fable-5-2 | 70 | 49886 | 4672192 | 242015 | 0.0000 | 6.8027 |
| ↳ modelo claude · claude-haiku-5-5 | 8 | 10615 | 78384 | 49328 | 0.0000 | n/d |
| build | 144 | 103665 | 14011908 | 701967 | 0.0000 | 12.3713 |
| ↳ modelo claude · claude-fable-5-2 | 52 | 53447 | 7014597 | 101271 | 0.0000 | 5.1616 |
| ↳ modelo claude · claude-opus-5-5 | 92 | 50218 | 6997311 | 600696 | 0.0000 | 7.2098 |
| ↳ arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| release | 76 | 24836 | 4325120 | 344998 | 0.0000 | 4.1220 |
| ↳ modelo claude · claude-opus-5-5 | 76 | 24836 | 4325120 | 344998 | 0.0000 | 4.1220 |
| brainstorm | 68 | 25976 | 4824354 | 81181 | 0.0000 | 2.1341 |
| ↳ modelo claude · claude-opus-5-5 | 68 | 25976 | 4824354 | 81181 | 0.0000 | 2.1341 |
| sem fase | 76 | 32672 | 5592243 | 529847 | 0.0000 | 8.5283 |
| ↳ modelo claude · claude-fable-5-2 | 14 | 11523 | 1512722 | 285856 | 0.0000 | 5.3373 |
| ↳ modelo claude · claude-opus-5-5 | 62 | 21149 | 4079521 | 243991 | 0.0000 | 3.1911 |
| ↳ arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| revisão | 857425 | 357491 | 0 | 0 | 0.5627 + n/d | 12.6868 + n/d |
| ↳ modelo claude · claude-fable-5-2 | 351373 | 165648 | 0 | 0 | 0.0000 | 12.1241 |
| ↳ modelo codex · ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| ↳ modelo openrouter · ? | 0 | 0 | 0 | 0 | n/d | n/d |
| ↳ modelo openrouter · deepseek/deepseek-v4-pro | 282621 | 125834 | 0 | 0 | 0.4030 | 0.4030 |
| ↳ modelo openrouter · qwen/qwen3.7-plus | 223431 | 66009 | 0 | 0 | 0.1597 | 0.1597 |
| arredondamento | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 |
| **total** | 857891 | 620274 | 35409453 | 2098326 | 0.5627 + n/d | 48.5210 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-fable-5-2 | 351509 | 280504 | 13199511 | 629142 | 0.0000 | 29.4257 |
| claude | claude-haiku-5-5 | 8 | 10615 | 78384 | 49328 | 0.0000 | n/d |
| claude | claude-opus-5-5 | 322 | 137312 | 22131558 | 1419856 | 0.0000 | 18.5327 |
| codex | ? | 0 | 0 | 0 | 0 | 0.0000 | n/d |
| openrouter | ? | 0 | 0 | 0 | 0 | n/d | n/d |
| openrouter | deepseek/deepseek-v4-pro | 282621 | 125834 | 0 | 0 | 0.4030 | 0.4030 |
| openrouter | qwen/qwen3.7-plus | 223431 | 66009 | 0 | 0 | 0.1597 | 0.1597 |
| — | arredondamento | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 |
| **total** |  | 857891 | 620274 | 35409453 | 2098326 | 0.5627 + n/d | 48.5210 + n/d |

Features com relatório: 1 de 1.
Features sem relatório: nenhuma.
Modelos sem preço: 1 (claude · claude-haiku-5-5) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
