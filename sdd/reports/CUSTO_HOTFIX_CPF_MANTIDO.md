# Custo — HOTFIX_CPF_MANTIDO

> Gerado por `sdd/bin/custo-feature.sh` em 2027-01-02 17:39 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 60 | 69126 | 4515210 | 405893 | 0.0000 | 7.2492 | 0h10m07s |
| ↳ modelo claude · claude-fable-5-2 | — | 4 | 22550 | 183386 | 158151 | 0.0000 | 3.4691 | — |
| ↳ modelo claude · claude-opus-5-6 | — | 56 | 46576 | 4331824 | 247742 | 0.0000 | 3.7800 | — |
| ↳ arredondamento | — | 0 | 0 | 0 | 0 | 0.0000 | 0.0001 | — |
| design | 1 | 8 | 20555 | 933249 | 71887 | 0.0000 | 1.1729 | 0h03m00s |
| ↳ modelo claude · claude-opus-5-6 | — | 8 | 20555 | 933249 | 71887 | 0.0000 | 1.1729 | — |
| build | 1 | 226 | 125179 | 23602917 | 842144 | 0.0000 | 13.9622 | 0h41m03s |
| ↳ modelo claude · claude-opus-5-6 | — | 226 | 125179 | 23602917 | 842144 | 0.0000 | 13.9622 | — |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 18 | 13412 | 1166418 | 140118 | 0.0000 | 1.6225 | 0h00m00s |
| sem fase | 0 | 90 | 45942 | 6413143 | 487538 | 0.0000 | 6.1021 | 0h12m23s |
| ↳ modelo claude · claude-opus-5-6 | — | 90 | 45942 | 6413143 | 487538 | 0.0000 | 6.1021 | — |
| revisão | 8 | 795684 | 104517 | 156672 | 0 | 0.3491 + n/d | ≈2.7166 + n/d | 0h58m44s |
| ↳ modelo codex · gpt-6.1-sol | — | 435047 | 39729 | 156672 | 0 | 0.0000 | ≈2.3675 | — |
| ↳ modelo openrouter · ? | — | 0 | 0 | 0 | 0 | 0.1154 + n/d | 0.1154 + n/d | — |
| ↳ modelo openrouter · qwen/qwen3.7-plus | — | 360637 | 64788 | 0 | 0 | 0.2337 | 0.2337 | — |
| **total** | 11 | 796068 | 365319 | 35621191 | 1807462 | 0.3491 + n/d | ≈31.2030 + n/d | 1h06m34s |

Voltas do Verify Gate: 3 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 1 (marca: fim sem início: release).
Modelos sem preço: nenhum.
