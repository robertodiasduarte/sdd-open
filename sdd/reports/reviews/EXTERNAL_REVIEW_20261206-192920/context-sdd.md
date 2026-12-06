### DEFINE_F23A1_CONTRATO_FERRAMENTA.md

# DEFINE: F23A1 Contrato de ferramenta

> Cada ferramenta que a IA do app chama ganha uma linha própria no inventário do DESIGN, `Tipo=ferramenta`, com
> contrato: o nome é o verbo do efeito, o efeito e a reversibilidade estão escritos, a irreversível aponta a
> alternativa só de leitura, e cada argumento com efeito externo traz a validação que o código faz. O
> `design-lint.py` confere o contrato.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA |
| **Date** | 2026-12-06 |
| **Author** | define-agent (pipeline autônomo; decisões do Roberto de 2026-11-15) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Família** | F23_ECONOMIA_MENSURAVEL, Grupo A, fatia S1 = lições A1 e A2 (ficha `sdd/handoffs/HANDOFF_F23_ECONOMIA_MENSURAVEL.md`) |
| **Entrada** | `sdd/features/BRAINSTORM_F23_ECONOMIA_MENSURAVEL.md` (decisão 8, prova do Grupo A), ESCOPO §3.1 lições 3 e 4 e §4, `sdd/features/INVESTIGACAO_F23A_IA_CONFIAVEL.md` |

---

## Problem Statement

O inventário de prompts do DESIGN só tem os Tipos `one-shot` e `loop` (I-01, I-02): a ferramenta que a IA do app
chama não tem lugar para dizer o que faz, se dá para desfazer, nem como o código confere o que o modelo manda. A regra
`<tools>` do prompt-builder tem duas linhas e manda falar "de forma breve" da ferramenta (I-03). Os papers da lição 3
mostram que a descrição da ferramenta muda a escolha do modelo (97% de 856 descrições com defeito; descrição no padrão
foi de 20% a 72% de seleção certa), e os da lição 4, que só a validação em código segura a ação errada, qualquer que
seja o raciocínio do modelo. No caso de origem, um modelo chamou a ferramenta que fechava o mês quando só pediram para
ver o balancete, e outro gravou "telefone não cadastrado" no campo do número. A S20 da `sdd-seguranca` e o
`NEEDS_APPROVAL` do loop-builder cobrem o agente e o laço, não cada ferramenta (I-13, I-14).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que constrói um app com IA que chama ferramentas | desenha e constrói pelo SDD | o método não pede o contrato da ferramenta; a IA pode tomar a ação errada ou gravar lixo e só se descobre em produção |
| Mantenedor do Open (Roberto) | mantém o método | a lição 3 e a 4 ficam só no texto do caso, sem regra conferida |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O molde do inventário (`sdd/templates/fragments/LLM_PROMPTS_DESIGN.md`) tem o Tipo `ferramenta` no roteador e um bloco de contrato `#### Ferramenta N:` com: Efeito, Reversível?, Alternativa só leitura, Argumentos com efeito externo (cada um com a validação em código), Confirmação humana (obrigatória quando `Reversível?` é `não`: quem aceita antes de a ação executar, e o código recusa a chamada da IA sem esse aceite) e Usada por (o prompt que a chama). O nome da linha é o verbo do efeito. |
| **MUST** | O `design-lint.py` confere o contrato de cada linha `Tipo=ferramenta`: campos presentes e preenchidos; `Reversível?` é `sim` ou `não`; com `não`, a alternativa só leitura e a Confirmação humana estão preenchidas; cada argumento com efeito externo tem a validação; `Usada por` cita uma linha `one-shot` ou `loop` do inventário. |
| **MUST** | DESIGN sem linha de ferramenta (com ou sem a seção de prompts) continua sendo aceito igual: nenhum projeto existente passa a ser recusado. |
| **MUST** | A regra `<tools>` do prompt-builder diz: nome = verbo do efeito; a descrição diz o efeito, se é reversível e, na irreversível, quando não usar e qual ferramenta só de leitura usar; o prompt não substitui a validação em código dos argumentos. A integração com o SDD diz que a descrição da ferramenta é escrita pelo prompt-builder a partir do bloco do contrato. |
| **MUST** | A `sdd-design` e a `sdd-build` (também no modo web, o que o starter gera) roteiam a linha `ferramenta`: a Design preenche o contrato; a Build escreve a descrição pelo prompt-builder e a validação em código com um teste do caso recusado por argumento. |
| **SHOULD** | A S20 da `sdd-seguranca` e as regras de `safety_and_effects` da `sdd-loop-builder` apontam para a linha `Tipo=ferramenta` como o lugar onde se escreve o que a ferramenta pode fazer e como o código a confere. |
| **COULD** | — |

---

## Success Criteria

Prova da fatia (BRAINSTORM, tabela "Prova de economia por fatia", linha Grupo A):

- [ ] O `design-lint.py` recusa ferramenta sem contrato: 6 de 6 DESIGNs de fixture com uma falta cada (sem Efeito, Reversível? inválido, irreversível sem alternativa, irreversível sem confirmação humana, argumento sem validação, Usada por que não existe) saem 1 com a falta nomeada; o DESIGN completo sai 0.
- [ ] Os 35 testes atuais de `tests/test_design_lint.py` e os DESIGNs de `sdd/features/` com seção de prompts continuam com o mesmo exit de antes.
- [ ] Um exemplo ilustrativo de ferramenta irreversível (fechar o mês, com a alternativa de ver) e um de argumento validado (telefone), marcados como ilustrativos (ESCOPO-7), no molde ou na documentação.
- [ ] A suíte fica verde no macOS e no job `testes-windows` do CI do PR, com o gerador do starter verde.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Optional feature | **Where** o inventário de `## LLM Prompts` tem uma linha `Tipo=ferramenta` com o bloco `#### Ferramenta N:` completo e `Usada por` citando uma linha de prompt, o `design-lint.py` **shall** sair 0, sem exigir dela os campos de prompt (Autônomo?, Verification interna, Eval mínimo pré-ship). | test |
| AT-002 | Unwanted | **If** o bloco de uma linha `ferramenta` não tem Efeito, Reversível?, Argumentos com efeito externo ou Usada por, ou o tem vazio, entre chaves ou só com traço, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o campo. | test |
| AT-003 | Unwanted | **If** `Reversível?` não é `sim` nem `não`, ou é `não` e a `Alternativa só leitura` ou a `Confirmação humana` falta ou está vazia, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta. | test |
| AT-004 | Unwanted | **If** um item de `Argumentos com efeito externo` não traz a validação em código (forma `` `argumento`: validação ``, itens separados por `;`, ou a palavra `nenhum`), **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o argumento. | test |
| AT-005 | Unwanted | **If** `Usada por` cita um número que não é linha `one-shot` nem `loop` do inventário, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o número. | test |
| AT-006 | Non-regression | O `design-lint.py` **shall continue to** dar o mesmo exit e as mesmas faltas para DESIGN sem linha `ferramenta` (sem a seção de prompts, só com `one-shot` e `loop`, e os DESIGNs de `sdd/features/`), e a contar linhas e blocos juntos (uma linha de ferramenta sem bloco é falta). | test |
| AT-007 | Ubiquitous | O molde do inventário, a regra `<tools>` e a integração do prompt-builder, a `sdd-design` e a `sdd-build` (nos dois modos), a S20 da `sdd-seguranca` e a `sdd-loop-builder` **shall** trazer o Tipo `ferramenta` e as frases do contrato, conferidos por teste de texto com um mutante que tira a frase. | test |
| AT-009 | Ubiquitous | A `sdd-build` (nos dois modos) **shall** exigir, para cada ferramenta com `Reversível?` = `não`, um teste em que a chamada vinda da IA sem a confirmação humana não executa a ação, e o contrato **shall** dizer que a confirmação é do código, não do prompt. | test |
| AT-008 | Ubiquitous | O pacote **shall** manter a suíte inteira verde, com o gerador do starter verde (troca em `scripts/starter/trocas/` para texto que só vale no Open), todo arquivo novo no `MANIFEST.txt` e as skills dentro do teto de 500 linhas. | test |

Padrões considerados:
- **While:** N.A. — o lint é sem estado: cada execução lê um DESIGN e decide por ele.
- **If/Then:** AT-002 a AT-005 (contrato incompleto, irreversível sem alternativa, argumento sem validação, referência quebrada).
- **Where:** AT-001 (só DESIGN com a linha `ferramenta`; os outros não mudam, AT-006).

---

## Clarifications

### Session 2026-12-06

- [x] (1-escopo) A1 e A2 continuam no escopo depois de 15/11? → sim: nada novo os cobre (INVESTIGACAO D-1, base I-01, I-03, I-13, I-14).
- [x] (7-restrições) O lint passa a recusar DESIGN antigo? → não: só as linhas `Tipo=ferramenta` são conferidas; DESIGN sem elas segue igual (INVESTIGACAO I-23, AT-006). Não há transição a decidir.
- [x] (8-terminologia) "Nome = verbo do efeito" é conferido pelo lint? → não: o lint não julga se uma palavra é verbo do efeito sem errar (nomes em vários idiomas e em `snake_case`); a regra fica no molde, no `<tools>` e na revisão do DESIGN. O lint confere os campos que a ESCOPO-1 lista. Decisão de rotina, registrada no recibo.
- [x] (6-edge cases) Prompt que chama ferramenta sem linha própria gera aviso do lint? → não nesta fatia: achar "ferramenta" no texto do contrato daria aviso falso; a `sdd-design` manda listar toda ferramenta do File Manifest (YAGNI; pode voltar se o drift aparecer). Decisão de rotina.
- [x] (5-integrações) O modo web (starter) entra? → sim, em texto (o starter não roda o lint); a 10ª geração do starter é decisão do Roberto (D1), pedida ao fim da fatia.
- [x] (UX) UX review → N.A.: sem tela; a saída é o texto do molde e as linhas do lint. A `/sdd-ux-review` fica ➖ por esta decisão.

### Session 2026-12-06 (governança)

- [x] (governança) G17 Ação irreversível sem aceite humano — aplicado (decisão de rotina do pipeline autônomo, sem mudar decisão do Roberto: estende a ESCOPO-1 e só vale para linha `ferramenta`): campo `Confirmação humana` obrigatório com `Reversível?` = `não`, no lint (AT-003) e no teste da Build (AT-009); relatório `sdd/reviews/GOVERNANCA_REVIEW_F23A1_CONTRATO_FERRAMENTA.md` (1 lacuna, 19 N.A.)

### Segurança

- [x] (segurança) N.A. — a fatia só muda texto do método e um lint: sem login, rota pública, dado de terceiros, upload, banco nem chamada paga; o gatilho `ia` não vale, pois o Open não constrói app com IA aqui (decisão de rotina). S20 e S21 seguem valendo para o app do aluno e a S1 aponta para elas (SHOULD).

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "T=$(mktemp -d) && git archive HEAD | tar -x -C $T && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $T && cd $T && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-006: `tests/test_design_lint.py` ganha uma classe com DESIGNs de fixture (completo, uma falta por AT, e
  os de antes); o AT-006 roda o lint também sobre os DESIGNs de `sdd/features/` e compara com o exit de antes.
- AT-007: `tests/test_f23a1_ferramenta.py` (novo), teste de texto por arquivo, com mutante que tira a frase.
- AT-008: a suíte inteira, que inclui `test_gerar_starter.py` e `test_conversa.py`.

O gate roda de um `git archive HEAD`, como nas fatias B. O Windows é provado pelo job `testes-windows` do CI do PR.

---

## Out of Scope

- A3 e A4 (saída `conferir`, gabarito por caso, protocolo de custo × acerto, gate `eval`, planilha-molde): fatia S2,
  `F23A2_CONFERIR_E_MEDIR`.
- Conferir pelo lint se o nome é verbo do efeito, e aviso de prompt que cita ferramenta sem linha própria.
- Gerar o starter (10ª geração): pedida ao Roberto ao fim da fatia (D1).
- Pendências das fatias B (meta do avaliador, preço do codex, `test_checar`).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9 stdlib, como o `design-lint.py`; regex de validação com `\Z` | — |
| Technical | Vendor-agnóstico: nenhum nome nem preço de modelo no pacote | exemplos ilustrativos sem provedor |
| Technical | Skills da lista do starter: texto que cita `sdd/bin/` sai por troca (LM-035); subir a versão de `sdd-design` e `sdd-build` também no `web/MODO_WEB.md` (LM-053); `test_gerar_starter.py` antes do gate | — |
| Technical | Arquivo novo no `MANIFEST.txt` no mesmo commit (LM-037); `wc -l` antes de crescer uma skill (LM-038) | — |
| Technical | Toda asserção nova com baseline vermelho e mutante (LM-001, LM-002) | — |
| Process | Repositório público: nada do repositório privado nem do caso além de exemplos ilustrativos marcados (ESCOPO-7) | — |
| Process | Não tocar em `playbook-curator.sh` nem na skill `sdd-playbook` (frente paralela) | — |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md`, `sdd/templates/DESIGN_TEMPLATE.md`, `sdd/bin/design-lint.py`, `.agents/skills/sdd-prompt-builder/references/{prompt-building-rules,sdd-integration}.md`, `.agents/skills/sdd-design/` (SKILL e `web/references/llm-prompts.md`), `.agents/skills/sdd-build/` (SKILL e `web/references/llm-prompt-gate.md`), `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` (S20), `.agents/skills/sdd-loop-builder/references/loop-spec-rules.md`, `docs/llm-in-code.md` e `docs/pt-BR/llm-in-code.md`, `tests/` | onde o inventário e o roteador já moram |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | None | só texto e lint |
| **LLM Prompts** | false | a fatia muda o método que o aluno usa para inventariar prompts; não cria nem edita prompt de produção do Open |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | INVESTIGACAO_F23A_IA_CONFIAVEL.md · conferida em 2026-12-06 | — |
| **Governança** | GOVERNANCA_REVIEW_F23A1_CONTRATO_FERRAMENTA.md · 1 aplicada (G17) · 0 recusadas · 0 adiadas | 2026-12-06 |
| **Segurança** | N.A. — texto do método e lint, sem gatilho | 2026-12-06 |
| **Desempenho** | N.A. — sem banco | 2026-12-06 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Os DESIGNs de `sdd/features/` com seção de prompts não usam `#### Ferramenta` nem Tipo `ferramenta` hoje | o AT-006 acusaria mudança de exit | [ ] |
| A-002 | As frases que os testes de texto atuais conferem (`test_f13_textos.py`) não mudam com o acréscimo | testes a ajustar no build | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | caso e papers citados |
| Users | 3 | — |
| Goals | 3 | — |
| Success | 2 | a prova da descrição melhor (o modelo escolhendo certo) fica fora: é medição da S2 |
| Scope | 3 | — |
| **Total** | **14/15** | |

---

## Open Questions

Nenhuma — pronto para o Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-06 | define-agent | G17 aplicada: Confirmação humana + AT-009 (9 ATs); segurança e desempenho N.A. |
| 1.0 | 2026-12-06 | define-agent | 8 ATs a partir da decisão 8 do BRAINSTORM e da ESCOPO-1; 4 decisões de rotina no recibo |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md` (sem interface: a UX review não se aplica) (governança, segurança e desempenho já registradas).


### DESIGN_F23A1_CONTRATO_FERRAMENTA.md

# DESIGN: F23A1 Contrato de ferramenta

> Technical design for the `Tipo=ferramenta` row of the prompt inventory and the lint that checks it

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA |
| **Date** | 2026-12-06 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F23A1_CONTRATO_FERRAMENTA.md](./DEFINE_F23A1_CONTRATO_FERRAMENTA.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd-design (passo 5.5)                sdd-build (roteador por Tipo)
 preenche o inventário                 lê a linha e constrói
        │                                      │
        ▼                                      ▼
 ## LLM Prompts do DESIGN ──────────────► one-shot / loop  → sdd-prompt-builder (<tools> descreve a ferramenta)
   | # | Nome | Tipo | ...                ferramenta       → descrição (prompt-builder) + validação em código
   | 1 | classificar | one-shot            + teste "argumento recusado" + teste "irreversível sem aceite não executa"
   | 2 | fechar_mes  | ferramenta
   #### Prompt 1: ...   (campos de prompt)
   #### Ferramenta 2: ... (contrato da ferramenta; o número é o da linha)
        │
        ▼
 sdd/bin/design-lint.py  ── confere colunas, blocos e o contrato de cada linha `ferramenta`
        ▲
 sdd/templates/fragments/LLM_PROMPTS_DESIGN.md (molde)  ·  docs/llm-in-code.md (exemplo ilustrativo)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Molde do inventário | ganha o Tipo `ferramenta`, a regra do nome e o molde do bloco (dentro de cerca) | Markdown |
| `design-lint.py` | confere o contrato de cada linha `ferramenta` e a contagem de blocos por tipo | Python 3.9 stdlib |
| Regra `<tools>` e integração do prompt-builder | como se descreve a ferramenta para o modelo | Markdown |
| `sdd-design` / `sdd-build` (+ modo web) | a Design preenche o contrato; a Build escreve a descrição e a validação em código, com os 2 testes | Markdown |
| S20 e `safety_and_effects` | apontam para o contrato como o lugar do "o que a ferramenta pode fazer" | Markdown |
| Docs `llm-in-code` (en e pt-BR) | exemplo ilustrativo (fechar o mês, telefone) | Markdown |

---

## Key Decisions

### Decision 1: Bloco próprio `#### Ferramenta N:` ligado à linha pelo número do inventário

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** a linha do inventário já tem 11 colunas e o bloco `#### Prompt N:` tem campos de prompt (Autônomo?, Verification interna, Eval mínimo) que não valem para ferramenta; hoje o lint pareia linha e bloco por posição.

**Choice:** a linha `ferramenta` usa as mesmas colunas do inventário (prompt-only como `n/a`) e o contrato vai num bloco `#### Ferramenta N: <nome>`, onde N é o `#` da linha. O lint pareia os blocos `#### Prompt` com as linhas `one-shot`/`loop`, na ordem, e os `#### Ferramenta` com as linhas `ferramenta`, pelo número.

**Rationale:** nenhuma coluna nova (DESIGN antigo não muda); campos de prompt não são exigidos da ferramenta; o número deixa o pareamento explícito, com a contagem de blocos por tipo.

**Alternatives Rejected:**
1. Colunas novas na tabela do inventário - rejeitada: quebra o formato de todo DESIGN existente e aumenta a tabela já larga.
2. Reusar `#### Prompt N:` com campos de ferramenta - rejeitada: o lint teria de adivinhar o conjunto de campos pelo Tipo e a mensagem de falta ficaria confusa.

**Consequences:**
- O DESIGN com ferramenta tem dois tipos de bloco.
- DESIGN sem linha `ferramenta` segue com o mesmo exit e as mesmas mensagens (AT-006).

---

### Decision 2: Os campos do contrato e o que o lint exige de cada um

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** ESCOPO-1 lista efeito, reversibilidade, alternativa só leitura e validação por argumento; a governança (G17) acrescentou o aceite humano da irreversível.

**Choice:** seis campos, na tabela `| Atributo | Valor |` do bloco:
- **Efeito**: o que a ferramenta muda, uma frase (obrigatório);
- **Reversível?**: `sim` ou `não`, só isso (obrigatório);
- **Alternativa só leitura**: a ferramenta que mostra sem mudar (obrigatório com `não`);
- **Confirmação humana**: quem aceita antes de a ação executar e onde o código recusa a chamada sem o aceite (obrigatório com `não`);
- **Argumentos com efeito externo**: itens `` `argumento`: validação `` separados por `;`, ou `nenhum` (obrigatório);
- **Usada por**: números de linhas `one-shot` ou `loop` do inventário, separados por vírgula (obrigatório).

Campo vazio, só traço ou com chaves de molde é falta. Com `sim`, os dois campos condicionais podem ficar `n/a`.

**Rationale:** é exatamente o que a ESCOPO-1 pediu mais a G17; cada campo é conferível sem julgar o conteúdo.

**Alternatives Rejected:**
1. Exigir os dois campos condicionais sempre - rejeitada: ferramenta reversível não tem alternativa a apontar e o aluno inventaria texto.
2. Uma lista livre de "regras" - rejeitada: o lint só poderia conferir que há texto.

**Consequences:**
- O lint confere presença, forma e referência; a qualidade do texto continua sendo da revisão do DESIGN.
- Ferramenta que "lê e grava" é uma só linha `não` se algum efeito for irreversível.

---

### Decision 3: O lint não julga "nome = verbo do efeito" nem procura ferramenta sem linha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** o DEFINE (Clarifications) deixou fora o julgamento do nome e o aviso de contrato que cita ferramenta sem linha.

**Choice:** a regra do verbo fica no molde, no `<tools>` e na integração do prompt-builder; o lint só confere que o nome da linha existe. Nenhum aviso novo.

**Rationale:** verbo de efeito em vários idiomas e em `snake_case` não se confere por regra sem falso positivo; aviso falso treina o aluno a ignorar o lint.

**Alternatives Rejected:**
1. Lista de verbos aceitos - rejeitada: lista incompleta recusaria nome bom.
2. Aviso quando o texto do contrato cita "ferramenta"/"tool" fora do inventário - rejeitada: palavra comum em prosa.

**Consequences:**
- Nome ruim passa no lint e é pego na revisão do DESIGN; pode voltar se o drift aparecer.

---

### Decision 4: Onde mora cada regra e como o texto chega ao starter

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** o inventário é lido por 7 superfícies (INVESTIGACAO I-18 a I-22) e o starter gera `sdd-design` e `sdd-build` pelo modo web, que tem outro inventário (`LP-001`).

**Choice:** a regra de descrever a ferramenta mora no `<tools>` do prompt-builder; o molde mora no fragmento; a Design e a Build só roteiam e apontam para eles. No modo web, a tabela `LP-001` ganha o Type `tool` com o mesmo contrato resumido, sem lint (o starter não roda o lint). O S20 e o `safety_and_effects` ganham 1 frase que aponta para a linha `ferramenta`. Subir a versão de `sdd-prompt-builder`, `sdd-design`, `sdd-build`, `sdd-loop-builder` e `sdd-seguranca`, e a linha de versão dos dois `web/MODO_WEB.md` (LM-053). A 10ª geração do starter não faz parte da fatia (D1, do Roberto).

**Rationale:** cada regra num lugar só; o modo web mantém a paridade de texto sem prometer lint.

**Alternatives Rejected:**
1. Repetir a regra inteira em cada skill - rejeitada: 6 cópias que divergem.
2. Deixar o modo web fora - rejeitada: o aluno do starter é o público principal e ficaria sem o contrato.

**Consequences:**
- O texto sobe junto na próxima geração do starter, pedida ao Roberto.
- Texto que cita `sdd/bin/design-lint.py` em skill do starter sai por troca (LM-035): rodar `test_gerar_starter` antes do gate.

---

### Decision 5: Exemplo ilustrativo e prova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-06 |

**Context:** ESCOPO-7: sem dados limpos do caso, usar casos ilustrativos marcados como tais.

**Choice:** `docs/llm-in-code.md` e a versão pt-BR ganham a seção "A ferramenta no inventário" com um bloco completo marcado "exemplo ilustrativo, não é dado de nenhum projeto": `fechar_mes` (irreversível, alternativa `ver_balancete`, confirmação do responsável) e um argumento `telefone` validado (só dígitos, 10 ou 11, com DDD), sem número de telefone real nem sequência de 11 dígitos (LM-012). A prova é `tests/test_design_lint.py` (nova classe `Ferramentas`, com um DESIGN de fixture que cobre cada AT) e `tests/test_f23a1_ferramenta.py` (texto por arquivo com mutante).

**Rationale:** o exemplo é o que o aluno copia; o teste de texto impede que ele suma numa edição.

**Alternatives Rejected:**
1. Fixture nova em `sdd/fixtures/design/` - rejeitada: o teste monta o DESIGN a partir da fixture existente mais o molde, como a classe `Prompts` já faz.

**Consequences:**
- Dois arquivos de teste a manter; todo arquivo novo entra no `MANIFEST.txt`.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md` | Modify | Tipo `ferramenta`, regra do nome e molde do bloco (em cerca) | (general) | None |
| 2 | `sdd/bin/design-lint.py` | Modify | conferir o contrato de cada linha `ferramenta` e a contagem de blocos por tipo | (general) | 1 |
| 3 | `tests/test_design_lint.py` | Modify | classe `Ferramentas`: uma fixture que passa e uma falta por AT-001 a AT-006 | (general) | 2 |
| 4 | `sdd/templates/DESIGN_TEMPLATE.md` | Modify | comentário com o Tipo e o bloco novo | (general) | 1 |
| 5 | `.agents/skills/sdd-prompt-builder/references/prompt-building-rules.md` | Modify | regra `<tools>` do contrato | (general) | None |
| 6 | `.agents/skills/sdd-prompt-builder/references/sdd-integration.md` | Modify | linha `ferramenta` e o bloco do contrato no roteador | (general) | 5 |
| 7 | `.agents/skills/sdd-prompt-builder/SKILL.md` | Modify | versão | (general) | 6 |
| 8 | `.agents/skills/sdd-design/SKILL.md` | Modify | passo 5.5 e versão | (general) | 1 |
| 9 | `.agents/skills/sdd-design/web/references/llm-prompts.md` | Modify | Type `tool` e contrato resumido (modo web) | (general) | 1 |
| 10 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | linha de versão (LM-053) | (general) | 8 |
| 11 | `.agents/skills/sdd-build/SKILL.md` | Modify | roteador `ferramenta` e os 2 testes; versão | (general) | 1 |
| 12 | `.agents/skills/sdd-build/web/references/llm-prompt-gate.md` | Modify | `tool` no gate do modo web | (general) | 9 |
| 13 | `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | linha de versão (LM-053) | (general) | 11 |
| 14 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | S20 aponta para a linha `ferramenta`; versão da skill | (general) | 1 |
| 15 | `.agents/skills/sdd-loop-builder/references/loop-spec-rules.md` | Modify | `safety_and_effects` aponta para a linha `ferramenta`; versão | (general) | 1 |
| 16 | `docs/llm-in-code.md` | Modify | seção com o exemplo ilustrativo (en) | (general) | 1 |
| 17 | `docs/pt-BR/llm-in-code.md` | Modify | a mesma seção em português | (general) | 16 |
| 18 | `tests/test_f23a1_ferramenta.py` | Create | teste de texto das 12 superfícies, com mutante (AT-007, AT-009) | (general) | 5, 6, 8, 9, 11, 12, 14, 15, 16, 17 |
| 19 | `MANIFEST.txt` | Modify | a linha do teste novo (LM-037) | (general) | 18 |

**Total Files:** 19

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Texto novo em skill do starter que cita `sdd/bin/` derruba o gerador e ~30 testes | LM-035 | ✔ tratado | `test_gerar_starter` roda depois de editar as linhas 8 a 15 e antes do gate; texto com `design-lint.py` sai por troca em `scripts/starter/trocas/` |
| Subir a versão da skill só no `SKILL.md` derruba o gerador | LM-053 | ✔ tratado | linhas 10 e 13 trocam a linha `sdd-<skill> vX.Y.Z` dos dois `web/MODO_WEB.md` no mesmo commit do `SKILL.md` |
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | linha 19, no mesmo commit do teste novo; `PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$(bash scripts/montar-pacote.sh)"` antes do gate |
| Toda `SKILL.md` tem teto de 500 linhas | LM-038 | ✔ tratado | `sdd-build` (386) e `sdd-design` (326) cabem; texto novo vai para `references/`, `wc -l` antes e `test_conversa` antes do gate |
| Asserção sem baseline vermelho; gate que só confere fiação | LM-001, LM-002 | ✔ tratado | cada teste novo roda contra a árvore antes da mudança (vermelho) e tem mutante nas sabotagens abaixo |
| Número com 11 dígitos e chave com forma de `sk-` em texto de exemplo | LM-012, LM-054 | ✔ tratado | o exemplo do telefone descreve a regra em palavras; `seguranca-varredura.sh` antes do commit |
| Frase de cenário nunca executado | LM-011 | N.A. | a fatia não tem comportamento de modelo a provar; a prova de ganho da descrição é a S2 |
| Ferramenta externa com filtro padrão não declarado | LM-060 | N.A. | nenhuma ferramenta externa é usada |

varredura rodada em 2026-12-06 (termos: design-lint, inventário, prompt-builder, starter, MANIFEST, eval, ferramenta).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 19 | sem agente especialista no projeto; o Build trata direto |

**Agent Discovery:**
- Scanned: nenhum diretório de agentes no projeto
- Matched by: —

---

## Code Patterns

Sem pattern canônico (o projeto não tem `sdd/patterns/`); `candidato a pattern: lint de DESIGN`.

### Pattern 1: Conferência do contrato de uma linha `ferramenta`

```text
# design-lint.py: depois de achar os blocos, separa por título
blocos_prompt   = títulos "#### Prompt N:"       (pareados por posição com as linhas one-shot/loop)
blocos_ferr     = títulos "#### Ferramenta N: …" (N = o # da linha do inventário)

para cada linha `ferramenta` (número n, nome):
    bloco = bloco_ferr[n]  → senão "Ferramenta n sem bloco de contrato"
    para campo em (Efeito, Reversível?, Argumentos com efeito externo, Usada por):
        valor ausente, vazio, traço ou com chaves → "<nome> sem o campo <campo>"
    reversivel = valor de Reversível? sem crases/negrito, minúsculo
    se reversivel não é "sim" nem "não" → "<nome> com Reversível? '<valor>' (esperado sim ou não)"
    se reversivel == "não":
        Alternativa só leitura e Confirmação humana vazias → "<nome> irreversível sem <campo>"
    argumentos: "nenhum" ou itens separados por ";" na forma `nome`: validação
        item fora da forma → "<nome>: argumento sem validação em código: <item>"
    Usada por: cada número deve ser linha one-shot ou loop → "<nome>: Usada por cita <n>, que não é linha de prompt"
```

### Pattern 2: Molde do bloco (dentro de cerca no fragmento)

```text
#### Ferramenta {N}: {nome}

| Atributo | Valor |
|---|---|
| **Efeito** | {o que a ferramenta muda, uma frase} |
| **Reversível?** | {sim ou não} |
| **Alternativa só leitura** | {a ferramenta que mostra sem mudar; n/a se Reversível? é sim} |
| **Confirmação humana** | {quem aceita antes de a ação executar e onde o código recusa sem o aceite; n/a se sim} |
| **Argumentos com efeito externo** | {`argumento`: validação do código; outro: validação ; ou nenhum} |
| **Usada por** | {números de linhas one-shot ou loop, separados por vírgula} |
```

### Pattern 3: Mensagens do lint (texto exato; os testes procuram estes trechos)

```text
linha %d do inventário (ferramenta '%s') sem o bloco #### Ferramenta %d
bloco #### Ferramenta %d sem linha ferramenta no inventário
Ferramenta %d (%s) sem o campo %s
Ferramenta %d (%s) com Reversível? '%s' (esperado sim ou não)
Ferramenta %d (%s) irreversível sem %s
Ferramenta %d (%s): argumento sem validação em código: %s
Ferramenta %d (%s): Usada por cita %s, que não é linha one-shot nem loop do inventário
```

Constante `FORMA_ARGUMENTO = re.compile(r"^`[^`]+`\s*:.*\w")` (a validação tem ao menos um caractere de palavra: um traço, mesmo entre crases, não vale; `-100 <= x` vale; item de `Argumentos com efeito externo`, depois de separar por `;`);
`nenhum` (qualquer caixa, com ou sem texto depois) vale sem itens. `Alternativa só leitura` e `Confirmação humana` com `n/a`, `N.A.` ou `nenhum` (com ou sem texto depois) contam como ausentes na irreversível, e com chaves de molde são falta também na reversível. Um campo só de separadores (`;`, `,`) é ausente; número repetido de linha ou de bloco `ferramenta` é falta. (Revisão do código, rodadas 1 a 3.) A condição da irreversível é exatamente `if reversivel == "não":`
e a do argumento `if not FORMA_ARGUMENTO.match(item):`, cada uma 1 vez no arquivo (as sabotagens trocam estes trechos).
O Tipo aceito passa a `one-shot`, `loop` ou `ferramenta`; a mensagem de Tipo inválido vira "(esperado one-shot, loop ou ferramenta)".

### Pattern 4: Frases canônicas por arquivo (substring exata; o teste de texto do AT-007 e do AT-009 as procura)

| # | Arquivo | Frases (todas) |
|---|---------|----------------|
| 1 | fragmento do inventário | `` `ferramenta` `` · `#### Ferramenta` · `o nome é o verbo do efeito` · `**Confirmação humana**` · `**Alternativa só leitura**` |
| 5 | `prompt-building-rules.md` | `o nome é o verbo do efeito` · `a validação em código` · `ferramenta só de leitura` · `não substitui a validação` |
| 6 | `sdd-integration.md` | `Tipo=ferramenta` · `#### Ferramenta` · `a descrição da ferramenta` |
| 8 | `sdd-design/SKILL.md` | `ferramenta` · `#### Ferramenta` · `Confirmação humana` |
| 9 | `sdd-design/web/references/llm-prompts.md` | `tool` · `Read-only alternative` · `Human confirmation` |
| 11 | `sdd-build/SKILL.md` | `Tipo=ferramenta` · `argumento recusado` · `a chamada da IA sem a confirmação humana não executa` |
| 12 | `sdd-build/web/references/llm-prompt-gate.md` | `tool` · `argumento recusado` · `a chamada da IA sem a confirmação humana não executa` (o arquivo é em português, como o do item 9) |
| 14 | `CATALOGO_SEGURANCA.md` | `Tipo=ferramenta` (na ficha S20) |
| 15 | `loop-spec-rules.md` | `Tipo=ferramenta` |
| 16 | `docs/llm-in-code.md` | `Illustrative example` · `close_month` · `view_balance` · `Human confirmation` |
| 17 | `docs/pt-BR/llm-in-code.md` | `Exemplo ilustrativo` · `fechar_mes` · `ver_balancete` · `Confirmação humana` |

A frase da linha 11 aparece 1 vez no arquivo (a sabotagem do AT-009 a troca). O exemplo ilustrativo dos docs: `fechar_mes`
(irreversível, alternativa `ver_balancete`, confirmação do responsável pelo fechamento) usada por 1 prompt `one-shot`, e o argumento
`telefone`: só dígitos, 10 ou 11, com DDD (descrito em palavras, sem número).

---

## Data Flow

```text
1. Design preenche a linha `ferramenta` e o bloco `#### Ferramenta N:`
   │
   ▼
2. design-lint.py confere o contrato (exit 1 com a falta nomeada)
   │
   ▼
3. Build: o prompt-builder escreve a descrição da ferramenta (<tools>) a partir do bloco; o código ganha a validação de cada argumento
   │
   ▼
4. Testes: um por argumento recusado; um por ferramenta irreversível "chamada da IA sem confirmação não executa"
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| nenhum | só arquivos do repositório | — |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | contrato de ferramenta no lint (AT-001 a AT-006) | `tests/test_design_lint.py` (classe `Ferramentas`) | `python3 -B -m unittest` | cada AT com 1 caso verde e 1 vermelho nomeando a falta |
| Regressão | DESIGNs de `sdd/features/` com a seção de prompts mantêm o exit | `tests/test_design_lint.py` | idem | todos |
| Texto | frases do contrato nas 12 superfícies, com mutante (AT-007, AT-009) | `tests/test_f23a1_ferramenta.py` | idem | 1 frase por arquivo |
| Suíte | tudo, incluindo gerador do starter e teto de 500 linhas (AT-008) | `tests/` | Verify Gate | exit 0 |

**Sabotagens** (uma por AT de superfície de risco; a Build troca o trecho numa cópia descartável e espera o teste vermelho):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-003` | `sdd/bin/design-lint.py` | `if reversivel == "não":` | `if False:` | irreversível sem alternativa ou sem confirmação passa |
| `AT-004` | `sdd/bin/design-lint.py` | `if not FORMA_ARGUMENTO.match(item):` | `if False:` | argumento sem validação passa |
| `AT-009` | `.agents/skills/sdd-build/SKILL.md` | `a chamada da IA sem a confirmação humana não executa` | `a chamada da IA executa` | o teste de texto da regra falha |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Contrato incompleto | exit 1, uma linha por falta, com o nome da ferramenta e o campo | No |
| Linha `ferramenta` sem bloco ou bloco sem linha | exit 1 com as contagens | No |
| DESIGN sem linha `ferramenta` | caminho antigo, sem mudança | No |

---

## Configuration

Nenhuma chave nova.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a fatia não toca segredo; os exemplos descrevem a forma em palavras (LM-054).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — sem agente nem integração; a regra que o texto ensina (aceite humano da irreversível) é o G17.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (segurança N.A.); a G17 da governança vira o campo `Confirmação humana`.

---

## Desempenho

N.A. — sem banco.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-06 | design-agent | 5 decisões, 19 arquivos |
| 1.2 | 2026-12-06 | build-agent | Pattern 4, linha 12: frases em português (o arquivo é em português) |
| 1.1 | 2026-12-06 | design-agent | Patterns 3 e 4 (mensagens do lint e frases canônicas) para a Build em tarefas independentes |

---

## Advisor Ledger

Rodada D1 (2026-12-06, `EXTERNAL_REVIEW_20261206-153058`, `--paths` DEFINE + DESIGN): codex revisa (assinatura), um modelo da OpenRouter audita (US$ 0,0008). O auditor concordou com o único achado, que é de escopo. A linha `rodada=D1` está em `sdd/reviews/LEDGER_REVISAO_F23A1_CONTRATO_FERRAMENTA.md`.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 | o diff tem só DEFINE e DESIGN; falta o lint, as skills e os testes | HIGH | REBATIDA_ESCOPO | a revisão era do DESIGN: a implementação é a fase Build (File Manifest, linhas 1 a 19), revisada nas rodadas de código |


### BUILD_REPORT_F23A1_CONTRATO_FERRAMENTA.md

# BUILD REPORT: F23A1 Contrato de ferramenta (fatia A1+A2 da F23, Grupo A: IA confiável)

> O inventário de prompts do DESIGN ganha o Tipo `ferramenta`: cada função que a IA do app chama vira uma linha, com um
> bloco `#### Ferramenta N:` de 6 campos (efeito, reversível?, alternativa só leitura, confirmação humana, argumentos com
> efeito externo e quem a usa). O `design-lint.py` confere o contrato; as skills de design, build, prompt-builder,
> segurança e loop-builder, nos dois modos, e os docs ensinam a regra; a Build exige o teste "a chamada da IA sem a
> confirmação humana não executa".

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA (família F23_ECONOMIA_MENSURAVEL, Grupo A) |
| **Date** | 2026-12-06 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_F23A1_CONTRATO_FERRAMENTA.md](../features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md) |
| **DESIGN** | [DESIGN_F23A1_CONTRATO_FERRAMENTA.md](../features/DESIGN_F23A1_CONTRATO_FERRAMENTA.md) (v1.3) |
| **Status** | Complete — Verify Gate verde em `5ab9890` (3.791 testes, 15 pulados); 4 revisões externas do código (limite de 3 rodadas passou: ver Advisor Ledger) |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 19/19 linhas do manifest, mais os testes de versão, 6 rodadas de consertos de revisão e o ledger |
| **Files Created** | 1 de código: `tests/test_f23a1_ferramenta.py` (36 testes); o resto é edição de 18 arquivos do manifest e 11 testes de versão |
| **Lines of Code** | ver `git diff --stat origin/main..HEAD` |
| **Build Time** | 2026-12-06, 0h34m ativos de build (marcas da fase) e 0h36m de revisão; o gate inteiro leva cerca de 50 min |
| **Tests Passing** | Verify Gate exit 0 no commit final (3.791 testes em 44 min, 15 pulados (`evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r7.log`)); partida: 3.775 testes na 2ª volta; `test_design_lint` 78 testes (35 de antes + 43 da classe `Ferramentas`) |
| **Agents Used** | 19 executores em contexto novo (1 tarefa por subagente), 0 especialistas |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 19 linhas de manifest em 1 camada (texto de skills, 1 lint, testes), cada tarefa com o arquivo e o teste dela |
| Recomendação | briefs — o `sdd-drive.sh` roda uma tarefa por subagente em contexto novo e o script decide o gate |
| Decisão do usuário | pipeline autônomo até a release (prompt de sessão e "siga o pipeline ate o release", 2026-12-06) |
| Refatorar | ligado (padrão) |

---

## Landmines lidas no build

Varredura `sdd/bin/playbook-lint.sh --grep` em 2026-12-06 (termos: design-lint, inventário, prompt-builder, starter, MANIFEST,
eval, ferramenta): LM-001, LM-002, LM-011, LM-012, LM-035, LM-037, LM-038, LM-053, LM-054, LM-060 — ✔ tratado ou N.A. conforme a
tabela do DESIGN. Hit novo do build: nenhum além do candidato abaixo (`git add -f`).

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `git add -f` `__pycache__` `.pyc` `publish-gate` `undeclared file`
regra: `git add -f <pasta>` (usado para pôr evidência ignorada no commit) também força `.pyc` e `__pycache__` que o `.gitignore` barra; o `publish-gate` recusa o pacote ("undeclared file") e o Verify Gate inteiro, depois de montar a cópia limpa, gasta uma das 3 rodadas do `sdd-drive.sh`. **Do instead:** `git add -f` só com o caminho exato do arquivo, e `git ls-files | grep -c '\.pyc'` antes do commit.
evidencia: sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r5.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | molde do inventário: Tipo `ferramenta`, regra do nome e bloco | (general) | ✅ Complete | — | `655c6c1` |
| 2 | `design-lint.py` confere o contrato | (general) | ✅ Complete | — | `1480663` |
| 3 | classe `Ferramentas` em `test_design_lint.py` | (general) | ✅ Complete | — | `e551221` |
| 4 | `DESIGN_TEMPLATE.md` | (general) | ✅ Complete | — | `57538be` |
| 5 | regra `<tools>` do prompt-builder | (general) | ✅ Complete | — | `87a996b` |
| 6 | integração do prompt-builder | (general) | ✅ Complete | — | `d43fee9` |
| 7 | sdd-prompt-builder v2.3.0 | (general) | ✅ Complete | — | `869674f` |
| 8 | sdd-design v2.13.0 (passo 5.5) | (general) | ✅ Complete | — | `7b03a8b` |
| 9 | modo web da sdd-design: Type `tool` | (general) | ✅ Complete | — | `586df57` |
| 10 | `web/MODO_WEB.md` do sdd-design | (general) | ✅ Complete | — | `e4e2a96` |
| 11 | sdd-build v2.19.0 | (general) | ✅ Complete | — | `8e29eb0` |
| 12 | gate de prompts do modo web da sdd-build | (general) | ✅ Complete | — | `dad62a5` |
| 13 | `web/MODO_WEB.md` do sdd-build | (general) | ✅ Complete | — | `2a66e2c` |
| 14 | S20 do catálogo e sdd-seguranca v1.7.1 | (general) | ✅ Complete | — | `0bfd18d` |
| 15 | loop-builder: `safety_and_effects` aponta para a linha; v1.0.3 | (general) | ✅ Complete | — | `7848c00` |
| 16 | `docs/llm-in-code.md` | (general) | ✅ Complete | — | `58e2bdf` |
| 17 | `docs/pt-BR/llm-in-code.md` | (general) | ✅ Complete | — | `536db0a` |
| 18 | `tests/test_f23a1_ferramenta.py` | (general) | ✅ Complete | — | `fb4afbe` |
| 19 | `MANIFEST.txt` | (general) | ✅ Complete | — | `c5683bf` |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

**Agent Key:**
- `(general)` = executor em contexto novo, sem especialista no projeto

---

## Agent Contributions

| Agent | Files | Specialization Applied |
|-------|-------|------------------------|
| (general) | 19 | só os Patterns 3 e 4 do DESIGN (mensagens exatas do lint e frases por arquivo) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | 11 testes de versão (`test_contrato_build_release`, `test_correcoes_w0`, `test_f15_slots_textos`, `test_f18_f20_textos`, `test_f19_textos`, `test_f27_textos`, `test_f36s4`, `test_f36s5`, `test_f36s6`, `test_f39` e `test_f41_s3_custo_no_quadro`) | o manifest não os listava: fixam versões antigas das skills | desvio aprovado (consequência de subir as versões) | pins atualizados; `test_f41` passou a pular só o `check-ignore` sem `.git` (falha que já existia na `main` em `git archive`) |
| 2 | DESIGN | frases do gate web em português (os arquivos de referência do modo web são em português) | revisar a spec | DESIGN v1.2 |
| 3 | `design-lint.py` e DESIGN (Pattern 3) | a revisão externa achou furos de borda do lint: número repetido, só separadores, chaves concretas, traço em marcação, `N.A.` na irreversível, # entre prompt e ferramenta | revisar a spec | DESIGN v1.3 e testes novos |
| 4 | molde (`LLM_PROMPTS_DESIGN.md`) | o critério "a ação muda algo" deixava de fora a ferramenta que só lê, contra o DEFINE ("cada ferramenta que a IA chama") | revisar a spec | roteador e docs: toda ferramenta que a IA chama entra |

Varredura de prompt: nenhum arquivo do manifest é prompt de produção (são moldes e regras de skill).

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f23a1_ferramenta.py` | 209 | (general) | ✅ | frases do Pattern 4 por arquivo com mutante, AT-009, 6 campos do molde × lint, sem provedor nem 11 dígitos |

---

## Verification Results

### Lint · Typecheck

N/A — o Open não tem `sdd/config.yaml` com `lint_cmd` nem `typecheck_cmd`.

lint: slot vazio

### Testes

```text
$ bash sdd/bin/sdd-drive.sh verificar sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md --fundo   # HEAD 5ab9890
   │ Ran 3791 tests in 2656.125s
   │ OK (skipped=15)
✅ GATE VERDE (test) — pass_when: 'exit 0' satisfeito (rc=0).
```

Voltas do Verify Gate (`sdd-drive.sh`): r1 vermelha (7 falhas: linhas do modo web, meses das versões, teste sem `.git`), r2 verde em
`b500d3f` (3.775 testes), r3 e r6 paradas por mim para refazer sobre o commit final (não gastam rodada), r5 vermelha por 2 `.pyc`
que entraram no commit por `git add -f` (`publish-gate` G3), r7 verde em `5ab9890` (3.791 testes, 15 pulados). Os 2 commits
depois dele só trazem evidência (`37a2ca6`, `666f76d`).

**Status:** ✅ Pass | 0 Fail

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (e33e5a0). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-06 · `sdd/bin/adversarial-review.sh` (pastas em `sdd/reports/reviews/`)
**VERDICT do advisor:** rodada 4 sem grave aberto; HIGH do auditor (N1) rebatido com evidência; os 3 MED aplicados com teste.
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_F23A1_CONTRATO_FERRAMENTA.md` (uma linha por achado, com a marca `dano`; conferido por `sdd/bin/ledger-revisao-lint.sh`)
**Proveniência:** revisor codex (assinatura, `gpt-6.1-sol`); 2º revisor claude (superfície de risco: segurança), `claude-opus-5-5` nas rodadas 1 a 3 e `claude-sonnet-5-5` na 4; auditor OpenRouter `deepseek/deepseek-v4-flash`; sem fallback de engine.

| Rodada | Pasta | Achados | Decisão |
|---|---|---|---|
| DESIGN D1 | `EXTERNAL_REVIEW_20261206-153058` | 1 HIGH de escopo | rebatido (a revisão pediu a implementação, que é a fase Build) |
| código 1 | `EXTERNAL_REVIEW_20261206-174358` | 7 + 3 do auditor | 8 aplicados com teste, 2 rebatidos (`nenhum: só lê` é decisão do DESIGN) |
| código 2 | `EXTERNAL_REVIEW_20261206-175452` | 7 + 0 | 6 aplicados, 1 rebatido com evidência (teste sem `.git`) |
| código 3 | `EXTERNAL_REVIEW_20261206-180446` | 6 + 1 do auditor | 6 aplicados com teste, 1 rebatido (`sk-` sem 32 caracteres não é chave; varredura NADA ACHADO) |
| código 4 (conferência da versão final) | `EXTERNAL_REVIEW_20261206-181135` e `-181227` | 7 + 2 e 2 + 2 | 7 aplicados com teste, 6 rebatidos com evidência; a 4ª rodada passou o limite de 3 (ver Decidi sozinho) |

Custo: pago US$ 0,0253 (OpenRouter); claude, codex e o resto por assinatura, nominal US$ 4,87 + n/d na revisão e ≈ US$ 19,15 + n/d na
frente toda (`sdd/reports/CUSTO_F23A1_CONTRATO_FERRAMENTA.md`). Nada acima do teto de US$ 20 pago.

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | N.A. | o Define marcou segurança N.A.: a fatia só muda texto do método e um lint (sem login, rota pública, dado de terceiros, upload, banco nem chamada paga); S20 e S21 seguem como referência no catálogo |

Varredura `bash sdd/bin/seguranca-varredura.sh --base origin/main`: NADA ACHADO em 2026-12-06 (inclui a forma `sk-` do exemplo ilustrativo, que a LM-054 manda descrever em palavras).

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | 1ª volta do Verify Gate com 7 falhas (linhas do modo web, meses das versões, teste sem `.git`) | consertos no `b500d3f`; o `test_f41` falha em `git archive` desde antes (também na `main`) | +1 gate (~50 min) |
| 2 | o drive exigiu o `## Advisor Ledger` no DESIGN antes do gate | seção criada (`f1012da`) | — |
| 3 | `git add -f` pôs 2 `.pyc` no commit; o `publish-gate` recusou (G3) | saíram do git (`fc1022c`); candidato ao playbook | +1 rodada do drive e 1 gate (~50 min) |
| 4 | a 4ª revisão (conferência) ainda achou furos de borda do lint | aplicados com teste (`5ab9890`); sem 5ª revisão (ver Decidi sozinho) | +1 gate |
| 5 | `sabotagem.sh --cmd` com `| tail` esconde o exit e dá falso vermelho | `--cmd` sem pipe | +1 min |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| `FORMA_ARGUMENTO` passa de `\S` para "ao menos um caractere de palavra depois dos dois-pontos" | R1 e R2 das rodadas 2 e 3: traço, mesmo entre crases, não é validação; `-100 <= x` é | DESIGN v1.3 |
| constantes novas `CHAVE_MOLDE_FERRAMENTA`, `SO_SEPARADORES` e `NAO_SE_APLICA` | rodadas 1 a 4: chaves concretas (`{10,11}`), campo só de separadores e `N.A.` na irreversível | só dentro de `lint_ferramentas`; as 2 condições das sabotagens seguem 1 vez no arquivo |
| número repetido (linha ou bloco de ferramenta, ou ferramenta com o # de um prompt) é falta | R1 da rodada 1 e N2 da 4 | falta nova só para DESIGN com linha `ferramenta` |

---

## Blockers (if any)

| Blocker | Required Action | Owner |
|---------|-----------------|-------|
| nenhum | — | — |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (texto de skills e moldes, 1 lint e testes; o Open não tem `layers:`)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada) — os ATs foram provados por execução, um log por AT, com o log de antes e as sabotagens

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **Where** o inventário de `## LLM Prompts` tem uma linha `Tipo=ferramenta` com o bloco `#### Ferramenta N:` completo e `Usada por` citando uma linha de prompt, o `design-lint.py` **shall** sair 0, sem exigir dela os campos de prompt (Autônomo?, Verification interna, Eval mínimo pré-ship). | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-001.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-001.log` |
| AT-002 | **If** o bloco de uma linha `ferramenta` não tem Efeito, Reversível?, Argumentos com efeito externo ou Usada por, ou o tem vazio, entre chaves ou só com traço, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o campo. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-002.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-002.log` |
| AT-003 | **If** `Reversível?` não é `sim` nem `não`, ou é `não` e a `Alternativa só leitura` ou a `Confirmação humana` falta ou está vazia, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-003.sabotagem.log` |
| AT-004 | **If** um item de `Argumentos com efeito externo` não traz a validação em código (forma `` `argumento`: validação ``, itens separados por `;`, ou a palavra `nenhum`), **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o argumento. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-004.sabotagem.log` |
| AT-005 | **If** `Usada por` cita um número que não é linha `one-shot` nem `loop` do inventário, **then** o `design-lint.py` **shall** sair 1 nomeando a ferramenta e o número. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-005.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-005.log` |
| AT-006 | O `design-lint.py` **shall continue to** dar o mesmo exit e as mesmas faltas para DESIGN sem linha `ferramenta` (sem a seção de prompts, só com `one-shot` e `loop`, e os DESIGNs de `sdd/features/`), e a contar linhas e blocos juntos (uma linha de ferramenta sem bloco é falta). | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-006.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-006.log` |
| AT-007 | O molde do inventário, a regra `<tools>` e a integração do prompt-builder, a `sdd-design` e a `sdd-build` (nos dois modos), a S20 da `sdd-seguranca` e a `sdd-loop-builder` **shall** trazer o Tipo `ferramenta` e as frases do contrato, conferidos por teste de texto com um mutante que tira a frase. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-007.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-007.log` |
| AT-008 | O pacote **shall** manter a suíte inteira verde, com o gerador do starter verde (troca em `scripts/starter/trocas/` para texto que só vale no Open), todo arquivo novo no `MANIFEST.txt` e as skills dentro do teto de 500 linhas. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-008.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-008.log` |
| AT-009 | A `sdd-build` (nos dois modos) **shall** exigir, para cada ferramenta com `Reversível?` = `não`, um teste em que a chamada vinda da IA sem a confirmação humana não executa a ação, e o contrato **shall** dizer que a confirmação é do código, não do prompt. | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.antes.log` | true | `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.log`, `evidence/F23A1_CONTRATO_FERRAMENTA/AT-009.sabotagem.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 em 5ab9890 · `evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r7.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| lint sobre os DESIGNs existentes | mesmo exit e mesmas faltas | iguais ao lint de `e33e5a0` (AT-006) | ✅ |

---

## Decidi sozinho

| Decisão | Opções | Escolha e motivo | Reversível |
|---|---|---|---|
| fatiamento do Grupo A | S1 = A1+A2 / S2 = A3+A4 · tudo junto · 4 fatias | S1 e S2 (recomendado da INVESTIGAÇÃO): a S1 não depende da S2 | sim |
| só linhas `ferramenta` são conferidas | avisar prompt sem linha de ferramenta · só conferir as linhas | só as linhas (DEFINE, edge cases): achar "ferramenta" no texto dá aviso falso | sim (YAGNI) |
| modo web só em texto | lint no modo web · só texto | só texto: o aluno do starter não tem `design-lint.py` | sim |
| `nenhum: só lê` vale | exigir só a palavra · aceitar texto depois | aceitar (DESIGN, Pattern 3); o auditor pediu o contrário nas rodadas 1 e 2 e foi rebatido | sim |
| a ferramenta que só lê também entra no inventário | só a que muda algo · toda ferramenta que a IA chama | toda (DEFINE); a rodada 2 pegou o molde dizendo o contrário | sim |
| comparação com o lint de antes só onde há `.git` | embutir o lint antigo no pacote · golden da fixture + comparação por git | golden da fixture roda no gate; a comparação com `sdd/features` roda onde há `.git` (a pasta não existe no pacote do gate) | sim |
| 4ª revisão (conferência) passou do limite de 3 rodadas | parar e perguntar · aplicar e seguir · dispensar | a 4ª foi a conferência exigida pela release sobre a versão final; seus achados foram aplicados com teste, sem 5ª revisão: a decisão de publicar sem revisão da última delta fica para o Roberto | sim |
| pins de versão dos testes | pular os testes · subir os pins | subir os pins (mais seguro: o teste continua conferindo a versão) | sim |
| `test_f41_s3_custo_no_quadro` pula só o `check-ignore` sem `.git` | pular o teste todo · pular o trecho que precisa do git | pular só o trecho (os asserts de `.gitattributes` seguem rodando) | sim |
| drive sem commit do PROGRESS | commitar o PROGRESS · deixar fora | fora (`sdd/reports/progress/` e `sdd/traces/` ficam sem commit, como nas outras frentes) | sim |

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [ ] Pronto para a `sdd-release` — depende da decisão do Roberto sobre a revisão da última delta (ver Decidi sozinho)

---

## Next Step

**If Complete:** `sdd-release` — contrato de ferramenta (A1+A2 da F23), com a 10ª geração do starter a decidir pelo Roberto.


