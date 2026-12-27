---
regra: PAG-MULTA-MORA
titulo: "Pagamento em atraso: multa de 0,33% ao dia, até 20%, mais Selic e 1%"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: LEI9430-1996
  localizador: art. 61; IN 1.500, art. 106
status: confirmado
conflito_com: [PAG-DENUNCIA-ESPONTANEA-2026]
implementacao: null
teste: null
severidade: null
codigo: null
---

# PAG-MULTA-MORA — Pagamento em atraso: multa de 0,33% ao dia, até 20%, mais Selic e 1%

## O que a regra diz

O imposto pago depois do vencimento, por iniciativa própria, tem multa de 0,33% por dia, limitada a 20%, contada do dia seguinte ao vencimento, e juros Selic do mês seguinte ao vencimento até o mês anterior ao pagamento, mais 1% no mês do pagamento.

## Como esta base aplica

O teto de 20% é alcançado no 61º dia. Pago dentro do próprio mês do vencimento, não há juros: é leitura desta base, porque os juros começam no mês seguinte. Desde 04/09/2026, o pagamento antes de qualquer procedimento fiscal tem regra própria: [PAG-DENUNCIA-ESPONTANEA-2026](PAG-DENUNCIA-ESPONTANEA-2026.md).
