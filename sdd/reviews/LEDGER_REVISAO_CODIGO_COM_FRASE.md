# Ledger da revisão — CODIGO_COM_FRASE

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), 2º revisor `claude` (claude-opus-5-5, gatilho: o diff toca a skill sdd-seguranca), auditor `openrouter:deepseek/deepseek-v4-flash`.

sem resultado: rodada=1 EXTERNAL_REVIEW_20261213-174222 — revisão rasa (0 achados em 16 s e 28 s); o --conferir recusou, rodada repetida

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | LOW | APLICADA | rodada=2 | o MODO_WEB de build, define e design e o MODO_INICIANTE da release têm bloco de fala próprio e anunciavam a versão nova sem a regra; teste: tests/test_codigo_com_frase.py::CodigoComFrase::test_variantes_com_bloco_de_fala_proprio_tambem_tem_a_regra (vermelho antes: evidence/CODIGO_COM_FRASE/REVISAO-R2-R1.antes.log) | sim | EXTERNAL_REVIEW_20261213-174355 |
| R1@claude | LOW | APLICADA | rodada=3 | a regra curta dizia "sempre" sem a exceção das opções de pergunta (item 5 do PERGUNTA_DECISAO.md); a frase da exceção entra nas 29 cópias; teste: tests/test_codigo_com_frase.py::CodigoComFrase::test_regra_logo_depois_do_termo_em_cada_skill (vermelho antes: evidence/CODIGO_COM_FRASE/REVISAO-R3-R1.antes.log) | nao | EXTERNAL_REVIEW_20261213-174612 |

sem resultado: rodada=4 EXTERNAL_REVIEW_20261213-174907 — revisão rasa (0 achados; revisor 29 s, 2º revisor 26 s)
sem resultado: rodada=4 EXTERNAL_REVIEW_20261213-175040 — revisão rasa (0 achados; 2º revisor 29 s), repetida; o 2º revisor aprovou com conferência descrita e apontou 2 números errados no BUILD_REPORT (24 skills, 48 linhas), corrigidos
