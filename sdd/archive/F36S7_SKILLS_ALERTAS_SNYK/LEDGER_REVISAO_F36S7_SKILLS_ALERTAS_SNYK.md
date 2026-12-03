# Ledger da revisão — F36S7_SKILLS_ALERTAS_SNYK

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`. D1 é a revisão do DESIGN.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2 rodada=5: claude (claude-opus-5-5), US$ 0,5382 — rodada pedida pelo Roberto depois do D4 da 4 (2026-12-03)
revisor2 rodada=4: claude (claude-opus-5-5), US$ 1,3057 — rodada 4 é a revisão da release (0a.8), depois do loop PRONTO na 3
revisor2 rodada=3: claude (claude-opus-5-5), US$ 0,2956
revisor2 rodada=2: claude saiu 68 (bloco de vereditos fora do formato na linha do R3); os 3 achados dele foram lidos e decididos acima
revisor2 rodada=1: claude (claude-opus-5-5), US$ 0,9037
revisor2 rodada=D2: claude (claude-fable-5-2), acionado porque o revisor 1 foi raso (24 s, 0 achados); US$ 1,6971

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | DEFINE 1.1, AT-004: os 16 caracteres contam depois do prefixo, como a Decision 4 do DESIGN | nao | EXTERNAL_REVIEW_20261202-183750 |
| R1 | MED | APLICADA | rodada=D2 | Decision 2 e segredos.py: referência só inteira, NOME_COM_ subscrito, .env.dist conta; teste: test_at005_valor_literal_que_parece_referencia_ainda_bloqueia | sim | EXTERNAL_REVIEW_20261202-184023 |
| R2 | MED | APLICADA | rodada=D2 | Decision 3 e segredos.py: diff também com --cached; teste: test_at001_chave_no_indice_que_saiu_da_arvore | sim | EXTERNAL_REVIEW_20261202-184023 |
| R3 | MED | APLICADA | rodada=D2 | File Manifest #17: VERSION e CHANGELOG na Release (check-versions.py só confere skills) | nao | EXTERNAL_REVIEW_20261202-184023 |
| R4 | MED | APLICADA | rodada=D2 | Decision 3 e segredos.py: UTF-16 lido como texto (linhas_de, varre_binario); teste: test_at005_texto_utf16_com_chave_e_lido | sim | EXTERNAL_REVIEW_20261202-184023 |
| R5 | LOW | APLICADA | rodada=D2 | Decision 5; o MODO_INICIANTE já dizia 'Outra saída, ou sem Python: pare' | nao | EXTERNAL_REVIEW_20261202-184023 |
| R1@codex | HIGH | APLICADA | rodada=1 | a 2ª camada só pula o cabeçalho PEM seguido de …; teste: test_r1_token_no_nome_seguido_de_reticencia_sai_mascarado | sim | EXTERNAL_REVIEW_20261202-201355 |
| R2@codex | HIGH | APLICADA | rodada=1 | o erro do --saida passa pela Saida.limpa; teste: test_r2_erro_do_saida_sai_mascarado | sim | EXTERNAL_REVIEW_20261202-201355 |
| R3@codex | HIGH | APLICADA | rodada=1 | o motivo é cortado na saída, depois da máscara; teste: test_r3_motivo_longo_cortado_depois_da_mascara | sim | EXTERNAL_REVIEW_20261202-201355 |
| R4@codex | HIGH | APLICADA | rodada=1 | a raiz é a do git (rev-parse --show-toplevel); teste: test_r4_rodado_de_subpasta_olha_o_repositorio_inteiro | sim | EXTERNAL_REVIEW_20261202-201355 |
| R5@codex | HIGH | APLICADA | rodada=1 | a dispensa de achado do --cached é lida do índice (git show :arquivo); teste: test_r5_dispensa_so_na_arvore_nao_libera_chave_do_indice | sim | EXTERNAL_REVIEW_20261202-201355 |
| R6@codex | HIGH | APLICADA | rodada=1 | sem base, o índice contra o HEAD (e o índice inteiro sem commit); teste: test_r6_sem_base_le_o_indice | sim | EXTERNAL_REVIEW_20261202-201355 |
| R7@codex | MED | APLICADA | rodada=1 | acima de 1 MB, o começo do arquivo decide: binário é pulado, texto é não lido; teste: test_r7_binario_grande_nao_para | nao | EXTERNAL_REVIEW_20261202-201355 |
| R8@codex | MED | APLICADA | rodada=1 | resposta vazia do gh sai 1 (NAO LIDO); teste: test_at009_gh_falha_ou_resposta_ilegivel (caso vazio) | nao | EXTERNAL_REVIEW_20261202-201355 |
| R1@claude | HIGH | APLICADA | rodada=1 | o mesmo de R4@codex; teste: test_r4_rodado_de_subpasta_olha_o_repositorio_inteiro | sim | EXTERNAL_REVIEW_20261202-201355 |
| R2@claude | MED | APLICADA | rodada=1 | o mesmo de R7@codex; teste: test_r7_binario_grande_nao_para | nao | EXTERNAL_REVIEW_20261202-201355 |
| R3@claude | MED | APLICADA | rodada=1 | metade: o py -3 do Windows entrou nas 2 trocas do starter; a outra metade não procede: o gerador já troca .agents/skills/sdd-release/ por <pasta das skills>/sdd-release/ (gerar-starter.py, reescrever, regra da irmã) | nao | EXTERNAL_REVIEW_20261202-201355 |
| R4@claude | LOW | APLICADA | rodada=1 | o mesmo de R5@codex; teste: test_r5_dispensa_so_na_arvore_nao_libera_chave_do_indice | sim | EXTERNAL_REVIEW_20261202-201355 |
| R5@claude | LOW | REBATIDA_ESCOPO | rodada=1 | sdd/config.yaml é local e fica fora dos commits por ordem do Roberto (pipeline autônomo de 02/12); não está em nenhum commit da frente | nao | EXTERNAL_REVIEW_20261202-201355 |
| R6@claude | LOW | APLICADA | rodada=1 | U+2060-2064, U+FEFF e caracteres de tag saem do comentário; teste: test_at008_invisiveis_saem_do_comentario | nao | EXTERNAL_REVIEW_20261202-201355 |
| N1 | HIGH | APLICADA | rodada=1 | só arquivo regular é aberto (lstat): atalho é pulado (o git guarda só o destino), o resto vira não lido; teste: test_n1_atalho_e_fifo_nao_travam (atalho para /dev/zero travava) | sim | EXTERNAL_REVIEW_20261202-201355 |
| R1@codex | HIGH | APLICADA | rodada=2 | do atalho, lê-se o texto do destino (é o que o git versiona); teste: test_r1_atalho_cujo_destino_e_um_token | sim | EXTERNAL_REVIEW_20261202-204304 |
| R2@codex | MED | APLICADA | rodada=2 | a raiz do git sem strip() (só o fim de linha sai); teste: test_r2_pasta_com_espaco_no_fim_do_nome | nao | EXTERNAL_REVIEW_20261202-204304 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=2 | acima de 1 MB, o começo decide como nos arquivos pequenos: texto (UTF-8 ou UTF-16) vira não lido e sai 1; só o que tem byte nulo fora do padrão UTF-16 é pulado como binário, a mesma regra de linhas_de para qualquer tamanho (test_r7_binario_grande_nao_para, test_at005_texto_grande_sai_1) | nao | EXTERNAL_REVIEW_20261202-204304 |
| R2@claude | MED | REBATIDA_ESCOPO | rodada=2 | o mesmo de R5@claude da rodada 1: sdd/config.yaml é local, fora dos commits por ordem do Roberto | nao | EXTERNAL_REVIEW_20261202-204304 |
| R3@claude | LOW | APLICADA | rodada=2 | hífen suave, U+034F, U+180E e seletores de variação saem do comentário; teste: test_at008_invisiveis_saem_do_comentario | nao | EXTERNAL_REVIEW_20261202-204304 |
| N1 | MED | REBATIDA_ESCOPO | rodada=2 | o mesmo de R2@claude: sdd/config.yaml não vai em commit | nao | EXTERNAL_REVIEW_20261202-204304 |
| R1@codex | MED | APLICADA | rodada=3 | U+061C e U+180B-180F saem do comentário; teste: test_at008_invisiveis_saem_do_comentario | nao | EXTERNAL_REVIEW_20261202-204907 |
| R1@claude | MED | REBATIDA_ESCOPO | rodada=3 | sdd/config.yaml não está em commit nenhum (git ls-files --error-unmatch falha; git log --all -- sdd/config.yaml vazio): é o arquivo local do pipeline autônomo, fora dos commits por ordem do Roberto; a revisão o vê porque lê também os não rastreados | nao | EXTERNAL_REVIEW_20261202-204907 |
| N1 | HIGH | REBATIDA_ESCOPO | rodada=3 | sdd/config.yaml não está em commit nenhum (git ls-files --error-unmatch falha; git log --all -- sdd/config.yaml vazio): é o arquivo local do pipeline autônomo, fora dos commits por ordem do Roberto; a revisão o vê porque lê também os não rastreados; o MANIFEST lista só o que vai no pacote | nao | EXTERNAL_REVIEW_20261202-204907 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | sem project.default_branch o --segredos usa origin/main (seguranca-varredura.sh e segredos.py); rodou nesta frente com o config local: base origin/main, NADA ACHADO; o pacote não leva config.yaml | nao | EXTERNAL_REVIEW_20261202-204907 |
| R1@codex | HIGH | APLICADA | rodada=4 | sem filtro por (arquivo, linha, valor) entre árvore e índice: cada lado decide pela própria dispensa e a saída tira só a linha idêntica; teste: test_r1_dispensa_na_arvore_nao_esconde_a_chave_do_indice | sim | EXTERNAL_REVIEW_20261202-214431 |
| R2@codex | HIGH | APLICADA | rodada=4 | linha acrescentada com forma de corpo PEM sem o cabeçalho nas acrescentadas ⇒ o arquivo inteiro é lido atrás da chave PEM (diff e histórico); teste: test_r2_corpo_de_pem_mudado_sem_o_cabecalho | sim | EXTERNAL_REVIEW_20261202-214431 |
| R3@codex | HIGH | APLICADA | rodada=4 | uso() passa a mensagem pela expressão do S11 e tira controle; teste: test_r3_erro_de_uso_sai_mascarado | sim | EXTERNAL_REVIEW_20261202-214431 |
| R4@codex | MED | APLICADA | rodada=4 | ${…} e {{…}} só isentam quando são o valor inteiro; teste: test_r4_referencia_com_literal_depois_conta | sim | EXTERNAL_REVIEW_20261202-214431 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=4 | o gerador reescreve o caminho: reescrever() da troca dá `python3 -I <pasta das skills>/sdd-release/scripts/segredos.py` (regra da irmã, gerar-starter.py:224-227); a sdd-release está na lista do starter | nao | EXTERNAL_REVIEW_20261202-214431 |
| R2@claude | LOW | APLICADA | rodada=4 | MODO_INICIANTE: a pasta desta skill é a que tem o SKILL.md dela e a pasta scripts/ (vale no Open e no starter) | nao | EXTERNAL_REVIEW_20261202-214431 |
| R3@claude | LOW | APLICADA | rodada=4 | comparação dos 4 modos de leitura, script e catálogo de origin/main contra os da frente: mesmos exits e linhas, só o confira do S11 muda (evidence/F36S7_SKILLS_ALERTAS_SNYK/AT-006.comparacao.log) | nao | EXTERNAL_REVIEW_20261202-214431 |
| R4@claude | LOW | APLICADA | rodada=4 | o .env dito pelo diff não se repete pelo histórico; teste: test_r4_claude_env_do_diff_nao_repete_pelo_historico | nao | EXTERNAL_REVIEW_20261202-214431 |
| R5@claude | LOW | APLICADA | rodada=4 | o não lido diz o motivo (maior que 1 MB, não é arquivo comum, não abriu); teste: test_r5_claude_motivo_do_nao_lido | nao | EXTERNAL_REVIEW_20261202-214431 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=4 | o uso() do --segredos cita os.path.relpath(leitor, RAIZ), que é sempre .agents/skills/sdd-release/scripts/segredos.py: o nome da pasta do projeto não entra na mensagem | nao | EXTERNAL_REVIEW_20261202-214431 |
| R1@codex | HIGH | APLICADA | rodada=5 | pem_do_arquivo não desiste pelo rodapé END entre as acrescentadas; teste: test_r1_corpo_e_rodape_acrescentados_com_o_cabecalho_fora_do_diff | sim | EXTERNAL_REVIEW_20261203-052407 |
| R2@codex | MED | APLICADA | rodada=5 | valor feito só de referências (${…}, {{…}}, $X), também concatenadas, não conta; referência com literal colado conta; teste: test_r2_referencias_concatenadas_nao_bloqueiam | nao | EXTERNAL_REVIEW_20261203-052407 |
| R1@claude | MED | APLICADA | rodada=5 | o mesmo de R1@codex; teste: test_r1_corpo_e_rodape_acrescentados_com_o_cabecalho_fora_do_diff | sim | EXTERNAL_REVIEW_20261203-052407 |
| R2@claude | LOW | APLICADA | rodada=5 | o mesmo de R2@codex; teste: test_r2_referencias_concatenadas_nao_bloqueiam | nao | EXTERNAL_REVIEW_20261203-052407 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | prefixo_de devolve sempre um par: o casado ou ("", "chave secreta (S11)") (segredos.py:157-162); [0] nunca dá IndexError; test_r3_erro_de_uso_sai_mascarado passa pelo uso() | nao | EXTERNAL_REVIEW_20261203-052407 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=5 | a chave PEM sai sempre na linha do cabeçalho, onde ela começa, como no AT-001 (test_at001_cada_tipo_no_diff_bloqueia: pem em src/conf.txt:2) e no AT-004 | nao | EXTERNAL_REVIEW_20261203-052407 |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=6 | com o cabeçalho PEM no diff, pem_do_arquivo acha a mesma chave da detecção principal: a saída junta os dois (dict.fromkeys) e a dispensa da linha vale igual; testes: test_r1_pem_inteiro_no_diff_com_dispensa_sai_aceito_uma_vez e test_r1_pem_inteiro_no_diff_sem_dispensa_sai_uma_vez (verdes sem mudar o código); docstring atualizada | nao | EXTERNAL_REVIEW_20261203-072525 |
| R1@codex | HIGH | APLICADA | rodada=7 | cabeçalho PEM acrescentado sobre corpo que já estava: parte_de_pem (corpo ou cabeçalho acrescentado) dispara a busca no arquivo inteiro, no diff e no histórico; teste: test_r1_cabecalho_pem_acrescentado_sobre_corpo_que_ja_estava | sim | EXTERNAL_REVIEW_20261203-102710 |
| R2@codex | HIGH | APLICADA | rodada=7 | valor solto aceita ${…} no meio; decide a parte literal (sem referências), 8+ com letra e número; teste: test_r2_atribuicao_solta_com_referencia_e_literal_conta (e test_r2_referencia_solta_com_sufixo_curto_nao_conta) | sim | EXTERNAL_REVIEW_20261203-102710 |
| R3@codex | HIGH | APLICADA | rodada=7 | o BOM decide UTF-16 antes da procura de byte nulo; teste: test_r3_utf16_com_bom_e_sem_nulo_no_comeco | sim | EXTERNAL_REVIEW_20261203-102710 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=7 | o mesmo de R1@claude da rodada 4: reescrever() do gerador troca .agents/skills/<irmã>/ por <pasta das skills>/<irmã>/ (gerar-starter.py:224-227); test_gerar_starter verde | nao | EXTERNAL_REVIEW_20261203-102710 |
| R2@claude | LOW | APLICADA | rodada=7 | valor solto seguido de ( ou [ é chamada ou índice, não segredo; teste: test_r2_claude_chamada_de_funcao_nao_e_segredo | nao | EXTERNAL_REVIEW_20261203-102710 |
| R1@codex | HIGH | APLICADA | rodada=8 | regressão da rodada 7: só ${…} e {{…}} saem antes de medir a parte literal; $palavra no meio ou no começo de valor solto é parte da senha; teste: test_r1_senha_solta_com_cifrao_no_meio_ou_no_comeco_conta | sim | EXTERNAL_REVIEW_20261203-104213 |
| R1@claude | MED | APLICADA | rodada=8 | o mesmo de R1@codex; teste: test_r1_senha_solta_com_cifrao_no_meio_ou_no_comeco_conta | sim | EXTERNAL_REVIEW_20261203-104213 |
| N1 | HIGH | APLICADA | rodada=8 | o mesmo de R1@codex (Senha$up3rF0rte); teste: test_r1_senha_solta_com_cifrao_no_meio_ou_no_comeco_conta | sim | EXTERNAL_REVIEW_20261203-104213 |
sem achados: rodada=9 EXTERNAL_REVIEW_20261203-105304
| R1@codex | HIGH | APLICADA | rodada=10 | o nome da atribuição passa pela expressão do S11 e é mascarado antes do corte nome[-40:]; teste: test_r1_token_no_nome_da_variavel_nao_vaza | sim | EXTERNAL_REVIEW_20261203-110910 |
| R2@codex | HIGH | APLICADA | rodada=10 | --no-textconv no git diff e no git log; teste: test_r2_textconv_nao_esconde_a_chave | sim | EXTERNAL_REVIEW_20261203-110910 |
| R3@codex | HIGH | APLICADA | rodada=10 | um grupo por tipo de aspa: a aspa do outro tipo dentro do valor faz parte dele; teste: test_r3_aspa_do_outro_tipo_dentro_do_valor | sim | EXTERNAL_REVIEW_20261203-110910 |
| R4@codex | MED | APLICADA | rodada=10 | o destino do "Binary files … differ" passa por nome_do_cabecalho (nome entre aspas com TAB ou acento); teste: test_r4_utf16_rastreado_com_tab_no_nome | sim | EXTERNAL_REVIEW_20261203-110910 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=10 | o mesmo de R1@claude das rodadas 4 e 7: reescrever() do gerador troca .agents/skills/<irmã>/ por <pasta das skills>/<irmã>/ (gerar-starter.py:224-227); test_gerar_starter verde | nao | EXTERNAL_REVIEW_20261203-110910 |
| N1 | HIGH | APLICADA | rodada=10 | o mesmo de R1@codex; teste: test_r1_token_no_nome_da_variavel_nao_vaza | sim | EXTERNAL_REVIEW_20261203-110910 |
| R1@claude | MED | APLICADA | rodada=11 | destino_binario: vale o corte em " and " em que o destino começa por b/ e a origem é /dev/null ou o mesmo arquivo; caminho_do_git desfaz as aspas dos dois lados; teste: test_r1_binario_com_and_no_nome | sim | EXTERNAL_REVIEW_20261203-114315 |
| R1@codex | HIGH | APLICADA | rodada=12 | aceito por dispensa não esconde a mesma chave sem dispensa noutro commit: só o já bloqueado se repete pelo histórico (aceitos_onde à parte); teste: test_r1_dispensa_no_commit_novo_nao_esconde_o_antigo | sim | EXTERNAL_REVIEW_20261203-114805 |
| R2@codex | MED | APLICADA | rodada=12 | valor entre aspas aceita escape (\\. conta como um caractere); teste: test_r2_aspa_escapada_dentro_do_valor | sim | EXTERNAL_REVIEW_20261203-114805 |
| R3@codex | MED | APLICADA | rodada=12 | arquivo que o git deu com nome fora do UTF-8 vira não lido (sai 1), nunca "apagado"; teste: test_r3_arquivo_novo_com_nome_fora_do_utf8_nao_passa_calado (pulado no macOS: o APFS recusa o nome) | sim | EXTERNAL_REVIEW_20261203-114805 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=12 | o mesmo de R1@claude das rodadas 4, 7 e 10: reescrever() do gerador troca .agents/skills/<irmã>/ por <pasta das skills>/<irmã>/ (gerar-starter.py:224-227); test_gerar_starter verde | nao | EXTERNAL_REVIEW_20261203-114805 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=12 | a comparação antes e depois dos 4 modos está em evidence/F36S7_SKILLS_ALERTAS_SNYK/AT-006.comparacao.log (mesmos exits e linhas); os testes antigos da varredura passam sem mudar asserção | nao | EXTERNAL_REVIEW_20261203-114805 |
| R3@claude | LOW | APLICADA | rodada=12 | redigir() usa também o grupo vq2; teste: test_r3_claude_redigir_com_aspas_simples | nao | EXTERNAL_REVIEW_20261203-114805 |

dispensa: rodada=12 a revisão desta versão final não foi refeita. A rodada 12 saiu inválida (o auditor respondeu fora do formato) e os achados dos 2 revisores foram aplicados acima com teste vermelho antes. Decisão do Roberto em 2026-12-03: "Corrigir e publicar com dispensa", porque cada revisão completa achou um caso de borda novo (rodadas 7, 10 e 12) e o que está publicado não protege nada. Os casos de borda que vierem ficam para uma frente própria na fila.
