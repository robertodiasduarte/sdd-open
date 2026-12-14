# Ledger da revisão — UPGRADE_PROJETO_ATRASADO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 11 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | um "## " dentro de comentário HTML de várias linhas acabava a seção de decisões no --na-ficha (o comentário saía depois de ler os títulos); agora o comentário sai do texto inteiro antes; teste: tests/test_f73_upgrade_atrasado.py::DecisoesNaFicha::test_at006_titulo_em_comentario_e_cerca_maior_nao_cortam_a_secao (vermelho antes: evidence/UPGRADE_PROJETO_ATRASADO/REVISAO-R1-R2.antes.log) | nao | EXTERNAL_REVIEW_20261214-184304 |
| R2 | MED | APLICADA | rodada=1 | a cerca de código alternava em qualquer linha com 3 crases; uma cerca de 4 fechava com 3 e o "## " de dentro acabava a seção; agora fecha só com o mesmo caractere, pelo menos tantos quanto abriram, e nada mais na linha (crase ou til); teste: o mesmo (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-184304 |
| R1 | MED | REBATIDA_EVIDENCIA | rodada=2 | o pacote_em_dia trata o exit 30 sem imprimir nada, venha a desligada da variável ou do config (bin/sdd-open.sh, função pacote_em_dia); a única linha que difere no init é a do doctor que o init já rodava no fim, anterior à F73 (avaliador, ciclo 2, O2: evidence/UPGRADE_PROJETO_ATRASADO/AVAL-c2-check-updates-config.log, exit e foto iguais); o auditor discordou com a mesma prova | nao | EXTERNAL_REVIEW_20261214-185403 |
| N1 | MED | APLICADA | rodada=2 | o comentário HTML saía do texto inteiro, também de dentro de um bloco de código, mudando o item; agora sai só fora de cerca, linha a linha; teste: tests/test_f73_upgrade_atrasado.py::DecisoesNaFicha::test_at006_comentario_dentro_da_cerca_fica_no_item (vermelho antes: evidence/UPGRADE_PROJETO_ATRASADO/REVISAO-R2-N1.antes.log) | nao | EXTERNAL_REVIEW_20261214-185403 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o raiz_de_clone (bin/lib/versao.sh:21) não olha remote.origin.url: pergunta ao git se a pasta é a raiz de um work tree (git rev-parse --is-inside-work-tree --show-cdup), e o clone do teste é um git init; o teste passa e confere os comandos do clone: evidence/UPGRADE_PROJETO_ATRASADO/AT-004.log (exit 0) e AVAL-c2-pacote-atrasado.log | nao | EXTERNAL_REVIEW_20261214-190150 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=3 | o versao-nova.sh só desliga pela variável quando ela vale 0 (sdd/bin/versao-nova.sh:48); com 1, lê o open.check_updates do config (linhas 52-57) e sai 30; o teste passa: evidence/UPGRADE_PROJETO_ATRASADO/AT-005.log (exit 0) e AVAL-c2-check-updates-config.log | nao | EXTERNAL_REVIEW_20261214-190150 |
