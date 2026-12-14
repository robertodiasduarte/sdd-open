# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s3

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 19 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | a versão antiga trocada na resolução de um merge não aparecia no git log --raw (sem -m, e a simplificação do histórico podava o lado da padrão); agora o historico_de usa --full-history -m; teste: tests/test_f62_fatia.py::AT008_Versao::test_versao_antiga_trocada_num_merge_tambem_recusa (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R1-R1-R2-R3.antes.log) | sim | EXTERNAL_REVIEW_20261214-053147 |
| R2 | MED | APLICADA | rodada=1 | o sufixo de descarte era o último "· descartada <data>:" da linha; agora é o primeiro (a entrega não pode ter "· descartada", o motivo pode), e o motivo fica inteiro; teste: tests/test_f62_fatia.py::AT002_EditarDescartar::test_motivo_com_outro_descarte_no_meio_le_inteiro (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-053147 |
| R3 | MED | APLICADA | rodada=1 | no reenvio do editar e do descartar, "o 1º envio entrou" comparava o arquivo inteiro; agora confere a linha s<m> montada e a posição pedida, e outra linha nova não importa; teste: tests/test_f62_fatia.py::AT007_Reenvio::test_o_mesmo_pedido_ja_na_padrao_com_outra_linha_nova_sai_0 (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261214-053147 |
