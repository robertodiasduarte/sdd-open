# Custo — F41_CUSTO_DA_FRENTE

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-05 18:21 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 | 1h06m05s |
| ↳ modelo claude · claude-opus-5-5 | — | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 | — |
| design | 1 | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 | 0h11m58s |
| ↳ modelo claude · claude-opus-5-5 | — | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 | — |
| build | 2 | 410 | 128184 | 33637140 | 511863 | 0.0000 | 13.3877 | 0h28m14s |
| ↳ modelo claude · claude-opus-5-5 | — | 410 | 128184 | 33637140 | 511863 | 0.0000 | 13.3877 | — |
| release | 2 | 316 | 78013 | 30528079 | 281713 | 0.0000 | 9.9208 | 0h26m44s |
| ↳ modelo claude · claude-opus-5-5 | — | 316 | 78013 | 30528079 | 281713 | 0.0000 | 9.9208 | — |
| ↳ papel revisor-governanca · claude-opus-5-5 | 1 | 50 | 25535 | 3549427 | 126107 | 0.0000 | 2.2296 | 0h00m00s |
| sem fase | 0 | 122 | 35445 | 9396736 | 79036 | 0.0000 | 3.2210 | 0h20m28s |
| ↳ modelo claude · claude-opus-5-5 | — | 122 | 35445 | 9396736 | 79036 | 0.0000 | 3.2210 | — |
| revisão | 7 | 596685 | 58139 | 95872 | 0 | 0.0262 + n/d | 1.0231 + n/d | 0h20m40s |
| ↳ modelo claude · claude-opus-5-5 | — | 121131 | 1743 | 0 | 0 | 0.0000 | 0.9969 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 282139 | 27152 | 95872 | 0 | 0.0000 | n/d | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 193415 | 29244 | 0 | 0 | 0.0262 + n/d | 0.0262 + n/d | — |
| **total** | 13 | 597669 | 395218 | 86799065 | 1126673 | 0.0262 + n/d | 34.1226 + n/d | 2h33m30s |

Voltas do Verify Gate: 9 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 0.
Modelos sem preço: 1 (codex · gpt-6.1-sol) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
