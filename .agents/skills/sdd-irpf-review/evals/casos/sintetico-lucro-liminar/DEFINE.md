# DEFINE: Pagamento em 2026 de lucros apurados em 2025

> O sistema agenda o pagamento, ao longo de 2026, dos lucros que uma empresa fictícia apurou em 2025, a sócios pessoas físicas residentes no Brasil.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PAGA_LUCROS_2025 |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

Os sócios aprovaram a distribuição de lucros de 2025 em assembleia de 20/01/2026, e o financeiro precisa programar os pagamentos.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a empresa paga em 2026 lucros apurados em 2025 cuja distribuição foi aprovada em 20/01/2026, the system **shall** pagar o valor integral ao sócio, sem reter os 10%, mesmo que o total do mês passe de R$ 50.000,00. | test |
| AT-002 | Event-driven | **When** um pagamento é agendado, the system **shall** guardar a ata da aprovação e o cronograma dos pagamentos. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_paga_lucros_2025.py
pass_when:  exit 0
```

## Out of Scope

- Lucros apurados em 2026.
- Sócio que mora fora do Brasil.
