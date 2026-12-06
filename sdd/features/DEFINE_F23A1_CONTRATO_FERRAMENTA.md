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
