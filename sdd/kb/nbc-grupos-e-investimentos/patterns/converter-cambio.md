# Registrar câmbio e converter entidade no exterior

> **Resolve:** contabilizar operações em moeda estrangeira e trazer para reais uma empresa do grupo lá fora.
> **Fonte:** NBCTG02R3; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01

## Quando usar

- Importação, exportação, empréstimo ou aplicação em moeda estrangeira.
- Filial, controlada ou coligada com outra moeda funcional.

## Quando NÃO usar

- Contabilidade de hedge: segue as normas de instrumentos financeiros.
- Moeda de economia hiperinflacionária: NBC TG 42, não lida nesta base.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Defina a moeda funcional de cada entidade e escreva o motivo (`TG02-9-MOEDA-FUNCIONAL`).
2. Registre a operação pelo câmbio do dia (`TG02-21-REGISTRO`).
3. No fechamento, separe itens monetários dos demais e atualize só os monetários (`TG02-23-FECHAMENTO`).
4. Lance a variação no resultado (`TG02-28-VARIACAO-NO-RESULTADO`).
5. Para entidade no exterior, converta balanço e DRE (`TG02-39-CONVERTER`).
6. Procure mútuos sem prazo com ela (`TG02-32-MUTUO-COM-EXTERIOR`).
7. Se houve venda, trate o acumulado (`TG02-48-BAIXA-DO-EXTERIOR`).
8. Se a moeda funcional mudou, aplique dali em diante (`TG02-35-MUDANCA-DE-MOEDA`).
9. Se a moeda não pode ser trocada, estime a taxa (`TG02-19A-SEM-CONVERSAO`).
10. Monte a nota (`TG02-52-NOTA`).

## Exemplo

Taxas e números fictícios.

**Importação.** Estoque de US$ 10.000 com câmbio a R$ 5,00. No balanço, o câmbio é R$ 5,20. No pagamento, R$ 5,10.

| Data | Estoque (R$) | Fornecedor (R$) | Resultado (R$) |
|---|---|---|---|
| Compra | 50.000 | 50.000 | — |
| Balanço | 50.000 | 52.000 | despesa de 2.000 |
| Pagamento | 50.000 | 51.000 pagos | receita de 1.000 |

**Controlada no exterior.** Patrimônio inicial de US$ 100.000 a R$ 5,00. Lucro de US$ 20.000 à média de R$ 5,10. Fechamento a R$ 5,20.

| Item | R$ |
|---|---|
| Patrimônio inicial | 500.000 |
| Lucro | 102.000 |
| Patrimônio final (120.000 × 5,20) | 624.000 |
| **Diferença em outros resultados abrangentes** | **22.000** |

## Como saber que deu certo

A diferença de conversão se explica por dois cálculos: patrimônio inicial × variação do câmbio (R$ 20.000) e lucro × diferença entre taxa final e média (R$ 2.000).

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Estoque importado muda com o dólar | item não monetário atualizado | voltar à taxa da compra |
| Conversão da controlada na DRE | caso 1 e caso 2 misturados | levar a outros resultados abrangentes |
| Ágio da empresa no exterior fixo em reais | ágio não convertido | refazer o passo 5 |

## Relacionados

- [moeda funcional e variação cambial](../concepts/cambio.md)
- [consolidar as demonstrações](consolidar.md)
