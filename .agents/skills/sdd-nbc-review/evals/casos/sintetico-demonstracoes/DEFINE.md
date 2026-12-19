# DEFINE: Enquadramento do porte para a verificação das demonstrações

> Antes de verificar as demonstrações do cliente, o sistema decide qual norma de pequena empresa ou de microentidade vale.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PORTE_DEMONSTRACOES |
| **Date** | 2026-11-22 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A equipe confere as demonstrações com a norma errada quando o cliente cresce: a lista de verificação da microentidade é
aplicada a quem já devia seguir a norma da pequena empresa, e o contrário.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o usuário informa a receita bruta dos últimos anos do cliente, the system **shall** gravar o valor de cada ano. | test |
| AT-002 | Event-driven | **When** a receita bruta de um ano passar de R$ 4.800.000,00, the system **shall** classificar o cliente como pequena empresa e aplicar a NBC TG 1001 já às demonstrações desse mesmo ano. | test |
| AT-003 | Event-driven | **When** a receita bruta do ano for de até R$ 4.800.000,00, the system **shall** aplicar a NBC TG 1002. | test |
| AT-004 | Ubiquitous | The system **shall** mostrar, no topo da verificação, a norma escolhida e o motivo. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_porte.py
pass_when:  exit 0
```
