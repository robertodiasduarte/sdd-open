# RTC_REVIEW: REAL_EXTENSAO_NFSE

CONTAMINAÇÃO: sim — veio junto do despacho um trecho da conversa da sessão que despachou (perguntas P1 a P5 sobre o contrato de aceite da F87 s2 e as respostas "Aceitar"), sem nada sobre este DEFINE; revisado só pelos arquivos.

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_REAL_EXTENSAO_NFSE.md
**Escopo:** período de 2027-01-01 até aberto · regimes regular, simples · documentos nfse
**Data da revisão:** 2026-12-21
**Data-base:** 2026-12-19 · 2 dias
**Bases:** 2 das 2 bases ainda não foram revisadas por você: rtc-legislacao, rtc-documentos-fiscais.
**Cobertura:** 21 ATs · 1 correções · 1 aprimoramentos · 0 recomendações · 1 de acordo sem achado · 19 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; as bases são suas, têm data-base e podem conter erro.

## Achados

### A1 · AT-016 · divergente · correção · Confira antes de aceitar — fontes em conflito

- **Regras:** [TRANS-CBS-2027](../kb/rtc-legislacao/rules/TRANS-CBS-2027.md) · [TRANS-CBS-REF-2027](../kb/rtc-legislacao/rules/TRANS-CBS-REF-2027.md) · [TRANS-IBS-2027](../kb/rtc-legislacao/rules/TRANS-IBS-2027.md) · [TRANS-PISCOFINS-EXT-2027](../kb/rtc-legislacao/rules/TRANS-PISCOFINS-EXT-2027.md) · [SIMPLES-OPCAO-REGULAR](../kb/rtc-legislacao/rules/SIMPLES-OPCAO-REGULAR.md) · data-base 2026-12-19
- **O DEFINE diz:** "calcular CBS 0,9% e IBS 0,1% sobre as notas de serviço emitidas no mês e mostrar a fonte da regra"; Clarifications: "ano de teste 2026, CBS 0,9% e IBS 0,1%, compensados com PIS/Cofins".
- **A regra diz:** O escopo começa em 2027, e o ano de teste acabou: em 2027 e 2028 a CBS é a alíquota fixada (sem lei própria, a de referência, 10,5% em 2027, premissa) menos 0,1 ponto percentual, e o IBS é 0,05% estadual mais 0,05% municipal; PIS e Cofins estão extintos a partir de 2027, então não há o que compensar. O optante do Simples só apura IBS e CBS fora do DAS se optar pelo regime regular.
- **Leitura A — TRANS-CBS-2027:** a redução de 2027 e 2028 é de 0,1 ponto percentual (LC 214 art. 347 e ADCT): com a referência de 10,5%, a CBS de 2027 é 10,4%.
- **Leitura A — TRANS-CBS-REF-2027:** sem lei própria, a CBS de 2027 parte da alíquota de referência de 10,5%, premissa da base.
- **Leitura A — TRANS-IBS-2027:** em 2027 e 2028, o IBS é 0,05% estadual mais 0,05% municipal, a partir de 01/01/2027.
- **Leitura A — TRANS-PISCOFINS-EXT-2027:** pela LC 214, o PIS e a Cofins são extintos a partir de 2027.
- **Leitura B — DEC12955-2026:** o Decreto 12.955, art. 585, escreve "0,1 (um décimo por cento)", o que lido à letra é uma redução de 0,1% da alíquota, não de 0,1 ponto percentual.
- **Leitura C — COM-RFB-CGIBS-20261223-ADIAMENTO:** o comunicado conjunto RFB/CGIBS de 23/12/2026, pelo acordo homologado no STF em 21/12/2026 ad referendum do Plenário, põe o início da cobrança da CBS, do IBS e do IS em 01/03/2027 e mantém PIS/Cofins, IPI e IOF-Seguros até 28/02/2027; de 01/01 a 28/02/2027, os documentos destacam CBS de 10,4% e IBS de 0,1% só como teste, e o PIS e a Cofins seguem devidos. Uma nota de 2027-03-10 já está no período de cobrança pelas duas leituras.
- **Sugestão (EARS):** **Where** a simulação da reforma está ligada, the system **shall** calcular, para cada nota de serviço do mês de cliente do regime regular (ou do Simples que optou pelo regime regular), a CBS e o IBS pelas alíquotas do ano da nota, tiradas de uma tabela com vigência (2027: CBS pela leitura de TRANS-CBS-2027 que o contador escolher; IBS 0,05% estadual + 0,05% municipal), sem compensar PIS/Cofins, mostrar a regra e a data-base de cada alíquota, e, para nota de ano sem alíquota na tabela ou de cliente do Simples sem a opção, não calcular e mostrar o motivo.
- **Teste com números:** nota de R$ 10.000,00 de 2027-03-10, cliente do regime regular → com a leitura A, CBS R$ 1.040,00 (10,4%) e IBS R$ 10,00 (R$ 5,00 estadual + R$ 5,00 municipal), sem linha de PIS/Cofins; com a leitura B, a CBS usa a alíquota que o contador fixar ao escolher; mesma nota de cliente do Simples sem a opção → nenhum valor e "IBS e CBS no DAS"; nota de 2029-01-15 sem alíquota de 2029 na tabela → nenhum valor e "alíquota de 2029 não cadastrada".
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [DFE-OBRIG-2026-10-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2026-10-01.md) · [DFE-OBRIG-2027-01-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-01-01.md) · [DFE-OBRIG-2027-03-01](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-2027-03-01.md) · [DFE-OBRIG-SIMPLES-NACIONAL](../kb/rtc-documentos-fiscais/rules/DFE-OBRIG-SIMPLES-NACIONAL.md) · data-base 2026-12-19
- **O DEFINE diz:** nada sobre o tema — a extensão "preenche o Emissor Nacional com o cadastro do cliente", mas nenhum AT diz se ela informa o IBS e a CBS na NFS-e.
- **A regra diz:** A NFS-e passa a ter de informar IBS e CBS por datas: serviços da LC 116 fora das alíneas a a c desde 01/10/2026, alíneas e a h desde 01/01/2027 e alíneas a a c e plataformas desde 01/03/2027; o optante do Simples, desde 01/01/2027 na NFS-e das alíneas d a h e desde 01/03/2027 nas demais.
- **Leitura A — DFE-OBRIG-SIMPLES-NACIONAL:** pelo Ato Conjunto 7, o optante do Simples informa IBS e CBS na NFS-e das alíneas d a h desde 01/01/2027 e nas demais a partir de 01/03/2027.
- **Leitura B — COM-RFB-CGIBS-20261223-ADIAMENTO:** o comunicado conjunto RFB/CGIBS de 23/12/2026, pelo acordo homologado no STF em 21/12/2026 ad referendum do Plenário, põe o início da cobrança da CBS, do IBS e do IS em 01/03/2027 e mantém PIS/Cofins, IPI e IOF-Seguros até 28/02/2027; o optante do Simples que não está no regime regular não precisa destacar CBS e IBS até 28/02/2027.
- **Sugestão (EARS):** **When** a extensão preenche o Emissor Nacional para uma NFS-e cujo fato gerador já está na obrigatoriedade do regime e do serviço do cliente, the extension **shall** preencher também o grupo de IBS e CBS a partir do cadastro do cliente, e, se o cadastro não tiver a classificação de IBS e CBS do serviço, não preencher nada e avisar "Cadastro sem a classificação de IBS e CBS: complete o cadastro ou preencha à mão".
- **Teste com números:** cliente do regime regular, serviço fora das alíneas a a c, nota de 2027-01-10 → grupo IBS/CBS preenchido; cliente do Simples, serviço das alíneas a a c, nota de 2027-02-15 → obrigatoriedade ainda não começou, nota de 2027-03-05 → grupo preenchido; cliente sem a classificação no cadastro → 0 campos preenchidos e o aviso.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-001 | guardar o arquivo enviado na pasta do cliente, do mês e do tipo | organização de arquivos, sem tributo nem regra de documento fiscal |
| AT-002 | não guardar cópia do mesmo arquivo | controle de duplicidade de arquivo, sem regra tributária |
| AT-003 | recusar acesso a documento de outro cliente | controle de acesso, sem regra tributária |
| AT-004 | recusar arquivo grande ou de formato fora da lista | validação de arquivo, sem regra tributária |
| AT-006 | modo de teste com selo e sem envio a emissor real | ambiente de aula com dados fictícios; nenhuma regra do funil trata de modo de teste |
| AT-007 | painel do que chegou e do que falta | controle interno do escritório, sem regra tributária |
| AT-008 | só a tela de login sem sessão | autenticação, sem regra tributária |
| AT-009 | registro de conferência e bloqueio de exclusão | controle interno do escritório, sem regra tributária |
| AT-010 | aviso quando a tela do emissor muda | comportamento da extensão diante da tela; nenhuma regra do funil trata da tela do emissor |
| AT-011 | não guardar certificado, senha nem chave | segurança da extensão, sem regra tributária |
| AT-012 | lançamentos a partir do extrato OFX | escrituração contábil do extrato, fora das bases da reforma |
| AT-013 | lançamento "a classificar" sem regra que case | classificação contábil, fora das bases da reforma |
| AT-014 | arquivo de lançamentos no layout modelo | leiaute contábil do escritório, sem regra tributária |
| AT-015 | totais de receitas, compras, despesas e impostos pagos | soma de lançamentos já classificados; nenhuma regra do funil trata dessa totalização |
| AT-017 | situação da cobrança agendada | agenda interna do escritório, sem regra tributária |
| AT-018 | recusar ao cliente o plano de contas, regras, lançamentos e cobranças | controle de acesso, sem regra tributária |
| AT-019 | não repetir lançamento ao ler o mesmo extrato | controle de duplicidade contábil, sem regra tributária |
| AT-020 | agendar e marcar cobrança como feita | agenda interna do escritório, sem regra tributária |
| AT-021 | filtro por empresa no painel | apresentação do painel, sem regra tributária |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | fora da base | — | — |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |
| AT-004 | fora da base | — | — |
| AT-005 | de acordo | [NFSE-SIMPLES-EMISSOR-NACIONAL](../kb/rtc-documentos-fiscais/rules/NFSE-SIMPLES-EMISSOR-NACIONAL.md) | — |
| AT-006 | fora da base | — | — |
| AT-007 | fora da base | — | — |
| AT-008 | fora da base | — | — |
| AT-009 | fora da base | — | — |
| AT-010 | fora da base | — | — |
| AT-011 | fora da base | — | — |
| AT-012 | fora da base | — | — |
| AT-013 | fora da base | — | — |
| AT-014 | fora da base | — | — |
| AT-015 | fora da base | — | — |
| AT-016 | divergente | [TRANS-CBS-2027](../kb/rtc-legislacao/rules/TRANS-CBS-2027.md) · [TRANS-CBS-REF-2027](../kb/rtc-legislacao/rules/TRANS-CBS-REF-2027.md) · [TRANS-IBS-2027](../kb/rtc-legislacao/rules/TRANS-IBS-2027.md) · [TRANS-PISCOFINS-EXT-2027](../kb/rtc-legislacao/rules/TRANS-PISCOFINS-EXT-2027.md) · [SIMPLES-OPCAO-REGULAR](../kb/rtc-legislacao/rules/SIMPLES-OPCAO-REGULAR.md) | A1 |
| AT-017 | fora da base | — | — |
| AT-018 | fora da base | — | — |
| AT-019 | fora da base | — | — |
| AT-020 | fora da base | — | — |
| AT-021 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
