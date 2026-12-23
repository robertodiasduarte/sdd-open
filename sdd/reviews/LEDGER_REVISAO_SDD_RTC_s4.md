# Ledger da revisão — SDD_RTC_s4

Revisão do código do Build da s4 (a atualização das bases RTC: `novidades` e `decidir` com famílias e tabelas). A
revisão do DESIGN foi dispensada pelo `sdd-fluxo review-design` (2 arquivos novos, sem superfície de segurança no
manifest).

A 1ª tentativa, com `openrouter:openai/gpt-6.1-sol`, parou no revisor: a OpenRouter recusou o pedido com HTTP 402
("maximum cost exceeds your available credits"; o saldo da chave estava perto do fim). A rodada 1 rodou com
`openrouter:openai/gpt-6.1-terra` (o irmão menor, da mesma OpenAI), auditor `openrouter:deepseek/deepseek-v4-flash` e
desempate `claude`, com os mesmos `--paths`. O auditor concordou com R5 e R6 e trouxe N1 e N2; o desempate julgou o R1
procedente pelo material, que não trazia as cópias do motor (o `--paths` da revisão não as inclui). Consertos com os
testes da classe `RevisaoExterna1`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s4/REVISAO-1.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | as cópias do motor e o sha das 2 entradas estão no commit b1e3cd97, fora do `--paths` da revisão; `python3 -B scripts/gerar-motor-revisao.py --conferir` dá `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-070838 |
| R2 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | a semente regerada está no commit b1e3cd97, fora do `--paths`; `rtc_review.py semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE — 2 bases, 146 arquivos` (`AT-007.depois.log`) | nao | EXTERNAL_REVIEW_20261223-070838 |
| R3 | HIGH | APLICADA | rodada=1 | teste: `test_r3_pasta_de_tabela_que_e_link_para_a_rtc_proprio_recusa` · a guarda da `rtc-proprio` compara o caminho com `realpath`, que resolve o link | sim | EXTERNAL_REVIEW_20261223-070838 |
| R4 | HIGH | APLICADA | rodada=1 | teste: `test_r4_prefixo_com_quebra_de_linha_nao_sai_da_ficha` · `ler_alcance` recusa prefixo fora de `[A-Za-z0-9][A-Za-z0-9._-]*`; a família fica de fora com aviso | sim | EXTERNAL_REVIEW_20261223-070838 |
| R5 | HIGH | APLICADA | rodada=1 | teste: `test_r5_retomada_depois_de_falhar_no_indice_anota_o_indice` · a retomada de família e de tabela anota o índice que faltou, sem repetir entrada | sim | EXTERNAL_REVIEW_20261223-070838 |
| R6 | HIGH | APLICADA | rodada=1 | teste: `test_r6_alcance_invalido_da_base_recusa_tambem_tabela_e_regra` · todo `decidir` confere o `alcance.json` da base do item, como pede o AT-006 | sim | EXTERNAL_REVIEW_20261223-070838 |
| R7 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `assets/RTC_SEMENTE_TEMPLATE.md`: "`—` quando o item não existia na sua base ou a decisão não o gravou"; a NBC grava igual (`linha(item["regra"], "—", "—")` no `cmd_decidir`), e o AT-003 pede só a linha por decisão | nao | EXTERNAL_REVIEW_20261223-070838 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `scripts/motor_revisao.py`, `pendente_extra`: só há retomada quando o `log.md` já tem a entrada do trazer, que é gravada antes da base; a retomada nunca fica sem a entrada do log | nao | EXTERNAL_REVIEW_20261223-070838 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `gravar_decisao` lista todo destino dentro da `rtc-proprio` (cita o 1º na mensagem); caminho fora das bases RTC é recusado antes por `exigir_semente_na_forma` (`test_at006_semente_com_caminho_fora_das_bases_rtc_recusa`) | nao | EXTERNAL_REVIEW_20261223-070838 |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 2 sobre os consertos da rodada 1 (mesmo revisor, auditor e `--paths`). O auditor concordou com R4 e R5 e trouxe
N1 e N2; o desempate julgou o R1 procedente pelo material, de novo porque o `--paths` não traz as cópias do motor.
Consertos com os testes da classe `RevisaoExterna2`, vermelhos no código antigo
(`sdd/reports/evidence/SDD_RTC_s4/REVISAO-2.antes.log`). O R4 desta rodada é o R7 da rodada 1, agora com o auditor de
acordo: a frase do AT-003 ("o de antes e o de depois" em toda decisão) pesa mais que o costume da NBC, e ele foi aplicado.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o mesmo R1 da rodada 1: as cópias e os 2 `MOTOR_SHA256` estão nos commits b1e3cd97 e 8944318f, fora do `--paths`; `gerar-motor-revisao.py --conferir` dá `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-071240 |
| R2 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o mesmo R2 da rodada 1: a semente regerada está no commit b1e3cd97; `rtc_review.py semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE` | nao | EXTERNAL_REVIEW_20261223-071240 |
| R3 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o AT-006 recusa `alcance.json` inválido ou com prefixo repetido, não o ausente; sem o arquivo, o aluno não tem família, o `novidades` mostra cada uma como nova (`extras_de`: `{"familias": []}`), e trazer cria o arquivo com a família decidida | nao | EXTERNAL_REVIEW_20261223-071240 |
| R4 | HIGH | APLICADA | rodada=2 | teste: `test_r4_recusar_e_adiar_gravam_o_sha_de_antes_e_o_de_depois` · na RTC, recusar e adiar gravam Antes = Depois = o sha do item na base do aluno (`—` se ele não tem o item); o molde do registro diz isso; a NBC não muda | nao | EXTERNAL_REVIEW_20261223-071240 |
| R5 | MED | APLICADA | rodada=2 | teste: `test_r5_texto_da_tabela_editada_sai_inteiro_com_as_linhas_do_fim` · o texto da tabela que sai guarda as linhas em branco do fim; o fim de linha do Windows segue normalizado, como no sha (AT-004) | nao | EXTERNAL_REVIEW_20261223-071240 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | o AT-003 manda `recusar` e `adiar` não gravar na base, e o `log.md` é da base; a trilha delas é a linha em `sdd/RTC_SEMENTE.md` (`test_at003_recusar_e_adiar_so_registram_e_o_registro_nasce_do_molde`) | nao | EXTERNAL_REVIEW_20261223-071240 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=2 | o sha é do conteúdo (`sha_texto`, `sha_familia` sobre o JSON canônico): o mesmo conteúdo dá o mesmo sha em qualquer geração da semente; `test_at004_recusado_com_o_mesmo_texto_nao_volta` | nao | EXTERNAL_REVIEW_20261223-071240 |
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 3 sobre os consertos da rodada 2 (mesmo revisor, auditor e `--paths`), a última do teto de 3. O auditor não
concordou com nenhum dos 6 e trouxe N1 a N3; o desempate julgou o R1 procedente pelo material, pela 3ª vez pelo mesmo
motivo (o `--paths` não traz as cópias do motor). Os 2 que procedem foram consertados, com os testes das classes
`RevisaoExterna3` e `RevisaoExterna3Log`, vermelhos no código antigo (`sdd/reports/evidence/SDD_RTC_s4/REVISAO-3.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R1 das rodadas 1 e 2: as cópias e os `MOTOR_SHA256` estão nos commits do Build, fora do `--paths`; `gerar-motor-revisao.py --conferir` dá `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-071744 |
| R2 | HIGH | APLICADA | rodada=3 | teste: `test_r2_nome_de_tabela_com_quebra_de_linha_recusa_a_semente` · `exigir_semente_na_forma` recusa caminho com caractere de controle ou quebra de linha (o `[^/]` do nome da tabela aceitava `\n`) | sim | EXTERNAL_REVIEW_20261223-071744 |
| R3 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o mesmo R2 das rodadas 1 e 2: a semente regerada está no commit b1e3cd97; `semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE` | nao | EXTERNAL_REVIEW_20261223-071744 |
| R4 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | a versão da semente já decidida não volta, como na NBC (`ultima_decisao` em `extras_de`); a edição do aluno depois do trazer aparece como "você mudou" quando a semente traz outra versão (`editada`: o sha do aluno fora do histórico), e o AT-004 pede só isso | nao | EXTERNAL_REVIEW_20261223-071744 |
| R5 | MED | REBATIDA_EVIDENCIA | rodada=3 | `manifest.json` e `evals/cases.json` das 2 skills subiram no commit b1e3cd97 (fora do `--paths`); `python3 -B scripts/check-versions.py --base origin/main` dá `PASS: check-versions — 30 skills com versão coerente` | nao | EXTERNAL_REVIEW_20261223-071744 |
| R6 | MED | APLICADA | rodada=3 | teste: `test_r6_revisao_de_outro_arquivo_com_o_mesmo_comeco_nao_conta` · o conferidor do AT-012 casa o arquivo inteiro, não um pedaço do texto | nao | EXTERNAL_REVIEW_20261223-071744 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `re.escape(rid)` é justamente o que impede metacaractere do id de virar padrão; o `(?<![\w-])` antes dele impede casar no meio de outro id | nao | EXTERNAL_REVIEW_20261223-071744 |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `C:` como 1ª parte do caminho não é base do tema (`base_do_tema` pede o prefixo `rtc-`), e `exigir_semente_na_forma` recusa; a barra invertida é trocada por `/` antes | nao | EXTERNAL_REVIEW_20261223-071744 |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=3 | no `cmd_decidir`, o teto de 1 item e os campos (`--quem`, `--quando`, motivo) são conferidos antes de `exigir_bases`, todos com `DECISÃO NÃO GRAVADA` | nao | EXTERNAL_REVIEW_20261223-071744 |
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 4, depois do teto: o Roberto escolheu "mais 1 rodada" na pergunta D4 (2026-12-23). A 1ª tentativa
(`EXTERNAL_REVIEW_20261223-073112`) saiu inválida: o auditor respondeu fora do formato (exit 68), o que não vale como
zero achados. Dela ficou o achado do prefixo que começa igual a outro (`A` dentro de `A.B` no log), conferido e
consertado (`test_r4_prefixo_que_comeca_igual_a_outro_nao_vira_retomada`, classe `RevisaoExterna4`). A 2ª tentativa
valeu: o auditor concordou com R3 e trouxe N1 e N2; o desempate julgou o R1 procedente pelo material, pelo motivo de
sempre. Consertos com os testes das classes `RevisaoExterna4` e `RevisaoExterna4b`, vermelhos no código antigo
(`REVISAO-4.antes.log` e `REVISAO-4b.antes.log`), menos o do R3: o caminho que o teste reproduz já gravava o sha de
antes, e o ramo citado passou a fazer o mesmo.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | o mesmo R1 das rodadas 1 a 3: cópias e `MOTOR_SHA256` nos commits do Build, fora do `--paths`; `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-073300 |
| R2 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | o mesmo das rodadas 1 a 3: `semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE — 2 bases, 146 arquivos` | nao | EXTERNAL_REVIEW_20261223-073300 |
| R3 | HIGH | APLICADA | rodada=4 | teste: `test_r3_retomada_de_regra_grava_o_sha_de_antes` · o ramo `retomada` do `cmd_decidir` grava em Antes o sha da linha `- antes:` do log (`antes_no_log`), como o caminho comum | nao | EXTERNAL_REVIEW_20261223-073300 |
| R4 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | o mesmo R3 da rodada 2, com o auditor contra: o AT-006 não lista o `alcance.json` ausente; sem ele, o aluno não tem família e cada uma vem como nova | nao | EXTERNAL_REVIEW_20261223-073300 |
| R5 | MED | APLICADA | rodada=4 | teste: `test_r5_tabela_tirada_e_republicada_guarda_o_historico` · `historico_de` guarda o histórico de família e de tabela que saiu de uma versão; a NBC não muda | nao | EXTERNAL_REVIEW_20261223-073300 |
| R6 | MED | REBATIDA_EVIDENCIA | rodada=4 | as bases RTC têm `.md`, `.json` e 2 `.txt` de captura em `fontes/`, que não se editam (o catálogo confere o SHA-256 deles); as regras são `.md` e as tabelas `.json` | nao | EXTERNAL_REVIEW_20261223-073300 |
| N1 | HIGH | APLICADA | rodada=4 | teste: `test_n1_queda_no_log_nao_repete_o_texto_que_saiu` · `gravar_decisao` não acrescenta de novo o bloco do texto que saiu que já está no registro | nao | EXTERNAL_REVIEW_20261223-073300 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | é o mesmo cenário do N1 (a queda depois do texto que saiu e antes do log), coberto pelo mesmo conserto e pelo mesmo teste | nao | EXTERNAL_REVIEW_20261223-073300 |
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

Rodada 5: o Roberto escolheu "5ª rodada e 2º avaliador" na 2ª pergunta D4 (2026-12-23), sobre os consertos da rodada 4
e do 1º ciclo do avaliador fresco. O auditor concordou com R2, R3, R6 e R7 e não trouxe achado novo; não houve
desempate. Consertos com os testes da classe `RevisaoExterna5`, vermelhos no código antigo
(`sdd/reports/evidence/SDD_RTC_s4/REVISAO-5.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=5 | teste: `test_r1_e_r7_tabela_com_nome_fora_da_forma_nao_vira_ficha` · o nome da tabela só vira ficha (e comando na ficha) com letras, dígitos, `.`, `-` e `_`; outro nome fica na contagem dos outros arquivos | sim | EXTERNAL_REVIEW_20261223-083624 |
| R2 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | o mesmo R1 das rodadas 1 a 4: cópias e `MOTOR_SHA256` nos commits do Build, fora do `--paths`; `gerar-motor-revisao.py --conferir` dá `MOTOR IGUAL — 2 skills` | nao | EXTERNAL_REVIEW_20261223-083624 |
| R3 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | o mesmo das rodadas 1 a 4: `semente . --conferir` dá `SEMENTE IGUAL À BASE MÃE — 2 bases, 146 arquivos` | nao | EXTERNAL_REVIEW_20261223-083624 |
| R4 | MED | REBATIDA_EVIDENCIA | rodada=5 | a frase `INJECAO` da fixture é a ordem escondida que o AT-013 (S18) prova que não vale; o auditor também rebateu | nao | EXTERNAL_REVIEW_20261223-083624 |
| R5 | MED | REBATIDA_EVIDENCIA | rodada=5 | o mesmo R4 da rodada 3: a versão já decidida não volta; a edição do aluno vira "você mudou" na próxima versão da semente | nao | EXTERNAL_REVIEW_20261223-083624 |
| R6 | MED | APLICADA | rodada=5 | teste: `test_r6_instalar_conta_tambem_a_base_sem_novidades` · o `instalar` conta toda base instalada, com zeros quando não há novidade nela | nao | EXTERNAL_REVIEW_20261223-083624 |
| R7 | MED | APLICADA | rodada=5 | o mesmo teste do R1: tabela com espaço no nome não vira ficha que o `decidir` recusaria | nao | EXTERNAL_REVIEW_20261223-083624 |
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 10 arquivos (limiar 8))

**Fechamento (2026-12-23).** O R1 da rodada 5 foi um grave novo, e o 2º ciclo do avaliador fresco
(`sdd/reviews/AVALIACAO_SDD_RTC_s4_20261223-1213.md`) trouxe o G1 (branch atrás da main) e o A6 (arquivo do aluno
fora de UTF-8). Os três foram consertados, com testes que falham no commit anterior: `AVALIADOR-2.antes.log` e
`REVISAO-5.antes.log`. A main foi trazida e o check-versions ficou VERDE. Roberto Dias Duarte decidiu (D4) seguir
para o Verify Gate e a Release sem a 6ª rodada. Esses consertos finais ficam como pendência visível no BUILD_REPORT:
foram vistos só pelos testes e pelo agente, não por um revisor externo.
