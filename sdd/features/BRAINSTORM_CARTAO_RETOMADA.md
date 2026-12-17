# BRAINSTORM: Cartão de retomada

> Sessão exploratória para esclarecer a intenção e a abordagem antes dos requisitos (frente F78).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA |
| **Date** | 2026-12-17 |
| **Author** | sdd-brainstorm 2.7.2 |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** cartão de retomada do SDD Open: onde estou na frente, na fatia e na tarefa, com objetivo e explicação em
palavras simples. Origem: `sdd/frentes/F78.md`, `sdd/investigacoes/F78.md`, `sdd/contas/F78.md`, `sdd/fatias/F78.md`.

**Context Gathered:**
- O objetivo da frente e "o que entrega" da fatia já existem na fila (`sdd/frentes/`, `sdd/fatias/`), que é opcional:
  sem `sdd/ROADMAP.md` na branch padrão, o `roadmap.sh` sai 11 e não mostra nada.
- `sdd/reports/progress/PROGRESS_{F}.md` já existe nos modos `ralph` e `sdd-drive`. O `sdd-drive.sh` o semeia do File
  Manifest, uma linha `- [ ] <arquivo>` por item, e lê `- [x]` como pronta. O modo padrão da `sdd-build` não o grava: o
  contador N/M vive só na conversa. Os 10 BUILD_REPORTs em que o modo foi achado por busca usavam o padrão.
- O PROGRESS tem dois formatos: as caixinhas do `sdd-drive` e a tabela de
  `.agents/skills/sdd-build/web/assets/PROGRESS_TEMPLATE.md`.
- "onde estou" já é gatilho da `sdd-roadmap` e mostra a fila inteira; "voltei" não é gatilho de nenhuma skill lida.
- Fatia anterior a `sdd/fatias/` só tem ledger: aparece sem nome nem entrega (ex.: s1 a s3 da F62).
- A pergunta pendente não fica gravada em nenhum arquivo lido.

**Fronteiras:**
- F65 (ajuda do método, sem começar) responde em que fase o aluno está e qual skill vem agora, leitura que o
  `roadmap.sh estado` já faz. O cartão mostra o que se faz dentro da fase. A F65 pode reusar a leitura.
- `sdd-handoff`: a ficha é para o agente retomar; o cartão é para a pessoa retomar.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/cartao.sh` (novo), `.agents/skills/sdd-roadmap/SKILL.md`, `.agents/skills/sdd-build/SKILL.md` | bash 3.2 + Python 3.9 stdlib, como os outros scripts do pacote |
| Relevant KB Domains | N/A (não verificado) | conferir no Define |
| IaC Patterns | N/A | só arquivos locais |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | De onde o cartão tira a tarefa em andamento durante o build? | lista de progresso em todo build | a `sdd-build` padrão passa a gravar e marcar o PROGRESS no formato do `sdd-drive`; sem a lista, "tarefa não registrada" |
| 2 | O que o aluno vê ao dizer "onde estou" ou "voltei"? | o cartão primeiro, a fila se pedir | muda a `sdd-roadmap`: dentro da pasta de uma frente sai o cartão; fora dela, "onde estou" mostra a fila, como hoje |
| 3 | O que o cartão mostra num projeto sem a fila? | um cartão menor, com o que existe | o objetivo vem do DEFINE; as linhas de frente e fatia somem, sem erro |
| 4 | Existe exemplo real de aluno que se perdeu? | não tenho | a queixa é relato do autor do método, sem amostra nem medição |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | quem já tem acesso à pasta do projeto; o cartão não publica nem envia nada |
| Quem pode mudar? | ninguém pelo cartão, que só lê; a lista de progresso é gravada pelo build |
| Quanto alguém pode pedir? | sem limite: leitura local e curta |

Cuidado para o Define: o texto da ficha, do DEFINE e do DESIGN é dado a mostrar, nunca instrução para o agente.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/frentes/`, `sdd/fatias/`, `sdd/features/DEFINE_*`, `DESIGN_*` | vários | o cabeçalho do manifest varia: File/Arquivo, Purpose/Propósito |
| Input files | `sdd/archive/AVISO_ASSINATURA_CODIGO_FONTE/PROGRESS_AVISO_ASSINATURA_CODIGO_FONTE.md` | 1 | caixinhas, todas marcadas |
| Output examples | abaixo | 1 | montado com textos reais da F62, supondo o build parado na tarefa 3 |
| Ground truth | N/A | 0 | nenhuma amostra de aluno |
| Related code | `sdd/bin/sdd-drive.sh` (`linhas_do_manifest`, `tarefas`), `sdd/bin/roadmap.sh` | 2 | leitura do manifest, do PROGRESS e da fila |

```text
Frente: Roadmap que não perde detalhe (F62)
  Para quê: fazer a fila guardar tudo o que uma sessão levanta e decide antes de a frente começar
Fatia: s3 (sem descrição registrada)
Fase: Build, tarefa 3 de 13
  Agora: sdd/bin/roadmap.sh: `fatias`, `fatias --checar`, estado da fatia…
Espera de você: não registrado no projeto; veja a última mensagem
Fila inteira: peça "mostra a fila"
```

**How samples will be used:** o exemplo orienta o formato; os documentos reais servem de base para as fixtures.

---

## Approaches Explored

### Approach A: script próprio, que consulta a fila ⭐ Recommended

**Description:** `cartao.sh` lê o DEFINE, o DESIGN e o PROGRESS, e pede ao `roadmap.sh` os dados de frente e fatia.

**Pros:** funciona sem a fila · saída sempre igual · testável.
**Cons:** um arquivo novo no pacote · depende da saída do `roadmap.sh`.
**Why Recommended:** atende o projeto sem fila sem duplicar a leitura dela.

### Approach B: comando novo dentro do `roadmap.sh`

**Pros:** reaproveita a leitura que existe, sem arquivo novo.
**Cons:** o script tem 1.916 linhas e para quando não há fila, o caso que precisa ser atendido.

### Approach C: sem script, o agente lê e escreve

**Pros:** só muda o texto das skills.
**Cons:** cada agente pode montar um cartão diferente ou errar a tarefa, e não há como testar.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-17 |
| **Reasoning** | escolhida pelo Roberto, conforme a recomendação |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | PROGRESS em todo build, no formato do `sdd-drive` | acerta a tarefa em sessão nova; o arquivo já existe no método | deduzir pelo git (arquivo mexido não é tarefa pronta); omitir a tarefa |
| 2 | "onde estou" e "voltei" mostram o cartão dentro da frente; a fila, se pedir | a fila inteira é demais para quem voltou | gatilho só com "voltei"; skill nova |
| 3 | Cartão menor sem a fila | quem se perde é atendido com ou sem fila | exigir a fila; adiar para a s2 |
| 4 | `cartao.sh` próprio | abordagem A | abordagens B e C |
| 5 | Dado que falta é dito, nunca deduzido | cartão errado é pior que incompleto | mostrar tarefa "provável" |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Detectar a pausa sozinho | depende de hook, que só alguns agentes têm; "voltei" resolve | Sim, se os alunos esquecerem de pedir |
| Cartão em toda resposta | ruído: a pessoa aprende a pular | Não |
| Guardar a pergunta pendente em arquivo | estado novo, que envelhece; o agente completa com a conversa aberta | Sim, se fizer falta |
| Medir o uso do cartão | exige registrar uso; a revisão semanal pergunta os números | Sim |
| Dizer qual skill usar e explicar o método | é da F65 | Não nesta frente |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Cortes (YAGNI) | ✅ | sim | No |
| Bloco 1: problema e fatia s1 | ✅ | sim | No |
| Bloco 2: fatia s2 e critérios de pronto | ✅ | sim | No |

---

## Suggested Requirements for /define

O Define desta rodada cobre a **s1**; a s2 fica registrada para o Define dela.

### Problem Statement (Draft)
O aluno que interrompe uma frente para atender cliente ou responder e-mail não lembra, na volta, o que é a frente, em que
fatia e tarefa estava nem o que vinha depois, e nenhum ponto do método mostra os três níveis juntos.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Aluno que trabalha com interrupções | relê a conversa e abre documentos para se achar |
| Mentor | aluno parado no meio de uma frente por ter perdido o fio |

### Escopo da s1
1. `cartao.sh`, só leitura: frente e para quê, fatia e o que entrega, fase, tarefa N de M, o que espera da pessoa e como
   ver a fila.
2. `sdd-roadmap`: "onde estou" e "voltei" dentro da pasta de uma frente mostram o cartão; fora dela, "onde estou" mostra
   a fila.
3. `sdd-build` padrão: grava o PROGRESS no começo das tarefas e marca cada uma ao terminar.

### Escopo da s2
1. Texto em palavras simples: no DEFINE, o que a feature faz; no manifest do DESIGN, o que cada tarefa faz e o "pronto
   quando".
2. Teto de caracteres conferido por script (proposta: 200 por texto; o número sai no Define da s2).
3. Documento antigo, sem o texto simples: o cartão usa o técnico e nada reprova.
4. Cartão na abertura de cada fase e de cada tarefa, no lugar da frase solta.

### Success Criteria (Draft, s1)
- [ ] O cartão nunca passa de 8 linhas, mesmo com textos longos.
- [ ] Em sessão nova, sem a conversa anterior, mostra a tarefa certa de um build parado no meio.
- [ ] Sem fila, sem PROGRESS e fora de uma frente: cada caso com teste próprio e saída sem erro cru.
- [ ] Rodar o cartão não altera nenhum arquivo do projeto e não usa a rede.

### Constraints Identified
- Nenhum template muda na s1; nenhum arquivo de estado de tipo novo.
- A linha "Agora" da s1 usa o Purpose técnico do manifest.
- bash 3.2 e Python 3.9 stdlib; Windows como nos outros scripts.

### Out of Scope (Confirmed)
- Os 5 itens da tabela "Features Removed".

### Perguntas para o Define
- O que o cartão faz com o PROGRESS em tabela (o molde web)? Ler os dois formatos ou tratar como "tarefa não registrada"?
- Como achar a feature da pasta quando a frente tem mais de uma, ou quando há vários DEFINEs abertos?
- O que mostrar nas fases sem tarefa (Brainstorm, Define, Design, Release)?
- Como cortar um texto longo para caber nas 8 linhas sem mudar o sentido?
- Como saber se ajudou? Proposta: mostrar o cartão a 2 ou 3 alunos depois da s1, antes de desenhar a s2.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 (3 de descoberta, perfil de risco, amostras) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 5 |
| Validations Completed | 3 |
| Duration | não medida |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_CARTAO_RETOMADA.md`
