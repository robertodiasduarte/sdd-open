### BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md

# BRAINSTORM: Roadmap que não perde detalhe — s2, o verbo decisao (F62)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 |
| **Date** | 2026-12-13 |
| **Author** | brainstorm-agent (sessão com o Roberto, pipeline autônomo até a release a pedido dele) |
| **Status** | Ready for Define |
| **Frente** | F62, fatia 2 de 4 (s1: anexo, na v2.53.0; s2: decisão datada; s3: fatia planejada; s4: investigação com mais de um destino) |
| **Investigação** | `sdd/investigacoes/F62.md` (D-4; I-02, I-06, I-22, I-26, I-33, I-52); linhas de código reconferidas contra a `origin/main` 7351b18 em 2026-12-13 |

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
| 1 | Formato da linha? | Código dado pelo gravador (DEC-1, DEC-2…), data, estado e quem: `- DEC-3 · 2026-12-13 · decidida por Roberto · <texto> · substitui DEC-1`. Sem `--decidida`, grava `proposta`; `decidida` só com o nome de quem decidiu. Mudar de ideia é linha nova com `substitui`; a antiga fica (Roberto, 2026-12-13) | corrige o "decidida" antes da hora (I-26); nada se apaga |
| 2 | Onde mora? | Arquivo próprio da frente, `sdd/decisoes/<ID>.md`, só com essas linhas (Roberto, 2026-12-13) | regravar a ficha nunca apaga decisão; ficha e decisão não brigam entre sessões |
| 3 | Aparece no Prompt de início? | Sim: as que valem (sem as substituídas), por inteiro, cada uma marcada decidida ou proposta a confirmar (Roberto, 2026-12-13) | a sessão nova recebe as decisões sem abrir arquivo |
| 4 | O Brainstorm e o Define também gravam pelo verbo? | Não, fica de fora (preferência do Roberto, dada no pedido) | a fatia fica pequena |
| 5 | A conferência da versão do gravador (D-5, I-46), empurrada da s1 para cá, entra? | Não: vai para a s3, que também mexe no gravador (Roberto, 2026-12-13) | a fatia fica pequena |
| 7 | O código é D1, D2… ou outro? | `DEC-1`, `DEC-2`…: "D1" já é a classe de pergunta "não se desfaz" (D1 a D5 do `PERGUNTA_DECISAO.md`) e "D-4" já é proposta de investigação (Roberto, 2026-12-13, na revisão das decisões da sessão) | nenhum código do repositório com dois sentidos |
| 8 | Confirmar uma proposta exige redigitar o texto? | Não: `--confirma DEC-<n> --por <quem>` copia o texto da proposta, letra por letra, e grava a linha decidida, que a substitui (Roberto, 2026-12-13) | o texto confirmado é o proposto |
| 9 | As decisões desta sessão entram no arquivo novo? | Sim, depois da release: as 6 da F62, pelo verbo, mostradas ao Roberto antes de cada envio (Roberto, 2026-12-13) | 1º uso real do verbo |
| 6 | O G14 da governança (pedido de eliminação de dado pessoal num registro público), adiado na s1? | Fecha com um parágrafo no guia da fila: o caminho à mão (reescrever o histórico é decisão do dono do repositório); a varredura antes da entrada continua sendo a barreira (Roberto, 2026-12-13) | o tema vale para anexo, investigação e decisão |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório (qualquer pessoa, no sdd-open, que é público). As decisões nunca saem no quadro publicado |
| Quem pode mudar? | Quem pode enviar à branch padrão, pelo gravador, com o OK da pessoa antes do `--push` |
| Quanto alguém pode pedir? | Sem login e sem chamada paga; uma linha por envio; o texto passa pela varredura de segredo e de dado pessoal, como o anexo |

Confirmado pelo Roberto em 2026-12-13 ("o mesmo da s1").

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
| **User Confirmation** | Roberto, 2026-12-13 (arquivo próprio da frente; as que valem no Prompt de início) |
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


### DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md

# DEFINE: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2, o verbo decisao

> A decisão tomada numa sessão não tem data, autor nem estado: fica em texto livre na seção "Decisões" da ficha, que o
> verbo `ficha` troca inteira, e uma proposta do agente pode ser escrita como "decidida" antes de a pessoa decidir.
> Esta fatia dá ao gravador o verbo `decisao`: uma linha por decisão, só por acréscimo, num arquivo próprio da frente
> (`sdd/decisoes/<ID>.md`), com código (DEC-1, DEC-2…), data, estado e quem decidiu; e o Prompt de início que a
> sdd-new-session entrega passa a trazer as decisões que valem. Escopo fechado com o Roberto em 14/12/2026
> (brainstorm e revisão das decisões da sessão); o resto da frente F62 sai nas fatias 3 e 4.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 (frente F62, fatia 2) |
| **Código** | F62.1/s2 |
| **Date** | 2026-12-13 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; só decisão crítica vai a ele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A seção "Decisões" da ficha é texto livre, sem data, autor nem estado (I-06), e o verbo `ficha <ID> --de` troca o
arquivo inteiro (I-02). No caso de 13/12/2026, a ficha de uma frente foi regravada 3 vezes num dia (I-22), e um ensaio
já dizia "ordem decidida" antes de a pessoa decidir (I-26). As fichas deste repositório misturam o decidido e o
proposto no mesmo texto (F61, F62, F64, F65). Quem abre a frente depois não sabe o que já foi decidido, por quem, nem
o que ainda é proposta a confirmar.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem decide na sessão (aluno ou mantenedor, com o agente) | decide no checkout principal ou numa worktree | a decisão some ou é sobrescrita quando a ficha é regravada |
| Quem abre a frente depois | recebe o Prompt de início da ficha | não sabe o que foi decidido, por quem, nem o que é proposta |
| Quem mantém um repositório público | aceita o que o gravador envia | um dado pessoal no texto de uma decisão vai para o histórico, que não se apaga |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Verbo `decisao <ID>`: acrescenta uma linha a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só, de qualquer pasta, só com `--push`; sem ele, mostra a mudança |
| **MUST** | Código dado pelo gravador (DEC-1, DEC-2…); a linha antiga nunca muda |
| **MUST** | `proposta` é o padrão; `decidida` só com `--por <quem>` |
| **MUST** | `--substitui DEC-<n>` e `--confirma DEC-<n>` (o texto da proposta copiado, idêntico) |
| **MUST** | O Prompt de início (`roadmap.sh ficha <ID> --prompt`) termina com as decisões que valem: as decididas, depois as propostas a confirmar |
| **MUST** | Varredura de segredo e dado pessoal no texto e no `--por`, como no anexo; nada sai no quadro (D-6) |
| **SHOULD** | A skill `sdd-roadmap` diz quando usar o verbo, separa-o da chave `decisao:` da fila e pede o OK antes do `--push` |
| **SHOULD** | O guia da fila diz o caminho para um pedido de eliminação de dado pessoal (G14) e os limites do verbo |

---

## Regras da decisão datada (decididas no brainstorm de 14/12)

- **Onde.** `sdd/decisoes/<ID>.md` na branch padrão. O arquivo nasce na 1ª decisão com o cabeçalho
  `# Decisões da frente <ID>`, uma linha em branco, a linha de comentário
  `<!-- Gravado só pelo gravador (roadmap-gravar.sh decisao); só por acréscimo: nunca edite uma linha. -->` e uma linha
  em branco; depois, uma linha por decisão.
- **Linha.** `- DEC-<n> · AAAA-MM-DD · <estado> · <texto>` e, se substitui outra, ` · substitui DEC-<m>` no fim.
  `<estado>` é `decidida por <quem>`, `proposta por <quem>` ou `proposta`.
- **Código.** `<n>` = 1 + o maior `DEC-<n>` do arquivo na padrão (1 no arquivo novo).
- **Estado.** Sem `--decidida`, `proposta` (com `por <quem>` se veio `--por`). `--decidida` exige `--por`.
- **Quem.** `--por`: uma linha, não vazio, até 60 caracteres, sem ` · `.
- **Texto.** `--texto`: uma linha, não vazio, até 500 caracteres; pode ter ` · `; não pode terminar em
  `· substitui DEC-<n>` (o leitor confundiria com a substituição).
- **Data.** `--data AAAA-MM-DD`, padrão hoje; data futura é recusada.
- **Substituir.** `--substitui DEC-<m>`: `DEC-<m>` tem de existir e ainda valer (nenhuma outra linha a substitui).
- **Confirmar.** `--confirma DEC-<m> --por <quem>`: `DEC-<m>` tem de ser uma proposta que ainda vale; a linha nova é
  `decidida por <quem>`, com o texto de `DEC-<m>` copiado letra por letra, e ` · substitui DEC-<m>`. Não se junta a
  `--texto`, `--substitui` nem `--decidida`.
- **Vale.** Uma decisão vale enquanto nenhuma linha a substitui.
- **Frente.** A frente tem de estar na fila da padrão (aberta, encerrada ou descartada).
- **Varredura.** O texto e o `--por` passam pelo `docs-varredura` como o anexo (VERMELHO recusa sem o trecho; NÃO
  CONFERIDO só com `--aceito-nao-conferido`, e as regras próprias valem mesmo assim). A dispensa de CPF/CNPJ por
  comentário (`docs-varredura: aceito`) não vale aqui: texto com ela é recusado (G14).
- **Prompt.** `roadmap.sh ficha <ID> --prompt`, depois do prompt e da linha dos anexos: uma linha em branco,
  `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem (uma por linha, como estão no arquivo, sem o
  ` · substitui …`), e, se houver proposta que vale, `Propostas, a confirmar com a pessoa:` e as propostas. Sem
  arquivo, ou sem nenhuma que vale, a saída é a de hoje. Linha fora do molde no arquivo ⇒ uma linha
  `⚠️ sdd/decisoes/<ID>.md tem <k> linha(s) fora do molde: rode roadmap.sh decisoes <ID>` no fim.
- **Leitor.** `roadmap.sh decisoes <ID>` lista todas as linhas com o estado (`vale` ou `substituída por DEC-<m>`);
  `roadmap.sh decisoes --checar <arquivo>` confere o molde (0 ou 2 com a linha e o motivo). O gravador confere o
  arquivo novo por ele antes de enviar.

---

## Success Criteria

- [ ] As decisões da F62 desta sessão (uma proposta da investigação, a confirmação dela e uma substituição) gravadas num
      repositório de teste, num commit cada, e o Prompt de início com as decididas e as propostas certas
- [ ] 1 texto com um dado pessoal de teste recusado, e 0 ocorrência do valor na saída do gravador
- [ ] 0 regressões na suíte inteira (F33, F38, F40, F53, F59 e a s1 da F62 em especial)
- [ ] 0 diferença no `quadro --json` de uma fila com e sem decisões datadas

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a pessoa roda `roadmap-gravar.sh decisao <ID> --texto <t> --push` com uma frente da fila, the system **shall** acrescentar a linha `- DEC-<n> · <hoje> · proposta · <t>` a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só (`roadmap: decisao <ID> DEC-<n>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | test |
| AT-002 | Ubiquitous | The system **shall** dar a cada linha o código 1 + o maior `DEC-<n>` do arquivo, manter as linhas anteriores byte a byte, gravar `decidida por <quem>` com `--decidida --por`, `proposta por <quem>` com só `--por`, e a data do `--data` quando ela vem | test |
| AT-003 | Event-driven | **When** a pessoa passa `--substitui DEC-<m>` (que vale), the system **shall** terminar a linha nova em ` · substitui DEC-<m>`; e, **when** passa `--confirma DEC-<m> --por <quem>` (uma proposta que vale), **shall** gravar `decidida por <quem>` com o texto de `DEC-<m>` idêntico e ` · substitui DEC-<m>` | test |
| AT-004 | Unwanted | **If** a frente não está na fila, `--decidida` ou `--confirma` vêm sem `--por`, o alvo de `--substitui` ou `--confirma` não existe ou já não vale, `--confirma` aponta uma decidida ou vem com `--texto`, `--substitui` ou `--decidida`, o texto está vazio, passa de 500 caracteres ou termina em `· substitui DEC-<n>`, o `--por` passa de 60 caracteres ou tem ` · `, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | test |
| AT-005 | Unwanted | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no texto ou no `--por`, inclusive com a dispensa `docs-varredura: aceito` na mesma linha, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | test |
| AT-006 | Event-driven | **When** a frente tem decisões na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir, depois do prompt e da linha dos anexos, uma linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem e, sob `Propostas, a confirmar com a pessoa:`, as propostas que valem, sem as substituídas; e, sem arquivo, **shall** imprimir o mesmo de hoje | test |
| AT-007 | Event-driven | **When** a pessoa roda `roadmap.sh decisoes <ID>`, the system **shall** listar todas as linhas com `vale` ou `substituída por DEC-<m>`; e `decisoes --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, substitui de código que não existe, linha sem os campos) | test |
| AT-008 | Event-driven | **When** o 1º push é recusado porque outra sessão acrescentou uma decisão à mesma frente, the system **shall** refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou; **if** o alvo de `--substitui` ou `--confirma` deixou de valer nesse meio, **then** **shall** recusar com exit 2; e, se a padrão já tem a linha pedida, **shall** sair 0 dizendo que o envio tinha entrado | test |
| AT-009 | Ubiquitous | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` com e sem `sdd/decisoes/`, a mesma chave `decisao:` da fila nos verbos `encerrar` e `descartar`, e a mesma saída dos outros verbos | test |
| AT-010 | Ubiquitous | The system **shall** documentar o verbo no `-h` do gravador, na skill `sdd-roadmap` (quando usar; `proposta` por padrão e `decidida` só com a resposta da pessoa; o OK antes do `--push`; sem dado pessoal de terceiros; a diferença da chave `decisao:` da fila), no molde da ficha (seção "Decisões") e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho para um pedido de eliminação de dado pessoal (G14) e os 2 limites conhecidos | test |

N.A. considerados: **While** — nenhum estado contínuo (cada gravação busca a padrão e grava de uma vez); **Where** —
coberto no AT-005 (`--aceito-nao-conferido`).

---

## Clarifications

### Session 2026-12-13

- [x] (dados) Formato da linha → código DEC-<n> dado pelo gravador, data, estado e quem; `substitui` no fim (Roberto; o código DEC-, e não D<n>, na revisão das decisões da sessão)
- [x] (dados) Onde mora → arquivo próprio da frente, `sdd/decisoes/<ID>.md`, só por acréscimo (Roberto)
- [x] (UX) Prompt de início → as que valem, por inteiro; decididas primeiro, propostas depois "a confirmar com a pessoa" (Roberto; a ordem, decisão do agente)
- [x] (escopo) Brainstorm e Define gravando pelo verbo → fora (Roberto)
- [x] (escopo) Conferência da versão do gravador → s3 (Roberto)
- [x] (escopo) `--confirma DEC-<n>` → dentro (Roberto, na revisão das decisões da sessão)
- [x] (escopo) Gravar as decisões desta sessão da F62 pelo verbo depois da release, mostrando cada linha antes do envio (Roberto)
- [x] (governança) G14 → um parágrafo no guia da fila com o caminho do pedido de eliminação (Roberto)
- [x] (edge cases) Decisão de frente encerrada ou descartada → aceita, como o anexo (decisão do agente)
- [x] (edge cases) Duas sessões gravando decisão na mesma frente → a 2ª refaz a linha com o próximo código; acréscimo não apaga nada da outra (decisão do agente)
- [x] (terminologia) O verbo é `decisao` (nome da ficha da frente); a chave `decisao:` da fila continua sendo a de encerrar e descartar, e o guia separa as duas (decisão do agente)
- [x] (restrições) Teto do texto → 500 caracteres; do `--por` → 60 (decisão do agente: uma decisão é uma frase; o detalhe vai para um anexo)

### Session 2026-12-13 (governança)

- [x] (governança) revisor fresco: REVISADO · 0 lacunas · 18 N.A. · 1 já coberto (G16, pelo AT-005) · 1 na 2ª camada (G14) (`sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`)
- [x] (governança) G14 aplicado → AT-005: no verbo `decisao`, a dispensa de CPF/CNPJ por comentário (`docs-varredura: aceito — <motivo>`) não vale, porque o texto é uma linha só e a dispensa viajaria com o dado; e AT-010: o caminho do pedido de eliminação no guia (Roberto escolheu o parágrafo; a recusa da dispensa, decisão do agente pela recomendação do revisor)
- [x] (governança) G14, risco aceito: o `--por` grava o nome de quem decidiu, que a varredura não reconhece; a skill pede só o primeiro nome ou o papel. O `--confirma` copia o texto da proposta, que já passou pela varredura ao ser gravada (agente, com o pipeline delegado pelo Roberto)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros
- [x] (segurança) S10 já atendido pelo AT-005 (segredo e dado pessoal no texto recusados antes do envio, sem mostrar o trecho)
- [x] (segurança) S17 já atendido pelo AT-004 (texto e `--por` numa linha só, com teto; o ID da frente no molde; valor de opção com quebra de linha já é recusado pelo gravador)
- [x] (segurança) S04 e S12 fora: a stack é bash e Python de linha de comando, não Supabase nem web

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f62_decisao.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f62*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f62_decisao.py`. Os AT-001 a AT-005 e AT-008
rodam o gravador sobre um repositório temporário com remoto local, como os testes da s1; o AT-005 roda também com um
PATH sem o gitleaks; o AT-006, o AT-007 e o AT-009 rodam o `roadmap.sh` sobre a mesma fila com e sem decisões; o AT-010
confere o `-h`, a skill, o molde e as duas docs. O AT-009 é guardado também pelas suítes da F33, F38, F40, F53, F59 e
da s1 da F62, que o padrão `test_*.py` roda.

**Baseline vermelho:** antes do Build, `tests/test_f62_decisao.py` não existe e o `cmd` sai ≠ 0 no primeiro termo; com
o arquivo e sem o código, o verbo `decisao` sai 64 (verbo desconhecido).

---

## Out of Scope

- Brainstorm e Define gravando decisões pelo verbo; várias decisões num envio só; `--decisao` no `incluir`
- Apagar ou editar uma decisão; decisões no quadro publicado (D-6)
- Migrar o texto livre da seção "Decisões" das fichas (D-8, s3)
- A conferência da versão do gravador (D-5, I-46): s3
- A fatia planejada (s3) e a investigação com mais de um destino (s4)
- Mudar a `sdd-new-session` e a `sdd-release` (as decisões chegam pelo prompt que a `sdd-new-session` já entrega)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Compatibilidade | D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; do quadro só saem 3 seções | o verbo segue o caminho do `anexo` |
| Privacidade | O quadro e o publicador nunca leem `sdd/decisoes/` | AT-009 |
| Segurança | O gravador nunca imprime o trecho achado pela varredura | AT-005 |
| Technical | bash 3.2 + Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh`; saída UTF-8 (LM-014, LM-015); rede só no fetch e no push | sem dependência nova |
| Fonte | Edita-se em `.agents/skills/`, `sdd/bin/` e `sdd/templates/`; arquivo novo entra no MANIFEST.txt | Design lista o raio |
| Versão | `sdd-roadmap` 1.7.1 → 1.8.0 e a próxima versão livre do Open (v2.55.0 no Define; a v2.55.0 saiu antes por outra frente, e esta fatia publica a v2.56.0), conferida na hora; `check-versions.py` no gate | Design lista as versões |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh` (verbo `decisao`); `sdd/bin/roadmap.sh` (`decisoes`, `decisoes --checar`, as decisões no `ficha --prompt`); `sdd/templates/FICHA_FRENTE_TEMPLATE.md`; `.agents/skills/sdd-roadmap/SKILL.md`; `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`; `tests/test_f62_decisao.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | como na s1 |
| **Investigação** | sdd/investigacoes/F62.md · conferida em 2026-12-13 | linhas de código reconferidas contra a `origin/main` 7351b18 |
| **Governança** | GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md · 1 aplicada · 0 recusadas · 0 adiadas | 2026-12-13 |
| **Segurança** | 0 aplicados · 0 recusados · 0 adiados (S10 e S17 já atendidos: AT-005, AT-004) | 2026-12-13 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-13 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Uma decisão cabe em 500 caracteres | o teto recusa e o conserto diz para pôr o detalhe num anexo | [x] as linhas da seção "Decisões" das fichas F61 a F68 têm até ~400 caracteres |
| A-002 | Quem roda o gravador tem o gitleaks (a mesma dependência da s1) | sem ele, toda gravação pede `--aceito-nao-conferido` e o OK | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | I-06, I-22, I-26 e as fichas que misturam decidido e proposto |
| Users | 3 | quem decide, quem abre a frente, quem mantém o repositório público |
| Goals | 3 | 9 decisões do Roberto no brainstorm e na revisão |
| Success | 3 | amostras reais, contagens verificáveis |
| Scope | 2 | YAGNI e fatias seguintes listados; os limites conhecidos ficam escritos no guia |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o texto novo é o uso do gravador, as linhas no Prompt de início e as mensagens de
recusa, no padrão das mensagens do gravador (`🛑 roadmap-gravar: …` e `→ <conserto>`).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | define-agent | governança: G14 aplicado (AT-005, AT-010); segurança: S10 e S17 já atendidos |
| 1.0 | 2026-12-13 | define-agent | AT-001 a AT-010, fatia 2 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`


### DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md

# DESIGN: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2, o verbo decisao

> Como o gravador ganha o verbo `decisao` (uma linha por acréscimo em `sdd/decisoes/<ID>.md`) e o leitor ganha o
> comando `decisoes` e as decisões que valem no Prompt de início. Contrato:
> `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 (frente F62, fatia 2) |
| **Código** | F62.1/s2 |
| **Date** | 2026-12-13 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md` (v1.1) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa + agente (sdd-roadmap)
   │  decisao F62 --texto "…" [--decidida] [--por X] [--substitui DEC-n | --confirma DEC-n --por X] [--data d]
   ▼
roadmap-gravar.sh ──importa──► sdd/bin/decisoes.py  (ler, vale, nova_linha, juntar: o molde num lugar só)
   │  busca origin/main ─► lê sdd/ROADMAP.md (a frente existe?) e sdd/decisoes/F62.md (código, quem vale)
   │  varre a linha nova (docs-varredura; a dispensa "docs-varredura: aceito" é recusada antes)
   │  monta o commit só com sdd/decisoes/F62.md (arquivo antigo + 1 linha) ─► --push
   ▼
origin/main: sdd/decisoes/F62.md
   ▲
roadmap.sh ──importa──► sdd/bin/decisoes.py
   ├─ ficha F62 --prompt   prompt · anexos · "Decisões da frente …" (decididas, depois propostas que valem)
   ├─ decisoes F62         todas as linhas, com "vale" ou "substituída por DEC-m"
   └─ decisoes --checar <arquivo>   0 no molde · 2 com a linha e o motivo
quadro / quadro --json: nunca lê sdd/decisoes/ (D-6)
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/decisoes.py` | módulo puro (stdlib): o molde da linha, a leitura do arquivo, quem vale, a linha nova e o arquivo novo |
| `sdd/bin/roadmap-gravar.sh` | o verbo `decisao`: opções, regras, varredura, commit e reenvio |
| `sdd/bin/roadmap.sh` | `decisoes <ID>`, `decisoes --checar <arquivo>` e o bloco das decisões no `ficha --prompt` |
| `sdd-roadmap` (skill) | quando usar; proposta por padrão; o OK antes do envio |

---

## Key Decisions

### Decision 1: O verbo `decisao` segue o caminho do `anexo`, por acréscimo

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o `anexo` já grava um documento da frente num commit só, sem mexer na fila, de qualquer pasta.
**Choice:** `decisao <ID>` lê `sdd/decisoes/<ID>.md` da `origin/<padrão>` buscada, acrescenta 1 linha (ou cria o
arquivo com o cabeçalho) e monta o commit só com esse arquivo, mensagem `roadmap: decisao <ID> DEC-<n>`. A fila é lida
só para conferir que a frente existe.
**Rationale:** o mesmo caminho testado: ensaio sem `--push`, índice temporário, push sem força.
**Alternatives Rejected:** 1. escrever na ficha — rejeitada no brainstorm (o verbo `ficha` troca tudo). 2. chave na fila — várias linhas não cabem.
**Consequences:** a linha antiga nunca muda (o arquivo novo = o antigo byte a byte + a linha); ganha-se a garantia de
acréscimo que a ficha não tem.

### Decision 2: Um módulo só para o molde, `sdd/bin/decisoes.py`

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o gravador escreve a linha e o leitor a lê; dois parsers descolam (a I-45 em miniatura).
**Choice:** `decisoes.py`, importado pelos dois com `importlib` a partir da pasta do script (`SDD_ROADMAP_BIN`), como o
`docs-varredura.py`. Funções: `ler(texto) -> (linhas, erros)`, `vale(linhas) -> {código: substituta ou None}`,
`nova_linha(...)`, `juntar(texto_antigo, linha, id)`. Sem o módulo ao lado: o gravador recusa (64, com o conserto);
o `ficha --prompt` imprime `⚠️ não consegui ler as decisões da frente: falta sdd/bin/decisoes.py ao lado do
roadmap.sh` quando a frente tem o arquivo, nunca o omite em silêncio.
**Rationale:** um juiz só; o padrão já existe na casa.
**Alternatives Rejected:** 1. parser duplicado nos dois heredocs — dois donos. 2. o gravador chamar `roadmap.sh decisoes --checar` e reimplementar o resto — metade do parser em cada lado.
**Consequences:** 1 arquivo novo no MANIFEST (LM-037).

### Decision 3: O molde da linha

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o texto pode ter ` · ` (o repositório usa o sinal em todo lugar).
**Choice:** `^- DEC-(n) · (AAAA-MM-DD) · (decidida por Q|proposta por Q|proposta) · (resto)$`, `Q` sem `·`; do resto,
um ` · substitui DEC-(m)` no fim vira a substituição. O texto não pode terminar em `· substitui DEC-<n>` (recusado no
gravador). Outras linhas aceitas: o título `# …`, comentário `<!-- … -->` numa linha e linha em branco. O `--checar`
reprova: linha fora disso, código repetido, `substitui` de código inexistente ou não anterior, e duas linhas
substituindo o mesmo código.
**Rationale:** os 3 primeiros campos pela posição; o fim pela âncora; o `--por` sem `·` fecha a ambiguidade.
**Alternatives Rejected:** 1. proibir `·` no texto — atrito à toa. 2. JSON por linha — ilegível para quem abre o arquivo.
**Consequences:** um texto que termine de verdade em "substitui DEC-2" precisa ser reescrito.

### Decision 4: Varredura da linha, sem a dispensa

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** G14 aplicado: a dispensa `docs-varredura: aceito` na mesma linha deixaria um CPF válido passar para sempre.
**Choice:** o gravador recusa (2) texto ou `--por` que contenha `docs-varredura:` (sem diferenciar maiúsculas), antes
da varredura; depois passa a linha nova, sozinha, pelo `varrer()` existente (rótulo "a decisão"), com o mesmo
tratamento de NÃO CONFERIDO e `--aceito-nao-conferido`. No `--confirma`, a linha nova (com o texto copiado) também é
varrida.
**Rationale:** reusa a recusa testada da s1 e fecha a brecha que o revisor achou.
**Alternatives Rejected:** 1. aceitar a dispensa — o G14 aberto. 2. varrer o arquivo inteiro — as linhas antigas já foram varridas; uma dispensa antiga reprovaria toda gravação nova.
**Consequences:** um CPF de exemplo não entra em decisão; vai num anexo, com a dispensa.

### Decision 5: Reenvio por acréscimo

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** no `anexo`, mudança de outra sessão no mesmo arquivo para (20), porque regravar apagaria a dela.
Acrescentar não apaga.
**Choice:** na 2ª tentativa, com o arquivo mudado: se ele já tem uma linha igual à pedida (sem contar o código) e
o topo da padrão é o nosso commit ou o conteúdo veio de outra sessão, sai 0 (`ENVIADO: … já tem esta mudança`); senão
refaz a linha sobre o arquivo novo, com o próximo código, avisando `⚠️ o código mudou: DEC-3 → DEC-4 (outra sessão
gravou uma decisão)`; alvo de `--substitui` ou `--confirma` que deixou de valer ⇒ recusa 2.
**Rationale:** acréscimo é seguro de reaplicar; o código é o único que muda, como o código da frente no `incluir`.
**Alternatives Rejected:** 1. parar com 20 — obriga a pessoa a repetir algo que não conflita.
**Consequences:** o código citado no OK pode mudar; a saída diz.

### Decision 6: O que o leitor mostra

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a sessão nova recebe só o `ficha --prompt`.
**Choice:** depois do prompt e da linha dos anexos: linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as
decididas que valem (a linha como está, sem ` · substitui …`) e, se houver, `Propostas, a confirmar com a pessoa:` e as
propostas que valem. Nenhuma que vale ⇒ nada. Linha fora do molde ⇒ as boas saem e, no fim,
`⚠️ sdd/decisoes/<ID>.md tem <k> linha(s) fora do molde: rode roadmap.sh decisoes <ID>`. O exit continua o de hoje.
`decisoes <ID>`: cada linha com `  → vale` ou `  → substituída por DEC-m`; sem arquivo: 11 PULADO; com erro: as linhas
e 2. `decisoes --checar <arquivo>`: 0 ou 2.
**Rationale:** decididas primeiro dizem o que vale; propostas por último dizem o que perguntar.
**Alternatives Rejected:** 1. só a contagem — o Roberto escolheu por inteiro.
**Consequences:** o prompt cresce uma linha por decisão que vale.

### Decision 7: Skill, molde, docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Choice:** `sdd-roadmap` 1.7.1 → 1.8.0: o verbo, quando usar (uma escolha feita na conversa; proposta do agente =
`proposta`; `--decidida --por` só com a resposta da pessoa nesta conversa; `--confirma` quando ela aceita uma proposta),
a linha inteira mostrada no pedido de OK antes do `--push`, sem dado pessoal de terceiros, `--por` com o primeiro nome
ou o papel, a diferença da chave `decisao:` da fila. Molde da ficha: o comentário da seção "Decisões" aponta o verbo.
`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: o verbo, o comando `decisoes`, o pedido de eliminação (G14:
reescrever o histórico é decisão do dono do repositório; o caminho com `git filter-repo` e o aviso de que clones e
forks guardam cópia) e os 2 limites. Open v2.56.0 (a v2.55.0 saiu antes por outra frente; o registro da release em `sdd/releases/`, pela sdd-release). Antes do gate: `grep -rnF '1.7.1' tests` (LM-061).
**Rationale:** o OK da pessoa é a barreira contra o `--por` inventado (limite conhecido).
**Alternatives Rejected:** 1. mexer na `sdd-new-session` — o prompt já chega por ela.
**Consequences:** a sessão que decide sabe usar o verbo.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `sdd/bin/decisoes.py` | Create | o molde da linha, a leitura, quem vale, a linha e o arquivo novos | — |
| 2 | `sdd/bin/roadmap-gravar.sh` | Modify | verbo `decisao`, opções, recusas, varredura, reenvio, uso | 1 |
| 3 | `sdd/bin/roadmap.sh` | Modify | `decisoes`, `decisoes --checar`, o bloco no `ficha --prompt`, uso | 1 |
| 4 | `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | Modify | a seção "Decisões" aponta o verbo | 2 |
| 5 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.8.0: o verbo e quando usar | 2, 3 |
| 6 | `docs/fronts-queue.md` | Modify | o verbo, o comando, G14 e os limites | 2, 3 |
| 7 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 2, 3 |
| 8 | `tests/test_f62_decisao.py` | Create | AT-001 a AT-010 | 1, 2, 3, 4, 5, 6, 7 |
| 9 | `MANIFEST.txt` | Modify | as linhas de #1 e #8 | 1, 8 |

**Total Files:** 9

---

## Landmines aplicáveis

Varredura rodada em 2026-12-13 com os termos roadmap-gravar, roadmap.sh, fila, docs-varredura, MANIFEST,
check-versions, versão da skill, modo web, UTF-8 e ficha.

| LM | Veredito | Como |
|----|----------|------|
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #9 no mesmo commit de #1 e #8 |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | `grep -rnF '1.7.1' tests` e `manifest.json`, `evals/cases.json`, `web/MODO_WEB.md`, `references/MODO_INICIANTE.md`, `scripts/starter/trocas/` antes do gate |
| LM-012 (11 dígitos seguidos barram o publish-gate) | ✔ tratado | o CPF de teste nasce em tempo de execução, como na s1 |
| LM-022 (gerador que escreve a tag em cada arquivo) | N.A. | nenhum arquivo gerado nesta fatia |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando e o texto da skill que os chama).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 9 | o repositório não tem agentes especialistas; o Build faz direto |

---

## Code Patterns

### Pattern 1: o molde da linha (`decisoes.py`)

```python
LINHA = re.compile(r"^- DEC-([1-9][0-9]*) · ([0-9]{4}-[0-9]{2}-[0-9]{2}) · "
                   r"(decidida por [^·\n]+?|proposta por [^·\n]+?|proposta) · (.+)$")
SUBST = re.compile(r"^(.*) · substitui DEC-([1-9][0-9]*)$")
FIM_PROIBIDO = re.compile(r"·\s*substitui\s+DEC-[0-9]+\s*$", re.I)
```

### Pattern 2: importar o módulo ao lado

```python
def modulo_decisoes():
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "decisoes.py")
    if not os.path.isfile(caminho):
        return None
    spec = importlib.util.spec_from_file_location("sdd_decisoes", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
```

---

## Data Flow

1. A pessoa (com o agente) decide; o agente monta o comando e roda sem `--push`: o diff mostra a linha.
2. Com o OK, roda com `--push`: busca, confere, varre, acrescenta, envia.
3. A sessão que abre a frente roda `ficha <ID> --prompt` (sdd-new-session) e recebe as decisões que valem.

---

## Integration Points

| Ponto | Como |
|---|---|
| `docs-varredura.sh` | o `varrer()` da s1, sem mudança |
| `sdd-new-session` | entrega o `ficha --prompt`, sem mudança |
| quadro publicado | não lê `sdd/decisoes/` |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | gravador e leitor sobre um remoto temporário (base de `test_f62_anexo.Base`) | `unittest` | AT-001 a AT-009 |
| Texto | `-h`, skill, molde, docs | `unittest` | AT-010 |
| Regressão | suíte inteira | `unittest discover` | 0 regressões |

`tests/test_f62_decisao.py`, uma classe por AT:
- AT-001: 1ª decisão cria o arquivo com o cabeçalho; 1 commit, a mensagem, só o arquivo no topo, a fila igual, pasta
  `a` limpa; sem `--push`, 0 commit e a linha no diff.
- AT-002: DEC-1, DEC-2, DEC-3 em sequência; as linhas antigas iguais (prefixo do arquivo); `--decidida --por Roberto`;
  `--por agente` sem `--decidida`; `--data 2026-12-13`.
- AT-003: `--substitui DEC-1`; `--confirma DEC-2 --por Roberto` com o texto idêntico (texto com ` · `).
- AT-004: a lista de recusas do DEFINE, 0 commit.
- AT-005: e-mail de pessoa e CPF válido (montados) no texto e no `--por`: 2, sem o valor na saída; a dispensa na
  linha: 2; sem gitleaks (PATH restrito): 2; com `--aceito-nao-conferido`, o limpo grava e o CPF continua recusado.
- AT-006: prompt com anexos e decisões (decidida, proposta, substituída): a ordem e as linhas; sem arquivo, igual.
- AT-007: `decisoes F1` com `vale`/`substituída por`; `--checar` em arquivo bom (0) e ruins (2: código repetido,
  substitui inexistente, linha solta).
- AT-008: gancho `pre-receive` que recusa a 1ª tentativa e injeta uma decisão de outra sessão: o código sobe e a
  saída avisa; o alvo substituído no meio: 2.
- AT-009: `quadro --json` e `estado --json` iguais com e sem `sdd/decisoes/`; `encerrar` ainda grava `decisao:` na fila.
- AT-010: termos no `-h`, na skill, no molde e nas duas docs (`decisao <ID>`, `sdd/decisoes/`, `--confirma`,
  `proposta`, `filter-repo`).

**Sabotagens** (publicação e dado: a decisão vai para um repositório público):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `sdd/bin/roadmap-gravar.sh` | `        if _v is not None and "docs-varredura:" in _v.lower():` | `        if _v is not None and "docs-varredura:X" in _v.lower():` | a dispensa passa e o CPF entra |
| AT-002 | `sdd/bin/decisoes.py` | `    return antigo + linha + "\n"` | `    return linha + "\n"` | as linhas antigas somem |
| AT-004 | `sdd/bin/roadmap-gravar.sh` | `    if ("--decidida" in OPC or "--confirma" in OPC) and QUEM is None:` | `    if False:` | `--decidida` sem `--por` grava |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| opção que falta ou junta errada, data fora do molde | `uso` (64) | Não |
| frente fora da fila, alvo inválido, texto ou `--por` inválido, data futura | `recusa` (2) com o conserto | Não |
| varredura VERMELHO, dispensa na linha | `recusa` (2), sem o trecho | Não |
| `decisoes.py` ausente | gravador: 64; leitor: linha ⚠️ | Não |
| push recusado | busca e refaz uma vez com o próximo código | 1 vez |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — o verbo não usa segredo; o acesso ao remoto é o do git da pessoa.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco; a decisão é vista por quem lê o repositório e muda só
   por acréscimo, pelo gravador, com o OK.
3. **Credencial de cada agente ou integração:** N.A. — o agente roda o gravador com o git da pessoa; o `--push` pede o OK.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum aplicado; S10 e S17 já atendidos (AT-005: varredura sem o trecho e sem a
   dispensa; AT-004: uma linha, tetos, ID no molde).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

Uma linha 🛑 e uma → por recusa e `RESULTADO:`; as linhas 🔴 da varredura com o rótulo "a decisão"; ⚠️ quando o código
muda no reenvio ou o gitleaks não rodou.

---

## Advisor Ledger

Sem rodada no DESIGN: a revisão externa roda sobre o código final, antes da release (pedido do Roberto: revisão
externa conferida antes do push).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | build-agent | o projeto não tem CHANGELOG na raiz: a versão vai no registro da release; manifest de 9 arquivos |
| 1.0 | 2026-12-13 | design-agent | Decisions 1 a 7, manifest de 10 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`


### BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md

# BUILD REPORT: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2 da F62, o verbo decisao

> O verbo `decisao` do gravador da fila (F62, fatia 2): decisão datada por acréscimo em `sdd/decisoes/<ID>.md`, com
> código `DEC-<n>` dado pelo gravador, `proposta` por padrão e `decidida` só com quem decidiu; substituir e confirmar
> gravam uma linha nova; as que valem no fim do Prompt de início; `roadmap.sh decisoes`; nada no quadro; o caminho do
> pedido de eliminação de dado pessoal no guia da fila (G14); `sdd-roadmap` 1.8.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 |
| **Date** | 2026-12-13 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md](../features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md) |
| **DESIGN** | [DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md](../features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md) |
| **Status** | Complete |

revisão do DESIGN: sem rodada (o DESIGN registra: a revisão externa roda sobre o código final, antes da release).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 9/9 |
| **Files Created** | 2 (`sdd/bin/decisoes.py`, `tests/test_f62_decisao.py`), mais 7 alterados |
| **Lines of Code** | cerca de 760 inserções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-13) |
| **Tests Passing** | 26 testes da s2; vizinhas do gravador OK; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as linhas de `sdd/bin/decisoes.py` e `tests/test_f62_decisao.py` no mesmo commit dos arquivos |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '1.7.1' tests` sem resultado; a skill não tem `manifest.json`, `evals/cases.json`, CHANGELOG, modo web nem modo iniciante que citem a versão |
| `tests/test_f62_decisao.py` | LM-012 | ✔ tratado | o CPF de teste nasce pelo dígito verificador em tempo de execução, como na s1 |
| (nenhum arquivo gerado) | LM-022 | N.A. | nenhum gerador nesta fatia |

---

## Candidatos ao playbook

nenhum

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log` numa cópia da `origin/main`; AT-009 verde antes (não regressão) |
| 2 | `sdd/bin/decisoes.py`: molde, leitura, quem vale, linha e arquivo novos | (direct) | ✅ Complete | - | um lugar só para o gravador e o leitor |
| 3 | verbo `decisao` no gravador: opções, recusas, varredura, reenvio, uso | (direct) | ✅ Complete | - | `--confirma` copia o texto da proposta |
| 4 | `roadmap.sh decisoes`, `decisoes --checar` e o bloco no `ficha --prompt` | (direct) | ✅ Complete | - | decididas primeiro, propostas depois |
| 5 | molde da ficha aponta o verbo | (direct) | ✅ Complete | - | - |
| 6 | `sdd-roadmap` 1.8.0 | (direct) | ✅ Complete | - | quando usar; o OK antes do `--push`; sem dado pessoal de terceiros |
| 7 | `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | (direct) | ✅ Complete | - | o verbo, os 2 limites e o caminho do G14 |
| 8 | `tests/test_f62_decisao.py` e `MANIFEST.txt` | (direct) | ✅ Complete | - | AT-001 a AT-010 |
| 9 | revisão do código | (direct) | ✅ Complete | - | 5 rodadas: 5 achados aplicados nas rodadas 1 a 3, 2 do auditor rebatidos com prova; rodadas 4 e 5 sem achados do revisor |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 9 arquivos, acoplados (o gravador e o leitor importam o mesmo `decisoes.py`; a skill e as docs citam o uso) |
| Recomendação | default — um autor mantém o molde da linha igual no gravador, no leitor e nos testes |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-13 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | manifest do DESIGN | o projeto não tem `CHANGELOG.md` na raiz | revisar a spec | tirado do manifest; a versão vai no registro da release em `sdd/releases/` (DESIGN 1.1) |
| 2 | `sdd/bin/roadmap-gravar.sh` | os trechos das sabotagens do AT-002, AT-004 e AT-005 ajustados ao código real | revisar a spec | tabela de sabotagens do DESIGN atualizada |
| 3 | `sdd/bin/roadmap-gravar.sh` | o `--confirma` recusa uma proposta com a dispensa da varredura (revisão, rodada 1, R1) | desvio aprovado | coberto pelo AT-005 |
| 4 | `sdd/bin/roadmap-gravar.sh` | `--data ""` é data fora do molde, não hoje (revisão, rodada 1, R2) | desvio aprovado | coberto pelo AT-004 |
| 5 | `sdd/bin/decisoes.py` | o nome em "decidida por" e "proposta por" começa por caractere visível que não é "·" (revisão, rodadas 2 e 3) | desvio aprovado | coberto pelo AT-007 |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/decisoes.py` | 106 | (direct) | ✅ | o molde da linha, num lugar só |
| `tests/test_f62_decisao.py` | 351 | (direct) | ✅ | AT-001 a AT-010 |
| `sdd/reports/evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/` | - | (direct) | ✅ | antes, depois, sabotagens, gate e o vermelho da revisão |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - project.lint_cmd e project.typecheck_cmd vazios (o repositório do pacote não tem sdd/config.yaml)
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
s2: 26 testes OK. Vizinhas do gravador (F62 anexo, F38, F33 fatia 2): OK, 108 testes com a s2.
Suíte inteira: dentro do Verify Gate (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (7351b18). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-13 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** APROVADO na rodada 5, revisor e auditor completos, 0 achados (`sdd-fluxo.sh loop --teto 5`: PRONTO; `adversarial-review.sh --conferir`: CONFERE, diversidade vendor)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol) nas 5 rodadas; auditor `openrouter:deepseek/deepseek-v4-flash` nas 5 (chave carregada só no comando); desempate `claude` na rodada 1; nenhuma engine trocada; revisor2 dispensado nas 5 (sem superfície de risco)
**Teto:** o laço tem teto de 3 rodadas; a rodada 4 conferiu o conserto leve da 3 (`--teto 4`) e a 5, o teste do AT-009 refeito para não depender do verbo novo (`--teto 5`)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | R1: o `--confirma` copiaria uma proposta editada à mão com a dispensa da varredura | HIGH | APLICADA | `EXTERNAL_REVIEW_20261213-215444`; `test_a_proposta_editada_a_mao_com_a_dispensa_nao_e_confirmada`, vermelho antes |
| 1 | R2: `--data ""` virava a data de hoje | MED | APLICADA | `test_recusa_sem_commit`, vermelho antes |
| 1 | R3: o teste sem gitleaks era pulado junto com a classe | MED | APLICADA | `test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias` |
| 1 | N1 (auditor): `sem_codigo` "não visível" | HIGH | REBATIDA_EVIDENCIA | função Python no nível do módulo; o AT-008 passa |
| 2 | R1: "decidida por" ou "proposta por" com o nome em branco passava no `--checar` e sumia do prompt | MED | APLICADA | `EXTERNAL_REVIEW_20261213-220218`; `test_checar`, vermelho antes |
| 3 | R1: o nome podia começar pelo próprio "·" | LOW | APLICADA | `EXTERNAL_REVIEW_20261213-220614`; `test_checar`, vermelho antes |
| 4 | sem achados do revisor; N1 (auditor): "substitui DEC-n" no meio do texto | HIGH | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261213-220925`; o SUBST é ancorado no fim; `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R4-N1.log` |
| 5 | sem achados (revisor e auditor) | - | - | `EXTERNAL_REVIEW_20261213-230605` |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou S10 e S17 como já atendidos (AT-005, AT-004); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o 1º `AT-009.antes.log` saiu vermelho: a classe tinha um teste do verbo novo | refeito só com o teste do quadro, que é o "continua igual" | pequeno |
| 2 | o `REVISAO-R1-R2-R3.antes.log` saiu com erro de lista: o zsh não divide `$var` | refeito com `bash -c` numa cópia do código de antes dos consertos | pequeno |
| 3 | os documentos da fatia saíram com a data de UTC (2026-12-14) | trocada pela data local, 2026-12-13 | pequeno |
| 4 | o 1º Verify Gate, sobre o código de antes dos consertos, foi interrompido no meio da suíte (sinal de término, rc=143), sem teste vermelho; rodava ao mesmo tempo que a revisão | refeito sozinho, sobre o código final | médio |
| 5 | os `AT-nnn.antes.log` rodavam o comando sem o `-v` do log de depois, e o teste do `encerrar` (AT-009) usava o verbo novo para preparar a decisão, o que o fazia falhar na main; o `report-lint` recusou | os 10 refeitos numa cópia da `origin/main` com o teste final e o mesmo comando: 9 vermelhos (exit 1) e o AT-009 verde; o teste do `encerrar` passou a gravar a decisão direto no repositório de teste, como o do quadro | médio |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o `--confirma` recusa uma proposta com a dispensa da varredura | revisão, rodada 1, R1 | uma proposta editada à mão não vira decidida com a dispensa |
| `--data ""` recusado como data fora do molde | revisão, rodada 1, R2 | vale também em `encerrar` e `descartar` |
| o pulo por falta do gitleaks só nos testes que precisam dele | revisão, rodada 1, R3 | o caminho sem gitleaks roda sempre |
| o molde exige um nome visível depois de "por" | revisão, rodadas 2 e 3 | um arquivo editado à mão com o nome em branco dá erro no `--checar` e o aviso no prompt |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skill e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 3 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa roda `roadmap-gravar.sh decisao <ID> --texto <t> --push` com uma frente da fila, the system **shall** acrescentar a linha `- DEC-<n> · <hoje> · proposta · <t>` a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só (`roadmap: decisao <ID> DEC-<n>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-001.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-001.log` |
| AT-002 | The system **shall** dar a cada linha o código 1 + o maior `DEC-<n>` do arquivo, manter as linhas anteriores byte a byte, gravar `decidida por <quem>` com `--decidida --por`, `proposta por <quem>` com só `--por`, e a data do `--data` quando ela vem | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.sabotagem.log` |
| AT-003 | **When** a pessoa passa `--substitui DEC-<m>` (que vale), the system **shall** terminar a linha nova em ` · substitui DEC-<m>`; e, **when** passa `--confirma DEC-<m> --por <quem>` (uma proposta que vale), **shall** gravar `decidida por <quem>` com o texto de `DEC-<m>` idêntico e ` · substitui DEC-<m>` | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-003.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-003.log` |
| AT-004 | **If** a frente não está na fila, `--decidida` ou `--confirma` vêm sem `--por`, o alvo de `--substitui` ou `--confirma` não existe ou já não vale, `--confirma` aponta uma decidida ou vem com `--texto`, `--substitui` ou `--decidida`, o texto está vazio, passa de 500 caracteres ou termina em `· substitui DEC-<n>`, o `--por` passa de 60 caracteres ou tem ` · `, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.sabotagem.log` |
| AT-005 | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no texto ou no `--por`, inclusive com a dispensa `docs-varredura: aceito` na mesma linha, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.sabotagem.log` |
| AT-006 | **When** a frente tem decisões na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir, depois do prompt e da linha dos anexos, uma linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem e, sob `Propostas, a confirmar com a pessoa:`, as propostas que valem, sem as substituídas; e, sem arquivo, **shall** imprimir o mesmo de hoje | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-006.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-006.log` |
| AT-007 | **When** a pessoa roda `roadmap.sh decisoes <ID>`, the system **shall** listar todas as linhas com `vale` ou `substituída por DEC-<m>`; e `decisoes --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, substitui de código que não existe, linha sem os campos) | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-007.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-007.log` |
| AT-008 | **When** o 1º push é recusado porque outra sessão acrescentou uma decisão à mesma frente, the system **shall** refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou; **if** o alvo de `--substitui` ou `--confirma` deixou de valer nesse meio, **then** **shall** recusar com exit 2; e, se a padrão já tem a linha pedida, **shall** sair 0 dizendo que o envio tinha entrado | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-008.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-008.log` |
| AT-009 | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` com e sem `sdd/decisoes/`, a mesma chave `decisao:` da fila nos verbos `encerrar` e `descartar`, e a mesma saída dos outros verbos | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-009.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-009.log` |
| AT-010 | The system **shall** documentar o verbo no `-h` do gravador, na skill `sdd-roadmap` (quando usar; `proposta` por padrão e `decidida` só com a resposta da pessoa; o OK antes do `--push`; sem dado pessoal de terceiros; a diferença da chave `decisao:` da fila), no molde da ficha (seção "Decisões") e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho para um pedido de eliminação de dado pessoal (G14) e os 2 limites conhecidos | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-010.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 4123 testes, 11 pulados, sobre o código final `56b99c3`) · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| desempenho | N.A. (sem banco; o DEFINE marca N.A.) | - | ✅ |

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — o verbo `decisao` do gravador (F62, fatia 2)


