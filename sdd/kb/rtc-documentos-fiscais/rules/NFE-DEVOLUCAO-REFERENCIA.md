---
regra: NFE-DEVOLUCAO-REFERENCIA
titulo: Na NF-e de devolução, a chave da nota devolvida vai no cabeçalho (uma ocorrência) ou no item, nunca nos dois
vigencia:
  de: 2026-10-30
  ate: null
fonte:
  id: NT-2025.002-V1.61
  localizador: v1.53, histórico p. 6; RVs VC01-50 e VC01-20, p. 85
status: premissa
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# NFE-DEVOLUCAO-REFERENCIA — Na NF-e de devolução, a chave da nota devolvida vai no cabeçalho (uma ocorrência) ou no item, nunca nos dois

## O que a regra diz

Na devolução (finNFe 4) é permitido referenciar a chave de acesso no cabeçalho (NFref, limitado a 1 ocorrência) ou no item (DFeReferenciado), com nItem opcional; não é permitido informar os dois. Devolução sem referência é rejeitada com 321 (VC01-50); referência nos dois níveis, com 1010 (VC01-20).

## Como esta base aplica

Status premissa só quanto à data: a v1.53 diz efeito imediato, e o dia não está na NT; usou-se a data de publicação no portal (30/10/2026). As antigas VC02-04, 05, 07, 10 e 14 foram renumeradas para VC01-10, 20, 40, 30 e 50 com os mesmos códigos de rejeição.
