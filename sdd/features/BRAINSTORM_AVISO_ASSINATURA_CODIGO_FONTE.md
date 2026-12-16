# BRAINSTORM: o aviso de assinatura no código-fonte do SDD Open (F74)

> Sessão autônoma (prompt do pipeline de 16/12/2026). As respostas vêm do prompt do Roberto ou da evidência medida; as
> do agente estão marcadas `ASSUMIDO`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | AVISO_ASSINATURA_CODIGO_FONTE |
| **Date** | 2026-12-16 |
| **Author** | brainstorm-agent (sessão autônoma) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** no próprio repositório do SDD Open, toda skill abre com o ⚠️ da assinatura, e o comando sugerido não
resolve. Ali o aviso não se aplica: é a origem do pacote, não um projeto que o instalou.

**Context Gathered:** `INVESTIGACAO_AVISO_ASSINATURA_CODIGO_FONTE.md` (I-01 a I-20).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/assinatura-frase.sh`, `bin/sdd-open.sh` (`verificar`), uma biblioteca em `sdd/bin/lib/` | a regra fica num lugar só, lida pelos dois |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Silêncio ou uma linha neutra? | ASSUMIDO: **linha neutra**. O silêncio é igual a um script quebrado; a linha diz por que não há 🔏 nem ⚠️. | texto novo, sem a palavra "conferida" |
| 2 | O que vale na dúvida? | Prompt: o ⚠️ aparece. | todo sinal faltando, ou git que falha, dá ⚠️ |
| 3 | Um fork é código-fonte? | ASSUMIDO: **sim**. Tem o histórico e os arquivos; a linha não diz que o conteúdo é o publicado. | o endereço do remoto não entra na regra |
| 4 | E o zip da Release, aberto como projeto? | ASSUMIDO: **⚠️**. É um pacote, e pacote tem assinatura para conferir. | `VERSION` expandido e sem histórico |
| 5 | E o projeto que copiou a pasta inteira? | ASSUMIDO: **⚠️**. O histórico é outro. | o histórico decide |
| 6 | E um clone em que alguém rodou o `init`? | ASSUMIDO: **⚠️**. O `init` cria `sdd/config.yaml`, e o `upgrade`, o registro: os dois dizem "isto é um projeto". | sinal de instalação vence os outros |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Só quem está na pasta; nada sai do computador. |
| Quem pode mudar? | Ninguém pela regra: ela só lê arquivos e o git local. |
| Quanto alguém pode pedir? | Nenhuma rede e nenhuma chamada paga; uma pergunta ao git por abertura (cerca de 16 ms). |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | clone, worktree, `git archive` e cópia desta branch | 4 | os casos dos testes |
| Related code | `tests/test_f55_assinatura_verificar.py`, `tests/test_f66_abertura.py` | 2 | o ⚠️ que não pode mudar |

---

## Approaches Explored

### Approach A: arquivos da origem + histórico do git ⭐ Recommended

**Description:** é código-fonte quando tudo vale junto: sem registro nem `sdd/config.yaml`; com `bin/sdd-open.sh`,
`scripts/publish-gate.sh`, `MANIFEST.txt` e o `VERSION` com `$Format`; na raiz de um repositório git; e com o 1º commit
do SDD Open como ancestral do `HEAD`.

**Pros:**
- o histórico não se imita copiando arquivos: o identificador do commit é uma impressão digital do conteúdo
- vale sem remoto, em fork e em worktree

**Cons:**
- o clone raso continua com o ⚠️
- se o histórico público for reescrito, o commit muda e o ⚠️ volta até a regra ser atualizada (um teste no CI acusa)

**Why Recommended:** é a única em que copiar a pasta inteira não cala o aviso.

---

### Approach B: só arquivos (`VERSION` com `$Format` e os que o `init` não copia)

**Pros:**
- não usa o git; vale no clone raso

**Cons:**
- copiar a pasta do clone, ou criar 4 arquivos, cala o aviso num projeto comum

---

### Approach C: o endereço do remoto

**Pros:**
- simples de explicar

**Cons:**
- falha em fork e em clone sem remoto, e um `git remote add` cala o aviso

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | escolha delegada ao agente pelo prompt do pipeline (seção 5), 2026-12-16 |
| **Reasoning** | comparados 3 conjuntos de sinais; só o A resiste à cópia da pasta |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Linha neutra `ℹ️` | diz o porquê e prova que o script rodou | silêncio |
| 2 | `verificar` muda de texto e continua saindo 20 | quem lê o código 0 como "conferido" não pode ser enganado | sair 0 |
| 3 | A regra numa biblioteca só | dois lugares divergiriam | copiar a regra |

**Limite aceito:** quem quer enganar o aviso de propósito já pode editar o script ou escrever `assinatura: conferida`
no registro (limite aceito na F55). A prova continua sendo o `verificar` rodado do pacote publicado.

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| `init` e `upgrade` recusarem rodar no código-fonte | muda o contrato de 2 comandos; o aviso que levava a eles some | Yes |
| `doctor` reconhecer o código-fonte | é diagnóstico pedido, não aviso de toda skill | Yes |
| Reconhecer clone raso | exigiria rede ou um sinal mais fraco | Yes |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Regra de reconhecimento | ➖ | delegada pelo prompt (seção 5) | No |
| Linha neutra | ➖ | delegada pelo prompt (seção 2) | No |

---

## Suggested Requirements for /define

Os 4 itens da seção 2 do prompt, os casos das perguntas 3 a 6 como testes e o ⚠️ de hoje como não regressão.

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_AVISO_ASSINATURA_CODIGO_FONTE.md`
