---
regra: PAG-MINIMO-DARF
titulo: "Imposto abaixo de R$ 10,00 não é recolhido: soma-se ao do período seguinte"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: IN1500-2014
  localizador: art. 105, §§ 2º e 3º; IN 2.312, art. 12, § 4º
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# PAG-MINIMO-DARF — Imposto abaixo de R$ 10,00 não é recolhido: soma-se ao do período seguinte

## O que a regra diz

É vedado usar Darf para valor inferior a R$ 10,00. O imposto menor que isso é somado ao do mesmo código nos períodos seguintes, até chegar a R$ 10,00, e então vence no prazo do último período.

## Como esta base aplica

O sistema guarda o saldo não recolhido por código. Não confundir com [FONTE-MINIMO-10](FONTE-MINIMO-10.md), que dispensa a retenção.
