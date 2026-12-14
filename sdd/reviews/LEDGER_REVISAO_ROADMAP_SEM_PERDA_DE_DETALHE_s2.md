# Ledger da revisão — ROADMAP_SEM_PERDA_DE_DETALHE_s2

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (com a chave de ~/.config/rdd-eval.env), desempate `claude` (claude-opus-5-5).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=6 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
revisor2: dispensado rodada=7 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | o desempate refutou (a proposta gravada pelo verbo já passa pela recusa da dispensa), mas uma proposta editada à mão traria a dispensa para a linha decidida: o --confirma recusa texto com "docs-varredura:"; teste: tests/test_f62_decisao.py::AT005_Varredura::test_a_proposta_editada_a_mao_com_a_dispensa_nao_e_confirmada (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R1-R2-R3.antes.log) | sim | EXTERNAL_REVIEW_20261213-215444 |
| R2 | MED | APLICADA | rodada=1 | --data "" virava a data de hoje (o auditor discordou sem razão: "" é falso e caía no padrão); agora é data fora do molde, 64, também em encerrar e descartar; teste: tests/test_f62_decisao.py::AT004_Recusas::test_recusa_sem_commit (vermelho antes: mesmo log) | nao | EXTERNAL_REVIEW_20261213-215444 |
| R3 | MED | APLICADA | rodada=1 | o skipUnless do gitleaks saiu da classe e ficou só nos 2 testes que precisam dele; o caminho sem gitleaks roda sempre; teste: tests/test_f62_decisao.py::AT005_Varredura::test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias | nao | EXTERNAL_REVIEW_20261213-215444 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | o auditor leu sem_codigo como função de bash; é Python, no nível do módulo do heredoc (sdd/bin/roadmap-gravar.sh, def sem_codigo logo depois de montar_decisao), e o reenvio que a usa passa: tests/test_f62_decisao.py::AT008_Concorrencia::test_o_mesmo_pedido_ja_na_padrao_sai_0 | nao | EXTERNAL_REVIEW_20261213-215444 |
| R1 | MED | APLICADA | rodada=2 | o auditor discordou lendo `quem.strip() or None`, mas o estado ficava "proposta por" (ou "decidida por") com o nome em branco, sem erro no --checar e fora do Prompt de início; agora o molde pede um nome que começa por caractere visível; teste: tests/test_f62_decisao.py::AT007_Leitor::test_checar (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R2-R1.antes.log) | sim | EXTERNAL_REVIEW_20261213-220218 |
| R1 | LOW | APLICADA | rodada=3 | o 1º caractere do nome aceitava o próprio "·" (`decidida por · · a` passava no --checar); agora é `[^·\s]`; teste: tests/test_f62_decisao.py::AT007_Leitor::test_checar (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R3-R1.antes.log) | nao | EXTERNAL_REVIEW_20261213-220614 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | o auditor leu o SUBST como solto; ele é ancorado no fim (`^(.*\S) · substitui DEC-([1-9][0-9]*)$`, sdd/bin/decisoes.py:18): "a decisão · substitui DEC-1 · e segue" fica como texto, substitui=None, sem erro; prova: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R4-N1.log | nao | EXTERNAL_REVIEW_20261213-220925 |
| R1 | HIGH | APLICADA | rodada=6 | no reenvio depois de um push recusado, uma linha igual já substituída contava como "o 1º envio" e a decisão pedida não era gravada; agora só conta a linha que ainda vale, como na 1ª tentativa; teste: tests/test_f62_decisao.py::AT008_Concorrencia::test_a_igual_ja_substituida_nao_conta_como_enviada (vermelho antes: evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R6-R1.antes.log) | sim | EXTERNAL_REVIEW_20261214-001103 |

sem achados: rodada=5 EXTERNAL_REVIEW_20261213-230605
sem achados: rodada=7 EXTERNAL_REVIEW_20261214-001540
