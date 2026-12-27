---
regra: APLIC-BOLSA-PERDAS
titulo: "Aplicações em bolsa: perdas compensam ganhos do mês e dos seguintes, sem misturar day trade"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: IN1585-2015
  localizador: arts. 64 e 65
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# APLIC-BOLSA-PERDAS — Aplicações em bolsa: perdas compensam ganhos do mês e dos seguintes, sem misturar day trade

## O que a regra diz

A perda em bolsa compensa ganho líquido do mesmo mês ou dos seguintes, inclusive de outro ano. A perda em operação comum não compensa ganho de day trade.

## Como esta base aplica

O sistema mantém saldos separados: operações comuns, day trade e fundo imobiliário. Para usar a perda de um mês isento, ela precisa ser informada (art. 59, § 1º).
