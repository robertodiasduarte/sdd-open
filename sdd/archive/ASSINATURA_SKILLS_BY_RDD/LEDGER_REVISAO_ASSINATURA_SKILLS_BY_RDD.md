# Ledger da revisão — ASSINATURA_SKILLS_BY_RDD

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Código revisado: `skills-by-rdd`, branch `f54-assinatura`, `f543380` contra `b774eeb`.
Engines da rodada válida: revisor codex (gpt-6.1-sol), auditor claude (claude-opus-5-5), US$ 0,2224.
O auditor configurado (openrouter deepseek-v4-flash) falhou por falta da chave no ambiente; trocado à mão pelo claude.
Antes dela, uma execução (EXTERNAL_REVIEW_20261209-142053) caiu com a suspensão do Mac e foi encerrada.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|

sem resultado: rodada=1 EXTERNAL_REVIEW_20261209-142053 — o Mac dormiu e a conexão do revisor caiu
sem resultado: rodada=2 EXTERNAL_REVIEW_20261209-144745 — auditor sem credencial (OPENROUTER_API_KEY fora do ambiente)
sem achados: rodada=3 EXTERNAL_REVIEW_20261209-144841
revisor2: dispensado rodada=3 — sem superfície de risco
