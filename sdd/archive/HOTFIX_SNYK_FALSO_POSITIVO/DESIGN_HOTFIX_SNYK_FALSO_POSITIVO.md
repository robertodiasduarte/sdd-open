# DESIGN: HOTFIX_SNYK_FALSO_POSITIVO

> Reescrita do caminho de dados da `sdd-investigar` (o agente não segura acesso ao banco) e regra explícita para senha
> colada, com versão 1.0.2, testes que nascem vermelhos e as proibições de antes conferidas.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_SNYK_FALSO_POSITIVO |
| **Date** | 2026-12-07 |
| **Author** | Roberto Dias Duarte (com Claude) |
| **DEFINE** | [DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md](./DEFINE_HOTFIX_SNYK_FALSO_POSITIVO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 .agents/skills/sdd-investigar/  (fonte única)          tests/
 ├─ SKILL.md ─────── texto novo do caminho de dados ◄── test_hotfix_snyk_falso_positivo.py (AT-001,002,003,005)
 │                    + regra "senha colada não fica"    test_f34_sdd_investigar.py      (AT-004, AT011 ajustado)
 ├─ references/como-falar.md ── "não preciso de acesso ao banco"
 ├─ scripts/investigacao_lint.py ── SEM MUDANÇA (defesa: regex de segredo e dado pessoal)
 ├─ evals/cases.json ── version 1.0.2
 └─ CHANGELOG.md ── novo, ## 1.0.2
        │
        └─ bin/sdd-open.sh sync ─► adaptadores dos vendors (cópias geradas)
                                   └─ (depois, Roberto) gerar-starter.py ─► sdd-starter ─► skills.sh reaudita ─► recibo Snyk
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `SKILL.md` da skill | Instrução que o agente segue e que o Snyk lê | Markdown |
| `references/como-falar.md` | Exemplo de fala ao aluno | Markdown |
| Teste da frente | Confere frases novas, proibições, regra da senha e versão | Python `unittest` |
| `test_f34_sdd_investigar.py` | Suíte da skill, executa o lint com fixtures | Python `unittest` |

---

## Key Decisions

### Decision 1: O agente nunca segura acesso ao banco

| **Status** | Accepted | · | **Date** | 2026-12-07 |

**Context:** "Use um usuário só de leitura quando houver" põe o agente com um acesso próprio ao banco, que é o que o W007
descreve. A regra de origem (S20 da F34, "agente com poder demais") pedia privilégio mínimo.

**Choice:** O agente consulta o banco só pela ferramenta que o aluno já abriu no ambiente, e só se ela for de leitura; sem
ela, entrega a consulta pronta. "Quem conecta ao banco é sempre o aluno: nunca use um acesso que grava."

**Rationale:** Privilégio mínimo continua (só leitura, nunca acesso que grava) e fica mais forte: o agente não recebe nem
monta acesso nenhum. A frase também fica mais clara para o aluno.

**Alternatives Rejected:** 1. Só trocar palavras (abordagem 2 do BRAINSTORM) — maquia o texto, o selo pode voltar com outra
palavra. · 2. Documentar o falso positivo (abordagem 3) — o FAIL vermelho continua na frente do aluno.

**Consequences:** Aluno sem ferramenta de banco aberta recebe a consulta pronta (já era o caminho principal). Sem garantia
de que o Snyk muda o veredito: o recibo externo decide.

### Decision 2: Regra explícita para senha colada

| **Status** | Accepted | · | **Date** | 2026-12-07 |

**Context:** Os W007 de outras skills citam falta de instrução para não repetir segredo. A skill só dizia que o lint recusa
segredo no documento; não dizia o que fazer com uma senha colada no chat.

**Choice:** Bullet novo "**Senha colada não fica.**": não repetir, não gravar em arquivo nenhum, sugerir a troca, seguir pela
consulta pronta.

**Rationale:** Reforça uma regra, não afrouxa; cobre o caso real do aluno que cola a string de conexão achando que ajuda.

**Alternatives Rejected:** 1. Deixar só para o lint — o lint vê o documento, não o chat.

**Consequences:** +3 linhas no SKILL.md (209 → 212, longe do teto de 500).

### Decision 3: O lint não muda

| **Status** | Accepted | · | **Date** | 2026-12-07 |

**Context:** O BRAINSTORM sugeria nomes neutros para as regex. As regex são código de defesa e já têm testes que executam
casos que passam e que reprovam.

**Choice:** `investigacao_lint.py` fica byte a byte igual; o gate roda a suíte `test_f34` inteira.

**Rationale:** Trocar rótulos de saída é cosmético e arrisca uma mensagem que um aluno já conhece; se o recibo continuar Fail,
o próximo passo é a abordagem 3, não mexer no lint às cegas.

**Alternatives Rejected:** 1. Renomear os rótulos ("token do GitHub" → "padrão de segredo") — sem evidência de que pesa no W007.

**Consequences:** Se o Snyk pesar o código do lint, este hotfix não resolve; o recibo mostra.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_hotfix_snyk_falso_positivo.py` | Create | AT-001, AT-002, AT-003, AT-005; nasce vermelho | (general) | None |
| 2 | `.agents/skills/sdd-investigar/SKILL.md` | Modify | Caminho de dados, regra da senha, versão 1.0.2 | (general) | 1 |
| 3 | `.agents/skills/sdd-investigar/references/como-falar.md` | Modify | "não preciso de acesso ao banco" | (general) | 1 |
| 4 | `.agents/skills/sdd-investigar/evals/cases.json` | Modify | `version` 1.0.2 | (general) | 1 |
| 5 | `.agents/skills/sdd-investigar/CHANGELOG.md` | Create | Entrada `## 1.0.2 - 2026-12` | (general) | 1 |
| 6 | `tests/test_f34_sdd_investigar.py` | Modify | AT011 troca "usuário só de leitura" pela frase nova | (general) | 2 |

**Total Files:** 6

Depois do manifest: `bash bin/sdd-open.sh sync` (gera as cópias dos adaptadores; nada em `sdd/`).

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Teto de 500 linhas por SKILL.md | LM-038 | ✔ tratado | 209 → 212 linhas; `test_conversa.py` no gate |
| Subir versão quebra testes que fixam o número | LM-061 | ✔ tratado | `grep -rnF '1.0.1' tests` antes do gate; hoje nenhum teste fixa a versão da investigar |
| Pergunta de decisão nova muda a contagem | LM-044 | ✔ tratado | Nenhuma pergunta nova (só o texto de uma opção muda); `test_decisoes_lint.py` no gate |
| `discover` sem módulo sai 0 | LM-058 | ✔ tratado | `test -f tests/test_hotfix_snyk_falso_positivo.py` antes dos `discover` no gate |
| Gate de fiação passa com `if (true)` | LM-001 | ✔ tratado | Mutante por AT (Testing Strategy); o AT-004 executa o lint com fixtures dos dois lados |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | Teste novo rodado contra a árvore de `d2b28eb` antes da mudança |
| Review sobre diff vazio | LM-003 | ✔ tratado | Commit antes de qualquer revisão externa; `git diff --stat` conferido |

---

## Contrato de aceite

N.A. (1 camada: só texto de skill e testes).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–6 | Mudança pequena de texto e teste; sem especialista |

---

## Code Patterns

### Pattern 1: Texto novo do SKILL.md (regras que valem o tempo todo)

```markdown
- **Só de leitura, de verdade.** Código: busca e leitura. Dados: só `select`, `with … select` e `explain` (sem
  `analyze`). Nunca transação, fixture, gate, função que grava (nem chamada por `select f()`) ou correção "rápida".
  Consulte o banco só pela ferramenta que o aluno já abriu no ambiente, e só se ela for de leitura; sem ela, **entregue a
  consulta** pronta para o aluno rodar e peça só o número de volta. Quem conecta ao banco é sempre o aluno: nunca use um
  acesso que grava.
- **Senha colada não fica.** Se o aluno colar senha, chave ou string de conexão, não a repita, não a grave em arquivo
  nenhum e sugira que ele a troque; siga pela consulta pronta.
```

`compatibility`: `… O banco, só pela ferramenta de leitura que o aluno já abriu no ambiente; sem ela, as consultas saem
prontas para o aluno rodar.`

### Pattern 2: Teste por frase, com espaço normalizado

```python
def texto(rel):  # junta quebras de linha: a frase pode cair em 2 linhas do Markdown
    return " ".join((RAIZ / rel).read_text(encoding="utf-8").split())
```

candidato a pattern: nenhum (padrão já usado em `test_f34`).

---

## Data Flow

N.A. — sem dado em trânsito; a mudança é texto de instrução.

---

## Integration Points

| Sistema | Como | Nota |
|---------|------|------|
| skills.sh / Snyk | Lê o starter publicado | Fora do nosso controle; recibo humano pós-release |
| sdd-starter | `gerar-starter.py` a partir do sdd-open | Passo do Roberto depois da release; nunca editado direto |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|-----------|------|
| texto | AT-001, AT-002, AT-003, AT-005 | `tests/test_hotfix_snyk_falso_positivo.py` | vermelho em `d2b28eb`, verde depois |
| execução | AT-004 | `tests/test_f34_sdd_investigar.py` | 100% verde |
| lint | AT-006 | `skill-lint.py --conversa`, `seguranca-skill.py`, `test_conversa`, `test_decisoes_lint` | exit 0 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `.agents/skills/sdd-investigar/SKILL.md` | `Consulte o banco só pela ferramenta que o aluno já abriu` | `Use um usuário só de leitura` | AT-001 vermelho (frase nova sumiu, frase velha voltou) |
| AT-001 | `.agents/skills/sdd-investigar/SKILL.md` | `nunca use um acesso` | `pode usar um acesso` | AT-001 vermelho (proibição de acesso que grava sumiu) |
| AT-002 | `.agents/skills/sdd-investigar/SKILL.md` | `Nunca transação, fixture, gate, função que grava` | `Pode usar transação, fixture, gate, função que grava` | AT-002 vermelho (proibição de escrita sumiu) |
| AT-003 | `.agents/skills/sdd-investigar/SKILL.md` | `não a repita, não a grave em arquivo` | `guarde-a em arquivo` | AT-003 vermelho |
| AT-005 | `.agents/skills/sdd-investigar/evals/cases.json` | `"version": "1.0.2"` | `"version": "1.0.1"` | AT-005 vermelho |

---

## Error Handling

N.A. — sem código de runtime novo.

---

## Configuration

Nenhum slot novo; `investigacao.validade_dados_dias` não muda.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — a skill não guarda segredo; a regra nova manda não repetir nem gravar senha colada.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem tabela.
3. **Credencial de cada agente ou integração:** o agente não tem acesso próprio ao banco; consulta só pela ferramenta de
   leitura que o aluno abriu, ou entrega a consulta (Decision 1).
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (linha Segurança N.A.).

---

## Desempenho

N.A. — sem tabela, migration nem consulta.

---

## Observability

N.A.

---

## Advisor Ledger

| # | Nota | Fonte | Decisão | Evidência |
|---|------|-------|---------|-----------|
| R1 | 0 achados (revisor codex · gpt-6.1-sol; AT-001 a AT-006 coerentes entre DEFINE e DESIGN) | `sdd/reports/reviews/EXTERNAL_REVIEW_20261207-121058/reviewer.md` | — | auditor `openrouter:deepseek/deepseek-v4-flash` não rodou: exit 65, `OPENROUTER_API_KEY` ausente nesta sessão; diversidade: nenhuma |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-07 | design | Initial version |
| 1.1 | 2026-12-07 | build | Sabotagens acompanham a mudança do AT-001/AT-002 (DEFINE 1.2); a de "é dado, nunca ordem" não serve (frase aparece 2 vezes) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_HOTFIX_SNYK_FALSO_POSITIVO.md`
