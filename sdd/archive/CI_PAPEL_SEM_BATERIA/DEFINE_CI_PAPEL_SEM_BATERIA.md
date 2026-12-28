# DEFINE: CI_PAPEL_SEM_BATERIA — commit só de papel não roda a bateria (F104)

> Quando um push na main só mexe em papel da fila de frentes, o `publish-gate.yml` roda apenas a entrada, que decide, e
> a varredura dos documentos. Em qualquer outra situação, ou na dúvida, roda a bateria inteira, como hoje.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_PAPEL_SEM_BATERIA (frente F104) |
| **Código** | F104.1 |
| **Date** | 2026-12-28 |
| **Author** | define-agent (pipeline autônomo; só decisão crítica vai ao Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

Cada gravação da fila é um push na main, e cada push roda o `publish-gate.yml` inteiro: 18 jobs (Linux, macOS e 16 fatias
do Windows), cerca de 2 horas, para um texto que nenhum teste lê. Em 27/12/2026, 14 gravações dispararam 14 baterias,
ocuparam a cota de jobs da conta, que é uma só para todos os repositórios, e seguraram a publicação de outro projeto por
mais de 20 minutos; 13 foram canceladas à mão.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Quem mantém o sdd-open | grava a fila várias vezes por dia | cada gravação ocupa 18 máquinas |
| Outros projetos da mesma conta | publicam pelo GitHub Actions | esperam máquina livre atrás de bateria sem utilidade |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Push na main só com papel da lista: nenhum job de teste roda, e a varredura dos documentos roda |
| **MUST** | Push com qualquer arquivo fora da lista, em qualquer commit dele: bateria inteira |
| **MUST** | Na dúvida, bateria inteira: o pior caso é testar à toa, nunca deixar código sem teste |
| **MUST** | Pull request e disparo manual: bateria inteira, sempre |
| **MUST** | O `release.yml` não muda |
| **SHOULD** | A execução diz por que pulou ou por que rodou tudo |

---

## Regras

- **Papel neutro** (a lista): `sdd/ROADMAP.md`, `sdd/TESE.md` e arquivo `.md` dentro de `sdd/frentes/`, `sdd/contas/`,
  `sdd/fatias/`, `sdd/decisoes/`, `sdd/apontamentos/`, `sdd/investigacoes/` e `sdd/anexos/`. São os lugares que o
  `roadmap-gravar.sh` escreve. A lista é de permissão: o que não está nela é código.
- **Exceção:** papel que um teste lê não é neutro. Hoje são dois casos: `sdd/anexos/F87/gabarito-positivos-s2.md`
  e todo arquivo `DEFINE_*.md`, que a bateria mede em qualquer pasta de `sdd/`.
- **Só criar e alterar arquivo comum.** Apagar, renomear, trocar por link ou marcar como executável conta como código.
- **O push todo.** Valem todos os commits entre o `before` e o commit enviado, um por um, inclusive código que um commit
  põe e o seguinte tira. Nunca só o último commit.
- **Dúvida** = `before` zerado, ausente ou que não existe no clone; `before` que não é ancestral do commit enviado (push
  forçado); git que falha; push sem arquivo nenhum; entrada vermelha, cancelada, pulada ou sem saída; saída diferente de `sim`.

---

## Success Criteria

- [ ] Gravação da fila: 2 jobs executados, e não 18, em menos de 5 minutos de máquina
- [ ] 0 combinações de evento, resultado da entrada e saída em que a bateria é pulada sem ser push, entrada verde e `sim`
- [ ] 0 caminhos da lista que vão no pacote ou que algum teste lê, medido com a suíte inteira
- [ ] Prova real: o push desta mudança roda a bateria inteira e fica verde; a gravação da fila do encerramento roda só a entrada e a varredura

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** um push na main só cria ou altera papel da lista, em um ou mais commits, the system **shall** pular os três jobs de teste, rodar a varredura dos documentos e imprimir o motivo | test |
| AT-002 | Unwanted | **If** um push só de papel traz segredo ou CPF válido num documento, **then** the system **shall** terminar com o job da varredura vermelho | test |
| AT-003 | Unwanted | **If** algum commit do push mexe em arquivo fora da lista, em qualquer posição e mesmo desfeito por outro commit do mesmo push, **then** the system **shall** rodar os três jobs de teste | test |
| AT-004 | Unwanted | **If** há dúvida (ver Regras), **then** the system **shall** rodar os três jobs de teste | test |
| AT-005 | State-driven | **While** o evento é `pull_request` ou `workflow_dispatch`, the system **shall** rodar os três jobs de teste, com qualquer resultado e qualquer saída da entrada | test |
| AT-006 | Unwanted | **If** o arquivo tem nome só parecido com o da lista, foi apagado, renomeado de código para papel, virou link ou ficou executável, **then** the system **shall** rodar os três jobs de teste | test |
| AT-007 | Unwanted | **If** o papel é lido por algum teste ou vai no pacote (sem `export-ignore`), **then** the system **shall** tratá-lo como código | test |
| AT-008 | Non-regression | The system **shall continue to** testar e publicar a versão com tag pelo `release.yml` sem mudança, e manter no `publish-gate.yml` as mesmas conferências, só leitura, sem cancelar execução em andamento | test |

N.A. considerado: **Where** — sem variação por configuração.

---

## Clarifications

### Session 2026-12-28

- [x] (escopo) Pular a bateria no push só de papel, com job de entrada; nem `cancel-in-progress`, nem `paths-ignore` (Roberto, no prompt da frente)
- [x] (escopo) `sdd/contas/`, `sdd/investigacoes/`, `sdd/apontamentos/` e `sdd/TESE.md` entram na lista: o gravador os escreve no mesmo commit da fila, e sem eles incluir uma frente continuaria custando 18 jobs (agente)
- [x] (edge cases) Só `.md`: anexo de outro tipo roda a bateria (agente, lado seguro)
- [x] (edge cases) Apagar papel roda a bateria: há teste que olha se a fila existe (agente, lado seguro)
- [x] (edge cases) Código posto e tirado no mesmo push roda a bateria (agente, pela letra do critério 2)
- [x] (restrições) `tests/test_f17_textos.py` lia todo o `sdd/`, inclusive a fila, para conferir o que vai no pacote. Passa a ler só o que está no `MANIFEST.txt`; sem isso, nenhum papel seria neutro (agente)
- [x] (integrações) Documentos de feature (DEFINE, relatórios, handoffs) ficam fora da lista: há testes que os leem (agente)

### Session 2026-12-28 (governança)

- [x] (governança) revisor fresco: 0 lacunas; o CPF e o segredo em documento já estão no AT-002. O revisor registrou que recebeu também o prompt da frente como contexto
- [x] (governança) limite de hoje, que esta frente não muda: a varredura lê os documentos como ficaram no fim do push; segredo posto e tirado no mesmo push fica no histórico sem aviso. Vai para a lista de candidatos a outra frente

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f104_papel_sem_bateria.py && for n in 1 2 3 4 5 6 7 8; do grep -q 'def test_at00'$n'_' tests/test_f104_papel_sem_bateria.py || { echo sem teste: AT-00$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && bash sdd/bin/docs-varredura.sh . && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f104_papel_sem_bateria.py' && SDD_TEST_BASH=/bin/bash SDD_OPEN_CHECK_UPDATES=0 /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 4 --teto-unidade 900"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem ao menos um método `test_at00N_…` em `tests/test_f104_papel_sem_bateria.py`; o laço do
`cmd` reprova se faltar algum. Os testes executam o programa da entrada num repositório git real, simulam a cadeia de
jobs com o `needs` e o `if` lidos do `publish-gate.yml`, e executam o comando da varredura como está no workflow. O AT-008
inclui `tests/test_f97_uma_bateria.py` e `tests/test_release_workflow.py`, na suíte.

**Baseline vermelho:** antes do Build, o arquivo de teste não existe e o `cmd` sai diferente de 0 no 1º termo; com o
arquivo e sem a mudança, AT-001 a AT-007 falham. A parte do AT-008 que já vale é provada por sabotagem.

---

## Out of Scope

- `deploy-do-sha.sh` e a main que parou (F99); disparo manual do `release.yml` (F84)
- Juntar várias gravações da fila num push só
- Pular a bateria para documento de feature, relatório, evidência ou `docs/`
- Dividir ou encurtar a bateria; CI de outros repositórios

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Segurança | token só leitura; valor de evento entra por `env`, nunca no texto do `run`; action só por SHA | desenho do job |
| Technical | pulo em cadeia do GitHub: entrada vermelha pula quem depende dela | `if` com `!cancelled()` (lição da F97) |
| Technical | testes rodam em macOS (Python 3.9, bash 3.2), Linux e Windows (Git Bash, cp1252, CRLF) | `tests/apoio.py` |
| Technical | `tests/test_release_workflow.py` exige o mesmo desenho dos jobs de teste nos dois workflows, fora as linhas da entrada | o teste passa a descontar as linhas de cada um |
| Paralelo | outras frentes publicam ao mesmo tempo | antes do push: fetch, merge e gate de novo |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.github/workflows/publish-gate.yml`; `scripts/`; `tests/` | workflow e programa da entrada |
| **KB Domains** | nenhum | as bases do projeto são contábeis e tributárias |
| **IaC Impact** | Modify existing | workflow de testes |
| **LLM Prompts** | false | nenhum modelo é chamado |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` |
| **Investigação** | N.A. — medidas em `gh run list` e leitura dos workflows, 2026-12-28 | — |
| **Governança** | GOVERNANCA_REVIEW_CI_PAPEL_SEM_BATERIA.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-28 |
| **Segurança** | N.A. — workflow de CI, sem login, rota pública, dado de terceiros, envio de arquivo, IA nem banco | 2026-12-28 |
| **Desempenho** | N.A. — sem banco | 2026-12-28 |
| **Revisão NBC** | N.A. — sem termo do alarme | 2026-12-28 |
| **Revisão RTC** | N.A. — sem termo do alarme | 2026-12-28 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | `github.event.before` traz a ponta anterior da main em todo push | dúvida: bateria inteira | [ ] prova real no encerramento |
| A-002 | Nenhum teste lê os papéis da lista, fora a exceção, o `test_f17_textos.py` e o `test_seguranca_catalogo.py` (os dois mudados aqui) | papel mudaria o resultado sem ser testado | [x] suíte inteira num clone com o papel trocado: `MEDIDA-A002.log` |
| A-003 | A main não tem check obrigatório | um job pulado não segura merge | [x] informado no prompt da frente |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | 14 baterias em um dia, medidas |
| Users | 3 | quem grava a fila e os outros projetos da conta |
| Goals | 3 | o caso que pula, os que não pulam e a dúvida |
| Success | 3 | contagens verificáveis e prova real |
| Scope | 3 | lista fechada e fora de escopo listado |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-28 | define-agent | Versão inicial |
| 1.1 | 2026-12-28 | build-agent | Regras: `DEFINE_*.md` guardado como papel conta como código (achado no build); nenhum AT nem o gate mudou |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CI_PAPEL_SEM_BATERIA.md` (UX review pulado: sem interface)
