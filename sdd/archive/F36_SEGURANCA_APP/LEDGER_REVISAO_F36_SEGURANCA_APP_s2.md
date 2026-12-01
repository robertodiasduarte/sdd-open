# Ledger da revisão — F36_SEGURANCA_APP (S2)

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Gravado em
> `sdd/reviews/LEDGER_REVISAO_{FEATURE}.md` logo depois de cada rodada (passo 5c da `sdd-build`).
> Conferido por `bash sdd/bin/ledger-revisao-lint.sh`; lido por `bash sdd/bin/sdd-fluxo.sh loop --ledger`
> (as 4 primeiras células) e por `bash sdd/bin/eval-revisores.sh` (todas). Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`. O ledger da S1 está em `sdd/archive/F36_SEGURANCA_APP/`.

Engines: revisor `codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. Revisão do DESIGN em
duas rodadas sobre a mesma árvore: a D1 ficou sem auditor (credencial ausente no ambiente do processo, exit 65); a D2
repetiu com a credencial. Os achados da D1 foram decididos assim mesmo.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | nenhum caminho do código monta `/rpc/`; tornar a guarda alcançável exigiria o script tentar chamar função; prova por fora no AT-016 (DESIGN 2.1, Advisor Ledger) | nao | EXTERNAL_REVIEW_20261201-091402 |
| R2@claude | MED | APLICADA | rodada=D1 | teste do 302 do banco no AT-016 (DESIGN 2.1, Testing Strategy) | nao | EXTERNAL_REVIEW_20261201-091402 |
| R3@claude | LOW | APLICADA | rodada=D1 | DESIGN 2.1, Decision 1 e Data Flow (descoberta incremental) | nao | EXTERNAL_REVIEW_20261201-091402 |
| R4@claude | LOW | APLICADA | rodada=D1 | DESIGN 2.1, Decision 3 (tabelas pelo contexto da chamada) | nao | EXTERNAL_REVIEW_20261201-091402 |
| R5@claude | LOW | APLICADA | rodada=D1 | DEFINE 2.1, AT-015 | nao | EXTERNAL_REVIEW_20261201-091402 |
| R6@claude | LOW | APLICADA | rodada=D1 | DEFINE 2.1 (Revision History, Clarity Score, Status) | nao | EXTERNAL_REVIEW_20261201-091402 |
| R1@claude | MED | APLICADA | rodada=D2 | DESIGN 2.1, Decision 1 e Data Flow (descoberta incremental) | nao | EXTERNAL_REVIEW_20261201-091722 |
| R2@claude | MED | APLICADA | rodada=D2 | DESIGN 2.1, Decision 1 (base só com esquema e host) | nao | EXTERNAL_REVIEW_20261201-091722 |
| R3@claude | LOW | APLICADA | rodada=D2 | DEFINE 2.1, AT-015 | nao | EXTERNAL_REVIEW_20261201-091722 |
| R4@claude | LOW | APLICADA | rodada=D2 | DESIGN 2.1, Decision 3 | nao | EXTERNAL_REVIEW_20261201-091722 |
| R1@codex | HIGH | APLICADA | rodada=1 | toda chave do Supabase (JWT ou sb_) sai mascarada em qualquer valor escrito, não só a forma antiga do S11; teste: tests/test_f36_seguranca_app.py::test_at024_chave_de_servico_num_endereco_fora_da_lista_sai_mascarada | sim | EXTERNAL_REVIEW_20261201-092726 |
| R2@codex | MED | APLICADA | rodada=1 | tabela sem contagem nem recusa e bucket sem mensagem reconhecida viram não conferido e nota parcial; teste: tests/test_f36_seguranca_app.py::test_at017_resposta_estranha_de_tabela_ou_bucket_nao_conta_como_conferida | sim | EXTERNAL_REVIEW_20261201-092726 |
| R3@codex | MED | APLICADA | rodada=1 | vale o primeiro endereço dentro da lista; o de fora fica registrado no bloco do banco; teste: tests/test_f36_seguranca_app.py::test_at015_o_primeiro_de_fora_nao_impede_o_de_dentro | sim | EXTERNAL_REVIEW_20261201-092726 |
| R4@codex | MED | APLICADA | rodada=1 | NOME.fullmatch no lugar de match com $; teste: tests/test_f36_seguranca_app.py::test_at023_nome_com_quebra_de_linha_no_fim_e_recusado | nao | EXTERNAL_REVIEW_20261201-092726 |
| R5@codex | MED | APLICADA | rodada=1 | shutil.which("docker") antes do docker info; teste: tests/test_f36_supabase_local.py::test_at014_sem_o_binario_docker_pula_em_vez_de_quebrar | nao | EXTERNAL_REVIEW_20261201-092726 |
| R1@claude | MED | APLICADA | rodada=1 | o mesmo conserto do R3; teste: tests/test_f36_seguranca_app.py::test_at015_o_primeiro_de_fora_nao_impede_o_de_dentro | sim | EXTERNAL_REVIEW_20261201-092726 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | web/MODO_WEB.md já está em 2.11.0 com a linha (segurança) gatilhos: (git diff e94481c); ficou fora do --paths da revisão; test_at022 passa | nao | EXTERNAL_REVIEW_20261201-092726 |
| R3@claude | LOW | APLICADA | rodada=1 | a reserva de 10 pedidos só vale com endereço na lista e chave pública; teste: tests/test_f36_seguranca_app.py::test_at022_endereco_sem_chave_nao_reserva_orcamento | nao | EXTERNAL_REVIEW_20261201-092726 |
| R4@claude | LOW | APLICADA | rodada=1 | o mesmo conserto do R2; teste: tests/test_f36_seguranca_app.py::test_at017_resposta_estranha_de_tabela_ou_bucket_nao_conta_como_conferida | sim | EXTERNAL_REVIEW_20261201-092726 |
| R5@claude | LOW | APLICADA | rodada=1 | exceção no bloco do banco marca as 4 sondas como não conferidas; sem teste: a exceção não é alcançável por JSON válido | nao | EXTERNAL_REVIEW_20261201-092726 |
| R6@claude | LOW | APLICADA | rodada=1 | contadores à parte: teto de 10 do banco e JS não lido pela reserva; teste: tests/test_f36_seguranca_app.py::test_at016_so_get_e_head_nunca_rpc_teto_e_chave_so_no_banco | nao | EXTERNAL_REVIEW_20261201-092726 |
| R7@claude | LOW | APLICADA | rodada=1 | o mesmo conserto do R5; teste: tests/test_f36_supabase_local.py::test_at014_sem_o_binario_docker_pula_em_vez_de_quebrar | nao | EXTERNAL_REVIEW_20261201-092726 |
| R8@claude | LOW | APLICADA | rodada=1 | SKILL.md da sdd-seguranca, modo Define: rota-publica, login, banco ou upload | nao | EXTERNAL_REVIEW_20261201-092726 |
| N1 | HIGH | APLICADA | rodada=1 | o tipo texto já passava pela expressão do S11, mas ela não pega JWT nem sb_: coberto pelo conserto do R1; teste: tests/test_f36_seguranca_app.py::test_at024_chave_de_servico_num_endereco_fora_da_lista_sai_mascarada | sim | EXTERNAL_REVIEW_20261201-092726 |
| N2 | HIGH | REBATIDA_ESCOPO | rodada=1 | sem --feature nem --saida o resultado vai só ao terminal, como a S1 decidiu e o USO do script diz; a publicação sempre passa --feature | nao | EXTERNAL_REVIEW_20261201-092726 |
| R1@codex | HIGH | APLICADA | rodada=2 | papel() só aceita role em texto; teste: tests/test_f36_seguranca_app.py::test_at020_role_que_nao_e_texto_nao_derruba_o_incidente | sim | EXTERNAL_REVIEW_20261201-101644 |
| R2@codex | MED | APLICADA | rodada=2 | a chave pública usada é a do mesmo texto que o endereço escolhido; teste: tests/test_f36_seguranca_app.py::test_at013_a_chave_vai_com_o_endereco_do_mesmo_texto | sim | EXTERNAL_REVIEW_20261201-101644 |
| R3@codex | MED | APLICADA | rodada=2 | os outros bancos da página, dentro ou fora da lista, vão para não conferido; teste: tests/test_f36_seguranca_app.py::test_at015_segundo_banco_dentro_da_lista_vira_nao_conferido | sim | EXTERNAL_REVIEW_20261201-101644 |
| R4@codex | MED | APLICADA | rodada=2 | sem mailer_autoconfirm booleano, nada se afirma sobre a confirmação e o A08-cadastro fica não conferido; teste: tests/test_f36_seguranca_app.py::test_at018_sem_mailer_autoconfirm_nada_se_afirma_da_confirmacao | sim | EXTERNAL_REVIEW_20261201-101644 |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=2 | a sdd-release já está em 2.24.0 no SKILL.md e no MODO_INICIANTE.md (git diff e94481c); os demais arquivos do manifest ficaram fora do --paths | nao | EXTERNAL_REVIEW_20261201-101644 |
| R2@claude | LOW | APLICADA | rodada=2 | a chave de serviço que o S11 já achou, na mesma posição do texto, não vira 2º achado; teste: tests/test_f36_seguranca_app.py::test_at020_chave_de_servico_achada_pelo_s11_nao_vira_dois_achados | nao | EXTERNAL_REVIEW_20261201-101644 |
| R3@claude | LOW | APLICADA | rodada=2 | cadastro_web não pede nada com o teto de 30 já usado; sem teste: exige a contagem exata de 30 pedidos antes dele | nao | EXTERNAL_REVIEW_20261201-101644 |
| R4@claude | LOW | APLICADA | rodada=2 | a lista do terminal sai inteira; no relatório, com --nomes, segue escapada e cortada; teste: tests/test_f36_seguranca_app.py::test_at019_o_terminal_mostra_todos_os_nomes | nao | EXTERNAL_REVIEW_20261201-101644 |
| R5@claude | LOW | APLICADA | rodada=2 | tabela e bucket não conferidos, cada um na sua sonda; teste: tests/test_f36_seguranca_app.py::test_at017_resposta_estranha_de_tabela_ou_bucket_nao_conta_como_conferida | nao | EXTERNAL_REVIEW_20261201-101644 |
| R6@claude | LOW | APLICADA | rodada=2 | com external.email desligado não há cadastro por e-mail a acusar; teste: tests/test_f36_seguranca_app.py::test_at018_sem_login_por_email_nao_ha_cadastro_por_email | sim | EXTERNAL_REVIEW_20261201-101644 |
| N1 | MED | REBATIDA_ESCOPO | rodada=2 | Decision 2: o orçamento de JS antes do banco é o da S1; JS não lido já deixa a nota parcial e vai para não conferido | nao | EXTERNAL_REVIEW_20261201-101644 |
| R1@codex | HIGH | APLICADA | rodada=3 | a lista do terminal passa pela máscara de JWT e sb_ antes de sair; teste: tests/test_f36_seguranca_app.py::test_at024_nome_com_forma_de_chave_sai_mascarado_no_terminal | sim | EXTERNAL_REVIEW_20261201-103054 |
| R2@codex | MED | APLICADA | rodada=3 | com dois clientes no mesmo texto, vale a chave pública logo depois do endereço da lista; teste: tests/test_f36_seguranca_app.py::test_at013_a_chave_mais_perto_depois_do_endereco_no_mesmo_texto | sim | EXTERNAL_REVIEW_20261201-103054 |
| R1@claude | MED | APLICADA | rodada=3 | o GET informativo do cadastro não mexe na cobertura (fora da lista e teto restaurados); teste: tests/test_f36_seguranca_app.py::test_at022_cadastro_que_redireciona_para_fora_nao_deixa_a_s1_parcial | sim | EXTERNAL_REVIEW_20261201-103054 |
| R2@claude | LOW | APLICADA | rodada=3 | com --nomes, a lista inteira e escapada no relatório; teste: tests/test_f36_seguranca_app.py::test_at019_com_nomes_o_relatorio_traz_a_lista_inteira | nao | EXTERNAL_REVIEW_20261201-103054 |
| R3@claude | LOW | APLICADA | rodada=3 | 4º caso certo na prova com Supabase local: tabela sem RLS e sem linha; teste: tests/test_f36_supabase_local.py::test_at014_quatro_problemas_plantados_e_quatro_casos_certos | nao | EXTERNAL_REVIEW_20261201-103054 |
| R1@codex | HIGH | APLICADA | rodada=4 | guarda defensiva: a descoberta do banco roda protegida e uma exceção vira não conferido das sondas do banco, sem trocar o incidente por inconclusivo; nenhuma entrada conhecida a derruba hoje (alvo já trata endereço malformado), o teste fica como regressão: tests/test_f36_seguranca_app.py::test_at020_erro_na_descoberta_nao_troca_o_incidente_por_inconclusivo | nao | EXTERNAL_REVIEW_20261201-110510 |
| R2@codex | MED | APLICADA | rodada=4 | a chave do próprio cliente: a que fica entre o endereço e o próximo endereço, senão a mais perto antes dele; teste: tests/test_f36_seguranca_app.py::test_at013_a_chave_do_proprio_cliente_e_nao_a_do_seguinte | sim | EXTERNAL_REVIEW_20261201-110510 |
| R3@codex | MED | APLICADA | rodada=4 | JS que responde erro vai para não conferido e deixa a nota parcial; teste: tests/test_f36_seguranca_app.py::test_at022_js_que_responde_erro_deixa_a_nota_parcial | sim | EXTERNAL_REVIEW_20261201-110510 |
| R4@codex | MED | APLICADA | rodada=4 | só 200, 400 ou 404 com a mensagem do storage contam como resposta de bucket; teste: tests/test_f36_seguranca_app.py::test_at017_erro_5xx_com_mensagem_do_storage_nao_e_bucket_publico | sim | EXTERNAL_REVIEW_20261201-110510 |
| R1@claude | MED | APLICADA | rodada=4 | só a posição que o S11 registrou é pulada na leitura do banco; teste: tests/test_f36_seguranca_app.py::test_at020_chave_de_servico_depois_de_outra_chave_nao_some | sim | EXTERNAL_REVIEW_20261201-110510 |
| R2@claude | MED | APLICADA | rodada=4 | as 6 sabotagens refeitas na árvore final com as âncoras reais do script (AT-015, 016, 019, 020, 023, 024 .sabotagem.log, todas pegas); a diferença entre as âncoras do DESIGN e as do script vai para o Drift do BUILD_REPORT | nao | EXTERNAL_REVIEW_20261201-110510 |
