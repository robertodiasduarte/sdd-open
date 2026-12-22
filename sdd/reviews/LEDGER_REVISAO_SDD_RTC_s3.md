# Ledger da revisão — SDD_RTC_s3

Revisão do DESIGN da s3 (as revisões NBC e RTC disparadas no fim da `sdd-define`): revisor codex (gpt-6.1-sol), 2º revisor claude, auditor openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN, no pipeline pedido pelo Roberto em 2026-12-21. O codex terminou em 24 s sem achados, o que não conta como revisão; os achados R são do 2º revisor.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN Decisions 2 e 3: as revisões são conferidas antes da linha Governança, e só a falta dela não para o Design — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | `scripts/motor_revisao.py:1275`: `achar_raiz` parte de `os.path.abspath`, que não resolve link; o link para outro projeto cai fora da raiz. Auditor: DISAGREE_CONCERN. O teste do AT-011 cobre o cenário | nao | EXTERNAL_REVIEW_20261221-163832 |
| R3@claude | MED | APLICADA | rodada=D1 | DESIGN Decision 5: sem o 3º argumento, a foto guarda antes todo relatório decidido do tema — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R4@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 3: a leitura cobre os mesmos casos da tabela da Decision 2 — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R5@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 2: busca só por bytes ASCII e, na dúvida, para — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R6@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 2: âncora exata, com teste nos dois leitores — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `.agents/skills/sdd-define/SKILL.md` tem 463 linhas e o passo 14 até 25 (488); `tests/test_conversa.py:86` reprova acima de 500 | nao | EXTERNAL_REVIEW_20261221-163832 |

Revisão do código do Build (passo 5c): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash. O auditor concordou com os 6 achados e trouxe o N1. Os 7 foram consertados, cada um com um teste da classe `RevisaoExterna1` que falha no código antigo (`sdd/reports/evidence/SDD_RTC_s3/REVISAO-1.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_r1_e_r3_os_textos` · a leitura sem `sdd/bin/` da `sdd-design`, da `sdd-ux-review` e da web da design também para quando a linha cita relatório que falta, não se lê ou não tem `**Resultado:**` fora de bloco de código | sim | EXTERNAL_REVIEW_20261221-172841 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_r2_resultado_so_dentro_de_cerca_nao_vale` · `revisoes-define.py` procura o `**Resultado:**` só fora de cerca | sim | EXTERNAL_REVIEW_20261221-172841 |
| N1 | HIGH | APLICADA | rodada=1 | teste: `test_n1_conferir_nao_le_relatorio_de_dentro_de_cerca` · `ler_relatorio` do motor lê o relatório com as linhas cercadas em branco (`sem_cercas`); gabaritos NBC 10/10 e RTC 14/14 | sim | EXTERNAL_REVIEW_20261221-172841 |
| R3 | MED | APLICADA | rodada=1 | teste: `test_r1_e_r3_os_textos` · o passo 7 da NBC e da RTC manda gravar a linha no N.A., no fora da jurisdição e no REVISADO com 0 achados, antes de terminar | sim | EXTERNAL_REVIEW_20261221-172841 |
| R4 | MED | APLICADA | rodada=1 | teste: `test_r4_alarme_so_ignora_as_linhas_conhecidas` · o alarme ignora só as 3 linhas fixas e as de `linhas_de_revisao` do `tema.json`; "Revisão API" conta | sim | EXTERNAL_REVIEW_20261221-172841 |
| R5 | MED | APLICADA | rodada=1 | teste: `test_r5_cita_a_copia_da_decisao_mesmo_com_outra_mais_nova` · o `--comparar` cita a cópia com o sha do relatório na foto; a mais nova só sem ela | sim | EXTERNAL_REVIEW_20261221-172841 |
| R6 | LOW | APLICADA | rodada=1 | teste: `test_r6_falha_na_segunda_copia_apaga_a_primeira` · `guardar_decididos` apaga as cópias desta chamada quando uma falha | nao | EXTERNAL_REVIEW_20261221-172841 |
revisor2: dispensado rodada=1 — sem superfície de risco

Rodada 2 sobre os consertos da rodada 1 (mesmo revisor e auditor, mesmos `--paths`). O auditor concordou com os 5 e não trouxe achado novo. Consertos com os testes da classe `RevisaoExterna2`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s3/REVISAO-2.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_r1_titulo_de_achado_em_dois_cerquilhas_nao_vale_como_zero_achados` · título de achado em `#` ou `##` é problema de forma na trava e no `conferir`, não seção | sim | EXTERNAL_REVIEW_20261221-180006 |
| R2 | HIGH | APLICADA | rodada=2 | teste: `test_r2_e_r4_a_leitura_manual` · a leitura sem `sdd/bin/` confere o valor do Resultado, a seção `## Achados` e a forma dos títulos, na design, na ux e na web | sim | EXTERNAL_REVIEW_20261221-180006 |
| R3 | MED | APLICADA | rodada=2 | teste: `test_r3_registrar_nao_troca_a_decisao_do_exemplo_cercado` · `trocar_decisao` pula as cercas, como o `ler_relatorio` | sim | EXTERNAL_REVIEW_20261221-180006 |
| R4 | MED | APLICADA | rodada=2 | teste: `test_r2_e_r4_a_leitura_manual` · a leitura manual aceita o adiamento sem motivo do relatório NBC antigo, como a trava | nao | EXTERNAL_REVIEW_20261221-180006 |
| R5 | MED | APLICADA | rodada=2 | teste: `test_r5_seguir_so_avisa_no_define_sem_linha_se_o_leitor_quebra` · o `seguir` só para com o leitor quebrado se o DEFINE tem a linha; sem ela, avisa, como o `verify-gate.sh` | nao | EXTERNAL_REVIEW_20261221-180006 |
revisor2: dispensado rodada=2 — sem superfície de risco

Rodada 3 sobre os consertos da rodada 2 (mesmo revisor e auditor, mesmos `--paths`). O auditor rebateu o R1 e concordou com o R2; o desempate (claude) julgou o R1 procedente pela Decision 2 do DESIGN ("qualquer valor | existe, mas fora da forma | 5"). Consertos com os testes da classe `RevisaoExterna3`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s3/REVISAO-3.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=3 | teste: `test_r1_a_leitura_manual_confere_a_forma_de_todo_relatorio` · a leitura sem `sdd/bin/` confere a forma de todo relatório da feature, também com a linha `N.A.` ou `dispensada`, como a trava | sim | EXTERNAL_REVIEW_20261221-182247 |
| R2 | MED | APLICADA | rodada=3 | teste: `test_r2_data_e_hora_que_nao_existem_nao_valem` · a trava e o `conferir` recusam data e hora que não existem (`quando_valido`) | sim | EXTERNAL_REVIEW_20261221-182247 |
revisor2: dispensado rodada=3 — sem superfície de risco

Rodada 4, depois do teto de 3 (D4: o Roberto escolheu mais 1 rodada; na 4ª, com achados graves, escolheu consertar e rodar a 5ª). O auditor concordou com os 3 e trouxe N1 e N2. Na conferência lendo o texto, a lista de remendos virou uma lista completa, a mesma nas 3 leituras, item a item igual ao `revisoes-define.py`. Testes da classe `RevisaoExterna4`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s3/REVISAO-4.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=4 | teste: `test_r1_relatorio_revisado_cortado_depois_de_achados_nao_vale` · REVISADO sem a seção `## Vereditos por AT` (a última) é relatório cortado na trava; o motor já exigia | sim | EXTERNAL_REVIEW_20261222-055908 |
| R2 | HIGH | APLICADA | rodada=4 | teste: `test_r2_decisao_depois_de_um_titulo_de_primeiro_nivel_nao_e_do_achado` · título `#` fecha a seção e o achado na trava, no `secoes` e no `trocar_decisao` do motor | sim | EXTERNAL_REVIEW_20261222-055908 |
| R3 | HIGH | APLICADA | rodada=4 | teste: `test_r3_n1_n2_a_mesma_lista_completa_nas_3_leituras` · a leitura manual pede a `Leitura escolhida` no conflito aplicado | sim | EXTERNAL_REVIEW_20261222-055908 |
| N1 | MED | APLICADA | rodada=4 | teste: `test_r3_n1_n2_a_mesma_lista_completa_nas_3_leituras` · a leitura manual pede data e hora em UTC que existam | sim | EXTERNAL_REVIEW_20261222-055908 |
| N2 | MED | APLICADA | rodada=4 | teste: `test_r3_n1_n2_a_mesma_lista_completa_nas_3_leituras` · a leitura manual trata REVISADO sem `## Vereditos por AT` como relatório cortado | sim | EXTERNAL_REVIEW_20261222-055908 |
revisor2: dispensado rodada=4 — sem superfície de risco

Rodada 5 sobre os consertos da rodada 4 (o Roberto escolheu consertar e rodar a 5ª). Sem achado grave do revisor. O auditor rebateu os 2 médios, sem razão (o código mostra os 2), e trouxe N1 e N2, rebatidos com o código. Consertos com os testes da classe `RevisaoExterna5`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s3/REVISAO-5.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=5 | teste: `test_r1_titulo_de_primeiro_nivel_fecha_o_technical_context_no_alarme` · em `sem_linhas_de_revisao`, um título `#` fecha o Technical Context; o auditor disse que só a tabela dele conta, mas `secao` seguia verdadeiro depois do `# Anexo` | sim | EXTERNAL_REVIEW_20261222-063104 |
| R2 | MED | APLICADA | rodada=5 | teste: `test_r2_copia_citada_trocada_por_link_quebrado_reprova` · `copias_guardadas` só lista cópia que se lê; o auditor disse que `ler(c)` reprovaria, mas com a linha citada o código só comparava o nome | sim | EXTERNAL_REVIEW_20261222-063104 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | `scripts/motor_revisao.py:26` reconfigura stdout e stderr para UTF-8 com `newline="\n"` ao carregar; `test_at001_saida_em_cp1252_e_crlf` roda o `alarme` com `PYTHONIOENCODING=cp1252` e lê a última linha `RESULTADO:` | nao | EXTERNAL_REVIEW_20261222-063104 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=5 | `ler_relatorio` só é chamado pelo `conferir` (`scripts/motor_revisao.py:1056`), que reprova o tipo misturado (Decision 4), e pelo `registrar` (:2794), que grava decisão também em relatório NBC antigo, válido pelo AT-009; nenhum caminho aceita relatório sem o `conferir` | nao | EXTERNAL_REVIEW_20261222-063104 |
revisor2: dispensado rodada=5 — sem superfície de risco
