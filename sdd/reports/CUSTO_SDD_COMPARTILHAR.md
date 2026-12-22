# Custo — SDD_COMPARTILHAR

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-22 16:19 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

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
| build | 1 | 230 | 195662 | 25376103 | 1283943 | 0.0000 | n/d | 0h56m31s |
| ↳ modelo claude · claude-opus-5-6 | — | 230 | 195662 | 25376103 | 1283943 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6 | 2 | 106 | 113863 | 10291831 | 802009 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-design · claude-opus-5-6 | 1 | 44 | 25095 | 4908864 | 294247 | 0.0000 | n/d | 0h00m00s |
| ↳ papel revisor-governanca · claude-opus-5-6 | 1 | 20 | 19976 | 1285039 | 247175 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 58 | 120552 | 6918499 | 371232 | 0.0000 | n/d | 0h21m38s |
| ↳ modelo claude · claude-opus-5-6 | — | 58 | 120552 | 6918499 | 371232 | 0.0000 | n/d | — |
| revisão | 6 | 1610942 | 117754 | 70656 | 0 | 0.2212 | ≈6.6184 | 0h36m32s |
| ↳ modelo claude · claude-opus-5-5 | — | 442005 | 4993 | 0 | 0 | 0.0000 | 3.8221 | — |
| ↳ modelo codex · gpt-6.1-sol | — | 452874 | 49968 | 70656 | 0 | 0.0000 | ≈2.5751 | — |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 412917 | 25761 | 0 | 0 | 0.0407 | 0.0407 | — |
| ↳ modelo openrouter · qwen/qwen3.7-plus | — | 303146 | 37032 | 0 | 0 | 0.1805 | 0.1805 | — |
| **total** | 11 | 1611288 | 514695 | 37539647 | 2262133 | 0.2212 | ≈6.6184 + n/d | 1h28m31s |

Voltas do Verify Gate: 1 (nenhuma verde).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 3 (marca: fase sem fim: build (fechada no fim da última sessão); sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 1 (claude · claude-opus-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
