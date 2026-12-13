# Ledger da revisão — SEGURANCA_PLATAFORMA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), 2º revisor claude (claude-opus-5-5), auditor openrouter deepseek-v4-flash.
Rodada D1, do DESIGN (US$ 0,5815): o revisor aprovou sem achados; o 2º revisor achou 2 médios e 2 leves, o auditor concordou com os 4 e trouxe 2 médios novos; os 6 aplicados no DESIGN.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | Decision 4 do DESIGN: `refazer_ate` obrigatório; campo ausente vira "relatório ilegível" | nao | EXTERNAL_REVIEW_20261213-125941 |
| R2@claude | MED | APLICADA | rodada=D1 | Decision 2 e Pattern 1: o skip diz quantas provas foram puladas | nao | EXTERNAL_REVIEW_20261213-125941 |
| R3@claude | LOW | APLICADA | rodada=D1 | Decision 7: o aviso do checar usa o texto do AT-009 | nao | EXTERNAL_REVIEW_20261213-125941 |
| R4@claude | LOW | APLICADA | rodada=D1 | Pattern 1: `TimeoutExpired` tratado, prazo de 120 s, duração registrada no BUILD_REPORT | nao | EXTERNAL_REVIEW_20261213-125941 |
| N1 | MED | APLICADA | rodada=D1 | Decision 4: sinal da Cloudflare por glob `wrangler.*` | nao | EXTERNAL_REVIEW_20261213-125941 |
| N2 | MED | APLICADA | rodada=D1 | Decision 4 e Error Handling: JSON inválido, não UTF-8 e erro de leitura viram "relatório ilegível" | nao | EXTERNAL_REVIEW_20261213-125941 |
