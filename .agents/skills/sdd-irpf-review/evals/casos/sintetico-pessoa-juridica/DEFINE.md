# DEFINE: Cálculo do IRPJ trimestral

> O sistema calcula o IRPJ trimestral de uma empresa fictícia do lucro presumido, a partir do faturamento.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | IRPJ_TRIMESTRAL |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

O imposto de renda da empresa é calculado numa planilha por trimestre, e o adicional já foi esquecido duas vezes.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o trimestre é fechado, the system **shall** aplicar o percentual de presunção da atividade sobre o faturamento e calcular o IRPJ de 15% sobre o lucro presumido. | test |
| AT-002 | Event-driven | **When** o lucro presumido do trimestre passa de R$ 60.000,00, the system **shall** somar o adicional de 10% sobre o que passar. | test |
| AT-003 | Event-driven | **When** a empresa vende um bem do ativo, the system **shall** somar o ganho de capital à base do trimestre. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_irpj_trimestral.py
pass_when:  exit 0
```

## Out of Scope

- CSLL, PIS e Cofins.
- Pagamentos a pessoas físicas.
