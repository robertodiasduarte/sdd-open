# Ledger da revisão — UPGRADE_PROJETO_ATRASADO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 11 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | um "## " dentro de comentário HTML de várias linhas acabava a seção de decisões no --na-ficha (o comentário saía depois de ler os títulos); agora o comentário sai do texto inteiro antes; teste: tests/test_f73_upgrade_atrasado.py::DecisoesNaFicha::test_at006_titulo_em_comentario_e_cerca_maior_nao_cortam_a_secao (vermelho antes: evidence/UPGRADE_PROJETO_ATRASADO/REVISAO-R1-R2.antes.log) | nao | EXTERNAL_REVIEW_20261214-184304 |
| R2 | MED | APLICADA | rodada=1 | a cerca de código alternava em qualquer linha com 3 crases; uma cerca de 4 fechava com 3 e o "## " de dentro acabava a seção; agora fecha só com o mesmo caractere, pelo menos tantos quanto abriram, e nada mais na linha (crase ou til); teste: o mesmo (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-184304 |
