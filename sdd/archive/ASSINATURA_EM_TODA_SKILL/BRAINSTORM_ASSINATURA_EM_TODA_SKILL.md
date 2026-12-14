# BRAINSTORM: Assinatura e versão à vista em toda skill (F66)

> Toda skill do SDD Open abre com a mesma linha: a assinatura do pacote conferida ou não, a versão do projeto e, quando
> há o que fazer, o aviso de projeto desatualizado ou de cópia de skill antiga, com o comando para resolver.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL |
| **Date** | 2026-12-13 |
| **Author** | brainstorm-agent (sessão autônoma pedida pelo Roberto) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** Frente F66 (a assinatura e a versão à vista em toda skill), aberta pelo Roberto em 13/12/2026: "assinatura
e frase em todas as skills, e aviso explícito de SDD Open desatualizado com a recomendação de atualizar". Ficha em
`sdd/frentes/F66.md`, investigação em `sdd/investigacoes/F66.md`.

**Context Gathered:**
- A F55 (a assinatura com o comando verificar, v2.52.1) criou `sdd/bin/assinatura-frase.sh` e o trecho "Assinatura." em 7
  skills: sdd-brainstorm, sdd-define, sdd-design, sdd-ux-review, sdd-build, sdd-release e sdd-seguranca-plataforma. As
  outras 20 não têm. Conferido no origin/main 57f54ae com `grep -l assinatura-frase .agents/skills/*/SKILL.md`.
- O script da F55 só imprime 🔏 com `--inicio`; sem ele, só fala quando a assinatura não foi conferida (⚠️).
- `sdd/bin/versao-nova.sh` (F22, o aviso de versão nova, presente nos projetos desde a v2.17.0) consulta o repositório
  público com `git ls-remote` anônimo e teto de 5 s. Só o doctor, a sdd-new-session (passo 6) e a sdd-release o chamam.
- A F25 (skills duplicadas) já ensina a sdd-checar-ambiente a achar a mesma skill em dois lugares (global e projeto) e
  a tirar a cópia mais velha com autorização.
- O auditor de skills (`sdd/bin/seguranca-skill.py`) dá hoje 0 (pode instalar) a 19 skills e 1 (olhe antes) a 8:
  sdd-build, sdd-checar-ambiente, sdd-configurar-revisores, sdd-iniciar-repo, sdd-new-session, sdd-release,
  sdd-seguranca-plataforma e sdd-seguranca. É a linha de base para comparar depois da mudança.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/abertura.sh` (novo), `sdd/bin/assinatura-frase.sh`, `.agents/skills/*/SKILL.md`, `docs/` | um script novo; as skills só ganham a instrução |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

Sessão autônoma: as respostas vêm da evidência e da ficha, marcadas `ASSUMIDO` quando são escolha minha.

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | A linha aparece em toda chamada de skill ou uma vez por sessão? | Em toda chamada, curta (1 linha) quando está tudo certo; os avisos com comando só quando há o que fazer. ASSUMIDO | a skill não sabe o que é "sessão"; e com a linha sempre presente, a falta dela mostra que o agente pulou o script |
| 2 | A consulta de versão vai à rede em toda skill? | Não: o resultado fica guardado fora do projeto, válido no mesmo dia; uma falha fica guardada por 1 hora. ASSUMIDO | no máximo 1 consulta por dia por computador; sem internet, no máximo 5 s por hora |
| 3 | Projeto atrasado não tem o script novo: como avisar? | Não há caminho em todas as skills de um projeto antigo: o texto delas é o da versão antiga. O que já existe: o `versao-nova.sh` (desde a v2.17.0), chamado pela sdd-new-session, pela sdd-release e pelo doctor. A instrução nova manda usar o `versao-nova.sh` quando o projeto não tem o `abertura.sh` (skill mais nova que o projeto, como uma cópia global). Limite registrado. | o 1º aviso de um projeto anterior a esta versão chega pela sdd-new-session, pela sdd-release ou pelo doctor; depois do upgrade, por toda skill |
| 4 | Uma linha ou duas, e o texto de cada estado? | Uma linha quando está tudo certo; cada problema ganha a sua linha, com o comando (no máximo 3). ASSUMIDO | a linha normal não vira ruído; o aviso nunca se mistura com outro |
| 5 | As skills mudam de versão numa release só ou em lotes? | Numa só, todas as 27 (patch cada uma). ASSUMIDO | o teste confere todas; em lotes, ele ficaria vermelho ou teria exceção |
| 6 | Como saber que a skill carregada é cópia mais antiga? | A skill passa o próprio nome e versão ao script, que compara com `.agents/skills/<nome>/SKILL.md` do projeto e, se diferente, diz qual rodar: `sync` (cópia gerada velha) ou a sdd-checar-ambiente (cópia global, F25). ASSUMIDO | reaproveita a F25 em vez de procurar cópias em pastas pessoais |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | A linha mostra só valores em formato fixo do registro do próprio projeto (versão, lugar de lista fixa, data) e a versão publicada; fica na tela de quem usa. Nada do projeto sai do computador. |
| Quem pode mudar? | Ninguém muda o projeto: o script nunca escreve nele. Ele grava só um arquivo de cache, fora do projeto (pasta de cache do usuário), com a data e uma versão vX.Y.Z; o que lê de lá é validado pelo formato. |
| Quanto alguém pode pedir? | No máximo 1 consulta anônima por dia por computador (mais 1 por hora quando falha), com teto de 5 s; desligável por `open.check_updates: false` ou `SDD_OPEN_CHECK_UPDATES=0`. Nenhuma chamada paga. |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/open-instalado.txt` (formato da F55) | 1 | linhas `versao:`, `assinatura:`, `gravado:` |
| Output examples | saídas do `assinatura-frase.sh` e do `versao-nova.sh` | 2 | textos que já existem e não mudam |
| Ground truth | caso de origem: projeto v2.47.2, última v2.54.2, sdd-roadmap v1.3.0 contra v1.7.1 | 1 | vira fixture de teste (versões inventadas no mesmo formato) |
| Related code | `tests/test_*assinatura*`, `tests/test_*versao*` | — | padrão de teste com repositório local em `SDD_OPEN_REMOTO` |

**How samples will be used:**

- Fixtures de registro nos 3 estados (conferida, não conferida, sem registro) e de versão (em dia, atrasada, sem rede, desligada).

---

## Approaches Explored

### Approach A: Um script de abertura que compõe as peças que já existem ⭐ Recommended

**Description:** `sdd/bin/abertura.sh --skill <nome> --versao <X.Y.Z> [--inicio]` usa o `assinatura-frase.sh` (textos da
F55 sem mudança) e o `versao-nova.sh` (consulta da F22 sem mudança), guarda o resultado da consulta do dia fora do
projeto e compara a versão da skill carregada com a do projeto. Todas as 27 skills trocam o trecho "Assinatura." (ou
ganham um) pela mesma instrução de uma linha.

**Pros:**
- nenhuma proteção existente muda: assinatura, consulta anônima e desligamento continuam os mesmos scripts;
- um script só para a linha, um teste contra a lista completa das skills;
- a rede vai no máximo 1 vez por dia.

**Cons:**
- 27 skills mudam de versão numa release;
- projetos anteriores a esta versão só veem a linha depois do upgrade.

**Why Recommended:** resolve o pedido com o menor texto novo nas skills e sem reescrever o que a F55 e a F22 já provaram.

---

### Approach B: Pôr a linha no AGENTS.md / CLAUDE.md gerado, uma vez por sessão

**Description:** uma regra no `AGENTS.md` mandando rodar a linha no começo de toda sessão, em vez de em cada skill.

**Pros:**
- nenhuma skill muda de versão.

**Cons:**
- o `AGENTS.md` é do aluno: o `init` não sobrescreve e o `upgrade` só deixa a versão nova ao lado; o aviso nunca chegaria
  a quem mais precisa;
- "começo da sessão" não tem gatilho confiável no agente; e a skill chamada à parte (o caso de origem) continuaria muda.

---

### Approach C: Cada skill roda o `versao-nova.sh` direto, sem cache

**Description:** acrescentar às 27 skills as duas chamadas que já existem, sem script novo.

**Pros:**
- nenhum script novo.

**Cons:**
- 5 s de rede em toda chamada de skill, e 5 s de espera sem internet;
- duas instruções por skill e nenhum aviso de cópia velha.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | ASSUMIDO em 2026-12-13 (pipeline autônomo autorizado pelo Roberto) |
| **Reasoning** | menor mudança nas skills, nenhuma proteção afrouxada, rede 1 vez por dia |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | A linha curta aparece em toda chamada | a falta da linha mostra que o agente pulou o script; uma linha só não é ruído | uma vez por sessão (sem gatilho confiável) |
| 2 | Cache do dia fora do projeto; falha guardada por 1 hora | rede 1 vez por dia; sem internet, 5 s por hora no máximo | rede em toda skill |
| 3 | Textos da F55 ficam como estão; o estado "conferida" ganha uma forma curta, sem o comando, fora do `--inicio` | testes e guias da F55 seguem valendo; o comando verificar aparece onde já aparecia e em todo aviso | reescrever a frase |
| 4 | Instrução com plano B: sem `abertura.sh` no projeto, a skill usa o `versao-nova.sh` (exit 10 vira a linha de atraso) | é o único caminho que já existe nos projetos desde a v2.17.0 | nenhum plano B |
| 5 | Comando de atualização na linha de atraso: os passos do clone (`fetch`, `checkout publicada`, `pull`) e o `upgrade` | é o mesmo caminho do doctor e do guia; o `upgrade` mostra o plano e pergunta antes de escrever | só o link da Release |
| 6 | 27 skills sobem de patch numa release | o teste confere todas desde o primeiro dia | lotes |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Sem rede, comparar a versão do projeto com a do clone `~/sdd-open` | o clone pode estar tão velho quanto o projeto; sem rede, a próxima consulta (1 hora) já resolve | Yes |
| Procurar cópias globais da skill nas pastas pessoais | a sdd-checar-ambiente (F25) já faz; a linha só aponta para ela | No |
| Dizer quantas versões de atraso | as duas versões na linha já dizem; contar tags pede a lista inteira | Yes |
| Aviso de atraso nas skills de projetos antigos sem upgrade | impossível sem mudar arquivos que estão no projeto do aluno; limite registrado | No |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Frequência e rede | ✅ | ASSUMIDO (autônomo): linha em toda chamada, rede 1 vez por dia | No |
| Textos e limites (projeto antigo) | ✅ | ASSUMIDO (autônomo): limite registrado, plano B pelo `versao-nova.sh` | Yes (plano B acrescentado) |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O aluno roda skills do SDD Open sem ver se o pacote é o publicado e se o projeto está em dia: só 7 das 27 skills
mostram a assinatura, só 2 avisam de versão nova, e uma cópia velha de skill roda sem aviso.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno (em geral nunca usou terminal) | não sabe que o projeto está atrasado nem que a skill carregada é velha |
| Mentor (Roberto) | dúvidas que vêm de projeto desatualizado |

### Success Criteria (Draft)
- [ ] As 27 skills do pacote têm a instrução de abertura, conferido por teste contra a lista completa de pastas em `.agents/skills/`.
- [ ] `abertura.sh` sai 0 em todos os casos, nunca pergunta, nunca escreve no projeto.
- [ ] Projeto atrasado (fixture v2.47.2 contra publicada v2.54.2) imprime a linha de atraso com as duas versões e o comando.
- [ ] Duas chamadas no mesmo dia fazem 1 consulta de rede só; com a consulta desligada, nenhuma.
- [ ] Skill carregada com versão diferente da do projeto imprime o aviso de cópia.
- [ ] O auditor de skills não piora a nota de nenhuma skill.

### Constraints Identified
- bash 3.2 (Mac) e Git Bash; sem `date` do GNU.
- Só repete valores em formato fixo; consulta anônima e desligável; teto de 500 linhas por SKILL.md (sdd-release está em 493).
- Editar só `.agents/skills/`; cópias pelo sync.

### Out of Scope (Confirmed)
- Mudar o comportamento de qualquer skill além da abertura e do aviso de versão.
- Mudar o `assinatura-frase.sh` além de uma forma curta, ou o `versao-nova.sh`.
- Avisar projetos antigos sem upgrade.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6 (ASSUMIDO, sessão autônoma) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 4 |
| Validations Completed | 2 (ASSUMIDO) |
| Duration | ~40 min |

### Decidi sozinho

- [x] (frequência) Linha curta em toda chamada, avisos só com algo a fazer → a falta da linha denuncia o script pulado.
- [x] (rede) Cache do dia fora do projeto, falha por 1 hora → rede no máximo 1 vez por dia, 5 s por hora sem internet.
- [x] (projeto antigo) Não há caminho nas skills antigas; plano B pelo `versao-nova.sh` e limite registrado.
- [x] (texto) Uma linha no normal, uma por problema, máximo 3 → o aviso não se mistura e o normal não vira ruído.
- [x] (versões) 27 skills numa release → o teste vale para todas no primeiro dia.
- [x] (cópia velha) Comparar a skill carregada com a do projeto e apontar `sync` ou a sdd-checar-ambiente → reaproveita a F25.

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ASSINATURA_EM_TODA_SKILL.md`
