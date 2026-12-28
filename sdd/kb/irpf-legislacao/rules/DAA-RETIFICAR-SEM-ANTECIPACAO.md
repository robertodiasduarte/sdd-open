---
regra: DAA-RETIFICAR-SEM-ANTECIPACAO
titulo: "Declaração retificadora: sem imposto antecipado, os cinco anos contam de 1º de janeiro do ano seguinte ao da entrega"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: RFB-PR-IRPF-2026
  localizador: pergunta 44
apoio: []
status: premissa
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# DAA-RETIFICAR-SEM-ANTECIPACAO — Declaração retificadora: sem imposto antecipado, os cinco anos contam de 1º de janeiro do ano seguinte ao da entrega

## O que a regra diz

Se não houve retenção, carnê-leão nem imposto complementar, o prazo de cinco anos conta de 1º de janeiro do ano seguinte ao da entrega da declaração.

## Como esta base aplica

A pergunta cita o Parecer Normativo Cosit 6/2014, que trata do imposto retido e não descreve este caso; por isso a regra é `premissa`. Para a declaração do ano-calendário 2025 entregue em 2026, a conta leva a 31/12/2031. O sistema que quiser um prazo só usa o de [DAA-RETIFICAR-5-ANOS](DAA-RETIFICAR-5-ANOS.md), que é menor.
