# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (não rodou na D1: credencial fora do ambiente).

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 3 e Pattern 2: sem o docs-varredura.sh ao lado do gravador, recusa com e sem --aceito-nao-conferido; teste: tests/test_f62_anexo.py::AT006_NaoConferido::test_sem_varredura_ao_lado_recusa_com_e_sem_a_opcao | sim | EXTERNAL_REVIEW_20261213-125539 |
