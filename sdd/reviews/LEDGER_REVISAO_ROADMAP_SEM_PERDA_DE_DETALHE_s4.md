# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s4

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)
revisor2: dispensado rodada=2 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)
revisor2: dispensado rodada=3 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)
revisor2: dispensado rodada=4 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)
revisor2: dispensado rodada=5 — sem superfície de risco (o mesmo perfil da s1 a s3: scripts de linha de comando, sem banco nem rede)

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | APLICADA | rodada=D1 | DESIGN Pattern 3 e Decision 6: o título de seção aceita até 3 espaços antes do #, e o nível conta os # depois deles; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_titulo_com_espacos_antes_do_cerquilha | nao | EXTERNAL_REVIEW_20261221-171740 |
| R1 | HIGH | APLICADA | rodada=1 | o git falhar ao ler a pasta de --para não prova que ela está fora: um .git numa pasta acima também recusa; teste: tests/test_f62_apontamento.py::AT008_RecusasDoResumo::test_dentro_de_repositorio_que_o_git_nao_le_tambem_recusa (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R1-R1-R2-R3.antes.log) | sim | EXTERNAL_REVIEW_20261221-173025 |
| R2 | MED | APLICADA | rodada=1 | a cerca fecha só com o mesmo caractere, de comprimento igual ou maior e sem texto; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_cerca_aninhada_nao_fecha_com_outro_marcador (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173025 |
| R3 | LOW | APLICADA | rodada=1 | o aviso de item de fora olha o que o resumo leva, pelos itens e pelas seções; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_item_que_entrou_pela_secao_nao_e_dado_como_de_fora (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173025 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | sdd/bin/roadmap-gravar.sh:622 recusa (2) o nome reservado do Windows, sem prefixar; o teste tests/test_f62_apontamento.py::AT001_Extra::test_nome_reservado_e_nome_vazio_recusados está verde (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-001.log) | nao | EXTERNAL_REVIEW_20261221-173025 |
| R1 | MED | APLICADA | rodada=2 | seções escolhidas viram intervalos unidos, o item já dentro de uma seção não se repete, e os pedaços saem na ordem do documento; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_item_e_secao_que_se_cruzam_saem_uma_vez_na_ordem_do_documento (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R2-R1-R2-R3.antes.log) | nao | EXTERNAL_REVIEW_20261221-173628 |
| R2 | MED | APLICADA | rodada=2 | a frase acima de 300 caracteres no arquivo é linha fora do molde (leitor 2, gravador recusa); teste: tests/test_f62_apontamento.py::AT005_Leitor::test_frase_acima_do_teto_no_arquivo_e_fora_do_molde (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173628 |
| R3 | MED | APLICADA | rodada=2 | a data do cabeçalho ignora a cerca aberta com outro marcador, como o resumo; teste: tests/test_f62_apontamento.py::AT005_Leitor::test_data_de_exemplo_dentro_de_cerca_nao_conta (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-173628 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | sdd/bin/investigacao-resumo.sh:290: na expressão condicional do Python a condição é avaliada antes do ramo, e m_frente.group(1) só roda com m_frente; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_sem_cabecalho_e_fora_de_sdd_investigacoes verde (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-007.log) | nao | EXTERNAL_REVIEW_20261221-173628 |
| R1 | MED | APLICADA | rodada=3 | a data e a versão do cabeçalho do resumo ignoram o que está dentro de cerca; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_data_e_commit_de_exemplo_em_cerca_nao_contam (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R3-R1-R2.antes.log) | nao | EXTERNAL_REVIEW_20261221-174338 |
| R2 | MED | APLICADA | rodada=3 | o destino num repositório bare também recusa (rev-parse --git-dir, e HEAD, objects e refs numa pasta acima); teste: tests/test_f62_apontamento.py::AT008_RecusasDoResumo::test_dentro_de_repositorio_bare_recusa (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-174338 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | sdd/bin/roadmap-gravar.sh:1514: o reenvio comum para com 20 quando a investigação (principal ou extra) mudou no meio; teste: tests/test_f62_apontamento.py::AT006_Reenvio::test_a_mesma_extra_com_outro_texto_no_meio_sai_20 verde (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/AT-006.log) | nao | EXTERNAL_REVIEW_20261221-174338 |
| R1 | HIGH | APLICADA | rodada=4 | o título de nível 1 também fecha a seção escolhida (o apêndice depois dele não entra); teste: tests/test_f62_apontamento.py::AT007_Resumo::test_titulo_de_nivel_1_fecha_a_secao (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s4/REVISAO-R4-R1-R2.antes.log) | sim | EXTERNAL_REVIEW_20261221-174755 |
| R2 | LOW | APLICADA | rodada=4 | o nome do repositório conta como palavra inteira, de qualquer tamanho; teste: tests/test_f62_apontamento.py::AT007_Resumo::test_nome_curto_do_repositorio_tambem_avisa (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261221-174755 |
