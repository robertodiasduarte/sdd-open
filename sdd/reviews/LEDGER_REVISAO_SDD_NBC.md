# Ledger da revisão — SDD_NBC

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` sem crédito (exit 67); a rodada D1 usou `openrouter:deepseek/deepseek-v4-flash` como revisor e auditor (`--um-engine`, diversidade: nenhuma), com desempate `claude`.

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | DESIGN Decision 4: a fase final, padrão do conferir, exige aplicar, recusar ou adiar, quem, quando em UTC e motivo na recusa, como o AT-011; a fase revisor só vale antes da decisão; auditor e desempate refutaram; o AT-011 agora diz "na fase final" | nao | EXTERNAL_REVIEW_20261218-101007 |
| R2 | LOW | REBATIDA_EVIDENCIA | rodada=D1 | o DEFINE já existe na branch (commit 6b45afb); o diff da revisão é contra o main, onde ele ainda não existe | nao | EXTERNAL_REVIEW_20261218-101007 |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 5: o snapshot imprime o selo do estado, quem conduz o guarda na conversa e o devolve no comparar; estado com outro selo sai 1 e a revisão é descartada; sabotagem nova do AT-013; teste: tests/test_f79_nbc_review.py::AT013_Fronteira::test_estado_reescrito_pelo_revisor_reprova | sim | EXTERNAL_REVIEW_20261218-101007 |
