# Ledger da revisão — HOTFIX_REPORT_LINT_ARQUIVO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol) e auditor `openrouter:deepseek/deepseek-v4-flash`. Na rodada 2 o revisor saiu raso (27 s, 0 achados) e o 2º revisor `claude` entrou; essa rodada rodou sem `--feature` (sem DEFINE e DESIGN no contexto), e a rodada 3 repete com eles.

revisor2: dispensado rodada=1 — sem superfície de risco (só muda onde o report-lint procura arquivos do repositório)
revisor2: dispensado rodada=3 — sem superfície de risco (o 2º revisor já revisou a precedência na rodada 2; a rodada 3, com DEFINE e DESIGN, não teve achado)

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: test_define_da_pasta_de_trabalho_vem_antes_do_arquivado · commit a372e797: DEFINE e DESIGN procurados pasta por pasta (a de trabalho primeiro), nome exato e depois o base em cada uma; o auditor concordou (AGREE); DESIGN Decision 1 e sabotagens R1 refeitas; teste do DESIGN: test_design_da_pasta_de_trabalho_vem_antes_do_arquivado | sim | EXTERNAL_REVIEW_20261219-104003 |
| R1@claude | MED | APLICADA | rodada=2 | teste: test_define_exato_arquivado_vem_antes_da_fatia_irma · DEFINE: por pasta, nome exato e depois o base; o glob aberto DEFINE_{base}*.md só sem nenhum dos dois em pasta nenhuma; o auditor concordou (AGREE); DESIGN Decision 1 (v1.2) e sabotagem nova | sim | EXTERNAL_REVIEW_20261219-120027 |
