---
name: sdd-brainstorm
description: Fase 0 do SDD Open — explora uma ideia vaga por diálogo antes de virar requisito. Faz perguntas uma de cada vez, coleta amostras, propõe 2–3 abordagens com prós e contras, aplica YAGNI e grava sdd/features/BRAINSTORM_{FEATURE}.md. Use quando o usuário disser "quero fazer algo mas não sei bem o quê", trouxer notas soltas ou pedir /sdd-brainstorm.
compatibility: Requer bash >= 3.2 e git >= 2.20; funciona em qualquer agente que leia AGENTS.md e .agents/skills/.
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "2.7.2"
  updated: "2026-12"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
  fase: "0"
---

# sdd-brainstorm — Fase 0 (opcional)

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-brainstorm v2.7.2 · dez/2026`

**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-brainstorm --versao 2.7.2 --inicio` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.

Explorar antes de especificar. O produto desta fase é **clareza**, não código: um documento
que o `/sdd-define` consegue transformar em spec com pouca pergunta.

```text
Fase 0: /sdd-brainstorm → sdd/features/BRAINSTORM_{F}.md   (ESTA SKILL)
Fase 1: /sdd-define     → sdd/features/DEFINE_{F}.md
UX:     /sdd-ux-review  → sdd/reviews/UX_REVIEW_{F}.md
Fase 2: /sdd-design     → sdd/features/DESIGN_{F}.md
Fase 3: /sdd-build      → código + sdd/reports/BUILD_REPORT_{F}.md
Fase 4: /sdd-release    → publicação com 1 OK + sdd/releases/{F}/
```

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Entender | 1 |
| 2 | Perguntas | 2 (uma por resposta) |
| 3 | Amostras | 3 |
| 4 | Abordagens | 4 e 5 (YAGNI) |
| 5 | Validar | 6 |
| 6 | Gravar | 7 |

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `Brainstorm: ✅ 1 Entender · ▶️ 2 Perguntas · ⬜ 3 Amostras · ⬜ 4 Abordagens · ⬜ 5 Validar · ⬜ 6 Gravar`
   (✅ concluída, não só visitada · ▶️ a de agora · ⬜ por fazer · ⏸️ parada · ➖ pulada). Ao voltar a uma
   etapa, o motivo vai em Agora.
2. **O que foi feito** — frases curtas, sem saída de comando; registra em 1 linha a escolha do aluno.
3. **Agora: etapa N — nome** — 2 a 4 frases. Antes de algo demorado, diga o que vai rodar e que o aluno
   não precisa responder.
4. **Sua decisão** — autorização: a pergunta em negrito e as opções com o efeito de cada uma, a
   recomendada primeiro e com o porquê, sempre **não sei**, nunca **Outro**. Pergunta aberta: a pergunta
   em negrito e como responder, com a saída "não sei". Várias de uma vez: numeradas.
5. **Próximo passo** — uma linha, até 100 caracteres: o que acontece depois da resposta.

- Uma etapa por resposta: termine na decisão e pare.
- Termo técnico só com a explicação junto, na primeira vez, inclusive os do Status.
- Código de frente, fatia, tarefa ou decisão (F62, s2, AT-005, D-4) sempre com uma frase curta do que é, toda vez que aparece, não só na primeira: "a F62 (a fila que não perde detalhe)", "a s2 (o verbo `decisao`)". Nas opções de uma pergunta, o código vai no fim, entre parênteses (item 5 do `PERGUNTA_DECISAO.md`).
- Saída de comando nunca crua: quantos, quais, o que preocupa; nomes até 10, com "e mais N". Comando só
  quando o aluno precisa rodá-lo, um por passo numerado, com o que esperar na tela.
- Explique o porquê com o motivo do aluno, em vez de mencionar passos da skill ("conforme o passo N").
- Resposta que não casa com nenhuma opção ⇒ responda a dúvida e repita as opções.
- Parada: Status com ⏸️, o motivo em uma frase, onde a ação acontece, passos numerados com o resultado
  esperado, o que **não** foi feito e, se o aluno tem algo a fazer, "Quando terminar, me peça de novo,
  eu continuo daqui."
- No fecho da fase, o resumo de etapa vem depois do Status; a pergunta dele segue o mesmo formato.

## Entrada

`/sdd-brainstorm <ideia | arquivo de notas | problema>`. Se não vier nada, pergunte
"O que você quer construir ou resolver?".

## Processo

**Custo da fase.** Ao começar (ou assim que o nome da feature estiver decidido), rode
`bash sdd/bin/marca-fase.sh inicio brainstorm <FEATURE>`; no encerramento, antes do resumo de etapa,
`bash sdd/bin/marca-fase.sh fim brainstorm <FEATURE>`. Sem terminal, ou sem o script no projeto, siga sem a
marca (o porquê está em `sdd/templates/fragments/MARCA_FASE.md`).

### 1. Contexto

Leia `AGENTS.md`, `sdd/templates/BRAINSTORM_TEMPLATE.md` e a seção `## Sempre` de
`sdd/playbook.md`. Explore a estrutura do projeto e os commits recentes: o que já existe que
se parece com o pedido? Onde uma feature assim moraria?

Como tratar cada tipo de entrada (o foco muda; as etapas obrigatórias, não):

| Entrada | Como tratar |
|---|---|
| ideia vaga | "conte mais" antes de qualquer opção: o problema e quem sente a dor |
| pedido específico | confirme o entendimento numa frase antes de perguntar o resto |
| problema | investigue a dor (quando acontece, quanto custa) antes de falar de solução |
| feature | questione a necessidade: o que a pessoa faz hoje sem ela, e o que muda com ela |
| comparação entre alternativas | o que se ganha e o que se perde em cada uma |
| notas ou arquivo | leia tudo antes da primeira pergunta e cite o que já está respondido |

**Algo que já existe vai mudar?** Com `sdd/features/INVESTIGACAO_{F}.md` (skill `sdd-investigar`), leia-o e cite os
`I-nn` em vez de investigar de novo. Sem ele: pista clara de que a entrada altera um comportamento que já existe (cita
tabela, função ou tela do código, ou fala em "hoje", "atual", "mudar", "regra") ⇒ recomende `/sdd-investigar` numa
linha, com a opção de pular; na dúvida, pergunte uma vez "Isso muda algo que já funciona hoje?"; ideia nova, sem
pista ⇒ nada. Pular nunca trava: o DEFINE registra a linha `Investigação`.

### 2. Perguntas de descoberta — UMA por vez

Mínimo **3** antes de propor abordagem. Prefira múltipla escolha (2–4 opções); a
recomendada vem **primeiro**, com "(Recomendado)" e o motivo em uma frase.

| Tipo | Quando |
|---|---|
| Múltipla escolha | as opções são claras (preferido) |
| Aberta | território desconhecido |
| De esclarecimento | a resposta anterior foi vaga |

Boas perguntas: "Para quem é?", "O que muda no dia de quem usa?", "Como você saberia que
ficou pronto?", "O que NÃO precisa estar na primeira versão?".

**Perfil de risco (sempre, uma pergunta aberta).** Antes das abordagens, pergunte as 3 de segurança juntas,
para responder em uma linha cada: **Quem pode ver cada dado? Quem pode mudar? Quanto alguém pode pedir?**
("quanto pedir" = tentativas de login, chamadas pagas, inclusive à IA, e arquivos enviados). "Não sei" vale e é
registrado assim. As respostas vão para `## Perfil de risco` do documento; o passo de segurança do Define (skill
`sdd-seguranca`) as lê para saber se há login, dado de terceiros, rota pública, envio de arquivo ou chamada paga.
Esta pergunta não conta entre as 3 de descoberta.

### 3. Amostras (aterramento)

Sempre pergunte: "Existe algo que ancore a solução? (a) arquivos de entrada reais, (b) exemplos
da saída esperada, (c) dados verificados, (d) nada disponível". Se existir, leia e descreva no
documento — amostra real vale mais que descrição.

### 4. Abordagens — 2 ou 3, com recomendação

```markdown
### Abordagem A: {Nome} ⭐ Recomendada
**Por quê:** {1–2 frases}  ·  **Prós:** …  ·  **Contras:** …

### Abordagem B: {Nome}
**Por que não recomendada:** …
```

Lidere com a recomendação. Nunca entregue três opções sem opinião.

### 5. YAGNI

Para cada funcionalidade que surgiu: precisa para a primeira versão? Resolve o problema
central? Se não, sai — e fica **registrada** na tabela "Removidas", com o motivo e se pode
voltar depois. O que sai é tão importante quanto o que fica.

### 6. Validação incremental

Apresente o entendimento em blocos de 200–300 palavras e confirme cada um antes do
próximo. Mínimo **2** confirmações. Se o usuário corrigir, volte: "Entendi diferente. Revisando…".

### 7. Documento

Preencha `sdd/templates/BRAINSTORM_TEMPLATE.md` e grave em
`sdd/features/BRAINSTORM_{FEATURE}.md` (nome em CAIXA_ALTA_COM_UNDERSCORE, estável — é o
`feature_id` de toda a linha). Inclua a seção **Suggested Requirements for /define** com
problema, usuários, critérios de sucesso mensuráveis e fora de escopo confirmado. Sem acesso aos arquivos do
projeto, não há o que gravar: entregue no chat, como em **Sem terminal** abaixo.

## Se o agente não puder perguntar (sessão autônoma)

Responda cada pergunta pela evidência disponível, marque a resposta como `ASSUMIDO` e liste as
assunções em "O que precisa de você" no fechamento. Nunca invente uma resposta do usuário.

## Sem terminal (sem acesso aos arquivos do projeto)

Na web (claude.ai, ChatGPT) ou em qualquer agente que não lê nem grava os arquivos do projeto, o brainstorm é o
mesmo; só a entrega muda:

- **Entregue o documento inteiro no chat**, com o nome sugerido (`BRAINSTORM_{FEATURE}.md`) e uma frase dizendo que
  nada foi gravado: a pessoa copia para um arquivo. Nunca diga que gravou, leu ou conferiu um arquivo que não viu.
- **Fato, observação e inferência separados:** o que a pessoa disse (fornecido), o que você viu num arquivo ou trecho
  que ela colou (observado) e o que você concluiu (inferido). Sem acesso ao projeto, a estrutura, os commits e os
  padrões ficam como `não fornecido`, nunca como inspecionados.
- **Não sobrescreva em silêncio:** se já existe um BRAINSTORM da mesma feature, pergunte se atualiza o antigo ou cria
  outro.
- **YAGNI com zero cortes vale:** se nada pode sair com responsabilidade, registre que a revisão foi feita e nada saiu;
  nunca invente um corte. Métrica que ainda não tem número vira "a definir", nunca um número inventado.

## Quality Gate

```text
[ ] ≥3 perguntas de descoberta feitas (ou ASSUMIDO marcado)
[ ] Perfil de risco: as 3 perguntas de segurança respondidas (ou "não sei") em ## Perfil de risco
[ ] Pergunta de amostras feita
[ ] ≥2 abordagens exploradas, com recomendação
[ ] YAGNI aplicado e registrado
[ ] ≥2 validações incrementais
[ ] Abordagem escolhida confirmada pelo usuário (ou marcada pendente)
[ ] Requisitos-rascunho para o Define incluídos
[ ] Resposta fechada com o resumo de etapa (`sdd/templates/fragments/RESUMO_ETAPA.md`)
```

## Por que cada regra existe

- **Uma pergunta por mensagem** — duas perguntas juntas recebem uma resposta só, quase sempre à mais
  fácil; a outra some sem ninguém perceber.
- **Pelo menos 3 perguntas antes das abordagens** — abordagem proposta cedo ancora a conversa: as
  perguntas seguintes passam a confirmar a solução em vez de entender o problema.
- **Sempre perguntar por amostras** — uma planilha real derruba suposições que uma descrição não
  derruba (o campo que vem vazio, o formato que muda no meio do mês).
- **Liderar com a recomendação** — três opções sem opinião devolvem a decisão a quem pediu ajuda
  justamente para decidir.
- **O que sai pelo YAGNI fica registrado** — com o motivo e se pode voltar depois, o registro impede
  que a ideia volte escondida no Design como se ninguém a tivesse descartado.
- **Duas confirmações antes de gravar** — o documento vira a entrada do Define; um mal-entendido gravado
  aqui chega ao código com cara de requisito.
- **Sessão autônoma marca `ASSUMIDO`, nunca inventa a resposta do usuário** — no documento, uma resposta
  inventada não se distingue de uma real, e o Define a trata como decisão tomada.

## Encerramento (obrigatório)

Feche com o **resumo de etapa** — contrato em `sdd/templates/fragments/RESUMO_ETAPA.md`.
Esta fase é pré-linha: renderize o kanban completo **sem casa 🏃 própria**. Os 4 blocos, na
ordem: micro-kanban · Onde estamos (≤2 linhas) · O que precisa de você (só se houver pergunta
bloqueante; senão omita o bloco) · O que vem depois, na ordem (com ⚠️ inline onde uma
landmine morde).

**Próximo passo:** `/sdd-define sdd/features/BRAINSTORM_{FEATURE}.md`

### Fluxo encadeado

Ao fechar, rode `bash sdd/bin/sdd-fluxo.sh seguir <fase> <DEFINE> <próxima>` só quando a linha
"Nesta skill" abaixo nomeia o `seguir` (contrato em `sdd/templates/fragments/FLUXO_ENCADEADO.md`).
Exit 0: escreva a linha de transição que o script imprimiu, o recibo **Decidi sozinho** (se houver) e
chame a próxima fase nesta sessão. Exit 1 com `encadeamento desligado`: só o Próximo passo acima, sem
repassar a linha. Exit 1 por outro motivo: diga o motivo em 1 frase e mostre o Próximo passo. Exit 64:
repasse a saída e trate como desligado. A pergunta `[auto · de rotina]` com o encadeamento ligado
vira a opção recomendada e uma linha do recibo; as marcadas D1 a D5 continuam perguntadas. "Pare"
desliga nesta chamada (`--parar`).

Nesta skill: não encadeia — o brainstorm não tem gate; o Define começa quando você pedir.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
