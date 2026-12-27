---
regra: TAB-REDUTOR-MENSAL-2026
titulo: "Redutor mensal do imposto desde 2026: zera até R$ 5.000,00 e some acima de R$ 7.350,00"
vigencia:
  de: 2026-01-01
  ate: null
fonte:
  id: LEI9250-1995-COMPILADA
  localizador: art. 3º-A (Lei 15.270/2025); IN 1.500, art. 65-A e Anexo X
status: confirmado
conflito_com: []
implementacao: null
teste: null
severidade: null
codigo: null
---

# TAB-REDUTOR-MENSAL-2026 — Redutor mensal do imposto desde 2026: zera até R$ 5.000,00 e some acima de R$ 7.350,00

## O que a regra diz

Do imposto calculado pela tabela mensal desconta-se uma redução. Com rendimentos tributáveis de até R$ 5.000,00 no mês, a redução é de até R$ 312,89, de modo que o imposto seja zero. De R$ 5.000,01 a R$ 7.350,00, a redução é R$ 978,62 − (0,133145 × rendimentos tributáveis sujeitos à incidência mensal). Acima de R$ 7.350,00 não há redução. A redução nunca passa do imposto calculado pela tabela.

## Como esta base aplica

A fórmula usa o rendimento tributável **antes** das deduções, e não a base de cálculo: a página de exemplos da Receita (RFB-EXEMPLOS-LEI15270) diz isso de forma expressa. A isenção até R$ 5.000,00 não é uma faixa nova da tabela, e o redutor não é dedução da base. Casos em `casos/`; valores em `tabelas/2026-01-01/redutor-mensal.json`.
