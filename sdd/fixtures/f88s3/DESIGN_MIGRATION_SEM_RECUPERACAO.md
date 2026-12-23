# DESIGN: Pedidos sem recuperação

> Fixture da F88 s3 (`tests/test_f88_s3_interfaces_recuperacao.py`): migration e edge no manifest e nenhuma `## Recuperação`. O lint reprova as linhas 1 e 2 (AT-002).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CONTADOR_LINHAS |
| **Date** | 2026-10-29 |
| **DEFINE** | `sdd/features/DEFINE_CONTADOR_LINHAS.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
arquivo.txt ──► conta.py ──► stdout ("12 linhas")
```

---

## Key Decisions

### Decision 1: Lint em Python

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-10-29 |

**Context:** o projeto já tem Python 3.9 em todo lugar onde o contador roda.

**Choice:** um script só, `conta.py`, sem dependência.

**Rationale:** menos peças para instalar.

**Alternatives Rejected:**
1. Shell com `wc -l` - Rejected because a saída muda entre sistemas.

**Consequences:**
- Exige Python 3.9.

---

### Decision 2: Saída em uma linha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-10-29 |

**Context:** quem lê a saída é uma pessoa no terminal.

**Choice:** imprimir só `N linhas`; o nome do arquivo vai no erro, como `arquivo {nome} ausente`.

**Rationale:** dá para ler sem rolar a tela.

**Alternatives Rejected:**
1. JSON - Rejected because ninguém consome a saída por programa.

**Consequences:**
- Mudar o formato depois exige versão nova.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `supabase/migrations/20261223000000_pedidos.sql` | Create | Tabela de pedidos | (general) | None |
| 2 | `supabase/functions/avisa-pedido/index.ts` | Create | Edge que avisa o pedido novo | (general) | 1 |
| 3 | `tests/test_pedidos.py` | Create | Confere a tabela e a edge | (general) | 1, 2 |

**Total Files:** 3

---

## Landmines aplicáveis

| LM | Superfície | Veredito |
|---|---|---|
| `LM-001` | exemplo da fixture | N.A.: a fixture não tem código |

---

## Code Patterns

### Pattern 1: Entrada

```python
def conta(caminho: str) -> int:
    with open(caminho, encoding="utf-8") as f:
        return sum(1 for _ in f)

MENSAGEM = "arquivo {nome} ausente"  # chave dentro de código não é placeholder
```

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit | `conta()` | `tests/test_conta.py` | unittest | A amostra dá 12 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-10-29 | design-agent | Initial version |

---

## Next Step

Execute o **SDD Build by RDD**.
