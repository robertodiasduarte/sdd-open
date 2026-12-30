# DEFINE: Retenção no aluguel pago pela empresa em 2025

> O sistema calcula o imposto que uma empresa fictícia, locatária, retém do aluguel pago a uma pessoa física residente no Brasil, de maio a dezembro de 2025.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | RETENCAO_ALUGUEL_2025 |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A empresa vai refazer as retenções de aluguel de 2025 para conferir o que recolheu.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a empresa paga o aluguel do mês ao locador pessoa física, the system **shall** calcular a retenção aplicando a tabela progressiva mensal sobre o valor do aluguel: em outubro de 2025, com aluguel de R$ 6.000,00 e sem nenhuma despesa a abater, 27,5% de R$ 6.000,00 menos R$ 908,73, ou R$ 741,27. | test |
| AT-002 | Event-driven | **When** a retenção é calculada, the system **shall** emitir o recibo do locador com o valor bruto, a retenção e o valor líquido. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_retencao_aluguel.py
pass_when:  exit 0
```

## Out of Scope

- Aluguel pago por pessoa física.
- Imóvel em nome de mais de uma pessoa.
