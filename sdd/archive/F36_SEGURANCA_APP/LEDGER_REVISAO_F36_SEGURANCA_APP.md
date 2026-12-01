# Ledger da revisão — F36_SEGURANCA_APP

Rodada D1 (revisão do DESIGN): revisor `codex` (sem achados em 24 s, não conta como revisão), 2º revisor `claude`,
auditor `openrouter:deepseek/deepseek-v4-flash`. O auditor discordou do R4; o catálogo mostra que o S10 tem
`login` entre os gatilhos, e o Roberto decidiu aplicar.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN, Pattern 3 e Decision 5: ramo `chave` chama `mascarar` | nao | EXTERNAL_REVIEW_20261130-181708 |
| R2@claude | MED | APLICADA | rodada=D1 | DEFINE, regra da nota; DESIGN Decision 4: informativo fora da nota | nao | EXTERNAL_REVIEW_20261130-181708 |
| R3@claude | MED | APLICADA | rodada=D1 | DESIGN Decision 6: toda rodada regrava o relatório | nao | EXTERNAL_REVIEW_20261130-181708 |
| R4@claude | MED | APLICADA | rodada=D1 | CATALOGO_SEGURANCA.md:174 (S10 com login); DESIGN Decision 6; DEFINE AT-010 | nao | EXTERNAL_REVIEW_20261130-181708 |
| R5@claude | MED | APLICADA | rodada=D1 | DESIGN Decision 5 e Pattern 3 (`em_codigo`); DEFINE AT-012 | nao | EXTERNAL_REVIEW_20261130-181708 |
| R6@claude | LOW | APLICADA | rodada=D1 | DEFINE, regra da nota; DESIGN Decision 4 | nao | EXTERNAL_REVIEW_20261130-181708 |

Rodada 1 (revisão do código, EXTERNAL_REVIEW_20261130-200733): revisor `codex`, 2º revisor `claude` (superfície de risco), auditor
`openrouter:deepseek/deepseek-v4-flash`, que trouxe 2 achados novos. Os testes novos falham na árvore 92fa98f
(`sdd/reports/evidence/F36_SEGURANCA_APP/REVISAO-CODIGO.antes.log`), menos o do R3@claude, que melhora o próprio teste.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | APLICADA | rodada=1 | teste: `test_at005_chave_em_js_redirecionado_dentro_da_lista` · JS seguido por `seguir` dentro da lista | sim | EXTERNAL_REVIEW_20261130-200733 |
| R2@codex | HIGH | APLICADA | rodada=1 | teste: `test_at008_url_com_query_dentro_de_um_cabecalho_sai_sem_a_query` · `URL_COM_QUERY` em `escrever_valor` | sim | EXTERNAL_REVIEW_20261130-200733 |
| R3@codex | HIGH | APLICADA | rodada=1 | teste: `test_at003_reflexo_so_no_get_tambem_e_achado` · reflexo conferido no OPTIONS e no GET | sim | EXTERNAL_REVIEW_20261130-200733 |
| R4@codex | MED | APLICADA | rodada=1 | teste: `test_at010_erro_de_uso_e_conferencia_parcial_nao_viram_aprovacao` · `registra_erro` em todo 64 | sim | EXTERNAL_REVIEW_20261130-200733 |
| R5@codex | MED | APLICADA | rodada=1 | teste: `test_at004_endereco_de_script_malformado_nao_derruba_a_conferencia` · `alvo` e `juntar` toleram ValueError | nao | EXTERNAL_REVIEW_20261130-200733 |
| R6@codex | MED | APLICADA | rodada=1 | teste: `test_at010_erro_de_uso_e_conferencia_parcial_nao_viram_aprovacao` · a ficha mantém "(parcial)" e não usa ✅ | nao | EXTERNAL_REVIEW_20261130-200733 |
| R1@claude | MED | APLICADA | rodada=1 | teste: `test_at006_pagina_que_redireciona_para_fora_sai_3_sem_julgar_o_3xx` · mesmo host nas duas portas padrão | nao | EXTERNAL_REVIEW_20261130-200733 |
| R2@claude | MED | APLICADA | rodada=1 | o mesmo conserto do R4@codex (`registra_erro`) | nao | EXTERNAL_REVIEW_20261130-200733 |
| R3@claude | MED | APLICADA | rodada=1 | `test_at009_a_varredura_e_o_script_novo_veem_as_mesmas_fichas_e_a_mesma_ordem` compara com o `--checklist` da varredura | nao | EXTERNAL_REVIEW_20261130-200733 |
| R4@claude | LOW | APLICADA | rodada=1 | o mesmo conserto do R6@codex | nao | EXTERNAL_REVIEW_20261130-200733 |
| R5@claude | LOW | APLICADA | rodada=1 | `test_at004_app_de_pagina_unica_nao_acusa_rastro_falso` · rastro só com status ≥ 400 | nao | EXTERNAL_REVIEW_20261130-200733 |
| R6@claude | LOW | APLICADA | rodada=1 | 3 trocas novas em `scripts/starter/trocas/sdd-seguranca.md`; `test_gerar_starter.py` verde | nao | EXTERNAL_REVIEW_20261130-200733 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/bin/seguranca-app.sh`, `conferir`: `julgar_cabecalhos(pagina)` lê só a resposta final que `seguir` devolve; cookie de 3xx intermediário nunca é lido | nao | EXTERNAL_REVIEW_20261130-200733 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | DESIGN Decision 4: a nota por presença imita o verificador público com redirecionamento seguido, que julga a resposta final | nao | EXTERNAL_REVIEW_20261130-200733 |

Rodada 2 (revisão do código, EXTERNAL_REVIEW_20261130-202222): revisor `codex` e 2º revisor `claude`; o auditor
`openrouter:deepseek/deepseek-v4-flash` passou do teto de tempo (exit 67) e não deu veredito, então cada achado foi
decidido aqui, contra o código. Os testes novos falham na árvore 6078fa8
(`sdd/reports/evidence/F36_SEGURANCA_APP/REVISAO-CODIGO-R2.antes.log`). Além dos achados: uma exceção do script
nunca mais sai como 1 (ACHADOS); vira 3 (INCONCLUSIVO), registrada.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | APLICADA | rodada=2 | teste: `test_at005_chave_no_caminho_do_js_sai_mascarada` · a expressão do S11 mascara a chave em todo texto de `escrever_valor` | sim | EXTERNAL_REVIEW_20261130-202222 |
| R2@codex | HIGH | APLICADA | rodada=2 | teste: `test_at008_query_com_virgula_sai_inteira` · a query vai até espaço, `;` ou aspas | sim | EXTERNAL_REVIEW_20261130-202222 |
| R3@codex | MED | APLICADA | rodada=2 | teste: `test_at006_location_malformado_ou_redirecionamento_sem_fim_sai_3` · `juntar` no Location | nao | EXTERNAL_REVIEW_20261130-202222 |
| R4@codex | MED | APLICADA | rodada=2 | teste: `test_at004_rastro_forte_conta_mesmo_com_200_e_map_do_2o_script` · `.map` dos 3 primeiros JS | nao | EXTERNAL_REVIEW_20261130-202222 |
| R5@codex | MED | APLICADA | rodada=2 | teste: `test_at004_rastro_forte_conta_mesmo_com_200_e_map_do_2o_script` · rastro forte com qualquer status; caminho só com erro | nao | EXTERNAL_REVIEW_20261130-202222 |
| R6@codex | LOW | APLICADA | rodada=2 | teste: `test_at010_rodada_nova_inconclusiva_ou_desligada_nao_repete_nota_velha` · sem gatilho e sem achado ⇒ linha ℹ️ do site | nao | EXTERNAL_REVIEW_20261130-202222 |
| R1@claude | MED | APLICADA | rodada=2 | o mesmo conserto do R3@codex | nao | EXTERNAL_REVIEW_20261130-202222 |
| R2@claude | LOW | APLICADA | rodada=2 | teste: `test_at006_app_url_com_porta_invalida_sai_64` | nao | EXTERNAL_REVIEW_20261130-202222 |
| R3@claude | LOW | APLICADA | rodada=2 | o mesmo conserto do R6@codex | nao | EXTERNAL_REVIEW_20261130-202222 |
| R4@claude | LOW | APLICADA | rodada=2 | teste: `test_at006_location_malformado_ou_redirecionamento_sem_fim_sai_3` (caso do redirecionamento sem fim) | nao | EXTERNAL_REVIEW_20261130-202222 |

Rodada 3 (revisão do código, EXTERNAL_REVIEW_20261130-204643): revisor `codex`, 2º revisor `claude`, auditor
`openrouter:deepseek/deepseek-v4-flash` e desempate `claude`, que deu PROCEDE no R1@codex contra o auditor. Os testes
novos falham na árvore 298b468 (`sdd/reports/evidence/F36_SEGURANCA_APP/REVISAO-CODIGO-R3.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | APLICADA | rodada=3 | teste: `test_at008_url_relativa_com_query_e_max_age_de_outra_diretiva` · `URL_COM_QUERY` pega endereço relativo; desempate PROCEDE | sim | EXTERNAL_REVIEW_20261130-204643 |
| R2@codex | HIGH | APLICADA | rodada=3 | teste: `test_at008_url_relativa_com_query_e_max_age_de_outra_diretiva` · `max-age` só como diretiva | sim | EXTERNAL_REVIEW_20261130-204643 |
| R3@codex | MED | REBATIDA_ESCOPO | rodada=3 | DESIGN Decision 3: as sondas fixas leem a resposta direta; `/.env` atrás de redirecionamento fica como melhoria para a versão da S2 | nao | EXTERNAL_REVIEW_20261130-204643 |
| R4@codex | MED | APLICADA | rodada=3 | teste: `test_at008_js_fora_da_lista_torna_a_nota_parcial` | nao | EXTERNAL_REVIEW_20261130-204643 |
| R5@codex | MED | APLICADA | rodada=3 | teste: `test_at010_gatilho_so_vale_na_sessao_seguranca` · gatilho lido só da sessão `### Segurança` | nao | EXTERNAL_REVIEW_20261130-204643 |
| R1@claude | MED | APLICADA | rodada=3 | teste: `test_at010_erro_de_argumento_tambem_regrava_o_relatorio` | nao | EXTERNAL_REVIEW_20261130-204643 |
| R2@claude | LOW | APLICADA | rodada=3 | DEFINE 1.3, AT-006: JS fora da lista vira aviso e nota parcial; a própria página fora da lista sai 3 | nao | EXTERNAL_REVIEW_20261130-204643 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `escrever_valor` mascara toda ocorrência da expressão do S11, que é a definição de chave do catálogo; texto que ela não casa não é chave para nenhum leitor do catálogo (`test_at005_chave_no_caminho_do_js_sai_mascarada`) | nao | EXTERNAL_REVIEW_20261130-204643 |

Rodada 4 (revisão do código, EXTERNAL_REVIEW_20261130-210419), autorizada pelo Roberto depois do teto (D4): revisor `codex`, 2º revisor
`claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. A query deixou de ser tratada formato a formato: qualquer
trecho que começa por `?` sai. Os testes novos falham na árvore a8ef7de
(`sdd/reports/evidence/F36_SEGURANCA_APP/REVISAO-CODIGO-R4.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | HIGH | APLICADA | rodada=4 | teste: `test_at008_query_de_endereco_sem_barra_tambem_sai` · `URL_COM_QUERY` tira qualquer `?…` | sim | EXTERNAL_REVIEW_20261130-210419 |
| R2@codex | HIGH | APLICADA | rodada=4 | teste: `test_at001_nonce_vazio_nao_protege_script_inline` · `NONCE_OU_HASH` exige valor | sim | EXTERNAL_REVIEW_20261130-210419 |
| R3@codex | MED | APLICADA | rodada=4 | teste: `test_at005_env_atras_de_redirecionamento_na_lista` · sondas de arquivo e `.map` por `seguir` | nao | EXTERNAL_REVIEW_20261130-210419 |
| R4@codex | MED | APLICADA | rodada=4 | teste: `test_at004_caminho_do_windows_no_erro` | nao | EXTERNAL_REVIEW_20261130-210419 |
| R1@claude | MED | APLICADA | rodada=4 | teste: `test_at006_pagina_com_erro_sai_3_sem_nota` | nao | EXTERNAL_REVIEW_20261130-210419 |
| R2@claude | MED | APLICADA | rodada=4 | teste: `test_at010_ficha_de_outra_publicacao_e_erro_antes_do_ficha` · `--ficha --commit` e `references/seguranca.md` | nao | EXTERNAL_REVIEW_20261130-210419 |
| R3@claude | LOW | APLICADA | rodada=4 | o mesmo conserto do R4@codex | nao | EXTERNAL_REVIEW_20261130-210419 |
| R4@claude | LOW | APLICADA | rodada=4 | teste: `test_at006_raiz_inexistente_nao_cria_pastas` | nao | EXTERNAL_REVIEW_20261130-210419 |
| R5@claude | LOW | APLICADA | rodada=4 | teste: `test_at010_ficha_de_outra_publicacao_e_erro_antes_do_ficha` (o relatório real fica) | nao | EXTERNAL_REVIEW_20261130-210419 |
| N1 | MED | APLICADA | rodada=4 | o mesmo conserto do R1@codex | nao | EXTERNAL_REVIEW_20261130-210419 |
