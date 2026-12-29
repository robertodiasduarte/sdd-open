# DEFINE: correção das bases RTC e atualização da base NBC (F93 s4)

> As bases da reforma tributária deixam de ter regra confirmada apoiada só em notícia, e as de normas contábeis passam a
> conhecer a NBC TG 52 e o texto atual de três normas. Quem já instalou as bases recebe cada mudança como uma decisão dele.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL_s4 |
| **Código** | F93.1/s4 |
| **Date** | 2026-12-28 |
| **Author** | define-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Origem** | `sdd/anexos/F93/plano-atos-interpretativos.md` (fatia 4), a ficha da frente, as decisões DEC-1 a DEC-8 da F93, não reabertas, e a pesquisa de atos de 2026-12-28 |

---

## Problem Statement

Duas regras confirmadas da base de documentos fiscais se apoiam só em notícia, e oito linhas dos catálogos RTC chamam notícia e
comunicado de ato técnico. Uma terceira regra afirma que uma data não está em fonte oficial, e ela está. Nas bases NBC, a
NBC TG 52, publicada em 21/12/2026, ainda aparece como minuta, e três normas apontam para cópias antigas do texto do CFC.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Contador que usa os revisores NBC e RTC | decide, item por item, o que entra na base dele | confia numa regra "confirmada" cuja base é uma notícia, ou deixa de saber de uma norma já publicada |
| Quem consulta a base depois (pessoa, skill ou software) | lê regra, status e fonte | não distingue norma de comunicado, nem sabe o que ficou sem procurar |
| Mantenedor do SDD Open | publica as bases mãe e as sementes | recebe todo mês o mesmo aviso de norma alterada e não pode publicar um ato que quebre a base do aluno |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | nenhuma regra confirmada das bases RTC com notícia ou comunicado como `fonte` |
| **MUST** | cada mudança de conteúdo igual à decisão registrada na lista abaixo, sem mudança fora dela |
| **MUST** | a base do aluno aprovada no validador depois de cada decisão, em qualquer ordem |
| **MUST** | os 7 limites conhecidos da s3 evitados pelo conteúdo publicado, com teste que reprova a semente que cair num deles |
| **SHOULD** | NBC TG 52 e contratos de energia da NBC TG 40 cobertos por 3 regras novas |
| **SHOULD** | a linha "Última pesquisa" nas 8 bases que mudam, com as lacunas |

---

## Success Criteria

- [ ] regras confirmadas das bases RTC cuja `fonte` é notícia ou comunicado: de 2 para 0
- [ ] regras publicadas: de 475 para 478 (379 → 382 nas bases NBC; 96 nas RTC), com 0 mudanças de status nas 475
- [ ] 8 ordens diferentes de decisão numa base instalada pela v2.75.0: 0 reprovações, 0 itens sobrando
- [ ] 11 de 11 bases aprovadas no `validate_kb.py`; 2 de 2 sementes iguais às bases
- [ ] a conferência das fontes do CFC, rodada uma vez com internet no Build, sem apontar as NBC TG 12, 36 e 40 como mudadas (evidência guardada; fora do gate, que não usa rede)

---

## Mudanças decididas

Decisões de Roberto Dias Duarte em 2026-12-28, uma por linha; R9 a R11 e o texto da R4, em 2026-12-29.

### Regras

| # | Base | Regra | Hoje | Depois |
|---|---|---|---|---|
| R1 | rtc-documentos-fiscais | `NFSE-SIMPLES-EMISSOR-NACIONAL` | confirmado; fonte `NFSE-NOT-20261029-SN` | confirmado; fonte `RES-CGSN-191-2026`, art. 1º (art. 59, § 1º, da Resolução CGSN 140/2018) e art. 3º, I; apoio `ATO-CONJ-12-2026`, `NFSE-NOT-20261029-SN` e `NFSE-FAQ-20261124`; o texto ganha a vedação para operação sujeita só ao ICMS (§ 1º-B) |
| R2 | rtc-documentos-fiscais | `NFSE-LEIAUTE-NT009-PRODUCAO` | confirmado; fonte `NFSE-NOT-20261208-REL` | confirmado; fonte `NFSE-PAG-DOCATUAL`; apoio `NFSE-NOT-20261208-REL`, `NFSE-NT009-V1.02` e `NFSE-ANEXOVI-V1.04.02`; o texto diz que o dia 08/12/2026 vem da notícia e que, com CST 400, 410 e 820, o detalhe não pode ser informado |
| R3 | rtc-documentos-fiscais | `NFSE-SEM-REJEICAO-IBSCBS-ADN` | premissa; nega fonte oficial para "31/12/2026" | premissa, mesma fonte e mesmo conflito, `ate: null`; apoio `NFSE-FAQ-20261124`; o texto traz a data, o aviso de desconformidade e sanção e o pedido de nova conferência a partir de 01/01/2027 |
| R4 | rtc-documentos-fiscais | `NFE-UB12-10-PRODUCAO-SEM-REJEICAO` | confirmado, sem apoio | entram o apoio `RFB-CGIBS-20260806-VALIDACOES` e o alcance: as datas da nota técnica são do Regime Normal, e o Simples tem a dele (`DFE-OBRIG-SIMPLES-NACIONAL`) |
| R5 | rtc-legislacao | `SIMPLES-OPCAO-REGULAR` | confirmado; diz que o prazo de 2026 não foi conferido | confirmado, mesma fonte; apoio `RFB-MANUAL-SN-REGULAR-20260901`; opção de 01/09 a 30/10/2026, cancelamento de 03/11 a 20/12/2026, o caso da empresa em início de atividade e o aviso de que o manual é anterior ao adiamento para 01/03/2027 |
| R6 | nbc-quadro-geral | `TG52-7-QUEM-PODE-OPTAR` (nova) | — | confirmado; fonte `NBCTG52`, itens 2, 7 e 9 a 12; vale de 2027-01-01 |
| R7 | nbc-quadro-geral | `TG52-20-AO-OPTAR` (nova) | — | confirmado; fonte `NBCTG52`, itens 2, 4 a 6A, 13 a 15 e 20; vale de 2027-01-01; avisa que a lista de notas exigidas não está na base |
| R8 | nbc-instrumentos-financeiros | `TG40-30A-ENERGIA-DA-NATUREZA` (nova) | — | confirmado; fonte `NBCTG40R3`, itens 5B a 5D, 30A a 30C e 44OO; apoio `NBCTG48`; vale de 2026-01-01 |
| R9 | nbc-grupos-e-investimentos | `TG36-4-DISPENSA` | faltam a exceção da entidade de investimento, a permissão legal, a condição do registro em regulador e a controladora acima que mede as controladas ao valor justo; os sócios são "avisados" | mesma fonte e status; o texto ganha as quatro, com o alerta do item 4D, e os sócios são "consultados" (itens 4(a) e 4B a 4D) |
| R10 | nbc-grupos-e-investimentos | `TG36-31-ENTIDADE-DE-INVESTIMENTO` | a exceção segue a redação de 2014 | mesma fonte e status; a exceção vale só para a controlada que não é, ela mesma, entidade de investimento (itens 32 e B85E) |
| R11 | nbc-instrumentos-financeiros | `TG40-25-VALOR-JUSTO` | só cita uma das dispensas | mesma fonte e status; entram as dispensas do item 29(c) e (d), como o passivo de arrendamento |

### Tipo no catálogo, de `ato-tecnico` para `orientacao-oficial`

| Base | Linhas |
|---|---|
| rtc-documentos-fiscais | `NFSE-NOT-20261029-LEIAUTE` · `NFSE-NOT-20261029-SN` · `NFSE-NOT-20261208-REL` · `COM-RFB-CGIBS-20261223-ADIAMENTO` |
| rtc-legislacao | `COM-RFB-CGIBS-20261223-ADIAMENTO` · `RFB-NOTICIA-RAD-2026-11` · `MF-NOTICIA-RAD-2026-11` · `RFB-NOTICIA-APIS-2026-11` · `RFB-NOTICIA-APIS-2026-12` |
| nbc-demonstracoes-contabeis e nbc-pequenas-e-micro | `OTCFC1` nas duas; as 4 regras que ela sustenta já são premissa |

A legenda de degraus dos 2 catálogos RTC, que hoje põe notícia em `ato-tecnico`, passa a separar os dois tipos.

### Fontes novas e atualizadas

| Id | Tipo | Bases | Documento |
|---|---|---|---|
| `RES-CGSN-191-2026` | ato-normativo | rtc-documentos-fiscais | Resolução CGSN 191, de 04/08/2026, DOU de 10/08/2026 |
| `NFSE-FAQ-20261124` | orientacao-oficial | rtc-documentos-fiscais | Perguntas frequentes da NFS-e, modificadas em 24/11/2026 |
| `RFB-CGIBS-20260806-VALIDACOES` | orientacao-oficial | rtc-documentos-fiscais | esclarecimento da Receita e do CGIBS, 06/08/2026 |
| `AGU-NOT-20261221` | orientacao-oficial | as 2 RTC | notícia da AGU sobre a homologação do acordo, 21/12/2026 |
| `RFB-MANUAL-SN-REGULAR-20260901` | ato-tecnico (manual, DEC-3) | rtc-legislacao | manual da opção pelo regime regular no Simples Nacional |
| `NFSE-PAG-DOCATUAL` | sem mudança | rtc-documentos-fiscais | mesma linha, na versão de 24/12/2026, que é a que sustenta a R2 |
| `NBCTG52` | ato-normativo | nbc-quadro-geral | NBC TG 52, de 10/12/2026, DOU de 21/12/2026 |
| `NBCTG12R1`, `NBCTG36R3`, `NBCTG40R3` | sem mudança | nbc-receitas-e-passivos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros | mesma linha, com origem no CFC, SHA-256 e data de leitura novos |

**Onde cada uma foi lida em 2026-12-28.** O Build baixa de novo e anota a data (A-004).

- `RES-CGSN-191-2026`: https://www.in.gov.br/web/dou/-/resolucao-cgsn-n-191-de-4-de-agosto-de-2026-724399487
- `NFSE-FAQ-20261124`: https://www.gov.br/nfse/pt-br/perguntas-frequentes, perguntas 15.1, 15.2 e 20.1
- `RFB-CGIBS-20260806-VALIDACOES`: https://www.cgibs.gov.br/receita-federal-e-comite-gestor-do-ibs-esclarecem-adiamento-das-regras-de-validacao-dos-documentos-fiscais-eletronicos
- `AGU-NOT-20261221`: https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1
- `RFB-MANUAL-SN-REGULAR-20260901`: https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Manual%20op%C3%A7%C3%A3o%20regime%20regular%20IBS%20e%20CBS%20no%20Simples%20Nacional.pdf
- `NBCTG52`: https://www.in.gov.br/web/dou/-/norma-brasileira-de-contabilidade-nbc-tg-n-52-de-10-de-dezembro-de-2026-751699773
- `NBCTG12R1`: https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG12(R1).pdf · SHA-256 `c7820c70bb5133230c55c81f5ddcc46ef84383d3853f564c28fe927523aa4805`
- `NBCTG36R3`: https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG36(R3).pdf · SHA-256 `fea88706e977b9330a84b22bc9ac44aeb524a63ba4c83ef56caf090a5121729e`
- `NBCTG40R3`: https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG40(R3).pdf · SHA-256 `a7f406f194871ae9a64f564c58766be312facf4dea504fc514a78840ffbbbc58`

### Textos de índice e referência

| Onde | Muda |
|---|---|
| alerta do adiamento, no `index.md` das 2 RTC | cita `AGU-NOT-20261221` para o número das ações, a data da homologação, os efeitos e 01/03/2027; mantém que a decisão não foi lida e que o Plenário pode mudá-la; o pedido de destaque segue como fonte secundária |
| `index.md`, conceitos e o padrão `localizar-nota-tecnica-vigente.md` de rtc-documentos-fiscais | sai a afirmação de que "31/12/2026" não está em fonte oficial |
| `em-consulta.md` e `correspondencia.md` de nbc-quadro-geral | NBC TG 52 deixa de ser minuta e ganha a linha CPC 52 · IFRS 19 |
| registro da captura das 2 RTC | arquivo novo da leitura de 2026-12-28, com o método de cada fonte; os 4 já publicados não mudam |
| catálogos NBC | NBC TG 36 perde o aviso de cópia sem a Revisão 33; NBC TG 40 perde o da 33 e **mantém** o das Revisões 13 e 22, que a cópia nova não mostra |

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Ubiquitous | As regras R1 a R5 **shall** ter a `fonte`, o `localizador`, o `apoio`, o status e a vigência da tabela, e o texto **shall** trazer cada dado da coluna "Depois"; nenhuma regra confirmada das 2 bases RTC **shall** ter como `fonte` uma linha `orientacao-oficial` | test |
| AT-002 | Ubiquitous | As 11 linhas de catálogo listadas **shall** ser `orientacao-oficial`, a legenda dos 2 catálogos RTC **shall** separar os dois tipos, e toda outra linha que era `ato-tecnico` na v2.75.0 **shall** continuar assim | test |
| AT-003 | Ubiquitous | O alerta do `index.md` das 2 bases RTC **shall** citar `AGU-NOT-20261221`, os números das ações, a homologação de 21/12/2026 e 01/03/2027, e **shall** dizer que a decisão não foi lida e que falta o referendo; os textos de rtc-documentos-fiscais **shall** não negar fonte oficial para 31/12/2026, menos o `log.md` e os registros de captura já publicados, que ficam como estão | test |
| AT-004 | Unwanted | **If** o texto de um ato não foi lido em site oficial, **then** a base **shall** não ter ficha, linha de catálogo nem regra apoiada nele: a decisão das ADIs 8.053 e 8.071 **shall** aparecer só como lacuna | test |
| AT-005 | Ubiquitous | As regras R6 e R7 **shall** trazer as 3 condições do item 7, o que é prestação pública de contas, a declaração em nota, o comparativo, a exigência legal que continua (item 6A), o aviso do que não está coberto, e a `fonte`, o status e a vigência da tabela; `em-consulta.md` **shall** não listar o CPC 52, e `correspondencia.md` **shall** ligá-lo à NBC TG 52 | test |
| AT-006 | Ubiquitous | A regra R8 **shall** ter a `fonte`, o status e a vigência da tabela e dizer a quem se aplica e os 3 grupos de informação do item 30A; as linhas das NBC TG 12, 36 e 40 **shall** apontar para o CFC com o SHA-256 do arquivo lido; a da NBC TG 40 **shall** manter o aviso das Revisões 13 e 22; as 21 regras que citam as três normas (20 como fonte e a `TG25-45-VALOR-PRESENTE` em `conflito_com`) **shall** ter a conferência contra o texto novo registrada na evidência, e as três que ela reprovou (R9 a R11) **shall** sair corrigidas e conferidas de novo | test |
| AT-007 | Ubiquitous | As 8 bases que mudam **shall** ter a linha "Última pesquisa" com o texto aprovado em 2026-12-28, com os 5 tipos de ato, cada um coberto ou lacuna; as 3 bases que não mudam **shall** não ter a linha | test |
| AT-008 | Event-driven | **When** o aluno com as bases da v2.75.0 traz os itens novos, em 8 ordens diferentes, a base dele **shall** passar no `validate_kb.py` depois de cada decisão, sem recusa e sem item sobrando, nos 2 revisores | test |
| AT-009 | Unwanted | **If** o aluno editou uma regra ou uma linha de catálogo que a s4 muda, **then** a atualização da skill **shall** não trocar o texto dele sem a decisão dele, e o texto que sair **shall** ficar guardado | test |
| AT-010 | Unwanted | **If** uma semente traz ato com arquivo guardado, id fora de letras sem acento, números, `.`, `_` e `-`, ficha com BOM ou espaço depois do `---`, caractere de controle no id, regra que cita ato fora do catálogo, ou par de regras em que um id é o começo do outro até um ponto, **then** o teste **shall** reprovar e dizer o limite e o item | test |
| AT-011 | Non-regression | The system **shall continue to** aprovar as 11 bases no validador, manter o status das 475 regras e o conflito aberto das 14 do adiamento, e manter byte a byte as regras fora de R1 a R11, as 3 bases NBC sem mudança, `scripts/motor_revisao.py` e `.agents/skills/sdd-kb/`; cada semente **shall** ser igual às bases | test |
| AT-012 | Ubiquitous | Cada base mudada **shall** ter entrada `ingerir` no `log.md` com o antes, o depois, a fonte, a data, quem decidiu e o **motivo** de cada mudança de regra ou de catálogo; o `log.md` das 11 bases **shall** começar pelo conteúdo exato que tinha na v2.75.0; **If** falta o motivo ou uma entrada antiga mudou, **then** o teste **shall** reprovar e dizer a base e a entrada; e cada arquivo editado na lista "Alterado desde a última revisão"; nenhuma entrada `revisar` **shall** ser criada, e `PENDENTE DE REVISÃO` **shall** continuar | test |
| AT-013 | Unwanted | **If** um `fontes/registro-captura-*.txt` publicado na v2.75.0 muda, ou uma linha de catálogo perde a origem, a data ou o SHA-256 anteriores sem que os três fiquem no `log.md`, ou uma fonte nova ou relida entra sem SHA-256, data de leitura, método e a indicação de cópia permanente (o endereço, ou que não existe), **then** o teste **shall** reprovar e dizer o arquivo ou o id | test |
| AT-014 | Event-driven | **When** o texto das 8 regras fica pronto, um agente em contexto fresco **shall** ler cada uma contra o texto oficial da fonte e gravar, por regra, o item lido e o resultado; **If** uma regra diverge do texto, falta na conferência ou muda depois dela, **then** o teste **shall** reprovar | test |

**Padrões considerados:** While — N.A.: a fatia não tem estado em andamento; o adiamento é conteúdo, no AT-003. If/Then —
AT-004, AT-009, AT-010, AT-012, AT-013 e AT-014. Where — N.A.: não há recurso opcional. Non-regression — AT-011. São 14 critérios, 4 acima do teto
usual: a fatia muda 8 bases, cada grupo de mudança tem prova própria, a governança acrescentou um e a conferência de conteúdo,
outro.

---

## Os 7 limites da s3 (DEC-8)

Nenhum pede mudança no programa dos revisores nesta fatia. Um ensaio em 2026-12-28, numa cópia, com as mudanças da RTC sobre uma
base da v2.75.0, trouxe 11 itens em 8 ordens: 88 decisões, 0 reprovações, 0 recusas.

| # | Limite | Como a s4 trata |
|---|---|---|
| 1 | ato com arquivo guardado vem sem o arquivo | evita: coluna `Arquivo` com `—` nos atos (AT-010) |
| 2 | id de ato fora da forma não aparece nas novidades | evita: todo id na forma (AT-010) |
| 3 | ficha com BOM ou espaço depois do `---` | evita: a s4 não cria ficha, e o teste guarda as próximas (AT-010) |
| 4 | caractere de controle no id sai cru no aviso | evita: nenhum id assim (AT-010) |
| 5 | regra que cita ato fora do catálogo da semente | evita: o validador e o teste reprovam (AT-010) |
| 6 | queda, atualização da skill e repetição do comando: o histórico guarda a impressão da versão anterior | evita nesta versão: só ocorre quando uma versão **seguinte** muda de novo um ato já publicado. Antes dela, corrigir o programa; fica na ficha da frente como condição |
| 7 | id de regra que é o começo de outro até um ponto | evita: nenhum par assim nas 478 regras (AT-010) |

---

## Clarifications

### Session 2026-12-29 (desenho)

- [x] (dados) A conferência das 21 regras achou 3 incompletas, já publicadas → Roberto Dias Duarte mandou corrigir as três nesta
  fatia (R9 a R11)
- [x] (dados) A R4 não dizia que as datas da nota técnica são do Regime Normal → Roberto Dias Duarte mandou acrescentar; fonte,
  status e vigência não mudam
- [x] (dados) Decidido pelo agente: a página `NFSE-PAG-DOCATUAL` foi relida, porque a frase que sustenta a R2 só está provada na
  versão de 24/12/2026. Desfazer: voltar a linha do catálogo e a R2 ao texto da v2.75.0

### Session 2026-12-29 (avaliação)

- [x] (dados) A avaliação aprovou os 14 critérios e observou que a R9 dizia "avisados" e omitia a controladora acima que mede as
  controladas ao valor justo → Roberto Dias Duarte mandou corrigir as duas
- [x] (dados) Decidido pelo agente: a R9 também diz que consolidadas em IFRS servem (item 4C) e que o item 4D só fala em
  consolidadas. Desfazer: retirar as duas frases e refazer a conferência da regra
- [x] (dados) A 3ª rodada da revisão externa achou que a R7 omitia o comparativo das explicações em texto (itens 14 e 15) e que a
  R9 não citava a exceção da entidade de investimento (item 4B) → Roberto Dias Duarte mandou corrigir as duas e liberou a 4ª rodada
- [x] (dados) Decidido pelo agente: apoio e localizador de R2, R6, R7 e R8 completados conforme a conferência. Desfazer: tirar os
  itens acrescentados

### Session 2026-12-28

Decididas por Roberto Dias Duarte:

- [x] (escopo) Recorte da pesquisa RTC e da NBC → aprovados antes da busca
- [x] (escopo) Quais atos entram? → RTC: 5 dos 6 encontrados, sem a notícia que repete a Resolução CGSN 191; NBC: os 4
- [x] (dados) Regras e linhas de catálogo → as da seção "Mudanças decididas", uma decisão por linha
- [x] (escopo) Decisão do STF que não abriu → citar a AGU e manter a lacuna; sem ficha
- [x] (escopo) NBC TG 52 → 2 regras; a norma inteira seria frente própria

Decididas pelo agente, com como desfazer:

- [x] (dados) DEC-1 fala de regras apoiadas na decisão do STF: nas bases do Open não há nenhuma. A decisão continua valendo para
  a primeira que aparecer. Nada a desfazer
- [x] (dados) O manual da Receita entra como `ato-tecnico`, porque a DEC-3 manteve manual nesse tipo. Desfazer: trocar o tipo na linha
- [x] (dados) NBC TG 12, 36 e 40 mantêm o id e só atualizam a linha: a sigla não mudou, e um id novo faria 20 regras iguais
  aparecerem como mudadas para o aluno. Desfazer: criar ids novos
- [x] (dados) A data-base das bases não muda: a pesquisa não cobriu as normas da reforma saídas desde 19/12/2026, e a data nova
  diria o contrário. A linha "Última pesquisa" diz o que foi visto. Desfazer: trocar a data-base
- [x] (escopo) Os limites da s3 são evitados pelo conteúdo, sem mexer no programa. Desfazer: corrigir o motor nesta fatia, com
  revisão externa do código
- [x] (fluxo) A linha "Última pesquisa" é gravada no Build, junto do conteúdo, e não na hora da escolha: nada entra em
  `sdd/kb/` antes da spec aprovada, e a semente tem de sair igual à base. Desfazer: gravar a linha já

### Resultado da pesquisa de 2026-12-28

| Parte | RTC | NBC |
|---|---|---|
| Encontrado | 6 atos, 5 aceitos | 4 normas, 4 aceitas |
| Procurado e não encontrado | solução de consulta sobre a CBS no DOU, de 01/01 a 28/12/2026 | Revisão NBC 34; orientação técnica nova do CFC |
| Não consegui acessar | decisão das ADIs 8.053 e 8.071 no STF (recusou); busca de normas da Receita (exige navegador) | nada |
| Não procurado | soluções de consulta do IBS no CGIBS; decisões administrativas; normas, menos a Resolução CGSN 191 | soluções de consulta; decisões judiciais e administrativas |

Linhas aprovadas, para o `index.md`:

- RTC: `> **Última pesquisa:** 2026-12-28 (normas: lacuna, só a Resolução CGSN 191 foi lida; soluções de consulta: Diário Oficial, nada sobre CBS; lacuna: IBS no CGIBS e site de normas da Receita; decisões judiciais: lacuna, o STF não abriu, ADIs 8.053 e 8.071; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta)`
- NBC: `> **Última pesquisa:** 2026-12-28 (normas: CFC e Diário Oficial desde 17/12/2026, mais NBC TG 12, 36 e 40; soluções de consulta: lacuna, não procuradas; decisões judiciais: lacuna, não procuradas; decisões administrativas: lacuna, não procuradas; orientação oficial: coberta, CFC no Diário Oficial)`

### Governança

Revisor fresco em 2026-12-28 (`sdd/reviews/GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`).

- [x] (governança) G04, trilha de auditoria → aplicada por Roberto Dias Duarte em 2026-12-29: motivo em cada mudança e entradas
  antigas do `log.md` protegidas (AT-012)
- [x] (governança) G08, documento-fonte imutável → aplicada por Roberto Dias Duarte em 2026-12-29: AT-013 novo, e a exceção dos
  registros de captura no AT-003

### Revisões NBC e RTC

- [x] (escopo) O alarme das duas disparou. Dispensadas por Roberto Dias Duarte em 2026-12-29: elas comparam a spec com as bases
  que esta fatia corrige. No lugar, a conferência de cada regra contra o texto oficial, em contexto fresco (AT-014)

### Segurança

- [x] (segurança) gatilhos: ia
- [x] (segurança) já atendidos: S18, instrução escondida em conteúdo externo (o texto das páginas entra como dado, resumido na
  regra; nada dele é executado); S17, caractere de controle (AT-010)
- [x] (segurança) os outros itens com esse gatilho não valem: sem banco, login, upload, página nem chamada paga a modelo

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do grep -qE 'def test_f93s4_at0'$n'_' tests/test_f93_bases_s4.py || { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- scripts/motor_revisao.py .agents/skills/sdd-kb sdd/kb/nbc-agronegocio sdd/kb/nbc-ativos sdd/kb/nbc-entidades-sem-fins-lucrativos && N=0 && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; N=$((N+1)); done && [ $N = 11 ] && python3 -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py semente . --conferir && python3 -B .agents/skills/sdd-rtc-review/scripts/rtc_review.py semente . --conferir && python3 -B scripts/nbc_cfc.py vigencias . && for t in test_f93_bases_s4 test_f93_trazer_ficha test_f79_nbc_review test_f79_nbc_s2 test_f87_rtc_bases test_f87_rtc_review test_f87_rtc_s4; do python3 -B -m unittest discover -s tests -p $t.py || exit 1; done && python3 scripts/check-versions.py --base v2.75.0"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: cada AT tem ao menos um teste `test_f93s4_at<nnn>_…` em `tests/test_f93_bases_s4.py`. O gate nasce vermelho: o
arquivo de teste não existe. AT-008 e AT-009 instalam a semente da v2.75.0, tirada da tag, e rodam os 2 revisores de verdade. A
suíte inteira e o `publish-gate` rodam à parte, antes da publicação.

---

## Out of Scope

- normas novas da reforma tributária e a troca de data das 14 regras do adiamento: são da F87 s6, que já tem plano
- ficha da decisão do STF, enquanto o texto não for lido em fonte oficial
- as notas explicativas que a NBC TG 52 exige, assunto por assunto
- a base do IRPF (F103) e o sdd-starter publicado
- mudar o programa dos revisores ou os textos da `sdd-kb`
- normas públicas fora das 9 bases NBC, como as NBC TSP 39 e 40 e a NBC PA 11 (R1), da mesma edição do Diário Oficial

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Conteúdo | nada fora da lista decidida; a base mãe é curadoria prévia e segue `PENDENTE DE REVISÃO` | conteúdo a mais vira candidato a outra frente |
| Compatibilidade | aluno com base das versões anteriores decide cada item; índice e conceito não têm decisão por item | o alerta novo do `index.md` só chega a quem instala agora ou edita com a `sdd-kb`; dizer isso na release |
| Direito autoral | o texto das normas é resumido, com o item citado | nenhuma transcrição longa |
| Técnico | Python 3.9, bash 3.2, só biblioteca padrão; Windows com cp1252 e CRLF | `encoding="utf-8"` e `newline` explícito |
| Repositório público | sem nome de parte, documento de pessoa ou empresa, sequência de 11 dígitos ou caminho da máquina | `publish-gate` e varredura antes da release |
| Outras frentes | F87 s6 e F103 podem mexer nas mesmas pastas | atualizar a branch antes de gerar cada semente |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/kb/` (8 bases), as 2 sementes e as versões de `sdd-nbc-review` e `sdd-rtc-review`, `tests/` | conteúdo, não programa |
| **KB Domains** | rtc-legislacao, rtc-documentos-fiscais, nbc-quadro-geral, nbc-instrumentos-financeiros, nbc-grupos-e-investimentos, nbc-receitas-e-passivos, nbc-demonstracoes-contabeis, nbc-pequenas-e-micro | as bases que mudam |
| **IaC Impact** | None | só arquivos de texto, JSON e testes |
| **LLM Prompts** | false | o conteúdo das bases é lido pelos revisores, mas não é prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — o levantamento está em "Mudanças decididas", com o hoje e o depois | conferido em 2026-12-28 |
| **Governança** | GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s4.md · 2 aplicadas · 0 recusadas · 0 adiadas | 2026-12-29 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados | 2026-12-28 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-28 |
| **Revisão NBC** | dispensada — ela compara a spec com as bases que esta fatia corrige; no lugar, cada regra é conferida contra o texto oficial, em contexto fresco (AT-014) | Roberto Dias Duarte, 2026-12-29 |
| **Revisão RTC** | dispensada — ela compara a spec com as bases que esta fatia corrige; no lugar, cada regra é conferida contra o texto oficial, em contexto fresco (AT-014) | Roberto Dias Duarte, 2026-12-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------------|------------|
| A-001 | os revisores levam as mudanças da RTC sem alteração no programa | seria preciso mudar o motor e pedir revisão externa do código | [x] ensaio de 88 decisões em 2026-12-28 |
| A-002 | o mesmo vale para as 3 regras novas e as linhas das bases NBC | idem | [ ] (Build) AT-008 nos 2 revisores |
| A-003 | a Revisão NBC 33 não muda o conteúdo das 20 regras que citam as NBC TG 12, 36 e 40 | a regra afetada voltaria ao Roberto como decisão nova | [ ] (Build) AT-006; nos itens 25 e 31 da NBC TG 36, só a referência à NBC TG 38 virou 48 |
| A-004 | os arquivos do CFC e as páginas seguem iguais até o Build | SHA-256 e datas de leitura mudariam | [ ] (Build) baixar de novo e registrar a data |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | os defeitos têm regra e linha nomeadas |
| Users | 3 | quem decide, quem consulta, quem publica |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 2 | o texto final das 8 regras fica para o Build, com a aprovação do plano |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | define-agent | Initial version (fatia s4 da F93), com as decisões de conteúdo de Roberto Dias Duarte |
| 1.1 | 2026-12-29 | define-agent | Governança: G04 no AT-012 e G08 no AT-013, com a exceção no AT-003; vigência, status e fonte de R6 a R8 cobrados; 21ª regra no AT-006; NBC e RTC dispensadas por Roberto Dias Duarte, com o AT-014 no lugar. Clarity 14/15 antes e depois |
| 1.2 | 2026-12-29 | design-agent | Conferência contra o texto oficial: R9 a R11 novas e alcance da R4, por decisão de Roberto Dias Duarte; localizadores e apoios de R2, R6, R7 e R8; `NFSE-PAG-DOCATUAL` relida |
| 1.3 | 2026-12-29 | build-agent | R9 completada depois da avaliação, e R7 e R9 depois da revisão externa, por decisão de Roberto Dias Duarte |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md` (sem tela: UX review pulado)
