---
regra: GCAP-PRECO-CONDICIONAL
titulo: "Ganho de capital na venda de participação com preço condicionado: parcelas da mesma condição se somam para achar a faixa"
vigencia:
  de: 2025-01-01
  ate: null
fonte:
  id: SC-COSIT-96-2026
  localizador: itens 23 a 32 e conclusão
apoio: [SC-COSIT-82-2023, RFB-PR-IRPF-2026]
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# GCAP-PRECO-CONDICIONAL — Ganho de capital na venda de participação com preço condicionado: parcelas da mesma condição se somam para achar a faixa

## O que a regra diz

A parcela do preço que depende de condição futura integra o preço de venda. O cumprimento da condição é novo fato gerador, com as alíquotas progressivas. As parcelas que vêm do mesmo cumprimento somam-se para achar a faixa, e do imposto abate-se o que já foi pago sobre as anteriores. Cumprimentos independentes entre si são apurados em separado. Se o custo já foi todo usado na primeira apuração, a parcela inteira é ganho.

## Como esta base aplica

Vale para o preço complementar pago por meta atingida, o chamado earn-out. Exemplo fictício, com o custo já usado: duas parcelas de R$ 4.000.000,00 do mesmo cumprimento somam R$ 8.000.000,00 e pagam R$ 1.275.000,00. Calculadas em separado, dariam R$ 1.200.000,00, a menos.

Se o preço só será definido no futuro e houve antecipação, ela entra na soma: recalcula-se o ganho com o valor total e o mesmo custo (Solução de Consulta Cosit 82/2023; Perguntas e Respostas 2026, pergunta 602). As soluções lidas não respondem se um preço inicial fixo, já recebido com as faixas em vigor, também se soma.

O sistema guarda o custo usado, o ganho somado e o imposto pago em cada cumprimento. Juros e reajuste de parcela ficam fora do preço. A venda a prazo com preço certo está em [GCAP-A-PRAZO](GCAP-A-PRAZO.md).
