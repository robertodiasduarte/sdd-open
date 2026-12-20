---
regra: NFE-TPNFDEBITO-03-08-BLOQUEADOS
titulo: Nota de débito dos tipos 03 (notas não processadas) e 08 (desenquadramento do Simples) bloqueada desde 14/12/2026
vigencia:
  de: 2026-12-14
  ate: null
fonte:
  id: NT-2025.002-V1.61
  localizador: RV B25.1-30, p. 39; cronograma, p. 6
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-TPNFDEBITO-03-08-BLOQUEADOS — Nota de débito dos tipos 03 (notas não processadas) e 08 (desenquadramento do Simples) bloqueada desde 14/12/2026

## O que a regra diz

A NF-e de débito com tpNFDebito 03 (débitos de notas fiscais não processadas na apuração) ou 08 (desenquadramento do Simples Nacional) é rejeitada com o código 1289, tipo de nota de débito bloqueado.

## Como esta base aplica

A base de setembro tratava o 08 como utilizável. Os demais tipos de nota de débito (01, 02, 04 a 07 e o novo 09) continuam aceitos.
