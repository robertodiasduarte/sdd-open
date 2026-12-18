# UX REVIEW: Revisor das NBC no Define do aluno (sdd-nbc-review) — s1

> UX/CX review for `SDD_NBC` after DEFINE and before DESIGN

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC |
| **Date** | 2026-12-18 |
| **Author** | ux-review-command (sdd-ux-review 2.8.2) |
| **DEFINE** | [DEFINE_SDD_NBC.md](../features/DEFINE_SDD_NBC.md) |
| **Status** | Ready for Design |
| **Lentes** | 2 recomendações · 0 alertas. Não mudam o Status |

Lidos antes: `UX_REVIEW_F9_FLUXO.md` (marca da decisão com rótulo, `RESULTADO:` + `→`, símbolo sempre com palavra, sem
cor) e o molde de conversa da `sdd-governanca` (`references/como-falar.md`: Status, uma decisão por lacuna, linha fixa
de responsabilidade). O que já foi decidido ali vale aqui.

---

## UX Summary

A interface é texto, em 7 superfícies:
- (1) **a instalação da base** na 1ª vez e o aviso de semente nova;
- (2) **as 3 perguntas do escopo** e a confirmação em 1 linha nas revisões seguintes;
- (3) **a triagem**: N.A. ou fora da jurisdição em 1 mensagem;
- (4) **o relatório** `sdd/reviews/NBC_REVIEW_{F}.md`;
- (5) **a pergunta de decisão**, uma por achado;
- (6) **a saída do `nbc_review.py`**, lida pelo agente;
- (7) **a parada** quando o revisor grava fora do permitido.

O leitor é contador: domina o vocabulário contábil, não o de software. O maior risco é **confiança mal calibrada**: um
relatório que cita norma soa definitivo, mas a base ainda não foi revisada pelo aluno e parte das regras é premissa. Se
o "confira antes de aceitar" não estiver no próprio achado, o aluno aplica a sugestão como se fosse a norma. O segundo
risco é o **relatório longo** num DEFINE bem escrito: o Conciliador tem 23 ATs e quase todos estão de acordo; listar
23 blocos esconde os 2 que importam.

Três achados centrais:
- **Os achados vêm primeiro, os "de acordo" numa tabela curta no fim** (U2).
- **Cada achado diz a força dele na 1ª linha**: "corrigir" ou "confira antes de aceitar", com o motivo (U1).
- **O cabeçalho do relatório diz com que escopo e com que base a revisão foi feita** (U3).

---

## User and Context

| Field | Value |
|-------|-------|
| **Primary User** | Aluno contador, autor do DEFINE; em geral sem git nem terminal; o agente roda a skill e o script |
| **Secondary User** | O autor do SDD Open, que mantém a base mãe e lê os relatórios do gabarito |
| **User Goal** | Saber, achado por achado, onde o DEFINE diverge da NBC, decidir e seguir para o Design |
| **Primary Pain** | Não saber se pode confiar na citação; relatório longo; pergunta técnica sem contexto contábil |
| **Business/CX Goal** | O contador decide e responde; a skill recomenda com prova que ele consegue conferir |
| **Device/Context** | Chat do agente ou terminal, desktop; uma vez por DEFINE, depois do Define |

---

## Journey Map

| Step | User Intent | Emotion/Risk | Interface Need |
|------|-------------|--------------|----------------|
| Before | Terminou o Define | "Preciso mesmo disto?" | A skill diz em 1 frase o que revisa e quanto tempo leva |
| Entry (1ª vez) | Rodar a skill | "O que ela vai instalar no meu projeto?" | Mensagem da instalação: 9 bases, N regras, onde ficaram, que agora são dele e que a skill nunca as sobrescreve |
| Entry (escopo) | Responder porte, setor e ano | "Por que ela quer saber?" | Cada pergunta diz o efeito ("uma microentidade mede o rebanho a custo; a grande, a valor justo") |
| Core Action | Esperar a revisão | "Travou?" | Linha antes do despacho: o que roda e que ele não precisa responder |
| Feedback | Ler o relatório | "Posso confiar?" | Cabeçalho com escopo, data-base das regras e bases não revisadas; cada achado com a força |
| Decision | Aplicar, recusar ou adiar | "E se eu discordar?" | Recusar é legítimo: a pergunta pede o motivo e diz que ele fica registrado |
| Recovery | Revisor gravou fora do permitido; escopo ausente; base apagada | "Estraguei algo?" | Parada com causa, o que não foi feito e o conserto em passos |
| Interrupção → Retomada | Fecha a sessão no meio das decisões | "Perdi o que já decidi?" | As decisões ficam no relatório à medida que são dadas; a volta pergunta só as pendentes |
| Completion | Decidiu tudo | "Acabou?" | Resumo: n aplicados, n recusados, n adiados; o DEFINE mudou em tais ATs; próximo passo |
| Follow-up | Base nova no pacote; mudar o escopo | "Minha base ficou velha?" | Aviso de semente nova com o número de regras; "mudou" na confirmação do escopo |

---

## UX/CX Findings

| # | Severidade | Achado | Evidência | Recomendação |
|---|---|---|---|---|
| U1 | MUST | A força do achado só no fim do bloco é lida depois da sugestão | Princípio 2; AT-007 | 1ª linha do achado: `**Corrigir**` ou `**Confira antes de aceitar** — <motivo: regra premissa · base ainda não revisada por você>`. Nunca cor |
| U2 | MUST | Um bloco por AT esconde os achados num DEFINE bem escrito | Amostra do Conciliador (23 ATs) | Ordem: Achados (divergente → incompleto → requisito que falta) · Fora da base · De acordo (tabela de 1 linha por AT: AT, regra, 1 frase) |
| U3 | MUST | Sem o escopo e a base usados, o relatório não se explica daqui a 1 ano | Teste do estranho; G11 na 2ª camada | Cabeçalho: escopo (porte · setor · ano), data-base das regras, `N das 9 bases ainda não foram revisadas por você: <nomes>` e a cobertura em 1 linha: `<n> ATs: <a> de acordo · <d> divergentes · <i> incompletos · <f> fora da base · <r> requisitos que faltam` |
| U4 | MUST | Citação sem caminho de conferência pede confiança cega | Princípio 2 | Toda citação: id da regra + norma e item, como link para o arquivo da regra em `sdd/kb/` (`[TG1002-23-RECEITA](../kb/nbc-pequenas-e-micro/rules/…)` · NBC TG 1002, item 23.x) |
| U5 | MUST | "Divergente" sem o texto do DEFINE obriga a abrir outro arquivo | Teste do suporte | Cada achado: **O DEFINE diz** (trecho, ≤ 2 linhas) · **A norma diz** (1–2 frases) · **Sugestão** (o AT reescrito em EARS) · **Teste com números** (1 exemplo: valores e resultado) |
| U6 | MUST | Recusa sem motivo é barrada (AT-011); se a pergunta não avisar, o aluno se irrita | Princípio 2 | A opção Recusar já diz "com o motivo; ele fica no relatório"; resposta "recusar" sem motivo ⇒ repete só a pergunta do motivo |
| U7 | MUST | N.A. e fora da jurisdição precisam dizer por quê, ou parecem preguiça da skill | Amostras CBS e SAF-T | `Revisão NBC: N.A. — o DEFINE <motivo em palavras do contador>. Siga para a próxima fase.` · `Revisão NBC: fora da jurisdição — o sistema é de <país>; as bases são das NBC brasileiras.` Sem arquivo |
| U8 | MUST | Mensagens do script cruas (exit, id) no chat | F9 U9 | O agente traduz: quantos, quais, o que fazer. O script segue `RESULTADO: <PALAVRA>` + `→ <conserto>`; símbolo sempre com palavra |
| U9 | SHOULD | Na pergunta do escopo, "porte" é ambíguo (fiscal × contábil) | Teste do suporte ("Simples Nacional conta?") | Opções com a norma junto: `microentidade (NBC TG 1002)`, `pequena empresa (NBC TG 1001)`, `normas completas` , `mais de um` e "não sei" com o critério de enquadramento da base do quadro geral em 1 frase |
| U10 | SHOULD | DEFINE que delega a regra a outro arquivo | Amostra do Conciliador | Linha no cabeçalho: `ℹ️ regra delegada: <arquivo> — não revisado por esta skill` |
| U11 | SHOULD | Aviso de semente nova sem efeito claro | AT-002 | `ℹ️ a skill traz <n> regras novas ou mudadas em <bases>; a sua base não foi alterada. Para trazer: /sdd-kb` |
| U12 | COULD | Revisar de novo um DEFINE já revisado | Continuidade | O relatório novo cita a data do anterior e quantos achados repetem |
| U13 | WONT | Nota ou selo de "conformidade NBC" | Gamificação | Dispensado: selo vira argumento de que o sistema "está de acordo com as normas", e a responsabilidade é do contador |

---

## North Star Checks (Premium + Self-Evident)

| Check | Status | Note |
|---|---|---|
| Hierarquia em 200 ms | OK com U2, U3 | Cobertura e achados antes de tudo |
| Estado ambíguo | MUST U1, U6 | Força do achado e recusa explicadas no lugar |
| Erro com causa e conserto | MUST U8 | `RESULTADO:` + `→`; parada com passos |
| Um símbolo por significado | OK | `✅ ⚠️ 🛑 ℹ️ ⏸️`, sempre com palavra |
| Teste do estranho | OK com U3, U4, U5 | O relatório se explica sem a conversa |
| Teste do suporte | OK com U6, U7, U9 | "isso é bug?", "por que N.A.?", "Simples conta?" respondidos |

---

## Gamification Strategy

Dispensada (U13).

---

## 60/30/10 Visual Strategy

N.A.: texto de chat, terminal e Markdown, sem cor. A hierarquia vem da ordem (U2, U3) e dos títulos.

---

## Surface Assignment

| Surface | Quem lê | Papel |
|---|---|---|
| Instalação e aviso de semente | aluno, via agente | O que entrou no projeto e de quem é |
| Perguntas e confirmação do escopo | aluno | Fixar porte, setor e ano |
| Triagem | aluno | N.A. ou fora da jurisdição, com o motivo |
| Relatório `NBC_REVIEW_{F}.md` | aluno; autor no gabarito | Achados com força, citação conferível e decisão |
| Pergunta por achado | aluno | Aplicar, recusar com motivo, adiar |
| Saída do `nbc_review.py` | agente | Exit + `RESULTADO:` + `→` |
| Parada da fronteira | aluno, via agente | O revisor gravou fora do permitido |

---

## Interaction Requirements

- Uma pergunta por achado, na ordem do relatório; nunca "aplicar todos" (DEFINE AT-010).
- A decisão é gravada no relatório na hora em que é dada (quem, UTC, motivo), para a retomada perguntar só as pendentes.
- Aplicar reescreve o AT do DEFINE mostrado antes e depois na pergunta; mudança além do mostrado ⇒ pergunta de novo.
- A confirmação do escopo vem antes do despacho do revisor; "mudou" reabre só a pergunta mudada.

---

## Required States

| Estado | Superfície | O que aparece |
|---|---|---|
| Primeira vez | instalação | `✅ base NBC instalada: 9 bases, <n> regras em sdd/kb/ — agora é sua; a skill nunca a sobrescreve.` |
| Base já existe | instalação | nada, ou o aviso U11 |
| Escopo ausente | funil/conferir | as 3 perguntas (U9) |
| Revisando | despacho | `⚖️ revisão NBC: revisando em contexto fresco (alguns minutos) — não precisa responder.` |
| N.A. / jurisdição | triagem | U7, sem arquivo |
| Sucesso, 0 achados | relatório | `✅ revisão NBC: 0 achados — <cobertura>` e o relatório com a tabela de acordo |
| Sucesso, com achados | relatório + perguntas | `📋 revisão NBC: <n> achados — <n> perguntas` |
| Parcial | retomada | `↻ <n> de <m> achados já decididos; faltam <k>.` |
| Erro (fronteira) | parada | `🛑 a revisão gravou fora do relatório: <arquivos>. Nada foi apagado; a revisão foi descartada.` + passos |
| Erro (relatório inválido) | conferir | o agente refaz uma vez; 2ª falha ⇒ parada com o motivo em palavras |

---

## Content and Copy Guidance

- Vocabulário do contador: reconhecer, mensurar, divulgar, competência, porte; nunca "parser", "frontmatter", "exit".
- Veredito em palavra, nunca código: "de acordo", "divergente", "incompleto", "fora da base", "requisito que falta".
- CTA com verbo: "Aplicar no DEFINE", "Recusar (com o motivo)", "Adiar".
- Linha fixa no fim do relatório: `A skill recomenda; o contador decide e responde.`
- Aviso fixo sob o cabeçalho: `Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.`

---

## Accessibility and Responsiveness

N.A. — sem superfície visual: texto em chat, terminal e Markdown; significado nunca só por cor (U1, U8).

### Responsiveness

N.A. — texto.

---

## Lentes cognitivas (não bloqueiam)

| Lente | Status | Evidência |
|---|---|---|
| L1, L4, L6 | N.A. | Sem tela |
| L2 Escolhas por passo | OK | 3 opções + "não sei" por achado |
| L3 Retomada | RECOMENDAÇÃO | A retomada pergunta só os pendentes (Required States, Parcial) |
| L5 Progresso real | RECOMENDAÇÃO | "achado 2 de 5" na pergunta, contado do relatório |
| L7 Agrupamento | OK | Achados agrupados por veredito (U2) |
| S Sinal de validação | — | Taxa de achados aplicados × recusados por caso, no gabarito |

---

## Design Handoff

- **Relatório:** template `assets/NBC_REVIEW_TEMPLATE.md` com cabeçalho (U3, U10), aviso fixo, achados (U1, U4, U5), fora da base, de acordo (U2), decisões (AT-011) e linha fixa.
- **Conferir:** o `nbc_review.py conferir` lê o relatório pelas âncoras do template (força, regra, AT, decisão); o template é o contrato entre o revisor, o script e o aluno.
- **Perguntas:** formato do `PERGUNTA_DECISAO.md`, marca `[D2 · muda o produto]`, "achado N de M" (L5), recusa com motivo (U6).
- **Escopo:** `sdd/NBC_ESCOPO.md` com 3 campos e as opções de U9; confirmação em 1 linha.
- **Mensagens fixas:** as de Required States e U7, U11.
- **Como medir depois (S):** no gabarito, achados esperados achados / total, e falsos achados por caso.
- **Notas de aceite:** o gabarito (AT-009) usa os 10 relatórios gravados; o texto do relatório é conferido por âncora, não por frase inteira.

---

## Open UX Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-18 | ux-review-command | Versão inicial |

---

## Next Step

`/sdd-design sdd/features/DEFINE_SDD_NBC.md`
