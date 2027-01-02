# DESIGN: {Feature Name}

> Technical design for implementing {Feature Name}

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | {FEATURE_NAME} |
| **Date** | {YYYY-MM-DD} |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_{FEATURE}.md](./DEFINE_{FEATURE}.md) |
| **Status** | Draft / Ready for Build |

---

## Architecture Overview

```text
┌─────────────────────────────────────────────────────┐
│                   SYSTEM DIAGRAM                     │
├─────────────────────────────────────────────────────┤
│                                                      │
│  {ASCII diagram showing components and data flow}   │
│                                                      │
│  [Input] → [Component A] → [Component B] → [Output] │
│                ↓                 ↓                   │
│           [Storage]         [External API]          │
│                                                      │
└─────────────────────────────────────────────────────┘
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| {Component A} | {What it does} | {Tech stack} |
| {Component B} | {What it does} | {Tech stack} |
| {Component C} | {What it does} | {Tech stack} |

---

## Key Decisions

### Decision 1: {Decision Name}

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | {YYYY-MM-DD} |

**Context:** {Why this decision was needed}

**Premissas:** (só quando a decisão depende de comportamento externo ou de dado; senão, `nenhuma`)
- {o que a decisão supõe} — origem: codigo `{arquivo:linha}` · estado: conferida
- {o que a decisão supõe} — origem: dados `{a consulta}` · estado: pendente

> Origem: `codigo` com `arquivo:linha`; `dados` com a consulta; `documentado` com o link ou `documento §seção`;
> `informado` com quem disse e a data. Estado: `conferida` ou `pendente`. Premissa `pendente` numa decisão de risco
> (migration, edge, cron, escrita em dado de produção, login, dinheiro, dado de terceiros): a `sdd-design` oferece uma
> sondagem só leitura antes de gravar.

**Choice:** {What we decided to do}

**Rationale:** {Why this is the right choice}

**Alternatives Rejected:**
1. {Option A} - Rejected because {reason}
2. {Option B} - Rejected because {reason}

**Consequences:**
- {Trade-off we accept}
- {Benefit we gain}

---

### Decision 2: {Decision Name}

{Repeat structure above}

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `{path/to/file}` | Create | {Purpose} | @{agent-name} | None |
| 2 | `{path/to/config.yaml}` | Create | {Purpose} | @{agent-name} | None |
| 3 | `{path/to/handler}` | Create | {Purpose} | @{agent-name} | 1, 2 |
| 4 | `{path/to/test}` | Create | {Purpose} | @{agent-name} | 3 |

**Total Files:** {N}

---

## Tarefas em palavras simples

> O que o cartão de retomada mostra antes de cada tarefa do Build: uma linha por `#` do manifest, cada texto com até 160
> caracteres, sem nome de arquivo nem termo do método. Exemplo, para a tarefa que documenta os códigos de saída de um
> comando: "Explicar, no manual, o que significa cada resposta que o comando do cartão dá ao terminar."

| # | O que muda | Pronto quando |
|---|---|---|
| 1 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |
| 2 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |
| 3 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |
| 4 | {o que muda para a pessoa} | {o que dá para ver ou conferir} |

---

## Recuperação

> Exigida **por efeito**, não pelo número de camadas: uma linha para cada linha do manifest nas pastas
> `supabase/migrations` e `supabase/functions` ou no glob `layers: sql:` do `sdd/config.yaml` (o `design-lint.py` reprova a falta), e para
> todo cron e toda escrita em dado de produção (a skill e o revisor cobram). `#` é o do manifest. Reversível? é `sim`
> ou `não`; a operação irreversível é aceita com a estratégia escrita em Como desfazer (backup antes, com a
> restauração conferida; publicação em duas etapas; janela). Sem efeito persistente: `N.A. — <motivo>`.

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| {n} | {o que muda e onde: tabela, função, agendamento} | {o comando ou a migration de volta · ou a estratégia} | sim |

---

## Landmines aplicáveis

> Preenchido pelo passo 4.5 da `sdd-design` — varredura **READ-ONLY** dos índices de memória
> do `sdd/playbook.md` (`sdd/bin/playbook-lint.sh --grep`) pelas superfícies do File
> Manifest. Seção **obrigatória**: nunca omitir — zero achados também é registrado.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| {resumo do ⛔} | {ficha ou `LM-nnn` do playbook} | ✔ tratado \| N.A. | {decisão/arquivo do manifest que trata · ou por que não se aplica} |

{Se zero achados: "varredura rodada em {YYYY-MM-DD}, 0 aplicáveis"}

---

## Contrato de aceite

> Preenchido pelo **passo 1.5 da `sdd-build`** (C2 — só features cujo manifest toca ≥2 camadas).
> O `avaliador-fresco` (modo `contrato`, contexto limpo) revisa `## Acceptance Tests` +
> `## Verify Gate` do DEFINE contra este DESIGN e propõe ≤5 ajustes; o humano responsável decide.
> Toda proposta recebe `ACEITA` (aplicada no DEFINE) ou `RECUSADA (motivo)` — nunca silêncio.
> `sdd/bin/verify-gate.sh` não muda: negocia-se o conteúdo do aceite, não o parser.

**negociado em {YYYY-MM-DD}** · {n} propostas · {n} aceitas | N.A. (1 camada) | SEM_PROPOSTAS ({por quê})

| # | Alvo | Classe | Proposta (resumo) | Decisão | Aplicado em |
|---|------|--------|-------------------|---------|-------------|
| 1 | AT-00n \| Verify Gate \| novo AT | nao-verificavel \| estado-sem-criterio \| gate-nao-cobre-at \| aceite-circular \| efeito-nao-observavel | {1 linha} | ACEITA \| RECUSADA ({motivo}) | DEFINE › {seção} |

---

## Agent Assignment Rationale

> Condicional: preencha quando há quem leia esta seção (a fase Build, quando o harness tem agentes
> especialistas); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

> Agentes do seu harness (quando houver) — a fase Build invoca o especialista que casar.

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| @{agent-1} | 1, 3 | {Specialization match: e.g., "padrões da camada de API"} |
| @{agent-2} | 2 | {Specialization match: e.g., "validação da saída do LLM"} |
| @{agent-3} | 4 | {Specialization match: e.g., "fixtures de teste"} |
| (general) | {if any} | {No specialist found - Build handles directly} |

**Agent Discovery:**
- Scanned: diretório de agentes do seu harness (ex.: `.claude/agents/`, `.codex/agents/`)
- Matched by: File type, purpose keywords, path patterns, KB domains

---

## Code Patterns

> Cada bloco abaixo **cita** o pattern canônico da camada (`sdd/patterns/`, quando o projeto os tiver)
> e declara o que foi adaptado. Formato da citação (uma por camada tocada):
>
> **Pattern:** `patterns/edge.md §Esqueleto` (validado_em {YYYY-MM-DD}) — adaptações: {o que muda nesta feature, ou "nenhuma"}
>
> Camada sem pattern canônico → escrever o snippet e registrar `candidato a pattern: {camada}`.
> Com citação, `bash sdd/bin/patterns-lint.sh --design <este DESIGN>` precisa sair 0 (formato e limite de
> idade em `sdd/patterns/README.md`).

### Pattern 1: {Pattern Name}

```text
# {Brief description of when to use this pattern}

{Copy-paste ready code snippet}
```

### Pattern 2: {Pattern Name}

```text
{Copy-paste ready code snippet}
```

### Pattern 3: Configuration Structure

```yaml
# config.yaml structure
{YAML configuration template}
```

---

<!-- Só com `LLM Prompts: true` no DEFINE: copie aqui a seção de sdd/templates/fragments/LLM_PROMPTS_DESIGN.md.
Inventário: # · Nome · Tipo (one-shot, loop ou ferramenta) · Arquivo de destino · Versão · Provedor/Modelo · Origem da entrada ·
Consumidor da saída · Material de referência · Completeness · Refator de?. Contrato por prompt: Tom/audiência · Tipo de saída ·
Fallback aprovado · Autônomo? · Verification interna · Eval mínimo pré-ship. Linha `ferramenta`: bloco `#### Ferramenta N:` com
Efeito · Reversível? · Alternativa só leitura · Confirmação humana · Argumentos com efeito externo · Usada por.
Com `false`, não há seção. -->

## Data Flow

```text
1. {Step 1: e.g., "User submits request via API"}
   │
   ▼
2. {Step 2: e.g., "Request validated and queued"}
   │
   ▼
3. {Step 3: e.g., "Background worker processes request"}
   │
   ▼
4. {Step 4: e.g., "Results stored in database"}
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| {System A} | {REST API / SDK / Queue} | {Method} |
| {System B} | {REST API / SDK / Queue} | {Method} |

---

## Interfaces entre camadas

> Exigida quando o manifest toca 2 ou mais camadas de `layers:` do `sdd/config.yaml` (o `design-lint.py` reprova a
> falta): uma linha por fronteira entre as camadas do projeto. Criada em é o `#` do manifest que cria a interface, ou
> `existente` quando a frente só usa uma que já existia. Com 1 camada, ou `layers:` vazio: `N.A. — <motivo>`.

| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |
|-----------|------------|---------------------|------------|---------------------------|
| {nome da RPC, rota ou função} | {parâmetros e tipos} | {campos e tipos da resposta, e o erro} | {camada e arquivo} | {n} |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | Functions | `{arquivos de teste}` | `{{TEST_CMD}}` | {meta} |
| Integration | API calls | `{arquivo}` | `{{TEST_CMD}}` + mocks | Key paths |
| E2E | Full flow | Manual | - | Happy path |

**Sabotagens** (uma por AT de superfície de risco do `sdd/review/CRITERIO_DANO.md`, pelo menos uma por feature; o
trecho a trocar aparece exatamente 1 vez no arquivo; a fase Build roda cada linha numa cópia descartável):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `src/conta.py` | `if saldo < valor:` | `if False:` | o saque acima do saldo passa |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| {Error A} | {How to handle} | Yes/No |
| {Error B} | {How to handle} | Yes/No |
| {Error C} | {How to handle} | Yes/No |

---

## Configuration

> Condicional: preencha quando há quem leia esta seção (o código que lê chave, variável ou arquivo de configuração
> novo); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `{key_1}` | string | `{default}` | {What it controls} |
| `{key_2}` | int | `{default}` | {What it controls} |
| `{key_3}` | bool | `{default}` | {What it controls} |

---

## Segurança

> Os 5 itens sempre, nesta ordem (N.A. com o motivo quando não se aplica). Os itens aplicados no passo de segurança
> do Define (linha `Segurança` do DEFINE) entram no item 5 com o "evitar" da ficha do catálogo da `sdd-seguranca`,
> escrito como decisão deste projeto. Sem esta seção, o `design-lint.py` avisa (não reprova).

1. **Onde mora cada segredo:** {chave → onde fica (variável de ambiente do servidor, cofre) · quem lê}
2. **Quem vê e quem muda cada tabela (RLS):** {tabela → dono da linha → política por operação}
3. **Credencial de cada agente ou integração:** {agente → credencial própria · permissão mínima · teto · interruptor}
4. **Cabeçalhos e CORS do host:** {cabeçalhos configurados · origens permitidas}
5. **Itens aplicados no Define:** {Snn <falha> → a decisão que fecha a falha neste projeto}

---

## Desempenho

> Lida da linha `Desempenho` do DEFINE (passo 13 do Define, skill `sdd-desempenho-banco`). N.A. ⇒ uma linha com o
> motivo. Senão, para cada ficha listada em "fichas para o Design", a decisão deste projeto a partir do `evitar` da
> ficha do `CATALOGO_DESEMPENHO.md`: a tabela, a coluna, o papel, o tamanho da página. É aviso, não trava.

- {Pnn <falha> → a decisão deste projeto (ex.: índice em `pedidos (cliente_id)` na mesma migration da chave)}

---

## Observability

> Condicional: preencha quando há quem leia esta seção (quem acompanha log, métrica ou alerta do que a feature
> faz); sem consumidor, escreva `N.A. — <motivo>` e mantenha a seção.

| Aspect | Implementation |
|--------|----------------|
| Logging | {Approach: e.g., "JSON estruturado no log do host"} |
| Metrics | {Approach: e.g., "contadores no painel do host"} |
| Tracing | {Approach: e.g., "OpenTelemetry spans"} |

---

## Advisor Ledger

A revisão do DESIGN por outro modelo vai no ledger da revisão (`sdd/reviews/LEDGER_REVISAO_{FEATURE}.md`), uma linha
por nota, com `rodada=D<n>` e a classe que o revisor deu; o `sdd/bin/sdd-fluxo.sh loop --design` grava ali a conclusão
com o hash do DESIGN, e é ela que o `seguir design` e a release leem (editar o DESIGN depois dela pede outra rodada).
Esta tabela é para o modo web e a sessão nova sem pasta de revisão: toda nota recebe APLICADA, REBATIDA_EVIDENCIA (com
arquivo:linha) ou REBATIDA_ESCOPO, e, sem a conclusão no ledger, o `seguir design` segue quando a tabela tem linha e
nenhuma nota HIGH está sem veredito.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | {YYYY-MM-DD} | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_{FEATURE_NAME}.md`
