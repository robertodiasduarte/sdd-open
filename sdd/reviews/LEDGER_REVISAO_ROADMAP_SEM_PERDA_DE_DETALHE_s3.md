# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s3

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))
revisor2: dispensado rodada=6 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | a versão antiga trocada na resolução de um merge não aparecia no git log --raw (sem -m, e a simplificação do histórico podava o lado da padrão); agora o historico_de usa --full-history -m; teste: tests/test_f62_fatia.py::AT008_Versao::test_versao_antiga_trocada_num_merge_tambem_recusa (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R1-R1-R2-R3.antes.log) | sim | EXTERNAL_REVIEW_20261214-053147 |
| R2 | MED | APLICADA | rodada=1 | o sufixo de descarte era o último "· descartada <data>:" da linha; agora é o primeiro (a entrega não pode ter "· descartada", o motivo pode), e o motivo fica inteiro; teste: tests/test_f62_fatia.py::AT002_EditarDescartar::test_motivo_com_outro_descarte_no_meio_le_inteiro (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-053147 |
| R3 | MED | APLICADA | rodada=1 | no reenvio do editar e do descartar, "o 1º envio entrou" comparava o arquivo inteiro; agora confere a linha s<m> montada e a posição pedida, e outra linha nova não importa; teste: tests/test_f62_fatia.py::AT007_Reenvio::test_o_mesmo_pedido_ja_na_padrao_com_outra_linha_nova_sai_0 (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-053147 |
| R1 | MED | APLICADA | rodada=2 | o ficha --prompt mostrava só as linhas do arquivo; a sessão nova não via as publicadas que só têm ledger (a s1 e a s2 da F62); agora o bloco começa por elas, como o roadmap.sh fatias; teste: tests/test_f62_fatia.py::AT006_EstadoProximoPrompt::test_ficha_prompt_traz_as_publicadas_so_do_ledger (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R2-R1.antes.log) | nao | EXTERNAL_REVIEW_20261214-053917 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | com --full-history -m, o merge que tira ou troca o arquivo é comparado com cada pai, e o blob que sai aparece como antigo (campo 3 do --raw); o blob que fica no merge é o atual (igual, nada a conferir) ou sai depois, numa troca que o registra; prova: tests/test_f62_fatia.py::AT008_Versao::test_versao_antiga_trocada_num_merge_tambem_recusa | nao | EXTERNAL_REVIEW_20261214-053917 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=2 | não existe FEAT_DISP no sdd/bin/roadmap.sh (grep: 0); cada comando roda num processo e sai antes de outro usar a derivação, e o lint reprova uma feature em duas frentes; o estado, o quadro e o proximo continuam derivando todas: tests/test_f62_fatia.py::AT009_ContinuaIgual | nao | EXTERNAL_REVIEW_20261214-053917 |
| R1 | HIGH | APLICADA | rodada=3 | o auditor discordou da gravidade (o gravador grava LF), mas um arquivo editado à mão com CRLF e LF misturados tinha os fins de linha uniformizados no editar e no incluir; agora cada linha guarda o próprio fim de linha e a nova leva o que o arquivo mais usa; teste: tests/test_f62_fatia.py::AT002_EditarDescartar::test_fim_de_linha_misturado_fica_byte_a_byte (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R3-R1.antes.log) | nao | EXTERNAL_REVIEW_20261214-054432 |
| R1 | MED | APLICADA | rodada=4 | a última linha sem quebra de linha ganhava uma quando outra linha era editada; agora só a linha que deixa de ser a última ganha o fim de linha, e a linha incluída já nasce com ele; teste: tests/test_f62_fatia.py::AT002_EditarDescartar::test_ultima_linha_sem_quebra_fica_sem_quebra (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R4-R1-R2.antes.log) | nao | EXTERNAL_REVIEW_20261214-055132 |
| R2 | MED | APLICADA | rodada=4 | o Prompt de início não trazia o ⚠️ da dependência que não existe, que o roadmap.sh fatias mostra; agora passa os códigos do arquivo e das publicadas; teste: tests/test_f62_fatia.py::AT006_EstadoProximoPrompt::test_ficha_prompt_avisa_a_dependencia_que_nao_existe (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-055132 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | o _ciclo anda a partir de cada fatia e marca toda fatia cujo caminho volta a ela, então as duas pontas do ciclo saem com erro; prova: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R4-N1.log (s1 e s2 acusadas, exit 2) e tests/test_f62_fatia.py::AT005_Leitor::test_checar | nao | EXTERNAL_REVIEW_20261214-055132 |
| R1 | LOW | APLICADA | rodada=6 | com todas as fatias descartadas e nenhuma publicada, o ficha --prompt não imprimia o bloco; agora imprime o título e uma linha dizendo que não há fatia em aberto; teste: tests/test_f62_fatia.py::AT006_EstadoProximoPrompt::test_ficha_prompt_so_com_descartadas_mantem_o_bloco (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R6-R1-RAIO.antes.log) | nao | EXTERNAL_REVIEW_20261214-074106 |

sem achados: rodada=5 EXTERNAL_REVIEW_20261214-055722
