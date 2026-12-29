# Ledger da revisão — KB_DEGRAU_DECISAO_JUDICIAL_s4

Revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`. As duas sementes ficam fora do
material: são geradas das bases, e o AT-011 confere que são iguais a elas.

Rodada 1 sobre o código. O auditor concordou com os dois achados e trouxe dois. Custo: US$ 0,2534.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | reproduzido no Python 3.9.6: 3 erros `TypeError` (AT-008 e AT-009) · a gravação passou a usar `open(..., newline)`; os 29 testes passam no 3.9.6 e no atual | nao | EXTERNAL_REVIEW_20261229-095822 | — |
| R2 | MED | APLICADA | rodada=1 | teste: `test_f93s4_at013_fonte_sem_prova_e_acusada`, com o caso de outra fatia · o registro de captura publicado é conferido sempre, mesmo depois de outra mudança na base | nao | EXTERNAL_REVIEW_20261229-095822 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | os dois JSON estão no commit 6c29ae57, fora do material desta rodada; AT-006 e AT-014 passam | nao | EXTERNAL_REVIEW_20261229-095822 | — |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `ATO-CONJ-12-2026` está na linha 14 do `fontes/CATALOGO.md` da base, sem mudança nesta fatia; `validate_kb.py` sai 0 | nao | EXTERNAL_REVIEW_20261229-095822 | — |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 62 arquivos (limiar 8))

Rodada 2 sobre o conserto da rodada 1, com os mesmos modelos e desempate do `claude`. O auditor discordou do achado. Custo: US$ 1,4321.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | as duas sementes foram geradas e estão nos commits 9d345de6 e 968cc46f, fora do material desta rodada; `semente . --conferir` diz SEMENTE IGUAL À BASE MÃE nas duas, e o AT-011 passa | nao | EXTERNAL_REVIEW_20261229-100259 | — |
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 65 arquivos (limiar 8))
