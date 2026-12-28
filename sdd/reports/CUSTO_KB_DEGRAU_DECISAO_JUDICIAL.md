# Custo — KB_DEGRAU_DECISAO_JUDICIAL

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-27 21:37 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 76 | 92735 | 5202851 | 608630 | 0.0000 | n/d | 0h10m23s |
| ↳ modelo claude · claude-haiku-5-5 | — | 30 | 33729 | 726621 | 299344 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-opus-5-6 | — | 46 | 59006 | 4476230 | 309286 | 0.0000 | n/d | — |
| design | 1 | 76 | 70744 | 8841672 | 307111 | 0.0000 | n/d | 0h18m20s |
| ↳ modelo claude · claude-opus-5-6 | — | 76 | 70744 | 8841672 | 307111 | 0.0000 | n/d | — |
| revisao | 1 | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d | 0h05m48s |
| ↳ modelo claude · claude-opus-5-6 | — | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d | — |
| release | 1 | 32 | 15593 | 3897686 | 131748 | 0.0000 | n/d | 0h02m57s |
| ↳ modelo claude · claude-opus-5-6 | — | 32 | 15593 | 3897686 | 131748 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6 | 2 | 56 | 63696 | 4061541 | 374524 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 26 | 30925 | 2345479 | 184747 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 572 | 199927 | 37607231 | 3138068 | 0.0000 | n/d | 1h07m18s |
| ↳ modelo claude · claude-opus-5-6 | — | 572 | 199927 | 37607231 | 3138068 | 0.0000 | n/d | — |
| revisão | 4 | 583270 | 57501 | 0 | 0 | 0.8415 | 0.8415 | 0h09m52s |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 305797 | 45858 | 0 | 0 | 0.0315 | 0.0315 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 277473 | 11643 | 0 | 0 | 0.8100 | 0.8100 | — |
| **total** | 8 | 584110 | 480954 | 63866016 | 4620299 | 0.8415 | 0.8415 + n/d | 1h44m49s |

Voltas do Verify Gate: 3 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 4 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv); sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 2 (claude · claude-haiku-5-5; claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
