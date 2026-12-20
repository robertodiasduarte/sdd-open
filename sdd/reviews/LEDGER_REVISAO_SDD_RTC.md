# Ledger da revisão — SDD_RTC

Revisão do DESIGN da s1 (bases RTC): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash; diversidade de fornecedor. Rodada D1 sobre o DESIGN, sem achados; rodada 1 sobre o código da release.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `AT005Rastros.test_fixtures_reprovam` (fixture `/home/Fulano`); a parte de Windows já casava e ganhou fixture — caminho `/home/` com maiúscula passava na conferência e iria no pacote | sim | EXTERNAL_REVIEW_20261220-095534 |
| R2 | HIGH | APLICADA | rodada=1 | `sdd/kb/rtc-documentos-fiscais/alcance.json`: EVT e SPLIT em `todos` (nenhum título limita o documento; critério conservador da Decisão 2) — sem teste que falhe no código antigo | nao | EXTERNAL_REVIEW_20261220-095534 |
| R3 | MED | APLICADA | rodada=1 | teste: `AT008MotivoDaRestricao.test_motivo_sem_trecho_do_titulo`; 3 motivos reescritos com o trecho do título — a tabela só vale no funil da fatia 2 | nao | EXTERNAL_REVIEW_20261220-095534 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `git show origin/main:.agents/skills/sdd-nbc-review/scripts/nbc_review.py` tem o verbo `funil`; `AT007FunilNbc` verde na main | nao | EXTERNAL_REVIEW_20261220-095534 |

sem achados: rodada=D1 EXTERNAL_REVIEW_20261220-070723
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
