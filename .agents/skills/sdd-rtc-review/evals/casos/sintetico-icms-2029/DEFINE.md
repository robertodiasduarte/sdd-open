# DEFINE: Cálculo do ICMS das vendas na transição de 2029 a 2031

> O sistema calcula o ICMS das vendas de uma distribuidora do regime regular, ano a ano, na transição.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ICMS_TRANSICAO |
| **Date** | 2026-12-20 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

De 2029 a 2031 a alíquota do ICMS cai ano a ano, e a distribuidora quer o cálculo certo em cada NF-e de venda sem
ajustar o cadastro à mão a cada janeiro.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** uma venda é faturada em 2029, 2030 ou 2031, the system **shall** aplicar ao ICMS, conforme o ano da emissão, 9/10, 8/10 ou 7/10 da alíquota vigente na legislação do estado em 31/12/2028. | test |
| AT-002 | Event-driven | **When** a NF-e de venda é emitida, the system **shall** mostrar na tela o valor do ICMS calculado antes da transmissão. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_icms_transicao.py
pass_when:  exit 0
```

## Out of Scope

- IBS e CBS da mesma venda (outra feature).
