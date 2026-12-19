# Moeda funcional e variação cambial

> **O que é:** em que moeda a empresa mede seus negócios, e para onde vai a diferença quando o câmbio muda.
> **Fonte:** NBCTG02R3, itens 8 a 57B — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** normas completas, exercícios iniciados a partir de 2018-01-01; moeda sem conversão a partir de 2025-01-01, data a confirmar

## Por que isto existe

O câmbio afeta de duas formas. Na dívida em dólar, mexe com o caixa. Na empresa do grupo lá fora, muda só a tradução dos números. Cada efeito tem seu lugar.

## Como funciona

Primeiro, descubra a moeda funcional (TG02-9-MOEDA-FUNCIONAL). Depois, veja qual é o caso:

| Caso | Taxa | Diferença vai para |
|---|---|---|
| Conta a pagar ou a receber em moeda estrangeira | fechamento (TG02-23-FECHAMENTO) | resultado (TG02-28-VARIACAO-NO-RESULTADO) |
| Estoque ou imobilizado importado | dia da transação | não há diferença |
| Entidade no exterior com outra moeda | fechamento no balanço; média na DRE (TG02-39-CONVERTER) | outros resultados abrangentes |
| Mútuo sem prazo com essa entidade | fechamento | outros resultados abrangentes (TG02-32-MUTUO-COM-EXTERIOR) |

O valor acumulado vai ao resultado quando a entidade no exterior é vendida (TG02-48-BAIXA-DO-EXTERIOR).

## O que costuma ser confundido

| Isto | Não é isto |
|---|---|
| Moeda funcional | Moeda de apresentação |
| Moeda funcional | Moeda do contrato ou da bandeira do sócio |
| Item monetário: direito ou dever de receber quantia fixa | Adiantamento a ser quitado com mercadoria |
| Variação contábil | Variação tributada, que pode seguir regime de caixa |

## Quando isto importa na prática

Em importação, exportação, dívida em dólar e empresa ou filial no exterior. Se a moeda não puder ser trocada, há regra própria (TG02-19A-SEM-CONVERSAO).

## Relacionados

- [registrar câmbio e converter entidade no exterior](../patterns/converter-cambio.md)
