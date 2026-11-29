# DEFINE: F33 — Roadmap, fatia S1 (só leitura)

> `sdd/bin/roadmap.sh` responde por comando "o que eu faço agora?", "o que está aberto e esquecido?" e "o plano
> escrito ainda é verdade?", lendo uma fila curta escrita por pessoa (`sdd/ROADMAP.md`) e derivando todo o resto do
> disco, sem gravar nada.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33_ROADMAP |
| **Date** | 2026-11-29 |
| **Author** | Roberto Dias Duarte, com a `sdd-define` v2.9.1 (modo autônomo, pedido do Roberto) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |
| **Fatia** | S1 (só leitura). A S2 (skill `sdd-roadmap`, gravação na padrão, ligação nas skills, starter, troca da tabela) tem DEFINE próprio depois |

Entrada: `sdd/features/BRAINSTORM_F33_ROADMAP.md` (D1–D9, P1–P12, G1–G4, M1–M3, V1 e a saída esperada), sobre
`sdd/features/ESCOPO_F33_ROADMAP.md` e `sdd/features/PESQUISA_F33_ROADMAP.md`.

---

## Problem Statement

Quem toca várias frentes no SDD Open não tem, por comando, a resposta para "o que faço agora?", "o que está aberto
e esquecido?" e "o plano escrito ainda é verdade?". A ordem e a pertinência das frentes só existem em listas à mão
(a tabela *Estado das frentes*, o cronograma, a memória de um agente) que descolam do repositório: em 29/11 a tabela
não tinha a F25, nem a F32, nem futuro, e mentia a data.

### O que foi medido (2026-11-29, só leitura)

- Open: 42 features; 15 com ledger (as 3 da F23 com último `parcial`, as outras `shipado`); 27 com documento e sem
  ledger, publicadas antes do ledger existir; 4 worktrees; 42 branches, 36 contidas na `main`.
- A fatia com id próprio grava `slice_id` no ledger (`F23B2_MODELO_POR_PAPEL/b2_v2.21.0.yaml`, `parcial`).
- O protótipo que casa worktree e feature pelo nome errou 2 de 2 no Open
  (`sdd/reports/evidence/F33_ROADMAP/prototipo-derivar.open.txt`).
- `trilha.sh` mede o diff fora dos documentos do SDD: uma frente só com BRAINSTORM ou DEFINE mede 0 linhas.
- Privado (só contagens): 84 features, 26 com último ledger `parcial`, 36 de 49 worktrees sem casamento pelo nome.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Roberto, no Open e no privado | Mantenedor com várias frentes abertas | Perde a ordem; a tabela à mão descola; o roadmap do privado mora na memória de um agente |
| Quem usa o pacote com uma feature só | Aluno | Não pode pagar nada por isto: sem `sdd/ROADMAP.md`, nada muda |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `roadmap.sh estado`, `proximo` e `lint`, só leitura, sem rede, com exit codes da convenção do pacote |
| **MUST** | Fila em markdown com leitor estrito (`formato: 1`, `corte:`, e por frente `features`, `depois de`, `branch`, `proxima`, `por que`, `decisao`) |
| **MUST** | Estado derivado na hora de documentos (`sdd/features/`, `sdd/archive/`, `sdd/reports/`), ledgers, worktrees e branches; nada de status escrito |
| **MUST** | Uma função só decide a próxima frente; dependência desconhecida e corte que não resolve bloqueiam |
| **MUST** | Sem `sdd/ROADMAP.md`, os três comandos saem `11` sem aviso; a fila do Open fica fora do pacote, o molde dentro |
| **MUST** | Bash 3.2 + python3 stdlib; a suíte passa no Windows (F16W) |
| **SHOULD** | Documentação EN e pt-BR e contrato em `sdd/WORKFLOW_CONTRACTS.yaml` |
| **SHOULD** | Rodada real no Open e no privado (só leitura; do privado só contagens) |

---

## Success Criteria

- [ ] As 4 telas aceitas no brainstorm (com a correção da Clarification C1) são reproduzidas a partir de uma fixture
      com o mesmo estado.
- [ ] Nenhum comando grava arquivo nem acessa a rede, provado por fixture (foto do diretório e remoto inválido).
- [ ] No Open, `estado`, `proximo` e `lint` rodam até o fim com uma fila de rascunho fora do git, em menos de 10 s
      cada, e o resultado bate à mão com a medição de 29/11 (evidência em `sdd/reports/evidence/F33_ROADMAP/`).
- [ ] No privado, `estado` e `lint` rodam até o fim só de leitura, com uma fila de rascunho numa pasta temporária;
      no repositório entram só contagens (frentes, avisos por tipo, tempo).
- [ ] Suíte inteira verde no Python 3.9 e no CI (macOS, Linux e Windows) e o publish-gate sobre o pacote montado.

---

## Acceptance Tests

> **Termos.** *Padrão* = `origin/<project.default_branch>` (slot do `sdd/config.yaml`, `main` sem ele); sem o remoto,
> a branch local de mesmo nome. *Fila* = `sdd/ROADMAP.md` lido da padrão. *Frente encerrada* = tem `decisao:`, ou o
> último ledger de cada uma das suas features é `shipado`, e em ambos os casos sem worktree nem branch dela aberta
> (aberta = ponta fora da padrão). *Aberta* = não encerrada e com documento, ledger ou branch. *Na fila sem
> começar* = nada no disco. *Fase* = a etapa mais alta com artefato entre as features da frente (Brainstorm,
> Define, Design, Build pelo `BUILD_REPORT`, Release pelo ledger), lida na branch declarada em `branch:` enquanto a
> frente está aberta e na padrão depois. *Corte*: tag ou data convertida num commit da padrão; feature anterior ao
> corte = o primeiro commit que criou um documento dela já está nesse commit. *Conserto pequeno* = `trilha.sh`
> diz `curta` e a worktree não criou documento de fase (BRAINSTORM, DEFINE, DESIGN, ESCOPO).
> Exit codes: `0` ok · `2` reprovou · `10` nada a fazer · `11` pulado · `20` bloqueado · `64` uso.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** a padrão não tem `sdd/ROADMAP.md`, **then** `estado`, `proximo` e `lint` **shall** sair `11` com uma linha `RESULTADO: PULADO` e nenhum aviso, nos dois casos: projeto sem a fila e projeto com a fila só numa worktree | test |
| AT-002 | Event-driven | **When** a pessoa roda `estado`, o script **shall** imprimir, por frente e na ordem da fila, a fase, as fatias publicadas (`slice_id` e versão de cada ledger, com `parcial` marcado), onde está (worktree, branch ou "espera <frente>"), a data do último movimento e a `proxima:`; terminar com "N frentes abertas · M na fila sem começar" e dizer de quando é a cópia da padrão lida | test |
| AT-003 | Event-driven | **When** a pessoa roda `proximo`, o script **shall** devolver uma frente só — a primeira da fila que não está encerrada e cujas dependências estão encerradas — com a próxima ação (a etapa depois da fase; com o último ledger `parcial`, a `proxima:` ou "decidir a próxima fatia") e o comando que a começa; e `estado` **shall** marcar a mesma frente; sem nenhuma, **shall** sair `10` | test |
| AT-004 | State-driven | **While** uma frente tem `decisao: encerrada` ou todos os últimos ledgers `shipado`, mas uma worktree ou branch dela continua aberta, ou um ledger dela está em `pausa`, o script **shall** tratá-la como aberta (vale o estado mais baixo) e o `lint` **shall** avisar o caso da decisão com worktree aberta | test |
| AT-005 | Unwanted | **If** um `depois de:` aponta para frente que não está na fila, ou o `corte:` não resolve num commit (tag inexistente, data antes do 1º commit), **then** `proximo` **shall** sair `20` nomeando a linha, e `lint` **shall** sair `2`; o caso nunca vale como satisfeito | test |
| AT-006 | Unwanted | **If** a fila tem `formato` diferente de `1` ou ausente, chave fora das 6 aceitas, `decisao` fora de `encerrada|descartada AAAA-MM-DD, motivo`, a mesma feature em duas frentes, frente sem `features:`, nome de feature ou de branch fora do molde (`[A-Za-z0-9_./-]`, sem começar por `-`), ou foi alterada numa branch que não é a padrão, **then** `lint` **shall** sair `2` com `sdd/ROADMAP.md, linha N`, o motivo e o conserto | test |
| AT-007 | State-driven | **While** há worktree ou branch aberta sem `branch:` correspondente na fila, `lint` **shall** avisar (exit `0`), salvo conserto pequeno; a worktree aberta **shall** contar mesmo anterior ao corte, e a branch sem worktree anterior ao corte **shall** ser ignorada | test |
| AT-008 | State-driven | **While** uma feature tem documento ou ledger na padrão, é posterior ao corte e não está em nenhuma frente, ou uma frente tem trabalho começado antes de a dependência estar encerrada, `lint` **shall** avisar (exit `0`); a feature anterior ao corte **shall** ser ignorada, com o corte dado por tag ou por data | test |
| AT-009 | Event-driven | **When** a pessoa roda `estado`, `proximo` ou `lint`, o script **shall** não gravar nada (a árvore, o `.git` fora de `FETCH_HEAD` e dos índices e os arquivos ficam iguais) nem acessar a rede (nenhum `fetch`, `ls-remote` ou `remote-` no `GIT_TRACE`), e **shall** reproduzir as 4 telas da amostra a partir da fixture do Open de 29/11 | test |
| AT-010 | Non-regression | The system **shall continue to** passar a suíte inteira, o `check-versions.py --base origin/main` e o publish-gate em modo CI sobre o pacote montado; o pacote **shall** conter `sdd/bin/roadmap.sh` e o molde da fila e **shall not** conter `sdd/ROADMAP.md` | test |

**Padrões considerados:**
- **While:** AT-004, AT-007 e AT-008.
- **If–Then:** AT-001, AT-005 e AT-006 (gatilho indesejado: fila ausente, referência quebrada, fila malformada ou
  editada fora da padrão).
- **Where:** N.A. — a S1 não tem opção nem variante de configuração além do slot `project.default_branch`, que é
  coberto como termo.

---

## Clarifications

### Session 2026-11-29

Roberto fechou no brainstorm D1–D9, P1–P12, G1–G4, M1–M3 e V1 e pediu para seguir o pipeline até a release,
avaliando e seguindo as recomendações e perguntando só o que for crítico. As dúvidas da varredura das 9 categorias
foram resolvidas pela evidência, sem pergunta nova:

- [x] C1 (dados) A fase da F23 na amostra dizia "Design", mas ela tem `BUILD_REPORT` e ledgers. → A fase é a etapa
      mais alta com artefato: a F23 aparece em **Release**, com a fatia `parcial` e a `proxima:`. A amostra é
      corrigida nessa linha; o resto das telas vale como está. Integrado em AT-002 e nos Termos.
- [x] C2 (terminologia) "Branch aberta" com merge por squash? → aberta = ponta fora da padrão; a branch de uma frente
      encerrada some do aviso quando a frente encerra (AT-004) ou quando é apagada. Integrado nos Termos.
- [x] C3 (edge cases) Fila presente só numa worktree (criada fora da padrão)? → `11` (AT-001); o `lint` da S1 não
      tem padrão para comparar. Integrado em AT-001.
- [x] C4 (restrições) Nomes vindos da fila viram argumento de `git`? → só depois do molde do AT-006 e sempre como
      argumento, nunca por `eval` nem concatenação em shell. Integrado em AT-006.
- [x] C5 (sinal de conclusão) A rodada no privado é AT? → não: fica fora do repositório e do CI; é critério de
      sucesso com evidência só de contagens, como na F32.
- [x] C6 (escopo) Uma fatia por DEFINE: a S2 tem DEFINE próprio, com a gravação (G3), o `branch:` na abertura (D9),
      a skill e a troca da tabela (D7).
- [x] C7 (NFR) "Rápido"? → menos de 10 s por comando no Open (critério de sucesso); o privado só mede e registra.

### Session 2026-11-29 (governança)

- [x] (governança) revisor fresco: N.A. — script local só de leitura que deriva o estado das frentes do git, dos documentos e dos ledgers; sem dinheiro, tributo, folha nem dado pessoal

### Segurança

- Nenhum gatilho do modo Define (login, rota pública, dado de terceiros, upload, IA, banco). S16 (texto virando código) é `sempre` e fica com a varredura; o DEFINE já cobre o lado negativo no AT-006 e na C4 (nome fora do molde reprova; nada de `eval`)

### Desempenho

- N.A. — sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f33_roadmap.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && test -f $P/sdd/bin/roadmap.sh && test ! -e $P/sdd/ROADMAP.md && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-001 a AT-009 ficam em `tests/test_f33_roadmap.py`, com repositórios git temporários como fixture e a contagem por
AT (`AT-nnn … (PASS n · FAIL n)`, F31); o AT-010 é a suíte inteira, o `check-versions.py`, o publish-gate sobre o
pacote montado e os dois `test` do pacote. O `test -f` existe porque o `unittest discover` do Python 3.9 sai 0 sem
nenhum teste. O pacote vem do `HEAD`: o gate roda depois do commit.

---

## Out of Scope

- Toda a S2: skill `sdd-roadmap`, verbo que grava a fila (G3), `branch:` gravado pela `sdd-new-session` (D9),
  chamadas na `sdd-release`, `sdd-handoff` e `sdd-checar-ambiente`, geração para o starter e a troca da tabela
  *Estado das frentes* pelo `sdd/ROADMAP.md` do Open (D7).
- O `sdd/ROADMAP.md` real do Open (nasce na S2; na S1 a prova usa fila de rascunho fora do git).
- Os itens YAGNI do brainstorm (prioridade automática, datas, GitHub, limite de WIP, aviso por N dias, total de
  fatias, `decisao: em espera`, ledger de encerramento, YAML, tabela gerada, meta e lead time, "não pareia com").
- O smoke com Playwright (F34) e a linha da F25 na tabela antiga.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 + python3 stdlib, no molde do `slot.sh` (saída UTF-8 e `\n` também no Windows, F16W2) | Python embutido; sem PyYAML |
| Technical | Só leitura e sem rede (V1) | Nada de `git fetch`, `git worktree prune` nem escrita em `.git` |
| Technical | Arquivo novo do pacote: duas linhas no `.gitattributes` e entrada no `MANIFEST.txt` (G3 do publish-gate) | `roadmap.sh`, molde, teste, docs |
| Technical | Documentos da frente na `main` e fora do pacote (`export-ignore`, F26) | `sdd/ROADMAP.md` com `export-ignore` já na S1, para a fila nunca entrar no pacote (D7) |
| Technical | Nenhuma atualização por instrução em prosa ao agente (P12) | A S1 é só o script; a S2 liga por chamada com exit code |
| Data | Repositório público; do privado só contagens | Evidência do privado fora do git; contagens no relatório |
| Process | Versão: a próxima depois da `v2.30.0`, conferida por `git ls-remote --tags origin` | Minor: comando novo no pacote |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap.sh`, molde da fila em `sdd/templates/`, `tests/test_f33_roadmap.py`, `docs/` (EN e pt-BR), `sdd/WORKFLOW_CONTRACTS.yaml`, `.gitattributes`, `MANIFEST.txt`, `CHANGELOG.md` | Pacote do método |
| **KB Domains** | nenhum | O repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Script local; nenhum prompt de produção nem chamada a modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir`, 2026-11-29 |
| **Governança** | N.A. — script local só de leitura das frentes, sem dinheiro, tributo, folha nem dado pessoal | revisor fresco, 2026-11-29 |
| **Segurança** | N.A. — sem login, rota pública, dado de terceiros, upload, IA nem banco (S16 já coberto no AT-006) | 2026-11-29 |
| **Desempenho** | N.A. — sem banco | 2026-11-29 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O primeiro commit que cria um documento da feature data a feature | Feature renomeada parece nova e gera aviso | [ ] rodada no Open |
| A-002 | Ler o git sem rede é rápido o bastante (< 10 s no Open) | Comando lento vira comando não usado | [ ] rodada no Open |
| A-003 | `git worktree list --porcelain` e `for-each-ref` dão o mesmo no Git Bash do Windows | Falha só no Windows | [ ] CI Windows |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Medido no Open e no privado |
| Users | 2 | Aluno com várias features não medido |
| Goals | 3 | Priorizados |
| Success | 3 | Telas, tempos, contagens |
| Scope | 3 | Fatia S1 com fronteira explícita para a S2 |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-11-29 | build | AT-009 reescrito como Event-driven: é comportamento novo (o script não existia), não não-regressão; a prova de rede passa a ser o `GIT_TRACE` (revisão R5 do DESIGN). O que o teste prova não muda |
| 1.0 | 2026-11-29 | sdd-define | Versão inicial, a partir do brainstorm; fatia S1 |

---

## Next Step

`/sdd-design sdd/features/DEFINE_F33_ROADMAP.md`
(UX review não se aplica: saída de terminal, sem interface visual; as telas foram aceitas no brainstorm.)
