# Ledger da revisão — HOTFIX_REPORT_LINT_ARQUIVO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol) e auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=1 — sem superfície de risco (só muda onde o report-lint procura arquivos do repositório)

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: test_define_da_pasta_de_trabalho_vem_antes_do_arquivado · commit a372e797: DEFINE e DESIGN procurados pasta por pasta (a de trabalho primeiro), nome exato e depois o base em cada uma; o auditor concordou (AGREE); DESIGN Decision 1 e sabotagens R1 refeitas; teste do DESIGN: test_design_da_pasta_de_trabalho_vem_antes_do_arquivado | sim | EXTERNAL_REVIEW_20261219-104003 |
