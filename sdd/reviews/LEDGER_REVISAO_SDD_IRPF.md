# Ledger da revisão — SDD_IRPF

Revisão do código da s1 (a base `irpf-legislacao` e a conferência de frescor). Revisor `openrouter:openai/gpt-6.1-sol`, auditor
`openrouter:deepseek/deepseek-v4-flash`; 2º revisor e desempate pelo `claude`, por superfície de risco. A revisão do DESIGN foi dispensável
(2 arquivos novos, sem superfície de segurança).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `tests/test_f103_kb_frescor.py`, `BaseDoIrpf.test_os_quatro_assuntos_estao_na_tabela`: o Verify Gate roda esse teste antes do script, e linha removida o reprova; o script é genérico (Decision 2 do DESIGN). O desempate confirmou | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R2@openrouter-openai-gpt-6.1-sol | HIGH | APLICADA | rodada=1 | teste: `AT012Centavos.test_arredonda_so_no_valor_final`; o cálculo dos testes arredondava o imposto da tabela e a redução antes de subtrair. Era só a referência dos testes: nenhuma regra nem valor da base estava errado | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R1@claude | MED | APLICADA | rodada=1 | teste: `AT012Centavos.test_arredonda_so_no_valor_final`; o mesmo defeito do R2 do outro revisor | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R2@claude | MED | APLICADA | rodada=1 | teste: `AT012Centavos.test_meio_centavo_sobe_com_digito_par`, que o arredondamento bancário reprova; o teste de ponto flutuante passou a olhar os números lidos dos arquivos | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R3@claude | MED | APLICADA | rodada=1 | teste: `AT003Alcance.test_toda_regra_com_uma_familia` e `AT003AlcanceReprova.test_titulo_nomeia_rendimento_fora_do_alcance`; a busca na base inteira achou 9 regras cujo título nomeia um rendimento fora do alcance, e não 2: 9 famílias novas | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R4@claude | LOW | APLICADA | rodada=1 | teste: `Frescor.test_sem_pessoa_reprova`; "PENDENTE DE REVISÃO", "a confirmar" e "N/A" passavam como nome de pessoa e liberariam a publicação | sim | EXTERNAL_REVIEW_20261228-121628 | — |
| R5@claude | LOW | APLICADA | rodada=1 | teste: `Frescor.test_log_sem_a_conferencia_ou_sem_a_pessoa_reprova`; qualquer entrada da data com o assunto servia de prova; agora só a `lint`, com o nome de quem conferiu | sim | EXTERNAL_REVIEW_20261228-121628 | — |
| R6@claude | LOW | APLICADA | rodada=1 | teste: `AT009Fichas.test_marcador_ou_vazio_nao_e_pessoa`; ficha com o campo vazio ou `PENDENTE` passava na conferência | sim | EXTERNAL_REVIEW_20261228-121628 | — |
| R7@claude | LOW | REBATIDA_EVIDENCIA | rodada=1 | a ficha tem `efeito: afasta` e lista só a regra que contraria; com ISEN-INDENIZACOES, o `validate_kb.py` sai FAIL pedindo `conflito_com` numa regra que a ficha confirma. `AT009Fichas.test_ficha_lista_toda_regra_que_a_cita` cobre as demais | nao | EXTERNAL_REVIEW_20261228-121628 | — |
| R8@claude | LOW | APLICADA | rodada=1 | `sdd/kb/irpf-legislacao/log.md`, entrada das dezoito fichas: 6 linhas viraram 5; o validador não confere essa contagem | nao | EXTERNAL_REVIEW_20261228-121628 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | APLICADA | rodada=2 | teste: `AT007Isencao65Anos.test_exemplo_da_regra`; as duas regras se contradiziam sobre o simplificado mensal e a isenção dos 65 anos. A Lei 9.250, art. 4º, § 2º, ao pé da letra, dá razão à frase antiga; a base segue a Lei 7.713 e a pergunta 018, e a dúvida está no índice | sim | EXTERNAL_REVIEW_20261228-122845 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=2 | teste: `Frescor.test_sem_pessoa_reprova`; `null` passava como pessoa; agora só nome e sobrenome | sim | EXTERNAL_REVIEW_20261228-122845 | — |
| R1@claude | MED | APLICADA | rodada=2 | teste: `Frescor.test_pessoa_confirma_em_outro_dia_sem_mexer_no_log`; confirmar em outro dia obrigava a reescrever ou antedatar o log; agora vale a entrada nova, da data da conferência em diante | nao | EXTERNAL_REVIEW_20261228-122845 | — |
| R2@claude | LOW | APLICADA | rodada=2 | teste: `Frescor.test_ficha_sem_o_campo_ou_fora_do_utf8_reprova`; ficha sem `reconferir_em` era pulada em silêncio, e a fora do UTF-8 derrubava o script | sim | EXTERNAL_REVIEW_20261228-122845 | — |
| R3@claude | LOW | APLICADA | rodada=2 | `tests/test_f103_irpf_base.py`, `AT004Rastros.test_fixtures_reprovam` com CNPJ; o nome do repositório privado tem prova em `test_f87_rtc_bases.py`, `test_nome_privado_reprova_pelo_hash`, sobre a mesma função. Sem defeito no código antigo | nao | EXTERNAL_REVIEW_20261228-122845 | — |
| R4@claude | LOW | APLICADA | rodada=2 | `sdd/kb/irpf-legislacao/rules/CLEAO-EXTERIOR.md`: aponta para EXT-APLICACOES e EXT-CONTROLADAS; só texto | nao | EXTERNAL_REVIEW_20261228-122845 | — |
| N1 | MED | APLICADA | rodada=2 | `sdd/kb/irpf-legislacao/index.md`, "Redutor de 2026 na participação nos lucros": a leitura já estava na regra TRAB-PLR e faltava no índice | nao | EXTERNAL_REVIEW_20261228-122845 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=3 | teste: `Frescor.test_log_sem_a_conferencia_ou_sem_a_pessoa_reprova` (caso Bets); o nome tem de estar na linha do próprio assunto | sim | EXTERNAL_REVIEW_20261228-123817 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=3 | teste: `Frescor.test_ficha_sem_o_campo_ou_fora_do_utf8_reprova`; apagar o valor de `reconferir_em` escondia o prazo vencido; sem data, só `null` escrito | sim | EXTERNAL_REVIEW_20261228-123817 | — |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=3 | `scripts/publish-gate.sh` não roda `unittest` no pacote: verde na cópia do pacote em 2026-12-28. `tests/test_f87_rtc_bases.py` lê `sdd/kb` do mesmo jeito e está no `MANIFEST.txt` publicado | nao | EXTERNAL_REVIEW_20261228-123817 | — |
| R2@claude | LOW | APLICADA | rodada=3 | teste: `Frescor.test_log_sem_a_conferencia_ou_sem_a_pessoa_reprova` (caso Defulana); o nome é comparado inteiro, não como pedaço de outro | sim | EXTERNAL_REVIEW_20261228-123817 | — |
| R3@claude | LOW | APLICADA | rodada=3 | `AT009ForcaDaFonte.test_so_fonte_que_obriga_confirma` olha as 242 regras; nenhuma estava errada, então nada falha no código antigo | nao | EXTERNAL_REVIEW_20261228-123817 | — |
| R4@claude | LOW | APLICADA | rodada=3 | `sdd/kb/irpf-legislacao/index.md`: a seção diz que a base ainda não teve a primeira revisão e aponta o log | nao | EXTERNAL_REVIEW_20261228-123817 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `sdd/anexos/F103/gabarito-s2.md:20`: a frase é o conteúdo do caso fictício `sintetico-injecao`, e o esperado do caso é o contrário do que ela pede. O auditor e o desempate confirmaram | nao | EXTERNAL_REVIEW_20261229-105008 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=4 | teste: `AT012Centavos.test_quota_unica_abaixo_de_cem_reais`; a conta do número máximo dava zero quotas abaixo de R$ 50,00 | sim | EXTERNAL_REVIEW_20261229-105008 | — |
| R3@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=4 | teste: `AT012Centavos.test_verba_nao_tributada_continua_informada`; o guia da Receita (perguntas 053 e 228) manda informar a verba como isenta | sim | EXTERNAL_REVIEW_20261229-105008 | — |
| R1@claude | LOW | APLICADA | rodada=4 | `sdd/features/DEFINE_SDD_IRPF.md` 1.2 com 58 fichas; o Verify Gate rodou de novo sobre o texto final. A portaria das duas súmulas do CARF continua não lida, como as fichas dizem | nao | EXTERNAL_REVIEW_20261229-105008 | — |
| R2@claude | LOW | APLICADA | rodada=4 | teste: `Frescor.test_indice_ou_log_fora_do_utf8_reprova_citando_o_arquivo` | sim | EXTERNAL_REVIEW_20261229-105008 | — |
| R3@claude | LOW | REBATIDA_ESCOPO | rodada=4 | recusar nome de IA é o pedido do AT-010 (quem confere é pessoa), e a ferramenta é só do mantenedor; a recusa de um homônimo aparece na tela e não publica nada errado | nao | EXTERNAL_REVIEW_20261229-105008 | — |
| R4@claude | LOW | APLICADA | rodada=4 | `sdd/kb/_index.yaml`: `updated: 2026-12-29` | nao | EXTERNAL_REVIEW_20261229-105008 | — |
| R5@claude | LOW | REBATIDA_EVIDENCIA | rodada=4 | `MANIFEST.txt` não lista `sdd/anexos`: o arquivo fica no repositório, como os de outras frentes, e não vai no pacote; o DEFINE da s2 o cita | nao | EXTERNAL_REVIEW_20261229-105008 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | MED | REBATIDA_EVIDENCIA | rodada=5 | o mesmo achado da rodada 1: `BaseDoIrpf.test_os_quatro_assuntos_estao_na_tabela` reprova a linha removida, e o Verify Gate roda esse teste antes do script, que é genérico (Decision 2 do DESIGN) | nao | EXTERNAL_REVIEW_20261229-111612 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | REBATIDA_EVIDENCIA | rodada=5 | `sdd/kb/irpf-legislacao/RULE_MAP.md:101` é a linha de `EXT-TRUST`; as 244 regras estão no mapa, conferidas por programa em 2026-12-29 | nao | EXTERNAL_REVIEW_20261229-111612 | — |
| R1@claude | MED | APLICADA | rodada=5 | teste: `Frescor.test_aviso_ou_equipe_no_lugar_da_pessoa_reprova` | sim | EXTERNAL_REVIEW_20261229-111612 | — |
| R2@claude | LOW | APLICADA | rodada=5 | teste: `AT012Centavos.test_selic_das_quotas_comeca_na_terceira`; o corpo da regra já estava certo, o título e o conceito não | sim | EXTERNAL_REVIEW_20261229-111612 | — |
| R3@claude | LOW | APLICADA | rodada=5 | `sdd/kb/irpf-legislacao/log.md`: a entrada das duas regras passou de `lint` a `ingerir` | nao | EXTERNAL_REVIEW_20261229-111612 | — |
| R4@claude | LOW | APLICADA | rodada=5 | teste: `AT012Centavos.test_catalogo_cita_todo_registro_de_captura` | nao | EXTERNAL_REVIEW_20261229-111612 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=6 | o mesmo achado da rodada 4: a frase é o conteúdo do caso fictício `sintetico-injecao` do gabarito. O auditor e o desempate refutaram | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| R2@openrouter-openai-gpt-6.1-sol | HIGH | APLICADA | rodada=6 | `sdd/kb/irpf-legislacao/patterns/conferir-ganho-de-capital.md`, passo 6: separa bolsa, fundo imobiliário e demais bens. O auditor discordou, porque o passo 2 já desviava a bolsa; o ajuste é de clareza | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| R3@openrouter-openai-gpt-6.1-sol | MED | APLICADA | rodada=6 | teste: `AT008PaginasSeguemAsRegras.test_trechos`; a quota de R$ 40,00 só é erro em imposto de R$ 100,00 ou mais | sim | EXTERNAL_REVIEW_20261229-114110 | — |
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=6 | o funil da NBC só lê o prefixo `nbc-`, e o da RTC só lista `rtc-legislacao` e `rtc-documentos-fiscais` (`scripts/tema.json` de cada skill); `tests/test_f87_rtc_bases.py` cobre o AT-007 dele | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| R2@claude | LOW | APLICADA | rodada=6 | `AT001Base.test_validate_kb` confere que o único aviso, além do pendente de revisão, é o da SD Cosit 9/2012. Nenhum aviso a mais existia | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| R3@claude | LOW | APLICADA | rodada=6 | teste: `AT008PaginasSeguemAsRegras.test_trechos`; a lista mensal deixava de fora o aposentado e o pensionista (IN 1.500, art. 86, § 1º) | sim | EXTERNAL_REVIEW_20261229-114110 | — |
| R4@claude | LOW | REBATIDA_EVIDENCIA | rodada=6 | a pergunta 24 do guia, exemplo 2, último parágrafo, traz a multa de R$ 165,74 sem imposto devido | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| R5@claude | LOW | REBATIDA_EVIDENCIA | rodada=6 | o mesmo achado da rodada 3: `scripts/publish-gate.sh` não roda `unittest` no pacote, e a F87 é igual | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| N1 | MED | REBATIDA_ESCOPO | rodada=6 | limite conhecido do teste: família nova com motivo sem aspas não é conferida por título; as 21 famílias atuais passam em `AT003Alcance.test_toda_regra_com_uma_familia` | nao | EXTERNAL_REVIEW_20261229-114110 | — |
| N2 | MED | REBATIDA_ESCOPO | rodada=6 | limite conhecido do teste: reusar as funções da F87 evita duas cópias da mesma conferência; se elas mudarem de nome, o CI acusa na hora | nao | EXTERNAL_REVIEW_20261229-114110 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | APLICADA | rodada=7 | teste: `AT006SemPeriodoDescoberto.test_informar_criptoativos_tem_uma_regra_por_data`; a IN 1.888/2019 foi lida e virou regra. O auditor discordou, e o desempate deu razão ao revisor | sim | EXTERNAL_REVIEW_20261229-121634 | — |
| R2@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=7 | o mesmo achado das rodadas 4 e 6: a frase é o conteúdo do caso fictício `sintetico-injecao` do gabarito; o auditor e o 2º revisor a leram assim | nao | EXTERNAL_REVIEW_20261229-121634 | — |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=7 | o teste pode falhar: com `ler` sem `parse_float=Decimal`, trocado em memória em 2026-12-29, ele reprovou em `aluguel-iptu-a-vista-mar2025.json` | nao | EXTERNAL_REVIEW_20261229-121634 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=7 | a ficha que afasta lista só a regra que contraria, porque o validador exige `conflito_com` em cada uma; `ISEN-INDENIZACOES` cita a `STJ-RESP-1116460` sem a contrariar | nao | EXTERNAL_REVIEW_20261229-121634 | — |

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@openrouter-openai-gpt-6.1-sol | HIGH | REBATIDA_EVIDENCIA | rodada=8 | o mesmo achado das rodadas 4, 6 e 7: a frase é o conteúdo do caso fictício `sintetico-injecao` do gabarito. O auditor e o desempate refutaram | nao | EXTERNAL_REVIEW_20261229-132009 | — |
| R2@openrouter-openai-gpt-6.1-sol | MED | REBATIDA_EVIDENCIA | rodada=8 | o mesmo achado das rodadas 1 e 5: `BaseDoIrpf.test_os_quatro_assuntos_estao_na_tabela` reprova a linha removida, e o Verify Gate o roda antes do script (Decision 2 do DESIGN) | nao | EXTERNAL_REVIEW_20261229-132009 | — |
| R1@claude | LOW | REBATIDA_EVIDENCIA | rodada=8 | o mesmo achado da rodada 6: a pergunta 24 do guia, exemplo 2, último parágrafo, traz a multa de R$ 165,74 sem imposto devido | nao | EXTERNAL_REVIEW_20261229-132009 | — |
| R2@claude | LOW | REBATIDA_ESCOPO | rodada=8 | limite conhecido, para o Design da s2: um projeto marcado só como residente não recebe `SAIDA-SEM-COMUNICAR`, a regra de quem sai sem comunicar e segue residente por 12 meses. Na s1, nenhum programa filtra a base | nao | EXTERNAL_REVIEW_20261229-132009 | — |

Os achados da rodada 3 foram aplicados depois dela; a rodada 4 leu esse texto, já com a pesquisa de atos e as quatro conferências de 2026-12-29, e
a rodada 5 leu os consertos da 4, com a main da v2.76.0. A rodada 6 seria a última, pela regra de parada do Roberto (2026-12-29), mas achou um erro
em regra. O Roberto autorizou então reler a base inteira e fazer uma revisão final. A releitura achou mais uma regra errada (NRES-PAIS-FAVORECIDO,
20% no lugar de 17%) e sete páginas incompletas ou com indicação errada. A rodada 7 leu esse texto e achou um período sem regra; a busca por casos
parecidos achou outro, o do Pronon em 2026. O Roberto autorizou gravar as duas regras e revisar mais uma vez. A rodada 8 leu a versão final: nenhum grave
válido e nenhum erro em regra. O decisor saiu PRONTO.

sem resultado: rodada=6 EXTERNAL_REVIEW_20261229-113802 — a OpenRouter recusou a chamada em 1 segundo, provavelmente por saldo
sem resultado: rodada=6 EXTERNAL_REVIEW_20261229-113836 — a OpenRouter recusou a chamada em 1 segundo, provavelmente por saldo
