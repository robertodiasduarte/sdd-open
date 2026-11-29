# DEFINE: F33 S2 — a fila de frentes ligada ao fluxo

> A fila `sdd/ROADMAP.md` passa a ser gravada por um script (só na branch padrão, com OK de push), consultada pelas
> skills que abrem, fecham e conferem frentes, e o Open troca a tabela *Estado das frentes* por ela. De quebra, o
> `proximo` deixa de indicar frente que depende de outra descartada (K5) e prefere retomar a frente aberta (K6).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S2_ROADMAP_LIGACAO (frente F33, `slice_id: s2`) |
| **Date** | 2026-11-29 |
| **Author** | Roberto Dias Duarte, com a `sdd-define` v2.9.1 (modo autônomo, pedido do Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Fatia** | S2. A S3 (K1, K2, K3, K4, K7, K8: `quadro`, `--json`, slot de publicar, `apetite`) tem DEFINE próprio |

Entrada: `sdd/features/BRAINSTORM_F33S2_ROADMAP_LIGACAO.md`, sobre `sdd/features/ESCOPO_F33S2_ROADMAP_LIGACAO.md` e o
Anexo B de `sdd/features/ESCOPO_F33_ROADMAP.md`. Valem sem reabrir D1–D9, G1–G4, M1–M3, V1 e P1–P12 da F33.

---

## Problem Statement

A S1 (`v2.31.1`) só lê a fila: ninguém a grava com segurança (hoje, à mão na `main`), nenhuma skill a consulta, e o
Open ainda decide a ordem por uma tabela à mão. Além disso, a S1 indica como próxima uma frente que depende de outra
**descartada** (K5) e pode mandar abrir frente nova com outra aberta mais abaixo (K6).

### O que foi medido (2026-11-29)

- `scripts/gerar-starter.py` copia a pasta inteira de cada skill da `lista.txt` (inclusive `references/`), salvo as
  de `modos.tsv`; `test_gerar_starter*`: 34 testes, OK, 124 s.
- `sdd-new-session` 445 linhas, `sdd-release` 459, `sdd-handoff` 193, `sdd-checar-ambiente` 344 (teto 500).
- `test_decisoes_lint`: "42 pergunta(s) em 31 arquivo(s)".
- K5 confirmado no `roadmap.sh` (`proxima_frente()` aceita dependência `encerrada` por `decisao: descartada`).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Roberto, no Open e no privado | Mantenedor com várias frentes | Grava a fila à mão; a tabela descola; o `proximo` pode indicar frente sem base |
| Aluno com uma feature | Usuário do pacote | Não pode pagar nada: sem `sdd/ROADMAP.md`, nada muda |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `sdd/bin/roadmap-gravar.sh`: muda a fila só por um commit sobre a `origin/<padrão>` recém-buscada, valida com o leitor estrito, envia só com `--push`, refaz uma vez com push recusado, nunca força |
| **MUST** | K5 e K6 no `roadmap.sh`, com a frase do K12 e os testes do K9 |
| **MUST** | Skill `sdd-roadmap` (incluir frente ou feature, reordenar, encerrar, descartar, onde estou, adoção, revisão semanal, ideia nova) |
| **MUST** | Ligação condicional na `sdd-new-session`, `sdd-release`, `sdd-handoff` e `sdd-checar-ambiente`; sem a fila, nada muda (P11) |
| **SHOULD** | Seção "Como usar a fila" nos docs EN e pt-BR (K11); contrato no `WORKFLOW_CONTRACTS.yaml` |
| **SHOULD** | Fila real do Open gravada pelo script depois da release (E7), tabela e cronograma congelados com ponteiro |

---

## Success Criteria

- [ ] Depois da release, o Open tem `sdd/ROADMAP.md` na `main` gravado pelo `roadmap-gravar.sh criar` (corte
      `v2.31.1`, frentes F33, F34, F23), `bash sdd/bin/roadmap.sh lint` sai `0` no Open, e a tabela *Estado das
      frentes* e o *Cronograma recomendado* trazem o ponteiro para a fila (B9; evidência em
      `sdd/reports/evidence/F33S2_ROADMAP_LIGACAO/`).
- [ ] Uma gravação no Open (bifurcação de rede incluída) leva menos de 10 s.
- [ ] Suíte inteira verde no Python 3.9 e no CI (macOS, Linux, Windows) e o publish-gate sobre o pacote montado.

---

## Acceptance Tests

> **Termos.** *Gravador* = `bash sdd/bin/roadmap-gravar.sh <verbo> … [--push]`. *Padrão* e *fila* como na S1.
> *Verbos*: `criar --de <arquivo>`, `incluir <ID> --nome … --features … [--depois-de …] [--branch …] [--por-que …]
> [--proxima …] [--antes-de <ID>]`, `feature <ID> <FEATURE>`, `mover <ID> (--antes-de <ID> | --topo | --fim)`,
> `editar <ID> [--nome|--branch|--depois-de|--proxima|--por-que <valor>]` (valor vazio apaga a chave),
> `encerrar <ID> --motivo …` e `descartar <ID> --motivo …` (a data é a de hoje). *Candidata* = frente não encerrada
> com as dependências encerradas e nenhuma descartada. Exit codes: `0` ok · `2` reprovou · `10` nada a fazer ·
> `11` pulado · `20` bloqueado · `64` uso.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** a mudança pedida deixaria a fila malformada ou com referência quebrada (o que o `roadmap.sh lint` reprova pelo texto), nomeia uma frente que não existe, cria frente com id repetido ou põe `decisao` numa frente que já tem, **then** o gravador **shall** sair `2` com o motivo e nenhum push, e a `origin/<padrão>` **shall** ficar igual | test |
| AT-002 | Event-driven | **When** o gravador roda, ele **shall** buscar a padrão, montar um commit de uma linha cujo pai é a `origin/<padrão>` buscada e cuja única diferença é `sdd/ROADMAP.md`, sem mudar arquivo, índice, `HEAD` nem branch local de nenhuma pasta; sem `--push`, **shall** mostrar a mudança e sair `0` sem enviar | test |
| AT-003 | Unwanted | **If** o push é recusado, **then** o gravador **shall** buscar de novo, reaplicar o verbo sobre a fila nova e tentar uma vez mais; na 2ª recusa **shall** sair `20` com a mensagem; nunca usa `--force`. Duas gravações concorrentes (dois clones do mesmo bare) **shall** terminar com as duas mudanças na fila | test |
| AT-004 | Event-driven | **When** cada verbo roda numa fixture, a fila resultante **shall** ser exatamente a esperada (`incluir` sem posição entra no fim; mudança que não altera nada sai `10`); sem fila na padrão, todo verbo menos `criar` **shall** sair `11`; `criar` com fila já existente e projeto sem remoto `origin` **shall** sair `64` | test |
| AT-005 | Unwanted | **If** uma frente depende (`depois de`) de uma frente com `decisao: descartada`, **then** o `proximo` **shall** não a devolver, o `estado` **shall** mostrar "espera <ID> (descartada)" e o `lint` **shall** avisar (exit `0`); sem nenhuma outra candidata, o `proximo` **shall** sair `20` nomeando a linha do `depois de` (K5, K9 a) | test |
| AT-006 | State-driven | **While** a primeira candidata da fila não começou e existe candidata aberta abaixo dela, o `proximo` **shall** devolver a primeira candidata aberta, com a linha "há frente aberta abaixo de <ID>: retome-a, ou desça <ID> na fila", e o `estado` **shall** marcar a mesma (K6, K12, K9 b, P7) | test |
| AT-007 | Where | **Where** o projeto tem `sdd/bin/roadmap.sh`, o `checar.sh` da `sdd-checar-ambiente` **shall** acrescentar um item por frente (worktree) que o `lint` acusa sem linha e um item se o `lint` reprova a fila; com o `lint` saindo `11` (sem fila) ou sem o script, a saída **shall** ser a mesma de antes | test |
| AT-008 | Unwanted | **If** o projeto não tem `sdd/ROADMAP.md` na padrão, **then** nenhuma das 4 skills ligadas **shall** mostrar frase, pergunta ou parada nova: toda instrução nova nelas é condicional ao script e ao exit (`11` ⇒ nada), e o starter gerado **shall not** citar o roadmap (P11, E8) | test |
| AT-009 | Event-driven | **When** a fila existe, a `sdd-roadmap` **shall** conduzir os modos onde estou, incluir, reordenar, encerrar, descartar (lembrando quem depende), adoção, revisão semanal e ideia nova, gravando só pelo gravador e com **uma** pergunta de OK antes do `--push`; a `sdd-new-session` **shall** gravar `branch:` na abertura (frente existente ou nova; sem frente da fila a indicar, a recomendada é nova no fim) com uma pergunta; a `sdd-release` **shall** rodar o `lint` no pré-voo (erro vira aviso no bloco do OK, nunca aborta) e terminar com o `PROXIMO:`; a `sdd-handoff` **shall** terminar com o `PROXIMO:`; os docs EN e pt-BR **shall** ter a seção "Como usar a fila" (K10, K11) | test |
| AT-010 | Non-regression | The system **shall continue to** passar os testes da S1 (`tests/test_f33_roadmap.py`), os cenários K9 c (frente com ledger em pausa e worktree aberta conta como aberta) e d (conserto pequeno sem linha não gera aviso), a suíte inteira, o `test_gerar_starter`, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado, que **shall** conter `sdd/bin/roadmap-gravar.sh` e a skill `sdd-roadmap` e **shall not** conter `sdd/ROADMAP.md` | test |

**Padrões considerados:**
- **While:** AT-006.
- **If–Then:** AT-001, AT-003, AT-005, AT-008 (mudança inválida, push recusado, dependência descartada, fila ausente).
- **Where:** AT-007 (projeto com o `roadmap.sh` instalado).

---

## Clarifications

### Session 2026-11-29

Roberto decidiu K5 (bloquear) e K6 (preferir a aberta) e pediu o pipeline até a release em modo autônomo. O resto
foi resolvido pela evidência (BRAINSTORM, perguntas 3 a 12):

- [x] C1 (escopo) Anexo B inteiro na S2? → não: K1, K2, K3, K4, K7, K8 vão para a S3; aqui ficam K5, K6, K9, K10,
      K11, K12.
- [x] C2 (integrações) Checkout temporário? → plumbing do git (`commit-tree` sobre a `origin/<padrão>` buscada, com
      índice temporário): a garantia do E1 sem pasta. Integrado no AT-002.
- [x] C3 (edge cases) Sem remoto `origin`? → `64` (AT-004). ASSUMIDO: o aluno tem GitHub.
- [x] C4 (edge cases) Push que falha por rede, não por recusa? → tratado como recusa: busca de novo; se a busca
      falha, `20` com a mensagem do git. Integrado no AT-003.
- [x] C5 (terminologia) "Encerrada" para dependência? → `decisao: encerrada` ou tudo `shipado` libera; `descartada`
      não (K5). Integrado nos Termos e no AT-005.
- [x] C6 (restrições) Nomes vindos da linha de comando? → passam pelo mesmo molde do leitor (o texto final é
      validado pelo `roadmap.sh`); argumentos sempre em lista, sem `eval` (S16).
- [x] C7 (sinal de conclusão) A fila real do Open é AT? → não: nasce depois da release (E7), com OK de push
      próprio; é critério de sucesso com evidência.
- [x] C8 (NFR) "Rápido"? → gravação no Open em menos de 10 s (critério de sucesso).
- [x] C9 (UX) A `sdd-new-session` com fila: uma pergunta só, que já é o OK do push (opções: frente da fila sem
      `branch:`, nova no fim, nova antes de X, não gravar agora, não sei). "Não sei" explica e repete as opções
      (regra do `PERGUNTA_DECISAO.md`); a S2-D5 vira a recomendada "nova, no fim" quando o `proximo` não indica uma
      frente sem `branch:` (revisão do código, item 7).

### Session 2026-11-29 (governança)

- [x] (governança) revisor fresco: N.A. — fila de frentes do método (scripts, skills, git); sem dinheiro, saldo, lançamento, nota fiscal, tributo, folha nem dado pessoal

### Segurança

- Nenhum gatilho do modo Define (login, rota pública, dado de terceiros, upload, IA, banco). A rede do gravador é o
  `git fetch`/`git push` do próprio projeto, com a credencial que o git já usa; nada é pago. S16 coberto na C6.

### Desempenho

- N.A. — sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f33s2_roadmap_ligacao.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/roadmap-gravar.sh && test -f $P/.agents/skills/sdd-roadmap/SKILL.md && test ! -e $P/sdd/ROADMAP.md && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_gerar_starter*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-001 a AT-009 ficam em `tests/test_f33s2_roadmap_ligacao.py` (repositórios git e um bare temporários como
fixture, contagem por AT, F31); K5 e K6 mudam o `roadmap.sh`, e os testes da S1 (`test_f33_roadmap.py`) rodam junto
(AT-010). O `test -f` vem antes do `discover` (LM-058). O pacote vem do `HEAD`: o gate roda depois do commit.

---

## Out of Scope

- S3: `roadmap.sh quadro` (K1, K8), `--json` (K2), slot `roadmap.publicar_cmd` e as chamadas (K3, K4), chave
  `apetite` (K7).
- Fila no starter (S2-D3 b); escrita sem remoto; o YAGNI da F33; a F34.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + python3 stdlib; suíte no Windows; `print` de teste só com cp1252 | molde do `roadmap.sh` |
| Technical | Teto de 500 linhas por `SKILL.md` (LM-038) | uma linha por skill ligada; roteiro na skill nova |
| Technical | Skills geradas no starter não citam `sdd/bin/` (LM-035) | uma troca por skill em `scripts/starter/trocas/` |
| Technical | Pergunta nova sobe o `test_decisoes_lint` (LM-044); versão de cada skill tocada sobe | mesmo commit |
| Technical | Skill nova: fonte em `.agents/skills/`, `MANIFEST.txt`, `bin/sdd-open.sh sync` (LM-037) | mesmo commit |
| Technical | O gravador nunca escreve fora de `sdd/ROADMAP.md` e nunca envia sem `--push` | AT-002 |
| Data | Repositório público; do privado só contagens | evidência do privado fora do git |
| Process | Versão minor `v2.32.0` (comando e skill novos), tag no push atômico | release |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap-gravar.sh`, `sdd/bin/roadmap.sh` (K5, K6), `.agents/skills/sdd-roadmap/`, as 4 skills ligadas, `scripts/starter/trocas/`, `docs/fronts-queue.md` (EN e pt-BR), `sdd/WORKFLOW_CONTRACTS.yaml`, `MANIFEST.txt`, testes | Pacote do método |
| **KB Domains** | nenhum | O repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Scripts e skills do método; nenhum prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir`, 2026-11-29 |
| **Governança** | N.A. — fila de frentes do método (scripts, skills, git); sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-11-29 |
| **Segurança** | N.A. — sem login, rota pública, dado de terceiros, upload, IA nem banco; rede só do git do próprio projeto (S16 na C6) | 2026-11-29 |
| **Desempenho** | N.A. — sem banco | 2026-11-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | `git commit-tree` e índice temporário (`GIT_INDEX_FILE`) funcionam igual no Git Bash do Windows | gravador falha só no Windows | [ ] CI Windows |
| A-002 | O aluno sempre tem remoto `origin` | sem caminho de gravação | [ ] — (registrado) |
| A-003 | A linha do `lint` "worktree sem linha na fila: <branch> (" fica estável | a `checar` deixa de marcar | [x] fixada no contrato |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Medido |
| Users | 2 | Aluno com várias features não medido |
| Goals | 3 | Priorizados |
| Success | 3 | Lint 0 no Open, < 10 s |
| Scope | 3 | S3 separada |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-11-29 | build | AT-009 e C9: "não sei" segue o fragmento de pergunta (explica e repete); a S2-D5 vira a recomendada (revisão do código, item 7) |
| 1.0 | 2026-11-29 | sdd-define | Versão inicial, a partir do brainstorm; fatia S2 |

---

## Next Step

`/sdd-design sdd/features/DEFINE_F33S2_ROADMAP_LIGACAO.md`
(UX review não se aplica: saída de terminal e texto de skill, sem interface visual.)
