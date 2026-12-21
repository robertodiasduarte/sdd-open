# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s4

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=D1 | DESIGN Pattern 3 e Decision 6: o título de seção aceita até 3 espaços antes do #, e o nível conta os # depois deles; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_titulo_com_espacos_antes_do_cerquilha | nao | EXTERNAL_REVIEW_20261221-171740 |
