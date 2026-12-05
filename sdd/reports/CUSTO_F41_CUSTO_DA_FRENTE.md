# Custo — F41_CUSTO_DA_FRENTE

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-05 15:16 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 | 1h06m05s |
| ↳ modelo claude · claude-opus-5-5 | — | 92 | 53856 | 7459921 | 195583 | 0.0000 | 4.1341 | — |
| design | 1 | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 | 0h11m58s |
| ↳ modelo claude · claude-opus-5-5 | — | 44 | 41581 | 5681317 | 58478 | 0.0000 | 2.4359 | — |
| build | 1 | 250 | 83600 | 18635573 | 427544 | 0.0000 | 8.8205 | 0h20m47s |
| ↳ modelo claude · claude-opus-5-5 | — | 250 | 83600 | 18635573 | 427544 | 0.0000 | 8.8205 | — |
| release | 1 | 196 | 46275 | 16275670 | 235746 | 0.0000 | 6.0674 | 0h12m48s |
| ↳ modelo claude · ? | — | 0 | 0 | 0 | 0 | 0.0000 | 0.0000 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 196 | 46275 | 16275670 | 235746 | 0.0000 | 6.0674 | — |
| ↳ papel revisor-governanca · claude-opus-5-5 | 1 | 50 | 25535 | 3549427 | 126107 | 0.0000 | 2.2296 | 0h00m00s |
| sem fase | 0 | 16 | 2929 | 2038443 | 8329 | 0.0000 | 0.5330 | 0h00m22s |
| ↳ modelo claude · claude-opus-5-5 | — | 16 | 2929 | 2038443 | 8329 | 0.0000 | 0.5330 | — |
| revisão | 5 | 547658 | 54629 | 68480 | 0 | 0.0252 + n/d | 1.0221 + n/d | 0h17m29s |
| ↳ modelo claude · claude-opus-5-5 | — | 121131 | 1743 | 0 | 0 | 0.0000 | 0.9969 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 243824 | 23901 | 68480 | 0 | 0.0000 | n/d | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 182703 | 28985 | 0 | 0 | 0.0252 + n/d | 0.0252 + n/d | — |
| **total** | 9 | 548256 | 282870 | 50159404 | 925680 | 0.0252 + n/d | 23.0129 + n/d | 1h52m01s |

Voltas do Verify Gate: 7 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 0.
Modelos sem preço: 1 (codex · gpt-6.1-sol) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
