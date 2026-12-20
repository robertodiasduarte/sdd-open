# Custo — SDD_RTC

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-20 14:38 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brainstorm | 1 | 84 | 53150 | 4362054 | 224960 | 0.0000 | 5.2000 | 0h06m42s |
| ↳ modelo claude · claude-fable-5-2 | — | 12 | 11947 | 846738 | 153201 | 0.0000 | 3.0985 | — |
| ↳ modelo claude · claude-opus-5-5 | — | 72 | 41203 | 3515316 | 71759 | 0.0000 | 2.1015 | — |
| define | 1 | 108 | 64134 | 10711202 | 324925 | 0.0000 | 6.0248 | 0h06m48s |
| ↳ modelo claude · claude-opus-5-5 | — | 108 | 64134 | 10711202 | 324925 | 0.0000 | 6.0248 | — |
| design | 1 | 36 | 17554 | 5540455 | 29151 | 0.0000 | 1.6925 | 0h02m41s |
| ↳ modelo claude · claude-opus-5-5 | — | 36 | 17554 | 5540455 | 29151 | 0.0000 | 1.6925 | — |
| build | 1 | 118 | 31917 | 10762450 | 253847 | 0.0000 | 4.8221 | 0h05m37s |
| ↳ modelo claude · claude-opus-5-5 | — | 118 | 31917 | 10762450 | 253847 | 0.0000 | 4.8221 | — |
| release | 1 | 282 | 85359 | 23316465 | 390144 | 0.0000 | 9.4928 | 0h15m03s |
| ↳ modelo claude · claude-opus-5-5 | — | 282 | 85359 | 23316465 | 390144 | 0.0000 | 9.4928 | — |
| sem fase | 0 | 28 | 9199 | 3235669 | 41764 | 0.0000 | 1.1653 | 0h01m55s |
| ↳ modelo claude · claude-opus-5-5 | — | 28 | 9199 | 3235669 | 41764 | 0.0000 | 1.1653 | — |
| revisão | 6 | 1955384 | 77616 | 120064 | 0 | 0.0899 | ≈4.2570 | 0h16m24s |
| ↳ modelo codex · gpt-6.1-sol | — | 957941 | 20753 | 120064 | 0 | 0.0000 | ≈4.1671 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 997443 | 56863 | 0 | 0 | 0.0899 | 0.0899 | — |
| **total** | 11 | 1956040 | 338929 | 58048359 | 1264791 | 0.0899 | ≈32.6544 | 0h38m47s |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | -0.0001 | — |

Voltas do Verify Gate: 6 (verde na 3ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (marca: fase sem fim: build (fechada no início de release); marca: fim sem início: build).
Modelos sem preço: nenhum.
