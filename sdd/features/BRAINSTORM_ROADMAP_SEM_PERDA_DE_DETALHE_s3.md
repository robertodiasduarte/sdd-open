# BRAINSTORM: Roadmap que não perde detalhe — s3, a fatia planejada na fila (F62)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s3 |
| **Date** | 2026-12-14 |
| **Author** | brainstorm-agent (sessão com o Roberto, pipeline autônomo até a release a pedido dele) |
| **Status** | Ready for Define |
| **Frente** | F62, fatia 3 de 4 (s1: anexo, na v2.53.0; s2: decisão datada, na v2.56.0; s3: fatia planejada; s4: investigação com mais de um destino) |
| **Investigação** | `sdd/investigacoes/F62.md` (D-2, D-5, D-7, D-8; I-04, I-05, I-11, I-21, I-27, I-30, I-34, I-42, I-45, I-46, I-53, I-54, I-60, I-62); linhas de código reconferidas contra a `origin/main` db55e79 em 2026-12-14 |

---

## Initial Idea

**Raw Input:** "Frente F62 (a fila que não perde detalhe), fatia 3: a fatia planejada na fila (D-2 da investigação),
com as perguntas abertas D-7 e D-8 e a conferência da versão do gravador (D-5, I-46), que o Roberto mandou da s2 para
cá (DEC-5)."

**Context Gathered:**
- Para a fila, a fatia só existe depois de publicada: o `roadmap.sh estado` deriva "fatias: s1 v2.53.0 (parcial)" dos
  ledgers em `sdd/releases/` (I-05). Antes disso, ela é texto corrido na linha `proxima`, na ficha e no handoff, e a
  ordem fica em 5 lugares escritos à mão (I-21, I-45).
- Medido nesta sessão: a fila de hoje tem 11 frentes vivas com `proxima:`; nas 11, a linha é o próximo passo ("/sdd-define
  …", "esperar o selo …"), não uma lista de fatias. Fatias planejadas em texto só existem na ficha da F62 (s3 e s4) e na
  da F23 (o Grupo A) (fecha a I-60 deste repositório).
- Medido nesta sessão: uma chave nova dentro de uma frente do `sdd/ROADMAP.md` faz o leitor de hoje recusar a fila
  inteira (`roadmap.sh estado` sai 2, "chave desconhecida … atualize o pacote"). Uma pasta com o leitor antigo deixaria
  de mostrar a fila até ser atualizada.
- O quadro publicado (`estado --json`) já leva `fatias` (as publicadas, com `slice`, `rotulo`, `estado` e `codigo`) e
  `proxima`. A plataforma que mostra o quadro mora noutro repositório.
- O gravador não confere a própria versão (I-62, lido agora: nenhuma comparação com `origin/<padrão>:sdd/bin/`). No caso
  de origem, um clone 116 commits atrás gravou com regras velhas, sem aviso (I-27, I-46).
- Moldes da casa: o arquivo próprio da frente com módulo Python ao lado (`sdd/decisoes/<ID>.md` e `sdd/bin/decisoes.py`,
  s2); o código dado pelo gravador (F<n> na F59, DEC-<n> na s2); o código de fatia `F<n>.<k>/s<m>` (F59 s2, I-11, I-53);
  `depois de` entre frentes (I-54); "o estado não se escreve, o roadmap.sh o deriva" (cabeçalho da fila).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/roadmap-gravar.sh` (verbo `fatia`, conferência de versão), `sdd/bin/roadmap.sh` (leitor, `estado`, `fatias`, `ficha --prompt`), um módulo `sdd/bin/fatias.py` ao lado, testes em `tests/`, as skills `sdd-roadmap` e `sdd-release`, `docs/fronts-queue.md` | bash 3.2 + Python 3.9 stdlib |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Onde mora a lista de fatias planejadas (D-7, parte 1)? | Arquivo próprio da frente, `sdd/fatias/<ID>.md` (Roberto, 2026-12-14) | a fila não muda e nenhum leitor antigo deixa de lê-la |
| 2 | A fatia planejada aparece no quadro publicado (D-7, parte 2)? | Não, nesta fatia: o quadro continua só com as publicadas; mostrar as planejadas pede mudar a plataforma (Roberto, 2026-12-14) | o contrato do JSON não muda |
| 3 | Como uma fatia planejada muda? | Um comando por mudança, com 3 operações: incluir (o código s<m> dado pelo gravador), editar (nome, o que entrega, de quem depende e a posição) e descartar com motivo; a linha nunca some (Roberto, 2026-12-14, com o ajuste de 4 para 3 operações proposto na reavaliação) | duas sessões não apagam a mudança uma da outra (I-22) |
| 4 | Como migrar as fichas que já guardam fatias em texto (D-8)? | Sem migração automática: a F62 grava as 4 fatias dela pelo verbo depois da release, mostrando as linhas antes; o guia da fila diz como passar outra frente à mão (Roberto, 2026-12-14) | só 2 frentes têm fatias em texto (F62 e F23) |
| 5 | O gravador mais velho que o da branch padrão (D-5, I-46)? | Recusa e diz como atualizar; diferente mas não mais velho (uma frente que mexe nele) só avisa e grava; sem o gravador na padrão, não confere (Roberto, 2026-12-14) | as regras antigas nunca gravam; nenhuma recusa falsa |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório (qualquer pessoa, no sdd-open, que é público). As fatias planejadas não saem no quadro publicado nesta fatia |
| Quem pode mudar? | Quem pode enviar à branch padrão, pelo gravador, com o OK da pessoa antes do `--push` |
| Quanto alguém pode pedir? | Sem login e sem chamada paga; uma mudança por envio; nome e "o que entrega" passam pela varredura de segredo e de dado pessoal, como o anexo e a decisão |

ASSUMIDO pelo agente, pelo análogo da DEC-4 (o mesmo perfil da s1 e da s2), listado no recibo "Decidi sozinho" da
sessão; o Roberto não o corrigiu.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/frentes/F62.md` (Principais funções e Prompt), `sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md` (Feito, Falta) | 2 | as 4 fatias da F62 em texto: s1 e s2 publicadas, s3 em construção, s4 planejada |
| Ground truth | `sdd/releases/ROADMAP_SEM_PERDA_DE_DETALHE/` (s1, s2), `sdd/releases/F41_CUSTO_DA_FRENTE/` (s1 a s4) | 2 | as publicadas que o leitor já deriva; a lista nova tem de concordar com elas |
| Related code | `sdd/bin/decisoes.py` e o verbo `decisao` (s2), `codigo_da_fatia` e `fatia_aberta` no `roadmap.sh` | 3 | molde do módulo, do código dado pelo gravador e do estado derivado |

**How samples will be used:** as fatias da F62 viram as fixtures dos testes (as publicadas vindas de ledgers semeados no
repositório de teste). ASSUMIDO pelo agente: amostras públicas deste repositório, como na s1 e na s2.

---

## Approaches Explored

### Approach A: arquivo próprio da frente, estado derivado, 3 operações ⭐ Recommended

**Description:** `sdd/fatias/<ID>.md`, uma linha por fatia, na ordem planejada, gravada só pelo verbo `fatia`. A linha
guarda o que uma pessoa decide (código, nome, o que entrega, de quem depende, e "descartada" com data e motivo); o estado
planejada, em construção ou publicada é derivado na leitura, dos documentos e dos ledgers, como o resto da fila. Um
módulo `fatias.py`, ao lado dos dois scripts, é o dono do molde.

**Pros:**
- a fila e o JSON do quadro não mudam: nenhum leitor antigo quebra (medido)
- o estado nunca descola do disco: a fatia publicada é a do ledger, sem ninguém escrever "publicada"
- código dado pelo gravador e uma mudança por envio: duas sessões não se apagam

**Cons:**
- um arquivo a mais por frente; quem abre a fila crua não vê as fatias (o `roadmap.sh estado` mostra)
- o verbo fica maior que o da s2 (3 operações), com mais testes e mais rodadas de revisão

**Why Recommended:** a única que não quebra leitor antigo, e repete moldes que a casa já conferiu.

### Approach B: sublista dentro da frente, no sdd/ROADMAP.md

**Pros:** um arquivo só. **Cons:** toda pasta com o leitor antigo para de mostrar a fila no dia da publicação (medido);
a fila, que guarda só a ordem, passaria a carregar o texto de cada fatia.

### Approach C: a lista inteira de uma vez, como a ficha (`fatias <ID> --de <arquivo>`)

**Pros:** o verbo mais simples. **Cons:** uma regravação apaga a mudança de outra sessão, o mesmo problema que deu
origem à frente (I-22); o número da fatia escolhido à mão colide entre sessões (a lição da F59).

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | Roberto, 2026-12-14 ("sim", às 5 recomendações, com o ajuste para 3 operações) |
| **Reasoning** | não quebra leitor antigo; estado derivado; acréscimo protegido por código do gravador |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | `sdd/fatias/<ID>.md`, uma linha por fatia, a ordem do arquivo é a ordem planejada | a fila não muda | sublista na fila |
| 2 | A linha guarda o código `F<n>.<k>/s<m>` (F59), o nome, o que entrega e, se houver, `depois de s<j>`; "descartada <data>: <motivo>" quando descartada (ASSUMIDO pelo agente: o molde exato fica para o Define) | o código da F59 já é citado em ledger e DEFINE | código novo |
| 3 | O estado não se escreve: publicada (há ledger `s<m>` da feature), em construção (há documento de fase da fatia, `X_s<m>`; a s1 é o documento sem sufixo), planejada (nenhum dos dois); só "descartada" é escrita (ASSUMIDO) | regra da fila: o estado vem do disco | escrever o estado |
| 4 | Verbo `fatia` com 3 operações: incluir (o gravador dá o próximo s<m> da feature, olhando o arquivo e os ledgers), editar (nome, o que entrega, depois de, posição) e descartar com motivo; nada se apaga (Roberto) | duas sessões não se apagam | lista inteira; 4 operações |
| 5 | A fatia é da última feature da linha `features:` da frente (ASSUMIDO) | quase toda frente tem uma feature; a F59 deu o k | escolher a feature por opção |
| 6 | As publicadas que não estão no arquivo continuam aparecendo (vindas do ledger), antes das planejadas (ASSUMIDO) | a s1 e a s2 da F62 nasceram antes do arquivo | exigir migração |
| 7 | Leem a lista: `roadmap.sh estado` (a linha "fatias:"), `roadmap.sh fatias <ID>` (novo, por inteiro), `ficha <ID> --prompt` (depois das decisões) e a próxima ação do estado sem `proxima:` (a primeira planejada) (ASSUMIDO) | a sessão nova recebe a ordem sem abrir arquivo | só um comando novo |
| 8 | A sdd-release, no handoff, cita a lista (`roadmap.sh fatias <ID>`) em vez de reescrever a ordem; a sdd-roadmap ensina o verbo e a migração à mão (ASSUMIDO, D-2) | a ordem passa a ter um dono só (I-45) | manter os 2 donos |
| 9 | O quadro publicado não muda (Roberto) | a plataforma teria de mudar | campo novo no JSON |
| 10 | Conferência de versão: antes de gravar, o gravador compara o próprio arquivo e os que ele roda (o `roadmap.sh`, os módulos ao lado) com os da `origin/<padrão>`; idêntico a uma versão antiga da padrão ⇒ recusa com o comando de atualizar; diferente e fora do histórico ⇒ aviso e segue; ausente na padrão ⇒ nada (Roberto) | só recusa o que é comprovadamente velho | só avisar; opção "gravar assim mesmo" |
| 11 | Sem migração automática; a F62 grava as 4 fatias dela depois da release, mostrando antes (Roberto) | só 2 frentes têm fatias em texto | migrador de texto livre |
| 12 | Nome e "o que entrega" numa linha, com teto (o valor fica para o Define), sem caractere de controle, pela varredura, sem a dispensa "docs-varredura:" (ASSUMIDO, como a decisão) | repositório público | texto livre de várias linhas |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Fatia planejada no quadro publicado | a plataforma teria de mudar (Roberto) | Sim |
| Migrador que lê as fichas | 2 frentes; texto livre é frágil (Roberto) | Sim |
| Opção "gravar assim mesmo" com o gravador velho | o agente a usaria por hábito, e o caso da I-27 voltaria | Não |
| Operação "mover" separada | a posição vira opção do editar (ajuste da reavaliação) | Não |
| Dependência entre repositórios e "em paralelo a" (D-5) | o caso pede só fatia depois de fatia | Sim |
| Aviso de validade da investigação na fila (D-5, I-36) | não encosta na fatia | Sim (s4) |
| Oferecer a publicação do quadro depois de gravar (D-5, I-12) | não encosta na fatia | Sim |
| Escolher a feature da fatia por opção | quase toda frente tem uma feature | Sim |
| Apagar uma fatia | descartar com motivo cobre; nada se perde | Não |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| As 5 decisões com recomendação, o perfil de risco e o recibo "Decidi sozinho" | ✅ | "avalie as decisões. recomende." | Yes: a reavaliação juntou "mover" ao editar (3 operações) e detalhou quando a conferência de versão recusa |
| A reavaliação (as 5, o tamanho da fatia, o risco da recusa falsa) | ✅ | "sim" | No |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A fatia planejada não existe na fila: até ser publicada, é texto repetido à mão em vários lugares, que descolam entre
si; e um gravador desatualizado grava com regras velhas, sem aviso.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem planeja a frente na sessão (aluno ou mantenedor, com o agente) | a ordem das fatias fica em texto, em 5 lugares, e um deles envelhece |
| Quem abre a frente depois | não sabe quais fatias vêm, em que ordem e o que cada uma entrega |
| Quem grava a fila de uma pasta atrasada | grava com regras que a branch padrão já mudou |

### Success Criteria (Draft)
- [ ] `roadmap-gravar.sh fatia <ID> --nome … --entrega … [--depois-de s<j>] [--antes-de s<j>]` acrescenta a fatia com o código dado pelo gravador, num commit, só com `--push`
- [ ] editar muda nome, o que entrega, de quem depende e a posição; descartar exige motivo, e a linha fica
- [ ] o código novo nunca repete o de uma fatia publicada nem o de uma do arquivo
- [ ] `roadmap.sh estado` mostra as fatias da frente com o estado derivado (publicada, em construção, planejada, descartada)
- [ ] `roadmap.sh fatias <ID>` lista tudo; `ficha <ID> --prompt` termina com as fatias
- [ ] o JSON do quadro e o `sdd/ROADMAP.md` não mudam
- [ ] o gravador idêntico a uma versão antiga da padrão recusa, com o comando de atualizar; diferente e fora do histórico avisa e grava
- [ ] texto com segredo ou dado pessoal é recusado, sem mostrar o trecho

### Constraints Identified
- D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; quadro só com 3 seções
- bash 3.2 + Python 3.9 stdlib; rede só no fetch e no push; Windows (CRLF no arquivo comparado na conferência de versão)

### Out of Scope (Confirmed)
- a s4; tudo da tabela YAGNI acima

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 de descoberta e escopo + perfil de risco e amostras (ASSUMIDO) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 9 |
| Validations Completed | 2 |
| Duration | ~30 min |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`
