# DEFINE: F59 — Código de catálogo (s1: o gravador dá o código da frente)

> O `roadmap-gravar.sh incluir` passa a dar o código da frente (`F<n>`, o próximo número), recalculado se o envio
> for recusado; o agente deixa de escolher o número. O lint avisa frente nova sem número. Decisões D1 a D8 da ficha
> `sdd/frentes/F59.md`, confirmadas pelo Roberto em 2026-12-11; diagnóstico em `sdd/investigacoes/F59.md`.
> A s2 (código da feature) tem o escopo fixado abaixo, em "Fatia s2", e ganha o DEFINE próprio
> (`DEFINE_CODIGO_DE_CATALOGO_s2.md`) quando a s1 for publicada, como na F41.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s1) |
| **Date** | 2026-12-11 |
| **Author** | define-agent (decisões D1 a D8 e as 3 perguntas abertas respondidas pelo Roberto em 2026-12-11) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O ID da frente é texto livre (`^[A-Za-z0-9_]+$`, [roadmap.sh:88](../bin/roadmap.sh)) e quem o escolhe é o agente
("o próximo número livre", `sdd-roadmap`); o gravador só recusa o repetido. Num projeto real medido, as 30 frentes têm
o nome da feature como ID (0 numeradas), e corrigir o nome desliga o histórico na plataforma, que guarda os eventos
por `(projeto, frente_id, fatia, rótulo)`. Duas worktrees que escolhem "o próximo número" ao mesmo tempo podem
escolher o mesmo.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que mantém a fila | inclui frentes pela `sdd-roadmap` ou pela `sdd-new-session` | não tem um endereço curto e estável para citar a frente ("a F59") |
| Mentor e plataforma de ensino | leem o quadro publicado | o ID muda quando o nome muda e o histórico se parte |
| Agente em duas worktrees | inclui frentes em paralelo | escolhe o mesmo número que a outra sessão |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `incluir` sem ID: o gravador dá `F<n>`, com n = 1 + o maior número dos IDs `F<n>` da fila **e** dos arquivos `sdd/frentes/F<n>.md` e `sdd/investigacoes/F<n>.md` da padrão buscada; sem nenhum, `F1`; sem zero à esquerda (D2) |
| **MUST** | Push recusado ⇒ na 2ª tentativa o número é **recalculado** sobre a padrão nova, e a fila, a ficha e a investigação vão com o código novo; nunca duas frentes com o mesmo código |
| **MUST** | Ficha e investigação passadas no `incluir` usam um marcador de código no lugar do ID; o gravador troca o marcador pelo código dado antes de validar e gravar (o token exato fica para o Design: o `<ID>` do molde colide com texto que cita caminhos como `sdd/frentes/<ID>.md`) |
| **MUST** | `incluir <ID> …` (ID posicional) é recusado como erro de uso, sem nada enviado, com a seta "tire o ID: o gravador dá o código" (D3: um alocador só) |
| **MUST** | A saída diz o código: no envio, `ENVIADO: … frente F<n>`; sem `--push`, o código provisório e o aviso de que ele pode mudar no envio |
| **MUST** | Sem migração (D6): frente antiga com ID em texto continua válida em todos os verbos, no `estado`, no `quadro` e no `lint` |
| **SHOULD** | `lint` avisa, sem reprovar: frente com ID fora de `F<n>` cadastrada depois da primeira frente `F<n>` da fila; ID `F` com zero à esquerda (`F059`) |
| **SHOULD** | Skills `sdd-roadmap` e `sdd-new-session` chamam `incluir` sem ID, leem o código da saída e o mostram no Status ("frente F60") |
| **SHOULD** | Docs `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` com o `incluir` novo, o marcador e a regra do número |

---

## Success Criteria

- [ ] 0 frentes com código repetido depois de duas inclusões concorrentes no remoto temporário (corrida provocada no teste).
- [ ] 0 ocorrências do marcador na ficha e na investigação gravadas; o código dado aparece nas duas.
- [ ] Chaves e valores do `quadro --json` e do `estado --json` iguais aos do leitor de `origin/main` na mesma fila (a s1 não acrescenta chave).
- [ ] Suítes da F33, da F38 e da F40 verdes; a suíte inteira verde no piso (Python 3.9, bash 3.2, git 2.20).

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** roda `incluir --nome <n> --features <A> --push` sem ID, o gravador **shall** gravar a frente `F<max+1>` (max sobre IDs `F<n>` da fila e arquivos `F<n>.md` de `sdd/frentes/` e `sdd/investigacoes/` da padrão; `F1` numa fila sem nenhum, inclusive a de IDs em texto) e imprimir o código na linha `ENVIADO` | test |
| AT-002 | Unwanted | **If** o 1º push é recusado porque outra sessão incluiu uma frente nesse meio, **then** o gravador **shall** recalcular o código sobre a padrão nova e enviar `F<n+1>`, com a ficha em `sdd/frentes/F<n+1>.md` e o código novo no texto dela; nenhuma frente fica com código repetido | test |
| AT-003 | Event-driven | **When** `incluir` recebe `--ficha` e `--investigacao` com o marcador de código, o gravador **shall** gravar os dois com o código dado no lugar do marcador e nenhum marcador restante; **if** a ficha traz no título um código literal em vez do marcador, **then** **shall** recusar (2) sem commit | test |
| AT-004 | Unwanted | **If** `incluir` recebe um ID posicional, **then** o gravador **shall** sair 64 (ERRO DE USO) sem buscar nem enviar, com a seta para tirar o ID | test |
| AT-005 | Event-driven | **When** roda `incluir` sem `--push`, o gravador **shall** mostrar a mudança com o código provisório e a frase de que o código pode mudar no envio, sem enviar nada | test |
| AT-006 | Unwanted | **If** a fila tem uma frente de ID fora de `F<n>` cadastrada depois da primeira frente `F<n>`, ou um ID `F` com zero à esquerda, **then** o `lint` **shall** sair 0 com um aviso que cita a frente; frentes em texto cadastradas antes da primeira `F<n>` não geram aviso | test |
| AT-007 | Non-regression | The system **shall continue to** aceitar frentes com ID em texto em `feature`, `mover`, `editar`, `encerrar`, `descartar`, `ficha` e `investigacao`, e a dar, na mesma fila, o `estado --json` e o `quadro --json` com as mesmas chaves e valores do leitor de `origin/main` | test |
| AT-008 | Event-driven | **When** o aluno inclui uma frente pela `sdd-roadmap` ou pela `sdd-new-session`, a skill **shall** trazer o `incluir` sem ID, o marcador na ficha e o código lido da saída no Status; **shall not** trazer "próximo número livre"; as docs EN e PT **shall** citar o `incluir` sem ID e o marcador | test |

Considerados: **While** — a corrida entre sessões é o estado que morde, coberta pelo AT-002 (o gatilho é o push
recusado); **If–Then** — AT-002, AT-003, AT-004, AT-006; **Where** — N.A.: a s1 não tem chave de configuração, e a
fila só com IDs em texto está no AT-001; **shall continue to** — AT-007.

---

## Clarifications

### Session 2026-12-11

- [x] (escopo) Decisões D1 a D8 da ficha → confirmadas como estão (Roberto); integradas em Goals
- [x] (dados) Como guardar o código da feature sem quebrar worktree com pacote velho (o leitor recusa chave nova e `formato: 2`)? → pela posição na linha `features`: a 2ª feature da F59 é a F59.2; a fila não muda; o DEFINE e o ledger gravam o código e o lint avisa divergência (Roberto); integrado em "Fatia s2"
- [x] (escopo) Verbo para numerar frentes antigas com ID em texto já na s1? → não; depois, em outra frente, junto com o mapeamento "ID antigo → novo" na plataforma (Roberto); integrado em Out of Scope
- [x] (UX) O código aparece no Status das skills desde a s1? → sim, em cascata: a s1 mostra a frente, a s2 a feature e a fatia (Roberto); integrado no AT-008
- [x] (escopo) Sigla do projeto antes do código (aluno com mais de um projeto)? → não nesta frente; a D7 vale: o código global `<projeto>/F59.2/s1` é montado pela plataforma (Roberto); integrado em Out of Scope
- [x] (integrações) `incluir <ID>` explícito continua aceito? → não: erro de uso (D3, um alocador só); o lint cobre a frente em texto que chegar por pacote velho ou edição à mão (delegada)
- [x] (dados) De onde sai o maior número? → IDs `F<n>` da fila mais os arquivos `F<n>.md` de `sdd/frentes/` e `sdd/investigacoes/` na padrão, para não reaproveitar o número de uma ficha solta (delegada)
- [x] (dados) "Frente nova sem número" para o lint → ID fora de `F<n>` cadastrado (data de commit da F40) depois da primeira frente `F<n>`; no `--so-fila` (sem git) o aviso não roda (delegada)

### Session 2026-12-11 (governança)

- [x] (governança) NA — revisor fresco (subagente, contexto novo): o DEFINE só dá o código da frente na fila, sem dinheiro, tributo, folha ou dado pessoal; fronteira conferida (nada mudou)

### Segurança

- [x] (segurança) N.A. — sem login, rota pública, dado novo de terceiros, upload, IA ou banco; o JSON publicado não ganha chave na s1

### Desempenho

- [x] (desempenho) N.A. — sem banco; o número sai de uma leitura da fila e de duas listagens de pasta na padrão já buscada

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f59_codigo_de_catalogo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f59_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f40_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f38_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT é uma classe `AT0NN_*` em `tests/test_f59_codigo_de_catalogo.py`, com remoto temporário
(base da F38/F40). O AT-002 provoca a corrida de verdade: um hook `pre-receive` no remoto temporário recusa o 1º push
e inclui uma frente antes de liberar o 2º. **Baseline vermelho:** cada classe roda contra o `roadmap-gravar.sh`/
`roadmap.sh` de `origin/main` e falha, menos o AT-007 (contrato que fica, verde nos dois lados).

---

## Fatia s2 (escopo fixado; DEFINE próprio depois da s1)

Girafa, 1,5 a 2 dias (D8). Código da feature `F<n>.<k>` = posição k (a partir de 1) da feature na linha `features`
da frente; a fila não ganha chave nem formato novo, então nenhuma worktree com pacote velho quebra. Entregas:
cabeçalho do DEFINE com o código (`sdd/templates/DEFINE_TEMPLATE.md`, `sdd-define`); `feature_codigo` no ledger
(`sdd-release`, `references/ledger.md`); a fatia citada como `F<n>.<k>/s<m>`; chave `codigo` em cada feature do
`quadro --json` e do `estado --json` (só acréscimo; `formato` continua 1); lint avisa código gravado (DEFINE ou
ledger) diferente da posição, e feature repetida que daria código duplo; Status das skills com o código da feature e
da fatia. Pontos a decidir no DEFINE dela: feature que aparece em duas frentes; ledgers antigos sem `feature_codigo`.

---

## Out of Scope

- Código da feature e da fatia (s2, acima).
- Verbo para numerar frentes antigas com ID em texto (outra frente, com o mapeamento "ID antigo → novo" na plataforma).
- Sigla do projeto no código e contador global no repositório (D7: a plataforma monta `<projeto>/F59.2/s1`).
- Largura fixa, zeros à esquerda e sufixo (D2).
- O lado da plataforma (mostrar o código, guardar a fatia com a feature): frente própria, depois da s2.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Exemplos e fixtures inventados (loja, blog); nada do projeto real medido | testes e docs |
| Technical | bash 3.2, Python 3.9 stdlib, git 2.20; o gravador continua sem tocar em pasta de trabalho e sem `--force` | AT-001, AT-002 |
| Contrato | `formato: 1`; o leitor de pacote velho continua lendo a fila gravada pelo pacote novo (a s1 só muda o gravador e acrescenta aviso ao lint) | AT-007 |
| Versão | Versão nova do Open (minor); `sdd-roadmap` e `sdd-new-session` com versão nova; worktrees em pacote velho continuam funcionando, só sem o alocador | `check-versions.py` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh`, `sdd/bin/roadmap.sh` (lint), `.agents/skills/sdd-roadmap/SKILL.md`, `.agents/skills/sdd-new-session/SKILL.md`, `sdd/templates/FICHA_FRENTE_TEMPLATE.md`, `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `tests/test_f59_codigo_de_catalogo.py` e testes das F33/F38/F40 que chamam `incluir <ID>` | o gravador é o único alocador (D3) |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/`; a `sdd-kb` cria uma base |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | muda texto de skill (instrução ao agente), não prompt que roda em produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — a investigação inicial da frente (`sdd/investigacoes/F59.md`, 2026-12-11) cobre o leitor, o gravador e os formatos; o laço de tentativas foi relido (`roadmap-gravar.sh`, linhas 620–699) | — |
| **Governança** | N.A. — sem dinheiro, tributo, folha ou dado pessoal: só o código da frente na fila | revisor fresco, 2026-12-11 |
| **Segurança** | N.A. — sem login, rota pública, dado novo de terceiros, upload, IA ou banco | 2026-12-11 |
| **Desempenho** | N.A. — sem banco | 2026-12-11 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | A fila nunca perde frentes (não há verbo de remover), então `max+1` nunca reaproveita um número | número reaproveitado depois de edição à mão; mitigado por contar também os arquivos de ficha e investigação | [ ] |
| A-002 | Nenhum chamador além das skills e dos testes usa `incluir <ID>` | script de aluno quebraria com 64; a seta explica | [ ] |
| A-003 | A plataforma aceita `F<n>` em `frente_id` (`^[A-Za-z0-9_.-]{1,40}$`) | — | [x] investigação, §7 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | medido em duas filas |
| Users | 3 | três leitores |
| Goals | 3 | D1 a D8 confirmadas |
| Success | 3 | contagens no remoto temporário |
| Scope | 2 | o token do marcador fica para o Design |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-11 | define-agent | AT-001 a AT-008 (s1); escopo da s2 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CODIGO_DE_CATALOGO.md`. UX review pulado: interface de terminal e
texto de skill; o que o aluno vê (código no Status e na saída) está no AT-005 e no AT-008.
