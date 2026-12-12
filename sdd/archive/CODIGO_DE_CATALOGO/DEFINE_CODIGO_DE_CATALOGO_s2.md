# DEFINE: F59 — Código de catálogo (s2: o código da feature e da fatia)

> A feature ganha o código `F<n>.<k>`, a posição k (a partir de 1) dela na linha `features` da frente `F<n>`, e a
> fatia, `F<n>.<k>/s<m>`. A fila não muda: o código sai da posição, por um verbo novo do leitor
> (`roadmap.sh codigo`). O DEFINE e o ledger da release gravam o código, o `quadro --json` e o `estado --json` o
> mostram (só acréscimo) e o lint avisa quando o código gravado não bate com a posição. Escopo fixado na seção
> "Fatia s2" de `DEFINE_CODIGO_DE_CATALOGO.md` (s1 publicada na v2.48.0).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s2) |
| **Date** | 2026-12-11 |
| **Author** | define-agent (escopo das decisões D1 a D8 e da s1; ledger antigo decidido pelo Roberto em 2026-12-11) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Depois da s1, a frente tem endereço curto (`F59`), mas a feature e a fatia não: o aluno cita "a CODIGO_DE_CATALOGO
s2", e a plataforma guarda os eventos da fatia sem saber de qual feature da frente ela é. Uma frente com 3 features
publica `s1` três vezes, e o `fatias` do `quadro --json` não diz qual `s1` é de qual feature.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que conduz a frente | define, constrói e publica as features dela | cita a feature pelo nome longo; não sabe dizer "a F59.2" |
| Mentor e plataforma de ensino | leem o quadro publicado | as fatias de features diferentes da mesma frente se confundem (`s1`, `s1`, `s1`) |
| Agente nas skills de fase | mostra o Status e grava DEFINE e ledger | não tem de onde ler o código; inventaria um |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `roadmap.sh codigo <FEATURE>` imprime `CODIGO: F<n>.<k>` (k = posição da feature, a partir de 1, na linha `features` da frente `F<n>`) e sai 0; com o sufixo de fatia (`<FEATURE>_s<m>`, como `DEFINE_X_s2.md`), imprime `CODIGO: F<n>.<k>/s<m>` |
| **MUST** | Sem código possível, o verbo não inventa: feature fora da fila, ou frente com ID em texto ⇒ exit 10 sem linha `CODIGO:`; sem fila ⇒ 11 |
| **MUST** | `quadro --json` e `estado --json`: só acréscimo — cada frente ganha a chave com o código de cada feature (nulo na frente de ID em texto) e cada item de `fatias` ganha o código da fatia; as chaves e os valores que já existem ficam iguais e `formato` continua 1 |
| **MUST** | Ledger antigo sem `feature_codigo` e DEFINE antigo sem a linha `Código` continuam válidos e sem aviso; ledger não se edita (decisão do Roberto, 2026-12-11) |
| **SHOULD** | `lint` avisa, sem reprovar, quando o código gravado (linha `Código` do DEFINE, `feature_codigo` do ledger) difere do código da posição atual, citando o arquivo; a feature em duas frentes continua erro (código duplo impossível) |
| **SHOULD** | Molde do DEFINE com a linha `Código`; `sdd-define` a preenche pelo verbo; `sdd-release` e `references/ledger.md` gravam `feature_codigo` quando o verbo sai 0 |
| **SHOULD** | Status das skills de fase (`sdd-define`, `sdd-design`, `sdd-build`, `sdd-release`) termina com o código da fatia quando o verbo sai 0 (`· F59.1/s2`); sem código, nada muda |
| **SHOULD** | Docs `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` com o verbo e a regra da posição |

---

## Success Criteria

- [ ] Numa fila com 3 features na frente `F7`, os 3 códigos são `F7.1`, `F7.2`, `F7.3`, e `X_s2` dá `F7.2/s2` para a 2ª.
- [ ] 0 chaves removidas ou com valor mudado no `quadro --json` e no `estado --json`, comparados ao leitor de `origin/main` na mesma fila.
- [ ] 0 avisos novos do `lint` na fila deste repositório (39 features, nenhuma com código gravado divergente) e nos ledgers antigos.
- [ ] Suítes da F33, F38, F40 e F59 verdes; suíte inteira verde no piso (Python 3.9, bash 3.2, git 2.20).

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** roda `roadmap.sh codigo <FEATURE>` para uma feature da linha `features` da frente `F<n>`, o leitor **shall** imprimir `CODIGO: F<n>.<k>`, com k a posição dela a partir de 1, e sair 0; **when** o nome traz o sufixo `_s<m>` e a feature sem ele está na fila, **shall** imprimir `CODIGO: F<n>.<k>/s<m>` | test |
| AT-002 | Unwanted | **If** a feature não está na fila, ou a frente dela tem ID em texto, **then** o verbo **shall** sair 10 sem linha `CODIGO:`; **if** o projeto não tem fila, **then** **shall** sair 11; nome fora do molde ⇒ 64 | test |
| AT-003 | Event-driven | **When** roda `quadro --json` ou `estado --json`, cada frente **shall** trazer o código de cada feature (nulo na frente de ID em texto) e cada item de `fatias` o código da fatia (`F<n>.<k>/s<m>`, nulo sem código); as demais chaves e valores **shall** ser iguais aos do leitor de `origin/main` na mesma fila, com `formato` 1 | test |
| AT-004 | Unwanted | **If** a linha `Código` de um DEFINE (em `sdd/features/` ou `sdd/archive/`) ou o `feature_codigo` de um ledger (`sdd/releases/`) difere do código da posição atual, **then** o `lint` **shall** sair 0 com um aviso que cita o arquivo, o código gravado e o da posição | test |
| AT-005 | Non-regression | The system **shall continue to** aceitar sem aviso o ledger sem `feature_codigo` e o DEFINE sem a linha `Código`, e a reprovar (2) a feature que aparece em duas frentes ou duas vezes na mesma frente | test |
| AT-006 | Event-driven | **When** o agente grava um DEFINE ou um ledger de release, o molde do DEFINE, a `sdd-define`, a `sdd-release` e o `references/ledger.md` **shall** trazer a linha `Código` e o campo `feature_codigo`, preenchidos pela saída do `roadmap.sh codigo`, e dizer que, sem código (exit ≠ 0), a linha e o campo ficam de fora | test |
| AT-007 | Event-driven | **When** uma skill de fase (`sdd-define`, `sdd-design`, `sdd-build`, `sdd-release`) mostra o Status, ela **shall** trazer a regra de terminar a linha com `· F<n>.<k>/s<m>` lido do verbo, sem mudar o começo da linha (o nome da fase) | test |
| AT-008 | Event-driven | **When** o aluno lê a documentação da fila, as docs EN e PT **shall** citar o verbo `codigo`, a regra da posição e o aviso do lint | test |

Considerados: **While** — N.A.: o verbo só lê a fila buscada, sem estado que dure; **If–Then** — AT-002, AT-004;
**Where** — N.A.: sem chave de configuração (o código existe quando a fila existe); **shall continue to** — AT-005,
e o AT-003 para as chaves que já existem.

---

## Clarifications

### Session 2026-12-11

- [x] (dados) Ledgers antigos sem `feature_codigo` → ficam como estão: válidos, sem aviso, sem preenchimento; o código, quando preciso, sai da posição na fila (Roberto, recomendação aceita); integrado em Goals e no AT-005
- [x] (dados) Feature que aparece em duas frentes → já é erro do leitor (`roadmap.sh`, linha 485: "uma feature pertence a uma frente só"), e o gravador recusa no `incluir` e no `feature`; o código nunca sai duplo; integrado no AT-005 (regra existente, não decisão nova)
- [x] (dados) A posição k muda? → o gravador só acrescenta no fim da linha (`feature <ID> <FEATURE>`); só a edição à mão reordena, e é o que o lint do AT-004 avisa (regra existente)
- [x] (terminologia) Código da fatia de uma fatia com DEFINE próprio → o nome do documento é `<FEATURE>_s<m>` (padrão da F41), e o verbo tira o sufixo para achar a feature (delegada)
- [x] (integrações) Frente com ID em texto → sem código (nulo no JSON, exit 10 no verbo); numerar as antigas é outra frente (s1, Out of Scope) (delegada)
- [x] (UX) Onde o código entra no Status → no fim da linha, porque a regra "começa pelo nome da fase" é conferida por teste (`tests/test_conversa.py`) (delegada)

### Session 2026-12-11 (governança)

- [x] (governança) NA — revisor fresco (subagente, contexto novo): só o código de catálogo derivado da fila (CLI, JSON, lint, moldes de skill), sem dinheiro, lançamento, nota fiscal, tributo, folha ou dado pessoal; fronteira conferida (nada mudou)

### Segurança

- [x] (segurança) N.A. — sem login, rota pública, dado de terceiros, upload, IA ou banco; o JSON publicado ganha só códigos derivados da fila, que já é publicada

### Desempenho

- [x] (desempenho) N.A. — sem banco; o lint lê os DEFINEs e os ledgers do repositório (dezenas de arquivos)

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f59s2_codigo_da_feature.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f59*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f40_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f38_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT é uma classe `AT0NN_*` em `tests/test_f59s2_codigo_da_feature.py`, com remoto
temporário (base da F33 S2/F40). O AT-003 compara o JSON com o do leitor de `origin/main` (`git show`), como o AT-007
da s1. **Baseline vermelho:** cada classe roda contra o `roadmap.sh`, o molde e as skills de `origin/main` e falha,
menos o AT-005 (contrato que fica, verde nos dois lados).

---

## Out of Scope

- Preencher `feature_codigo` nos ledgers antigos ou a linha `Código` nos DEFINEs antigos (decisão do Roberto: o passado não muda).
- Numerar frentes antigas com ID em texto (outra frente).
- Sigla do projeto no código (D7: a plataforma monta `<projeto>/F59.1/s2`).
- Código na linha do bloco `## Publicado` da ficha e no `CUSTO_FRENTE_<ID>.md`.
- O lado da plataforma (mostrar o código, guardar a fatia com a feature): frente própria.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Exemplos e fixtures inventados (loja, blog); nada de projeto real | testes e docs |
| Technical | bash 3.2, Python 3.9 stdlib, git 2.20 | todos |
| Contrato | `formato: 1`; nenhuma chave nova na fila; o JSON só ganha chave; o leitor de pacote velho continua lendo tudo | AT-003, AT-005 |
| Contrato | Status começa pelo nome da fase (`tests/test_conversa.py`) | AT-007 |
| Versão | Versão nova do Open (minor); skills tocadas com versão nova, pinos de versão dos testes atualizados | `check-versions.py` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap.sh` (verbo `codigo`, JSON, lint), `sdd/templates/DEFINE_TEMPLATE.md`, `.agents/skills/sdd-define/`, `.agents/skills/sdd-design/`, `.agents/skills/sdd-build/`, `.agents/skills/sdd-release/` (com `references/ledger.md`), `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `MANIFEST.txt`, `tests/test_f59s2_codigo_da_feature.py`, `tests/test_f33s3_roadmap_quadro.py` (conjunto de chaves) | o leitor é a única fonte do código |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/`; a `sdd-kb` cria uma base |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | muda texto de skill (instrução ao agente), não prompt que roda em produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — a investigação inicial da frente (`sdd/investigacoes/F59.md`) e o build da s1 cobrem o leitor; relidos nesta sessão: a leitura de `features` (`roadmap.sh`, linhas 406–412), a regra da feature única (linha 485) e o `documento()` do JSON (linhas 1086–1110) | — |
| **Governança** | N.A. — sem dinheiro, tributo, folha ou dado pessoal: só códigos lidos da fila | revisor fresco, 2026-12-11 |
| **Segurança** | N.A. — sem login, rota pública, dado de terceiros, upload, IA ou banco | 2026-12-11 |
| **Desempenho** | N.A. — sem banco | 2026-12-11 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O gravador só acrescenta features no fim da linha; nenhum verbo remove ou reordena | código mudaria sem edição à mão; o lint do AT-004 avisa | [x] usage do `roadmap-gravar.sh` |
| A-002 | Nenhum nome de feature da fila termina em `_s<m>` | o verbo leria a fatia errada; o Design confere a feature com o nome inteiro primeiro | [x] fila deste repositório, 2026-12-11 |
| A-003 | A plataforma aceita chave nova no JSON do quadro | a publicação quebraria; mitigado por ser só acréscimo, como a F40 | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | `s1` repetido por feature na mesma frente |
| Users | 3 | três leitores |
| Goals | 3 | escopo fixado na s1 e as duas dúvidas resolvidas |
| Success | 3 | contagens e comparação com `origin/main` |
| Scope | 2 | nome das chaves do JSON fica para o Design |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-11 | define-agent | AT-001 a AT-008 (s2) |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CODIGO_DE_CATALOGO_s2.md`. UX review pulado: interface de terminal e
texto de skill; o que o aluno vê (código no Status) está no AT-007.
