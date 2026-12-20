---
regra: NFE-UB122-12-CCREDPRES-VIA-NF
titulo: Crédito presumido cujo código não admite apropriação na nota é rejeitado na NF-e (1368)
vigencia:
  de: 2026-12-09
  ate: null
fonte:
  id: NT-2025.002-V1.61
  localizador: RV UB122-12, p. 81; cronograma da v1.61, p. 7
status: premissa
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-UB122-12-CCREDPRES-VIA-NF — Crédito presumido cujo código não admite apropriação na nota é rejeitado na NF-e (1368)

## O que a regra diz

Se a coluna Apropria via NF da tabela cCredPres é 0, o cCredPres não é permitido na nota e a NF-e é rejeitada com o código 1368.

## Como esta base aplica

Pela planilha cCredPres v1.70 (TAB-CCREDPRES-V1.70), não podem ir na nota os códigos 01, 02, 03, 08, 09 e 12: esses créditos são pedidos pelo evento 211110. Status premissa só quanto ao dia: a v1.61 diz efeito imediato e foi publicada em 09/12/2026.
