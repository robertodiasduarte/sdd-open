# BRAINSTORM: F34 Investigação da frente (`sdd-investigar`)

> Exploratory session to clarify intent and approach before requirements capture

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Date** | 2026-11-29 |
| **Author** | brainstorm-agent (sessão com o Roberto) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** uma etapa opcional antes do Brainstorm, análoga à KB e à engenharia reversa, em que o agente investiga o
**próprio sistema** (código e dados, só leitura) antes de alterar um comportamento que já existe. "Algo realmente
temporário, válido apenas para a frente a ser desenvolvida, porque é muito perecível a informação." Três objetivos:
facilitar a vida do aluno, padronizar a investigação, não deixar o aluno esquecer de investigar antes de alterar.
Entrada completa: `sdd/features/ESCOPO_F34_SDD_INVESTIGAR.md` (problema, caso de origem anonimizado, o que o Open já
tem, R1 a R5, proposta, D1 a D11, A1 a A11).

**Context Gathered:**
- O cartógrafo (`sdd-define` passo 1.5, `references/cartografo.md`, `sdd/bin/contexto-lint.sh`) mapeia as regras que o
  **código** de um domínio impõe, é permanente, roda dentro do Define, não consulta banco e, pela regra de
  contaminação, não pode ver a pergunta da frente. O `--validade` dele já sabe dizer quando um mapa venceu porque um
  arquivo citado mudou.
- A `sdd-engenharia-reversa-saas` é o molde: etapa antes do Brainstorm, classes de evidência (`observado`,
  `documentado`, `informado`, `inferido`, `nao_verificado`), ID por achado, validador próprio
  (`scripts/validate_reverse.py`), 4 casos em `evals/cases.json`. É para SaaS de terceiros, só fontes públicas.
- O Verify Gate já tem uma linha obrigatória do Technical Context, a `Governança` (exit 5 sem valor final). A F34
  **não** segue esse caminho (D2).
- O `trilha.sh` decide trilha curta (sem DEFINE, até 3 arquivos e 100 linhas) e hoje não avisa nada sobre o conteúdo.
- A `copiar-docs.sh` só conhece BRAINSTORM, DEFINE, DESIGN e UX_REVIEW e copia; o `PREFIXOS` do `sdd-archive.py` não
  tem `ENGENHARIA_REVERSA` nem `INVESTIGACAO`.
- **Mudou durante a sessão (`origin/main` = `53df378`):** a fila `sdd/ROADMAP.md` foi adotada na `main` (`b7b39db`) e
  já tem a F34 em 2º, "depois de: F33"; a tabela *Estado das frentes* foi congelada (`e042ea1`). A linha que esta
  sessão pôs na tabela foi revertida (`6e45c79`). `roadmap.sh estado`: **F33 aberta, próxima a S3**.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `.agents/skills/sdd-investigar/` (fonte; cópias por `sdd-open.sh sync`) · `sdd/bin/investigacao-lint.sh` · `sdd/templates/` · ligações em `sdd-brainstorm`, `sdd-define`, `sdd-build`, `sdd-release`, `sdd-new-session` (`copiar-docs.sh`), `sdd/bin/sdd-archive.py`, `sdd/bin/verify-gate.sh`, `sdd/bin/trilha.sh`, `sdd/templates/fragments/RESUMO_ETAPA.md`, `AGENTS.md.tmpl` | bash 3.2 + python3 padrão; suíte do Windows (F16W); starter recebe pela geração a partir da tag (F17) |
| Relevant KB Domains | N/A (o Open não tem `sdd/kb/` próprio para o fluxo) | o molde vem da engenharia reversa e do cartógrafo |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | D1 — o `INVESTIGACAO_{F}.md` vai para o git? | Sim: versionado na branch da frente, aposentado na release (`sdd/archive/<F>/`) | "Temporário" = vale só para esta frente, não "fora do git"; a revisão vê a evidência |
| 2 | D2 — a linha `Investigação` do DEFINE trava o Verify Gate? | **Não trava, só avisa.** "Nem toda frente começa por uma investigação: pode começar por KB, por engenharia reversa ou simplesmente por uma ideia." | A6 muda: sem a linha, o gate avisa e segue (exit inalterado). O "não esquecer" depende das ofertas (D5) |
| 3 | D4 — onde nasce antes da frente existir e como atravessa? | Onde o aluno estiver. Dentro de uma frente, grava ali. No checkout principal, grava solto e a `copiar-docs.sh` **move** para a frente nova (entra no 1º commit). Se der "nada a mudar", a skill oferece apagar o arquivo solto | A4 = mover, não copiar |
| 4 | As 7 perguntas fixas (5.2) ficam? | Ficam 7, com a **4 ampliada**: "Todos os caminhos: por onde alguém chega ao resultado, **e quem mais lê ou grava o mesmo dado**" | Cobre dependência sem 8ª seção |
| 5 | As classes de evidência (5.3)? | **6 classes:** `codigo`, `dados`, `documentado`, `inferido`, `nao_verificado` e **`informado`** (evidência: quem disse e quando). O lint **avisa** quando uma `informado` sustenta uma decisão da pergunta 7 sem conferência | O que o aluno diz não vira `inferido` nem `dados` |
| 6 | D3 — nomes? | `sdd-investigar` · `INVESTIGACAO_{F}.md` · etapa "Investigação" (linha `Inv` na tabela de fases, entre ER e 0). Duas portas: o aluno chama `/sdd-investigar` direto, ou o agente percebe que ele quer investigar o que existe | Nomes conferidos sem colisão no repositório |
| 7 | D5 — como o agente percebe que mexe em algo existente? | Descrição da skill + linha no `AGENTS.md` + passo 0 do Brainstorm e do Define com **pistas e, na dúvida, uma pergunta direta** ("Isso muda algo que já funciona hoje?"); sem pista, nada | A8 |
| 8 | D6 — validade? | `codigo` vence quando um arquivo citado muda depois do commit do cabeçalho; `dados` vence com **7 dias** (slot no `sdd/config.yaml`). O pré-voo do Build mostra só as vencidas e pede para refazer aquelas, sem travar | A3 |
| 9 | D7 — revisor contestador? | **Fora da 1ª versão, com volta condicionada ao A11**: se a skill não achar sozinha os achados 4 ou 6 do caso de origem, ele volta nesta frente antes da release | Registrado em YAGNI |
| 10 | D8 — sem banco ou sem acesso? | A pergunta 2 fica `nao_verificado` **com a consulta só de leitura pronta** para o aluno rodar; colado o número, vira `dados` com "rodada por <quem>". Projeto sem banco usa arquivos ou logs; sem nenhum, `N.A. — sem dado guardado` | Sem classe `prova_manual` |
| 11 | D9 — trilha curta? | **Avisa só quando o diff toca o banco** (`.sql`, pasta `migrations/`, arquivo de schema) sem `INVESTIGACAO_{F}.md`; uma linha no pré-voo da `sdd-release`, registrada no ledger; não trava | A9 |
| 12 | D10 — fila? | **Resolvida pelos fatos:** a fila foi adotada na `main` e a F34 já está nela. Nada a fazer nesta frente além de não usar a tabela congelada | — |
| 13 | D11 — lacuna `ENGENHARIA_REVERSA_`? | **Sim, na mesma mexida:** entra no `PREFIXOS` do `sdd-archive.py` e na `copiar-docs.sh`, um teste cada; arquiva só quando o nome bate com a feature (o arquivo leva o nome do SaaS) | A5 |

**Minimum Questions:** 3 (to ensure clarity before proceeding)

---

## Perfil de risco

> Confirmado pelo Roberto ("certo"). O "sistema" é a skill; o dado sensível é o do projeto do aluno, que ela lê.

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | O documento vai para o git da frente; em repositório público, qualquer um. Por isso **só contagens**: nunca linha crua, nome, CPF, e-mail ou telefone, nem valor de pessoa no filtro de uma consulta gravada. O lint procura esses padrões (reaproveitando a `sdd-higiene-dado`) |
| Quem pode mudar? | A investigação **nunca escreve** no sistema investigado: nada de transação, fixture ou gate contra produção. O lint recusa consulta que não seja só de leitura (maiúsculas, minúsculas, comentário no meio). O documento muda pelo agente da frente e pelo aluno, via git |
| Quanto alguém pode pedir? | Sem rota pública, login ou chamada paga nova. Custo = tokens do agente + consultas ao banco do aluno. Prazo curto (termina quando as 7 perguntas estão respondidas para esta mudança) e consulta pesada só com aviso antes |

---

## Sample Data Inventory

> Roberto, resposta (c): nada a mais; seguir com as três amostras que já temos.

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/features/ESCOPO_F34_SDD_INVESTIGAR.md` §2 | 1 caso (7 achados, 5 falhas) | Caso de origem anonimizado; só forma e contagens |
| Output examples | `sdd/fixtures/contexto/valido-completo.md` | 1 (48 linhas) | Formato e cabeçalho com validade do cartógrafo |
| Ground truth | `.agents/skills/sdd-engenharia-reversa-saas/evals/cases.json` | 4 casos | Classes, IDs e postura só leitura |
| Related code | `sdd/bin/contexto-lint.sh --validade` · `.agents/skills/sdd-engenharia-reversa-saas/scripts/validate_reverse.py` · `.agents/skills/sdd-higiene-dado/scripts/alarme.sh` | 3 | Peças a reaproveitar: validade, classes/IDs, dado pessoal |

**How samples will be used:**

- O caso de origem vira a prova A11 (refeita no privado, só leitura, só contagens voltam) e fixtures anonimizadas do lint.
- O formato do cartógrafo orienta o cabeçalho (`Conferido em`, `Commit`) e a validade por arquivo.
- Os casos da engenharia reversa orientam os casos de avaliação da skill nova.

---

## Approaches Explored

### Approach A: skill própria `sdd-investigar`, reaproveitando peças ⭐ Recommended

**Description:** skill nova com modelo e lint próprios (`sdd/bin/investigacao-lint.sh`, bash 3.2 + python3 padrão), que
chamam a validade do cartógrafo e a busca de dado pessoal em vez de reescrevê-las; as ligações nas outras skills são
linhas, não peças novas.

**Pros:**
- Respeita as três diferenças fixadas: desta frente (não do domínio), código **e** dados, antes do Brainstorm.
- Um nome só para o aluno (D3) e para o agente achar pela descrição (D5).
- Cartógrafo e engenharia reversa ficam intactos.

**Cons:**
- Uma skill a mais no catálogo (manifest, testes, casos de avaliação).

**Why Recommended:** é a única que não quebra o contrato de outra skill.

---

### Approach B: modo "frente" no cartógrafo

**Description:** ensinar o cartógrafo a ver a pergunta da frente e consultar dados.

**Pros:**
- Uma skill a menos.

**Cons:**
- Quebra as três regras que tornam o mapa confiável (sem contaminação, sem banco, permanente).
- Roda dentro do Define; a investigação vem antes.

---

### Approach C: modo "próprio sistema" na engenharia reversa

**Description:** um modo novo da `sdd-engenharia-reversa-saas` que aponta para o próprio repositório.

**Pros:**
- Reaproveita o molde inteiro.

**Cons:**
- O aluno chamaria "engenharia reversa de SaaS" para olhar o próprio código.
- O validador passaria a ter dois contratos; a skill conduz Brainstorm e Define, e a investigação não.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-11-29 (Roberto: "A, skill própria reaproveitando peças") |
| **Reasoning** | Mantém cartógrafo e engenharia reversa intactos; reaproveita validade, classes e busca de dado pessoal |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Documento no git da frente, arquivado na release (D1) | sobrevive à queda da sessão; a revisão vê a evidência | fora do git |
| 2 | Linha `Investigação` no DEFINE só **avisa** no gate (D2) | a frente pode começar por KB, engenharia reversa ou ideia | trava (exit 5) como a Governança; trava só em DEFINE novo |
| 3 | Nasce onde o aluno estiver; a `copiar-docs.sh` **move** do checkout principal (D4) | a coisa começa com uma pergunta, não com um comando | sempre dentro de uma frente |
| 4 | 7 perguntas, a 4 inclui "quem mais lê ou grava o mesmo dado" | dependência sem seção nova | 7 sem mudança; 8 perguntas |
| 5 | 6 classes, com `informado` e aviso quando sustenta decisão sem conferência | separa o dito do visto | 5 classes |
| 6 | `sdd-investigar` · `INVESTIGACAO_{F}.md` · "Investigação" (D3) | verbo que o aluno usaria; sem colisão | `sdd-diagnostico` (colide com checar-ambiente e desempenho-banco); `sdd-estado-atual` |
| 7 | Oferta por descrição, `AGENTS.md` e passo 0 com pistas + pergunta na dúvida (D5) | sem trava, perceber bem é o que evita o esquecimento | pergunta sempre; só pistas |
| 8 | Validade: `codigo` por arquivo mudado; `dados` com 7 dias, slot no config (D6) | cada tipo perece de um jeito | 14 dias; tudo vence no início do Build |
| 9 | Contestador fora, volta se o A11 falhar no 4 ou no 6 (D7) | provar a falta antes de pagar a peça | opcional; sempre |
| 10 | Sem acesso: `nao_verificado` com consulta pronta; vira `dados` "rodada por" (D8) | nunca inventar número; sem classe nova | `prova_manual`; pular a pergunta 2 |
| 11 | Trilha curta avisa só quando o diff toca banco, registrado no ledger (D9) | risco desigual; aviso em tudo vira ruído | avisar sempre; exigir linha mínima |
| 12 | Fila: nada a fazer, a F34 já está na `sdd/ROADMAP.md` (D10) | fato novo da `main` | registrar na tabela (congelada) |
| 13 | `ENGENHARIA_REVERSA_` no arquivamento e na cópia nesta frente (D11) | mesmos arquivos e testes | outra frente |
| 14 | ⛔ Build só depois do fim da F33 (R4) | as duas mexem na `sdd-new-session` e na `sdd-release` | — |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Revisor contestador (agente fresco que tenta refutar as perguntas 3 e 4) | as 7 perguntas podem bastar; o A11 decide | Yes — nesta frente, se o A11 falhar no achado 4 ou 6 |
| Trava no Verify Gate | a frente pode começar por KB, engenharia reversa ou ideia (D2) | No |
| Classe `prova_manual` | `dados` com "rodada por" já diz isso (D8) | No |
| 8ª pergunta "quem depende disso" | entrou na pergunta 4 | No |
| Mudança na colheita da release para levar candidatos ao playbook ou ao `sdd/contexto` | a pergunta 7 marca o candidato; a colheita atual já recebe o que o agente aponta | Yes — se candidatos se perderem |
| A investigação abrir a frente sozinha no fim | a skill oferece; o aluno chama a `sdd-new-session` (D4) | Yes — se o aluno pedir |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1 — problema, para quem, caminho do aluno, vida do documento | ✅ | "Certo" | No |
| Bloco 2 — ligação com o fluxo (oferta, Define, Build, release, linha de produção, fatias, ⛔ F33) | ✅ | "Certo" | No |

**Minimum Validations:** 2 (to ensure alignment)

---

## Suggested Requirements for /define

Based on this brainstorm session, the following should be captured in the DEFINE phase:

### Problem Statement (Draft)
Quando uma frente altera um comportamento que já existe, a spec nasce de suposição porque nada no fluxo manda
investigar o sistema atual (código e dados) antes, com evidência, e o que se descobre fica na conversa.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que vai mudar uma regra | não sabe que precisava investigar; descobre variantes e contornos tarde ou pelo usuário |
| Agente da frente (Brainstorm, Define, Design) | recebe um prompt escrito à mão em vez de um documento com evidência |
| Revisor | não vê a evidência em que a decisão se apoiou |

### Success Criteria (Draft)
Rascunho A1 a A11 do escopo, ajustado pelas decisões:
- [ ] **A1** — O lint recusa `INVESTIGACAO_{F}.md` sem uma das 7 seções, sem cabeçalho (`Conferido em`, `Commit`,
      pergunta de partida) ou com afirmação sem ID, classe (uma das 6) ou a evidência da classe; **avisa** de
      `informado` que sustenta decisão da pergunta 7 sem conferência.
- [ ] **A2** — O lint recusa consulta que não seja só de leitura (`INSERT`, `UPDATE`, `DELETE`, `MERGE`, DDL, `BEGIN`,
      `COMMIT`, `CALL`, `COPY`), em maiúsculas, minúsculas e com comentário no meio; recusa CPF, e-mail e telefone.
- [ ] **A3** — A validade acusa vencida a afirmação `codigo` cujo arquivo citado mudou depois do commit do cabeçalho, e
      a `dados` com mais de 7 dias (slot do `sdd/config.yaml`); não acusa as demais.
- [ ] **A4** — A `copiar-docs.sh` **move** `INVESTIGACAO_{F}.md` (e `ENGENHARIA_REVERSA_{F}.md`) do checkout principal
      para a frente de nome idêntico, e não toca nome parecido.
- [ ] **A5** — O `sdd-archive.py` aposenta `INVESTIGACAO_{F}.md` e `ENGENHARIA_REVERSA_{F}.md` com a feature; não
      aposenta `ENGENHARIA_REVERSA_` de outro nome.
- [ ] **A6** — DEFINE sem a linha `Investigação` faz o Verify Gate **avisar** e não muda o exit; com a linha (arquivo,
      `N.A. — <motivo>` ou `pulada — <motivo>`), sem aviso.
- [ ] **A7** — O resumo de etapa mostra a investigação: ✅ com o arquivo, ➖ só com pulo registrado, ⬜ no resto.
- [ ] **A8** — `sdd-brainstorm` e `sdd-define` recomendam investigar com pista clara, perguntam uma vez na dúvida e não
      falam nada numa ideia nova.
- [ ] **A9** — Pela trilha curta, diff que toca `.sql`, `migrations/` ou schema sem investigação gera uma linha de
      aviso no pré-voo e no ledger, e não trava.
- [ ] **A10** — Sem `INVESTIGACAO_*`, nada muda para quem não usa a skill, salvo o aviso da A6.
- [ ] **A11** — A investigação refeita pela skill no projeto privado, só de leitura, acha os achados 1, 4 e 6 sem ajuda
      do usuário; só contagens voltam. Falhou no 4 ou no 6 ⇒ o contestador (D7) volta.

### Constraints Identified
- **⛔ Build só depois do fim da F33** (última fatia publicada pela `sdd-release`, papel no `main`, F33 encerrada na
  fila). Ao começar: rebase sobre o `origin/main` e conferir `sdd-new-session` e `sdd-release`; mudou ⇒ `sdd-iterate`.
- Repositório público: do privado, só forma e contagens.
- Só leitura de verdade; dado pessoal nunca entra; temporário de verdade.
- Fonte das skills em `.agents/skills/` (cópias por `sdd-open.sh sync`); tabela de fases no `AGENTS.md.tmpl`; starter
  pela geração a partir da tag (F17).
- bash 3.2 + python3 padrão; suíte do Windows (F16W).
- IDs `LM-nnn` colidem com a F33: a curadoria confere antes de gravar.
- Fatias prováveis (o Design confirma): **S1** artefato (skill, modelo, lint, validade, cópia, arquivamento);
  **S2** ligação (linha do DEFINE com aviso, ofertas, pré-voo, trilha curta, resumo de etapa, tabela de fases).

### Out of Scope (Confirmed)
- Trava no Verify Gate; mapear o sistema inteiro (cartógrafo, KB); desempenho do banco (`sdd-desempenho-banco`);
  produto de terceiros (engenharia reversa); escrever em produção, criar dado de teste ou rodar gate contra produção.
- Revisor contestador na 1ª versão (volta condicionada ao A11); classe `prova_manual`; mudança na colheita da release;
  abertura automática da frente.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 13 decisões + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 2 |
| Duration | 1 sessão (29/11) |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F34_SDD_INVESTIGAR.md`
