---
description: "Elaborar a fase Design de um fluxo SDD/AgentSpec a partir do arquivo Markdown do Brainstorm, do arquivo DEFINE e de interações de clarificação técnica com o usuário. Transformar requisitos validados em arquitetura, componentes, ADRs inline, file manifest, padrões de código, fluxo de dados, integrações, estratégia de testes, tratamento de erros, configuração, segurança e observabilidade. Usar após o SDD Define by RDD, especialmente quando o usuário fornecer BRAINSTORM_*.md e DEFINE_*.md e quiser gerar um DESIGN_*.md pronto para o SDD Build by RDD."
compatibility: "Funciona na web (claude.ai, ChatGPT), onde o documento sai no chat, e em qualquer agente com acesso ao projeto, sem o init do SDD Open."
---

# SDD Design

Na primeira resposta desta skill, informe a versão numa linha, uma vez só:
`sdd-design v2.21.0 · jan/2027`

## Quick start

Transformar Brainstorm + DEFINE em um DESIGN técnico implementável.

1. Ler integralmente o Brainstorm e o DEFINE.
2. Ler UX Review se o usuário também o fornecer.
3. Separar requisitos autoritativos, intenção original, decisões anteriores e evidências técnicas.
4. Inspecionar contexto de código/projeto quando estiver disponível.
5. Identificar lacunas técnicas que impedem arquitetura ou File Manifest concretos.
6. Perguntar apenas o necessário, preferencialmente uma pergunta principal por interação.
7. Criar a arquitetura e documentar decisões significativas como ADRs inline.
8. Criar File Manifest completo, padrões de código, fluxo de dados, integrações, estratégia de testes e a seção
   `## Landmines aplicáveis` (passo 13b).
9. Aplicar a regra condicional de LLM Prompts de [references/llm-prompts.md](references/llm-prompts.md).
10. Preencher obrigatoriamente [assets/DESIGN_TEMPLATE.md](assets/DESIGN_TEMPLATE.md).
11. Reler o DESIGN contra o checklist de qualidade desta skill.
12. Salvar ou entregar `DESIGN_{FEATURE_NAME}.md`.
13. Encerrar o documento somente com `Execute o **SDD Build by RDD**.`

Consultar [references/design-protocol.md](references/design-protocol.md) durante todo o fluxo. Consultar [references/advisor-review.md](references/advisor-review.md) somente se houver uma revisão técnica externa formal antes do Build: o revisor pode responder "sem achado bloqueante", aponta de 0 a 3 riscos e cada nota recebe um veredito em português (`APLICADA`, `REBATIDA_EVIDENCIA` ou `REBATIDA_ESCOPO`) no `## Advisor Ledger`.

## Dados necessários

### Obrigatórios

- arquivo Markdown do Brainstorm, preferencialmente `BRAINSTORM_{FEATURE_NAME}.md`;
- arquivo Markdown do Define, preferencialmente `DEFINE_{FEATURE_NAME}.md`.

Ler ambos antes de formular perguntas. **Documento de uma fase anterior** (projeto começado antes desta versão): leia de onde estiver — `sdd/features/`, `sdd/` ou `.claude/sdd/` —, grave o novo na pasta desta versão e não pergunte onde está.

### Opcionais

- `UX_REVIEW_{FEATURE_NAME}.md`, quando existir (com acesso ao projeto, em `sdd/reviews/`; a `ux-review` grava ali);
- árvore de diretórios ou arquivos relevantes do projeto;
- convenções técnicas do repositório;
- documentação de APIs, schemas, filas, banco ou infraestrutura;
- comandos reais de testes, lint, typecheck, build ou smoke;
- catálogo de agentes/especialistas disponíveis;
- respostas de clarificação do usuário.

Não exigir internet. Não alegar ter inspecionado repositório, agentes, infraestrutura ou código quando esse material não estiver acessível.

## Hierarquia das fontes

Para requisitos e comportamento:
1. resposta explícita mais recente do usuário;
2. UX Review, se fornecido e se não contradizer requisitos centrais;
3. DEFINE;
4. Brainstorm.

Usar o Brainstorm para recuperar intenção, alternativas exploradas, YAGNI e contexto de decisões, mas não reabrir requisitos já fechados no DEFINE sem motivo.

Para fatos técnicos atuais:
1. arquivos/código do projeto realmente acessíveis;
2. documentação técnica fornecida pelo usuário;
3. respostas explícitas do usuário;
4. inferências claramente marcadas.

Se duas fontes relevantes entrarem em conflito, perguntar antes de consolidar a decisão.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: glossário desta skill e um exemplo completo.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Ler | 1 a 3 |
| 2 | Decisões | 4 (uma principal por resposta) |
| 3 | Componentes e arquivos | 5 a 9 |
| 4 | Fluxo, testes e erros | 10 a 15 |
| 5 | Conferir | 16 a 18 |
| 6 | Gravar | 19 e 20 |

Toda resposta, nesta ordem (pule a parte sem conteúdo): **Status** (`Design: ✅ 1 … · ▶️ 2 … · ⬜ 3 …`;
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
  continuo daqui." (A releitura achar falha não é ação do aluno: diga o que vai ajustar e siga.)

## Procedimento

### 1. Ler os artefatos de entrada

Extrair do Brainstorm:
- problema e intenção original;
- abordagem selecionada;
- alternativas rejeitadas;
- decisões-chave;
- itens removidos/adiados por YAGNI;
- dependências e amostras;
- hipóteses e limitações.

Extrair do DEFINE:
- Problem Statement;
- Target Users;
- Goals e prioridades;
- Success Criteria;
- Acceptance Tests;
- Out of Scope;
- Constraints;
- Technical Context;
- Assumptions;
- Verify Gate;
- flag `LLM Prompts`.

Extrair do UX Review, se houver:
- MUSTs de UX/CX;
- fluxos;
- estados;
- restrições de interação;
- recomendações que afetem arquitetura ou implementação.

Não duplicar conteúdo textual dos artefatos no DESIGN. Converter apenas o que afeta decisões técnicas.

### 2. Verificar prontidão da entrada

Antes de desenhar, confirmar:
- DEFINE está suficientemente fechado para orientar implementação;
- requisitos críticos não têm contradições;
- `LLM Prompts` é literalmente `true` ou `false`;
- o Verify Gate existe ou há um sinal objetivo de conclusão;
- Out of Scope está explícito;
- as revisões das normas estão fechadas: leia, no Technical Context do DEFINE, as linhas `Revisão NBC`, `Revisão RTC` e `Revisão IRPF`, e os relatórios `NBC_REVIEW_{FEATURE_NAME}.md`, `RTC_REVIEW_{FEATURE_NAME}.md` e `IRPF_REVIEW_{FEATURE_NAME}.md`, se existirem.

**Revisão aberta para o Design.** Pare antes de escrever, e diga qual revisão e qual achado, quando (é a mesma conferência do script `revisoes-define.py`; se uma linha cita um relatório que você não recebeu, peça o relatório):
- a linha diz `pendente`, `falhou` ou outra coisa que não é `N.A. — <motivo>`, `dispensada — <motivo>` ou o nome do relatório;
- a linha é `N.A.` sem motivo, ou dispensa sem motivo, sem nome ou sem data válida na nota;
- a linha cita um relatório que não é o deste DEFINE (`NBC_REVIEW_<F>.md`, `RTC_REVIEW_<F>.md`, `IRPF_REVIEW_<F>.md`) ou que falta em `sdd/reviews/`;
- um relatório da feature, citado ou não (vale também com a linha `N.A.` ou `dispensada`), não se lê, ou, fora de bloco de código: não tem `**Resultado:**` com `REVISADO`, `NAO_SE_APLICA` ou `FORA_DA_JURISDICAO`; não tem a seção `## Achados`; em `REVISADO`, não tem a seção `## Vereditos por AT` (relatório cortado); tem título de achado fora de `### A<n> · <AT-nnn|novo> · <veredito> · <tipo> · <força>` (sem o tipo, só no relatório NBC antigo); ou tem linha `**Decisão:**` fora de um achado, ou duas no mesmo;
- um achado está sem decisão (`aplicar`, `recusar` ou `adiar`), sem quem decidiu, sem data e hora em UTC que existam (`AAAA-MM-DDTHH:MMZ`), recusado sem motivo, adiado sem motivo (exceto no relatório NBC antigo, de títulos sem o tipo), ou aplicado num conflito (com `Leitura A`/`Leitura B`) sem a `Leitura escolhida`.

Quem decide é o usuário, um achado por vez. DEFINE sem as linhas (versão anterior): avise em 1 linha que as revisões `sdd-nbc-review`, `sdd-rtc-review` e `sdd-irpf-review` podem ser pedidas antes do Design, e siga. Não diga que leu um relatório que não recebeu.

Se algum desses pontos bloquear arquitetura, perguntar ao usuário. Não “corrigir” silenciosamente o DEFINE.

### 3. Inspecionar o contexto técnico disponível

Quando houver projeto/código acessível:
- identificar linguagem/framework;
- observar estrutura de diretórios;
- localizar módulos semelhantes;
- observar convenções de configuração;
- localizar testes existentes;
- identificar integrações e abstrações reutilizáveis;
- identificar padrões de logging/observabilidade;
- identificar catálogo de agentes, se existir.

Quando não houver:
- não inventar paths, bibliotecas ou agentes;
- perguntar por stack e estrutura mínima necessárias para um File Manifest concreto;
- permitir projeto greenfield apenas após o usuário confirmar stack/base técnica.

### 4. Detectar decisões técnicas bloqueantes

Listar internamente as decisões necessárias para:
- fronteiras de componentes;
- persistência e modelo de dados;
- contratos de integração;
- execução síncrona/assíncrona;
- idempotência e retries;
- autenticação/autorização;
- configuração;
- observabilidade;
- estratégia de testes;
- arquivos a criar/modificar;
- runtime LLM, quando aplicável.

Não perguntar sobre escolhas que já estejam resolvidas pelas fontes ou pelos padrões existentes do projeto.

Preferir uma pergunta principal por mensagem. Quando alternativas forem claras, apresentar 2–4 opções, recomendar uma com justificativa e permitir alternativa aberta.

### 5. Criar Architecture Overview

Produzir um diagrama ASCII legível que represente:
- entradas;
- componentes;
- armazenamento;
- integrações externas;
- saídas;
- direção principal do fluxo.

O diagrama deve ser coerente com Components e Data Flow.

Não adicionar componente sem função definida.

### 6. Definir Components

Para cada componente, registrar:
- nome;
- responsabilidade;
- tecnologia/padrão;
- entradas;
- saídas;
- dependências.

Favorecer componentes coesos e fronteiras simples.

Evitar nova abstração quando uma estrutura existente atende ao requisito.

### 7. Documentar Key Decisions como ADRs inline

Para cada decisão significativa, registrar Status, Date, Context, Premissas, Choice, Rationale, Alternatives Rejected e Consequences.

Premissas: na decisão que depende de comportamento externo ou de dado, uma por linha, com origem (`codigo`, `dados`, `documentado`, `informado`, cada uma com a sua evidência) e estado (`conferida` ou `pendente`); senão, `nenhuma`. Premissa `pendente` numa decisão de risco: ofereça a sondagem só leitura antes de gravar, com as travas de `references/design-protocol.md` (Gate de decisão).

Registrar decisões que mudam arquitetura, custo de manutenção, contratos, dados, deployment, segurança ou testabilidade.

Não criar ADR para detalhe trivial.

Quando a escolha vier diretamente do DEFINE, preservar a decisão e explicar apenas seu impacto técnico; não fingir que alternativas foram reavaliadas nesta fase.

### 8. Criar File Manifest

Listar todos os arquivos que o Build deverá criar, modificar ou excluir.

Cada linha deve conter número, caminho, ação, propósito, owner/agent e dependências; nenhuma coluna a mais.

Logo depois do manifest, `## Tarefas em palavras simples` (`| # | O que muda | Pronto quando |`): uma linha por `#`, cada texto com até 160 caracteres, dizendo o que muda para a pessoa e o que dá para conferir, sem nome de arquivo nem termo do método. O `design-lint.py` a confere quando o DESIGN entra no projeto.

Em seguida, `## Recuperação` (`| # | Efeito | Como desfazer | Reversível? |`): uma linha por migration, edge function, cron ou escrita em dado de produção do manifest, com a estratégia na irreversível (`references/design-protocol.md`, Gate do File Manifest); sem efeito, `N.A. — <motivo>`.

Regras:
- usar caminhos reais do projeto quando disponíveis;
- não inventar caminhos fingindo que foram observados;
- em greenfield, usar caminhos coerentes com a stack confirmada;
- incluir arquivos de teste;
- incluir configurações, migrations, schemas e prompts quando fazem parte da implementação;
- evitar dependência circular;
- numerar dependências pelo índice do manifest.

Se agentes especializados não forem conhecidos, usar `(general)` e registrar `Agent Discovery: Not available`. O Agent
Assignment Rationale é condicional: sem consumidor (Build sem agentes especialistas), `N.A. — <motivo>`, e a subseção fica.

### 9. Definir Code Patterns

Cite o padrão que já existe, não cole o código dele (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`, com o que muda).
Snippet curto e copy-paste ready só sem padrão para citar, e só para padrões-chave que reduzam ambiguidade no Build.

Priorizar:
- assinatura/interface central;
- schema/model relevante;
- padrão de erro;
- configuração;
- contrato de integração.

Usar a linguagem real da stack confirmada.

Não escrever a implementação inteira no DESIGN.

### 10. Aplicar regra de LLM Prompts

Consultar [references/llm-prompts.md](references/llm-prompts.md).

Se `LLM Prompts: false`:
- fazer rechecagem defensiva sobre Brainstorm + DEFINE + UX Review + escopo do Design;
- se não houver sinais, não criar seção `## LLM Prompts`;
- se houver sinais conflitantes, perguntar antes de continuar.

Se `LLM Prompts: true`:
- criar `## LLM Prompts` entre Code Patterns e Data Flow;
- inventariar todo prompt/runtime LLM planejado;
- ferramenta que a IA chama é uma linha `tool` do inventário, com contrato (ver references/llm-prompts.md);
- classificar cada item como `one-shot`, `loop` ou `tool`;
- definir contrato por prompt;
- cruzar o inventário com File Manifest e serviços que chamam LLM;
- não gerar o prompt final nesta fase.

### 11. Descrever Data Flow

Representar a sequência operacional ponta a ponta.

Para cada passo relevante, deixar claro:
- entrada;
- transformação;
- persistência;
- chamada externa;
- estado/falha;
- saída.

Cobrir também o principal caminho de erro quando isso afeta arquitetura.

### 12. Definir Integration Points

Para cada integração externa, registrar:
- sistema;
- tipo;
- autenticação;
- direção;
- timeout/retry relevante;
- comportamento de falha.

Não inventar credenciais, endpoints ou limites.

Se não houver integrações, usar `None`.

Logo depois, `## Interfaces entre camadas` quando o manifest toca 2 ou mais camadas do projeto: uma linha por fronteira (`references/design-protocol.md`, Gate de operabilidade); com 1 camada, `N.A. — <motivo>`.

### 13. Planejar Testing Strategy

Mapear requisitos e riscos para testes:
- unit;
- integration;
- E2E;
- smoke/eval/typecheck quando derivado do DEFINE.

Não inventar ferramenta se o projeto não a usa ou o usuário não a confirmou.

Preservar alinhamento com Acceptance Tests e Verify Gate do DEFINE.

### 13b. Registrar as Landmines aplicáveis

O DESIGN sempre tem `## Landmines aplicáveis`, logo depois do File Manifest, mesmo que o template não a traga: o `design-lint.py` reprova o DESIGN sem ela quando ele entra no projeto. Com o playbook colado pelo usuário (o arquivo de landmines que o init cria em `sdd/`), uma linha por entrada que toca as superfícies do manifest (nenhuma: `0 aplicáveis` e a lista do que procurou). Sem o playbook, não finja a varredura: use a 2ª linha abaixo, como está. Mantenha a primeira coluna como `Fonte` e a última como `Veredito`: é por esses nomes que o curador do playbook conta a landmine.

```markdown
## Landmines aplicáveis

| Fonte | Superfície | Veredito |
|---|---|---|
| `LM-012` | hash SHA-256 inteiro | ✔ tratado: … |
| — | N.A. | modo web sem o playbook: a varredura roda quando o DESIGN entra no projeto |
```

### 14. Definir Error Handling

Cobrir ao menos:
- entrada inválida;
- dependência externa indisponível;
- timeout;
- falha de persistência quando aplicável;
- conflito/idempotência quando aplicável;
- erro de LLM quando aplicável.

Registrar retry apenas quando seguro e compatível com idempotência.

### 15. Definir Configuration, Security e Observability

Configuration (condicional: sem código que leia configuração nova, `N.A. — <motivo>`, e a seção fica):
- externalizar tunables;
- evitar segredo em código;
- marcar origem de valores sensíveis.

Security:
- autenticação/autorização;
- validação de entrada;
- segredos;
- PII/dados sensíveis;
- least privilege;
- riscos específicos da feature.

Observability (condicional: sem quem acompanhe log, métrica ou alerta, `N.A. — <motivo>`; Security é sempre preenchida):
- logs;
- métricas;
- tracing quando aplicável;
- sinais ligados a Success Criteria e Verify Gate quando possível.

### 16. Validar consistência cruzada

Confirmar:
- todos os componentes aparecem no diagrama ou têm justificativa;
- File Manifest implementa todos os componentes relevantes;
- dependências do manifest são acíclicas;
- testes cobrem riscos e Acceptance Tests;
- integrações têm tratamento de erro;
- configurações citadas existem no manifest quando precisarem de arquivo;
- segurança e observabilidade não contradizem constraints;
- LLM Prompt Inventory está completo quando `true`;
- Out of Scope não aparece acidentalmente no plano.

### 17. Preencher o asset canônico

Usar [assets/DESIGN_TEMPLATE.md](assets/DESIGN_TEMPLATE.md) como única fonte estrutural do documento final.

Preservar os títulos e a ordem das seções obrigatórias.

Adicionar `## LLM Prompts` somente na condição definida.

Remover placeholders. Não deixar `TBD`, `{placeholder}` ou `[NEEDS CLARIFICATION]` em um DESIGN marcado `Ready for Build`.

### 18. Conferir o documento

Releia o DESIGN inteiro contra o checklist de qualidade desta skill (seções, File Manifest, consistência cruzada, nenhum placeholder, Next Step exato).

Corrigir todas as falhas estruturais antes de entregar a versão final.

A releitura confere estrutura e consistência básica; não substitui revisão arquitetural.

### 19. Salvar e entregar

Nome padrão:
`DESIGN_{FEATURE_NAME}.md`

**Onde salvar.** Grave em `sdd/features/` na raiz do projeto — pasta visível, igual em qualquer agente. Cada documento tem a sua pasta: BRAINSTORM, DEFINE e DESIGN em `sdd/features/`, BUILD_REPORT em `sdd/reports/`, revisões em `sdd/reviews/`, fichas em `sdd/handoffs/`.

Se houver filesystem do projeto:
- salvar como `sdd/features/DESIGN_{FEATURE_NAME}.md`;
- não sobrescrever silenciosamente arquivo existente.

Se não houver:
- entregar o `.md` para download quando a plataforma permitir (ou no chat), dizendo que ele não foi gravado; nunca dê a entender que gravou.

### 20. Encerrar com o handoff padrão

A última seção deve ser exatamente:

```markdown
## Next Step

Execute o **SDD Build by RDD**.
```

Não acrescentar slash command, caminho, upload, GPT/Skill ou ação paralela depois desse texto.

## Quality gate

Antes de marcar `Ready for Build`:

- [ ] Brainstorm lido integralmente.
- [ ] DEFINE lido integralmente.
- [ ] UX Review incorporado quando fornecido.
- [ ] Requisitos autoritativos preservados.
- [ ] Contexto técnico observado ou explicitamente confirmado.
- [ ] Architecture Overview claro, com o diagrama num bloco ```` ```text ````.
- [ ] Components coerentes com o diagrama.
- [ ] Decisões significativas documentadas com racional; premissas com origem e estado; sondagem só leitura oferecida, com as travas, na pendente de risco.
- [ ] Alternatives Rejected e Consequences registradas nas decisões relevantes.
- [ ] File Manifest completo, com testes/configuração quando aplicável.
- [ ] Paths não foram falsamente apresentados como observados.
- [ ] Dependências do File Manifest não são circulares; `Total Files` é igual ao número de linhas do manifest.
- [ ] `## Recuperação` para cada efeito persistente; `## Interfaces entre camadas` com 2+ camadas (ou `N.A. — <motivo>`).
- [ ] Toda decisão tem os rótulos do asset (Status, Context, Choice, Rationale, Alternatives Rejected, Consequences).
- [ ] Requirements Traceability liga cada AT e cada MUST a um componente ou arquivo.
- [ ] Code Patterns citam o padrão existente (`patterns/<x>.md §Esqueleto` ou `arquivo:linha`); snippet só sem padrão, copy-paste ready e compatível com a stack.
- [ ] Agent Assignment, Configuration (sem segredo hardcoded) e Observability (sinais úteis) preenchidas quando há consumidor, ou `N.A. — <motivo>`, nunca removidas.
- [ ] LLM Prompts segue a regra condicional.
- [ ] Data Flow é coerente com arquitetura.
- [ ] Integration Points têm comportamento de falha.
- [ ] Testing Strategy cobre requisitos e riscos, numa tabela.
- [ ] `## Landmines aplicáveis` existe: as linhas da varredura, `0 aplicáveis` ou a linha N.A. do modo web.
- [ ] Error Handling cobre falhas relevantes.
- [ ] Security Considerations são específicas.
- [ ] Não há item Out of Scope planejado para implementação.
- [ ] Não há placeholder, TBD ou clarificação bloqueante.
- [ ] A releitura do documento contra este checklist foi feita.
- [ ] Documento final se chama `DESIGN_{FEATURE_NAME}.md`.
- [ ] Next Step contém somente `Execute o **SDD Build by RDD**.`

## Tratamento de exceções

- Brainstorm ausente: pedir o arquivo; não reconstruir silenciosamente.
- DEFINE ausente: pedir o arquivo; não elaborar Design final apenas do Brainstorm.
- DEFINE contradiz Brainstorm: seguir DEFINE para requisitos e registrar a divergência apenas se afetar uma decisão técnica.
- UX Review contradiz DEFINE: perguntar qual direção prevalece quando o conflito for material.
- `LLM Prompts` ausente/ambíguo: perguntar; não escolher por conta própria.
- Sem contexto de código: pedir stack/estrutura necessária; não fingir inspeção.
- File Manifest não pode ser concretizado: manter status de rascunho e clarificar.
- Biblioteca/serviço não confirmado: apresentar alternativas e perguntar se a escolha for bloqueante.
- Usuário quiser encerrar com pendência bloqueante: entregar `Draft`/`Needs Clarification`, sem afirmar `Ready for Build`.
- Revisão externa formal: aplicar [references/advisor-review.md](references/advisor-review.md) e registrar cada nota no `## Advisor Ledger` como `APLICADA`, `REBATIDA_EVIDENCIA` ou `REBATIDA_ESCOPO`.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
