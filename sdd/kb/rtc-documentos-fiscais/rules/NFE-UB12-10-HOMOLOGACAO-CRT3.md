---
regra: NFE-UB12-10-HOMOLOGACAO-CRT3
titulo: Rejeição 1115 (grupo IBSCBS não informado) aplicada em homologação à NF-e de emitente do regime normal emitida a partir de 01/07/2026
vigencia:
  de: 2026-07-01
  ate: null
fonte:
  id: NT-2025.002-V1.61
  localizador: RV UB12-10, p. 51; detalhamento do cronograma, p. 8
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-UB12-10-HOMOLOGACAO-CRT3 — Rejeição 1115 (grupo IBSCBS não informado) aplicada em homologação à NF-e de emitente do regime normal emitida a partir de 01/07/2026

## O que a regra diz

No ambiente de homologação, a NF-e com data de emissão a partir de 01/07/2026 e emitente com CRT 3 (regime normal) é rejeitada com o código 1115 se o item não traz o grupo IBSCBS.

## Como esta base aplica

Exceções da própria regra: devolução (finNFe 4) ou complementar (finNFe 2) que referencia NF-e emitida antes de 2027, com a chave no cabeçalho ou no item; e combustível monofásico da tabela (cProdANP informado). Para CRT 1, 2 e 4 a NT remete a orientação a nota técnica futura.
