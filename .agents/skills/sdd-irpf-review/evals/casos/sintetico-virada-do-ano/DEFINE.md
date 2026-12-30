# DEFINE: Simulador da declaração anual de 2025 e 2026

> O sistema simula a declaração anual de clientes fictícios, pessoas físicas residentes no Brasil, com salários recebidos em 2025 e em 2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SIMULA_DECLARACAO |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

O cliente quer saber, antes da entrega, se vale mais a pena usar o desconto simplificado ou as deduções legais.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o usuário simula a declaração dos anos-calendário 2025 e 2026, the system **shall** calcular o desconto simplificado em 20% dos rendimentos tributáveis, limitado a R$ 16.754,34 em cada um dos dois anos. | test |
| AT-002 | Event-driven | **When** a simulação termina, the system **shall** mostrar lado a lado o resultado com o desconto simplificado e com as deduções legais. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_simula_declaracao.py
pass_when:  exit 0
```

## Out of Scope

- Envio da declaração.
- Atividade rural.
