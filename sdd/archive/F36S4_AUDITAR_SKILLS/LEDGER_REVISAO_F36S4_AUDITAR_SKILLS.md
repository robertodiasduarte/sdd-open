# Ledger da revisão — F36S4_AUDITAR_SKILLS

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. A D1 ficou sem auditor
(credencial fora do ambiente do processo, exit 65) e o codex terminou em 20 s sem achados; os achados do 2º revisor foram
decididos assim mesmo, e a D2 repete com a credencial.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | HIGH | APLICADA | rodada=D1 | DESIGN 1.1, Decisions 4 e 5: só a .git fica de fora, dita no relatório; regra K3-git-oculto | nao | EXTERNAL_REVIEW_20261201-191412 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | o protótipo grava a família com `*` quando a regra K1 combina (`kinds.add(r.familia + ("*" if r.combina else ""))`); o caso k1k2 sai 2 (23/23 no protótipo); DESIGN 1.1 mostra a marca | nao | EXTERNAL_REVIEW_20261201-191412 |
| R3@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1, Pattern 1 com as 4 formas; `curl … \| tee x \| sh` passou a casar | nao | EXTERNAL_REVIEW_20261201-191412 |
| R4@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1, Pattern 3 com `\|\| PEND_RC=$?` (o checar.sh usa set -u, não -e) | nao | EXTERNAL_REVIEW_20261201-191412 |
| R1@codex | HIGH | APLICADA | rodada=1 | atalho de pasta para dentro vira K0-atalho (nunca PODE INSTALAR sobre o que não leu); teste: test_r1_codex_atalho_de_pasta_para_dentro_vira_achado | sim | EXTERNAL_REVIEW_20261201-194534 |
| R2@codex | HIGH | APLICADA | rodada=1 | arquivo que não abre vira K0-ilegivel; teste: test_r2_codex_arquivo_ilegivel_vira_achado | sim | EXTERNAL_REVIEW_20261201-194534 |
| R3@codex | HIGH | APLICADA | rodada=1 | .zip e .gz saíram da lista de mídia e viram K0-binario; teste: test_r3_codex_zip_nao_conta_como_visto | sim | EXTERNAL_REVIEW_20261201-194534 |
| R4@codex | MED | APLICADA | rodada=1 | impressão digital = sha256 do conteúdo inteiro de todos os arquivos, mesmo além dos limites; teste: test_r4_impressao_cobre_alem_de_1_mib | sim | EXTERNAL_REVIEW_20261201-194534 |
| R5@codex | MED | APLICADA | rodada=1 | K2-curl sem re.I (flags=0): -D de download não casa como -d de envio; teste: test_r5_codex_curl_maiusculo_nao_e_envio | nao | EXTERNAL_REVIEW_20261201-194534 |
| R6@codex | MED | APLICADA | rodada=1 | nome e caminho passam pela máscara de token conhecido; teste: test_r6_codex_token_no_nome_do_arquivo_sai_mascarado | sim | EXTERNAL_REVIEW_20261201-194534 |
| R7@codex | LOW | APLICADA | rodada=1 | texto das tags vem primeiro e o trecho inteiro é cortado em 120; teste: test_r7_trecho_com_tags_respeita_120 | nao | EXTERNAL_REVIEW_20261201-194534 |
| R1@claude | MED | APLICADA | rodada=1 | só a .git da raiz fica de fora; .git em subpasta é lida; teste: test_r1_claude_git_em_subpasta_e_lida | sim | EXTERNAL_REVIEW_20261201-194534 |
| R2@claude | MED | APLICADA | rodada=1 | registrar com errors="replace" e captura de ValueError; teste: test_r2_claude_registro_com_caminho_nao_utf8 (pulado no macOS, o APFS recusa o nome) | nao | EXTERNAL_REVIEW_20261201-194534 |
| R3@claude | MED | APLICADA | rodada=1 | mesmo conserto do R4@codex; teste: test_r4_impressao_cobre_alem_de_1_mib | sim | EXTERNAL_REVIEW_20261201-194534 |
| R4@claude | MED | APLICADA | rodada=1 | a linha inteira é mascarada antes do recorte; teste: test_r4_claude_mascara_antes_do_recorte | sim | EXTERNAL_REVIEW_20261201-194534 |
| R5@claude | LOW | APLICADA | rodada=1 | mesmo conserto do R7@codex; teste: test_r7_trecho_com_tags_respeita_120 | nao | EXTERNAL_REVIEW_20261201-194534 |
| R6@claude | LOW | APLICADA | rodada=1 | checar.sh só avisa com saída 1 e pelo menos uma linha pendente; teste: test_r6_claude_python_que_quebra_nao_vira_aviso | nao | EXTERNAL_REVIEW_20261201-194534 |
| R7@claude | LOW | APLICADA | rodada=1 | comentário HTML sem fecho conta até o fim do arquivo; teste: test_r7_claude_comentario_sem_fecho | nao | EXTERNAL_REVIEW_20261201-194534 |
| R8@claude | LOW | APLICADA | rodada=1 | trocas novas no starter para os vereditos e o registro da SKILLS_TERCEIROS; test_gerar_starter.py verde | nao | EXTERNAL_REVIEW_20261201-194534 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | atalho de arquivo para dentro já tinha o destino lido no código revisado; test_n1_atalho_de_arquivo_para_dentro_e_lido passa no código antigo | nao | EXTERNAL_REVIEW_20261201-194534 |
| N2 | MED | APLICADA | rodada=1 | o sed tira só o sufixo " (nova\|alterada) <caminho>"; teste: test_n2_nome_com_espaco_sai_inteiro | nao | EXTERNAL_REVIEW_20261201-194534 |
| R1@codex | HIGH | APLICADA | rodada=2 | desempate PROCEDE: arquivo fora do teto (1 MiB, 2.000) entra na impressão por caminho e tamanho, sem ser aberto; limite novo na SKILLS_TERCEIROS; teste: test_r2_rodada2_arquivo_grande_nao_e_aberto | sim | EXTERNAL_REVIEW_20261201-213111 |
| R1@claude | MED | APLICADA | rodada=2 | o nome do comando casa sem distinguir maiúsculas ((?i:curl\|wget)), as opções continuam exatas; teste: test_r1_rodada2_curl_maiusculo_com_envio | nao | EXTERNAL_REVIEW_20261201-213111 |
| R2@claude | MED | APLICADA | rodada=2 | mesmo conserto do R1@codex; a FIFO não trava: os.path.isfile é falso para ela e o arquivo não é aberto (seguranca-skill.py, ler_skill); teste: test_r2_rodada2_arquivo_grande_nao_e_aberto | sim | EXTERNAL_REVIEW_20261201-213111 |
| R3@claude | MED | REBATIDA_EVIDENCIA | rodada=2 | o nome já sai cortado em 60 caracteres e com controle, invisível e « » escapados antes de chegar ao checar.sh: sdd/bin/seguranca-skill.py:564 seguro(n, 60, False) | nao | EXTERNAL_REVIEW_20261201-213111 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=3 | as regras ignoram maiúsculas por padrão (sdd/bin/seguranca-skill.py:55, flags=re.I); só a K2-curl tem flags=0, e com (?i:curl\|wget) no nome; CURL … \| SH e Curl … \| sh dão NÃO INSTALE (conferido na hora); teste: test_r5_codex_curl_maiusculo_nao_e_envio cobre a K2 | nao | EXTERNAL_REVIEW_20261201-214606 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | no curl, -D é --dump-header (grava os cabeçalhos da resposta, não envia); é o falso alarme que o R5@codex da rodada 1 consertou: sdd/bin/seguranca-skill.py:99 | nao | EXTERNAL_REVIEW_20261201-214606 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o limite começa por "Arquivo acima de 1 MiB, ou além do 2.000º" e o Registro diz "conteúdo inteiro de cada arquivo lido": .agents/skills/sdd-seguranca/references/SKILLS_TERCEIROS.md:68 e :80 | nao | EXTERNAL_REVIEW_20261201-214606 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=4 | o arquivo importa re: tests/test_f16w_passo0.py:8 (o trecho é o conserto da própria main, ac33e11, adotado pela frente) | nao | EXTERNAL_REVIEW_20261201-223054 |

sem resultado: rodada=3 EXTERNAL_REVIEW_20261201-214206 — o codex terminou em 23 s sem achados e o auditor respondeu fora do formato (REVIEW INVÁLIDA); repetida sem mudar o código em EXTERNAL_REVIEW_20261201-214606
