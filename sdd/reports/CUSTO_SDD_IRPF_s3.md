# Custo — SDD_IRPF_s3

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-30 21:14 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 60 | 48576 | 5250105 | 464557 | 0.0000 | n/d | 0h06m49s |
| ↳ modelo claude · claude-opus-5-6 | — | 60 | 48576 | 5250105 | 464557 | 0.0000 | n/d | — |
| design | 1 | 18 | 31826 | 1808706 | 353455 | 0.0000 | n/d | 0h04m14s |
| ↳ modelo claude · claude-opus-5-6 | — | 18 | 31826 | 1808706 | 353455 | 0.0000 | n/d | — |
| build | 1 | 274 | 171317 | 32177789 | 1302731 | 0.0000 | n/d | 0h52m05s |
| ↳ modelo claude · claude-opus-5-6 | — | 274 | 171317 | 32177789 | 1302731 | 0.0000 | n/d | — |
| release | 1 | 60 | 18584 | 8353169 | 42031 | 0.0000 | n/d | 0h04m25s |
| ↳ modelo claude · claude-opus-5-6 | — | 60 | 18584 | 8353169 | 42031 | 0.0000 | n/d | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 22 | 13909 | 1462117 | 149261 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 20 | 26044 | 2508629 | 70792 | 0.0000 | n/d | 0h03m34s |
| ↳ modelo claude · claude-opus-5-6 | — | 20 | 26044 | 2508629 | 70792 | 0.0000 | n/d | — |
| revisão | 7 | 1094545 | 97463 | 32256 | 0 | 0.5035 | ≈2.4378 | 0h21m00s |
| ↳ modelo codex · gpt-6.1-sol | — | 412457 | 18535 | 32256 | 0 | 0.0000 | ≈1.9343 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 536538 | 70559 | 0 | 0 | 0.0559 | 0.0559 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 145550 | 8369 | 0 | 0 | 0.4476 | 0.4476 | — |
| **total** | 11 | 1094977 | 393810 | 50130654 | 2233566 | 0.5035 | ≈2.4378 + n/d | 1h11m09s |

Voltas do Verify Gate: 2 (verde na 2ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
