# Custo — KB_ACERTOS_s2

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-31 18:06 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 132 | 103067 | 12013556 | 897946 | 0.0000 | n/d | 0h11m46s |
| ↳ modelo claude · claude-opus-5-6 | — | 132 | 103067 | 12013556 | 897946 | 0.0000 | n/d | — |
| design | 1 | 38 | 35903 | 3053979 | 131980 | 0.0000 | n/d | 0h03m42s |
| ↳ modelo claude · claude-opus-5-6 | — | 38 | 35903 | 3053979 | 131980 | 0.0000 | n/d | — |
| build | 1 | 1246 | 511489 | 87643964 | 5191673 | 0.0000 | n/d | 1h33m28s |
| ↳ modelo claude · claude-opus-5-6 | — | 1246 | 511489 | 87643964 | 5191673 | 0.0000 | n/d | — |
| release | 1 | 26 | 10871 | 2287421 | 123971 | 0.0000 | n/d | 0h02m46s |
| ↳ modelo claude · claude-opus-5-6 | — | 26 | 10871 | 2287421 | 123971 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6 | 4 | 168 | 130183 | 14363991 | 953418 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 28 | 11140 | 2659324 | 115200 | 0.0000 | n/d | 0h02m05s |
| ↳ modelo claude · claude-opus-5-6 | — | 28 | 11140 | 2659324 | 115200 | 0.0000 | n/d | — |
| revisão | 6 | 589331 | 75544 | 128256 | 0 | 0.0325 | ≈1.6667 | 0h18m38s |
| ↳ modelo codex · gpt-6.1-sol | — | 295563 | 28417 | 128256 | 0 | 0.0000 | ≈1.6342 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 293768 | 47127 | 0 | 0 | 0.0325 | 0.0325 | — |
| **total** | 10 | 590801 | 748014 | 107786500 | 6460770 | 0.0325 | ≈1.6667 + n/d | 1h53m49s |

Voltas do Verify Gate: 7 (verde na 2ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
