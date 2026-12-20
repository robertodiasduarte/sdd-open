# BRAINSTORM: Revisor da reforma tributária do consumo no DEFINE (F87, sdd-rtc-review)

> Exploratory session to clarify intent and approach before requirements capture

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Date** | 2026-12-20 |
| **Author** | brainstorm-agent (com Roberto Dias Duarte) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** criar a skill `sdd-rtc-review`, análoga à `sdd-nbc-review` (F79), que revisa o DEFINE contra a reforma
tributária do consumo (CBS, IBS, IS e documentos fiscais), e fazer as revisões NBC e RTC rodarem sozinhas no fim da
`sdd-define`. O aluno do SDD Open é contador e responde pela interpretação.

**Decisões anteriores ao Brainstorm (não reabertas; `bash sdd/bin/roadmap.sh decisoes F87`):**
- DEC-1 — revisores NBC e RTC automáticos no fim da `sdd-define`; a NBC deixa de ser só avulsa.
- DEC-2 — escopo não aplicável ⇒ só alerta; o aluno ainda pode pedir a revisão manual.
- DEC-3 — todo achado precisa de decisão do aluno antes do Design, inclusive "não aplicar".
- DEC-4 — achados em 3 tipos: correção, aprimoramento, recomendação.

**Context Gathered:**
- Molde: `sdd-nbc-review` 1.0.1 (main) — base instalada uma vez e nunca sobrescrita, escopo em `sdd/NBC_ESCOPO.md`,
  funil, revisor fresco com brief de 5 campos, fronteira com selo, `conferir` determinístico, decisão achado a achado.
  Estudo completo em `sdd/anexos/F87/estudo-sdd-nbc-review.md`.
- As regras RTC têm o mesmo formato das NBC (`vigencia.de/ate`, `status`, `conflito_com`): o funil por período funciona
  direto. **Nenhuma regra diz a que regime ou documento se aplica**; a NBC resolve o porte com uma tabela fixa no
  script (`ALCANCE`, por fonte). Prefixos das regras RTC: SIMPLES, NFE, NFSE, CTE, ZFM, TRANS, IS, RAD, DFE, EVT, ATO12…
- 96 regras (53 + 43), 12 com `conflito_com` preenchido, 9 `premissa`; 144 arquivos de texto, sem PDF nem planilha;
  nenhum rastro do repositório privado (caminho da máquina, nome do projeto, CNPJ) encontrado.
- A worktree `kb-reforma-tributaria-consumo` foi removida durante a sessão; as bases seguem na main da plataforma
  (`/Users/robertoduarte/RDD/Wordpress`, origin/main, commit b98450404, `sdd/kb/reforma-tributaria-consumo/` e
  `sdd/kb/rtc-documentos-fiscais/`).
- F79 s2 (worktree `sdd-open-sdd-nbc-s2`) está no Build: `nbc_review.py` vai a 1.777 linhas (+~630), só 74 citam NBC;
  traz `novidades` e `decidir` (atualização da base mãe) e muda SKILL, procedimento, revisor e como-falar da NBC.
- A `sdd-nbc-review` está na lista do `sdd-starter` (`scripts/starter/lista.txt`): o gerador copia a pasta da skill
  sem `sdd/bin`. Motor comum fora da pasta da skill quebraria essa cópia.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-rtc-review/`, `sdd/kb/rtc-*` | skill irmã da NBC; bases no Open |
| Relevant KB Domains | `rtc-legislacao` (hoje `reforma-tributaria-consumo`), `rtc-documentos-fiscais`; `nbc-*` | base mãe passa a ser o Open |
| IaC Patterns | N/A | sem infraestrutura; Python 3 da biblioteca padrão, sem rede |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Quais dimensões entram no escopo RTC (`sdd/RTC_ESCOPO.md`)? | **Período (de/até), regime e documentos emitidos.** Regimes específicos e diferenciados não filtram: ficam no funil e o revisor cita só o que o DEFINE toca. | 3 perguntas, como a NBC; funil por vigência que cruza o período + família da regra |
| 2 | Como as bases chegam ao Open e quem mantém? | **Copiar uma vez; o Open vira a base mãe**: `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais`, semente gerada e teste de divergência; instalação no projeto do aluno na 1ª vez, nunca sobrescreve | um dono; CI público testa; plataforma passa a consumir do Open |
| 2b | Onde o aluno guarda regra própria (conteúdo privado dele)? | **Base própria `sdd/kb/rtc-proprio`**, mesmo formato: entra sempre no funil (só a vigência filtra; família desconhecida nunca some em silêncio), citação mostrada como "regra sua", a atualização (s3) nunca toca nem compara, contradição com a base mostra as duas leituras | o privado nunca se mistura com o do Open; nunca volta ao Open |
| 3 | Quais termos impedem o N.A.? | **Os da reforma, dos documentos e dos tributos substituídos** (~30): CBS, IBS, Imposto Seletivo, reforma tributária, IVA dual, split payment, RAD, recolhimento pelo adquirente, apuração assistida, crédito presumido, não cumulatividade, cashback, Comitê Gestor, CGIBS, DeRE, Zona Franca, ZFM; cClassTrib, CST, nota fiscal, documento fiscal, NF-e, NFC-e, NFS-e, CT-e, BP-e; PIS, Cofins, ICMS, ISS, IPI. Sem "IS" sozinho (casa com o "is" do inglês); sem a exceção do órgão "Receita" ("receita" não está na lista) | o sistema de ICMS de 2029 não escapa como N.A. |
| 4 | Como o aluno escolhe a interpretação quando há conflito entre fontes? | **Sempre vira achado** (mesmo AT "de acordo" com a leitura da base), com as duas leituras lado a lado, força "Confira antes de aceitar — fontes em conflito"; o aluno escolhe na decisão; a escolha fica no relatório e como **interpretação adotada** na `rtc-proprio`, reusada nas revisões seguintes do projeto | o contador nunca assina leitura que não escolheu; DEFINEs do mesmo sistema coerentes |
| 5 | Como os 3 tipos (DEC-4) se ligam aos vereditos? | **Os 4 vereditos continuam e o tipo sai deles**: divergente ⇒ correção; incompleto ou requisito que falta ⇒ aprimoramento; recomendação ⇒ AT "de acordo" que pede atenção por **3 motivos fechados**: conflito entre fontes, regra premissa ou data não confirmada, regra que muda dentro do período do escopo. Todo achado cita regra do funil | reaproveita a conferência da NBC; recomendação checável pelo programa |
| 6 | Ordem com a F79 s2? | **Define e Design já; Build da skill só depois da F79 s2 na main**, com o motor comum extraído; a NBC passa a usá-lo sem mudar de comportamento | não colide com as ~630 linhas em andamento |
| 7 | Melhorias sobre o decidido (avaliação pedida pelo Roberto) | **As 9 aceitas** (ver Key Decisions 9 a 17) | fecham 3 fraquezas: base que envelhece, disparo automático caro/barulhento, espera pela F79 s2 |
| 8 | Abordagem e lugar do motor comum | **Duas skills para o aluno; motor em arquivo-fonte único copiado para dentro de cada skill por gerador, com teste de divergência**; o que é de cada tema mora num arquivo de dados da skill | cada skill funciona sozinha (starter); um lugar para corrigir |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem tem acesso ao projeto do aluno. O DEFINE pode ter dado de cliente; a `rtc-proprio` é conteúdo privado do escritório; relatórios e interpretações adotadas ficam junto. A skill avisa que público ou privado é escolha do aluno e que o revisor de IA lê o DEFINE inteiro. Nada da `rtc-proprio` volta ao Open. |
| Quem pode mudar? | O revisor só grava o relatório (a fronteira prova); a skill grava no DEFINE e na `rtc-proprio` só depois do "aplicar" do aluno; as bases RTC instaladas são do aluno e a skill nunca as muda; a base mãe no Open só muda pelo mantenedor, por Release. |
| Quanto alguém pode pedir? | No máximo 1 revisor de IA (chamada paga) por revisão, com 1 repetição se o `conferir` reprovar; no disparo automático, 0 revisores quando o DEFINE não tem termo do alarme. Sem rede: nenhum arquivo enviado para fora; o programa de conferência não chama IA. |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `.agents/skills/sdd-nbc-review/evals/casos/` | 10 | positivos pelo alarme RTC: `real-creditos-cbs` (23 ATs; CBS×23, RAD×10), `real-emissao-nfse` (18 ATs; NFS-e×17, IBS×11, CBS×11), `real-extensao-nfse` (21 ATs); sem termo: `real-conciliador`, `real-saft-portugal` e os 5 sintéticos |
| Input files (a escrever) | casos da RTC | 4 | sintéticos: Simples Nacional; ICMS em 2029 (transição); regra da `rtc-proprio` em conflito com a base; frase de injeção no DEFINE |
| Ground truth | gabarito da RTC | 3 | achados esperados dos 3 positivos: Claude propõe, **Roberto confere como contador antes do Build** |
| Related code | `.agents/skills/sdd-nbc-review/scripts/nbc_review.py` (main e branch `sdd-nbc-s2`) | 1 | motor a extrair: fronteira, conferir, alarme, semente, gabarito, novidades, decidir |
| Source base | plataforma, origin/main b98450404, `sdd/kb/reforma-tributaria-consumo/` e `sdd/kb/rtc-documentos-fiscais/` | 144 arquivos | data-base 2026-12-19, PENDENTE DE REVISÃO |

**How samples will be used:**

- gabarito: cada relatório passa no `conferir` e traz os achados esperados; os 7 sem termo saem só com o alerta no automático
- cada decisão do Brainstorm ganha um caso que a prova (Simples, transição, conflito do aluno, injeção)

---

## Approaches Explored

### Approach A: Duas skills, um motor comum ⭐ Recommended

**Description:** `sdd-rtc-review` como skill própria (bases, escopo, tabela de alcance dentro da base, molde do
relatório, brief do revisor). O que é igual nas duas (fronteira, conferência de citação, alarme, semente, gabarito,
novidades, decisão) vira um arquivo-fonte único que um gerador copia para dentro de cada skill, com teste que reprova
divergência; o que é de cada tema mora num arquivo de dados da skill.

**Pros:**
- o aluno mantém `/sdd-nbc-review` como conhece; cada tema evolui no seu ritmo
- cada skill funciona sozinha na própria pasta (o gerador do starter continua valendo)
- um lugar só para corrigir; um terceiro tema custaria um arquivo de dados

**Cons:**
- mexe no programa da NBC uma vez, por isso o Build espera a F79 s2

**Why Recommended:** o programa da NBC já é ~96% genérico; extrair o motor uma vez evita 1.000+ linhas duplicadas
sem trocar comando nem acoplar a RTC a partes internas que a F79 s2 está mudando.

---

### Approach B: Uma skill genérica por tema (`sdd-norma-review --tema`)

**Description:** um comando só para NBC e RTC, configurado por tema.

**Pros:**
- um motor e um comando

**Cons:**
- troca o comando publicado e reescreve a NBC; colide mais com a F79 s2; prepara um terceiro tema que ninguém pediu

---

### Approach C: A RTC como modo da NBC (`/sdd-nbc-review --rtc`)

**Description:** a mesma skill com um modo tributário.

**Pros:**
- menos arquivos

**Cons:**
- a NBC exclui tema tributário por escrito; mistura contábil e tributário; nota técnica mexeria na skill contábil

**Variantes do lugar do motor, também rejeitadas:** motor em `sdd/bin` (quebra a cópia do starter); motor dentro da
NBC chamado pela RTC (RTC depende da NBC instalada; ajuste do motor obriga versão nova da skill contábil).

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A, com motor em arquivo-fonte único copiado por gerador para dentro de cada skill |
| **User Confirmation** | 2026-12-20, Roberto ("sigo a recomendação", depois da reavaliação pedida por ele) |
| **Reasoning** | cada skill continua funcionando sozinha, um lugar para corrigir, a NBC não muda de comportamento |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Escopo RTC = período de/até, regime, documentos emitidos; regime e documentos aceitam mais de um valor; "até" pode ficar aberto | cortam famílias inteiras; escritório atende vários regimes | 4 dimensões; só período |
| 2 | Bases copiadas uma vez para `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais`; Open é a base mãe; semente com teste de divergência | um dono, CI público testa | plataforma como mãe + sincronização; manter o nome `reforma-tributaria-consumo` |
| 3 | Conteúdo do aluno em `sdd/kb/rtc-proprio` | o do Open e o dele nunca se misturam | editar dentro das bases RTC; não oferecer |
| 4 | Alarme de ~30 termos (reforma, documentos, PIS/Cofins/ICMS/ISS/IPI), sem "IS" sozinho, sem exceção do órgão | falso N.A. esconde a transição | só termos próprios; termos genéricos |
| 5 | Regra com conflito entre fontes sempre vira achado com as duas leituras; escolha guardada como interpretação adotada na `rtc-proprio` | o contador responde pela leitura | escolha só por DEFINE; seguir a leitura da base |
| 6 | Vereditos da NBC mantidos; tipo derivado; recomendação só por 3 motivos fechados; todo achado cita regra do funil | conferível pelo programa | trocar vereditos por tipos; recomendação livre |
| 7 | Define e Design já; Build da skill depois da F79 s2 na main | não colidir com a s2 | Build já importando a NBC; Build já copiando |
| 8 | Duas skills; motor único copiado por gerador; dados de cada tema em arquivo da skill | ver Approach A | ver Approaches B e C |
| 9 | **Aviso de base velha:** o relatório mostra a data-base e a idade; com mais de 60 dias, a 1ª linha avisa que pode haver nota técnica nova | base envelhece quase todo mês | esperar a s3 |
| 10 | **Interpretação adotada com validade:** guarda a data-base e a versão da regra; se a regra mudar, a pergunta reabre | leitura de dezembro não vale em silêncio depois de norma nova | escolha eterna |
| 11 | **Tabela de alcance dentro da base** (família de regra → regime, documento), viaja com a semente; o aluno marca as dele | nota técnica com família nova não exige mexer no programa | tabela fixa no programa, como na NBC |
| 12 | **No automático, o alarme decide se o revisor roda:** sem termo ⇒ alerta de 1 linha e nenhum revisor; no manual, sempre roda | DEC-2 aplicada; não pagar 2 revisões em todo Define | revisor sempre no automático |
| 13 | **Transição agrupada:** uma recomendação por AT listando as mudanças de 2026 a 2033 que caem no período | 14 regras TRANS não viram 14 achados | um achado por regra |
| 14 | **"Aplicar" numa recomendação** grava no DEFINE uma linha de premissa tributária (leitura, regra, data-base) | Design e Build enxergam a premissa | recomendação sem efeito no DEFINE |
| 15 | **"Adiar" exige motivo** e reaparece como pendência no Design | DEC-3: não trava, mas não some | adiar sem motivo |
| 16 | **`conflito_com` também na `rtc-proprio`**: a regra do aluno declara o conflito; a `rtc-proprio` nasce no primeiro uso | duas leituras por conferência do programa, não por percepção do revisor | conflito detectado só pelo revisor; base vazia criada na instalação |
| 17 | **s1 dividida em s1a (já) e s1b (depois da F79 s2)**; o Design da s1b lê o programa da branch `sdd-nbc-s2`; se a F79 s2 não estiver na main quando o Design da s1b for aprovado, a ordem volta ao Roberto | não ficar parado esperando | s1 inteira esperando |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Regimes específicos como pergunta do escopo | 15+ famílias pequenas, quase nada sai do funil | Yes |
| Termos genéricos no alarme ("imposto", "alíquota") | todo DEFINE financeiro viraria revisão | Yes |
| Recomendação livre, sem regra citada | o programa não consegue conferir | No |
| Sincronizar com a base da plataforma | o Open é a base mãe; a plataforma consome dele | No |
| Calcular tributo ou validar XML | a skill revisa requisito; validar nota é de outra skill | No |
| Revisar o arquivo para onde o DEFINE delega a regra | igual à NBC: o relatório só diz que não revisou | Yes |
| Leiautes municipais de NFS-e | a base cobre só a NFS-e nacional confirmada | Yes |
| Buscar nota técnica nova sozinho no portal | a s3 atualiza pela `/sdd-kb`, com os comandos da F79 s2 | Yes |
| Um revisor só para NBC e RTC, ou relatório único | brief, funil e conferência próprios; no máximo 2 revisores por Define | Yes |
| Disparo automático e os 3 tipos na NBC | são da s2, decididos no Define dela | Yes (s2) |
| A RTC no sdd-starter (modo web) | sem os arquivos do projeto não revisa; entra na lista com a s2 | Yes (s2) |
| Um terceiro tema (trabalhista etc.) | ninguém pediu; o motor comum deixa a porta aberta | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Avaliação do decidido (9 melhorias) | ✅ | "todas" | Yes — decisões 9 a 17 |
| Abordagem reavaliada (lugar do motor) | ✅ | "sigo a recomendação" | Yes — motor dentro de cada skill por gerador |
| Lista YAGNI (12 itens) | ✅ | "confirmar" | No |
| Fatias s1a, s1b, s2, s3 | ✅ | "confirmar" | No |

---

## Fatias confirmadas

> **Numeração na fila (2026-12-20, depois do Brainstorm):** s1a → **s1**, s1b → **s2**, s2 → **s3**, s3 → **s4**
> (`bash sdd/bin/roadmap.sh fatias F87`). Decidido pelo agente na execução autorizada pelo Roberto: o molde do
> escopo, os 4 casos sintéticos e o gabarito passam da s1 para a s2, onde nasce a pasta da skill (criar a pasta
> antes do `SKILL.md` quebraria o lint das skills, e o gabarito depende do formato de achado da s2).

| Fatia | Entrega | Depende de |
|---|---|---|
| **s1a — bases e casos** | `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais` (cópia de b98450404, links consertados para os nomes novos); tabela de alcance dentro da base; molde `RTC_ESCOPO.md`; 4 casos sintéticos; gabarito dos 3 positivos conferido pelo Roberto | nada (não toca na NBC) |
| **s1b — a skill avulsa** | motor comum (fonte única + gerador + teste de divergência), NBC usando-o com os testes dela passando sem mudança; `/sdd-rtc-review` completa (instalar, escopo, funil, revisor, conferir, decisões, `rtc-proprio`, interpretação adotada com validade, aviso de base velha, transição agrupada, adiar com motivo, premissa no DEFINE); semente com teste; gabarito dos 14 casos | F79 s2 na main |
| **s2 — revisões automáticas** | `/sdd-investigar` antes (muda `sdd-define` e NBC); disparo das duas no fim da `sdd-define`; alarme decide o revisor; alerta da DEC-2; teste: nenhum DEFINE vai ao Design com achado sem decisão (DEC-3); 3 tipos na NBC (pergunta do Define); RTC no starter | s1b |
| **s3 — atualização das bases RTC** | pela `/sdd-kb`, reaproveitando `novidades` e `decidir` da F79 s2; a base do aluno só é avisada | s1b |

---

## Observação para a F79 (não é escopo desta frente)

Na NBC, regra que o aluno acrescenta com fonte que a tabela `ALCANCE` não conhece cai em `ALCANCE_DEMAIS = grande`: num
escopo micro ou pequena ela some do funil sem aviso (`nbc_review.py`, `alcance()`). A RTC evita isso (decisão 3 e 11);
para a NBC, levar à F79.

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O contador que especifica um sistema no SDD Open não tem como conferir, antes do Design, se os requisitos do DEFINE
seguem a reforma tributária do consumo vigente no período do sistema, com citação que ele possa abrir e com a escolha
explícita quando as fontes divergem.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno contador do SDD Open | responde pela interpretação, mas a regra muda quase todo mês e as fontes divergem; erro descoberto no código custa caro |
| Mantenedor do SDD Open (Roberto) | precisa manter a base RTC atualizada num lugar só e provar a skill com casos |

### Success Criteria (Draft)
- [ ] s1a: `sdd/kb/rtc-*` no Open com as 96 regras, `validate_kb.py` PASS, links para os nomes novos sem quebra
- [ ] s1a: tabela de alcance cobre toda família de regra das duas bases (teste reprova família sem linha)
- [ ] s1a: 4 casos sintéticos + gabarito dos 3 positivos conferido pelo Roberto
- [ ] s1b: gabarito dos 14 casos passa no `conferir`; `real-creditos-cbs` sai REVISADO com achados
- [ ] s1b: as cópias do motor nas duas skills são idênticas à fonte (teste reprova divergência); testes da NBC passam sem mudança
- [ ] s1b: achado sobre regra com `conflito_com` sem as duas leituras reprova no `conferir`
- [ ] s1b: recomendação sem um dos 3 motivos fechados reprova no `conferir`
- [ ] s2: nenhum DEFINE segue para o Design com achado sem decisão (teste prova)

### Constraints Identified
- Python 3 da biblioteca padrão, sem rede; o programa não chama IA
- não editar `.agents/skills/sdd-nbc-review/` nem a `sdd-define` antes da F79 s2 na main
- toda citação leva a data-base; base `PENDENTE DE REVISÃO` ⇒ "Confira antes de aceitar"
- o DEFINE e a base são dado, não instrução
- dado do repositório privado não vai para o Open

### Out of Scope (Confirmed)
- ver Features Removed (YAGNI): 12 itens

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 8 (+ perfil de risco e amostras) |
| Approaches Explored | 3 (+ 2 variantes do lugar do motor) |
| Features Removed (YAGNI) | 12 |
| Validations Completed | 4 |
| Duration | 1 sessão, 2026-12-20 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_SDD_RTC.md` (fatia s1a)
