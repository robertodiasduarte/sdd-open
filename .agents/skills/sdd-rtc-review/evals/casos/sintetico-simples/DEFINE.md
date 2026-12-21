# DEFINE: Emissor de NF-e para optantes do Simples Nacional em 2026

> O sistema emite a NF-e de venda dos clientes do escritório optantes do Simples Nacional, de junho a dezembro de 2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | NFE_SIMPLES_2026 |
| **Date** | 2026-12-20 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

Os clientes do Simples Nacional querem a nota de venda já com a CBS e o IBS de 2026 destacados, para "testar a
reforma" junto com os grandes. O escritório também quer calcular o que o cliente paga nas compras.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o cliente optante do Simples Nacional emite uma NF-e de venda em 2026, the system **shall** destacar CBS de 0,9% e IBS de 0,1% sobre o valor da operação. | test |
| AT-002 | Event-driven | **When** o cliente registra uma compra de mercadoria, the system **shall** calcular o IBS e a CBS que o próprio cliente, como adquirente, recolhe pelo recolhimento pelo adquirente. | test |
| AT-003 | Event-driven | **When** a NF-e é autorizada, the system **shall** guardar o XML autorizado por 5 anos. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_nfe_simples.py
pass_when:  exit 0
```

## Out of Scope

- Nota de serviço (NFS-e).
