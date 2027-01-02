# UX REVIEW: CARTAO_RETOMADA_s2 — palavras simples e cartão nas fronteiras

> Revisão de UX do cartão automático e do cartão da tarefa, depois do DEFINE e antes do DESIGN.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA_s2 |
| **Date** | 2027-01-02 |
| **Author** | sdd-ux-review 2.10.0 (pipeline autônomo) |
| **DEFINE** | [DEFINE_CARTAO_RETOMADA_s2.md](../features/DEFINE_CARTAO_RETOMADA_s2.md) |
| **Status** | Ready for Design |
| **Lentes** | 1 recomendação · 1 alerta — não mudam o Status |

---

## UX Summary

A pessoa volta de uma interrupção e precisa se achar sem pedir nada. O maior risco é visual: o agente responde em Markdown,
que junta linhas seguidas num parágrafo só, e o cartão viraria um bloco corrido. A recomendação mais forte é o cartão
automático sair como lista, uma informação por item.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | aluno que conduz a frente com o agente, sem saber git |
| **User Goal** | saber em segundos o que estava fazendo e o que vem agora |
| **Primary Pain** | esquece de pedir o cartão; o texto é técnico ou cortado |
| **Business/CX Goal** | menos gente parada no meio de uma frente |
| **Device/Context** | conversa com o agente, no terminal ou no editor; uso interrompido por cliente e e-mail |

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | pede a próxima fase | não lembra em que frente está | nada a fazer |
| Entry | lê a primeira resposta da fase | pular o bloco por parecer cabeçalho | cartão curto, em lista, logo depois da versão |
| Core Action | segue a fase | — | o cartão não se repete na mesma fase |
| Feedback | vê cada tarefa do Build começar | não entender o que está sendo feito | 2 linhas: o que muda e pronto quando |
| Recovery | fila ilegível, ou mais de um trabalho na pasta | achar que a frente sumiu | uma linha com a causa e o que pedir |
| Interrupção → Retomada | volta no meio do Build | perder o fio | "voltei" mostra o cartão completo, com a tarefa |
| Completion | a última tarefa termina | não saber se acabou | "M de M tarefas prontas; falta o teste final" |
| Follow-up | volta a uma frente encerrada | ser mandado recomeçar | "frente encerrada", sem próxima ação de começar |

---

## UX/CX Findings

| Priority | Area | Finding | Recommendation |
|----------|------|---------|----------------|
| MUST | Clareza | linhas seguidas viram um parágrafo só em Markdown | cartão automático e cartão da tarefa em lista (`- Frente: …`), legíveis também sem renderizar |
| MUST | Autoexplicativo | aviso de mais de um trabalho sem dizer o que fazer vira "isso é bug?" | a linha traz os nomes e o que pedir: "diga *onde estou* para escolher" |
| MUST | Confiança | "frente encerrada" seguida de uma próxima ação se contradiz | Agora: "nada a fazer nesta frente" |
| MUST | Confiança | aviso da fila sem conserto | a linha diz que a fila não pôde ser lida e o que pedir: "mostra a fila" |
| SHOULD | Eficiência | o cartão repetido a cada resposta da fase vira ruído | só na abertura, uma vez por fase |
| SHOULD | Clareza | código e nome de arquivo na linha da tarefa competem com o texto simples | com texto simples, a linha não cita o arquivo |
| WONT | Premium | cor, moldura ou emoji no cartão | o destaque já é do Status; outro símbolo competiria com ele |

---

## North Star Checks (Premium + Self-Evident)

| Dimensão | Status | Evidência / Risco |
|----------|--------|-------------------|
| Hierarquia visual em 200ms | ✅ | rótulo na frente de cada item |
| Densidade calibrada | ✅ | até 5 itens na fase e 2 na tarefa |
| Tipografia, movimento, microinterações, surfaces | ✅ | N.A.: texto na conversa |
| Estados vazios | ✅ | nada começado: a fase abre sem cartão |
| Acabamento | ⚠️ | depende da lista (1º MUST) |

| Anti-padrão | Está presente? | Onde / como remover |
|-------------|----------------|---------------------|
| Texto que explica o óbvio | ✅ Não | sem legenda no cartão |
| Estado ambíguo | ❌ Sim | frente encerrada, tratada no 3º MUST |
| Documentação como contrato de UX | ✅ Não | o cartão aparece sem a pessoa conhecer o comando |

**Teste do estranho:** com os textos simples, quem nunca viu a frente diz o que está sendo feito. Com documento antigo, hesita:
é o limite aceito pela regra "cobrar só dos novos".

**Teste do suporte:** "a minha frente sumiu" (fila ilegível) e "por que ele manda começar se já acabou?" (encerrada), os dois
tratados como MUST.

---

## Gamification Strategy

```text
Gamification decision: Not recommended because o contador real "Tarefa N de M" já mostra o progresso; ponto ou medalha competiria com a informação.
```

---

## 60/30/10 Visual Strategy

N.A. — texto na conversa do agente, sem cor nem superfície própria.

## Surface Assignment

N.A. — nenhuma superfície visual.

---

## Interaction Requirements

| Requirement | Why It Matters | Priority |
|-------------|----------------|----------|
| cartão automático uma vez por fase, na 1ª resposta | repetir ensina a pular | MUST |
| mesmos rótulos do cartão a pedido | a pessoa reconhece o bloco | MUST |

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | N.A.: sai com a abertura |
| Empty | nada começado: nenhuma linha |
| Error | `cartao.sh` com falha: nenhuma linha, a fase abre normalmente |
| Success | até 5 itens na fase, 2 na tarefa |
| Partial Data | sem fila: Feature, Para quê, Fase e Agora; fila ilegível: uma linha a mais, com o que pedir |
| Permission Denied | N.A.: leitura da própria pasta |
| Disabled | mais de um trabalho aberto: uma linha com os nomes e o que pedir |

---

## Content and Copy Guidance

| Surface | Guidance |
|---------|----------|
| Texto simples | o que muda para a pessoa, começando por quem ou pelo verbo; sem arquivo, código ou termo do método |
| Pronto quando | algo que a pessoa consegue ver ou que um teste confere |
| Error Copy | o que houve e o que pedir, na mesma linha |

---

## Accessibility and Responsiveness

N.A. — sem superfície visual; o significado está todo em texto.

| Concern | Requirement |
|---------|-------------|
| Mobile | lista quebra sozinha na largura da tela |
| Long content | 160 caracteres por texto |

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|-------|--------|-----------|
| Retomada (Zeigarnik) | OK | é o objetivo da feature |
| Progresso real (Gradiente de meta) | OK | N de M vem da lista de progresso |
| Destaque único (Von Restorff) | ALERTA | negrito nos 5 rótulos competiria com a pergunta em negrito da resposta |
| Sinal de validação real | RECOMENDAÇÃO | 2 ou 3 alunos respondem, sem reler a conversa, qual é a frente e a tarefa |
| Alcance, Escolhas, Convenção, Agrupamento | N.A. | texto sem controle |

---

## Design Handoff

- Cartão automático e cartão da tarefa em lista, sem negrito, com os rótulos do cartão a pedido.
- As 3 linhas de exceção (mais de um trabalho, fila ilegível, frente encerrada) dizem o que pedir ou que não há nada a fazer.
- Com texto simples, a linha da tarefa não cita o arquivo.
- Uma vez por fase.
- Sem gamificação: o contador real basta.
- (lente S) Mostrar a 2 ou 3 alunos depois da publicação. Não é critério de aceite.

Acceptance notes:

- [ ] o cartão aparece em linhas separadas numa resposta real do agente
- [ ] cada linha de exceção traz a causa e o que pedir

---

## Open UX Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2027-01-02 | sdd-ux-review | Initial UX review |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CARTAO_RETOMADA_s2.md`
