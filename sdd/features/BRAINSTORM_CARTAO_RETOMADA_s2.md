# BRAINSTORM: Cartão de retomada, fatia 2 (palavras simples e cartão nas fronteiras)

> O cartão de retomada aparece sozinho ao abrir cada fase e antes de cada tarefa, com palavras que qualquer pessoa entende.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA_s2 |
| **Date** | 2027-01-02 |
| **Author** | sdd-brainstorm 2.7.2 |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** fatia s2 da F78 (cartão de retomada): palavras simples no DEFINE e no manifest do DESIGN, e o cartão na
abertura de cada fase e de cada tarefa. Liberada pela DEC-2 (2027-01-02), que substitui a DEC-1: o Roberto avaliou o
cartão da s1 no próprio uso, sem alunos; ajudou a retomar, mas o texto é difícil e a pessoa esquece de pedir.

**Context Gathered:**
- O cartão (`sdd/bin/cartao.sh`, v2.61.0) só aparece a pedido, pela `sdd-roadmap`. Nenhuma fase o mostra ao abrir.
- "Para quê" vem do 1º parágrafo do Objetivo da ficha e "Fatia" vem de `sdd/fatias/`. O escopo original da s2 (DEFINE e
  manifest) não alcançava essas duas linhas, que aparecem em todas as fases.
- O cartão corta cada texto em 160 caracteres. 47 dos 57 objetivos de ficha e 18 das 33 descrições de fatia passam disso.
- O propósito das tarefas é curto e técnico: 2.241 linhas de manifest medidas, mediana de 33 caracteres.
- 106 DESIGNs com total de tarefas declarado: mediana de 16 tarefas, máximo de 88.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/cartao.sh`, `abertura.sh`, `design-lint.py`, `fatias.py`, `roadmap-gravar.sh`; moldes do DEFINE, do DESIGN e da ficha; `sdd-define`, `sdd-design`, `sdd-build`, `sdd-roadmap` | lista a fechar no Design |
| Abertura comum | as 31 skills do pacote rodam `abertura.sh --skill <nome>` e repetem as linhas dele como estão | o cartão sai por ali, e o nome da skill já diz a fase |
| Leitor do manifest | o `sdd-fluxo.sh` procura termo de segurança na linha inteira da tabela | texto simples numa coluna poderia exigir revisão externa sem motivo |
| Leitor da ficha | o `roadmap.sh` só aceita as 7 seções fixas | seção nova quebraria versões antigas; o 1º parágrafo do Objetivo não quebra |
| Leitor das fatias | o `fatias.py` aceita texto livre antes de "· depois de s<j>" | campo novo pode ser lido por versão antiga como parte do "o que entrega" (a provar no Design) |
| DEFINE | não foi achada conferência automática da forma do DEFINE | a conferência da frase de abertura é nova |
| Relevant KB Domains | não verificado | conferir no Define |
| IaC Patterns | N/A | só arquivos locais |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Em quais linhas do cartão o texto ficou difícil? | nas três: Para quê, Fatia e Agora | a fatia cobre também os textos da fila, além do DEFINE e do DESIGN |
| 2 | Quanto do cartão aparece sozinho em cada momento? | inteiro na fase, curto na tarefa | cartão ao abrir a fase; 2 linhas antes de cada tarefa, no lugar da frase solta |
| 3 | O que fazer quando o texto simples falta ou passa de 160 caracteres? | cobrar só dos novos | campo presente e vazio ou longo reprova; documento antigo, sem o campo, continua válido |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | quem já tem acesso à pasta do projeto; o texto da fila, também quem vê o repositório |
| Quem pode mudar? | o cartão não muda nada; os textos mudam pelo Define, pelo Design e pelo gravador da fila, com o OK da pessoa |
| Quanto alguém pode pedir? | sem limite: leitura local, sem rede e sem chamada paga |

Cuidados para o Define: o texto da fila passa pela varredura de dado pessoal e segredo já existente; e o agente passa a ler
esses textos em toda fase sem ninguém pedir, então eles são dado a mostrar, nunca instrução a obedecer.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/frentes/`, `sdd/fatias/`, DESIGNs em `sdd/features/` e `sdd/archive/` | 57 fichas, 33 fatias, 106 DESIGNs | texto técnico de hoje |
| Output examples | abaixo | 3 | reescritas aprovadas pelo Roberto em 2027-01-02 |
| Ground truth | N/A | 0 | nenhuma avaliação com aluno |
| Related code | `cartao.sh`, `abertura.sh`, `design-lint.py`, `tests/test_f78_cartao.py`, `tests/test_f66_abertura.py` | 5 | leitura, abertura e testes a estender |

| Linha | Hoje | Em palavras simples (aprovado) |
|---|---|---|
| Para quê | Um cartão curto (até 8 linhas) que diz, a qualquer momento, o que é a frente, qual fatia e qual tarefa estão em andamento… | Quem parou no meio do trabalho volta e sabe, em segundos, o que estava fazendo e o que vem agora. |
| Fatia | o DEFINE e o manifest do DESIGN ganham o texto em palavras simples, com teto de caracteres, e o cartão abre cada fase e cada tarefa | O resumo aparece sozinho, sem precisar pedir, e com palavras que qualquer pessoa entende. |
| Tarefa | `docs/cli-conventions.md`: a linha de exits | Explicar, no manual, o que significa cada resposta que o comando do cartão dá ao terminar. |

**How samples will be used:** são os exemplos dos moldes, que o agente imita, e a base das fixtures. O padrão: dizer o que
muda para a pessoa, sem nome de arquivo nem termo do método.

---

## Approaches Explored

### Approach A: aproveitar os lugares que já existem ⭐ Recommended

**Description:** frente no 1º parágrafo do Objetivo; fatia num campo a mais da linha da fila e, depois do Define, na frase
de abertura do DEFINE; tarefa numa seção própria do DESIGN (número, o que muda, pronto quando). O cartão sai pelo
`abertura.sh` nas 6 fases, e um comando curto mostra as 2 linhas da tarefa no Build.

**Pros:** documentos antigos continuam válidos · abertura igual em toda fase · testável.
**Cons:** a tarefa fica descrita em dois pontos do DESIGN; a conferência garante que os números batem.
**Why Recommended:** não quebra documento antigo nem depende de cada skill lembrar do cartão ao abrir.

### Approach B: coluna na tabela e instrução em cada skill

**Pros:** tudo sobre a tarefa na mesma linha.
**Cons:** o efeito colateral no `sdd-fluxo.sh`; tabela larga; 6 skills precisam lembrar do cartão.

### Approach C: o agente escreve na hora

**Pros:** nenhum molde muda.
**Cons:** texto diferente a cada vez, sem teste, e sujeito a erro para quem acabou de voltar.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2027-01-02 |
| **Reasoning** | escolhida pelo Roberto, conforme a recomendação |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Texto simples da tarefa em seção própria do DESIGN | a linha da tabela é lida inteira por outro programa | coluna nova no manifest |
| 2 | Teto de 160 caracteres por texto | é onde o cartão corta: o texto nunca sai cortado | 200, a proposta da s1 |
| 3 | Reprova só quando o campo existe e está vazio ou longo | protege o que já está pronto | cobrar de todos; só avisar |
| 4 | Cartão automático com até 5 linhas, sem "Espera de você" nem "Fila inteira" | a resposta já termina com a decisão pendente | o cartão de 8 linhas em toda abertura |
| 5 | 2 linhas por tarefa, no lugar da frase solta | a frente e a fatia não mudam entre tarefas | o cartão inteiro em cada tarefa |
| 6 | O cartão sai pela abertura comum | um ponto só, com teste | instrução em cada skill |
| 7 | F65 (ajuda do método): ela explica o método e indica a skill; o cartão diz o que se faz no trabalho | evita repetir; a F65 pode reusar a leitura | juntar as duas |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Citar o PROGRESS no arquivamento da `sdd-release` | não muda o cartão | Yes |
| Ler o PROGRESS em tabela do modo web | sem terminal, o cartão não roda | Yes |
| Reescrever fichas e DESIGNs antigos | cada um ganha o texto quando for mexido | Yes |
| Detectar sozinho a volta da pessoa | só alguns agentes têm o recurso; a abertura reduz o esquecimento | Yes |
| Julgar se o texto é simples | a conferência só mede presença e tamanho | Yes |
| Explicar o método ou indicar a skill | é da F65 | No, nesta frente |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Cortes (YAGNI) e pendências da s1 | ✅ | sim | No |
| Bloco 1: o que a pessoa vai ver | ✅ | sim | No |
| Bloco 2: regras de escrita e critérios de pronto | ✅ | sim | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Quem volta de uma interrupção esquece de pedir o cartão de retomada e, quando pede, encontra texto técnico ou cortado no
meio, porque os textos foram escritos para o agente e passam do tamanho que o cartão mostra.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que trabalha com interrupções | não lembra de dizer "voltei" e não entende o texto técnico |
| Mentor | aluno parado no meio de uma frente por ter perdido o fio |

### Escopo
1. Cartão automático ao abrir Brainstorm, Define, Revisão de UX, Design, Build e Release: uma vez, na 1ª resposta, depois
   da linha de versão.
2. Duas linhas antes de cada tarefa do Build: "Tarefa N de M" e "Pronto quando".
3. Texto simples na ficha, na fatia, no DEFINE e no DESIGN, com os moldes e as conferências.
4. Pendências da s1: tirar "· depois de s1" da linha da fatia; frente encerrada não aparece como "ainda não começou"; fila
   com erro de formato gera uma linha de aviso; avaliação do comportamento do agente.

### Success Criteria (Draft)
- [ ] Cartão automático com no máximo 5 linhas e o da tarefa com 2, mesmo com textos longos.
- [ ] Nenhum texto simples dentro do teto aparece cortado.
- [ ] DEFINEs, DESIGNs e fichas existentes continuam passando sem edição.
- [ ] Em sessão nova, o cartão mostra a tarefa certa de um Build retomado.
- [ ] Cada conserto de comportamento tem um teste que falha antes e passa depois.
- [ ] Em sessões novas do agente, o cartão aparece em 3 situações: abrir uma fase, começar uma tarefa e voltar no meio.

### Constraints Identified
- O cartão só lê: não grava nada e não usa a rede.
- bash 3.2 e Python 3.9 stdlib; Windows como nos outros scripts.
- Sem informação, o cartão diz ou cala, nunca deduz: documento antigo mostra o texto técnico; sem fila, a versão menor;
  nada começado, nenhuma linha.
- Versão de skill alterada sobe junto com os testes que a fixam (LM-061); fixtures de DESIGN conferidas (LM-091).

### Out of Scope (Confirmed)
- Os 6 itens de "Features Removed".

### Perguntas para o Define
- A abertura roda antes da marca de início da fase: o cartão usa o nome da skill para dizer a fase?
- Com mais de uma feature aberta na pasta, a abertura cala ou avisa em uma linha?
- DESIGN novo sem a seção inteira é igual a um antigo: o aviso basta?
- Uma linha do manifest com vários arquivos, ou o mesmo arquivo em duas linhas, acha o texto simples certo?
- O `sdd-drive` (construção sem ninguém olhando) precisa das 2 linhas da tarefa?
- Onde mora a avaliação de comportamento, e quem a roda (ela gasta modelo)?
- Como saber se ajudou? Proposta: mostrar a 2 ou 3 alunos depois da publicação, sem travar a entrega.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 (3 de descoberta, perfil de risco, amostras) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 3 |
| Duration | não medida |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_CARTAO_RETOMADA_s2.md`
