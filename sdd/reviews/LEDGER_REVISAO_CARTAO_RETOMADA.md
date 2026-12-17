# Ledger da revisão — CARTAO_RETOMADA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: o revisor configurado, `codex`, parou por cota antes da rodada 1 (EXTERNAL_REVIEW_20261217-130744, exit 67); no lugar dele, revisor `openrouter:deepseek/deepseek-v4-pro`, auditor `openrouter:qwen/qwen3.7-plus`.

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | a linha "Frente: Blog novo (F2)" é conferida no clone completo (`self.cartao()` roda em `self.a`, que fez fetch da fila), não no clone parcial; o parcial só confere índice, objetos e foto; prova: `sdd/reports/evidence/CARTAO_RETOMADA/AT-008.log` verde e `AT-008.sabotagem.log` vermelho sem as proteções | nao | EXTERNAL_REVIEW_20261217-130804 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o mesmo engano do R1 da rodada 1, agora do auditor: a frente é conferida no clone completo (`self.a`, com a fila já buscada), não no parcial; prova: `sdd/reports/evidence/CARTAO_RETOMADA/AT-008.log` verde | nao | EXTERNAL_REVIEW_20261217-132000 |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=3 | nem o DEFINE nem o DESIGN excluem um objetivo escrito em lista; o cartão mostra o que está registrado em vez de dizer "não registrado"; prova: `sdd/features/DEFINE_CARTAO_RETOMADA.md` e `sdd/reports/evidence/CARTAO_RETOMADA/AT-001.log` verde | nao | EXTERNAL_REVIEW_20261217-133305 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | a expressão que lê as fatias casa: o AT-001 confere a linha da fatia com o nome; prova: `sdd/reports/evidence/CARTAO_RETOMADA/AT-001.log` verde | nao | EXTERNAL_REVIEW_20261217-133305 |
