# Ledger da revisão — CARTEIRA_DE_FRENTES

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D4 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 2 e Pattern 1: valor da hora, vezes, minutos, reais e multa iguais a zero saem 2 no conferir e no conta; caso no casos.json | nao | EXTERNAL_REVIEW_20261211-163237 |
| N1 | HIGH | APLICADA | rodada=D2 | DESIGN Pattern 1: implantacao_horas por is None, nunca or; calcular só depois do conferir, que recusa 0; caso implantação 0 no casos.json | nao | EXTERNAL_REVIEW_20261211-163445 |
| N1 | HIGH | APLICADA | rodada=D3 | DESIGN Pattern 1: texto do melhor caso do UX review e melhor_caso no JSON; casos de melhor caso no casos.json | nao | EXTERNAL_REVIEW_20261211-163742 |
| N2 | MED | APLICADA | rodada=D3 | DESIGN Decision 2: implantacao_horas informada tem de ser maior que zero, sem a frase contraditória | nao | EXTERNAL_REVIEW_20261211-163742 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D4 | DESIGN Pattern 1, linha do manter: o if c[manter_reais] vale para a expressão inteira; com manter_reais=0, manter_horas=10 e H=None o Python 3 devolve manter = 10, sem divisão | nao | EXTERNAL_REVIEW_20261211-164036 |
