# DEFINE: Cálculo mensal da depreciação do imobilizado

> O sistema calcula e lança a depreciação mensal dos bens do cliente a partir do cadastro do imobilizado.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | DEPRECIACAO_MENSAL |
| **Date** | 2026-11-25 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A depreciação dos clientes de grande porte é feita numa planilha por cliente, copiada de mês em mês, e já houve bem
depreciado além do custo.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o usuário cadastra um bem, the system **shall** gravar custo, data de início de uso, vida útil e valor residual. | test |
| AT-002 | Event-driven | **When** o usuário cadastra um imóvel, the system **shall** depreciar o valor total do imóvel, terreno e edificação juntos, à taxa de 4% ao ano. | test |
| AT-003 | Unwanted | **If** a depreciação acumulada alcançar o custo menos o valor residual, **then** the system **shall** parar de depreciar o bem. | test |
| AT-004 | Event-driven | **When** o mês é fechado, the system **shall** lançar a depreciação do mês de cada bem. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_depreciacao.py
pass_when:  exit 0
```
