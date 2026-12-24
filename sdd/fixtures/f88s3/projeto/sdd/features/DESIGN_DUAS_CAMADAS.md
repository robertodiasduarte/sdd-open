# DESIGN: Pedidos em 2 camadas

> Fixture da F88 s3 (`tests/test_f88_s3_interfaces_recuperacao.py`): o manifest toca as camadas api, ui e sql do `sdd/config.yaml` desta pasta, com `## Interfaces entre camadas` e a migration (pelo glob `sql`) em `## Recuperação`. Passa no lint.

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
| 1 | `src/api/pedidos.py` | Create | Rota que lista os pedidos | (general) | 3 |
| 2 | `src/ui/pedidos.tsx` | Create | Tela que mostra os pedidos | (general) | 1 |
| 3 | `db/migrations/001_pedidos.sql` | Create | Tabela de pedidos | (general) | None |

**Total Files:** 3

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| 3 | cria a tabela `pedidos` | `drop table pedidos` na migration de retorno, antes de haver pedido real | sim |

---

## Landmines aplicáveis

| LM | Superfície | Veredito |
|---|---|---|
| `LM-001` | exemplo da fixture | N.A.: a fixture não tem código |

---

## Interfaces entre camadas

| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |
|-----------|------------|---------------------|------------|---------------------------|
| `GET /api/pedidos` | `?pagina: int` | `{"pedidos": [...], "total": int}`; erro 400 com `{"erro": str}` | ui, `src/ui/pedidos.tsx` | 1 |
| `select` em `pedidos` | colunas `id, cliente, valor` | linhas da tabela | api, `src/api/pedidos.py` | #3 |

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
