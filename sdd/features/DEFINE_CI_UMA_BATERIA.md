# DEFINE: CI_UMA_BATERIA — uma bateria de testes por publicação (F97)

> Quando o commit enviado à main já leva uma tag vX.Y.Z e a execução dessa tag existe, a execução da main do
> `release.yml` para em verde logo no início; a execução da tag testa e publica. Em qualquer outra situação, a main
> roda tudo, como hoje.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_UMA_BATERIA (frente F97) |
| **Código** | F97.1 |
| **Date** | 2026-12-23 |
| **Author** | define-agent (pipeline autônomo; só decisão crítica vai ao Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

O envio da main e o da tag, no mesmo commit, disparam o `release.yml` duas vezes: duas baterias de 18 máquinas (Linux,
macOS e 16 fatias do Windows) sobre o mesmo código. A segunda só vê que a Release já existe e para. Em 23/12/2026,
quatro publicações somaram oito baterias e uma versão ficou na fila.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem publica o sdd-open | envia a main com a tag | espera na fila de máquinas ocupadas por uma bateria repetida |
| Aluno | instala a versão publicada | a versão demora mais a chegar |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Main com tag vX.Y.Z no commit, e com a execução da tag existindo: nenhum job de teste nem de publicação roda na execução da main, que termina em verde |
| **MUST** | Main sem tag: testa e publica o próximo patch, como hoje |
| **MUST** | A tag roda sempre a bateria completa, seja qual for o resultado do passo de entrada |
| **MUST** | Na dúvida, a main roda tudo: o pior caso é rodar duas vezes, nunca publicar sem teste nem ficar sem Release |
| **MUST** | O job `release` só roda com os três jobs de teste verdes |
| **SHOULD** | A execução da main que parou diz qual execução acompanhar |

---

## Regras

- **Execução da tag, e não só a tag.** Ver a tag no commit não prova que alguém vai publicar: o GitHub não cria o evento
  quando mais de três tags sobem juntas, e a tag criada pelo próprio job `release` (GITHUB_TOKEN) não dispara nada. Por
  isso a main só para quando a execução da tag, no mesmo commit, existe e está na fila, rodando ou terminou em verde.
- **Qual tag.** A maior tag vX.Y.Z do commit, a mesma que o `scripts/next-version.sh` escolheria.
- **Dúvida** = consulta que falhou ou não respondeu, resposta ilegível, tag sem execução, execução de outro commit ou
  de outro evento, execução terminada sem verde, estado desconhecido, ou o próprio passo de entrada quebrado.
- **Pulo em cadeia.** No GitHub, um job pulado ou vermelho faz pular quem vem depois na cadeia. A condição dos jobs de
  teste e do `release` tem de ser explícita: a falha da entrada não pode deixar a tag sem Release.

---

## Success Criteria

- [ ] Envio atômico de main e tag: 18 máquinas de teste por publicação, e não 36
- [ ] Execução da main que para: 1 job executado, em menos de 5 minutos de máquina
- [ ] 0 combinações, entre os resultados possíveis da entrada e dos três testes, em que o `release` roda sem os três verdes
- [ ] 0 combinações em que a tag deixa de rodar algum dos três jobs de teste
- [ ] Prova real: na primeira publicação com o `release.yml` novo que dispare main e tag, uma bateria e a Release no ar

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a execução da main começa num commit cuja maior tag vX.Y.Z tem execução do `release.yml` por push, no mesmo commit, na fila, rodando ou terminada em verde, the system **shall** pular os três jobs de teste e o `release`, terminar sem job vermelho e imprimir um aviso com a tag e o endereço da execução dela | test |
| AT-002 | Event-driven | **When** a execução da main começa num commit sem tag vX.Y.Z (inclusive com tag fora do padrão, como v2.3.0-rc1), the system **shall** rodar os três jobs de teste e, com os três verdes, o `release` | test |
| AT-003 | State-driven | **While** a execução é de uma tag, the system **shall** rodar os três jobs de teste e, com os três verdes, o `release`, com o passo de entrada verde, vermelho ou pulado, e com qualquer saída dele | test |
| AT-004 | Unwanted | **If** há dúvida (consulta que falha, sai do tempo ou devolve resposta ilegível; tag sem execução; execução de outro commit, de outro evento ou terminada sem verde; estado desconhecido; git que falha; job de entrada vermelho ou sem saída), **then** the system **shall** rodar na main os três jobs de teste e, com os três verdes, o `release` | test |
| AT-005 | Unwanted | **If** algum dos três jobs de teste termina vermelho, cancelado ou pulado, **then** the system **shall** não rodar o `release`, na main e na tag | test |
| AT-006 | Unwanted | **If** a execução da tag ainda não aparece na primeira consulta, **then** the system **shall** consultar de novo por no máximo 60 s e, sem achar, rodar tudo | test |
| AT-007 | Non-regression | The system **shall continue to** dar escrita só ao job `release`, manter uma fila por ref sem cancelar, e manter iguais aos de hoje os passos dos jobs de teste e do `release` (versão, pacote, atestado, Release e branch `publicada`) | test |

N.A. considerado: **Where** — sem variação por configuração.

---

## Clarifications

### Session 2026-12-23

- [x] (escopo) A execução que sobra é a da tag; uma bateria por dia foi descartada (Roberto, 23/12/2026)
- [x] (escopo) Main sem tag segue como hoje: testa e publica o próximo patch (Roberto, no prompt da frente)
- [x] (integrações) Como a main enxerga a tag: pelo checkout com `fetch-depth: 0`, que traz as tags, e pela consulta da execução da tag no GitHub (agente: só a tag não prova que haverá Release; ver Regras)
- [x] (edge cases) Execução da tag terminada em vermelho ou cancelada conta como dúvida: a main roda tudo (agente, lado seguro)
- [x] (edge cases) Nova tentativa de uma main que criou a própria tag: a tag não tem execução, então a main roda tudo e completa a publicação (agente, lado seguro)
- [x] (integrações) `deploy-do-sha.sh --branch main` lê a main verde como "no ar". Depois desta frente, numa publicação com tag, a pergunta certa é `--branch vX.Y.Z`: fica escrito no cabeçalho do `release.yml`. Mudar o script é outra frente, porque ele vai no pacote do aluno e serve a qualquer projeto (agente)

### Session 2026-12-23 (governança)

- [x] (governança) revisor fresco: N.A. — só o workflow de testes e publicação; sem dinheiro, tributo, folha nem dado pessoal. O revisor registrou que recebeu também o prompt da frente como contexto; a triagem foi feita pelo arquivo

### Segurança

- [x] (segurança) N.A. — workflow de CI: sem login, rota pública, dado de terceiros, envio de arquivo, IA nem banco. A permissão mínima por job está no AT-007

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration, consulta nem função de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f97_uma_bateria.py && for n in 1 2 3 4 5 6 7; do grep -q 'def test_at00'$n'_' tests/test_f97_uma_bateria.py || { echo sem teste: AT-00$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f97_uma_bateria.py' && SDD_TEST_BASH=/bin/bash SDD_OPEN_CHECK_UPDATES=0 /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 3 --teto-unidade 900"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem ao menos um método `test_at00N_…` em `tests/test_f97_uma_bateria.py`; o laço do `cmd`
reprova se faltar algum. Os testes executam o programa da entrada com um `gh` de mentira num repositório local e
avaliam as condições `if` lidas do próprio `release.yml`, em vez de só procurar texto. O AT-007 inclui também
`tests/test_release_workflow.py`, `tests/test_f51_assinatura.py` e `tests/test_f55_assinatura_instalacao.py`, na suíte.

**Baseline vermelho:** antes do Build, o arquivo de teste não existe e o `cmd` sai diferente de 0 no 1º termo; com o
arquivo e sem a mudança, AT-001, AT-004 e AT-006 falham. AT-002, AT-003, AT-005 e AT-007 travam o que já vale; no Build,
cada um é provado por uma sabotagem do `release.yml` que o derruba.

---

## Out of Scope

- Reaproveitar na tag o resultado de testes da main
- Uma bateria por dia
- Mudar os jobs de teste, os tetos de tempo ou a divisão do Windows
- Mudar o `publish-gate.yml`, que também roda a suíte em cada push na main
- `workflow_dispatch` no `release.yml` (F84) e mudança no `deploy-do-sha.sh`
- Workflows do sdd-starter

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Segurança | escrita só no job `release`; a entrada lê com `contents: read` e `actions: read` | permissão por job |
| Technical | GitHub Actions: pulo em cadeia, e status de job só com função explícita no `if` | condições explícitas |
| Technical | testes rodam em macOS (Python 3.9, bash 3.2), Linux e Windows (Git Bash, cp1252, CRLF) | `apoio.py` e `gh` de mentira que o Windows executa |
| Release | `release.yml`, `scripts/` e `tests/` não estão em `on.push.paths` | esta versão precisa da tag enviada à mão |
| Paralelo | outras frentes publicam ao mesmo tempo | antes do push: fetch, merge e versão acima da maior tag |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.github/workflows/release.yml`; `scripts/`; `tests/` | workflow e programa da entrada |
| **KB Domains** | nenhum | as bases do projeto são contábeis e tributárias |
| **IaC Impact** | Modify existing | workflow de publicação |
| **LLM Prompts** | false | nenhum modelo é chamado |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — diagnóstico na ficha `sdd/frentes/F97.md`; regras do GitHub conferidas na documentação oficial em 2026-12-23 | — |
| **Governança** | N.A. — só o workflow de testes e publicação, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-23 |
| **Segurança** | N.A. — workflow de CI, sem login, rota pública, dado de terceiros, envio de arquivo, IA nem banco | 2026-12-23 |
| **Desempenho** | N.A. — sem banco | 2026-12-23 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-23 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-23 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Mais de três tags no mesmo push não geram evento; tag criada com GITHUB_TOKEN também não | a trava seria só redundante | [x] documentação do GitHub, 2026-12-23 |
| A-002 | Um job pulado ou vermelho faz pular a cadeia seguinte, salvo condição com função de status | a condição explícita seria só redundante | [x] documentação do GitHub e relato na issue 491 do runner |
| A-003 | A execução da tag aparece na lista com `headBranch` igual ao nome da tag | a main rodaria tudo sempre | [x] `gh run list` em 2026-12-23 |
| A-004 | `actions: read` basta para listar as execuções com o token do job | a main rodaria tudo sempre | [ ] prova real na primeira publicação |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | oito baterias para quatro publicações, medidas |
| Users | 3 | quem publica e o aluno |
| Goals | 3 | quatro casos e a trava |
| Success | 3 | contagens verificáveis |
| Scope | 3 | fora de escopo listado |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-23 | define-agent | Versão inicial |
| 1.1 | 2026-12-23 | build-agent | Verify Gate: a suíte inteira roda por módulo, 6 processos ao mesmo tempo (`scripts/testes-por-modulo.py`, o executor da CI do Windows). Mesmos testes, menos tempo; nenhum AT mudou |
| 1.2 | 2026-12-23 | build-agent | Verify Gate: 3 processos em vez de 6. Com 6, o gate ficou vermelho duas vezes só por `test_f75_chave_e_data.Volta`, um teste de sinal anterior a esta frente que falha com a máquina carregada. Mesmos testes; nenhum AT mudou |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CI_UMA_BATERIA.md` (UX review pulado: sem interface)
