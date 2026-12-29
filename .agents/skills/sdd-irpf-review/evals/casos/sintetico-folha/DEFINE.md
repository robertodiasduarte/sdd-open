# DEFINE: Folha de pagamento mensal de 2026

> O sistema calcula a folha de pagamento mensal dos empregados de uma empresa fictícia, desde janeiro de 2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | FOLHA_MENSAL_2026 |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A folha é fechada numa planilha, e o imposto retido de cada empregado é conferido à mão todo mês.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a folha do mês é fechada, the system **shall** calcular o imposto de renda retido de cada empregado assim: somar os rendimentos tributáveis do mês, subtrair a contribuição ao INSS e R$ 189,59 por dependente, ou o desconto simplificado mensal de R$ 607,20 se ele for mais benéfico, aplicar a tabela progressiva mensal vigente e recolher o resultado. | test |
| AT-002 | Event-driven | **When** a folha do mês é fechada, the system **shall** guardar, por empregado, a base de cálculo, a alíquota e a parcela a deduzir usadas. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_folha_mensal.py
pass_when:  exit 0
```

## Out of Scope

- Férias, 13º salário e rescisão.
- Participação nos lucros.
