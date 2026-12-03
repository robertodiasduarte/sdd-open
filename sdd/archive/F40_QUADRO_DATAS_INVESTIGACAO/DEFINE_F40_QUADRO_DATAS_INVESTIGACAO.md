# DEFINE: F40 — Datas da frente e investigação inicial no quadro

> O `quadro --json` (e o `estado --json`) ganha, por frente, `cadastro`, `conclusao` e `investigacao`, derivados do
> git; a investigação inicial mora em `sdd/investigacoes/<ID>.md` e muda só pelo gravador. Decisões em
> `sdd/features/BRAINSTORM_F40_QUADRO_DATAS_INVESTIGACAO.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F40_QUADRO_DATAS_INVESTIGACAO |
| **Date** | 2026-12-03 |
| **Author** | define-agent (decisões de produto do dono do projeto; o resto delegado) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O quadro de uma frente não diz desde quando ela está na fila, quando acabou, nem se houve investigação antes de
começar; a investigação feita antes de abrir a frente não tem lugar permanente no repositório.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que mantém a fila | inclui frentes pela `sdd-roadmap` | a pesquisa feita antes de começar se perde |
| Quem vê o quadro publicado | o aluno ou o mentor, na plataforma | não vê há quanto tempo a frente espera nem quando acabou |
| Plataforma que recebe o JSON | consumidor do `quadro --json` | precisa de datas no molde e de nenhum caminho |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `estado --json` e `quadro --json`: cada frente traz `cadastro`, `conclusao` e `investigacao`, sempre presentes (`null` sem o dado); `formato` continua 1; nenhuma chave antiga muda |
| **MUST** | `cadastro`: `AAAA-MM-DD` do commit mais antigo da padrão cuja mudança na fila tem o título `## <ID> ` (ou `## <ID>` no fim da linha); renomear a frente não muda; frente só no ensaio (`--fila`) ⇒ `null` |
| **MUST** | `conclusao`: só com estado derivado `encerrada` — a data da `decisao` (encerrada ou descartada); sem decisão, a data do ledger `shipado` mais recente; aberta ou sem começar ⇒ `null` |
| **MUST** | `investigacao`: `{"data": "AAAA-MM-DD"}` do commit que criou `sdd/investigacoes/<ID>.md` na padrão, ou `null`; nunca o caminho nem o conteúdo no JSON |
| **MUST** | A investigação não é documento de fase: frente só com ela continua "sem começar" |
| **MUST** | `roadmap-gravar.sh`: `incluir … --investigacao <arquivo>` (no mesmo commit da fila e da ficha) e o verbo `investigacao <ID> --de <arquivo>` (só ela); texto em UTF-8, não vazio, sem byte nulo, até 100 KB; mesmo protocolo de OK, push sem força e parada (20) se ela mudou no remoto entre tentativas |
| **MUST** | `lint` avisa (sem reprovar) investigação sem frente na fila |
| **SHOULD** | Skill `sdd-roadmap` (modo Incluir) pergunta uma vez pela investigação inicial e avisa: sem dado pessoal de terceiros; num repositório público o texto fica visível |
| **SHOULD** | Docs `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` com as 3 chaves, o verbo e a convenção |

---

## Success Criteria

- [ ] 0 ocorrências do caminho `sdd/investigacoes` e do texto da investigação no JSON (marcador único no teste).
- [ ] As chaves antigas do JSON iguais às do leitor de `origin/main` na mesma fila.
- [ ] 1 commit só para `incluir --ficha --investigacao` (3 arquivos) e para `investigacao --de` (1 arquivo).
- [ ] Suítes da F33 e da F38 verdes; a suíte inteira verde no piso (Python 3.9, bash 3.2).

---

## Acceptance Tests

| ID | Scenario (EARS) | Gate |
|----|-----------------|------|
| AT-001 | **When** uma frente entra na fila num commit, `quadro --json` e `estado --json` **shall** trazer `cadastro` com a data desse commit, mesmo depois de a frente ser renomeada, sem confundir `## F3 ` com `## F30 `; **where** a frente só existe no ensaio, **shall** trazer `null` | test |
| AT-002 | **While** a frente está encerrada, o JSON **shall** trazer `conclusao` com a data da `decisao` (encerrada ou descartada) ou, sem decisão, a do ledger `shipado` mais recente; **while** ela está aberta (mesmo com uma fatia shipada) ou sem começar, **shall** trazer `null` | test |
| AT-003 | **Where** existe `sdd/investigacoes/<ID>.md` na padrão, o JSON **shall** trazer `investigacao: {"data": <commit que criou o arquivo>}` e **shall not** trazer o caminho nem o texto; a frente **shall continue to** dar "sem começar" se só tem a investigação | test |
| AT-004 | **When** o gravador roda `incluir … --ficha <a> --investigacao <b> --push`, ele **shall** criar um commit só com a fila, a ficha e a investigação; **if** a investigação já existe na padrão, **then** **shall** recusar (2) sem commit | test |
| AT-005 | **When** roda `investigacao <ID> --de <arq> --push`, **shall** criar um commit só com ela (repetir ⇒ 10); **if** o arquivo está vazio, passa de 100 KB ou tem byte nulo, ou a frente não existe, **then** **shall** recusar (2); fora de UTF-8 ou sem `--de` ⇒ 64; nada enviado | test |
| AT-006 | **If** a investigação da frente mudou na padrão entre a 1ª e a 2ª tentativa de envio, **then** o gravador **shall** parar (20) sem sobrescrever | test |
| AT-007 | **If** há `sdd/investigacoes/<ID>.md` sem frente `<ID>` na fila, **then** o `lint` **shall** sair 0 com um aviso que cita o arquivo | test |
| AT-008 | The system **shall continue to** dar, na mesma fila, as chaves antigas do JSON com os mesmos valores do leitor de `origin/main` e o mesmo topo do documento; só entram chaves novas | test |
| AT-009 | **When** o aluno inclui uma frente pela `sdd-roadmap`, a skill **shall** trazer a pergunta da investigação inicial, os comandos `--investigacao` e `investigacao <ID> --de` e o aviso de dado pessoal; as docs EN e PT **shall** citar as 3 chaves e `sdd/investigacoes/` | test |

Considerados: **While** (AT-002); **If–Then** (AT-004 a AT-007); **Where** (AT-001, AT-003); **shall continue to**
(AT-003, AT-008).

---

## Clarifications

### Session 2026-12-03

- [x] (dados) Data de commit ou de autor? → commit date (`%ci`, 10 primeiros caracteres; o git 2.20 não tem `%cs`), no fuso do commit (delegada)
- [x] (dados) Data da investigação quando o arquivo é trocado? → a do commit que o criou (`--diff-filter=A`), a primeira (delegada)
- [x] (restrições) Teto da investigação? → 100 KB de texto; o detalhe bruto fica fora do repositório (delegada)
- [x] (escopo) Mostrar as datas no texto do `estado`? → não (YAGNI; o consumidor é o JSON) (delegada; o dono permitiu "se couber")
- [x] (escopo) A investigação substitui o `INVESTIGACAO_<F>.md` da `sdd-investigar`? → não: aquela é por feature e temporária; esta é por frente e permanente (dono do projeto)

### Session 2026-12-03 (governança)

- [x] (governança) REVISADO — revisor fresco (Codex, contexto novo): 0 lacunas, 1 coberto, 19 N.A., 0 na 2ª camada; fronteira conferida (só o relatório mudou) (`sdd/reviews/GOVERNANCA_REVIEW_F40_QUADRO_DATAS_INVESTIGACAO.md`)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros (a investigação é texto livre; pode ter dado que não deve sair)
- [x] (segurança) S-privacidade aplicado → AT-003 (só a data sai; caminho e conteúdo nunca) e AT-009 (aviso na skill)

### Desempenho

- [x] (desempenho) N.A. — sem banco; um `git log -G` por frente e um por investigação, sobre a padrão

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f40_quadro_datas_investigacao.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f40_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f38_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT é uma classe `AT0NN_*` em `tests/test_f40_quadro_datas_investigacao.py`, com remoto
temporário (base da F38). **Baseline vermelho:** cada classe roda contra o `roadmap.sh`/`roadmap-gravar.sh` de
`origin/main` e falha, menos o AT-008 (contrato que fica, verde nos dois lados).

---

## Out of Scope

- O lado da plataforma (painel, banco, prompt de retomada gerado lá).
- Data de início; conteúdo ou resumo da investigação no JSON; datas no texto do `estado`.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Exemplos e fixtures inventados (loja, blog) | testes e docs |
| Technical | bash 3.2, Python 3.9 stdlib, git 2.20; o gravador continua sem tocar em pasta de trabalho | AT-004, AT-005 |
| Contrato | `formato: 1`; só acréscimo de chave (K2 da F33S3: nada de caminho no JSON) | AT-003, AT-008 |
| Versão | `sdd-roadmap` 1.3.0; versão nova do Open (minor, v2.39.0) | `check-versions.py` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap.sh`, `sdd/bin/roadmap-gravar.sh`, `.agents/skills/sdd-roadmap/SKILL.md`, `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `tests/test_f40_quadro_datas_investigacao.py`, `tests/test_f38_ficha_da_frente.py` (AT-009 dela aceita as chaves novas) | abordagem A |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | — |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — o leitor e o gravador foram lidos nas partes que mudam (derivação, JSON, lint, documentos do gravador); o contrato que fica está no AT-008 | — |
| **Governança** | GOVERNANCA_REVIEW_F40_QUADRO_DATAS_INVESTIGACAO.md — 0 lacunas · 1 coberto · 19 N.A. | revisor fresco, 2026-12-03 |
| **Segurança** | 1 aplicado (privacidade: só a data sai) · 0 recusados · 0 adiados | gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-03 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O consumidor do JSON ignora chave nova (a plataforma conhecida valida só `formato: 1` e as chaves que usa) | consumidor estrito recusaria | [x] a F38 acrescentou 3 chaves e a plataforma seguiu recebendo |
| A-002 | `git log -G` usa expressão regular estendida (`( |$)`) | o cadastro sairia null | [x] AT-001 verde |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | três perguntas do quadro |
| Users | 3 | três leitores |
| Goals | 3 | decisões fechadas pelo dono |
| Success | 3 | marcadores e contagens |
| Scope | 2 | o texto da pergunta da skill só se julga lendo |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-03 | define-agent | AT-001 a AT-009 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md`. UX review: interface de terminal e
pergunta da skill; os critérios de fala estão no AT-009.
