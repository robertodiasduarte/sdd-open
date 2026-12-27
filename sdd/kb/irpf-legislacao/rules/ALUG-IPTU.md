---
regra: ALUG-IPTU
titulo: "Aluguel e IPTU: abate-se o que o locador pagou no mesmo ano-calendário, até zerar o aluguel do mês"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: RFB-PR-IRPF-2026
  localizador: pergunta 446; IN 1.500, art. 31, I
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# ALUG-IPTU — Aluguel e IPTU: abate-se o que o locador pagou no mesmo ano-calendário, até zerar o aluguel do mês

## O que a regra diz

O IPTU pago pelo locador sai do aluguel recebido no mesmo ano-calendário, à vista ou em parcelas, ainda que o imóvel tenha ficado alugado só parte do ano. O que passar do aluguel do mês é usado nos meses seguintes. Parcela não paga no ano não se exclui.

## Como esta base aplica

Nos exemplos oficiais, o saldo de IPTU caminha para a frente, até dezembro. O sistema guarda o saldo por imóvel e o zera na virada do ano. Casos em `casos/`.
