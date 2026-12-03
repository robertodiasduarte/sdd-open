# DEFINE: F38 — Ficha da frente, prioridade e esforço na fila

> Cada frente da fila ganha uma ficha (`sdd/frentes/<ID>.md`, 7 seções fixas) e duas etiquetas na linha da fila:
> `prioridade` (alta, média, baixa) e `esforco` (formiga, girafa, elefante). O gravador grava a ficha no mesmo commit
> da linha; o leitor mostra as etiquetas e o `quadro --json` leva só o resumo (objetivo, benefícios, principais
> funções, prioridade, esforço). A sessão que abre a frente entrega o "Prompt de início" da ficha.
> Decisões em `sdd/features/BRAINSTORM_F38_FICHA_DA_FRENTE.md`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F38_FICHA_DA_FRENTE |
| **Date** | 2026-12-02 |
| **Author** | define-agent (decisões de produto do dono do projeto; o resto delegado) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A linha da fila diz a ordem e um "por que" de uma frase; não diz o objetivo, o que a frente traz, o que ela faz nem o
que já se sabe dela. Não há como marcar o quanto ela importa ou custa sem mexer na ordem. Quem abre a frente numa
sessão nova começa do zero, e quem olha o quadro publicado vê só o nome.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que mantém a fila | inclui e reordena frentes pela skill `sdd-roadmap` | não tem onde guardar o objetivo e o que já decidiu da frente |
| Sessão nova que abre a frente | agente rodando a `sdd-new-session` | começa sem contexto; o prompt de início se perde |
| Quem vê o quadro publicado | o próprio aluno ou o mentor, na plataforma | vê o nome da frente, sem objetivo nem tamanho |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Ficha `sdd/frentes/<ID>.md` com as 7 seções fixas, nesta ordem: Objetivo, Benefícios, Principais funções, Diagnóstico, Decisões, Perguntas abertas, Prompt de início; seção pode ficar vazia ("não sei"); molde em `sdd/templates/FICHA_FRENTE_TEMPLATE.md` |
| **MUST** | Chaves novas e opcionais na linha da fila: `prioridade: alta|média|baixa` e `esforco: formiga|girafa|elefante`; o leitor estrito reprova valor fora da lista |
| **MUST** | Prioridade é etiqueta: o `proximo` continua escolhendo pela posição; o `lint` avisa (sem reprovar) quando uma "alta" está abaixo de uma "baixa" entre frentes não encerradas |
| **MUST** | `estado` e `quadro` (texto) mostram prioridade e esforço; `quadro --json` e `estado --json` ganham `prioridade`, `esforco` e `ficha` (só `objetivo`, `beneficios`, `funcoes`, até 600 caracteres cada); `formato` continua 1 |
| **MUST** | Diagnóstico, Decisões, Perguntas abertas e Prompt de início nunca aparecem no JSON |
| **MUST** | A ficha não conta como documento de fase: frente só com ficha continua "sem começar" |
| **MUST** | `roadmap-gravar.sh`: `incluir … [--prioridade] [--esforco] [--ficha <arquivo>]`, `editar … [--prioridade] [--esforco]` e o verbo novo `ficha <ID> --de <arquivo>`; a ficha entra no MESMO commit da linha; mesmo protocolo de OK, push sem força e conflito |
| **MUST** | `roadmap.sh ficha <ID> [--prompt]` mostra a ficha da branch padrão (ou só o Prompt de início); `roadmap.sh ficha --checar <arquivo>` valida uma ficha |
| **MUST** | Skill `sdd-roadmap`, modo Incluir: monta a ficha com o aluno (objetivo, benefícios, funções; prioridade; esforço), uma pergunta curta por vez, "não sei" deixa vazio; skill `sdd-new-session`, modo "Abrir frente": lê a ficha e entrega o Prompt de início na resposta final |
| **SHOULD** | No quadro em texto, a coluna "DEPOIS" passa a se chamar "NÃO INICIADO" (mesmo nome do quadro publicado); a chave do JSON continua `depois` |
| **SHOULD** | Aviso G14 na skill `sdd-roadmap` e na doc: a ficha não leva dado pessoal de terceiros; regravar não apaga o histórico do git |
| **SHOULD** | Documentação (`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`) e o molde da fila com as chaves novas |

---

## Success Criteria

- [ ] Uma fila sem as chaves novas e sem fichas dá o mesmo `quadro --json` de antes, a não ser pelas 3 chaves novas em `null` por frente.
- [ ] 0 ocorrências do texto das 4 seções privadas no JSON, conferidas com marcadores únicos numa ficha de teste.
- [ ] 1 commit só na branch padrão para `incluir --ficha` (2 arquivos) e para `ficha --de` (1 arquivo).
- [ ] As suítes da F33 (S1, S2 e S3) continuam verdes; a suíte inteira verde no piso (Python 3.9, bash 3.2).

---

## Acceptance Tests

| ID | Scenario (EARS) | Gate |
|----|-----------------|------|
| AT-001 | **When** a fila tem `- prioridade: alta` e `- esforco: girafa` numa frente, `roadmap.sh estado` e `quadro` **shall** mostrar "prioridade alta" e "esforço girafa" na linha da frente, e o `quadro --json` **shall** trazer `"prioridade": "alta"` e `"esforco": "girafa"` com `"formato": 1` | test |
| AT-002 | **If** `prioridade` ou `esforco` tem valor fora da lista, **then** o `roadmap.sh lint` **shall** reprovar (2) citando a linha e o conserto, e o `roadmap-gravar.sh` **shall** recusar (2) sem criar commit | test |
| AT-003 | **While** uma frente "alta" está abaixo de uma "baixa" (as duas não encerradas), o `lint` **shall** sair 0 com um aviso que cita as duas, e o `proximo` **shall continue to** escolher a primeira pela posição | test |
| AT-004 | **Where** existe `sdd/frentes/<ID>.md` na branch padrão, o `quadro --json` **shall** trazer `ficha.objetivo`, `ficha.beneficios` e `ficha.funcoes` (cada um com até 600 caracteres, cortado com "…") e **shall not** trazer o texto de Diagnóstico, Decisões, Perguntas abertas nem Prompt de início | test |
| AT-005 | The system **shall continue to** dar "sem começar" (coluna `depois`/`proximo`) a uma frente que só tem a ficha, sem ESCOPO, BRAINSTORM, DEFINE, DESIGN, worktree nem branch | test |
| AT-006 | **When** o gravador roda `incluir <ID> … --ficha <arq> --push` ou `ficha <ID> --de <arq> --push`, ele **shall** criar um commit só na branch padrão com a fila e a ficha (ou só a ficha); **if** a ficha é inválida ou a frente não existe (no verbo `ficha`), **then** ele **shall** recusar (2) sem enviar | test |
| AT-007 | **If** a ficha da frente mudou na branch padrão entre a 1ª e a 2ª tentativa de envio, **then** o gravador **shall** parar (20) sem sobrescrever | test |
| AT-008 | **When** `roadmap.sh ficha <ID> --prompt` roda, ele **shall** imprimir só o Prompt de início da ficha da branch padrão; **if** a frente não tem ficha, **then** ele **shall** sair 11 (PULADO) | test |
| AT-009 | The system **shall continue to** aceitar a fila e o JSON de antes: fila sem as chaves novas lida igual; as chaves antigas do JSON com os mesmos valores; as suítes da F33 verdes | test |
| AT-010 | **When** o aluno inclui uma frente pela `sdd-roadmap` ou abre uma pela `sdd-new-session`, as skills **shall** trazer as instruções da ficha (perguntas curtas, "não sei" deixa vazio; o Prompt de início entregue na resposta final) e o molde da ficha **shall** existir no pacote | test |

Considerados: **While** (AT-003); **If–Then** (AT-002, AT-006, AT-007, AT-008); **Where** (AT-004); **shall continue
to** (AT-003, AT-005, AT-009).

---

## Clarifications

### Session 2026-12-02

- [x] (dados) Onde mora a ficha? → `sdd/frentes/<ID>.md` na branch padrão, ao lado da fila (delegada; BRAINSTORM, abordagem A)
- [x] (terminologia) Chave com ou sem cedilha? → `esforco`, como `proxima` e `decisao`; o leitor aceita `esforço` como a mesma chave e o gravador escreve `esforco` (delegada)
- [x] (dados) `média` ou `media`? → a fila aceita as duas e o gravador escreve `média`; o JSON leva o código sem acento (`media`), que a plataforma valida (delegada)
- [x] (restrições) Teto do texto no JSON? → 600 caracteres por campo, cortado com "…"; o corpo publicado tem teto de 64 KB do lado da plataforma (delegada; AT-004)
- [x] (UX) Seção vazia? → vale; no JSON vira `null` (delegada)
- [x] (escopo) A coluna "DEPOIS" do quadro em texto muda de nome? → sim, "NÃO INICIADO", como no quadro publicado (decisão do dono do projeto para o quadro, aplicada aqui por coerência; SHOULD)

### Session 2026-12-02 (governança)

- [x] (governança) REVISADO — revisor fresco: 0 lacunas, 19 N.A.; G14 (dado pessoal em texto livre que fica no histórico do git e na cópia publicada) na 2ª camada, aceito como aviso na skill `sdd-roadmap` e na doc: a ficha não leva dado pessoal de terceiros, e regravar não apaga o histórico (`sdd/reviews/GOVERNANCA_REVIEW_F38_FICHA_DA_FRENTE.md`)

### Segurança

- [x] (segurança) gatilhos: dado-de-terceiros (a ficha é texto livre do aluno e pode ter o que não deve sair do repositório)
- [x] (segurança) S-privacidade aplicado → AT-004 (só 3 seções saem; as 4 privadas nunca, com marcador único no teste)
- [x] (segurança) S12 aplicado → AT-004 (o texto sai como texto JSON; quem renderiza escapa; o Open não monta HTML)

### Desempenho

- [x] (desempenho) N.A. — sem banco; a leitura das fichas é um `git ls-tree` e um `git cat-file` por ficha

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f38_ficha_da_frente.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P="$(bash scripts/montar-pacote.sh)" && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh "$P" && test -f "$P/sdd/templates/FICHA_FRENTE_TEMPLATE.md" && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f38_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f33*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** cada AT tem um método `test_at0NN_*` em `tests/test_f38_ficha_da_frente.py`, com repositório e
remoto temporários (molde das suítes da F33). AT-010 é teste de texto das skills e do pacote.

**Baseline vermelho:** antes do Build, `tests/test_f38_ficha_da_frente.py` não existe e o `cmd` sai ≠ 0 no primeiro
termo; cada AT roda contra o `roadmap.sh`/`roadmap-gravar.sh` de `origin/main` e tem de falhar (o AT-005 e o AT-009,
de contrato que fica, passam nos dois lados na parte "continua").

---

## Out of Scope

- O lado da plataforma (painel lateral, banco, edge): é outra fatia, fora deste repositório.
- Reordenar pela prioridade; prioridade numérica; seções livres na ficha; histórico da ficha além do git.
- Subir o `formato` do JSON.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Público | Exemplos e fixtures inventados (loja, blog); nada do projeto privado | testes e docs |
| Technical | bash 3.2, Python 3.9 stdlib, Windows pelo Git Bash; o gravador continua sem tocar em pasta de trabalho (commit por índice temporário) | AT-006 |
| Contrato | `formato: 1` da fila e do JSON; chaves antigas do JSON iguais; leitor estrito continua recusando chave desconhecida (fila escrita por versão nova lida por versão velha cai no aviso de atualizar, que já existe) | AT-009 |
| Privacidade | Só objetivo, benefícios e principais funções saem no JSON | AT-004 |
| Versão | skills `sdd-roadmap` e `sdd-new-session` com versão nova; versão nova do Open (minor) | `check-versions.py` no gate |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/roadmap.sh`, `sdd/bin/roadmap-gravar.sh`, `sdd/templates/FICHA_FRENTE_TEMPLATE.md`, `sdd/templates/ROADMAP_TEMPLATE.md`, `.agents/skills/sdd-roadmap/`, `.agents/skills/sdd-new-session/`, `docs/fronts-queue.md`, `docs/pt-BR/fronts-queue.md`, `MANIFEST.txt`, `tests/test_f38_ficha_da_frente.py` e os testes da F33 que conferem o rótulo "DEPOIS" | abordagem A |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | o "Prompt de início" é texto do aluno para a sessão dele, não prompt de produção |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | pulada — o leitor e o gravador foram lidos inteiros neste Define (`roadmap.sh` 1115 linhas, `roadmap-gravar.sh` 537); os contratos que ficam estão no AT-009 | — |
| **Governança** | GOVERNANCA_REVIEW_F38_FICHA_DA_FRENTE.md — 0 lacunas · G14 na 2ª camada aceito como aviso (skill e doc) | revisor fresco, 2026-12-02 |
| **Segurança** | 2 aplicados (privacidade das 4 seções, S12) · 0 recusados · 0 adiados | 2026-12-02 — gatilho dado-de-terceiros |
| **Desempenho** | N.A. — sem banco | 2026-12-02 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Quem recebe o `quadro --json` ignora chave nova (a edge da plataforma só exige `formato: 1`) | consumidor estrito recusaria; o Design confere os consumidores conhecidos | [ ] |
| A-002 | Nenhum teste fora da F33 confere o rótulo "DEPOIS" do quadro em texto | teste a mais para ajustar | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | lido no leitor e no gravador |
| Users | 3 | três leitores |
| Goals | 3 | decisões de produto fechadas pelo dono |
| Success | 3 | contagens e marcadores verificáveis |
| Scope | 2 | o texto das perguntas da skill só se julga lendo |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-02 | define-agent | AT-001 a AT-010 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_F38_FICHA_DA_FRENTE.md`. UX review: a interface é texto de terminal e
perguntas da skill; os critérios de fala estão no AT-010 e na `skill-lint.py --conversa`.
