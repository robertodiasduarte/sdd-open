# DEFINE: HOTFIX_REPORT_LINT_ARQUIVO — o report-lint acha a família arquivada (F82)

> Depois que a `sdd-release` arquiva uma feature (item 15: a família vai para `sdd/archive/{F}/`), uma release
> seguinte da mesma feature para no `report-lint.py`, que só procura em `sdd/features/` e `sdd/reviews/`. Este conserto
> faz o lint procurar também na pasta arquivada da própria feature. Origem: issue #50 do sdd-open, com patch e testes
> de @pauloferreiracontabil, reimplementados aqui com atribuição (CONTRIBUTING.md).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_REPORT_LINT_ARQUIVO (frente F82) |
| **Código** | F82.1 |
| **Date** | 2026-12-19 |
| **Author** | define-agent (frente delegada; só decisão crítica vai ao Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

O item 15 da `sdd-release` move DEFINE, DESIGN, BUILD_REPORT, AVALIACAO_* e revisões da feature publicada para
`sdd/archive/{F}/`. O `sdd/bin/report-lint.py` procura o DEFINE e o DESIGN só em `sdd/features/` e as avaliações só em
`sdd/reviews/`. Quando o BUILD_REPORT cita o veredito do avaliador com o arquivo `AVALIACAO_{F}_*.md` e esse arquivo
foi para o arquivo, o lint sai 1 com `[evidência] Veredito do avaliador ... sem AVALIACAO` e `[avaliação ausente]`, e a
release trata `report-lint ≠ 0` como bloqueio sem dispensa: a feature arquivada não publica de novo (conserto ou fatia
posterior). Medido em 19/12/2026 no main v2.61.0: das 35 features arquivadas com BUILD_REPORT, 3 saem 1
(`UPGRADE_PROJETO_ATRASADO`, `AVISO_ASSINATURA_CODIGO_FONTE`, `CHAVE_SEM_ECO_E_TESTES_DE_DATA`). Relatório com
`avaliador: N.A.` passa. O `trilha.sh` e o `verify-gate.sh` já aceitam o DEFINE arquivado.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica um conserto ou uma fatia de feature já arquivada | roda a `sdd-release` | a release para no report-lint sem saída: o bloqueio não tem dispensa |
| Contribuidor externo (autor da issue #50) | usa o pacote num projeto próprio | o mesmo defeito na cópia instalada |
| Quem mantém o pacote | publica versões | precisa de teste que segure o arquivamento contra regressão |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O report-lint procura também em `sdd/archive/{F}/` e na pasta do nome sem o sufixo `_S<n>`, nos 4 pontos: DEFINE (`define_gate_kind`, `ats_do_define`), DESIGN (`design_da_feature`, `camadas_do_design`), avaliação citada (`evidence_ok`, veredito em `check`) e prova de existência (`prova_avaliacao`) |
| **MUST** | A pasta arquivada de outra feature (`sdd/archive/OUTRA/`) não conta |
| **MUST** | As mensagens continuam mandando gravar em `sdd/reviews/` |
| **MUST** | As 3 features arquivadas que reprovam hoje saem VERDE |
| **MUST** | Os outros 13 scripts de `sdd/bin` que citam `sdd/features` ou `sdd/reviews` são conferidos; o que quebrar uma 2ª release de feature arquivada entra aqui com teste; o resto fica listado, com o motivo |
| **MUST** | Crédito a @pauloferreiracontabil no commit e nas notas da versão |

---

## Regras

- **Pastas da feature.** Para a feature `F`, o lint olha, nesta ordem: a pasta de trabalho (`sdd/features` ou
  `sdd/reviews`), `sdd/archive/F/` e `sdd/archive/<base>/`, com `<base>` = `F` sem o sufixo `_S<n>[letra]` (a mesma
  expressão que o lint já usa para o DEFINE da fatia). Só essas.
- **Prova pelo nome.** A existência da avaliação continua provada pelo nome do arquivo (`AVALIACAO_{F}_<AAAAMMDD>…md`,
  não vazio, não ignorado pelo git). Com a correção, a avaliação arquivada da release anterior vale para a release nova
  da mesma feature — como já acontece hoje com as avaliações que ficam em `sdd/reviews/`. **Limitação conhecida**,
  registrada; a regra não muda nesta frente.
- **Mensagens.** O texto de violação continua dizendo `sdd/reviews/` (é lá que a avaliação nova deve ser gravada).

---

## Success Criteria

- [ ] `python3 sdd/bin/report-lint.py sdd/archive/<F>/BUILD_REPORT_<F>.md` sai 0 nas 3 features (hoje sai 1)
- [ ] Os 5 casos de `tests/test_report_lint_arquivo.py` da issue passam; 3 deles falham sem a correção do lint
- [ ] Os testes do report-lint (`test_*report_lint*.py`) passam; 0 regressões na suíte inteira
- [ ] Os 13 scripts listados em `## Raio` do DESIGN com veredito (quebra / não quebra) e o motivo

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o report-lint confere um BUILD_REPORT da feature `F` cuja avaliação `AVALIACAO_F_<AAAAMMDD-HHMM>.md` está só em `sdd/archive/F/` (ou em `sdd/archive/<base>/`, para `F` = `<base>_S<n>`), the system **shall** aceitá-la como prova de existência e como evidência citada (na tabela e no veredito, inclusive citada pelo caminho `sdd/reviews/<nome>`) e sair 0 | test |
| AT-002 | Event-driven | **When** o DEFINE ou o DESIGN da feature `F` está só em `sdd/archive/F/` (ou em `sdd/archive/<base>/`), the system **shall** ler dele o `kind` do Verify Gate (recibo humano aceito só com `manual-ux`), os ATs e a contagem de camadas, como leria em `sdd/features/` | test |
| AT-003 | Unwanted | **If** a avaliação ou o DEFINE com o nome da feature `F` está só na pasta arquivada de outra feature (`sdd/archive/OUTRA/`), **then** the system **shall** ignorá-lo: sair 1 com `[avaliação ausente]`, com a mensagem mandando gravar em `sdd/reviews/` (e, para o DEFINE, tratar o recibo humano como sem DEFINE localizável, com o aviso de hoje, sem ler o `kind` do DEFINE alheio) | test |
| AT-004 | Event-driven | **When** o report-lint roda sobre `sdd/archive/<F>/BUILD_REPORT_<F>.md` para `UPGRADE_PROJETO_ATRASADO`, `AVISO_ASSINATURA_CODIGO_FONTE` e `CHAVE_SEM_ECO_E_TESTES_DE_DATA`, the system **shall** sair 0 nas 3 | test |
| AT-005 | Ubiquitous | The system **shall continue to** reprovar o BUILD_REPORT sem avaliação em nenhuma das pastas da feature (`[avaliação ausente]`, exit 1) e passar, sem mudar o que conferem, os testes existentes do report-lint (`test_report_lint*.py`, `test_f30_report_lint.py`) e a suíte inteira | test |
| AT-006 | Ubiquitous | The system **shall** ter, no `## Raio` do DESIGN, cada um dos 13 scripts (`adversarial-review.sh`, `avaliador-guard.sh`, `cartao.sh`, `contexto-lint.sh`, `custo-feature.sh`, `docs-extract-decisions.sh`, `eval-revisores.sh`, `investigacao-lint.sh`, `ledger-revisao-lint.sh`, `sdd-drive.sh`, `sdd-fluxo.sh`, `docs-varredura.py`, `kb-dominios.py`) com o veredito e o motivo; um que quebre a 2ª release entra no build com teste | test |

N.A. considerados: **While** — nenhum estado contínuo (o lint roda e termina). **Where** — sem variação por
configuração ou plataforma (as pastas são fixas no lint, como `sdd/features` e `sdd/reviews` hoje).

---

## Clarifications

### Session 2026-12-19

- [x] (escopo) Correção = o patch da issue #50, reimplementado nesta frente com crédito ao autor (Roberto, no prompt da frente)
- [x] (escopo) Avaliação arquivada da release anterior vale para a release nova: limitação conhecida, registrada; a regra não muda (Roberto, no prompt da frente)
- [x] (escopo) Os 13 scripts: conferir cada um; o que quebrar entra com teste, o resto vai listado com o motivo (Roberto, no prompt da frente)
- [x] (dados) Sufixo de fatia: a mesma expressão que o lint já usa (`_S<n>` com letra opcional, maiúsculo). Fatias com `_s<n>` minúsculo continuam acháveis pela pasta do nome inteiro; o lint não passa a tirar o sufixo minúsculo (agente: mudar a expressão mexeria também no DEFINE de `sdd/features/`, fora do defeito)
- [x] (terminologia) "arquivo" = `sdd/archive/`, a pasta do item 15 da `sdd-release` (agente)

### Session 2026-12-19 (governança)

- [x] (governança) revisor fresco: N.A. — só muda as pastas em que um script local de lint procura arquivos do repositório; sem dinheiro, tributo, folha nem dado pessoal (o @ do autor da issue é crédito público, não dado tratado)

### Segurança

- [x] (segurança) N.A. — script local de leitura de arquivos do próprio repositório; sem login, rota pública, banco, envio de arquivo nem chamada paga

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_report_lint_arquivo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && for s in adversarial-review.sh avaliador-guard.sh cartao.sh contexto-lint.sh custo-feature.sh docs-extract-decisions.sh eval-revisores.sh investigacao-lint.sh ledger-revisao-lint.sh sdd-drive.sh sdd-fluxo.sh docs-varredura.py kb-dominios.py; do grep -q '^| .'$s'. |' sdd/features/DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md || exit 1; done && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*report_lint*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** AT-001 a AT-005 têm métodos em `tests/test_report_lint_arquivo.py` (os 5 casos da issue, mais
fatia em `sdd/archive/<base>/`, DESIGN arquivado, DEFINE de outra feature e as 3 features reais do repositório,
rodadas pelo report-lint na raiz do clone). AT-005 é também o padrão `test_*.py` do mesmo `cmd`. AT-006 é o laço
`grep` do `cmd` sobre as linhas `| \`<script>\` |` do `## Raio` do DESIGN.

**Baseline vermelho:** antes do Build, `tests/test_report_lint_arquivo.py` não existe e o `cmd` sai ≠ 0 no 1º termo;
com o arquivo e sem a correção do lint, os casos de AT-001, AT-002 e AT-004 falham (medido: 3 dos 5 casos da issue, e as
3 features reais saem 1). AT-003 e AT-005 já passam na árvore de hoje: travam o comportamento, e o mutante do Build
(aceitar qualquer pasta de `sdd/archive/`) derruba o AT-003.

---

## Out of Scope

- Mudar o que a `sdd-release` arquiva ou quando arquiva
- Exigir avaliação nova a cada release (a prova pelo nome fica como está)
- Tirar o sufixo `_s<n>` minúsculo do nome da feature
- Gerar o sdd-starter e atualizar o repositório Wordpress
- Comentar ou fechar a issue #50 (o texto da resposta vai ao Roberto)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9 stdlib; Windows pela `sdd/bin/lib/python.sh` | sem dependência nova |
| Atribuição | CONTRIBUTING.md: contribuição aceita é reimplementada, com crédito no commit e nas notas da versão | commit e CHANGELOG citam @pauloferreiracontabil e a issue #50 sem palavra que a feche |
| Testes | Fixture em `Sandbox` de `tests/apoio.py`; as 3 features reais pela raiz do clone | AT-004 |
| Paralelo | A F81 (RULE_MAP da sdd-kb) muda versão e changelog ao mesmo tempo | antes da release, trazer o origin/main e refazer os gates |
| Versão | O pacote sobe um patch (a próxima livre, conferida na hora pelo `check-versions.py`) | gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/report-lint.py`; `tests/test_report_lint_arquivo.py` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | script de lint; não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — investigação feita em 19/12/2026 fora da frente (defeito reproduzido no main v2.61.0, alcance medido nas 35 features arquivadas, patch da issue aplicado e testado), resumida no prompt da frente | — |
| **Governança** | N.A. — só muda onde o report-lint procura arquivos do repositório; sem dinheiro, tributo, folha ou dado pessoal | revisor fresco, 2026-12-19 |
| **Segurança** | N.A. — script local de leitura, sem login, rota pública, banco, upload nem chamada paga | 2026-12-19 |
| **Desempenho** | N.A. — sem tabela, migration, consulta nem função de banco | 2026-12-19 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O `report-lint.py` não mudou desde a versão da issue | o patch não aplicaria | [x] `git apply --check` limpo sobre 661b10b |
| A-002 | Nenhum dos 13 scripts bloqueia a 2ª release de feature arquivada | entram no build com teste | [ ] conferido no `## Raio` do DESIGN |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | reproduzido; 3 de 35 medidos |
| Users | 3 | quem publica, contribuidor, mantenedor |
| Goals | 3 | 4 pontos do lint nomeados |
| Success | 3 | exit codes verificáveis |
| Scope | 3 | fora de escopo listado |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há interface; o que muda é onde um script de linha de comando procura arquivos.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-19 | define-agent | AT-003: o DEFINE alheio é ignorado (aviso de recibo sem DEFINE), não recusa o recibo — o que o lint de hoje faz sem DEFINE; apontado pelo executor da tarefa 1 |
| 1.0 | 2026-12-19 | define-agent | AT-001 a AT-006 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md`
