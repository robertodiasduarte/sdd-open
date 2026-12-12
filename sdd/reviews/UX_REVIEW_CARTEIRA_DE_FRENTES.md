# UX REVIEW: CARTEIRA_DE_FRENTES — fatia 1, a conta da frente

> UX/CX review for `CARTEIRA_DE_FRENTES` after DEFINE and before DESIGN. A interface é a conversa da `sdd-roadmap` com
> o aluno (perguntas, veredito, avisos) e as mensagens do `carteira.sh` e do gravador no terminal.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES |
| **Date** | 2026-12-11 |
| **Author** | ux-review-command |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES.md](../features/DEFINE_CARTEIRA_DE_FRENTES.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas — não mudam o Status |

---

## UX Summary

O aluno quer saber, em poucos minutos, se a ideia vale as horas que vai custar. O maior risco é o formulário: somadas
às 5 perguntas da ficha e à da investigação, as 4 da conta levam a primeira inclusão a 10 perguntas (13 com a tese da
fatia 2), e formulário longo o aluno preenche de qualquer jeito. A recomendação mais forte é inverter a ordem: o
esforço e a conta vêm primeiro, o "não fazer" termina ali, e a ficha da frente que entra pergunta só objetivo e
funções; benefícios e prioridade saem rascunhados da conta, para o aluno corrigir no resumo antes de gravar.

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno contador, sem experiência de programação, incluindo uma frente no próprio aplicativo |
| **User Goal** | Decidir se faz a frente agora, em pedaços, depois ou nunca |
| **Primary Pain** | Não sabe se a frente se paga; a conta de cabeça esquece o custo de manter |
| **Business/CX Goal** | O aluno escolhe bem a primeira frente e a termina; menos frentes que nunca se pagam |
| **Device/Context** | Conversa com o agente no terminal ou no app de janela; momento calmo, de planejamento; repetido a cada ideia |

---

## Journey Map

| Passo | Intenção | Emoção / risco | Atrito | O sistema confirma | Quando falha |
|---|---|---|---|---|---|
| Antes | ter uma ideia e querer pô-la na fila | entusiasmo; quer começar já | — | — | — |
| Entrada | "põe isso na fila" | receio de ser barrado | 10 perguntas na primeira vez | quantas perguntas são e para quê (U-01) | o aluno desiste ou chuta números |
| Ação central | responder as 4 perguntas | insegurança com os números | não saber o volume ou o custo de manter | o que foi entendido, com a unidade (U-03) | "não sei" leva a "sem conta", sem culpa (U-06) |
| Feedback | ler o veredito | alívio ou frustração | número sem contexto | o veredito primeiro, depois os 3 números e a hipótese mais frágil (U-02) | — |
| Recuperação | discordar do veredito | sentir-se julgado | ter de justificar | que a decisão é dele, com 1 frase de motivo (U-07) | gravador recusa motivo vazio com o conserto |
| Interrupção / retomada | parar no meio das perguntas | perder o que respondeu | recomeçar do zero | o que já foi respondido (lente L3) | — |
| Conclusão | ver a frente na fila, ou fora dela | satisfação | — | onde a frente entrou, ou as horas poupadas (U-08) | gravador recusa reais em texto público, com o conserto (U-09) |
| Follow-up | revisão semanal | — | frente "sem conta" esquecida | a revisão lembra das frentes sem conta | — |

---

## UX/CX Findings

| ID | Prioridade | Achado | Recomendação |
|---|---|---|---|
| U-01 | MUST | A primeira inclusão chega a 10 perguntas (5 da ficha, 1 da investigação, 4 da conta). Viola "se tem que explicar, está errado": o próprio DEFINE diz que formulário longo vira resposta de qualquer jeito. A 1ª pergunta da conta ("quem faz hoje e como") repete os Benefícios ("para quem é, e o que melhora"), e a prioridade vira redundante com o veredito. | Ordem nova: o esforço e as 4 da conta primeiro (o esforço é entrada da conta), depois o veredito. "Não fazer" aceito ⇒ grava e termina ali, com 5 perguntas. Senão, a ficha pergunta só Objetivo e Principais funções; os Benefícios saem rascunhados da 1ª resposta da conta e a Prioridade sai do veredito (fazer agora ou fatiar ⇒ alta; estacionar ⇒ baixa), os dois mostrados no resumo antes do OK de gravar, onde o aluno corrige se quiser; a pergunta da investigação fica como hoje. De 10 para 8 perguntas, e o "não fazer" para em 5. **Aceito pelo Roberto em 2026-12-11.** |
| U-02 | MUST | Sem hierarquia, 6 números (líquido, payback, equilíbrio, 2 custos por unidade, veredito) competem. | Bloco fixo, nesta ordem: o veredito em negrito numa linha; "Se paga em …"; "Só se paga com pelo menos N … por mês (hoje: M)"; "Custo de cada …: hoje R$ X; com a solução R$ Y"; a frase de ordem de grandeza. A conta por extenso só se o aluno pedir. |
| U-03 | MUST | Pergunta de número sem exemplo e sem unidade gera "muitas" e "depende". | Cada pergunta com um exemplo do escritório e a unidade esperada; o agente repete o que entendeu, com a unidade ("600 por mês, 2 minutos cada: 20 horas por mês"). Ver o texto proposto abaixo. |
| U-04 | MUST | "Payback" e "ponto de equilíbrio" são termos que o DEFINE exige (AT-010), mas sozinhos pedem explicação. | Na primeira vez, o termo com a explicação junto: "se paga em 5 meses (o payback: o tempo para recuperar as horas investidas)". Glossário da skill com os 2 termos e os 4 vereditos. |
| U-05 | MUST | "Fatiar" sem o próximo passo deixa o aluno sem saber o que fazer. | O veredito fatiar vem com a pergunta "Qual é o menor pedaço que já devolve alguma coisa?" e oferece refazer a conta só do pedaço. |
| U-06 | MUST | "Sem conta" e "no melhor caso" são estados novos que podem parecer erro. | Texto próprio para cada um: o que faltou, que a frente entrou mesmo assim e quando a pergunta volta (revisão semanal). Nunca a palavra "erro". |
| U-07 | SHOULD | Contrariar o veredito pode soar como desobedecer. | "A decisão é sua. Em uma frase, por que seguir outro caminho? Fica registrado para você comparar depois." |
| U-08 | SHOULD | "Não fazer" pode parecer derrota. | Confirmação com as horas poupadas: "Fora da fila: você poupou cerca de 60 horas." A lista de "não fazer" mostra o total poupado (gamificação honesta, abaixo). |
| U-09 | MUST | Mensagens do gravador e do script (reais em texto público, motivo vazio, quebra de linha, obrigatória sem descrição) precisam de causa e conserto. | Cada recusa em 2 linhas: 🛑 a causa em palavras, e → o conserto com o exemplo. Ex.: "🛑 O quadro publicado não mostra valores em reais (no Benefícios: "R$ 1.600")." / "→ escreva em horas ("20 horas por mês") ou tire o valor." |
| U-10 | SHOULD | O aviso de repositório público em toda pergunta cansa. | Uma vez por inclusão, só quando a resposta traz reais, antes de gravar: "Este valor fica guardado no projeto. Se o repositório for público, qualquer pessoa o vê. Prefere responder em horas?" |
| U-11 | SHOULD | Obrigatória precisa ser reconhecida sem pergunta a mais. | O agente reconhece pela descrição e confirma: "Parece conserto de algo que já está no ar: entra sem conta, com um teto de horas. Certo?"; o aluno diz o defeito numa frase e o teto em horas. |
| U-12 | COULD | O aluno iniciante não tem valor da hora. | Quando a resposta vier em reais e faltar a hora: "Quanto você ganha por hora hoje, em qualquer trabalho? Pode ser uma conta aproximada." |
| U-13 | WONT | Uma calculadora visual ou gráfico de payback. | Fora do escopo da rodada (DEFINE, Out of Scope); a conversa resolve. |

---

## North Star Checks (Premium + Self-Evident)

### Premium (padrão de qualidade percebida)

- Um símbolo por significado, sempre com palavra: ✅ fazer agora · ✂️ fatiar · ⏸️ estacionar · ⛔ não fazer · ➖ sem
  conta. Nenhum veredito usa só cor ou só símbolo.
- Números no formato brasileiro, sempre com unidade: "R$ 1,67", "460 transações por mês", "5 meses".
- Erro com causa e conserto (U-09).

### Self-Evident / Zero-Explanation

- Teste do estranho: um contador que nunca viu a skill lê o bloco do U-02 e sabe o que fazer? Sim, se o veredito vem
  primeiro e o "fatiar" traz o próximo passo (U-05).
- Teste do suporte: a pergunta previsível é "por que deu não fazer, se a ideia é boa?". Resposta na própria tela: a
  linha "só se paga com pelo menos N por mês" e a saída de contrariar com o motivo (U-07).

---

## Gamification Strategy

Recomendada, honesta: a lista de "não fazer" soma as horas poupadas ("3 frentes fora da fila: 120 horas poupadas").
É o único número que premia dizer não, que é o comportamento que a frente quer ensinar. Sem pontos, medalhas ou
ranking.

---

## 60/30/10 Visual Strategy

N.A. — sem superfície visual: conversa e terminal.

---

## Surface Assignment

N.A. — sem superfície visual.

---

## Interaction Requirements

- Uma pergunta por vez, sempre com "não sei".
- Depois de cada resposta numérica, o agente repete o que entendeu, com a unidade, antes da próxima pergunta.
- Os números vêm do `carteira.sh`, nunca da conta de cabeça do agente.
- Nenhuma gravação sem o OK de sempre da fila.

---

## Required States

| State | Required UX |
|-------|-------------|
| Loading | N.A. — a conta é instantânea |
| Empty | Lista de "não fazer" vazia: "Nenhuma frente fora da fila ainda." |
| Error | U-09: causa e conserto, sem gravar nada |
| Success | Bloco do U-02, depois onde a frente entrou na fila |
| Partial Data | "Sem conta" e "no melhor caso" (U-06) |
| Permission Denied | N.A. |
| Disabled | Obrigatória: "entra sem conta, com teto de N horas" (U-11) |

---

## Content and Copy Guidance

| Surface | Guidance |
|---------|----------|
| Primary CTA | O veredito como verbo: "Fazer agora", "Fatiar", "Estacionar", "Não fazer" |
| Helper Text | Exemplo e unidade em cada pergunta (texto abaixo) |
| Error Copy | U-09 |
| Confirmation | U-08 e "A F7 entrou na fila em 3º lugar." |
| Empty State | Lista vazia de "não fazer" (Required States) |

**Texto proposto das 4 perguntas** (o Design ajusta só a forma):

1. "Hoje, quem faz isso e como? Diga o cargo, não o nome (ex.: o auxiliar baixa o extrato e confere linha por linha na planilha)."
2. "Quantas vezes por mês isso acontece, e quanto tempo leva cada vez? (ex.: 600 transações, 2 minutos cada). Se o ganho for dinheiro, diga quanto entra ou deixa de sair por mês."
3. "Quanto vale a hora de quem faz? (ex.: R$ 50). Pode responder 'não sei' se as outras respostas vierem em horas."
4. "Depois de pronta, quanto ela custa por mês para manter? Some ferramenta ou IA (assinatura e consumo), gente revisando, e o tempo com exceções e acompanhamento (ex.: R$ 300 e 6 horas). Se a ferramenta cobra por uso, multiplique o preço de cada uso pelas vezes por mês de hoje."

**Texto proposto do resultado** (caso do AT-003):

> **✅ Fazer agora.**
> Se paga em cerca de 5 meses (o payback: o tempo para recuperar as 40 horas da implantação), já descontado o custo de manter.
> Só se paga em 12 meses com pelo menos 460 transações por mês (o ponto de equilíbrio); hoje são 600.
> Custo de cada transação: hoje R$ 1,67; com a solução, R$ 1,00.
> A conta é de ordem de grandeza: serve para separar 5 semanas de 30 anos, não 5 de 6 meses.

**Texto proposto dos estados parciais:**

- Sem conta: "➖ Sem conta: faltou <o quê>. A frente entra na fila assim mesmo; na revisão semanal eu pergunto de novo."
- Melhor caso: "➖ Sem veredito ainda: no melhor caso, sem o custo de manter, ela se paga em cerca de N meses. Com o custo de manter, posso dizer se vale."
- Nunca se paga: "⛔ Não fazer: o custo de manter (12 horas por mês) é maior que o que ela devolve (10 horas). Ela nunca se paga."

---

## Accessibility and Responsiveness

N.A. — sem superfície visual: conversa e terminal; o significado nunca vai só por cor ou por símbolo (Premium).

### Responsiveness

N.A. — texto corrido; linhas do bloco do resultado curtas, para caber numa janela estreita.

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|---|---|---|
| L2 Escolhas por passo | OK | uma pergunta por vez; o veredito tem 4 valores e só 1 aparece |
| L3 Retomada | RECOMENDAÇÃO | parar no meio das 4 perguntas perde as respostas; ao retomar, o agente mostra o que já foi respondido e pergunta só o que falta |
| L5 Progresso real | RECOMENDAÇÃO | dizer "pergunta 2 de 4" na conta |
| L6 Destaque único | OK | só o veredito em negrito (U-02) |
| S Sinal de validação real | RECOMENDAÇÃO | parcela das inclusões com veredito (não "sem conta"); quantos "não fazer"; quantos vereditos contrariados e por quê |
| L1, L4, L7 | N.A. | sem tela, sem padrão de mercado a seguir, sem formulário de campos |

---

## Design Handoff

- Ordem da inclusão conforme a decisão do U-01.
- Bloco do resultado fixo (U-02), com os textos propostos; números só do `carteira.sh`.
- Glossário da `sdd-roadmap`: payback, ponto de equilíbrio, fazer agora, fatiar, estacionar, não fazer, sem conta, obrigatória.
- Mensagens de recusa do gravador e do script no formato 🛑 causa / → conserto (U-09).
- Aviso de repositório público uma vez por inclusão, só com reais (U-10).
- Lista de "não fazer" com o total de horas poupadas.
- Como medir depois: sinal S das lentes.
- Notas de aceite: o AT-001 e o AT-010 conferem as 4 perguntas, as palavras payback e ponto de equilíbrio e a frase de ordem de grandeza no texto da skill.

---

## Open UX Questions

- U-01: decidido em 2026-12-11 (Roberto): conta primeiro, ficha encurtada.
- O teste com 5 alunos (em paralelo) usa o texto proposto acima.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-11 | ux-review-command | U-01 aceito pelo Roberto |
| 1.0 | 2026-12-11 | ux-review-command | U-01 a U-13, texto das 4 perguntas e do resultado |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md`.
