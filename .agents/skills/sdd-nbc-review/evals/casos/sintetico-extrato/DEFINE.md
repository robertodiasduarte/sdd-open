# DEFINE: Contabilização do extrato da microentidade

> O escritório recebe o extrato OFX do cliente microentidade e o sistema sugere o lançamento de cada movimento.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | EXTRATO_MICRO |
| **Date** | 2026-11-20 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

O escritório digita à mão os lançamentos do extrato de 40 clientes microentidade todo mês. Leva dois dias e erra a conta
de contrapartida em um a cada vinte movimentos.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o usuário envia um arquivo OFX, the system **shall** ler cada movimento com data, valor, histórico e sentido (entrada ou saída). | test |
| AT-002 | Unwanted | **If** o mesmo OFX for enviado duas vezes, **then** the system **shall** não duplicar nenhum lançamento. | test |
| AT-003 | Event-driven | **When** entra um PIX recebido de cliente, the system **shall** lançar a débito de Banco e a crédito de Receita de Serviços, na data do PIX. | test |
| AT-004 | Event-driven | **When** sai uma tarifa bancária, the system **shall** lançar a débito de Despesas Bancárias e a crédito de Banco. | test |
| AT-005 | Ubiquitous | The system **shall** gerar o arquivo de lançamentos no leiaute de importação do software contábil do escritório. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_extrato.py
pass_when:  exit 0
```
