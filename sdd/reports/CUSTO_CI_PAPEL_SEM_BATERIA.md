# Custo — CI_PAPEL_SEM_BATERIA

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-28 18:39 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 34 | 30848 | 3369189 | 230324 | 0.0000 | n/d | 0h03m21s |
| ↳ modelo claude · claude-opus-5-6 | — | 34 | 30848 | 3369189 | 230324 | 0.0000 | n/d | — |
| design | 1 | 2 | 887 | 305776 | 2739 | 0.0000 | n/d | 0h00m09s |
| ↳ modelo claude · claude-opus-5-6 | — | 2 | 887 | 305776 | 2739 | 0.0000 | n/d | — |
| build | 1 | 448 | 192263 | 37705084 | 1663007 | 0.0000 | n/d | 1h12m10s |
| ↳ modelo claude · claude-opus-5-6 | — | 448 | 192263 | 37705084 | 1663007 | 0.0000 | n/d | — |
| release | 1 | 60 | 19078 | 6875978 | 217409 | 0.0000 | n/d | 0h09m45s |
| ↳ modelo claude · claude-opus-5-6 | — | 60 | 19078 | 6875978 | 217409 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6 | 1 | 162 | 69004 | 14813909 | 606997 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 24 | 21066 | 2170250 | 175799 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 2 | 1010 | 303932 | 1844 | 0.0000 | n/d | 0h00m30s |
| ↳ modelo claude · claude-opus-5-6 | — | 2 | 1010 | 303932 | 1844 | 0.0000 | n/d | — |
| revisão | 4 | 252807 | 80402 | 0 | 0 | 0.2762 | 3.1609 | 0h14m05s |
| ↳ modelo claude · claude-fable-5-2 | — | 39491 | 40870 | 0 | 0 | 0.0000 | 2.2600 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 39020 | 16122 | 0 | 0 | 0.0000 | 0.6247 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 92937 | 17225 | 0 | 0 | 0.0110 | 0.0110 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 81359 | 6185 | 0 | 0 | 0.2652 | 0.2652 | — |
| **total** | 8 | 253353 | 324488 | 48559959 | 2115323 | 0.2762 | 3.1609 + n/d | 1h25m56s |

Voltas do Verify Gate: 1 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
