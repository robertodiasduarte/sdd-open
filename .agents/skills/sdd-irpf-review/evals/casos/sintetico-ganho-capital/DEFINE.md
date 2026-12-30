# DEFINE: Ganho de capital na venda de imóvel

> O sistema calcula o imposto sobre o ganho de capital de clientes fictícios, pessoas físicas residentes no Brasil, que vendem imóveis desde janeiro de 2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | GANHO_CAPITAL_IMOVEL |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

O escritório calcula o ganho de cada venda numa planilha e quer padronizar quando há imposto a pagar.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o cliente registra a venda do único imóvel que possui, the system **shall** tratar o ganho como isento, qualquer que seja o valor da venda, e não gerar guia de pagamento. | test |
| AT-002 | Event-driven | **When** a venda é registrada, the system **shall** guardar a data, o valor da venda, o custo de aquisição e a escritura. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_ganho_capital.py
pass_when:  exit 0
```

## Out of Scope

- Imóvel rural.
- Imóvel fora do Brasil.
