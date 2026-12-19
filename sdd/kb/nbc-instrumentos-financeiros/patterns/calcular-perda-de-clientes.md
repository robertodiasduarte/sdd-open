# Calcular a perda esperada de clientes

> **Resolve:** chegar à provisão de clientes com uma matriz que se sustente em auditoria.
> **Fonte:** NBCTG48 e NBCTG40R3; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01

## Quando usar

- Em todo fechamento com saldo de clientes ou ativo de contrato.

## Quando NÃO usar

- Mútuos e títulos: use o modelo geral (`TG48-5.5.3-ESTAGIOS`).
- Bancos e outras entidades com regra própria de regulador.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Confira o saldo inicial das contas (`TG48-5.1.3-CLIENTES`) e concilie o relatório de vencimentos com o balanço.
2. Confirme que o modelo simplificado se aplica. Se houver venda com financiamento relevante, registre a política escolhida (`TG48-5.5.15-SIMPLIFICADO`).
3. Separe grupos com comportamento diferente: varejo, governo, partes relacionadas.
4. Levante, por grupo, quanto do que foi vendido a prazo acabou perdido em cada faixa. Use vários períodos.
5. Defina inadimplência igual à da gestão de crédito (`TG48-B5.5.37-90-DIAS`).
6. Ajuste as taxas para o cenário atual e o esperado e escreva o motivo (`TG48-5.5.17-MEDIR-PERDA`).
7. Monte a matriz (`TG48-B5.5.35-MATRIZ`) e aplique ao saldo.
8. Trate à parte os casos conhecidos, como recuperação judicial. Tire-os da matriz para não contar duas vezes.
9. Recalcule os créditos renegociados (`TG48-5.4.3-ATIVO-MODIFICADO`).
10. Baixe o que não tem expectativa razoável de recuperação (`TG48-5.4.4-BAIXA-POR-PERDA`).
11. Lance a variação da provisão no resultado (`TG48-5.5.1-PERDA-ESPERADA`).
12. Monte a nota com premissas, movimento e matriz (`TG40-35F-PERDA-ESPERADA`).

## Exemplo

Números e taxas fictícios.

| Faixa | Saldo (R$) | Taxa | Perda (R$) |
|---|---|---|---|
| a vencer | 500.000 | 0,5% | 2.500 |
| 1 a 30 dias | 100.000 | 2% | 2.000 |
| 31 a 90 dias | 40.000 | 8% | 3.200 |
| 91 a 180 dias | 20.000 | 30% | 6.000 |
| mais de 180 dias | 10.000 | 80% | 8.000 |
| **Total** | **670.000** | | **21.700** |

Se a provisão anterior era de R$ 15.000 e não houve baixas, a despesa do período é de R$ 6.700.

## Como saber que deu certo

A provisão do ano anterior, comparada com o que de fato se perdeu, ficou perto. Se não ficou, a diferença foi explicada e a taxa foi revista.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Saldo a vencer sem perda | método antigo, de perda incorrida | calcular taxa também para essa faixa |
| Taxas iguais às da norma | exemplo copiado | levantar o histórico |
| Provisão igual à perda dedutível | critério fiscal usado na contabilidade | refazer e avaliar o diferido |
| Taxas iguais há anos | falta de visão de futuro | refazer o passo 6 |

## Relacionados

- [perda esperada de crédito](../concepts/perda-esperada.md)
