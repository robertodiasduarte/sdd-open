# BRAINSTORM: Roadmap que não perde detalhe — s1, o verbo anexo (F62)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Date** | 2026-12-13 |
| **Author** | brainstorm-agent (sessão com o Roberto; depois da abordagem, pipeline autônomo até a release a pedido dele) |
| **Status** | Ready for Define |
| **Frente** | F62, fatia 1 de 4 (s1: anexo; s2: decisão datada; s3: fatia planejada; s4: investigação com mais de um destino) |
| **Investigação** | `sdd/investigacoes/F62.md` (conferida no commit ba8f6dd; linhas de código reconferidas contra a `origin/main` 65ac540 em 2026-12-13: 15 de 15 conferem) |

---

## Initial Idea

**Raw Input:** "Frente F62: fazer a fila do SDD Open guardar fatia planejada, documento de apoio, investigação com mais
de um destino e decisão datada. [...] a primeira decisão é se a frente sai em fatias, com o verbo anexo primeiro."
(Prompt de início da ficha `sdd/frentes/F62.md`.)

**Context Gathered:**
- O gravador da fila (`sdd/bin/roadmap-gravar.sh`) tem 11 verbos; nenhum grava documento de apoio (I-01, conferido na
  linha 165). A sessão que fica no checkout principal só salva o que o gravador leva (I-35): o desenho de uma fatia
  ficou sem commit numa worktree alheia (I-23).
- O verbo `investigacao` é o molde (I-50): um arquivo `sdd/investigacoes/<ID>.md`, texto UTF-8, não vazio, até 100 KB
  (`TETO_INVESTIGACAO`, linha 100), no mesmo commit da fila, conteúdo nunca no quadro. `conta` e `tese` (F53) provam
  que documento extra com verbo próprio é padrão da casa (I-51).
- O gravador monta o commit direto no índice (`git update-index --cacheinfo`) e envia: **o pre-commit não roda**.
  Hoje nem a investigação passa por varredura de segredo.
- `sdd/bin/docs-varredura.sh --pasta DIR` já confere segredo (via gitleaks), e-mail de pessoa, certificado, CPF/CNPJ
  válido e compactado, sem imprimir o trecho; sai 0 VERDE, 1 VERMELHO, 2 NÃO CONFERIDO (sem gitleaks), 64 uso.
- A sdd-new-session entrega à sessão nova só o Prompt de início (`roadmap.sh ficha <ID> --prompt`, I-40).
- I-62 respondida nesta sessão: o gravador busca a fila da `origin/<padrão>`, mas roda o próprio código local e não
  confere a própria versão (nenhuma comparação de versão no arquivo). I-46 procede.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/roadmap-gravar.sh` (verbo `anexo`, varredura), `sdd/bin/roadmap.sh` (lista no `--prompt`), testes em `tests/`, a skill `sdd-roadmap` (quando usar o verbo) | o gravador é bash 3.2 + Python 3.9 stdlib |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | A frente sai em fatias? | 4 fatias, anexo primeiro: s1 anexo (D-1, D-9), s2 decisão por acréscimo (D-4), s3 fatia planejada (D-2, D-7, D-8), s4 investigação com mais de um destino (D-3); os itens menores (D-5) entram na fatia em que encostam | este documento e o DEFINE cobrem só a s1 |
| 2 | Quantos anexos uma frente guarda? | Vários, numa pasta da frente: `sdd/anexos/<ID>/<nome>.<ext>`; regravar o mesmo nome troca só aquele | o caso teve 3 documentos de apoio numa frente (I-23, I-25, I-31) |
| 3 | O que o gravador faz com a varredura? | Roda a `docs-varredura` só no arquivo; VERMELHO recusa (regra e linha, sem o trecho); NÃO CONFERIDO só envia com opção explícita, que o agente só passa depois do OK da pessoa; teto 100 KB; a investigação passa pela mesma conferência | fecha a brecha do gravador que contorna o pre-commit, nos dois verbos |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório (qualquer pessoa, no sdd-open, que é público). O quadro publicado continua só com objetivo, benefícios e principais funções: anexo não sai no quadro |
| Quem pode mudar? | Quem pode enviar à branch padrão, pelo gravador, com o OK da pessoa antes do `--push` |
| Quanto alguém pode pedir? | Sem chamada paga e sem login; 100 KB por anexo; número de anexos por frente sem teto (o histórico do git cresce a cada regravação) |

Confirmado pelo Roberto em 2026-12-13.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/features/PESQUISA_F33_ROADMAP.md` | 1 | pesquisa na web com 27 endereços de fonte, 14 KB |
| Input files | `sdd/features/ESCOPO_F33_ROADMAP.md` (Anexo A, Anexo B) | 1 | desenho da frente seguinte e insumo de fatia, 25 KB |
| Ground truth | `sdd/investigacoes/F51.md` … `F62.md` | 5 | 4 a 17 KB: o teto de 100 KB cabe com folga |
| Related code | `roadmap-gravar.sh` (verbo `investigacao`, linhas 38, 100, 344, 698) | 1 | molde do verbo novo |

**How samples will be used:** como fixtures dos testes do verbo (anexo que passa), e um arquivo com um segredo de teste
mascarado para a recusa. Nada do projeto privado entra (amostras públicas escolhidas pelo Roberto).

---

## Approaches Explored

### Approach A: lista tirada da pasta ⭐ Recommended

**Description:** a pasta `sdd/anexos/<ID>/` é a única fonte. O `roadmap.sh` lê a pasta na branch padrão e acrescenta
ao Prompt de início (`ficha <ID> --prompt`) uma linha com os anexos da frente; a sdd-new-session já entrega esse prompt.

**Pros:**
- nenhum texto repetido à mão (o oposto dos 5 lugares da I-21); anexo regravado aparece sozinho
- quadro publicado intacto (D-6); nenhuma skill precisa mudar para a sessão nova receber a lista

**Cons:**
- só o nome do anexo aparece; o nome precisa dizer o que é

**Why Recommended:** uma fonte só, e a entrega usa um caminho que já existe.

### Approach B: chave `anexos:` na linha da fila

**Pros:** a lista fica visível no `sdd/ROADMAP.md`. **Cons:** dois donos da mesma informação (pasta e chave), que
divergem quando um anexo é mexido por fora: a I-45 de novo.

### Approach C: seção acrescentada à ficha ou à investigação

**Pros:** sem verbo novo. **Cons:** regravar a ficha troca tudo (I-22), mistura apoio com ficha, esbarra no teto.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | Roberto, 2026-12-13 ("A. execute o pipeline autônomo até o release") |
| **Reasoning** | uma fonte só; a sessão nova recebe a lista pelo prompt que já existe |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | 4 fatias, anexo primeiro; a decisão datada sobe para a 2ª | as duas primeiras são pequenas, têm molde e fecham as perdas mais graves (I-23, I-26) | ordem da investigação; entrega única |
| 2 | Vários anexos por frente, em `sdd/anexos/<ID>/` | 3 documentos de apoio numa frente no caso | um por frente; lista fechada de tipos |
| 3 | Varredura no anexo e na investigação; VERMELHO recusa; NÃO CONFERIDO só com opção explícita e OK da pessoa | repositório público; o gravador não passa pelo pre-commit | recusar sem gitleaks; só o teto |
| 4 | Nome do anexo: `--nome`, ou o do arquivo sem a extensão; reduzido a minúsculas, dígitos e hífen. Extensão conservada se for de texto (`md`, `txt`, `csv`, `json`, `yaml`, `yml`); outra é recusada (ASSUMIDO pelo agente no pipeline autônomo) | um catálogo CSV não vira `.md`; o nome é seguro como caminho | gravar tudo como `.md` |
| 5 | Mesmo teto da investigação, 100 KB, e as mesmas regras de texto (UTF-8, não vazio, sem caractere de controle) (ASSUMIDO) | as amostras e as investigações cabem com folga | teto próprio |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Apagar anexo pelo gravador | o caso pede gravar, não apagar; regravar troca o conteúdo | Sim |
| Descrição do anexo na lista | o nome basta para a sessão nova achar; descrição pede outro lugar para guardar | Sim |
| `--anexo` no `incluir` (frente nova com anexo no mesmo commit) | o verbo sozinho já leva o anexo à padrão; 1 commit a mais | Sim |
| Vários anexos num envio só | 3 envios resolvem o caso | Sim |
| Anexo binário | D-10 | Não (fora da frente) |
| Anexo no quadro publicado | D-6: do quadro só saem 3 seções | Não |
| Conferência da versão do gravador (D-5, I-46) | encosta em todo verbo, não no anexo; vai para a s2, que também mexe no gravador | Sim (s2) |
| Aviso de validade da investigação (D-5, I-36) | vai para a s4 (investigação) | Sim (s4) |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Fatiamento | ✅ | "4 fatias, anexo primeiro" | No |
| Onde mora o anexo | ✅ | "vários, numa pasta da frente" | No |
| Varredura e teto | ✅ | "varre, recusa no vermelho e pede OK no não conferido" | No |
| Perfil de risco | ✅ | "sim" | No |
| Como a sessão nova acha o anexo | ✅ | "A" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O documento de apoio de uma frente (insumo, pesquisa com fontes, avaliação, desenho de fatia) não tem como chegar à
branch padrão pelo gravador, e some quando a sessão que o escreveu não pode fazer commit.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem investiga e decide no checkout principal (aluno ou mantenedor, com o agente) | o documento fica sem commit, na conversa ou numa worktree alheia |
| Quem abre a frente depois | não sabe que o documento existe nem onde está |

### Success Criteria (Draft)
- [ ] `roadmap-gravar.sh anexo <ID> --de <arquivo> [--nome <nome>]` grava `sdd/anexos/<ID>/<nome>.<ext>` na padrão num commit, de qualquer pasta, só com `--push`
- [ ] regravar o mesmo nome troca só aquele anexo; os outros ficam
- [ ] VERMELHO da varredura recusa (exit 2), sem imprimir o trecho; NÃO CONFERIDO recusa sem a opção explícita
- [ ] a investigação passa pela mesma varredura
- [ ] `roadmap.sh ficha <ID> --prompt` termina com a linha dos anexos da frente quando há algum
- [ ] as duas amostras públicas são gravadas num repositório de teste e aparecem no prompt

### Constraints Identified
- D-6: fila, ficha e investigação num commit só; ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK
  antes do envio; quadro só com 3 seções
- bash 3.2 + Python 3.9 stdlib; rede só no fetch e no push

### Out of Scope (Confirmed)
- as fatias s2, s3 e s4; tudo da tabela YAGNI acima

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 3 de descoberta + perfil de risco + amostras |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 8 |
| Validations Completed | 5 |
| Duration | ~30 min |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE.md`
