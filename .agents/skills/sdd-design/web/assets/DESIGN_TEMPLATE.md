# DESIGN: {Feature Name}

> Technical design for implementing {Feature Name}

## Metadata

| Attribute | Value |
|---|---|
| **Feature** | {FEATURE_NAME} |
| **Date** | {YYYY-MM-DD} |
| **Author** | SDD Design by RDD |
| **BRAINSTORM** | `{BRAINSTORM_FILE}` |
| **DEFINE** | `{DEFINE_FILE}` |
| **UX REVIEW** | `{UX_REVIEW_FILE or N/A}` |
| **LLM Prompts** | {true / false} |
| **Status** | {Draft / Needs Clarification / Ready for Build} |

---

## Architecture Overview

```text
{ASCII architecture diagram}
```

---

## Components

| Component | Purpose | Technology / Pattern | Inputs | Outputs | Dependencies |
|---|---|---|---|---|---|
| {component} | {responsibility} | {stack/pattern} | {inputs} | {outputs} | {dependencies} |

---

## Key Decisions

### Decision 1: {Decision Name}

| Attribute | Value |
|---|---|
| **Status** | Accepted |
| **Date** | {YYYY-MM-DD} |
| **Source** | {DEFINE / UX Review / technical clarification / project evidence} |

**Context:** {why this decision is needed}

**Premissas:** (só quando a decisão depende de comportamento externo ou de dado; senão, `nenhuma`)
- {o que a decisão supõe} — origem: codigo `{arquivo:linha}` · estado: conferida
- {o que a decisão supõe} — origem: informado `{quem, data}` · estado: pendente

> Origem: `codigo` com `arquivo:linha`; `dados` com a consulta; `documentado` com o link ou `documento §seção`;
> `informado` com quem disse e a data. Estado: `conferida` ou `pendente`. O campo Source acima diz de onde veio a
> decisão; as premissas dizem em que ela se apoia.

**Choice:** {what will be done}

**Rationale:** {why this choice fits the requirements and project}

**Alternatives Rejected:**
1. {alternative} — {reason}
2. {alternative or N/A} — {reason}

**Consequences:**
- {trade-off accepted}
- {benefit gained}

{Repeat only for significant decisions.}

---

## File Manifest

| # | File | Action | Purpose | Agent / Owner | Dependencies |
|---:|---|---|---|---|---|
| 1 | `{real/path}` | Create / Modify / Delete | {purpose} | {agent or (general)} | None |
| 2 | `{real/path}` | Create / Modify / Delete | {purpose} | {agent or (general)} | 1 |

**Total Files:** {N}

### Agent Assignment Rationale

> Condicional: preencha quando há quem leia esta seção (a fase Build, quando o harness tem agentes
> especialistas); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

| Agent / Owner | Files Assigned | Why |
|---|---|---|
| {agent or (general)} | {manifest ids} | {evidence-based rationale} |

**Agent Discovery:** {scanned source and matching rule, or `Not available`}

---

## Tarefas em palavras simples

> O que o cartão de retomada mostra antes de cada tarefa do Build: uma linha por `#` do manifest, cada texto com até 160
> caracteres, sem nome de arquivo nem termo do método. Exemplo, para a tarefa que documenta os códigos de saída de um
> comando: "Explicar, no manual, o que significa cada resposta que o comando do cartão dá ao terminar."

| # | O que muda | Pronto quando |
|---|---|---|
| 1 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |
| 2 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |

---

## Recuperação

> Exigida **por efeito**, não pelo número de camadas: uma linha para cada linha do manifest nas pastas
> `supabase/migrations` e `supabase/functions` ou no glob `layers: sql:` da configuração do projeto, e para todo cron e toda escrita em
> dado de produção. `#` é o do manifest. Reversível? é `sim` ou `não`; a operação irreversível é aceita com a
> estratégia escrita em Como desfazer (backup antes, com a restauração conferida; publicação em duas etapas; janela).
> Sem efeito persistente: `N.A. — <motivo>`.

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| {n} | {o que muda e onde: tabela, função, agendamento} | {o comando ou a migration de volta · ou a estratégia} | sim |

---

## Code Patterns

### Pattern 1: {Pattern Name}

```{language}
{copy-paste-ready pattern, not full implementation}
```

### Pattern 2: {Pattern Name or N/A}

```{language}
{pattern or omit section when genuinely unnecessary}
```

---

{INSERT `## LLM Prompts` HERE ONLY WHEN LLM Prompts=true, following references/llm-prompts.md}

## Data Flow

```text
1. {step}
   │
   ▼
2. {step}
   │
   ▼
3. {step}
```

---

## Integration Points

| External System | Integration Type | Authentication | Direction | Failure / Retry |
|---|---|---|---|---|
| {system or None} | {REST / SDK / Queue / DB / N/A} | {method / N/A} | {in/out/bidirectional} | {behavior} |

---

## Interfaces entre camadas

> Exigida quando o manifest toca 2 ou mais camadas de `layers:` da configuração do projeto: uma linha por fronteira
> entre as camadas. Criada em é o `#` do manifest que cria a interface, ou `existente` quando a frente só usa uma que
> já existia. Com 1 camada, ou sem camadas declaradas: `N.A. — <motivo>`.

| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |
|---|---|---|---|---|
| {nome da RPC, rota ou função} | {parâmetros e tipos} | {campos e tipos da resposta, e o erro} | {camada e arquivo} | {n} |

---

## Testing Strategy

| Test Type | Scope / Requirement | Files | Tools | Pass Signal |
|---|---|---|---|---|
| Unit | {scope} | `{path}` | {tool} | {objective signal} |
| Integration | {scope} | `{path}` | {tool} | {objective signal} |
| E2E / Verify Gate | {scope} | `{path or N/A}` | {tool/method} | {signal from DEFINE} |

---

## Error Handling

| Error Type | Detection | Handling Strategy | Retry? | Observability |
|---|---|---|---|---|
| {error} | {signal} | {handling} | Yes / No / N/A | {log/metric/trace} |

---

## Configuration

> Condicional: preencha quando há quem leia esta seção (o código que lê chave, variável ou arquivo de configuração
> novo); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

| Config Key | Type | Source / Default | Sensitive? | Description |
|---|---|---|---|---|
| `{key or N/A}` | {type} | {source/default} | Yes / No | {purpose} |

---

## Security Considerations

- {specific consideration and mitigation}
- {specific consideration and mitigation}
- {additional item or N/A}

---

## Observability

> Condicional: preencha quando há quem leia esta seção (quem acompanha log, métrica ou alerta do que a feature
> faz); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

| Aspect | Implementation | Signal / Why |
|---|---|---|
| Logging | {approach} | {what it diagnoses} |
| Metrics | {approach} | {what it measures} |
| Tracing | {approach or N/A} | {what it follows} |

---

## Requirements Traceability

| Requirement / AT | Design Element | Test / Gate |
|---|---|---|
| {MUST / AT-001} | {component/decision/file} | {test/gate} |

---

## Risks and Mitigations

| Risk | Impact | Mitigation | Residual Risk |
|---|---|---|---|
| {risk} | {impact} | {mitigation} | {residual} |

---

## Advisor Ledger

{Use only if a formal external design review occurred. Otherwise: `None — no formal external design review.`}

> Com os scripts de revisão do método, a revisão vai no ledger da revisão da frente, com a rodada `D<n>` e a classe
> de cada achado, e a conclusão leva o hash do DESIGN. Esta seção é o registro da revisão feita sem eles.

---

## Revision History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | {YYYY-MM-DD} | SDD Design by RDD | Initial version |

---

## Next Step

Execute o **SDD Build by RDD**.
