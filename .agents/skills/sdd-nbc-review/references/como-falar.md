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
- correção — "o DEFINE manda fazer diferente do que a norma manda";
- aprimoramento — "o DEFINE vai na direção certa, mas falta algo que a norma exige";
- recomendação — "o DEFINE está de acordo, mas a regra em que ele se apoia ainda é premissa ou tem fontes que
  divergem; aplicar grava essa premissa no DEFINE, para ninguém tratá-la como certeza";
- teste de aceitação — "uma frase do DEFINE do tipo 'quando X, o sistema faz Y', que vira prova depois";
- requisito EARS — "a forma dessa frase: quando, se, enquanto; é o que a sugestão de cada achado usa";
- novidades da skill — "as regras novas ou mudadas que uma versão nova da skill traz; a sua base não muda sozinha:
  você vê cada uma e decide trazer, recusar ou adiar";
- trazer — "copiar a regra da skill para a sua base, com o log e o índice da base anotados";
- ficha do ato — "o resumo de uma decisão ou solução de consulta que sustenta a regra: o que decidiu, a quem obriga e
  se ainda pode mudar; vem junto com a regra que a cita";
- você mudou esta regra — "o texto da regra na sua base não é nenhuma versão que a skill publicou: foi editado por
  você ou por alguém do projeto";
- regra que substitui outra — "quando a norma é revisada, a regra antiga fica, com data final, e a nova começa no
  dia seguinte; as duas vêm juntas, para não valerem duas regras na mesma data";
- jurisdição — "o país cujas normas valem para o sistema; as bases são das NBC brasileiras".

Vocabulário: reconhecer, mensurar, apresentar, divulgar, competência, porte. Não fale em parser, frontmatter, exit,
hash, script ou commit sem traduzir: "a leitura do arquivo", "o cabeçalho da regra", "o código de saída", "a
impressão digital do arquivo", "o programa de conferência", "a gravação no histórico". Veredito sempre em palavra,
nunca em código. Os símbolos ✅ ⚠️ 🛑 ℹ️ ⏸️ ⚖️ 📋 ↻ vêm sempre com a palavra ao lado; nunca dependa de cor.

## Status desta skill, preenchido

`Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ▶️ 8 Suas decisões · ⬜ 9 Conferência final · ⬜ 10 Novidades`

No Status: "Foto de antes" e "Foto de depois" são a impressão digital de cada arquivo do projeto, tirada antes e
depois do revisor, que prova que ele só gravou o relatório; "Conferência" é o programa que confere as citações e os
vereditos do relatório; "Novidades" são as regras novas ou mudadas e as fichas de ato que esta versão da skill traz, e fica `➖`
quando não há nenhuma ou quando você escolhe vê-las na próxima revisão.

## Mensagens fixas

Cada uma em 1 linha, com os números preenchidos. Onde a skill usa cada uma está em `references/procedimento.md`.

| Momento | Mensagem |
|---|---|
| Base instalada (1ª vez) | `✅ base NBC instalada: 9 bases, <n> regras em sdd/kb/ — agora é sua; a skill nunca a sobrescreve.` |
| Semente com regra nova (etapa 1) | `ℹ️ a versão <versão> da skill traz <n> regras novas e <m> mudadas (<Base>: <k> · <Base>: <k>); a sua base não foi alterada.` · com ficha de ato, antes do ponto e vírgula: ` e <a> fichas de ato` |
| Escopo já gravado | `Usando o escopo do projeto: porte <…> · setor <…> · ano <AAAA>. Mudou alguma coisa?` |
| Despacho do revisor | `⚖️ revisão NBC: revisando em contexto fresco (alguns minutos) — não precisa responder.` |
| N.A. | `Revisão NBC: N.A. — o DEFINE <motivo em palavras do contador>. Siga para a próxima fase.` |
| Fora da jurisdição | `Revisão NBC: fora da jurisdição — o sistema é de <país>; o DEFINE diz: "<trecho>". As bases são das NBC brasileiras.` |
| Fora da jurisdição sem o trecho | `o descarte por outro país precisa do trecho do DEFINE que nomeia o país; achei termos contábeis: <termos>.` + `→ revise o DEFINE ou cite o trecho na linha Jurisdição` |
| Revisado, 0 achados | `✅ revisão NBC: 0 achados — <linha Cobertura do relatório>` |
| Revisado, com achados | `📋 revisão NBC: <n> achados (<c> correções · <a> aprimoramentos · <r> recomendações) — <n> perguntas` |
| Revisão anterior guardada | `↻ a revisão anterior, com as suas decisões, ficou guardada em <caminho>.` |
| Retomada | `↻ <n> de <m> achados já decididos; faltam <k>.` |
| Escrita fora do relatório | `🛑 a revisão gravou fora do relatório: <arquivos>. Nada foi apagado; a revisão foi descartada.` |
| A revisão mexeu na skill | `🛑 a revisão mexeu na própria skill (<pasta>): <arquivos>. Nada foi apagado; a revisão foi descartada. Reinstale a skill antes de revisar de novo.` |
| Programa alterado | `🛑 o programa de conferência da skill foi alterado; reinstale a skill antes de revisar.` |
| Fim | `<a> aplicados · <r> recusados · <d> adiados; o DEFINE mudou em <testes>.` |
| Regra trazida | `✅ <código> trazida para <base>; log e índice anotados.` |
| Atos que vêm com a regra | `Com ela vêm <n> atos: <código> (<situação>; obriga <quem>), <…>.` |
| Ato que você mudou | `⚠️ você mudou o ato <código> na sua base; ele ficou como está. Quer comparar com o da skill?` |
| Ficha do ato trazida | `✅ ficha do ato <código> trazida para <base>; o antes e o depois ficaram no log.` |
| Regra recusada | `<código> recusada: não volta enquanto o texto da skill for o mesmo; a sua base não foi alterada.` |
| Regra adiada | `<código> adiada: volta na próxima revisão; a sua base não foi alterada.` |
| Já decidida | `ℹ️ esta versão de <código> já foi decidida em <DD/MM/AAAA> (<decisão>); nada foi gravado.` |
| Retomada das novidades | `↻ <k> de <n> regras já decididas; faltam <m>.` |
| Fim das novidades | `✅ <t> trazidas · <r> recusadas · <a> adiadas` |

Na ficha de cada regra nova ou mudada, as datas vão em DD/MM/AAAA, a base pelo nome (Ativos, Receitas e
passivos…), e a última linha é sempre `A skill recomenda; o contador decide e responde.` No registro
`sdd/NBC_SEMENTE.md`, a data e a hora vão em UTC (`AAAA-MM-DDTHH:MMZ`).

No relatório: logo abaixo do cabeçalho, `Esta revisão não é aconselhamento contábil; as bases são suas e podem conter
erro.`; na última linha, `A skill recomenda; o contador decide e responde.` Nunca um selo, nota ou frase do tipo "o
sistema está de acordo com as NBC": a responsabilidade é do contador.

## Exemplo 1 — o escopo do projeto (etapa 2 — Escopo)

Situação: 1ª revisão do projeto; o script avisou que o escopo não existe. As 3 perguntas vão numa mensagem só.

**Status** — `Revisão NBC: ✅ 1 Base · ▶️ 2 Escopo · ⬜ 3 Funil · ⬜ 4 Foto de antes · ⬜ 5 Revisor · ⬜ 6 Foto de depois · ⬜ 7 Conferência · ⬜ 8 Suas decisões · ⬜ 9 Conferência final · ⬜ 10 Novidades`

**O que foi feito** — ✅ base NBC instalada: 9 bases, 383 regras em sdd/kb/ — agora é sua; a skill nunca a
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

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ▶️ 8 Suas decisões · ⬜ 9 Conferência final · ⬜ 10 Novidades`

**O que foi feito** — 📋 revisão NBC: 3 achados (1 correção · 2 aprimoramentos · 0 recomendações) — 3 perguntas. O revisor conferiu os 23 testes de aceitação contra
as 41 regras que valem para microentidade em 2026: 20 de acordo, 1 divergente, 1 incompleto e 1 requisito que falta.
O relatório está em `sdd/reviews/NBC_REVIEW_CONCILIADOR.md`. Nada foi alterado no DEFINE.

**Agora: etapa 8 — Suas decisões** — Achado 1 de 3, correção.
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
- **adiar (com o motivo)** — nada muda nos testes; o DEFINE ganha uma linha de pendência com o seu motivo, para o Design
  ler.
- **não sei** — mostro a regra inteira da base e o exemplo do corte de dezembro, e repito a pergunta.

**Próximo passo** — Com a sua resposta, gravo a decisão no relatório e passo ao achado 2 de 3.

### Recusar ou adiar sem motivo

Se a resposta for só "recusar" (ou só "adiar"), não grave nada e repita só a pergunta do motivo:

**Sua decisão** — [D2 · muda o produto] **Qual é o motivo da recusa do achado 1?** Responda em 1 ou 2 frases (por
exemplo, "o escritório só atende prestador de serviço com nota emitida no recebimento"): o motivo fica no relatório
com o seu nome, a data e a hora. Ou "não sei": aí eu explico de novo o que muda e você escolhe outra vez.

### Trocar uma decisão

Se a pessoa muda de ideia sobre um achado já decidido, pergunte o motivo da troca antes de gravar: a decisão antiga fica
no relatório, logo abaixo da nova, com o nome e a data dela.

### Retomada

Se a conversa parou no meio das decisões, a volta começa por `↻ 1 de 3 achados já decididos; faltam 2.` e pergunta
só os pendentes, na ordem do relatório.

## Exemplo 3 — a revisão gravou fora do relatório (parada ⏸️ na etapa 6)

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ⏸️ 6 Foto de depois · ⬜ 7 Conferência · ⬜ 8 Suas decisões · ⬜ 9 Conferência final · ⬜ 10 Novidades`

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

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ✅ 8 Suas decisões · ✅ 9 Conferência final · ➖ 10 Novidades`

**O que foi feito** — Você escolheu **aplicar** no achado 3: o requisito que falta entrou como teste 24. A conferência
final aprovou as 3 decisões, com nome, data e hora. 2 aplicados · 1 recusado · 0 adiados; o DEFINE mudou nos testes
15 e 24. O motivo da recusa ficou no relatório.

A skill recomenda; o contador decide e responde.

**Próximo passo** — Siga para o Design: `/sdd-design sdd/features/DEFINE_CONCILIADOR.md`.

## Exemplo 5 — a oferta das novidades (fim da etapa 9, começo da etapa 10)

Situação: o aluno atualizou o pacote; no começo da revisão, a etapa 1 disse, em 1 linha e sem pergunta,
`ℹ️ a versão 1.1.0 da skill traz 3 regras novas e 2 mudadas (Ativos: 2 · Receitas e passivos: 3); a sua base não foi alterada.`
A revisão terminou com 2 achados aplicados. Agora vem a oferta, na mesma resposta do fim.

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ✅ 8 Suas decisões · ✅ 9 Conferência final · ▶️ 10 Novidades`

**O que foi feito** — A conferência final aprovou as 2 decisões, com nome, data e hora. 2 aplicados · 0 recusados ·
0 adiados; o DEFINE mudou nos testes 4 e 9.

A skill recomenda; o contador decide e responde.

**Agora: etapa 10 — Novidades** — A versão nova da skill traz 5 regras novas ou mudadas para as suas bases de
Ativos e de Receitas e passivos. A sua base não mudou: você vê cada regra, com o texto de hoje e o da versão nova,
e decide uma por vez.

**Sua decisão** — [auto · de rotina] **Quer ver agora as 5 regras novas ou mudadas da skill?**
- **ver agora** (recomendado) — mostro uma regra por vez, com o antes e o depois; nada entra na sua base sem o seu
  "trazer".
- **na próxima revisão** — nada muda agora; a próxima revisão das NBC avisa de novo.
- **não sei** — explico em 2 frases o que cada escolha faz na sua base e repito a pergunta.

**Próximo passo** — Com "ver agora", mostro a regra 1 de 5; senão, sigo para o Design.

## Exemplo 6 — uma ficha, com regra que substitui outra (etapa 10 — Novidades)

Situação (ilustrativa: na base de hoje nenhuma regra substitui outra): é a regra 2 de 5. A regra nova
`TG06-49-JUROS-2027` substitui a regra `TG06-49-JUROS`, que o aluno tinha editado na base dele.

**Status** — `Revisão NBC: ✅ 1 Base · ✅ 2 Escopo · ✅ 3 Funil · ✅ 4 Foto de antes · ✅ 5 Revisor · ✅ 6 Foto de depois · ✅ 7 Conferência · ✅ 8 Suas decisões · ✅ 9 Conferência final · ▶️ 10 Novidades`

**O que foi feito** — Você escolheu **trazer** na regra 1 de 5: ✅ TG27-16-CUSTO trazida para nbc-ativos; log e
índice anotados.

**Agora: etapa 10 — Novidades** — Regra 2 de 5 · Ativos · TG06-49-JUROS-2027 — Em 2027, juros do arrendamento vão
para a categoria de financiamento da DRE.

- **Norma:** Revisão NBC 31 (Revisão CPC 28) · alteração 13, itens 49 e C1E da NBC TG 06.
- **Vale:** de 01/01/2027, sem data final. Esta regra substitui TG06-49-JUROS a partir de 01/01/2027; trazer traz
  as duas (a antiga ganha data final em 31/12/2026).
- **Tipo:** nova.
- ⚠️ você mudou esta regra na sua base (a antiga, TG06-49-JUROS). Trazer troca o seu texto; ele fica guardado em
  `sdd/NBC_SEMENTE.md`.
- **Hoje a sua base diz:** não tem a regra nova; a antiga diz o texto que você escreveu nela.
- **A versão nova diz:** "Com a NBC TG 51, a despesa de juros do passivo de arrendamento é classificada na
  categoria de financiamento da demonstração do resultado." A antiga continua igual, valendo até 31/12/2026.

A skill recomenda; o contador decide e responde.

**Sua decisão** — [D2 · muda o produto] **Trago para a sua base a regra nova dos juros do arrendamento, junto com a data final da antiga?**
- **adiar** (recomendado) — nada muda agora e a regra volta na próxima revisão: você mudou a antiga, e vale
  comparar o seu texto com o da versão nova com calma antes de trocar.
- **trazer para a minha base** — as duas entram na sua base de Ativos, com o log e o índice anotados; o seu texto da
  antiga fica guardado em `sdd/NBC_SEMENTE.md`, com o seu nome, a data e a hora.
- **recusar (com o motivo)** — nada muda na base; preciso do seu motivo, que fica em `sdd/NBC_SEMENTE.md`, e a regra
  não volta enquanto o texto da skill for o mesmo.
- **não sei** — mostro as duas regras inteiras, o seu texto e o da versão nova, e repito a pergunta.

**Próximo passo** — Gravo a sua decisão em sdd/NBC_SEMENTE.md e mostro a regra 3 de 5.

Recusar sem motivo segue o Exemplo 2: não grave nada e repita só a pergunta do motivo. A regra já decidida que
aparecer de novo (a conversa caiu depois da gravação) não é perguntada: diga
`ℹ️ esta versão de TG06-49-JUROS-2027 já foi decidida em 03/02/2027 (trazer); nada foi gravado.` e siga. Ao voltar
no meio da lista: `↻ 2 de 5 regras já decididas; faltam 3.` No fim: `✅ 3 trazidas · 1 recusada · 1 adiada`, a
linha **A skill recomenda; o contador decide e responde.** e o próximo passo do fluxo.
