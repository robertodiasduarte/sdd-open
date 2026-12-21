# Custo — SDD_RTC_s2

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-21 18:52 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 76 | 58444 | 5901353 | 239466 | 0.0000 | 4.2652 | 0h08m43s |
| ↳ modelo claude · claude-opus-5-5 | — | 76 | 58444 | 5901353 | 239466 | 0.0000 | 4.2652 | — |
| design | 1 | 92 | 59404 | 11216794 | 223860 | 0.0000 | 5.2227 | 0h11m48s |
| ↳ modelo claude · claude-opus-5-5 | — | 92 | 59404 | 11216794 | 223860 | 0.0000 | 5.2227 | — |
| build | 1 | 1450 | 649952 | 134003280 | 4105422 | 0.0000 | 69.6964 + n/d | 10h01m03s |
| ↳ modelo claude · claude-haiku-5-5 | — | 4 | 2163 | 5558 | 18103 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-opus-5-5 | — | 1374 | 607817 | 123332667 | 3763102 | 0.0000 | 66.9332 | — |
| ↳ modelo claude · claude-sonnet-5-5 | — | 72 | 39972 | 10665055 | 324217 | 0.0000 | 2.7632 | — |
| release | 1 | 764 | 329861 | 70494043 | 1571498 | 0.0000 | 16.6355 | 0h43m12s |
| ↳ modelo claude · claude-sonnet-5-5 | — | 764 | 329861 | 70494043 | 1571498 | 0.0000 | 16.6355 | — |
| ↳ papel revisor-design · claude-haiku-5-5, claude-opus-5-5 | 1 | 110 | 65006 | 8468579 | 266029 | 0.0000 | 4.9333 + n/d | 0h00m00s |
| sem fase | 0 | 282 | 231306 | 26849052 | 1327797 | 0.0000 | 24.8690 | 1h46m37s |
| ↳ modelo claude · claude-fable-5-2 | — | 88 | 83478 | 7227250 | 414865 | 0.0000 | 11.4231 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 162 | 139036 | 13956991 | 891741 | 0.0000 | 12.7067 | — |
| ↳ modelo claude · claude-sonnet-5-5 | — | 32 | 8792 | 5664811 | 21191 | 0.0000 | 0.7392 | — |
| revisão | 7 | 1810475 | 121776 | 47360 | 0 | 0.0657 | ≈7.2706 + n/d | 0h28m54s |
| ↳ modelo claude · claude-opus-5-5 | — | 363942 | 3124 | 0 | 0 | 0.0000 | 3.0641 | — |
| ↳ modelo codex · ? | — | 0 | 0 | 0 | 0 | 0.0000 | n/d | — |
| ↳ modelo codex · gpt-6.1-sol | — | 743624 | 77122 | 47360 | 0 | 0.0000 | ≈4.1408 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 702909 | 41530 | 0 | 0 | 0.0657 | 0.0657 | — |
| **total** | 11 | 1813139 | 1450743 | 248511882 | 7468043 | 0.0657 | ≈127.9595 + n/d | 12h51m24s |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 | — |

Voltas do Verify Gate: 7 (verde na 4ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-haiku-5-5 (cache, precos-cache.tsv); sem preço: claude · claude-haiku-5-5 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-haiku-5-5) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
