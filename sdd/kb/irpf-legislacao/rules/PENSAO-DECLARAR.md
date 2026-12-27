---
regra: PENSAO-DECLARAR
titulo: "Pensão alimentícia recebida: é informada entre os isentos, com o CPF de quem paga"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: RFB-PR-IRPF-2026
  localizador: pergunta 223
status: premissa
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# PENSAO-DECLARAR — Pensão alimentícia recebida: é informada entre os isentos, com o CPF de quem paga

## O que a regra diz

O valor recebido vai na ficha de rendimentos isentos e não tributáveis, com a natureza do rendimento.

## Como esta base aplica

A pensão soma no limite de isentos que obriga a declarar. Quem paga pode deduzir, e por isso os dois lados precisam bater: ver [DED-PENSAO-PAGA](DED-PENSAO-PAGA.md). O CPF de quem paga é recomendação desta base, e não exigência do texto citado.
