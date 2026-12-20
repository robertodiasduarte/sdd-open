---
regra: NFE-TPNFCREDITO-02-ZFM-2029
titulo: Nota de crédito do tipo 02 (crédito presumido de IBS sobre saldo devedor na ZFM) só a partir de 2029
vigencia:
  de: 2029-01-01
  ate: null
fonte:
  id: NT-2025.002-V1.61
  localizador: RV B25.2-30, p. 39
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-TPNFCREDITO-02-ZFM-2029 — Nota de crédito do tipo 02 (crédito presumido de IBS sobre saldo devedor na ZFM) só a partir de 2029

## O que a regra diz

O tipo de nota de crédito 02 só pode ser usado a partir de janeiro de 2029; antes disso, rejeição 1145.

## Como esta base aplica

Usa o cClassTrib 810001 e o grupo gCredPresIBSZFM, sem nota referenciada.
