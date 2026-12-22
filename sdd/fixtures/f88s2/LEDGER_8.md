# Ledger da revisão — fixture da F88 s2, com a coluna `classe`

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decision 2 | nao | EXTERNAL_REVIEW_20261201-000001 | premissa-sem-prova |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/x.md:3` já cobre | nao | EXTERNAL_REVIEW_20261201-000001 | at-sem-cobertura |
| N1 | LOW | REBATIDA_ESCOPO | rodada=D1 | fora da fatia | nao | EXTERNAL_REVIEW_20261201-000001 | — |
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_soma` · conserto | sim | EXTERNAL_REVIEW_20261201-000002 | — |
