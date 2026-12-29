# Custo — SDD_IRPF

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-29 17:04 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brainstorm | 1 | 62 | 27976 | 4201477 | 28684 | 0.0000 | n/d | 0h02m41s |
| ↳ modelo claude · claude-opus-5-6 | — | 62 | 27976 | 4201477 | 28684 | 0.0000 | n/d | — |
| define | 1 | 72 | 39392 | 8500068 | 243073 | 0.0000 | n/d | 0h05m24s |
| ↳ modelo claude · claude-opus-5-6 | — | 72 | 39392 | 8500068 | 243073 | 0.0000 | n/d | — |
| design | 1 | 32 | 30421 | 3920447 | 167970 | 0.0000 | n/d | 0h05m30s |
| ↳ modelo claude · claude-opus-5-6 | — | 32 | 30421 | 3920447 | 167970 | 0.0000 | n/d | — |
| build | 1 | 102 | 80311 | 13668269 | 364621 | 0.0000 | n/d | 1h01m44s |
| ↳ modelo claude · claude-opus-5-6 | — | 102 | 80311 | 13668269 | 364621 | 0.0000 | n/d | — |
| release | 1 | 56 | 34331 | 6685566 | 418201 | 0.0000 | n/d | 0h08m35s |
| ↳ modelo claude · claude-opus-5-6 | — | 56 | 34331 | 6685566 | 418201 | 0.0000 | n/d | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 24 | 16292 | 2091540 | 183366 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 1170 | 814855 | 120506070 | 6229525 | 0.0000 | n/d | 3h06m09s |
| ↳ modelo claude · claude-haiku-5-5 | — | 4 | 6557 | 5729 | 55037 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-opus-5-6 | — | 1166 | 808298 | 120500341 | 6174488 | 0.0000 | n/d | — |
| revisão | 10 | 9392615 | 413630 | 0 | 0 | 6.3835 + n/d | 55.1124 + n/d | 1h05m11s |
| ↳ modelo claude · claude-opus-5-5 | — | 5056991 | 296638 | 0 | 0 | 0.0000 | 48.7289 | — |
| ↳ modelo openrouter · ? | — | 0 | 0 | 0 | 0 | n/d | n/d | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 2262846 | 86875 | 0 | 0 | 0.1978 | 0.1978 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 2072778 | 30117 | 0 | 0 | 6.1857 | 6.1857 | — |
| **total** | 15 | 9394109 | 1440916 | 157481897 | 7452074 | 6.3835 + n/d | 55.1124 + n/d | 4h30m05s |

Voltas do Verify Gate: 7 (verde na 2ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 4 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv); sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 2 (claude · claude-haiku-5-5; claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
