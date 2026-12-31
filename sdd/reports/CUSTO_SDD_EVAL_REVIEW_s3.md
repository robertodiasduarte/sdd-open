# Custo — SDD_EVAL_REVIEW_s3

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-31 18:30 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 40 | 53198 | 4136720 | 278175 | 0.0000 | n/d | 0h14m53s |
| ↳ modelo claude · claude-opus-5-6 | — | 40 | 53198 | 4136720 | 278175 | 0.0000 | n/d | — |
| design | 1 | 52 | 51094 | 5557506 | 295450 | 0.0000 | n/d | 0h27m02s |
| ↳ modelo claude · claude-opus-5-6 | — | 52 | 51094 | 5557506 | 295450 | 0.0000 | n/d | — |
| build | 1 | 450 | 309293 | 40174059 | 2384043 | 0.0000 | n/d | 15h04m25s |
| ↳ modelo claude · claude-opus-5-6 | — | 438 | 304185 | 39894526 | 2217348 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-sonnet-5-6 | — | 12 | 5108 | 279533 | 166695 | 0.0000 | n/d | — |
| release | 1 | 44 | 19215 | 5503376 | 34713 | 0.0000 | n/d | 0h15m38s |
| ↳ modelo claude · claude-opus-5-6 | — | 44 | 19215 | 5503376 | 34713 | 0.0000 | n/d | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 26 | 21137 | 2496498 | 183927 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 10 | 3193 | 1315800 | 17067 | 0.0000 | n/d | 0h02m12s |
| ↳ modelo claude · claude-opus-5-6 | — | 10 | 3193 | 1315800 | 17067 | 0.0000 | n/d | — |
| revisão | 8 | 1608593 | 166735 | 112640 | 0 | 0.0621 | ≈7.0716 | 0h36m16s |
| ↳ modelo claude · claude-opus-5-5 | — | 411546 | 3019 | 0 | 0 | 0.0000 | 3.5323 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 623824 | 63961 | 112640 | 0 | 0.0000 | ≈3.4772 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 573223 | 99755 | 0 | 0 | 0.0621 | 0.0621 | — |
| **total** | 12 | 1609189 | 602728 | 56800101 | 3009448 | 0.0621 | ≈7.0716 + n/d | 16h04m11s |

Voltas do Verify Gate: 4 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 4 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv); sem preço: claude · claude-sonnet-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-sonnet-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 2 (claude · claude-opus-5-6; claude · claude-sonnet-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
