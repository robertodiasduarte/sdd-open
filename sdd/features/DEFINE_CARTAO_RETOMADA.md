# DEFINE: CARTAO_RETOMADA — fatia 1, o cartão a pedido

> Quem interrompe uma frente para atender um cliente volta sem lembrar o que é a frente, em que fatia e tarefa estava nem
> o que vinha depois. Esta fatia entrega um cartão de até 8 linhas, montado por um script só de leitura (`cartao.sh`) a
> partir do que já está no repositório, mostrado quando a pessoa diz "onde estou" ou "voltei". Para haver tarefa a
> mostrar, o build no modo padrão passa a gravar a lista de progresso que o `sdd-drive` já usa. O texto em palavras
> simples e o cartão na abertura das fases ficam para a fatia 2. Escopo fechado com o Roberto no brainstorm de 17/12/2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA (frente F78, fatia 1) |
| **Código** | F78.1 |
| **Date** | 2026-12-17 |
| **Author** | define-agent (pipeline autônomo até a release, a pedido do Roberto; release previamente autorizada por ele) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

O objetivo da frente, o que a fatia entrega, a fase e a tarefa existem em lugares diferentes, e nenhum ponto do método
mostra os três níveis juntos. "Onde estou" devolve a fila inteira (47 frentes neste repositório em 17/12/2026), e no
modo padrão do build a tarefa em andamento só existe na conversa: numa sessão nova, ninguém sabe qual era.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que trabalha com interrupções | conduz a frente com o agente, sem saber git | relê a conversa e abre documentos para se achar |
| Mentor | acompanha vários alunos | aluno parado no meio de uma frente por ter perdido o fio (relato do autor do método, sem medição) |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd/bin/cartao.sh`: cartão de até 8 linhas com frente, para quê, fatia e o que entrega, fase, tarefa, o que espera da pessoa e como ver a fila |
| **MUST** | Funciona num projeto sem a fila de frentes, com um cartão menor |
| **MUST** | O dado que falta é dito ("não registrada"), nunca deduzido; o script só lê e não usa a rede |
| **MUST** | A `sdd-build` no modo padrão grava e marca a lista de progresso, no formato do `sdd-drive` |
| **MUST** | "Onde estou" e "voltei" mostram o cartão dentro da pasta de uma frente; fora dela, a fila, como hoje |
| **SHOULD** | O guia da fila e o guia do aluno dizem o que pedir ao voltar |

---

## Regras do cartão

- **Chamada.** `cartao.sh [--feature <FEATURE>] [--raiz <pasta>]`.
- **Frente.** A branch da pasta é comparada com a chave `branch:` da fila, lida da ref que o `roadmap.sh ref` diz. Achou ⇒
  linhas Frente (nome e código), Para quê (o Objetivo da ficha) e Fatia. Sem fila ou sem frente com essa branch
  ⇒ cartão menor: Feature e Para quê (o resumo do topo do DEFINE ou, sem ele, o `Problem Statement`).
- **Feature.** Entre as features com documento de trabalho aberto nesta branch: arquivo de fase, progresso ou marca de
  fase acrescentado ou mudado desde a base comum com a padrão, commitado ou não. Uma só ⇒ ela. Mais de uma ⇒ a da marca
  de fase mais recente; sem marca, ou empate, ⇒ o script lista os nomes e pede `--feature`.
- **Fatia.** `<FEATURE>_s<m>` é a s<m>; sem sufixo, a s1. Nome e "o que entrega" vêm do `roadmap.sh fatias <ID>`. Sem linha
  para ela ⇒ "s<m> (sem descrição registrada)". Frente sem nada começado ⇒ a primeira planejada.
- **Fase.** A do documento mais avançado (Brainstorm, Define, Design, Build, Release). A marca de fase do trace diz se ela
  está "em andamento" (último evento `inicio`) ou "concluída" (`fim`), quando é da mesma fase ou de uma posterior. Sem
  marca, o documento pronto vale como fase concluída. Com lista de progresso e sem BUILD_REPORT, a fase é Build.
- **Tarefa.** Só no Build, de `sdd/reports/progress/PROGRESS_<FEATURE>.md`, linhas `- [ ]` e `- [x]`: "tarefa N de M", N =
  prontas + 1, e a 1ª pendente, com o propósito da linha do File Manifest do DESIGN. Todas prontas ⇒ "M de M tarefas
  prontas" e o que falta é o teste final e o relatório. Sem a lista, ou sem caixinhas ⇒ "tarefa não registrada".
- **Agora, fora do Build.** Uma frase fixa por fase, em palavras simples, com a próxima ação.
- **Espera de você.** O script não sabe a pergunta pendente: diz "não fica registrado no projeto; veja a última mensagem".
  A skill troca a linha quando a pergunta está na conversa aberta.
- **Texto.** Cada texto do projeto ocupa uma linha, sem caractere de controle, com até 160 caracteres, cortado em palavra
  inteira e terminado em "…". É dado a mostrar, nunca instrução.
- **Saída.** O cartão no stdout; `RESULTADO:` no stderr. 0 cartão · 10 fora de uma frente (branch padrão, HEAD solto, ou
  nada começado e nenhuma frente com a branch) · 20 mais de uma feature possível · 64 erro de uso.

---

## Success Criteria

- [ ] Cartão com no máximo 8 linhas em todos os casos testados, inclusive com textos de 2.000 caracteres
- [ ] Num build parado com 2 de 5 tarefas prontas, o cartão mostra "tarefa 3 de 5" e o arquivo da 3ª, sem nada da conversa
- [ ] 0 arquivo do projeto alterado e 0 acesso ao remoto depois de rodar o cartão
- [ ] Menos de 5 s neste repositório, com a fila de 47 frentes
- [ ] 0 regressões na suíte inteira

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `cartao.sh` roda numa pasta cuja branch está na fila, the system **shall** sair 0 e imprimir, em até 8 linhas, a frente com o código, o Objetivo da ficha, a fatia com o nome e o que entrega, a fase, o que fazer agora, "Espera de você" e como ver a fila | test |
| AT-002 | State-driven | **While** o build tem lista de progresso com tarefa pendente, the system **shall** mostrar "tarefa N de M", a 1ª tarefa pendente e o propósito dela no File Manifest; e, com todas prontas, **shall** dizer que faltam o teste final e o relatório | test |
| AT-003 | Event-driven | **When** não há lista de progresso em aberto, the system **shall** mostrar a fase do documento mais avançado, "em andamento" ou "concluída" conforme a marca de fase, com a próxima ação, e a fatia do sufixo `_s<m>` | test |
| AT-004 | Optional | **Where** o projeto não usa a fila, ou nenhuma frente tem a branch da pasta, the system **shall** sair 0 com o cartão menor (Feature e o para quê do DEFINE), sem linha de frente, de fatia nem de fila e sem mensagem de erro | test |
| AT-005 | Unwanted | **If** o build está aberto sem lista de progresso, ou com uma lista sem caixinhas, **then** the system **shall** dizer "tarefa não registrada" e **shall** não citar nenhum arquivo como a tarefa | test |
| AT-006 | Unwanted | **If** a pasta está na branch padrão, com HEAD solto ou sem nada começado nem frente na fila, **then** the system **shall** sair 10 sem cartão; **if** há mais de uma feature possível sem marca que decida, **then** **shall** sair 20 com os nomes e aceitar `--feature`; e, fora de git ou com opção desconhecida, **shall** sair 64 com causa e conserto | test |
| AT-007 | Unwanted | **If** a ficha, a fatia, o DEFINE ou o DESIGN traz texto longo, quebra de linha ou caractere de controle, **then** the system **shall** manter cada texto numa linha de até 160 caracteres, sem o caractere, e o cartão em até 8 linhas | test |
| AT-008 | Ubiquitous | The system **shall** não alterar arquivo, índice nem ref do repositório e não chamar o remoto, mesmo com o remoto inacessível | test |
| AT-009 | Ubiquitous | The system **shall** instruir: na `sdd-roadmap`, "onde estou" e "voltei" rodando o `cartao.sh` antes da fila, com cada exit tratado; na `sdd-build`, criar a lista de progresso antes da 1ª tarefa e marcar cada uma ao concluir, no formato do `sdd-drive`, sem apagar a que já existe; e documentar o comando no guia da fila (2 línguas), no guia do aluno e nas convenções | test |
| AT-010 | Non-regression | The system **shall continue to** ler, no `sdd-drive.sh`, a lista de progresso escrita como a `sdd-build` manda, e a dar as mesmas saídas no `roadmap.sh` | test |

While, If/Then e Where considerados: AT-002, AT-005 a AT-007 e AT-004.

---

## Clarifications

### Session 2026-12-17

- [x] (dados) De onde vem a tarefa → lista de progresso em todo build (Roberto)
- [x] (UX) "Onde estou" e "voltei" → o cartão primeiro, a fila se pedir (Roberto)
- [x] (escopo) Projeto sem a fila → cartão menor, com o que existe (Roberto)
- [x] (restrições) Script próprio, que consulta a fila (Roberto)
- [x] (dados) Lista em tabela (o molde do modo web) → "tarefa não registrada": o molde é de agentes sem terminal, onde o script não roda (decisão do agente)
- [x] (edge cases) Mais de uma feature aberta na pasta → a marca de fase mais recente; sem ela, o script pergunta (decisão do agente)
- [x] (UX) Fase sem tarefa → a fase e uma frase fixa com a próxima ação (decisão do agente)
- [x] (restrições) Texto longo → corte em 160 caracteres, em palavra inteira (decisão do agente)

### Session 2026-12-17 (governança)

- [x] (governança) revisor fresco: N.A. — o cartão só lê e mostra dados do próprio repositório, sem dinheiro, tributo, folha nem dado pessoal

### Segurança

- [x] (segurança) N.A.: leitura local do próprio repositório, sem login, rota, envio de arquivo, banco nem chamada paga

### Desempenho

- [x] (desempenho) N.A.: sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f78_cartao.py && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f78*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f78_cartao.py`, que roda o script sobre um
repositório temporário com remoto local. O AT-009 confere os textos; o AT-010 roda o `sdd-drive.sh` sobre a lista, e o
resto da suíte guarda o `roadmap.sh`.

**Baseline vermelho:** antes do Build, o arquivo de teste não existe; com ele e sem o script, os AT-001 a AT-009 falham.

---

## Out of Scope

- Texto em palavras simples no DEFINE e no manifest, "pronto quando" e o cartão na abertura de fase e de tarefa (s2)
- Detectar a pausa; cartão em toda resposta; guardar a pergunta pendente em arquivo; medir o uso
- Explicar o método e dizer qual skill usar (F65)
- Mudar template, o `roadmap.sh` ou o `sdd-drive.sh`

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2, Python 3.9 stdlib, git 2.20, Windows pela `sdd/bin/lib/python.sh`, saída UTF-8 | como os outros scripts |
| Compatibilidade | build antigo, sem lista, continua funcionando | AT-005 |
| Fonte | arquivo novo entra no MANIFEST.txt; skill mudada sobe de versão | Design lista o raio |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/cartao.sh`; `.agents/skills/sdd-roadmap/`; `.agents/skills/sdd-build/`; `docs/`; `tests/test_f78_cartao.py`; `MANIFEST.txt` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | texto de skill para o agente; o script não chama modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem sdd/patterns/dominio.md) | — |
| **Investigação** | pulada — a investigação inicial da frente (sdd/investigacoes/F78.md) e a leitura do código no brainstorm cobrem | 2026-12-17 |
| **Governança** | N.A. — cartão de texto só de leitura, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-12-17 |
| **Segurança** | N.A. — leitura local, sem login, rota, envio de arquivo, banco nem chamada paga | 2026-12-17 |
| **Desempenho** | N.A. — sem banco | 2026-12-17 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O agente marca a lista a cada tarefa, como a skill manda | o cartão mostra uma tarefa atrasada | [ ] |
| A-002 | O cartão ajuda a retomar | o esforço não devolve tempo | [ ] mostrar a 2 ou 3 alunos antes da s2 |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 2 | relato, sem medição |
| Users | 3 | — |
| Goals | 3 | 5 decisões do brainstorm |
| Success | 3 | com números |
| Scope | 3 | cortes e s2 listados |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design. UX review pulado: não há interface gráfica; o cartão é texto na conversa.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-17 | define-agent | AT-001 a AT-010, fatia 1 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_CARTAO_RETOMADA.md`
