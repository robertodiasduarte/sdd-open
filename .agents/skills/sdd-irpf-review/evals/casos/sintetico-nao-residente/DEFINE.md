# DEFINE: Pagamento de serviço a pessoa física que mora no exterior

> O sistema calcula o imposto que uma empresa fictícia retém ao pagar aulas de idioma dadas por pessoas físicas não residentes no Brasil, desde janeiro de 2026.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PAGA_NAO_RESIDENTE |
| **Date** | 2026-12-29 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

A empresa contratou professores que moram fora do Brasil e hoje usa para eles o mesmo cálculo dos prestadores daqui.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a empresa paga o serviço de um professor não residente, the system **shall** reter o imposto pela tabela progressiva mensal, depois de abater R$ 189,59 por dependente informado. | test |
| AT-002 | Event-driven | **When** o pagamento é confirmado, the system **shall** guardar o contrato, a data da remessa e o comprovante do câmbio. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_paga_nao_residente.py
pass_when:  exit 0
```

## Out of Scope

- Serviço prestado por empresa estrangeira.
- Serviço técnico e royalties.
