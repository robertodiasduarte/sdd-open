# Custo da frente — F93

> Gerado por `sdd/bin/custo-feature.sh --frente F93` em 2026-12-29 19:18 UTC. Soma dos `sdd/reports/CUSTO_<FEATURE>.md` das features da frente (linha `features:` da fila). Só números. Valores em US$; `n/d` = sem relatório, sem registro ou sem preço, nunca zero; os valores escritos se somam sem novo arredondamento.

## Por feature

| Feature | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| KB_DEGRAU_DECISAO_JUDICIAL | 584110 | 480954 | 63866016 | 4620299 | 0.8415 | 0.8415 + n/d |
| KB_DEGRAU_DECISAO_JUDICIAL_s2 | 521484 | 1150680 | 140664789 | 13114426 | 0.8318 | 0.8318 + n/d |
| KB_DEGRAU_DECISAO_JUDICIAL_s3 | 2638126 | 881738 | 109511363 | 5820611 | 3.6389 | 3.6389 + n/d |
| KB_DEGRAU_DECISAO_JUDICIAL_s4 | 1008807 | 605843 | 92006650 | 6615199 | 1.0254 | 3.4016 + n/d |

## Por fase

| Fase | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---:|---:|---:|---:|---:|---:|
| define | 284 | 324643 | 26668624 | 2383953 | 0.0000 | n/d |
| ↳ modelo claude · claude-haiku-5-5 | 30 | 33729 | 726621 | 299344 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 254 | 290914 | 25942003 | 2084609 | 0.0000 | n/d |
| design | 1372 | 707381 | 85276241 | 6530149 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 446 | 422505 | 49269194 | 2863260 | 0.0000 | n/d |
| ↳ modelo claude · claude-sonnet-5-6 | 926 | 284876 | 36007047 | 3666889 | 0.0000 | n/d |
| build | 964 | 528441 | 76595536 | 4294688 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 608 | 436023 | 61452831 | 2139906 | 0.0000 | n/d |
| ↳ modelo claude · claude-sonnet-5-6 | 356 | 92418 | 15142705 | 2154782 | 0.0000 | n/d |
| release | 386 | 180558 | 37656462 | 1765640 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 386 | 180558 | 37656462 | 1765640 | 0.0000 | n/d |
| revisao | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 84 | 44454 | 8316576 | 434742 | 0.0000 | n/d |
| sem fase | 2716 | 992038 | 171535379 | 14761363 | 0.0000 | n/d |
| ↳ modelo claude · claude-opus-5-6 | 1566 | 637268 | 127354677 | 8447997 | 0.0000 | n/d |
| ↳ modelo claude · claude-sonnet-5-6 | 1150 | 354770 | 44180702 | 6313366 | 0.0000 | n/d |
| revisão | 4746721 | 341700 | 0 | 0 | 6.3376 | 8.7138 |
| ↳ modelo claude · claude-opus-5-5 | 274911 | 2991 | 0 | 0 | 0.0000 | 2.3762 |
| ↳ modelo openrouter · deepseek/deepseek-v4-flash | 2348171 | 258780 | 0 | 0 | 0.2293 | 0.2293 |
| ↳ modelo openrouter · openai/gpt-6.1-sol | 2123639 | 79929 | 0 | 0 | 6.1083 | 6.1083 |
| **total** | 4752527 | 3119215 | 406048818 | 30170535 | 6.3376 | 8.7138 + n/d |

## Por modelo

| Agente | Modelo | Entrada | Saída | Cache lido | Cache criado | Pago US$ | Nominal US$ |
|---|---|---:|---:|---:|---:|---:|---:|
| claude | claude-haiku-5-5 | 30 | 33729 | 726621 | 299344 | 0.0000 | n/d |
| claude | claude-opus-5-5 | 274911 | 2991 | 0 | 0 | 0.0000 | 2.3762 |
| claude | claude-opus-5-6 | 3344 | 2011722 | 309991743 | 17736154 | 0.0000 | n/d |
| claude | claude-sonnet-5-6 | 2432 | 732064 | 95330454 | 12135037 | 0.0000 | n/d |
| openrouter | deepseek/deepseek-v4-flash | 2348171 | 258780 | 0 | 0 | 0.2293 | 0.2293 |
| openrouter | openai/gpt-6.1-sol | 2123639 | 79929 | 0 | 0 | 6.1083 | 6.1083 |
| **total** |  | 4752527 | 3119215 | 406048818 | 30170535 | 6.3376 | 8.7138 + n/d |

Features com relatório: 4 de 4.
Features sem relatório: nenhuma.
Modelos sem preço: 3 (claude · claude-haiku-5-5; claude · claude-opus-5-6; claude · claude-sonnet-5-6) — copie o preço da página oficial do fornecedor para sdd/precos/, com a URL e a data.
Fora da conta: 0.
