# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (não rodou na D1 nem nas rodadas 1 a 3: OPENROUTER_API_KEY fora do ambiente; rodou na rodada 4, com a chave de ~/.config/rdd-eval.env).

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 3 e Pattern 2: sem o docs-varredura.sh ao lado do gravador, recusa com e sem --aceito-nao-conferido; teste: tests/test_f62_anexo.py::AT006_NaoConferido::test_sem_varredura_ao_lado_recusa_com_e_sem_a_opcao | sim | EXTERNAL_REVIEW_20261213-125539 |
| R1 | MED | APLICADA | rodada=1 | nome reservado do Windows (con, prn, aux, nul, com0-9, lpt0-9) recusado com o conserto, sem traceback; teste: tests/test_f62_anexo.py::AT002_Nome::test_nome_reservado_do_windows_recusado (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE/REVISAO-R1-R2.antes.log) | nao | EXTERNAL_REVIEW_20261213-140216 |
| R2 | MED | APLICADA | rodada=1 | o anexo pedido já na padrão sai 0 mesmo com outra frente mudada no meio; teste: tests/test_f62_anexo.py::AT008_Concorrencia::test_o_mesmo_pedido_com_a_fila_mudada_por_outra_sessao_sai_0 (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261213-140216 |
| R1 | HIGH | APLICADA | rodada=2 | a investigação é varrida como vai ao commit, com o {{CODIGO}} trocado, e de novo quando o código muda no incluir; teste: tests/test_f62_anexo.py::AT005_Varredura::test_o_texto_final_com_o_codigo_trocado_e_o_conferido (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE/REVISAO-R2-1-2.antes.log) | sim | EXTERNAL_REVIEW_20261213-141100 |
| R2 | LOW | APLICADA | rodada=2 | a lista do prompt pega só as entradas blob do ls-tree; teste: tests/test_f62_anexo.py::AT007_Prompt::test_subpasta_nao_entra_na_lista (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261213-141100 |

sem achados: rodada=3 EXTERNAL_REVIEW_20261213-141817
sem achados: rodada=4 EXTERNAL_REVIEW_20261213-152628
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 8 arquivos (limiar 8))
