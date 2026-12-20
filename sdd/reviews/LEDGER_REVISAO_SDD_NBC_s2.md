# Ledger da revisão — SDD_NBC_s2

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Release, rodada 1: revisor `codex` (gpt-6.1-sol, pela assinatura), auditor `openrouter:deepseek/deepseek-v4-flash`
(US$ 0,0176), diversidade de vendor. O auditor concordou com os 4 achados. Os 4 foram aplicados com teste vermelho
antes (`sdd/reports/evidence/SDD_NBC_s2/RED-release-R1-R4.log`).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

Release, rodada 2 (depois dos consertos de R1–R4): mesmo revisor e auditor (US$ 0,0178). O auditor concordou com os
3 achados e trouxe 1 novo (N1). Os 4 foram aplicados com teste vermelho antes
(`sdd/reports/evidence/SDD_NBC_s2/RED-release-r2.log`).

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

Release, rodada 3 (a do teto): mesmo revisor e auditor (US$ 0,0189). O auditor concordou com os 3 achados e trouxe 2
novos. R1–R3 e N1 aplicados com teste vermelho antes (`sdd/reports/evidence/SDD_NBC_s2/RED-release-r3.log`); N2
rebatido com evidência: carregar a `kb_normativo.py` da `sdd-kb` irmã é o desenho (o RULE_MAP refeito pela sdd-kb
instalada), a fronteira vigia o conteúdo dessa pasta e, desde o R1 desta rodada, também o lugar dela; plantar código
antes da revisão pede escrita na máquina do aluno, fora do perfil de risco confirmado no Brainstorm.

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

Release, rodada 4 (além do teto, com o OK do Roberto em 20/12/2026): mesmo revisor e auditor (US$ 0,0187). O auditor
concordou com o achado e trouxe 1 novo. Os 2 aplicados com teste vermelho antes
(`sdd/reports/evidence/SDD_NBC_s2/RED-release-r4.log`; o teste da trava foi corrigido e refeito contra o código antigo,
anotado no próprio log).

revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

Fim da revisão (D4, segunda vez): o `sdd-fluxo.sh loop --rodada 4 --teto 4` saiu BLOQUEADO só porque o conserto do
R1 desta rodada mudou o código. Roberto escolheu "aceitar" (20/12/2026): sem 5ª rodada; os consertos da rodada 4
(cerca de 30 linhas: a trava do Windows e o aviso que não grava) vão à publicação cobertos por teste e sem a 2ª
opinião de outro modelo. Nenhum achado ficou aberto.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_at007_registro_sem_escrita_nao_perde_o_texto_editado` · com o registro sem escrita, a base era gravada e o texto editado pelo aluno se perdia; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at006_cadeia_de_substituicoes_vem_inteira_e_fecha_as_vigencias` · na cadeia A ← B ← C, trazer C deixava A aberta junto com C; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R3 | MED | APLICADA | rodada=1 | teste: `test_at012_linha_de_tabela_no_texto_que_saiu_nao_vale_como_decisao` · uma linha de tabela no texto arquivado escondia a novidade de outra regra; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R4 | MED | APLICADA | rodada=1 | teste: `test_at008_entrada_errada_sai_com_erro_e_nao_grava_nada` (caso `--quando com segundo 99`) · `14:05:99Z` gravava a decisão; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_at010_link_simbolico_na_skill_fora_vigia_o_conteudo_apontado` · o inventário guardava só o destino do link, e o código apontado mudava sem a fronteira ver | sim | EXTERNAL_REVIEW_20261220-142338 |
| R2 | HIGH | APLICADA | rodada=2 | teste: `test_at007_trazer_interrompido_e_retomado_pelo_mesmo_comando` · a queda no meio do par deixava a antiga sozinha na lista e recusava o mesmo trazer | sim | EXTERNAL_REVIEW_20261220-142338 |
| R3 | MED | APLICADA | rodada=2 | teste: `test_at004_execucoes_do_mes_em_fila_sem_cancelar` · o workflow não tinha `concurrency`, e o agendado e o manual juntos abriam 2 issues | sim | EXTERNAL_REVIEW_20261220-142338 |
| N1 | HIGH | APLICADA | rodada=2 | teste: `test_at007_trazer_interrompido_e_retomado_pelo_mesmo_comando` · disco cheio no meio do trazer saía como erro do Python, sem caminho de volta; agora cada arquivo grava inteiro ou nada e o mesmo comando retoma | sim | EXTERNAL_REVIEW_20261220-142338 |
| R1 | HIGH | APLICADA | rodada=3 | teste: `test_at010_link_da_pasta_irma_trocado_reprova` · a sdd-kb irmã como link: trocar o destino no meio da revisão passava, porque o estado guardava só o caminho já resolvido | sim | EXTERNAL_REVIEW_20261220-144114 |
| R2 | HIGH | APLICADA | rodada=3 | teste: `test_at007_trazer_interrompido_e_retomado_pelo_mesmo_comando` (caso `adiada_antes=True`) · um adiar anterior escondia o trazer que caiu no meio, e a antiga ficava aberta | sim | EXTERNAL_REVIEW_20261220-144114 |
| R3 | MED | APLICADA | rodada=3 | teste: `test_at007_trazer_interrompido_e_retomado_pelo_mesmo_comando` · na retomada, a coluna Antes do registro levava o SHA da semente; agora vem da linha `- antes:` do log, gravado antes da base | sim | EXTERNAL_REVIEW_20261220-144114 |
| N1 | MED | APLICADA | rodada=3 | teste: `test_at012_dois_decidir_ao_mesmo_tempo_o_segundo_espera_a_vez` · dois decidir juntos gravavam o mesmo registro; agora há trava na pasta sdd/ | sim | EXTERNAL_REVIEW_20261220-144114 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | carregar a kb_normativo.py da sdd-kb irmã é o desenho; a fronteira vigia o conteúdo (`test_at010_skill_fora_do_projeto_mexida_reprova_listando`, caso `@sdd-kb/scripts/kb_normativo.py`) e o lugar da pasta (`test_at010_link_da_pasta_irma_trocado_reprova`); plantar antes pede escrita na máquina do aluno, fora do perfil de risco | nao | EXTERNAL_REVIEW_20261220-144114 |
| R1 | HIGH | APLICADA | rodada=4 | teste: `test_at012_sem_fcntl_a_trava_usa_a_do_windows` · sem fcntl (Windows) o decidir seguia sem trava; agora usa a do msvcrt e, sem nenhuma, não grava | sim | EXTERNAL_REVIEW_20261220-153736 |
| N1 | MED | APLICADA | rodada=4 | teste: `test_at001_aviso_que_nao_grava_sai_com_erro_claro_e_sem_exit_10` · a falha ao gravar o aviso saía como erro do Python; agora sai com `AVISO NÃO GRAVADO` e exit 2 | sim | EXTERNAL_REVIEW_20261220-153736 |
