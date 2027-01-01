# Custo — KB_ACERTOS_s3

> Gerado por `sdd/bin/custo-feature.sh` em 2027-01-01 00:02 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 40 | 35202 | 2992735 | 246401 | 0.0000 | 2.9247 + n/d | 0h05m39s |
| ↳ modelo claude · claude-haiku-5-5 | — | 4 | 5773 | 4568 | 29111 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-opus-5-6 | — | 36 | 29429 | 2988167 | 217290 | 0.0000 | 2.9247 | — |
| design | 1 | 2 | 667 | 311361 | 9090 | 0.0000 | 0.1483 | 0h00m16s |
| ↳ modelo claude · claude-opus-5-6 | — | 2 | 667 | 311361 | 9090 | 0.0000 | 0.1483 | — |
| build | 1 | 134 | 48648 | 11225302 | 634661 | 0.0000 | 8.2958 | 0h20m05s |
| ↳ modelo claude · claude-opus-5-6 | — | 134 | 48648 | 11225302 | 634661 | 0.0000 | 8.2958 | — |
| release | 1 | 18 | 10601 | 1592565 | 33040 | 0.0000 | 0.7949 | 0h09m56s |
| ↳ modelo claude · claude-opus-5-6 | — | 18 | 10601 | 1592565 | 33040 | 0.0000 | 0.7949 | — |
| ↳ papel avaliador · claude-opus-5-6 | 1 | 30 | 16791 | 2299515 | 229910 | 0.0000 | 2.6351 | 0h00m00s |
| sem fase | 0 | 28 | 28893 | 3266947 | 77845 | 0.0000 | 1.8541 | 0h12m58s |
| ↳ modelo claude · claude-opus-5-6 | — | 28 | 28893 | 3266947 | 77845 | 0.0000 | 1.8541 | — |
| revisão | 1 | 50886 | 9428 | 8320 | 0 | 0.0184 | ≈0.1878 | 0h02m23s |
| ↳ modelo codex · gpt-6.1-sol | — | 33271 | 2313 | 8320 | 0 | 0.0000 | ≈0.1694 | — |
| ↳ modelo openrouter · qwen/qwen3.7-plus | — | 17615 | 7115 | 0 | 0 | 0.0184 | 0.0184 | — |
| **total** | 5 | 51108 | 133439 | 19397230 | 1001037 | 0.0184 | ≈14.2058 + n/d | 0h48m55s |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | 0.0002 | — |

Voltas do Verify Gate: 4 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-haiku-5-5) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
