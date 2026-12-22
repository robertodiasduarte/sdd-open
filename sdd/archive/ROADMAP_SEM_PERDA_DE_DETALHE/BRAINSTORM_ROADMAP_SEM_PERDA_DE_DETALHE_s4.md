# BRAINSTORM: Roadmap que não perde detalhe — s4, a investigação com mais de um destino (F62)

> Conversa para entender o problema antes de virar requisito.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s4 |
| **Date** | 2026-12-21 |
| **Author** | brainstorm-agent (sessão com o Roberto) |
| **Status** | Ready for Define |
| **Frente** | F62, fatia 4 de 4 (s1: anexo, na v2.53.0; s2: decisão datada, na v2.56.0; s3: fatia planejada, na v2.57.0; s4: investigação com mais de um destino) |
| **Investigação** | `sdd/investigacoes/F62.md` (D-3 e, em D-5, o aviso de validade; I-03, I-24, I-32, I-36), conferida em 2026-12-13. Em 2026-12-21 a conferência de validade acusa 18 afirmações vencidas; os trechos do gravador, do leitor e do gate citados aqui foram relidos na `origin/main` 2434362f |

---

## Initial Idea

**Raw Input:** "Frente F62 do SDD Open (a fila que não perde detalhe), fatia s4: a investigação com mais de um destino
(D-3). A frente pode ter várias investigações e apontar para a investigação de outra frente, com um resumo que sai para
outro repositório." Junto, um defeito a avaliar: o gate não reconhece `sdd/investigacoes/<ID>.md` na linha Investigação
do DEFINE.

**Context Gathered (medido em 2026-12-21, na `origin/main` 2434362f):**
- Uma investigação por frente: `sdd/investigacoes/<ID>.md`, trocada inteira pelo verbo `investigacao` (I-03). Há 9.
- A cópia à mão acontece mais nos anexos: `cyberstrike-biblioteca-de-prompts.md` (225 linhas) está em 7 frentes (F55,
  F60, F61, F66, F67, F69, F70), e entre a F55 e cada uma das outras só 1 linha muda ("Para a F60, comece por…").
  `plano-eval-v3.md` está idêntico na F89 e na F90.
- `cyberstrike-insumo-seguranca.md` também está nas 7, mas é um recorte por frente (47 a 82 linhas em comum com o da
  F55): continuaria sendo anexo próprio.
- A F54 já manda ler a investigação da F51, em texto livre na ficha e no Prompt de início.
- 7 fichas citam uma investigação feita noutro repositório (F60, F61, F68, F69, F70, F71, F72); nas F60 e F61 as provas
  foram copiadas à mão (I-24).
- `ficha <ID> --prompt` acrescenta anexos, decisões e fatias; a investigação só aparece se alguém a escrever no prompt.
- Só 1 das 9 investigações (F62) segue o molde da `sdd-investigar` (cabeçalho `Conferido em:` e afirmações I-nn). As
  outras 8 têm texto livre, com a data escrita de formas diferentes.
- O gate só aceita `INVESTIGACAO_…`, `N.A. — …` ou `pulada — …` (`sdd/bin/verify-gate.sh:219`). Os DEFINEs das s1, s2 e
  s3 desta frente e o da F51 citam `sdd/investigacoes/<ID>.md` (o da F51 entre crases) e caem no aviso, sem bloquear.
- O `lint` da fila avisa sobre todo arquivo de `sdd/investigacoes/` que não seja `<ID>.md` de uma frente: um leitor
  antigo avisaria sobre as investigações extras, sem deixar de ler a fila.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/roadmap-gravar.sh`, `sdd/bin/roadmap.sh`, um módulo Python ao lado (como `decisoes.py` e `fatias.py`), `sdd/bin/verify-gate.sh`, testes em `tests/`, a skill `sdd-roadmap`, o `DEFINE_TEMPLATE.md` e a `sdd-define`, `docs/fronts-queue.md` e a versão em português | bash 3.2 + Python 3.9 stdlib |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | — |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | Quando uma frente usa a investigação de outra, o que ela guarda? | Um apontamento: o código da outra frente e uma frase do que interessa (Roberto, 2026-12-21) | o texto fica num lugar só |
| 2 | O apontamento vale também para o anexo de outra frente? | Sim, investigação e anexo (Roberto, 2026-12-21) | cobre o caso que mais se repete |
| 3 | O que entra no resumo que sai para outro repositório? | Só as afirmações escolhidas, com a prova, a data e a versão do código; nas investigações sem I-nn, a escolha é por seção (Roberto, 2026-12-21) | sai menos texto; a afirmação escolhida ainda pode ter dado privado, e a leitura da pessoa é a barreira |
| 4 | Como a fila trata a idade da investigação (D-5, I-36)? | Mostra a data no Prompt de início; não calcula o que venceu (Roberto, 2026-12-21) | funciona nas 9 de hoje |

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório (qualquer pessoa, no sdd-open, que é público). Nada disto sai no quadro publicado |
| Quem pode mudar? | Quem pode enviar à branch padrão, pelo gravador, com o OK da pessoa antes do `--push` |
| Quanto alguém pode pedir? | Sem login e sem chamada paga; uma mudança por envio; todo texto passa pela varredura de segredo e dado pessoal |

O mesmo perfil da s1 (DEC-4), confirmado pelo Roberto no pedido da s4. Risco próprio desta fatia: o resumo pode levar
dado de um repositório privado para um público, e a varredura não reconhece número interno nem nome de arquivo privado.

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | `sdd/investigacoes/F51.md` e a ficha da F54 | 2 | apontar para uma investigação |
| Input files | `sdd/anexos/F55/cyberstrike-biblioteca-de-prompts.md` e a cópia da F60 | 2 | apontar para um anexo; a linha que muda vira a frase do apontamento |
| Input files | `sdd/investigacoes/F62.md` | 1 | resumo de 3 afirmações da classe `codigo` |
| Input files | `sdd/investigacoes/F59.md` | 1 | resumo por seção, sem I-nn |
| Caso montado | repositório de teste | 1 | frente com duas investigações: não há caso real aqui |

**How samples will be used:** fixtures dos testes, num repositório de teste (Roberto, 2026-12-21). Tudo já é público.

---

## Approaches Explored

### Approach A: lista de apontamentos por frente ⭐ Recommended

**Description:** um arquivo próprio da frente, uma linha por apontamento, gravado só pelo gravador; investigações extras
numa pasta da frente, com nome; `sdd/investigacoes/<ID>.md` não muda de lugar. O resumo é um texto gerado para leitura;
no destino, entra pelo verbo `anexo`, com o OK de sempre.

**Pros:** o gravador confere o alvo; o Prompt de início mostra tudo; repete um molde já testado em duas fatias.

**Cons:** um comando e um tipo de arquivo a mais; o leitor antigo avisa sobre as investigações extras.

### Approach B: usar só o anexo que já existe

**Pros:** quase nenhum código novo. **Cons:** ninguém confere se o alvo existe; a investigação extra se mistura aos
anexos, e o Prompt de início não mostra a data dela (o anexo pode trazê-la no texto, como o da F60).

### Approach C: o apontamento como chave da frente, no sdd/ROADMAP.md

**Pros:** um arquivo só. **Cons:** o leitor antigo recusa a fila inteira diante de uma chave desconhecida (medido na s3).

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | Roberto, 2026-12-21 ("A") |
| **Reasoning** | confere o alvo sem quebrar quem tem o leitor antigo |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Apontamento com o alvo e uma frase; vale para investigação e anexo de outra frente do mesmo repositório (Roberto) | o texto fica num lugar só | cópia; apontamento com a versão anotada |
| 2 | Alvo inexistente é recusado na gravação (Roberto) | apontamento quebrado passa despercebido | só avisar |
| 3 | Apontar de novo para o mesmo alvo troca a frase; retirar apaga a linha, e o git guarda o que havia (Roberto) | apontamento não é decisão: o errado engana quem abre a frente | linha riscada com motivo |
| 4 | Várias investigações por frente, cada extra com nome; gravar uma não altera outra (Roberto) | a atual fica no endereço de hoje | mover todas para uma pasta |
| 5 | O Prompt de início mostra as investigações da frente e os apontamentos, com a data de cada investigação (Roberto) | quem abre a frente julga a idade | calcular o que venceu |
| 6 | O resumo leva só o que foi escolhido, sai num arquivo para leitura e não grava em repositório nenhum; item inexistente dá erro (Roberto) | sai menos texto, e a pessoa lê tudo antes | exportar tudo; enviar direto |
| 7 | O resumo não escreve o nome do repositório de origem, só o código da frente e a versão do código; o comando avisa o que a varredura não reconhece (Roberto) | num caso privado, o nome já é informação | cabeçalho com a origem |
| 8 | O gate aceita a investigação da frente na linha Investigação e continua avisando na linha vazia (Roberto) | conserto pequeno, no mesmo assunto | deixar para outra frente |
| 9 | Tudo numa entrega só, a s4 (Roberto, 2026-12-21, depois da revisão externa) | a frente fecha nesta fatia | dividir em s4 (apontamentos) e s5 (resumo) |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Trocar as cópias antigas por apontamentos | a mudança vale para as próximas (Roberto) | Sim |
| Calcular quantas afirmações venceram | só serve para 1 das 9 | Sim |
| Enviar o resumo direto ao outro repositório | sincronizar repositórios está fora do escopo (D-10) | Não |
| Apontar para um arquivo de outro repositório | o gravador não confere o alvo; o resumo cobre o caso | Sim |
| Apontamentos no quadro publicado | o quadro não muda | Sim |
| Apagar um anexo | outro assunto | Sim |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| O que entra (6 itens) e o que fica de fora (6 itens) | ✅ | "sim" | No |
| Regras de segurança (6) e critérios de pronto (7) | ✅ | "sim" | No |
| Tamanho da fatia, depois da revisão externa | ✅ | "manter tudo na s4" | No |

---

## Revisão externa do brainstorm

Codex CLI 0.163.0 (`gpt-6.1-sol`), só leitura, 2026-12-21, a pedido do Roberto. Escolheu a abordagem A, reduzida. Três
correções de fato conferidas no repositório e aplicadas aqui: a contagem de fichas (7, não 5), a data na abordagem B e o
limite da escolha por afirmação. As lacunas apontadas estão em "Para o Define resolver".

**Tamanho da fatia:** o Codex e o agente recomendaram entregar os apontamentos primeiro e deixar para depois o resumo e a
investigação extra (que não tem caso real neste repositório). O Roberto decidiu manter tudo na s4 (2026-12-21).

---

## Suggested Requirements for /define

### Problem Statement (Draft)
O que se levanta para uma frente e serve a outras é copiado à mão: as cópias podem divergir, ninguém confere uma citação
em texto solto, e levar uma descoberta a outro repositório depende de quem copia não deixar passar dado privado.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem planeja uma frente a partir de uma pesquisa já feita | copia o documento ou cita o caminho em texto livre |
| Quem abre a frente depois | não é avisado da investigação nem de quando ela é |
| Quem leva uma descoberta a outro repositório | monta o texto à mão, com risco de levar dado privado |

### Success Criteria (Draft)
- [ ] num repositório de teste, a F54 aponta para a investigação da F51, e o Prompt de início mostra o apontamento com a data
- [ ] uma frente aponta para um anexo de outra; alvo inexistente é recusado, sem envio
- [ ] uma frente tem duas investigações; gravar uma deixa a outra byte a byte igual
- [ ] o resumo de 3 afirmações traz só essas 3, com a prova, a data e a versão do código; pedir uma inexistente dá erro
- [ ] o resumo da F59 sai por seção
- [ ] texto com dado pessoal de teste é recusado, sem mostrar o trecho
- [ ] o gate aceita `sdd/investigacoes/<ID>.md` e continua avisando na linha vazia
- [ ] o `sdd/ROADMAP.md` e o JSON do quadro não mudam; a suíte inteira passa

### Constraints Identified
- D-6: ensaio sem `--push`; gravar de qualquer pasta sobre a padrão; um OK antes do envio; quadro só com 3 seções
- bash 3.2 + Python 3.9 stdlib; Windows
- o módulo novo entra na conferência de versão do gravador (s3)

### Para o Define resolver
- os nomes dos verbos e das pastas, e o molde da linha
- de onde sai a data de uma investigação sem `Conferido em:` (candidata: a data do commit que gravou a versão atual)
- a versão do código no resumo quando a investigação não a traz
- se o gate confere só o formato (com e sem crases) ou também a existência do arquivo
- o alvo do apontamento: frente, tipo e arquivo; e o aviso na leitura quando um alvo some depois
- duas sessões mudando o mesmo apontamento: parar sem apagar a mudança da outra, como na fatia (s3)
- a data mostrada diz o que é ("conferida em" ou "gravada em"): commit recente não prova pesquisa recente
- o resumo preserva a classe e as ressalvas de cada afirmação; provas e caminhos também podem revelar a origem
- nomes reservados do Windows e CRLF, pelas regras do anexo; o `lint` antigo manda apagar as investigações extras

### Out of Scope (Confirmed)
- tudo da tabela YAGNI acima

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 4 de descoberta + amostras + abordagem; perfil de risco dado no pedido |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 6 |
| Validations Completed | 3 |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE_s4.md`
