# Custo — F41_CUSTO_DA_FRENTE

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-06 04:30 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 2 | 188 | 114417 | 14490625 | 444959 | 0.0000 | 8.7469 | 1h13m23s |
| ↳ modelo claude · claude-opus-5-5 | — | 188 | 114417 | 14490625 | 444959 | 0.0000 | 8.7469 | — |
| design | 2 | 52 | 46352 | 6612446 | 66685 | 0.0000 | 2.7832 | 0h12m43s |
| ↳ modelo claude · claude-opus-5-5 | — | 52 | 46352 | 6612446 | 66685 | 0.0000 | 2.7832 | — |
| build | 4 | 604 | 219251 | 58754626 | 728407 | 0.0000 | 21.9656 | 0h49m01s |
| ↳ modelo claude · claude-opus-5-5 | — | 604 | 219251 | 58754626 | 728407 | 0.0000 | 21.9656 | — |
| release | 3 | 552 | 141333 | 50329086 | 414554 | 0.0000 | 16.2111 | 0h41m31s |
| ↳ modelo claude · claude-opus-5-5 | — | 552 | 141333 | 50329086 | 414554 | 0.0000 | 16.2111 | — |
| ↳ papel revisor-governanca · claude-opus-5-5 | 2 | 110 | 61184 | 7921165 | 307430 | 0.0000 | 5.2678 | 0h00m00s |
| sem fase | 0 | 192 | 53043 | 16560885 | 523597 | 0.0000 | 8.5626 | 0h24m24s |
| ↳ modelo claude · claude-opus-5-5 | — | 192 | 53043 | 16560885 | 523597 | 0.0000 | 8.5626 | — |
| revisão | 14 | 1270197 | 222354 | 189184 | 0 | 0.0756 + n/d | 1.0725 + n/d | 0h57m56s |
| ↳ modelo claude · claude-opus-5-5 | — | 121131 | 1743 | 0 | 0 | 0.0000 | 0.9969 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 665198 | 71272 | 189184 | 0 | 0.0000 | n/d | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 483868 | 149339 | 0 | 0 | 0.0756 + n/d | 0.0756 + n/d | — |
| **total** | 25 | 1271785 | 796750 | 146936852 | 2178202 | 0.0756 + n/d | 59.3419 + n/d | 3h21m03s |

Voltas do Verify Gate: 15 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 0.
Modelos sem preço: 1 (codex · gpt-6.1-sol) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
