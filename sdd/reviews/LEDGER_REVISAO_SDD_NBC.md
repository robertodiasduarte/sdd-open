# Ledger da revisão — SDD_NBC

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` sem crédito (exit 67); a rodada D1 usou `openrouter:deepseek/deepseek-v4-flash` como revisor e auditor (`--um-engine`, diversidade: nenhuma), com desempate `claude`.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | DESIGN Decision 4: a fase final, padrão do conferir, exige aplicar, recusar ou adiar, quem, quando em UTC e motivo na recusa, como o AT-011; a fase revisor só vale antes da decisão; auditor e desempate refutaram; o AT-011 agora diz "na fase final" | nao | EXTERNAL_REVIEW_20261218-101007 |
| R2 | LOW | REBATIDA_EVIDENCIA | rodada=D1 | o DEFINE já existe na branch (commit 6b45afb); o diff da revisão é contra o main, onde ele ainda não existe | nao | EXTERNAL_REVIEW_20261218-101007 |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 5: o snapshot imprime o selo do estado, quem conduz o guarda na conversa e o devolve no comparar; estado com outro selo sai 1 e a revisão é descartada; sabotagem nova do AT-013; teste: tests/test_f79_nbc_review.py::AT013_Fronteira::test_estado_reescrito_pelo_revisor_reprova | sim | EXTERNAL_REVIEW_20261218-101007 |
| R1 | MED | APLICADA | rodada=D2 | DESIGN Decision 6: a busca do alarme ignora caixa; só a exceção do órgão Receita olha a caixa do trecho original | nao | EXTERNAL_REVIEW_20261218-101701 |
| R2 | MED | APLICADA | rodada=D2 | DESIGN Decision 2: o alcance da NBC TG 1000 (entidade sem obrigação de prestar contas ao público) escrito no modelo de 3 portes | nao | EXTERNAL_REVIEW_20261218-101701 |
| R3 | LOW | APLICADA | rodada=D2 | DESIGN Decision 1: regra nova é caminho ausente no aluno; mudada, texto diferente; só imprime | nao | EXTERNAL_REVIEW_20261218-101701 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | DEFINE_SDD_NBC.md:81 já cita nbc_review.py fronteira; o governanca-fronteira.sh aparece só como o contrato copiado | nao | EXTERNAL_REVIEW_20261218-101701 |
| N2 | MED | APLICADA | rodada=D2 | DESIGN Decision 2: curinga é prefixo e a primeira linha da tabela vence | nao | EXTERNAL_REVIEW_20261218-101701 |
| N3 | MED | APLICADA | rodada=D2 | DESIGN Decision 3: requisito que falta só nas bases tocadas por algum AT; o conferir exige regra do funil dessas bases | nao | EXTERNAL_REVIEW_20261218-101701 |
