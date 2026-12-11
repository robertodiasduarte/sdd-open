# Ledger da revisão — CARTEIRA_DE_FRENTES

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 2 e Pattern 1: valor da hora, vezes, minutos, reais e multa iguais a zero saem 2 no conferir e no conta; caso no casos.json | nao | EXTERNAL_REVIEW_20261211-163237 |
| N1 | HIGH | APLICADA | rodada=D2 | DESIGN Pattern 1: implantacao_horas por is None, nunca or; calcular só depois do conferir, que recusa 0; caso implantação 0 no casos.json | nao | EXTERNAL_REVIEW_20261211-163445 |
