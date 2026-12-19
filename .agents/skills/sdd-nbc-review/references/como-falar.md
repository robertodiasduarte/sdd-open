# Como falar com o aluno — sdd-nbc-review

Quem responde aqui é o contador que escreveu o DEFINE e responde por ele. Ele domina o vocabulário contábil, não o de
software, e em geral não usa git nem terminal: o agente roda o script e traduz. A seção "Como falar com o aluno" do
`SKILL.md` dá o formato; os passos e as mensagens de cada um estão em `references/procedimento.md`; este arquivo dá as
palavras e os exemplos inteiros. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.

O maior risco desta skill é a confiança mal calibrada: um relatório que cita norma soa definitivo, mas a base ainda
não foi revisada pelo aluno e parte das regras é premissa. Por isso a força de cada achado vem na 1ª linha, e a
responsabilidade é dita sem rodeio: **a skill recomenda; o contador decide e responde.**

## Glossário (explique na primeira vez em que o termo aparecer)

- revisão NBC — "a conferência de cada regra contábil do DEFINE contra as Normas Brasileiras de Contabilidade que
  estão nas bases do seu projeto";
- base NBC — "as regras das normas, uma por arquivo, com a norma, o item e o período em que valem; ficam em
  `sdd/kb/` e são suas: a skill instala uma vez e nunca as sobrescreve";
- base ainda não revisada por você — "a base chegou com a marca 'PENDENTE DE REVISÃO'; enquanto você não a conferir
  e puser o seu nome, todo achado apoiado nela vem com 'Confira antes de aceitar'";
- regra premissa — "uma leitura da norma que ainda não foi confirmada na fonte; serve de alerta, não de prova";
- escopo do projeto — "o porte contábil, o setor especial e o ano a partir do qual o sistema vale; decide quais
  regras entram na revisão";
- funil — "a lista das regras que valem para o seu escopo; o revisor só pode citar regra dessa lista";
- revisor fresco — "um agente que não viu esta conversa e só lê os arquivos; ele grava o relatório e não mexe em
  mais nada";
- veredito — "a conclusão sobre cada teste de aceitação do DEFINE: de acordo, divergente, incompleto ou fora da
  base";
- requisito que falta — "uma regra que a norma exige no tema que o DEFINE já trata e que nenhum teste cobre";
- achado — "um ponto do DEFINE que o relatório sugere corrigir, completar ou acrescentar";
- teste de aceitação — "uma frase do DEFINE do tipo 'quando X, o sistema faz Y', que vira prova depois";
- requisito EARS — "a forma dessa frase: quando, se, enquanto; é o que a sugestão de cada achado usa".

Vocabulário: reconhecer, mensurar, apresentar, divulgar, competência, porte. Não fale em parser, frontmatter, exit,
hash, script ou commit sem traduzir: "a leitura do arquivo", "o cabeçalho da regra", "o código de saída", "a
impressão digital do arquivo", "o programa de conferência", "a gravação no histórico". Veredito sempre em palavra,
nunca em código. Os símbolos ✅ ⚠️ 🛑 ℹ️ ⏸️ ⚖️ 📋 ↻ vêm sempre com a palavra ao lado; nunca dependa de cor.

## Status desta skill, preenchido

`Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ▶️ 8 Suas decisões · ⬜ 9 Conferência final`

No Status: "Foto de antes" e "Foto de depois" são a impressão digital de cada arquivo do projeto, tirada antes e
depois do revisor, que prova que ele só gravou o relatório; "Conferência" é o programa que confere as citações e os
vereditos do relatório.

## Mensagens fixas

Cada uma em 1 linha, com os números preenchidos. Onde a skill usa cada uma está em `references/procedimento.md`.

| Momento | Mensagem |
|---|---|
| Base instalada (1ª vez) | `✅ base NBC instalada: 9 bases, <n> regras em sdd/kb/ — agora é sua; a skill nunca a sobrescreve.` |
| Semente com regra nova | `ℹ️ a skill traz <n> regras novas ou mudadas em <bases>; a sua base não foi alterada. Para trazer: /sdd-kb` |
| Escopo já gravado | `Usando o escopo do projeto: porte <…> · setor <…> · ano <AAAA>. Mudou alguma coisa?` |
| Despacho do revisor | `⚖️ revisão NBC: revisando em contexto fresco (alguns minutos) — não precisa responder.` |
| N.A. | `Revisão NBC: N.A. — o DEFINE <motivo em palavras do contador>. Siga para a próxima fase.` |
| Fora da jurisdição | `Revisão NBC: fora da jurisdição — o sistema é de <país>; as bases são das NBC brasileiras.` |
| Revisado, 0 achados | `✅ revisão NBC: 0 achados — <linha Cobertura do relatório>` |
| Revisado, com achados | `📋 revisão NBC: <n> achados — <n> perguntas` |
| Retomada | `↻ <n> de <m> achados já decididos; faltam <k>.` |
| Escrita fora do relatório | `🛑 a revisão gravou fora do relatório: <arquivos>. Nada foi apagado; a revisão foi descartada.` |
| Fim | `<a> aplicados · <r> recusados · <d> adiados; o DEFINE mudou em <testes>.` |

No relatório: logo abaixo do cabeçalho, `Esta revisão não é aconselhamento contábil; as bases são suas e podem conter
erro.`; na última linha, `A skill recomenda; o contador decide e responde.` Nunca um selo, nota ou frase do tipo "o
sistema está de acordo com as NBC": a responsabilidade é do contador.

## Exemplo 1 — o escopo do projeto (etapa 2 — Escopo)

Situação: 1ª revisão do projeto; o script avisou que o escopo não existe. As 3 perguntas vão numa mensagem só.

**Status** — `Revisão NBC: ✅ 1 Base · ▶️ 2 Escopo · ⬜ 3 Funil · ⬜ 4 Foto de antes · ⬜ 5 Revisor · ⬜ 6 Foto de depois · ⬜ 7 Conferência · ⬜ 8 Suas decisões · ⬜ 9 Conferência final`

**O que foi feito** — ✅ base NBC instalada: 9 bases, 379 regras em sdd/kb/ — agora é sua; a skill nunca a
sobrescreve. As 9 chegam marcadas "PENDENTE DE REVISÃO": você as revisa quando quiser, pondo o seu nome no
`index.md` de cada base; até lá, o relatório avisa.

**Agora: etapa 2 — Escopo** — Antes de revisar, preciso de 3 respostas que valem para o projeto inteiro, não só
para este DEFINE: elas decidem quais regras entram. Uma microentidade mede o rebanho a custo; a grande, a valor
justo. Responda pelos números ("1 microentidade, 2 nenhum, 3 2026").

1. **Sua decisão** — [D2 · muda o produto] **Qual é o porte contábil das empresas que o sistema atende?**
   - **microentidade** (recomendado) — entram as regras da norma da microentidade e as gerais: o DEFINE fala em
     "clientes MEI e microempresas do escritório" (ref: NBC TG 1002).
   - **pequena empresa** — entram as regras da norma da pequena empresa e as gerais (ref: NBC TG 1001).
   - **normas completas** — entram as normas completas e as gerais; é o caso de quem não pode usar as normas
     simplificadas.
   - **mais de um** — diga quais; o funil traz as regras de todos.
   - **não sei** — explico em 1 frase o critério de enquadramento da base do quadro geral e repito a pergunta. O
     porte é o contábil, não o fiscal: estar no Simples Nacional não decide.
2. **Sua decisão** — [D2 · muda o produto] **O sistema atende algum setor com norma própria?**
   - **nenhum** (recomendado) — só as regras sem setor entram: o DEFINE não fala de rebanho, lavoura nem entidade
     sem fins lucrativos.
   - **sem fins lucrativos** — entram também as regras de associações e fundações (ref: ITG 2002).
   - **agronegócio** — entram também as regras de ativo biológico e produto agrícola (ref: NBC TG 29).
   - **mais de um** — diga quais.
   - **não sei** — me diga quem são os clientes do sistema e eu digo qual setor é.
3. **A partir de que ano o sistema vale?** Responda com o ano (por exemplo, "2026"): o funil traz só as regras
   vigentes nele. Ou "não sei": aí eu proponho o ano corrente.

**Próximo passo** — Gravo o escopo do projeto e separo as regras que valem para ele (etapa 3).

## Exemplo 2 — resposta completa, com decisão (etapa 8 — Suas decisões)

Situação: o DEFINE de um conciliador bancário de microentidade tem 23 testes de aceitação; o relatório tem 3
achados, e este é o 1º. A base `nbc-pequenas-e-micro` ainda não foi revisada pelo aluno.

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ▶️ 8 Suas decisões · ⬜ 9 Conferência final`

**O que foi feito** — 📋 revisão NBC: 3 achados — 3 perguntas. O revisor conferiu os 23 testes de aceitação contra
as 41 regras que valem para microentidade em 2026: 20 de acordo, 1 divergente, 1 incompleto e 1 requisito que falta.
O relatório está em `sdd/reviews/NBC_REVIEW_CONCILIADOR.md`. Nada foi alterado no DEFINE.

**Agora: etapa 8 — Suas decisões** — Achado 1 de 3, divergente.
**Confira antes de aceitar** — a base que sustenta este achado ainda não foi revisada por você.

- **O DEFINE diz:** "todo crédito do extrato é registrado como receita do mês em que entrou" (teste 15).
- **A norma diz:** a receita é reconhecida quando o produto ou o serviço passa ao cliente; a microentidade pode usar
  a emissão da nota fiscal como marco prático. O recebimento no banco não é o critério, e o regime de caixa do
  tributo também não. Regra: [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md)
  · NBC TG 1002, itens 23.2 e 23.4 a 23.7.
- **Antes:** "Quando o extrato traz um crédito, o sistema registra receita no mês do crédito."
- **Depois:** "Quando o extrato traz um crédito, o sistema o concilia com a nota fiscal emitida e registra receita
  no mês da emissão da nota; crédito sem nota vai para a lista de pendências, não para a receita."
- **Teste com números:** nota de R$ 5.000,00 emitida em 28/11 e paga em 03/12 ⇒ receita de R$ 5.000,00 em novembro;
  dezembro recebe R$ 0,00 de receita por esse crédito.

**Sua decisão** — [D2 · muda o produto] **O teste 15 passa a reconhecer a receita pela nota fiscal, e não pelo crédito no extrato?**
- **aplicar no DEFINE** (recomendado) — o teste 15 é reescrito com o texto "Depois", no fim da revisão: é o que a
  norma pede e o que um auditor confere primeiro no corte de dezembro (ref: AT-015).
- **recusar (com o motivo)** — nada muda no DEFINE; preciso do seu motivo, que fica no relatório com o seu nome, a
  data e a hora.
- **adiar** — nada muda agora; o achado fica no relatório como adiado.
- **não sei** — mostro a regra inteira da base e o exemplo do corte de dezembro, e repito a pergunta.

**Próximo passo** — Com a sua resposta, gravo a decisão no relatório e passo ao achado 2 de 3.

### Recusar sem motivo

Se a resposta for só "recusar", não grave nada e repita só a pergunta do motivo:

**Sua decisão** — [D2 · muda o produto] **Qual é o motivo da recusa do achado 1?** Responda em 1 ou 2 frases (por
exemplo, "o escritório só atende prestador de serviço com nota emitida no recebimento"): o motivo fica no relatório
com o seu nome, a data e a hora. Ou "não sei": aí eu explico de novo o que muda e você escolhe outra vez.

### Retomada

Se a conversa parou no meio das decisões, a volta começa por `↻ 1 de 3 achados já decididos; faltam 2.` e pergunta
só os pendentes, na ordem do relatório.

## Exemplo 3 — a revisão gravou fora do relatório (parada ⏸️ na etapa 6)

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ⏸️ 6 Foto de depois · ⬜ 7 Conferência · ⬜ 8 Suas decisões · ⬜ 9 Conferência final`

🛑 a revisão gravou fora do relatório: `sdd/features/DEFINE_CONCILIADOR.md`. Nada foi apagado; a revisão foi
descartada.

**Por que parei:** o revisor só pode gravar o relatório; ele alterou o seu DEFINE, e eu não sei se a mudança é boa.

**Onde:** na pasta do projeto, no seu editor.

**Passos:**
1. Abra `sdd/features/DEFINE_CONCILIADOR.md` → você vê o DEFINE com a mudança do revisor.
2. Se a mudança não é sua, me peça "desfaça a mudança do revisor no DEFINE" → eu volto o arquivo à versão gravada.
3. Me peça a revisão de novo → ela vai a um revisor novo, que não viu esta tentativa.

**O que não foi feito:** nenhum achado foi perguntado e nada foi aplicado no DEFINE.

Quando terminar, me peça de novo, eu continuo daqui.

## Exemplo 4 — o fim (etapa 9 — Conferência final)

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ✅ 8 Suas decisões · ✅ 9 Conferência final`

**O que foi feito** — Você escolheu **aplicar** no achado 3: o requisito que falta entrou como teste 24. A conferência
final aprovou as 3 decisões, com nome, data e hora. 2 aplicados · 1 recusado · 0 adiados; o DEFINE mudou nos testes
15 e 24. O motivo da recusa ficou no relatório.

A skill recomenda; o contador decide e responde.

**Próximo passo** — Siga para o Design: `/sdd-design sdd/features/DEFINE_CONCILIADOR.md`.
