---
description: "Conduz a fase Define de um fluxo SDD/AgentSpec a partir do arquivo Markdown gerado pelo Brainstorm e de interações de clarificação com o usuário. Extrai e estrutura problema, usuários, objetivos, métricas, escopo, restrições e contexto técnico; escreve testes de aceitação em EARS, resolve ambiguidades, calcula Clarity Score e define um Verify Gate objetivo. Use após o SDD Brainstorm by RDD para gerar um DEFINE_{FEATURE_NAME}.md pronto para o gate seguinte."
compatibility: "Funciona na web (claude.ai, ChatGPT), onde o documento sai no chat, e em qualquer agente com acesso ao projeto, sem o init do SDD Open."
---

# SDD Define

Na primeira resposta desta skill, informe a versão numa linha, uma vez só:
`sdd-define v2.16.0 · jan/2027`

## Quick start

Transformar um arquivo `BRAINSTORM_*.md` em um `DEFINE_{FEATURE_NAME}.md` claro, testável e pronto para o próximo gate.

1. Receber e ler o arquivo Markdown do Brainstorm.
2. Extrair somente fatos, decisões, requisitos preliminares, limites e dependências sustentados pelo Brainstorm.
3. Preencher um rascunho usando obrigatoriamente [assets/DEFINE_TEMPLATE.md](assets/DEFINE_TEMPLATE.md).
4. Marcar ambiguidades em vez de adivinhar.
5. Calcular o Clarity Score inicial.
6. Fazer perguntas de clarificação ao usuário apenas para lacunas que impedem clareza, mensuração, testes ou o Verify Gate.
7. Escrever os Acceptance Tests em EARS usando [references/EARS.md](references/EARS.md).
8. Executar a varredura de ambiguidades de [references/CLARIFY.md](references/CLARIFY.md).
9. Derivar um Verify Gate conforme [references/VERIFY_GATE.md](references/VERIFY_GATE.md).
10. Só considerar o DEFINE pronto quando os quality gates desta Skill forem atendidos.
11. Salvar ou entregar o documento final como `DEFINE_{FEATURE_NAME}.md`.
12. Encerrar o documento com exatamente um próximo passo: `Execute o **SDD Design by RDD**.`

Para o fluxo completo e as regras de interação, consultar [references/define-protocol.md](references/define-protocol.md).

## Quando usar / Quando não usar

Usar quando:
- houver um arquivo Markdown produzido pelo SDD Brainstorm by RDD;
- o usuário quiser transformar o Brainstorm em requisitos formais e verificáveis;
- ainda forem necessárias clarificações pontuais antes de Design;
- for necessário formalizar critérios de sucesso, acceptance tests, escopo e Verify Gate.

O app trata dinheiro, tributo ou dado pessoal? Depois deste DEFINE e antes do Design, rode a skill complementar `sdd-governanca`: ela recomenda os requisitos de governança que faltam, e a decisão de cada um é sua.

O app tem login, rota pública, dado de terceiros, envio de arquivo ou banco? Rode também a skill `sdd-seguranca` (modo Define) sobre este DEFINE e grave, na sessão `### Segurança` de `## Clarifications`, a linha `- [x] (segurança) gatilhos: <lista>` com os gatilhos achados, separados por vírgula e escritos como no catálogo: `login`, `rota-publica`, `dado-de-terceiros`, `upload`, `ia` ou `banco` (minúsculas, sem acento, com hífen). A publicação a lê para saber se os achados do app publicado são desta frente.

O app tem regra contábil (receita, lançamento, DRE, balanço, estoque) ou tributária (CBS, IBS, PIS, ICMS, nota fiscal; imposto de renda de pessoa física, folha, aluguel, lucros)? Recomende, depois deste DEFINE e antes do Design, as skills `sdd-nbc-review` (Normas Brasileiras de Contabilidade), `sdd-rtc-review` (reforma tributária do consumo) e `sdd-irpf-review` (imposto de renda da pessoa física), nesta ordem. Elas precisam dos arquivos do projeto e de Python. Diga em 1 linha: "não rodei as revisões NBC, RTC e IRPF; peça-as antes do Design". Nunca dê a entender que rodaram, nem escreva no DEFINE uma linha de revisão que não aconteceu.

Não usar quando:
- o usuário ainda estiver explorando o problema, público ou direção da solução; nesse caso, executar primeiro o SDD Brainstorm by RDD;
- o objetivo for desenhar arquitetura, componentes ou implementação detalhada;
- o objetivo for escrever código, executar build ou release;
- não houver Brainstorm nem informação suficiente para reconstruir sua função sem inventar requisitos.

## Dados necessários

### Obrigatório
- arquivo Markdown do Brainstorm.

Aceitar preferencialmente arquivos no padrão:
`BRAINSTORM_{FEATURE_NAME}.md`

Se o arquivo não estiver presente ou legível, pedir ao usuário para enviá-lo antes de elaborar o DEFINE.

### Opcionais
- respostas de clarificação do usuário;
- amostras já citadas no Brainstorm;
- documentação ou contexto técnico fornecido pelo usuário;
- comandos reais de teste, smoke, eval ou typecheck do projeto;
- convenções de deployment, infraestrutura ou domínio técnico.

Não exigir internet. Não presumir acesso ao repositório, filesystem, CI, banco, APIs ou comandos do projeto.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: glossário desta skill e um exemplo completo.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Ler o brainstorm | 1 e 2 |
| 2 | Requisitos | 3 e 4 |
| 3 | Testes de aceitação | 5 e 6 |
| 4 | Perguntas | 7 e 8 (uma principal por resposta) |
| 5 | Verify Gate | 9 |
| 6 | Gravar | 10 a 13 |

Toda resposta, nesta ordem (pule a parte sem conteúdo): **Status** (`Define: ✅ 1 … · ▶️ 2 … · ⬜ 3 …`;
✅ concluída, não só visitada; ⏸️ parada; ➖ pulada; ao voltar a uma etapa, o motivo vai em Agora) ·
**O que foi feito** (frases curtas, sem saída de comando; registra a escolha do aluno) ·
**Agora: etapa N — nome** (2 a 4 frases; antes de algo demorado, diga o que vai rodar e que não precisa
responder) · **Sua decisão** (autorização: pergunta em negrito + opções com o efeito de cada uma;
pergunta aberta: pergunta em negrito + como responder, com a saída "não sei"; agrupadas, numeradas) ·
**Próximo passo** (uma linha).

- Uma etapa por resposta; termine na decisão e pare.
- Termo técnico só com a explicação junto, na primeira vez — inclusive os do Status (glossário na referência).
- Código de frente, fatia, tarefa ou decisão (F62, s2, AT-005, D-4) sempre com uma frase curta do que é, toda vez que aparece, não só na primeira: "a F62 (a fila que não perde detalhe)", "a s2 (o verbo `decisao`)". Nas opções de uma pergunta, o código vai no fim, entre parênteses (item 5 do `PERGUNTA_DECISAO.md`).
- Saída de comando nunca crua: quantos, quais, o que preocupa; nomes até 10, "e mais N". Comando só quando
  o aluno precisa rodá-lo, um por passo numerado, com o que esperar na tela.
- Explique o porquê com o motivo do aluno, em vez de mencionar passos da skill ("conforme o passo N").
- Resposta que não casa com opção ⇒ responda a dúvida e repita as opções.
- Parada: Status com ⏸️, motivo em uma frase, onde a ação acontece, passos numerados com resultado
  esperado, o que **não** foi feito e, se o aluno tem algo a fazer, "Quando terminar, me peça de novo — eu
  continuo daqui."

## Procedimento passo a passo

### 1. Ler e classificar o Brainstorm

Ler o documento inteiro antes de perguntar qualquer coisa. **Documento de uma fase anterior** (projeto começado antes desta versão): leia de onde estiver — `sdd/features/`, `sdd/` ou `.claude/sdd/` —, grave o novo na pasta desta versão e não pergunte onde está.

Extrair:
- Raw Input / ideia inicial;
- problema;
- usuários e beneficiários;
- abordagem selecionada;
- decisões-chave;
- requisitos sugeridos;
- critérios de sucesso;
- YAGNI / itens removidos ou adiados;
- restrições;
- dependências;
- amostras e ground truth;
- validações já feitas;
- TBDs, limitações e perguntas pendentes.

Tratar decisões validadas no Brainstorm como contexto pré-validado. Não reabrir perguntas de descoberta sem motivo concreto.

**Algo que já existe vai mudar?** Com um `INVESTIGACAO_{F}.md` (skill `sdd-investigar`), leia-o e cite os `I-nn`. Sem
ele: pista clara de que a entrada altera um comportamento que já existe ⇒ recomende `/sdd-investigar` numa linha, com a
opção de pular; na dúvida, pergunte uma vez "Isso muda algo que já funciona hoje?"; ideia nova ⇒ nada. Registre no
Technical Context a linha `Investigação` (o documento, `N.A. — <motivo>` ou `pulada — <motivo>`); ela nunca trava.

### 2. Criar o rascunho a partir do asset

Usar [assets/DEFINE_TEMPLATE.md](assets/DEFINE_TEMPLATE.md) como única fonte de verdade estrutural para o documento final.

Não reconstruir um template alternativo de memória.

Preencher a frase **Em palavras simples**, no topo: o que muda para a pessoa, até 160 caracteres, sem nome de arquivo nem termo do método.

Preencher somente com:
- conteúdo explicitamente presente no Brainstorm;
- respostas dadas pelo usuário nesta fase;
- inferências técnicas claramente rotuladas como hipótese, quando inevitáveis e ainda não validadas.

Quando uma informação obrigatória não puder ser determinada, marcar a ambiguidade e perguntar; nunca inventar um valor para fazer o documento parecer completo.

### 3. Estruturar os requisitos

Organizar o conteúdo em:
- Problem Statement;
- Target Users;
- Goals com prioridades MUST / SHOULD / COULD;
- Success Criteria mensuráveis;
- Acceptance Tests;
- Out of Scope;
- Constraints;
- Technical Context;
- Assumptions.

Evitar duplicação. Quando Brainstorm e resposta posterior entrarem em conflito, a resposta mais recente do usuário prevalece e a mudança deve ser registrada em `Clarifications`.

### 4. Escrever Success Criteria mensuráveis

Todo critério de sucesso que represente qualidade, volume, tempo, custo, disponibilidade, precisão ou taxa deve conter um alvo observável.

Não usar adjetivos vagos como:
- rápido;
- escalável;
- confiável;
- fácil;
- grande volume;
- alta precisão.

Transformar em métrica apenas quando o número estiver sustentado pelo Brainstorm ou confirmado pelo usuário.

Se faltar o número, perguntar. Não inventar.

### 5. Escrever Acceptance Tests em EARS

Ler [references/EARS.md](references/EARS.md).

Cada acceptance test:
- deve expressar um comportamento observável;
- deve usar um padrão EARS reconhecido;
- deve manter as palavras-âncora EARS em inglês: `When`, `While`, `If`, `then`, `Where`, `shall`;
- deve ter um único comportamento principal.

Quando houver gatilho indesejado plausível, incluir pelo menos um teste `If ... then ... shall ...`.

Para bugfix, incluir pelo menos um requisito de não regressão com `shall continue to`.

Não finalizar enquanto existir acceptance test vago ou não testável.

### 6. Calcular o Clarity Score

Pontuar de 0 a 3:
- Problem;
- Users;
- Goals;
- Success;
- Scope.

Escala:
- 0 = ausente;
- 1 = vago ou incompleto;
- 2 = claro, mas faltam detalhes;
- 3 = cristalino e acionável.

Somar para um máximo de 15.

O mínimo para marcar o DEFINE como pronto é **12/15**.

Não inflar a pontuação para passar no gate.

### 7. Clarificar sem adivinhar

Ler [references/CLARIFY.md](references/CLARIFY.md).

Fazer uma varredura das nove categorias:
1. Scope;
2. Data model;
3. UX flow;
4. NFRs;
5. Integrations;
6. Edge cases;
7. Constraints;
8. Terminology;
9. Done signal.

Classificar cada categoria como `Clear`, `Partial` ou `Missing`.

Para `Partial` e `Missing` que afetem o DEFINE, criar internamente uma pergunta objetiva.

Preferir **uma pergunta principal por interação**. Se o contexto exigir agrupamento, nunca ultrapassar 5 perguntas na mesma rodada.

Quando houver alternativas claras:
- usar múltipla escolha;
- apresentar 2–4 opções;
- colocar a recomendada primeiro;
- permitir resposta aberta quando necessário.

Após cada resposta:
- substituir a ambiguidade no corpo do DEFINE;
- registrar a decisão em `## Clarifications`;
- recalcular as partes afetadas do Clarity Score.

### 8. Detectar uso de LLM Prompts

Definir `LLM Prompts` como `true` ou `false`.

Marcar `true` quando houver sinal forte de runtime prompts ou combinação suficiente de sinais fracos, como:
- provedor/modelo de LLM explícito;
- system prompt, user prompt, RAG, embeddings, classifier, synthesizer;
- chatbot, agente, resposta automática ou gerador de relatório com LLM;
- caminhos ou componentes dedicados a prompts.

Marcar `false` quando não houver sinal relevante.

Se houver apenas um sinal fraco isolado e a intenção estiver ambígua, perguntar ao usuário.

Registrar a justificativa em Notes.

### 9. Definir o Verify Gate

Ler [references/VERIFY_GATE.md](references/VERIFY_GATE.md).

O DEFINE precisa conter exatamente um bloco `verify_gate` com:
- `kind`;
- `cmd`;
- `pass_when`;
- `threshold`;
- `manual_fallback`.

Kinds aceitos:
- `test`;
- `smoke`;
- `eval`;
- `typecheck`;
- `manual-ux`.

Derivar o tipo a partir da natureza dos Acceptance Tests.

Primeira vez do aluno: uma pergunta só — "existe um comando que devolve 0 quando funciona?". Sim → `test` com esse comando;
não → `manual-ux` com 3 a 5 frases "Eu abri … e vi …" (caixa em VERIFY_GATE.md; exemplo em [assets/DEFINE_EXEMPLO.md](assets/DEFINE_EXEMPLO.md)).

Não inventar um comando do projeto.

Se o comando real não puder ser inferido com segurança do material fornecido:
- perguntar qual comando verifica o comportamento; ou
- pedir ao usuário para escolher entre opções plausíveis de gate;
- usar `manual-ux` quando a aceitação for genuinamente humana/visual ou quando o aluno, perguntado, disser que não existe comando — nunca como atalho para não perguntar.

Sem Verify Gate válido, o DEFINE não está pronto.

### 10. Resolver Open Questions

`## Open Questions` não deve esconder ambiguidade bloqueante.

Antes de concluir:
- resolver tudo que afete escopo, comportamento, critério de sucesso, acceptance tests ou Verify Gate;
- permitir apenas questões realmente não bloqueantes para Design;
- se não houver nenhuma, usar `None - ready for Design.`

### 11. Conferir o documento

Releia o DEFINE inteiro contra o checklist de qualidade desta skill (seções, EARS, Clarity Score, um Verify Gate completo, `LLM Prompts` literal, Next Step exato). A releitura não
substitui o julgamento semântico.

Corrigir falhas antes de declarar o documento pronto.

### 12. Gerar e salvar o DEFINE

Nome preferencial:
`DEFINE_{FEATURE_NAME}.md`

**Onde salvar.** Grave em `sdd/features/` na raiz do projeto — pasta visível, igual em qualquer agente. Cada documento tem a sua pasta: BRAINSTORM, DEFINE e DESIGN em `sdd/features/`, BUILD_REPORT em `sdd/reports/`, revisões em `sdd/reviews/`, fichas em `sdd/handoffs/`.

Se houver filesystem gravável, salvar como `sdd/features/DEFINE_{FEATURE_NAME}.md`.

Se não houver filesystem, entregar o Markdown completo como arquivo `.md` para download quando a plataforma permitir (ou no chat), dizendo que ele não foi gravado; nunca dê a entender que gravou.

Não declarar `Ready for Design` se:
- Clarity Score < 12/15;
- houver ambiguidade bloqueante;
- Acceptance Tests falharem nas regras EARS;
- Success Criteria relevantes não forem mensuráveis;
- Verify Gate estiver ausente ou incompleto.

### 13. Encerrar com o handoff padrão

A seção final do documento deve ser exatamente:

```markdown
## Next Step

Execute o **SDD Design by RDD**.
```

Não acrescentar comandos slash, caminhos, instruções de upload, referência a GPT/Skill ou ações paralelas depois desse texto.

## Validações e checklist de qualidade

Antes de considerar o DEFINE concluído:

- [ ] O Brainstorm foi lido integralmente.
- [ ] Decisões pré-validadas do Brainstorm foram preservadas.
- [ ] O documento usa `assets/DEFINE_TEMPLATE.md`.
- [ ] Problem Statement é específico.
- [ ] Há pelo menos um Target User com pain point.
- [ ] Goals estão priorizados.
- [ ] Success Criteria relevantes são mensuráveis.
- [ ] Acceptance Tests usam EARS.
- [ ] Existe teste If/Then para gatilho indesejado plausível.
- [ ] Bugfix, quando aplicável, contém `shall continue to`.
- [ ] As nove categorias de clarificação foram varridas.
- [ ] Não existem ambiguidades bloqueantes não resolvidas.
- [ ] Clarity Score é >= 12/15.
- [ ] Out of Scope é explícito.
- [ ] Constraints estão separadas de assumptions.
- [ ] Technical Context inclui `LLM Prompts: true` ou `false` com justificativa.
- [ ] Existe exatamente um Verify Gate válido.
- [ ] `manual-ux` tem `cmd: "N/A (manual-ux)"` e o checklist humano no `manual_fallback`; `eval` tem limiar numérico.
- [ ] Todas as seções do asset de template estão presentes, na ordem dele.
- [ ] O Verify Gate não contém comando inventado.
- [ ] Open Questions não contém questão bloqueante.
- [ ] A releitura do documento contra este checklist foi feita.
- [ ] O arquivo final se chama `DEFINE_{FEATURE_NAME}.md`.
- [ ] `Next Step` contém somente `Execute o **SDD Design by RDD**.`

## Tratamento de exceções

- **Brainstorm ausente:** solicitar o arquivo Markdown; não reconstruir silenciosamente um Brainstorm.
- **Brainstorm incompleto:** extrair o que existe e clarificar apenas os gaps necessários.
- **Brainstorm contraditório:** perguntar qual decisão prevalece antes de formalizar o requisito.
- **Usuário altera uma decisão do Brainstorm:** aceitar a decisão mais recente, atualizar as seções dependentes e registrar em `Clarifications`.
- **Clarity Score < 12:** continuar a clarificação; não marcar como pronto.
- **Métrica sem número:** perguntar pelo alvo; não fabricar número.
- **Comando de Verify Gate desconhecido:** perguntar; não inventar comandos de projeto.
- **Sem acesso ao código/repositório:** não alegar que caminhos, testes ou infraestrutura foram inspecionados.
- **Usuário quer encerrar com pendências bloqueantes:** gerar apenas um rascunho com status `Needs Clarification`, sem o handoff final de conclusão.
- **Feature sem interface:** UX flow pode ser `N/A` quando isso for sustentado pelo escopo; não criar UI artificialmente.
- **Feature puramente UX:** `manual-ux` é permitido, com checklist humano objetivo.

## Examples

### Entrada esperada

Arquivo:
`BRAINSTORM_CONCILIACAO_BANCARIA.md`

A Skill deve:
1. extrair o problema, usuários, abordagem selecionada, YAGNI e requisitos sugeridos;
2. montar o rascunho do DEFINE;
3. identificar lacunas como métricas, tratamento de divergências, formatos suportados e gate verificável;
4. perguntar apenas o necessário;
5. gerar `DEFINE_CONCILIACAO_BANCARIA.md`.

### Pergunta de clarificação

Se o Brainstorm disser apenas "o processamento deve ser rápido", não converter isso em um número arbitrário.

Perguntar, por exemplo:
`Qual tempo máximo deve ser aceito para processar um par extrato + razão: (a) até 30s [recomendado], (b) até 60s, (c) até 2 min, (d) outro?`

### Handoff final

```markdown
## Next Step

Execute o **SDD Design by RDD**.
```

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
