# Ledger da revisão — CHAVE_SEM_ECO_E_TESTES_DE_DATA

Rodada D1 (DESIGN): o revisor configurado, Codex, parou por cota; a 1ª tentativa com `openrouter:z-ai/glm-5.3` voltou sem
texto aproveitável. A 3ª valeu: revisor `openrouter:z-ai/glm-5.3`, auditor `openrouter:deepseek/deepseek-v4-flash`,
desempate `claude`.

Rodada 1 (código): revisor `openrouter:z-ai/glm-5.3` sem achados, 2º revisor `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash`. Nenhum achado grave.
Rodada 2 (código final): as mesmas engines; o revisor sem achados, o 2º com 2 leves, o auditor com 1 novo, rebatido por
medição.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261217-085023 — Codex sem cota (exit 67)
sem resultado: rodada=D1 EXTERNAL_REVIEW_20261217-085135 — GLM sem resposta aproveitável (exit 67)

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | o diff pedido era só o DEFINE e o DESIGN, antes do build; o auditor também rebateu | nao | EXTERNAL_REVIEW_20261217-085406 |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=1 | `evidence/CHAVE_SEM_ECO_E_TESTES_DE_DATA/VIRADA-82.log`: os 82 testes dos dois módulos passam com o dia virando, não só os que citam a data; e o AT-008 barra a volta da data na carga | nao | EXTERNAL_REVIEW_20261217-090046 |
| R2@claude | LOW | APLICADA | rodada=1 | teste: `test_o_sinal_espera_o_pid_do_script`; o PID é gravado inteiro e o ajudante espera por ele; só afeta teste, sem dano | nao | EXTERNAL_REVIEW_20261217-090046 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `tests/fixtures/relogio/virada.py:18` importa os módulos antes de a linha 22 virar o dia; medido: a mesma simulação reprova 12 testes no código antigo (`AT-007.antes.log`) e 10 com o conserto sabotado (`AT-007.sabotagem.log`) | nao | EXTERNAL_REVIEW_20261217-091405 |
| R1@claude | LOW | REBATIDA_ESCOPO | rodada=2 | a varredura do AT-008 não vê `from time import strftime` usado na carga; nenhum módulo de `tests/` importa assim hoje; fica anotado em "Falta" no relatório | nao | EXTERNAL_REVIEW_20261217-091405 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=2 | `git diff origin/main -- tests` tem 0 linhas `assertNotIn` removidas | nao | EXTERNAL_REVIEW_20261217-091405 |

revisor2: dispensado rodada=D1 — sem superfície de risco
