# Ledger da revisão — CHAVE_SECRETA_NO_COMMIT

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Rodada D1 (Design): o revisor padrão, Codex, parou por falta de crédito na conta. A revisão saiu com
deepseek/deepseek-v4-pro no papel de revisor e qwen/qwen3.7-plus no de auditor, só nesta rodada.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261216-144119 — Codex sem crédito (exit 67)
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | sdd/features/DESIGN_CHAVE_SECRETA_NO_COMMIT.md, Decision 4: a H3 busca a forma em base64 do papel anon; medição de 16/12: 48 de 48 anon reconhecidos e 0 de 96 de outros papéis | nao | EXTERNAL_REVIEW_20261216-144157 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D2 | a forma procurada inclui as aspas do valor, então só casa com um campo cujo valor inteiro é service_role; medição de 16/12: 0 de 48 JWT anon trazem uma das 3 formas; um JWT com os dois valores fica barrado de propósito (lado seguro), e a expressão S11 já o recusaria | nao | EXTERNAL_REVIEW_20261216-144532 |
