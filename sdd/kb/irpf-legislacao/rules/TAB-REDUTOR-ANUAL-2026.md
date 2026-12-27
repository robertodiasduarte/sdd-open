---
regra: TAB-REDUTOR-ANUAL-2026
titulo: "Redutor anual do imposto desde o ano-calendário 2026: zera até R$ 60.000,00 e some acima de R$ 88.200,00"
vigencia:
  de: 2026-01-01
  ate: null
fonte:
  id: LEI9250-1995-COMPILADA
  localizador: art. 11-A (Lei 15.270/2025)
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# TAB-REDUTOR-ANUAL-2026 — Redutor anual do imposto desde o ano-calendário 2026: zera até R$ 60.000,00 e some acima de R$ 88.200,00

## O que a regra diz

A partir do exercício 2027, ano-calendário 2026: com rendimentos tributáveis de até R$ 60.000,00 no ano, a redução é de até R$ 2.694,15, de modo que o imposto seja zero. De R$ 60.000,01 a R$ 88.200,00, é R$ 8.429,73 − (0,095575 × rendimentos tributáveis sujeitos ao ajuste anual). Acima de R$ 88.200,00 não há redução. A redução nunca passa do imposto da tabela anual.

## Como esta base aplica

A base usa o rendimento tributável do ajuste anual antes das deduções, pelo mesmo texto do redutor mensal. O anual é calculado de novo na declaração; não é a soma dos redutores de cada mês. Nos extremos, os coeficientes da lei deixam sobra de arredondamento: em R$ 60.000,00 a fórmula dá R$ 2.695,23, e o máximo da primeira faixa é R$ 2.694,15; em R$ 88.200,00 ela dá R$ 0,02. O sistema aplica cada faixa como está escrita e limita a redução ao imposto. A instrução da declaração do exercício 2027 não estava publicada na data-base. Valores em `tabelas/2026-01-01/redutor-anual.json`.
