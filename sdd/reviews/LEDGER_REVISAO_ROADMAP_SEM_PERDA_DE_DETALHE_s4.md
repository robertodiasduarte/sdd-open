# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s4

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=D1 | DESIGN Pattern 3 e Decision 6: o título de seção aceita até 3 espaços antes do #, e o nível conta os # depois deles; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_titulo_com_espacos_antes_do_cerquilha | nao | EXTERNAL_REVIEW_20261221-171740 |
| R1 | HIGH | APLICADA | rodada=1 | o git falhar ao ler a pasta de --para não prova que ela está fora: um .git numa pasta acima também recusa; teste: tests/test_f62_apontamento.py::AT008_RecusasDoResumo::test_dentro_de_repositorio_que_o_git_nao_le_tambem_recusa (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R1-R1-R2-R3.antes.log) | sim | EXTERNAL_REVIEW_20261221-173025 |
| R2 | MED | APLICADA | rodada=1 | a cerca fecha só com o mesmo caractere, de comprimento igual ou maior e sem texto; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_cerca_aninhada_nao_fecha_com_outro_marcador (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173025 |
| R3 | LOW | APLICADA | rodada=1 | o aviso de item de fora olha o que o resumo leva, pelos itens e pelas seções; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_item_que_entrou_pela_secao_nao_e_dado_como_de_fora (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173025 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | sdd/bin/roadmap-gravar.sh:622 recusa (2) o nome reservado do Windows, sem prefixar; o teste tests/test_f62_apontamento.py::AT001_Extra::test_nome_reservado_e_nome_vazio_recusados está verde (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-001.log) | nao | EXTERNAL_REVIEW_20261221-173025 |
