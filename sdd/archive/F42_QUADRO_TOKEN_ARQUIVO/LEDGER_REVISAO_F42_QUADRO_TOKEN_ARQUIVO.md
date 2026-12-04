# Ledger da revisão — F42_QUADRO_TOKEN_ARQUIVO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2 rodada=6: claude (claude-opus-5-5), US$ 0,3435
revisor2 rodada=5: claude (claude-opus-5), US$ 0,6302
revisor2 rodada=4: claude (claude-opus-5-5), US$ 0,6089
revisor2 rodada=3: claude (claude-opus-5-5), US$ 0,2455
revisor2 rodada=2: claude (claude-opus-5-5), US$ 0,3338
revisor2 rodada=1: claude (claude-sonnet-5-5), US$ 0,3595

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | APLICADA | rodada=1 | o guardar confere as pastas depois do chmod 700 e não grava com elas abertas; teste: test_r1_pasta_que_continua_aberta_nao_grava | sim | EXTERNAL_REVIEW_20261203-210819 |
| R2@codex | MED | APLICADA | rodada=1 | o guardar recusa pasta no lugar do arquivo antes de pedir o token; teste: test_r2_pasta_com_o_nome_do_token_nao_grava | sim | EXTERNAL_REVIEW_20261203-210819 |
| R3@codex | MED | REBATIDA_ESCOPO | rodada=1 | sdd/config.yaml é local e fica fora dos commits por ordem do Roberto (pipeline autônomo); git ls-files e git log --all não o têm: a revisão lê também os não rastreados | nao | EXTERNAL_REVIEW_20261203-210819 |
| R1@claude | MED | REBATIDA_ESCOPO | rodada=1 | o mesmo de R3@codex: sdd/config.yaml local, em nenhum commit | nao | EXTERNAL_REVIEW_20261203-210819 |
| N1 | MED | APLICADA | rodada=1 | o publicador recusa atalho nas pastas sdd e quadro, não só no arquivo; teste: test_n1_pasta_atalho_na_leitura_nao_roda | sim | EXTERNAL_REVIEW_20261203-210819 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | o - no fim do colchete é literal, não intervalo: no /bin/bash 3.2.57, "abc=def", "ab-cd" e "a.b_c~d+e/f=" são aceitos e "ab cd" e aspas recusados; test_at002 cobre a recusa | nao | EXTERNAL_REVIEW_20261203-210819 |
| N3 | MED | APLICADA | rodada=1 | o conferir sai 2 e o publicador sai 20 com a pasta aberta, com chmod 700; teste: test_n3_pasta_aberta_na_leitura_e_no_conferir | sim | EXTERNAL_REVIEW_20261203-210819 |
| R1@codex | MED | REBATIDA_ESCOPO | rodada=2 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit (git ls-files e git log --all vazios) | nao | EXTERNAL_REVIEW_20261203-211950 |
| R1@claude | MED | REBATIDA_ESCOPO | rodada=2 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit | nao | EXTERNAL_REVIEW_20261203-211950 |
| R2@claude | LOW | APLICADA | rodada=2 | o conferir diz atalho (sai 1) quando a pasta sdd ou quadro é atalho, antes de olhar a permissão; teste: test_r2_conferir_com_a_pasta_atalho_diz_atalho | nao | EXTERNAL_REVIEW_20261203-211950 |
| N1 | HIGH | APLICADA | rodada=2 | o mesmo de R2@claude: conferir com a pasta atalho; teste: test_r2_conferir_com_a_pasta_atalho_diz_atalho | nao | EXTERNAL_REVIEW_20261203-211950 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=2 | no guardar, o laço que recusa atalho em sdd, quadro e no arquivo (quadro-token.sh:91-94) roda antes do mkdir e do chmod; o laço de permissão (l.117) só vê pastas que não são atalho | nao | EXTERNAL_REVIEW_20261203-211950 |
| R1@codex | MED | REBATIDA_ESCOPO | rodada=3 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit (git ls-files e git log --all vazios) | nao | EXTERNAL_REVIEW_20261203-212338 |
| R1@claude | MED | REBATIDA_ESCOPO | rodada=3 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit | nao | EXTERNAL_REVIEW_20261203-212338 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=3 | o publicador recusa atalho nas pastas sdd e quadro desde a rodada 1 (roadmap-publicar.sh, ler_token; test_n1_pasta_atalho_na_leitura_nao_roda): a frase do conferir é verdadeira; o Pattern 1 do DESIGN estava velho e foi atualizado (1.1) | nao | EXTERNAL_REVIEW_20261203-212338 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | sair 1 com atalho segue o contrato: para o publicador o token não está guardado (ele recusa), e o conserto é o mesmo (guardar de novo); o atalho no arquivo já saía 1 assim desde o Build | nao | EXTERNAL_REVIEW_20261203-212338 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | ~/.config (ou XDG_CONFIG_HOME) como atalho é comum e legítimo (repositório de dotfiles); recusá-lo quebraria quem o usa. O que o SDD controla é conferido depois de resolver o caminho: sdd e quadro não podem ser atalho, a pasta real quadro precisa estar 700 e o arquivo 600 (test_n1, test_n3, test_at005) | nao | EXTERNAL_REVIEW_20261203-212338 |
| N3 | MED | APLICADA | rodada=3 | teste novo do guardar com a pasta quadro atalho (sai 64, nada gravado no destino): test_n3_guardar_recusa_a_pasta_atalho; o pty dos testes passa a colar só no pedido do token | nao | EXTERNAL_REVIEW_20261203-212338 |
| R1@codex | HIGH | APLICADA | rodada=4 | o publicador e o conferir recusam a pasta sdd aberta (chmod 700), não só a quadro; teste: test_r1_pasta_sdd_aberta_na_leitura_e_no_conferir | sim | EXTERNAL_REVIEW_20261203-212749 |
| R2@codex | MED | APLICADA | rodada=4 | o publicador abre com O_NOFOLLOW e O_NONBLOCK e recusa o que não é arquivo comum (fstat); o conferir pede -f; teste: test_r2_fifo_no_lugar_do_token_nao_trava | sim | EXTERNAL_REVIEW_20261203-212749 |
| R3@codex | MED | APLICADA | rodada=4 | o valor lido é conferido contra a-z, A-Z, 0-9 e ._~+/=- antes de ir ao ambiente: NUL, espaço e byte inválido saem 20 sem traceback; teste: test_r3_token_com_byte_estranho_nao_roda_e_nao_quebra | sim | EXTERNAL_REVIEW_20261203-212749 |
| R1@claude | MED | APLICADA | rodada=4 | o nome inválido não é mais ecoado (o REVISAO-R4.antes.log mostrou o token na saída); a mensagem diz só o slot; teste: test_r1c_nome_invalido_nao_e_mostrado | sim | EXTERNAL_REVIEW_20261203-212749 |
| R2@claude | MED | REBATIDA_ESCOPO | rodada=4 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit (git ls-files e git log --all vazios) | nao | EXTERNAL_REVIEW_20261203-212749 |
| N1 | MED | APLICADA | rodada=4 | o mesmo de R1@codex: o conferir sai 2 com chmod 700 na pasta sdd aberta; teste: test_r1_pasta_sdd_aberta_na_leitura_e_no_conferir | sim | EXTERNAL_REVIEW_20261203-212749 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | o nome só chega ao prompt depois de passar por a-z, 0-9 e hífen (quadro-token.sh:41), e um token tem _ (não passa); o prompt sai no terminal da própria pessoa, que acabou de digitar o nome | nao | EXTERNAL_REVIEW_20261203-212749 |
| R1@codex | HIGH | APLICADA | rodada=5 | o publicador lê até 4097 bytes e recusa mais de 4096 (grande demais), nunca corta; o guardar recusa e o conferir acusa o mesmo; teste: test_r1_token_grande_demais_nao_e_cortado | sim | EXTERNAL_REVIEW_20261203-214748 |
| R2@codex | MED | REBATIDA_ESCOPO | rodada=5 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit (git ls-files e git log --all vazios) | nao | EXTERNAL_REVIEW_20261203-214748 |
| R1@claude | HIGH | REBATIDA_ESCOPO | rodada=5 | o mesmo de R3@codex da rodada 1: sdd/config.yaml local, em nenhum commit; a revisão lê também os não rastreados | nao | EXTERNAL_REVIEW_20261203-214748 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=5 | o guardar faz chmod 700 em base/sdd e na quadro e confere as duas depois (quadro-token.sh, laço depois do mkdir); teste novo, verde antes de qualquer mudança: test_r2c_guardar_fecha_a_pasta_sdd_que_ja_existia (sdd 755 vira 700 e o envio passa) | nao | EXTERNAL_REVIEW_20261203-214748 |
| R3@claude | LOW | APLICADA | rodada=5 | docs/cli-conventions.md com o exit 2 de pasta e o 1 de valor recusado; o conferir confere tamanho e caracteres sem ler o valor para variável; teste: test_r3c_conferir_acusa_o_valor_que_o_publicador_recusa | nao | EXTERNAL_REVIEW_20261203-214748 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=5 | o conferir recusa atalho nas pastas sdd e quadro desde a rodada 2 (quadro-token.sh, primeiro if do conferir); teste: test_r2_conferir_com_a_pasta_atalho_diz_atalho | nao | EXTERNAL_REVIEW_20261203-214748 |
| N2 | HIGH | APLICADA | rodada=5 | nenhum aviso do publicador ecoa mais o nome do slot: a seta diz guardar <apelido> e o chmod 600 diz <pasta>/<apelido>; teste: test_n2_nome_com_cara_de_token_nunca_aparece (ausente, aberto, caractere, pasta, atalho) | sim | EXTERNAL_REVIEW_20261203-214748 |
| R1@codex | MED | APLICADA | rodada=6 | o conferir aceita quebra de linha só no fim (awk: 1ª linha só com caracteres de token e \r, as outras vazias), como o rstrip do publicador; teste: test_r1_conferir_recusa_quebra_de_linha_no_meio | nao | EXTERNAL_REVIEW_20261203-220227 |
| R1@claude | MED | APLICADA | rodada=6 | o mesmo de R1@codex; teste: test_r1_conferir_recusa_quebra_de_linha_no_meio | nao | EXTERNAL_REVIEW_20261203-220227 |
| R2@claude | LOW | APLICADA | rodada=6 | o conferir sai 1 com chmod 600 quando o dono não consegue ler o arquivo; teste: test_r2_conferir_arquivo_ilegivel_nao_diz_guardado | nao | EXTERNAL_REVIEW_20261203-220227 |
