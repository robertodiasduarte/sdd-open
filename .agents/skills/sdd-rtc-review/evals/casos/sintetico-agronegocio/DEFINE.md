# DEFINE: Controle do rebanho de corte

> O sistema controla o rebanho bovino de corte da fazenda e informa o valor do rebanho no balanço de cada mês.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | REBANHO_CORTE |
| **Date** | 2026-11-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A fazenda, uma sociedade anônima fechada de grande porte, controla o rebanho em planilha e o escritório recebe o número
de cabeças só no fim do ano.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** nasce, entra ou sai um animal, the system **shall** registrar a movimentação com data, lote e peso. | test |
| AT-002 | Event-driven | **When** o mês fecha, the system **shall** mensurar o rebanho pelo custo de aquisição somado aos gastos de engorda, sem considerar o preço de mercado. | test |
| AT-003 | Ubiquitous | The system **shall** mostrar o número de cabeças por lote e por categoria. | test |
| AT-004 | Event-driven | **When** um lote é vendido, the system **shall** dar baixa nas cabeças do lote. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_rebanho.py
pass_when:  exit 0
```
