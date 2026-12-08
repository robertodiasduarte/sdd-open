# Ledger da revisão — PLAYBOOK_ID_4_CARACTERES

Revisor 1: codex (gpt-6.1-sol). Auditor `openrouter:deepseek/deepseek-v4-flash` não rodou: exit 65, sem
`OPENROUTER_API_KEY` no ambiente desta sessão (diversidade da auditoria: nenhuma).

sem achados: rodada=D1 EXTERNAL_REVIEW_20261208-143542
sem achados: rodada=1 EXTERNAL_REVIEW_20261208-144729
sem achados: rodada=4 EXTERNAL_REVIEW_20261208-151911
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 28 arquivos (limiar 8))

Rodada 4 depois do teto de 3, por decisão do Roberto (08/12/2026, D4): uma engine só (`--um-engine`, codex revisa e
audita; diversidade nenhuma), porque o auditor da OpenRouter não tem credencial nesta sessão.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_lint_recusa_id_invalido_antes_da_primeira_secao` (5f38791; sabotagem `AT-005.sabotagem-antes-da-secao.log`) · o lint não conferia o ID de um cabeçalho antes do 1º `## ` (já era assim em 580027f) | nao | EXTERNAL_REVIEW_20261208-145622 |
| R2 | MED | APLICADA | rodada=2 | `--stats` entrou na regressão do AT-008 (5f38791; sabotagem `AT-008.sabotagem-stats.log`); só cobertura de teste | nao | EXTERNAL_REVIEW_20261208-145622 |
| R1 | MED | APLICADA | rodada=3 | teste: `test_digito_unicode_nao_e_digito` (cc8028f; sabotagem `AT-005.sabotagem-unicode.log`) · o `\d` do Python aceitava `LM-１２３` no curador; o lint recusava | nao | EXTERNAL_REVIEW_20261208-150459 |
