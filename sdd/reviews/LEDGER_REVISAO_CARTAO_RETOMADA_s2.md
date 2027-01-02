# Ledger da revisão — CARTAO_RETOMADA_s2

> Revisor `codex`, auditor `openrouter:qwen/qwen3.7-plus`, os configurados neste computador. Três rodadas do código; US$ 0,1276 no total, do auditor.
> A revisão externa do DESIGN foi dispensada pela regra: `sdd-fluxo.sh review-design` respondeu DISPENSÁVEL. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | teste: `test_f78s2_at009_skills`; a `sdd-build` dispensava os modos `ralph` e `briefs`, e o DEFINE só dispensa o `sdd-drive.sh` | nao | EXTERNAL_REVIEW_20270102-122202 | — |
| R2 | MED | APLICADA | rodada=1 | teste: `test_f78s2_at006_define`; "Entregar {o que muda para a pessoa}." passava como texto pronto | nao | EXTERNAL_REVIEW_20270102-122202 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | as chaves de `arquivos` são os números: `arquivos[numero] = cels[c_file]` em `sdd/bin/design-lint.py:245`; `test_f78s2_at006_design` acusa tarefa que falta e que sobra | nao | EXTERNAL_REVIEW_20270102-122202 | — |
| R1 | MED | APLICADA | rodada=2 | teste: `test_f78s2_at009_skills`; no `briefs`, só a primeira tarefa da leva tinha as 2 linhas | nao | EXTERNAL_REVIEW_20270102-123229 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `causa` tem valor padrão (`def fim(codigo, palavra, causa=None, seta=None)`, `sdd/bin/cartao.sh:93`); os testes dos ATs 001 e 003 rodam os dois modos com exit 0 | nao | EXTERNAL_REVIEW_20270102-123708 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=3 | `sdd/bin/cartao.sh:96` escreve o RESULTADO com `file=sys.stderr` em todo exit; `da_tarefa` no teste recusa qualquer linha a mais no stdout | nao | EXTERNAL_REVIEW_20270102-123708 | — |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 40 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 40 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 40 arquivos (limiar 8))
