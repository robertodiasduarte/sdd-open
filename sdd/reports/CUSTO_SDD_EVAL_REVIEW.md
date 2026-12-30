# Custo — SDD_EVAL_REVIEW

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-30 13:38 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brainstorm | 1 | 78 | 35247 | 5225726 | 91255 | 0.0000 | n/d | 0h05m28s |
| ↳ modelo claude · claude-opus-5-6 | — | 78 | 35247 | 5225726 | 91255 | 0.0000 | n/d | — |
| define | 1 | 36 | 31804 | 3800624 | 211298 | 0.0000 | n/d | 0h06m36s |
| ↳ modelo claude · claude-opus-5-6 | — | 36 | 31804 | 3800624 | 211298 | 0.0000 | n/d | — |
| design | 1 | 102 | 129377 | 10782141 | 553155 | 0.0000 | n/d | 0h34m45s |
| ↳ modelo claude · claude-opus-5-6 | — | 102 | 129377 | 10782141 | 553155 | 0.0000 | n/d | — |
| build | 1 | 226 | 142268 | 25930127 | 1069254 | 0.0000 | 13.6738 + n/d | 1h19m01s |
| ↳ modelo claude · claude-fable-5-2 | — | 84 | 69717 | 6606172 | 597700 | 0.0000 | 13.6738 | — |
| ↳ modelo claude · claude-opus-5-6 | — | 142 | 72551 | 19323955 | 471554 | 0.0000 | n/d | — |
| release | 1 | 58 | 28783 | 7991377 | 192073 | 0.0000 | n/d | 0h14m40s |
| ↳ modelo claude · claude-opus-5-6 | — | 58 | 28783 | 7991377 | 192073 | 0.0000 | n/d | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 28 | 18084 | 2563010 | 159875 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 4 | 2823 | 501995 | 41822 | 0.0000 | n/d | 0h00m24s |
| ↳ modelo claude · claude-opus-5-6 | — | 4 | 2823 | 501995 | 41822 | 0.0000 | n/d | — |
| revisão | 10 | 897258 | 265938 | 0 | 0 | 1.6791 | 1.6791 | 1h02m27s |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 468756 | 211655 | 0 | 0 | 0.0650 | 0.0650 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 428502 | 54283 | 0 | 0 | 1.6141 | 1.6141 | — |
| **total** | 15 | 897762 | 636240 | 54231990 | 2158857 | 1.6791 | 15.3529 + n/d | 2h20m55s |

Voltas do Verify Gate: 4 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
