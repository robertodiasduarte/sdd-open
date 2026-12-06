# Ledger da revisão — F23A1_CONTRATO_FERRAMENTA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN, rodada D1 (`EXTERNAL_REVIEW_20261206-153058`, `--paths` DEFINE + DESIGN): revisor codex (assinatura), auditor
OpenRouter US$ 0,0008. Um achado HIGH (R1), confirmado pelo auditor, mas de escopo: a revisão exigiu a implementação, que é a fase Build.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | o diff era só DEFINE e DESIGN por desenho; o lint, as skills e os testes entram na fase Build (File Manifest, linhas 1 a 19) e serão revisados nas rodadas de código | nao | EXTERNAL_REVIEW_20261206-153058 |

revisor2: dispensado rodada=D1 — sem superfície de risco
