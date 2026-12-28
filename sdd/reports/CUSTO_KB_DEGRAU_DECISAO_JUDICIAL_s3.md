# Custo — KB_DEGRAU_DECISAO_JUDICIAL_s3

> Gerado por `sdd/bin/custo-feature.sh` em 2026-12-28 21:42 UTC. Só números: nenhum texto das sessões. Valores em US$; `n/d` = sem registro ou sem preço, nunca zero. O tempo ativo do total é o das sessões (o da revisão fica na linha dela).

| Fase | Execuções | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ | Tempo ativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| define | 1 | 50 | 65254 | 4398804 | 440996 | 0.0000 | n/d | 0h08m38s |
| ↳ modelo claude · claude-opus-5-6 | — | 50 | 65254 | 4398804 | 440996 | 0.0000 | n/d | — |
| design | 1 | 52 | 75554 | 6920826 | 193868 | 0.0000 | n/d | 0h17m52s |
| ↳ modelo claude · claude-opus-5-6 | — | 52 | 75554 | 6920826 | 193868 | 0.0000 | n/d | — |
| build | 1 | 964 | 528441 | 76595536 | 4294688 | 0.0000 | n/d | 2h22m20s |
| ↳ modelo claude · claude-opus-5-6 | — | 608 | 436023 | 61452831 | 2139906 | 0.0000 | n/d | — |
| ↳ modelo claude · claude-sonnet-5-6 | — | 356 | 92418 | 15142705 | 2154782 | 0.0000 | n/d | — |
| release | 1 | 202 | 97538 | 20899791 | 883698 | 0.0000 | n/d | 0h22m27s |
| ↳ modelo claude · claude-opus-5-6 | — | 202 | 97538 | 20899791 | 883698 | 0.0000 | n/d | — |
| ↳ papel avaliador · claude-opus-5-6, claude-sonnet-5-6 | 4 | 250 | 272235 | 22888077 | 1626316 | 0.0000 | n/d | 0h00m00s |
| sem fase | 0 | 4 | 1816 | 696406 | 7361 | 0.0000 | n/d | 0h00m17s |
| ↳ modelo claude · claude-opus-5-6 | — | 4 | 1816 | 696406 | 7361 | 0.0000 | n/d | — |
| revisão | 9 | 2636854 | 113135 | 0 | 0 | 3.6389 | 3.6389 | 0h24m59s |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | — | 1386169 | 74605 | 0 | 0 | 0.1268 | 0.1268 | — |
| ↳ modelo openrouter · openai/gpt-6.1-sol | — | 1250685 | 38530 | 0 | 0 | 3.5121 | 3.5121 | — |
| **total** | 13 | 2638126 | 881738 | 109511363 | 5820611 | 3.6389 | 3.6389 + n/d | 3h11m34s |

Voltas do Verify Gate: 12 (verde na 1ª).
Leitores de sessão: claude LIDO · codex SEM REGISTRO.
Fora da conta: 5 (marca: fase sem fim: build (fechada no início de release); sem preço: claude · claude-opus-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-opus-5-6 (entrada e saída, precos.tsv); sem preço: claude · claude-sonnet-5-6 (cache, precos-cache.tsv); sem preço: claude · claude-sonnet-5-6 (entrada e saída, precos.tsv)).
Modelos sem preço: 2 (claude · claude-opus-5-6; claude · claude-sonnet-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
