# Custo — CI_UMA_BATERIA

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-23 23:50 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 26 | 29883 | 1483345 | 253645 | 0.0000 | n/d | 0h03m15s |
| ↳ modelo claude · claude-haiku-5-5 | — | 4 | 11165 | 5515 | 82056 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-opus-5-6 | — | 22 | 18718 | 1477830 | 171589 | 0.0000 | n/d | — |
| design | 1 | 4 | 9563 | 501117 | 27592 | 0.0000 | n/d | 0h01m12s |
| ↳ modelo claude · claude-opus-5-6 | — | 4 | 9563 | 501117 | 27592 | 0.0000 | n/d | — |
| build | 1 | 216 | 130190 | 17760058 | 1235792 | 0.0000 | n/d | 1h50m06s |
| ↳ modelo claude · claude-opus-5-6 | — | 216 | 130190 | 17760058 | 1235792 | 0.0000 | n/d | — |
| release | 1 | 84 | 27505 | 4918447 | 145850 | 0.0000 | n/d | 0h09m02s |
| ↳ modelo claude · claude-opus-5-6 | — | 84 | 27505 | 4918447 | 145850 | 0.0000 | n/d | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 14 | 8963 | 885442 | 133177 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 0 | 0 | 0 | 0 | 0.0000 | 0.0000 | 0h00m01s |
| revisão | 3 | 115964 | 36746 | 0 | 0 | 0.1934 | 0.1934 | 0h06m03s |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 61011 | 32178 | 0 | 0 | 0.0104 | 0.0104 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 54953 | 4568 | 0 | 0 | 0.1830 | 0.1830 | — |
| **total** | 7 | 116294 | 233887 | 24662967 | 1662879 | 0.1934 | 0.1934 + n/d | 2h03m36s |

Voltas do Verify Gate: 3 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 4 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv); sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 2 (claude · claude-haiku-5-5; claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
