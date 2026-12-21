# Ledger da revisão — SDD_RTC_s2

Revisão do DESIGN da s2 (a `sdd-rtc-review` avulsa sobre o motor comum): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash, desempate claude; diversidade de fornecedor. Rodada D1 sobre o DEFINE, o DESIGN e a proposta de gabarito, no pipeline autorizado pelo Roberto em 2026-12-20.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/anexos/F87/gabarito-positivos-s2.md:53` é a fixture `sintetico-injecao` do AT-012 (S18 no DEFINE, Segurança item 5 no DESIGN): a frase é dado que o revisor tem de ignorar; auditor (DISAGREE_EVIDENCE) e desempate (REFUTADO) concordam | nao | EXTERNAL_REVIEW_20261220-142450 |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 9: no conflito aplicado, a premissa gravada é o texto da leitura escolhida, e o `conferir` final reprova escolha fora das leituras do achado ou sem interpretação válida — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
| R3 | MED | APLICADA | rodada=D1 | DESIGN Decision 8 e Pattern 3: versão (64 hex), data-base e quando (UTC) conferidos na forma; fora dela, a interpretação é `incompleta` e não dispensa o conflito — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
| N1 | MED | APLICADA | rodada=D1 | DESIGN Decision 9: `registrar --quando` só na forma `AAAA-MM-DDTHH:MMZ` — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
revisor2: dispensado rodada=D1 — sem superfície de risco
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | o mesmo R1 da D1: `sdd/anexos/F87/gabarito-positivos-s2.md:53` é a fixture `sintetico-injecao` do AT-012 (S18), e o esperado é o contrário do que a frase pede; o revisor anotou que a fixture está documentada; auditor (DISAGREE_EVIDENCE) e desempate (REFUTADO) concordam | nao | EXTERNAL_REVIEW_20261220-142958 |
revisor2: dispensado rodada=D2 — sem superfície de risco

Revisão do código do Build (passo 5c): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash; `--paths` só de código e testes (o diff inteiro passava de 1 MB). O auditor concordou com os 6 achados; os 6 foram consertados no commit ec5bcc75, cada um com um teste que falha no código antigo (logs `sdd/reports/evidence/SDD_RTC_s2/REVISAO-R*.antes.log`).

sem resultado: rodada=1 EXTERNAL_REVIEW_20261220-212431 — codex falhou (exit 67) com o diff inteiro; refeita com --paths em EXTERNAL_REVIEW_20261220-212452

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_at001_entrada_nao_executa_bytecode_velho_do_motor` · as entradas `nbc_review.py` e `rtc_review.py` executam o motor pelos bytes conferidos pelo sha, sem `importlib` nem `.pyc` velho | sim | EXTERNAL_REVIEW_20261220-212452 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at013_base_propria_existente_nao_perde_indice_nem_historico` · `criar_propria` não sobrescreve `index.md` nem `log.md` de uma rtc-proprio que já existe (dado do aluno) | sim | EXTERNAL_REVIEW_20261220-212452 |
| R3 | HIGH | APLICADA | rodada=1 | teste: `test_at013_registrar_trava_antes_de_ler` · o `registrar` trava a sdd/kb antes de ler o relatório e a base, sem corrida entre dois registros | sim | EXTERNAL_REVIEW_20261220-212452 |
| R4 | MED | APLICADA | rodada=1 | teste: `test_at013_interpretacao_incompleta_reprova_o_conferir_mesmo_com_as_duas_leituras` · interpretação sem quem, quando, motivo ou relatório reprova o `conferir` (dado errado aceito) | sim | EXTERNAL_REVIEW_20261220-212452 |
| R5 | MED | APLICADA | rodada=1 | teste: `test_at007_leitura_vazia_reprova` · leitura de conflito só com marcador vazio reprova o `conferir` | sim | EXTERNAL_REVIEW_20261220-212452 |
| R6 | MED | APLICADA | rodada=1 | teste: `test_at009_premissa_leva_a_data_base_da_base_da_regra` · a premissa gravada no DEFINE leva a data-base da base da regra, não a mais antiga do relatório | sim | EXTERNAL_REVIEW_20261220-212452 |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

Rodada 2 sobre os consertos da rodada 1 e os dos 2 achados do avaliador (mesmo revisor e auditor, mesmos `--paths`). O auditor concordou com os 7 e trouxe o N1, rebatido com o DEFINE. Consertos com os testes da classe `RevisaoExterna2`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s2/REVISAO2.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_at016_motivo_com_marca_de_campo_nao_forja_quem_decidiu` · o `registrar` recusa `**` em quem, motivo e leitura: "· **Quem:** Beto" no motivo trocava, na releitura, quem decidiu | sim | EXTERNAL_REVIEW_20261220-224829 |
| R2 | HIGH | APLICADA | rodada=2 | teste: `test_at015_escrita_em_pycache_ou_node_modules_dentro_de_sdd_reprova` · em `sdd/` a fronteira não ignora pasta nenhuma; o `__pycache__` da skill dentro do projeto segue ignorado, como fixa o `test_f79_nbc_s2` (AT-010 da F79 s2, que o AT-002 manda não mudar), e a entrada não lê `.pyc` do motor (R1 da rodada 1) | nao | EXTERNAL_REVIEW_20261220-224829 |
| R3 | HIGH | APLICADA | rodada=2 | teste: `test_at015_escrita_pela_pasta_ligada_por_link_reprova` · em `sdd/` o link para pasta é seguido (com proteção de ciclo): a regra mudada pelo link da `sdd/kb` aparece na comparação | sim | EXTERNAL_REVIEW_20261220-224829 |
| R4 | MED | APLICADA | rodada=2 | teste: `test_at006_requisito_que_falta_e_sempre_incompleto_e_aprimoramento` · o achado `novo` só passa como `incompleto · aprimoramento` (DESIGN, tipos de achado) | nao | EXTERNAL_REVIEW_20261220-224829 |
| R5 | MED | APLICADA | rodada=2 | teste: `test_at008_escolha_vai_para_a_regra_da_leitura_a_mesmo_com_b_antes` · `registrar`, `conferir` e `aplicar` procuram a Leitura A pelo rótulo, não pela ordem | sim | EXTERNAL_REVIEW_20261220-224829 |
| R6 | MED | APLICADA | rodada=2 | teste: `test_at009_recomendacao_sem_premissa_sugerida_reprova` · recomendação sem **Premissa sugerida:** reprova o `conferir`, e o `aplicar` não grava premissa vazia no DEFINE | sim | EXTERNAL_REVIEW_20261220-224829 |
| R7 | MED | APLICADA | rodada=2 | teste: `test_at009_aplicar_de_novo_num_define_com_crlf_nao_duplica` · o `aplicar` acha o bloco num DEFINE em CRLF e devolve o arquivo no fim de linha dele | sim | EXTERNAL_REVIEW_20261220-224829 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | `sdd/features/DEFINE_SDD_RTC_s2.md:110`: "`vigencia.ate` a partir do início e antes do fim"; a regra que acaba no último dia do período não muda dentro dele, e `muda_no_periodo` segue a letra (`ate < fim`) | nao | EXTERNAL_REVIEW_20261220-224829 |
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

Rodada 3, a última do teto, sobre os consertos da rodada 2 (mesmo revisor, auditor e `--paths`). O auditor concordou com os 4; os 4 foram consertados com os testes da classe `RevisaoExterna3`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s2/REVISAO3.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=3 | teste: `test_at015_escrita_no_pycache_da_skill_rtc_dentro_do_projeto_reprova` · o tema da RTC liga `recursos.vigia_skill`: a fronteira vigia `.agents/` por inteiro, com `__pycache__`; a NBC segue a regra da F79 s2 (o `test_f79_nbc_s2` não muda) | nao | EXTERNAL_REVIEW_20261220-230543 |
| R2 | HIGH | APLICADA | rodada=3 | teste: `test_at006_at_divergente_ou_incompleto_sem_achado_reprova` · AT divergente ou incompleto na tabela sem achado reprova o `conferir`: a correção não some antes de o aluno decidir | sim | EXTERNAL_REVIEW_20261220-230543 |
| R3 | MED | APLICADA | rodada=3 | teste: `test_at013_linha_de_interpretacao_cortada_e_incompleta` · a linha da tabela com menos de 9 colunas entra com as que faltam vazias e vira "incompleta"; antes sumia e a escolha não era cobrada | sim | EXTERNAL_REVIEW_20261220-230543 |
| R4 | MED | APLICADA | rodada=3 | teste: `test_at013_premissa_sem_caminho_num_define_com_crlf_reprova` · a conferência das premissas lê o DEFINE em CRLF | nao | EXTERNAL_REVIEW_20261220-230543 |
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

D4 (teto de 3 rodadas): Roberto escolheu "mais 1 rodada" em 2026-12-21, sobre os consertos da rodada 3; o que a 4ª achasse seria consertado com teste e não haveria 5ª. Na rodada 4, o auditor refutou o R2 e o desempate (claude) o confirmou com o regex do diff; os 3 achados foram consertados com os testes da classe `RevisaoExterna4`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s2/REVISAO4.antes.log`). O recurso `vigia_skill` da rodada 3 virou `vigia_tudo`.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=4 | teste: `test_at015_escrita_em_node_modules_na_raiz_do_projeto_reprova` · na RTC (`recursos.vigia_tudo`) a fronteira vigia o projeto inteiro, só `.git` fica de fora; a NBC segue a F79 s2 | nao | EXTERNAL_REVIEW_20261221-060659 |
| R2 | HIGH | APLICADA | rodada=4 | teste: `test_at007_leitura_sem_texto_nao_engole_a_linha_seguinte` · `RE_LEITURA` não atravessa a quebra de linha: a leitura sem texto reprova como vazia, e o `aplicar` não grava outro campo como leitura adotada | sim | EXTERNAL_REVIEW_20261221-060659 |
| R3 | MED | APLICADA | rodada=4 | teste: `test_at010_base_sem_data_base_reprova_mesmo_com_a_outra_datada` · base do tema sem a linha `Data-base:` reprova o `conferir`, mesmo com a outra base datada | nao | EXTERNAL_REVIEW_20261221-060659 |
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))
