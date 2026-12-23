# Custo — SDD_COMPARTILHAR

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-23 12:58 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brainstorm | 1 | 12 | 21835 | 1190172 | 153874 | 0.0000 | n/d | 0h03m13s |
| ↳ modelo claude · claude-opus-5-6 | — | 12 | 21835 | 1190172 | 153874 | 0.0000 | n/d | — |
| define | 1 | 26 | 30638 | 1851567 | 300655 | 0.0000 | n/d | 0h03m02s |
| ↳ modelo claude · claude-opus-5-6 | — | 26 | 30638 | 1851567 | 300655 | 0.0000 | n/d | — |
| ux-review | 1 | 6 | 7561 | 485281 | 18988 | 0.0000 | n/d | 0h00m59s |
| ↳ modelo claude · claude-opus-5-6 | — | 6 | 7561 | 485281 | 18988 | 0.0000 | n/d | — |
| design | 1 | 14 | 20693 | 1647369 | 133441 | 0.0000 | n/d | 0h03m07s |
| ↳ modelo claude · claude-opus-5-6 | — | 14 | 20693 | 1647369 | 133441 | 0.0000 | n/d | — |
| build | 1 | 256 | 214588 | 26938609 | 1421580 | 0.0000 | n/d | 1h06m48s |
| ↳ modelo claude · claude-opus-5-6 | — | 256 | 214588 | 26938609 | 1421580 | 0.0000 | n/d | — |
| release | 1 | 254 | 108897 | 20727117 | 1429493 | 0.0000 | n/d | 0h32m43s |
| ↳ modelo claude · claude-opus-5-6 | — | 254 | 108897 | 20727117 | 1429493 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6 | 2 | 106 | 113863 | 10291831 | 802009 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-design · claude-opus-5-6 | 1 | 44 | 25095 | 4908864 | 294247 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 20 | 19976 | 1285039 | 247175 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 400 | 437578 | 39257682 | 2007847 | 0.0000 | n/d | 2h06m49s |
| ↳ modelo claude · claude-opus-5-6 | — | 400 | 437578 | 39257682 | 2007847 | 0.0000 | n/d | — |
| revisão | 9 | 2732756 | 188368 | 111744 | 0 | 0.3557 | ≈11.2849 | 1h02m02s |
| ↳ modelo claude · claude-opus-5-5 | — | 774926 | 7339 | 0 | 0 | 0.0000 | 6.6699 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 737194 | 85878 | 111744 | 0 | 0.0000 | ≈4.2593 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 689003 | 30197 | 0 | 0 | 0.0663 | 0.0663 | — |
| ↳ modelo openrouter · qwen/qwen3.7-plus | — | 531633 | 64954 | 0 | 0 | 0.2894 | 0.2894 | — |
| **total** | 15 | 2733724 | 1030158 | 92209541 | 5465878 | 0.3557 | ≈11.2849 + n/d | 3h56m42s |

Voltas do Verify Gate: 8 (verde na 2ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 2 (sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
