# Custo — CHAVE_SECRETA_NO_COMMIT

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-17 12:28 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brainstorm | 1 | 68 | 25976 | 4824354 | 81181 | 0.0000 | 2.1341 | 0h04m04s |
| ↳ modelo claude · claude-opus-5-5 | — | 68 | 25976 | 4824354 | 81181 | 0.0000 | 2.1341 | — |
| define | 1 | 24 | 15133 | 1905252 | 148990 | 0.0000 | 1.8757 | 0h02m10s |
| ↳ modelo claude · claude-opus-5-5 | — | 24 | 15133 | 1905252 | 148990 | 0.0000 | 1.8757 | — |
| design | 1 | 78 | 60501 | 4750576 | 291343 | 0.0000 | 6.8027 + n/d | 0h08m23s |
| ↳ modelo claude · claude-fable-5-2 | — | 70 | 49886 | 4672192 | 242015 | 0.0000 | 6.8027 | — |
| ↳ modelo claude · claude-haiku-5-5 | — | 8 | 10615 | 78384 | 49328 | 0.0000 | n/d | — |
| build | 1 | 144 | 103665 | 14011908 | 701967 | 0.0000 | 12.3713 | 1h04m09s |
| ↳ modelo claude · claude-fable-5-2 | — | 52 | 53447 | 7014597 | 101271 | 0.0000 | 5.1616 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 92 | 50218 | 6997311 | 600696 | 0.0000 | 7.2098 | — |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 | — |
| release | 1 | 76 | 24836 | 4325120 | 344998 | 0.0000 | 4.1220 | 0h12m40s |
| ↳ modelo claude · claude-opus-5-5 | — | 76 | 24836 | 4325120 | 344998 | 0.0000 | 4.1220 | — |
| sem fase | 0 | 76 | 32672 | 5592243 | 529847 | 0.0000 | 8.5283 | 0h10m53s |
| ↳ modelo claude · claude-fable-5-2 | — | 14 | 11523 | 1512722 | 285856 | 0.0000 | 5.3373 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 62 | 21149 | 4079521 | 243991 | 0.0000 | 3.1911 | — |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 | — |
| revisão | 7 | 857425 | 357491 | 0 | 0 | 0.5627 + n/d | 12.6868 + n/d | 1h22m24s |
| ↳ modelo claude · claude-fable-5-2 | — | 351373 | 165648 | 0 | 0 | 0.0000 | 12.1241 | — |
| ↳ modelo codex · ? | — | 0 | 0 | 0 | 0 | 0.0000 | n/d | — |
| ↳ modelo openrouter · ? | — | 0 | 0 | 0 | 0 | n/d | n/d | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-pro | — | 282621 | 125834 | 0 | 0 | 0.4030 | 0.4030 | — |
| ↳ modelo openrouter · qwen/qwen3.7-plus | — | 223431 | 66009 | 0 | 0 | 0.1597 | 0.1597 | — |
| **total** | 12 | 857891 | 620274 | 35409453 | 2098326 | 0.5627 + n/d | 48.5210 + n/d | 1h42m22s |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 | — |

Voltas do Verify Gate: 6 (verde na 2ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-haiku-5-5) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
