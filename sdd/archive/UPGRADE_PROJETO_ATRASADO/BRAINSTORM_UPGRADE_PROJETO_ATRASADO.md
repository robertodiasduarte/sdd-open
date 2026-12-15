# BRAINSTORM: Projeto atrasado chega à versão atual (F73)

> Sessão autônoma (pipeline do anexo `sdd/anexos/F73/prompt-pipeline.md`): as respostas vêm da evidência medida e
> estão marcadas `ASSUMIDO`; nenhuma é resposta inventada do Roberto.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | UPGRADE_PROJETO_ATRASADO |
| **Date** | 2026-12-14 |
| **Author** | brainstorm-agent (sessão autônoma) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** ficha `sdd/frentes/F73.md` — um projeto instalado numa versão antiga (a partir da v2.47) chega à
versão atual com um upgrade só, sem perder o que a pessoa editou, e as decisões escritas no texto das fichas passam
para o registro datado (`sdd/decisoes/<ID>.md`). DEC-1: o código fica no sdd-open; a RDD só recebe o pacote.

**Context Gathered (observado, 14/12/2026):**
- O `upgrade` (F22, `bin/sdd-open.sh`) já classifica cada instalável pelo estado **final** do pacote contra o
  registro `sdd/open-instalado.txt`: não há passos por versão.
- Ensaio feito nesta sessão num projeto descartável: `init` da tag v2.47.2, uma edição em `sdd/playbook.md`, e o
  `upgrade` desta branch. Resultado: `▶ upgrade v2.47.2 → v2.55.1-31-g6d73351d`, 269 iguais, 26 novos, 54 trocados,
  1 editado preservado, `RESULTADO: ATUALIZADO`, registro na versão nova, nenhum commit, ~5 s. Antes do upgrade,
  `roadmap-gravar.sh decisao` dizia `verbo desconhecido: decisao` (baseline vermelho); depois, responde ao uso.
- `git diff v2.47.2 HEAD -- MANIFEST.txt`: só acréscimos (110 linhas), nenhum arquivo saiu, nenhum commit de migração
  de formato desde a v2.47.2.
- A "última publicada" é a tag na ponta da branch `publicada` (hoje v2.55.1), lida por `sdd/bin/versao-nova.sh`
  (consulta anônima, teto de 5 s, desligável por `SDD_OPEN_CHECK_UPDATES=0` ou `open.check_updates: false`).
- O `upgrade` e o `init` não perguntam se o próprio pacote está atrasado: um clone parado na v2.47 instala ou
  "atualiza" para a v2.47.
- O teste `PacoteReal.test_upgrade_de_v2_12_1` (`tests/test_f22_upgrade.py`) já monta um pacote real a partir de uma
  tag com `git archive` e roda o upgrade; o CI faz checkout com `fetch-depth: 0` (as tags estão lá).
- `roadmap.sh decisoes <ID>` lê o registro; `roadmap.sh decisoes --checar <arquivo>` confere o molde. Nada lista as
  decisões que ficaram no texto de `## Decisões` das fichas.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `bin/sdd-open.sh` (upgrade, init), `sdd/bin/roadmap.sh`, `.agents/skills/sdd-roadmap/SKILL.md`, `docs/` + `docs/pt-BR/`, `tests/` | tudo no pacote, nada na RDD (DEC-1) |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | O salto da v2.47 é de uma vez só ou versão por versão? | ASSUMIDO: **de uma vez só**. O ensaio v2.47.2 → atual passou num upgrade, e não há migração que dependa de ordem (MANIFEST só ganhou arquivos). | nenhuma mudança no motor do upgrade; o trabalho é provar o salto e guardá-lo num teste |
| 2 | A passagem das decisões das fichas é passo do upgrade ou receita da `sdd-roadmap`? | ASSUMIDO: **receita da `sdd-roadmap`** (modo novo), com um leitor só de leitura que lista o texto de `## Decisões` das fichas. O upgrade não commita e cada decisão precisa de OK. | o upgrade continua sem commit; o gravador continua o único que escreve na fila |
| 3 | Por qual canal o aviso chega a quem não roda skill de abertura? | ASSUMIDO: **a página "Atualize seu SDD Open" em `docs/` e `docs/pt-BR/` + um texto curto pronto para colar**; o envio fica com o Roberto, fora da frente. | nada é enviado pela frente; só documentação |
| 4 | O que acontece quando o upgrade (ou o init) roda de um clone atrasado? | ASSUMIDO: **avisa e para antes de escrever** (código 64), com os comandos para atualizar o clone; sem rede ou com a checagem desligada, segue como hoje. | fecha a lacuna "clone atrasado instala o gravador antigo" sem rede obrigatória |
| 5 | Como saber, a cada versão, que o salto continua funcionando? | ASSUMIDO: **teste no CI com projeto montado da tag v2.47.2** (`git archive`, nunca a RDD), que roda o upgrade da árvore atual e confere `decisao` e `decisoes --checar`. | o CI de todo push prova o salto da versão nova |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Só a pessoa no próprio projeto. A checagem de versão é um `git ls-remote` anônimo do repositório público: nada do projeto sai. O ensaio da RDD grava só contagens e nomes de arquivo do pacote. |
| Quem pode mudar? | O `upgrade` escreve só no projeto local, nunca commita; a fila e o registro de decisões só mudam pelo gravador, com `--push` depois do OK. |
| Quanto alguém pode pedir? | Uma consulta de rede por upgrade/init, com teto de 5 s; nenhuma chamada paga, nenhum envio de arquivo, nenhum login. |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | tag `v2.47.2` do sdd-open (via `git archive`) | 1 pacote | a versão da RDD, sem tocar na RDD |
| Output examples | ensaio desta sessão (scratchpad) | 1 | plano e RESULTADO do upgrade v2.47.2 → atual |
| Ground truth | `MANIFEST.txt` da árvore atual | 1 | o que deve ficar igual ao pacote |
| Related code | `tests/test_f22_upgrade.py` (`PacoteReal`), `tests/test_f62_decisao.py` | 2 | moldes de pacote por tag e de remoto temporário |

**How samples will be used:**

- fixture do teste de CI (projeto da tag v2.47.2);
- ensaio da RDD (cópia descartável) para medir o caso mais difícil, só com contagens.

---

## Approaches Explored

### Approach A: provar e travar o salto que já existe, e fechar as 3 lacunas ao redor ⭐ Recommended

**Description:** o motor do upgrade fica como está. Entram: (1) checagem de clone atrasado no `upgrade` e no `init`;
(2) teste de CI a partir da tag v2.47.2; (3) leitor `roadmap.sh decisoes --na-ficha` + modo novo na `sdd-roadmap`;
(4) página "Atualize seu SDD Open" nos dois idiomas, com o texto pronto.

**Pros:**
- nenhuma regra nova sobre arquivo editado (a F22 já resolve), risco baixo
- o teste no CI pega a regressão em toda versão nova

**Cons:**
- a checagem de clone atrasado depende de rede; sem rede o caso continua possível (vira aviso ℹ️)

**Why Recommended:** o ensaio mostra que o salto funciona; o que falta é prova contínua, a lacuna do clone velho e o
caminho das decisões antigas.

---

### Approach B: upgrade versão por versão (aplica cada tag intermediária em sequência)

**Pros:**
- serviria se houvesse migração dependente de ordem

**Cons:**
- precisa de todas as tags no clone ou de N downloads da Release; N vezes o plano e a assinatura
- não há migração de ordem desde a v2.47.2: complexidade sem ganho

---

### Approach C: o upgrade migra as decisões das fichas sozinho

**Pros:**
- um comando só

**Cons:**
- o upgrade teria de commitar (D2) e gravar decisões sem o OK da pessoa; viola a regra do registro

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | ASSUMIDO 2026-12-14 (régua `[auto · de rotina]` do prompt do pipeline: não muda o que o aluno vê no arquivo editado nem a regra do upgrade) |
| **Reasoning** | evidência do ensaio + as 3 recomendações de partida da ficha confirmadas |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | salto de uma vez só, pelo estado final do pacote | ensaio v2.47.2 → atual passou; sem migração de ordem | versão por versão (B) |
| 2 | passagem das decisões = receita da `sdd-roadmap` + leitor `decisoes --na-ficha` | o upgrade não commita; cada decisão precisa de OK | passo do upgrade (C) |
| 3 | aviso = página em `docs/` + texto pronto; envio fora da frente | a frente não fala com alunos (D1) | e-mail/grupo pela frente |
| 4 | clone atrasado: `upgrade` e `init` param com 64 quando `versao-nova.sh` sai 10; seguem sem rede ou com a checagem desligada | instalar a versão velha é o defeito; rede não pode virar requisito | só avisar e seguir |
| 5 | teste de CI fixo na tag v2.47.2 | é a versão da RDD e a mais velha citada na ficha | copiar a RDD (proibido) |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| upgrade versão por versão | sem migração dependente de ordem | Yes, se uma migração aparecer |
| flag nova para aceitar pacote velho | `SDD_OPEN_CHECK_UPDATES=0` já desliga a checagem | Yes |
| gravar as decisões das fichas em lote | cada decisão precisa de OK, uma por vez | No |
| apagar o texto das fichas depois de gravar | a ficha é histórico; a regra é nunca apagar | No |
| enviar o aviso aos alunos | D1, fora da frente | — |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Salto e evidência do ensaio | ✅ | ASSUMIDO (sessão autônoma) | No |
| Lacunas: clone atrasado, CI, decisões, aviso | ✅ | ASSUMIDO (sessão autônoma) | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
Um projeto parado numa versão antiga do SDD Open (v2.47.x) fica com skills novas falando de verbos que os scripts
dele não têm, decisões sem data no texto das fichas e nenhum aviso, e um clone atrasado do pacote reinstala a versão
velha.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| aluno com projeto instalado há semanas | não sabe que está atrasado; o `decisao` diz "verbo desconhecido" |
| Roberto (a RDD) | o projeto mais alterado precisa chegar à versão atual sem perder edições |

### Success Criteria (Draft)
- [ ] projeto da tag v2.47.2 chega à versão atual com um `upgrade`, edição preservada ao lado, nada commitado
- [ ] depois do salto, `decisao` responde ao uso e `decisoes --checar` sai 0
- [ ] o CI roda esse salto em todo push
- [ ] `roadmap.sh decisoes --na-ficha` lista as decisões do texto das fichas; a `sdd-roadmap` propõe uma por vez
- [ ] página "Atualize seu SDD Open" nos dois idiomas, com o texto pronto para avisar os alunos
- [ ] `upgrade`/`init` de um pacote atrasado avisam e param antes de escrever

### Constraints Identified
- bash 3.2, Python 3.9 stdlib; nenhuma rede obrigatória
- o upgrade nunca commita e nunca toca arquivo editado
- nada da RDD no repositório (só contagens no ensaio)

### Out of Scope (Confirmed)
- enviar o aviso aos alunos; o upgrade real da RDD (outra sessão, depois da publicação); upgrade versão por versão

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 (ASSUMIDO) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 5 |
| Validations Completed | 2 (ASSUMIDO) |
| Duration | ~30 min |

## Decidi sozinho

- Q1 salto de uma vez só — ensaio v2.47.2 → atual passou, sem migração de ordem.
- Q2 receita da `sdd-roadmap` com leitor `decisoes --na-ficha` — o upgrade não commita; decisão pede OK.
- Q3 canal = página + texto pronto — envio é D1, fora da frente.
- Clone atrasado para também o `init` — o diagnóstico da ficha cita o init com clone velho; mesma checagem, mesmo texto.
- Fixture do CI na tag v2.47.2 — é a versão da RDD e o piso da ficha.

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_UPGRADE_PROJETO_ATRASADO.md`
