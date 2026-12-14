# BRAINSTORM: Roadmap que não perde detalhe — s2, o verbo decisao (F62)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 |
| **Date** | 2026-12-14 |
| **Author** | brainstorm-agent (sessão com o Roberto, pipeline autônomo até a release a pedido dele) |
| **Status** | Ready for Define |
| **Frente** | F62, fatia 2 de 4 (s1: anexo, na v2.53.0; s2: decisão datada; s3: fatia planejada; s4: investigação com mais de um destino) |
| **Investigação** | `sdd/investigacoes/F62.md` (D-4; I-02, I-06, I-22, I-26, I-33, I-52); linhas de código reconferidas contra a `origin/main` 7351b18 em 2026-12-14 |

---

## Initial Idea

**Raw Input:** "Frente F62 (a fila que não perde detalhe), fatia 2: o verbo `decisao` (decisão datada, D-4 da
investigação)." Perguntas que o Roberto antecipou: o formato da linha (data, quem decidiu, estado decidida ou proposta,
qual decisão ela substitui), onde mora (na ficha ou num arquivo próprio da frente), se aparece no Prompt de início como
os anexos, e se o Brainstorm e o Define também gravam pelo verbo (preferência dele: deixar de fora).

**Context Gathered:**
- A seção "Decisões" da ficha é texto livre, sem data, autor nem estado (I-06, `sdd/templates/FICHA_FRENTE_TEMPLATE.md:29`),
  e o verbo `ficha <ID> --de` troca o arquivo inteiro (I-02). No caso, a ficha de uma frente foi regravada 3 vezes num
  dia (I-22) e um ensaio já dizia "ordem decidida" antes de a pessoa decidir (I-26).
- As fichas de hoje misturam o decidido e o proposto no mesmo texto: F61 ("Proposta da investigação … Ordem decidida
  pelo Roberto em 13/12"), F64 e F65 ("decisão do Roberto" e "estimativa do agente, aceita"), F62 ("Propostas … ainda
  a confirmar"; "O esforço elefante foi escolha do agente").
- A fila já tem a chave `decisao:` (sdd/ROADMAP.md), que guarda a decisão de **encerrar** ou **descartar** a frente
  (verbos `encerrar` e `descartar`; uma por frente). O verbo novo grava outra coisa: as decisões do caminho. O guia e a
  skill precisam separar as duas.
- Molde: "a ficha cresce por acréscimo" do handoff na sdd-release (I-52), e o verbo `anexo` da s1 (arquivo próprio da
  frente, varredura antes do envio, a lista entregue pelo `ficha <ID> --prompt`).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/roadmap-gravar.sh` (verbo `decisao`), `sdd/bin/roadmap.sh` (leitor e `--prompt`), testes em `tests/`, a skill `sdd-roadmap`, `docs/fronts-queue.md` | bash 3.2 + Python 3.9 stdlib |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Formato da linha? | Código dado pelo gravador (DEC-1, DEC-2…), data, estado e quem: `- DEC-3 · 2026-12-14 · decidida por Roberto · <texto> · substitui DEC-1`. Sem `--decidida`, grava `proposta`; `decidida` só com o nome de quem decidiu. Mudar de ideia é linha nova com `substitui`; a antiga fica (Roberto, 2026-12-14) | corrige o "decidida" antes da hora (I-26); nada se apaga |
| 2 | Onde mora? | Arquivo próprio da frente, `sdd/decisoes/<ID>.md`, só com essas linhas (Roberto, 2026-12-14) | regravar a ficha nunca apaga decisão; ficha e decisão não brigam entre sessões |
| 3 | Aparece no Prompt de início? | Sim: as que valem (sem as substituídas), por inteiro, cada uma marcada decidida ou proposta a confirmar (Roberto, 2026-12-14) | a sessão nova recebe as decisões sem abrir arquivo |
| 4 | O Brainstorm e o Define também gravam pelo verbo? | Não, fica de fora (preferência do Roberto, dada no pedido) | a fatia fica pequena |
| 5 | A conferência da versão do gravador (D-5, I-46), empurrada da s1 para cá, entra? | Não: vai para a s3, que também mexe no gravador (Roberto, 2026-12-14) | a fatia fica pequena |
| 7 | O código é D1, D2… ou outro? | `DEC-1`, `DEC-2`…: "D1" já é a classe de pergunta "não se desfaz" (D1 a D5 do `PERGUNTA_DECISAO.md`) e "D-4" já é proposta de investigação (Roberto, 2026-12-14, na revisão das decisões da sessão) | nenhum código do repositório com dois sentidos |
| 8 | Confirmar uma proposta exige redigitar o texto? | Não: `--confirma DEC-<n> --por <quem>` copia o texto da proposta, letra por letra, e grava a linha decidida, que a substitui (Roberto, 2026-12-14) | o texto confirmado é o proposto |
| 9 | As decisões desta sessão entram no arquivo novo? | Sim, depois da release: as 6 da F62, pelo verbo, mostradas ao Roberto antes de cada envio (Roberto, 2026-12-14) | 1º uso real do verbo |
| 6 | O G14 da governança (pedido de eliminação de dado pessoal num registro público), adiado na s1? | Fecha com um parágrafo no guia da fila: o caminho à mão (reescrever o histórico é decisão do dono do repositório); a varredura antes da entrada continua sendo a barreira (Roberto, 2026-12-14) | o tema vale para anexo, investigação e decisão |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório (qualquer pessoa, no sdd-open, que é público). As decisões nunca saem no quadro publicado |
| Quem pode mudar? | Quem pode enviar à branch padrão, pelo gravador, com o OK da pessoa antes do `--push` |
| Quanto alguém pode pedir? | Sem login e sem chamada paga; uma linha por envio; o texto passa pela varredura de segredo e de dado pessoal, como o anexo |

Confirmado pelo Roberto em 2026-12-14 ("o mesmo da s1").

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/frentes/F61.md`, `F62.md`, `F64.md`, `F65.md` §Decisões | 4 | o decidido e o proposto misturados em texto livre: são o "antes" do verbo |
| Ground truth | `sdd/investigacoes/F62.md` §7 (D-1 a D-10) | 1 | as propostas da investigação: viram linhas `proposta` num teste |
| Related code | `roadmap-gravar.sh` (verbo `anexo`, `varrer`, laço de envio), `roadmap.sh` (`ficha --prompt`, linha dos anexos) | 2 | molde do verbo novo |

**How samples will be used:** as decisões da F62 (as propostas da investigação e as escolhas do Roberto nesta sessão)
viram as fixtures dos testes. ASSUMIDO pelo agente: amostras públicas deste repositório, como na s1.

---

## Approaches Explored

### Approach A: arquivo próprio da frente, só por acréscimo ⭐ Recommended

**Description:** `sdd/decisoes/<ID>.md`, uma linha por decisão, gravada pelo verbo `decisao`. O arquivo só cresce: a
linha antiga nunca muda; "substituída" é calculada na leitura (uma linha nova que diz `substitui DEC-1`). O `roadmap.sh`
lê o arquivo na branch padrão e acrescenta ao `ficha <ID> --prompt` as decisões que valem.

**Pros:**
- regravar a ficha nunca apaga uma decisão (I-22); duas sessões, uma na ficha e outra na decisão, não brigam
- o mesmo padrão do anexo e da investigação; a entrega à sessão nova usa o caminho que já existe

**Cons:**
- o texto livre antigo da seção "Decisões" da ficha continua lá: 2 lugares para ler até a migração (fora desta fatia)

**Why Recommended:** acréscimo de verdade, sem proteção extra na ficha.

### Approach B: linhas datadas na seção "Decisões" da ficha

**Pros:** um lugar só. **Cons:** o verbo `ficha` troca o arquivo inteiro; seria preciso fazê-lo recusar uma ficha nova
que apague linhas datadas, e ainda haveria briga entre sessões na mesma ficha.

### Approach C: chave na linha da fila

**Pros:** visível no `sdd/ROADMAP.md`. **Cons:** a fila tem uma linha por chave e já usa `decisao:` para encerrar e
descartar; várias decisões não cabem, e a fila ficaria cheia de texto que não é de ordenar.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | Roberto, 2026-12-14 (arquivo próprio da frente; as que valem no Prompt de início) |
| **Reasoning** | acréscimo de verdade; a sessão nova recebe as decisões pelo prompt que já existe |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Linha `- DEC-<n> · AAAA-MM-DD · <estado> · <texto>[ · substitui DEC-<m>]`; estado `decidida por <quem>` ou `proposta` (com `por <quem>` opcional) | código para citar e substituir, sem colidir com D1 a D5 nem com D-<n>; estado explícito | sem código; `D<n>` |
| 2 | `proposta` é o padrão; `decidida` exige `--por <quem>` | o agente não escreve "decidida" sem o nome de quem decidiu (I-26) | `decidida` como padrão |
| 3 | `sdd/decisoes/<ID>.md`, só por acréscimo | regravar a ficha não apaga decisão | seção da ficha; chave da fila |
| 4 | No `ficha <ID> --prompt`, as que valem, por inteiro, depois da linha dos anexos | a sessão nova recebe sem abrir arquivo | só a contagem; nada |
| 5 | `substitui` só aponta uma decisão que existe e ainda vale (ASSUMIDO pelo agente) | evita cadeia quebrada e substituir o que já saiu | aceitar qualquer código |
| 6 | Texto numa linha, até 500 caracteres, sem caractere de controle; pode conter ` · ` (o leitor separa os 3 primeiros campos pela posição e o `substitui` pelo fim da linha); só não pode terminar em `· substitui DEC-<n>`; passa pela varredura, como o anexo (ASSUMIDO) | o repositório usa ` · ` em todo texto; repositório público | proibir ` · `; texto de várias linhas |
| 7 | `--data AAAA-MM-DD` opcional (padrão: hoje), para registrar uma decisão de outro dia; data futura é recusada (ASSUMIDO) | as decisões de 13/12 da F62 são de ontem | só a data de hoje |
| 8 | Só frente que está na fila (ASSUMIDO) | mesma regra dos outros verbos | decisão solta |
| 9 | `--confirma DEC-<n> --por <quem>`: o texto vem da proposta; vale só para uma proposta que ainda vale; não se junta a `--texto` nem a `--substitui` | o texto confirmado não muda no caminho | redigitar com `--substitui` |
| 10 | No prompt, as decididas primeiro e as propostas depois, sob "a confirmar com a pessoa" (ASSUMIDO) | a sessão nova sabe o que perguntar | ordem de gravação |
| 11 | O molde da ficha aponta o verbo na seção "Decisões"; a sdd-roadmap proíbe dado pessoal de terceiros no texto e pede em `--por` só o primeiro nome ou o papel (ASSUMIDO) | reduz os 2 lugares; repositório público | nada no molde |
| 12 | O verbo se chama `decisao`, como na ficha da frente; o guia e a skill separam-no da chave `decisao:` da fila (encerrar e descartar) (ASSUMIDO) | o nome é do Roberto e já está publicado na ficha | renomear o verbo |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Brainstorm e Define gravam decisões pelo verbo | preferência do Roberto: a fatia fica pequena | Sim |
| Conferência da versão do gravador (D-5, I-46) | vai para a s3, que também mexe no gravador (Roberto) | Sim (s3) |
| Migrar o texto livre da seção "Decisões" das fichas | o texto fica onde está; migrar é a D-8 da s3 | Sim (s3) |
| Apagar ou editar uma decisão | acréscimo é o ponto; trocar de ideia é `substitui` | Não |
| Decisões no quadro publicado | D-6: do quadro só saem 3 seções | Não |
| Várias decisões num envio só | uma por envio resolve o caso; cada uma pede o OK | Sim |
| `--decisao` no `incluir` (frente nova com decisão no mesmo commit) | o verbo sozinho já leva; 1 commit a mais | Sim |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Formato da linha e estados | ✅ | "número, data, estado, quem" | No |
| Onde mora | ✅ | "arquivo próprio da frente" | No |
| Entrega à sessão nova | ✅ | "as que valem, por inteiro" | No |
| Perfil de risco | ✅ | "o mesmo da s1" | No |
| Escopo (versão do gravador, G14) | ✅ | "fica para a s3"; "escrever o caminho no guia" | No |
| Revisão das decisões da sessão (pedida pelo Roberto) | ✅ | "DEC-1, DEC-2…"; "incluir o --confirma"; "gravar as 6 depois da release, mostrando antes" | Yes: código, `--confirma`, ` · ` no texto, ordem no prompt |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A decisão tomada numa sessão não tem data, autor nem estado: fica em texto livre na ficha, que é trocada inteira a cada
gravação, e uma proposta do agente pode ser escrita como "decidida" antes de a pessoa decidir.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem decide na sessão (aluno ou mantenedor, com o agente) | a decisão some ou é sobrescrita quando a ficha é regravada |
| Quem abre a frente depois | não sabe o que já foi decidido, por quem, nem o que ainda é proposta |

### Success Criteria (Draft)
- [ ] `roadmap-gravar.sh decisao <ID> (--texto <t> [--decidida] [--por <quem>] [--substitui DEC-<n>] | --confirma DEC-<n> --por <quem>) [--data <d>]` acrescenta uma linha a `sdd/decisoes/<ID>.md` na padrão, num commit, só com `--push`
- [ ] o gravador numera (DEC-1, DEC-2…); a linha antiga nunca muda
- [ ] `--confirma` grava a linha decidida com o texto idêntico ao da proposta
- [ ] sem `--decidida`, a linha diz `proposta`; `--decidida` sem `--por` é recusado
- [ ] `--substitui` de uma decisão que não existe ou já foi substituída é recusado
- [ ] `roadmap.sh ficha <ID> --prompt` termina com as decisões que valem: as decididas, depois as propostas a confirmar
- [ ] texto com segredo ou dado pessoal é recusado, sem mostrar o trecho
- [ ] o guia da fila diz o caminho para um pedido de eliminação (G14)

### Constraints Identified
- D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; quadro só com 3 seções
- bash 3.2 + Python 3.9 stdlib; rede só no fetch e no push

### Limites conhecidos (ficam escritos no guia)
- o gravador não tem como saber quem decidiu: `--por` é o que o agente digita. A fatia garante que `decidida` nunca sai por padrão e que a linha inteira aparece no pedido de OK antes do envio; a barreira é o OK da pessoa
- um clone desatualizado, com o `roadmap.sh` antigo, mostra o Prompt de início sem as decisões, em silêncio: conserta-se com a conferência de versão, na s3

### Out of Scope (Confirmed)
- as fatias s3 e s4; tudo da tabela YAGNI acima

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 9 (4 de descoberta + 2 de escopo + 3 da revisão das decisões) + perfil de risco + amostras (ASSUMIDO) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 7 |
| Validations Completed | 6 |
| Duration | ~25 min |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`
