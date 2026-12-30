# Custo — SDD_EVAL_REVIEW_s2

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-30 21:03 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 62 | 47371 | 4669832 | 334332 | 0.0000 | n/d | 0h06m33s |
| ↳ modelo claude · claude-opus-5-6 | — | 62 | 47371 | 4669832 | 334332 | 0.0000 | n/d | — |
| design | 1 | 128 | 162397 | 13616773 | 922620 | 0.0000 | n/d | 0h25m07s |
| ↳ modelo claude · claude-opus-5-6 | — | 128 | 162397 | 13616773 | 922620 | 0.0000 | n/d | — |
| build | 1 | 176 | 92518 | 14433334 | 1157503 | 0.0000 | n/d | 0h19m21s |
| ↳ modelo claude · claude-opus-5-6 | — | 176 | 92518 | 14433334 | 1157503 | 0.0000 | n/d | — |
| release | 1 | 56 | 26820 | 6720787 | 76395 | 0.0000 | n/d | 0h23m24s |
| ↳ modelo claude · claude-opus-5-6 | — | 56 | 26820 | 6720787 | 76395 | 0.0000 | n/d | — |
| sem fase | 0 | 4 | 2735 | 452147 | 15800 | 0.0000 | n/d | 0h00m21s |
| ↳ modelo claude · claude-opus-5-6 | — | 4 | 2735 | 452147 | 15800 | 0.0000 | n/d | — |
| revisão | 8 | 891035 | 148038 | 42624 | 0 | 0.7383 | ≈1.9000 | 0h29m45s |
| ↳ modelo codex · gpt-6.1-sol | — | 234344 | 14387 | 42624 | 0 | 0.0000 | ≈1.1617 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 445176 | 118150 | 0 | 0 | 0.0545 | 0.0545 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 211515 | 15501 | 0 | 0 | 0.6838 | 0.6838 | — |
| **total** | 12 | 891461 | 479879 | 39935497 | 2506650 | 0.7383 | ≈1.9000 + n/d | 1h14m47s |

Voltas do Verify Gate: 7 (verde na 4ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
