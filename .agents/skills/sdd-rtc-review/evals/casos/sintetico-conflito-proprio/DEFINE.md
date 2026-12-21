# DEFINE: NFS-e para tomador pessoa física sem o grupo IBS/CBS

> O sistema emite a NFS-e dos serviços prestados a pessoas físicas, a partir de 2027.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | NFSE_PESSOA_FISICA |
| **Date** | 2026-12-20 |
| **Author** | aluno fictício, com o agente |
| **Status** | Ready for Design |

## Problem Statement

O escritório presta serviço a muitas pessoas físicas e quer emitir a NFS-e sem montar o grupo IBS/CBS quando o
tomador é pessoa física, como o escritório já decidiu na regra própria dele.

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o tomador da NFS-e é pessoa física, the system **shall** enviar a DPS pelo leiaute 1.01, sem o grupo IBS/CBS. | test |
| AT-002 | Event-driven | **When** a NFS-e é autorizada, the system **shall** enviar o PDF ao e-mail do tomador. | test |

## Verify Gate

```yaml
kind:       test
cmd:        pytest tests/test_nfse_pf.py
pass_when:  exit 0
```

## Out of Scope

- Tomador pessoa jurídica.
