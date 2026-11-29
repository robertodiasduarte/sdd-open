# PESQUISA — como outras ferramentas de SDD para agentes controlam o roadmap

> **Data:** 2026-11-29 · **Para:** o Brainstorm e o Design da F33 (`sdd/features/ESCOPO_F33_ROADMAP.md`).
> **Método:** leitura do repositório ou da documentação oficial de cada ferramenta (árvore, README, docs, scripts
> e issues). **[C]** = confirmado na fonte citada. **[I]** = inferência. Não foram lidos Discord, Reddit nem blogs:
> as queixas vêm só de issues públicas. O Kiro é fechado (só documentação e issues).

A pergunta feita a cada uma: onde mora a ordem, se o estado é escrito ou derivado, como responde "qual a
próxima?", como detecta descolamento entre plano e repositório, e do que os usuários reclamam.

Três mudanças de endereço que afetam a leitura: o **Beads** mudou para `gastownhall/beads` e trocou o
armazenamento para Dolt; o **GSD** (`gsd-build/get-shit-done`) está arquivado e continua em `open-gsd/gsd-core`;
o **BMAD** está na v7 ("ticket tree") e o `sprint-status.yaml` é da v6.12, congelada na branch `V6.12`.

## 1. GitHub Spec Kit

- **Onde mora:** [C] não há roadmap no núcleo. Um nível: `specs/NNN-slug/{spec,plan,tasks}.md`, com `NNN` = maior
  número mais 1 (ou `--timestamp`). A documentação descreve o "spec of specs": um `ROADMAP.md` em tabela
  `ID | Sub-feature | Depends on | Status | Sub-spec`, "sem tooling especial".
- **Estado:** [C] escrito à mão na tabela; dentro da spec, checkboxes no `tasks.md`.
- **Próxima:** [C] regra em prosa: pegue a próxima entrada cujas dependências estão `done`. Sem comando.
- **Descolamento:** [C] `/speckit.analyze` e `/speckit.converge` atuam dentro de uma spec. Entre specs, só uma
  extensão comunitária (`speckit-roadmap`, com `roadmap.sync`).
- **Queixas:** [C] issue #4270: a numeração não é atômica; duas execuções simultâneas pegam o mesmo número e a
  segunda sobrescreve o `spec.md` da primeira.
- **Fontes:** <https://github.com/github/spec-kit/blob/main/docs/how-to/spec-of-specs.md> ·
  <https://github.com/github/spec-kit/blob/main/scripts/bash/create-new-feature.sh> ·
  <https://github.com/github/spec-kit/issues/4270> · <https://github.com/srobroek/speckit-roadmap>

## 2. BMAD-METHOD

- **v6.12:** [C] um arquivo central `sprint-status.yaml` com mapa plano de status
  (`backlog | ready-for-dev | in-progress | review | done`), dois níveis, gerado por script e atualizado pelo
  agente. A próxima story é a primeira com `backlog`, de cima para baixo; sem dependências explícitas.
- **v6.12, descolamento:** [C] o `validate` checa só formato. O fluxo de conserto reconstrói o estado por
  evidência (épicos, arquivos de story, histórico git), pede confirmação e, em conflito, prefere o status mais
  baixo.
- **v7:** [C] árvore `program-/initiative-/epic-<slug>/tickets/tickets.toml`. A ordem é a posição no arquivo mais
  `after` explícito, inclusive entre épicos. O status não fica no arquivo central: fica no frontmatter do plano
  de cada ticket.
- **v7, próxima e descolamento:** [C] `tickets.py next` deriva `ready_to_refine`, `ready_to_start`,
  `in_progress` e `blocked`. `tickets.py status` emite `drift`, `order_conflict`, `unpinned_after` e
  `undeclared_after`.
- **Queixas:** [C] #2553 (a regeneração do YAML apagava status manuais), #2043 (a revisão deixou de marcar
  `done`), #2936 (o build nunca gravava o status e os dependentes nunca ficavam prontos), #2849 (builds paralelos
  no mesmo checkout sem estado por execução).
- **Fontes:** <https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md> ·
  <https://github.com/bmad-code-org/BMAD-METHOD/tree/V6.12/src/bmm-skills/plan/bmad-sprint-planning> ·
  <https://github.com/bmad-code-org/BMAD-METHOD/issues/2553> · issues #2043, #2936 e #2849 do mesmo repositório

## 3. OpenSpec

- **Onde mora:** [C] não há roadmap. `openspec/changes/<nome>/` (ativas) e `openspec/changes/archive/`. A
  documentação sugere prefixo numérico no nome para ordenar.
- **Estado:** [C] derivado: `openspec list` mostra o progresso pelos checkboxes do `tasks.md`; "ativa" é a pasta
  fora de `archive/`.
- **Próxima:** [C] só dentro de uma change. Entre changes não há ordem nem dependência.
- **Descolamento:** [C] `openspec validate --strict`, e o `archive` recusa delta feito sobre spec desatualizada.
  Não olha o código (a issue #2201 pede um `openspec drift`).
- **Queixas:** [C] #889 (pede mapeamento roadmap → change), #1669 (sobreposição entre changes abertas é invisível
  até uma arquivar), #2254 (da `main`, `list` não enxerga changes criadas em worktrees e mostra 0%), #1743 (quem
  não programa não sabe qual comando rodar a seguir).
- **Fontes:** <https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md> ·
  <https://github.com/Fission-AI/OpenSpec/blob/main/docs/team-workflow.md> ·
  <https://github.com/Fission-AI/OpenSpec/issues/2254> · issues #889, #1669, #2201 e #1743 do mesmo repositório

## 4. Kiro (AWS)

- **Onde mora:** [C] `.kiro/specs/<feature>/{requirements,design,tasks}.md`. A documentação não descreve nada
  acima de uma spec.
- **Estado e próxima:** [C] status de tarefa atualizado pela IDE; grafo de dependências entre tarefas do
  `tasks.md`, agrupadas em ondas, só dentro da spec.
- **Descolamento:** [C] "Sync Files" faz o agente varrer o código e marcar tarefas feitas: julgamento do modelo,
  não lint.
- **Queixas:** [C] #12546 (tarefa-pai marcada completa antes das subtarefas), #12237 (pedido de worktree por
  sessão). [I] não foi achada issue pedindo roadmap entre specs.
- **Fontes:** <https://kiro.dev/docs/specs/> · <https://kiro.dev/docs/specs/best-practices/> ·
  <https://github.com/kirodotdev/Kiro/issues/12546>

## 5. Claude Task Master

- **Onde mora:** [C] `.taskmaster/tasks/tasks.json`, um JSON único, com tasks, subtasks e "tags" como listas
  isoladas; a tag ativa fica em `.taskmaster/state.json`.
- **Estado:** [C] escrito por comando (`set-status`).
- **Próxima:** [C] `task-master next`: pendentes com todas as dependências satisfeitas, por prioridade.
- **Descolamento:** [C] `validate-dependencies` (referência inválida ou circular). Nada contra o código.
- **Queixas:** [C] #88 (conflitos de merge no JSON com duas pessoas), #1306 (sessões paralelas compartilham uma
  tag ativa global), #1319 (`list` e `next` divergem sobre a próxima tarefa), #1104 (pedido de worktrees).
- **Fontes:** <https://github.com/eyaltoledano/claude-task-master/blob/main/docs/task-structure.md> ·
  <https://github.com/eyaltoledano/claude-task-master/issues/88> · issues #1306, #1319 e #1104

## 6. Beads

- **Onde mora:** [C] banco Dolt em `.beads/`, sincronizado por referência própria no remoto git. O
  `issues.jsonl` é só exportação. Não atende "markdown ou YAML no git".
- **Estado e próxima:** [C] escrito por comando; `bd ready` lista as abertas sem bloqueador ativo e `--claim`
  reivindica de forma atômica.
- **Paralelo:** [C] ids por hash, porque id sequencial colide entre branches; todas as worktrees compartilham um
  `.beads` fora das branches.
- **Queixas:** [C] #158 (corrupção e conflito de merge no JSONL com agentes paralelos), #2573 e #2938 (a migração
  para Dolt fez tarefas sumirem e exigiu horas de manutenção da própria ferramenta).
- **Fontes:** <https://github.com/gastownhall/beads/blob/main/README.md> ·
  <https://github.com/gastownhall/beads/blob/main/docs/reference/worktrees.md> ·
  <https://github.com/gastownhall/beads/issues/158>

## 7. Backlog.md

- **Onde mora:** [C] um markdown por tarefa em `backlog/tasks/`, mais `milestones/`, `drafts` e `archive`.
  Dependências, ordinal, prioridade e status no frontmatter.
- **Estado:** [C] status escrito por comando; quadro, grafo e prontidão são derivados na leitura e nunca gravados.
- **Próxima:** [C] sem comando `next`; a lista ordena por ordinal, prioridade e id, e expõe a prontidão. A
  prontidão falha fechada: dependência desconhecida ou ambígua bloqueia.
- **Descolamento:** [C] `backlog doctor` repara ids duplicados; lê o estado das tarefas em todas as branches
  ativas (30 dias). Nada contra o código.
- **Queixas:** [C] #711 (id sequencial colide entre clones; fechada como "not planned"), #689 (mudanças não
  commitadas em worktrees não aparecem), #558 (gravava no repositório principal em vez da worktree).
- **Fontes:** <https://github.com/MrLesk/Backlog.md/blob/main/CLI-INSTRUCTIONS.md> ·
  <https://github.com/MrLesk/Backlog.md/issues/711> · issues #689 e #558

## 8. GSD (get-shit-done, hoje GSD Core)

- **Onde mora:** [C] `.planning/ROADMAP.md` (fases com checkbox, `Depends on`, lista de planos; fases decimais
  para inserção urgente) e `.planning/STATE.md` (frontmatter YAML). Hierarquia milestone, phase, plan.
- **Estado:** [C] híbrido. O `STATE.md` é escrito a cada ação, mas o progresso é contado do disco (fase completa
  quando todo plano tem `SUMMARY.md`). Grava o SHA contra o qual foi escrito.
- **Próxima:** [C] campos `next_action` e `next_phases`; `/gsd-next` lê o estado e despacha um comando.
- **Descolamento:** [C] a mais instrumentada: `state validate [--strict]` compara o `STATE.md` com o disco,
  `state sync` o reconstrói, e há verificação de numeração e de sincronia com o roadmap.
- **Queixas:** [C] #1627 (o estado descolava porque a atualização era instrução em markdown que o agente
  esquecia), #1570 e #1571 (agentes em worktrees paralelas sobrescreviam `STATE.md` e `ROADMAP.md`; conserto no
  PR #1599: só o orquestrador grava esses arquivos, e o executor grava apenas o resumo do próprio plano).
- **Fontes:** <https://github.com/open-gsd/gsd-core/blob/next/docs/reference/state-md.md> ·
  <https://github.com/open-gsd/gsd-core/blob/next/docs/features/statemd-consistency-gates.md> ·
  <https://github.com/gsd-build/get-shit-done/issues/1627> · <https://github.com/gsd-build/get-shit-done/pull/1599>

## 9. Agent OS

- **Onde mora:** [C] `agent-os/product/roadmap.md`, markdown livre por fases. Specs em pastas com prefixo de data
  e hora, não número sequencial.
- **Estado:** [C] escrito pelo agente numa conversa. Sem campo de status, sem comando de próxima, sem validação.
- **Rumo:** [C] a v3 aposentou as fases de implementação e orquestração. [I] o roadmap serve de contexto para a
  spec, não de controle de execução.
- **Fontes:** <https://github.com/buildermethods/agent-os/blob/main/commands/agent-os/plan-product.md> ·
  <https://github.com/buildermethods/agent-os/blob/main/CHANGELOG.md>

## 10. Outros

- **Conductor (Gemini CLI):** [C] `conductor/tracks.md` é um registro único com checkbox por track; estado escrito
  pelo agente, um commit por transição; a próxima é o primeiro track incompleto. Queixas: #55 e #71 (não dá para
  tocar tracks em paralelo). Fonte: <https://github.com/gemini-cli-extensions/conductor>
- **ccpm:** [C] um arquivo por tarefa com `status`, `depends_on`, `parallel` e `conflicts_with`; `next.sh` em bash
  puro (pronta = aberta, dependências fechadas e sem conflito com tarefa em andamento); `validate.sh` checa
  órfãos e referências quebradas. Declara o GitHub Issues como fonte da verdade, ou seja, depende de serviço
  externo. Fonte: <https://github.com/automazeio/ccpm>
- **Shape Up (método humano):** [C] sem backlog: a mesa de apostas decide o próximo ciclo a partir de poucas
  propostas recentes, e o que não terminou não é carregado. O status é posicionado à mão num gráfico, porque a
  contagem de tarefas engana. Fontes: <https://basecamp.com/shapeup/2.2-chapter-08> ·
  <https://basecamp.com/shapeup/3.4-chapter-13>

## Síntese

**Padrões recorrentes**

1. **Arquivo único de estado escrito pelo agente** (BMAD v6, Conductor, Task Master, `STATE.md` do GSD). Uma
   leitura responde "onde estou". [C] É onde estão quase todas as queixas: o agente esquece de atualizar, a
   regeneração apaga edição manual, o último merge vence.
2. **Um arquivo por item, com status e dependências no frontmatter** (Backlog.md, ccpm, BMAD v7). Branches
   diferentes tocam arquivos diferentes. [C] O id sequencial colide entre clones e worktrees, e cada checkout só
   vê o seu estado.
3. **Estado derivado dos artefatos** (OpenSpec; `next` e `status` do BMAD v7; prontidão do Backlog.md; progresso
   do GSD). Não há o que esquecer. [C] Só enxerga o checkout atual, e checkbox marcado não prova código.
4. **Ordem = posição na lista, com dependência explícita só quando real** (BMAD v7, tabela do Spec Kit, GSD). [I]
   É o mais barato para uma ou duas features, onde um grafo completo é excesso.

**Trabalho paralelo sem conflito no arquivo de roadmap**

- **Um escritor só do arquivo compartilhado** [C]: no GSD, o executor na worktree grava apenas o resumo do próprio
  plano.
- **Status fora do arquivo de ordem** [C]: no BMAD v7, o arquivo de ordem muda pouco e o status fica em cada item.
- **Identificador que não colide** [C]: hash (Beads), data e hora (Agent OS, `--timestamp` do Spec Kit), slug
  (OpenSpec). O Backlog.md manteve o sequencial e precisou de um reparador.
- **Leitura entre branches e worktrees** [C]: o Backlog.md varre as branches ativas. [I] Para um método só de
  arquivos, o equivalente é o comando de "próxima" ler `git worktree list` e as branches, sem gravar nada.

**Armadilhas a evitar**

- Atualização de estado como instrução em prosa para o agente (GSD #1627; BMAD #2043 e #2936).
- Regenerar o arquivo de estado sem merge (BMAD #2553).
- Status em arquivo compartilhado escrito de dentro da worktree (GSD #1571).
- Maior número mais 1 como id com sessões paralelas (Spec Kit #4270; Backlog.md #711).
- Ponteiro "ativo" global compartilhado entre sessões (Task Master #1306).
- Dois comandos calculando "próxima" por regras diferentes (Task Master #1319).
- Tratar dependência desconhecida como satisfeita (o Backlog.md falha fechado).
- Reconciliar para cima sem evidência (o BMAD prefere o status mais baixo).
- Validar só o formato do arquivo, e não o plano contra o disco. Só o GSD e o BMAD v7 conferem isso, e nenhuma
  ferramenta confere de forma determinística o roadmap contra o que foi entregue.
