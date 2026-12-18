# Da lavoura ao estoque: registrar a colheita

> **Resolve:** baixar a lavoura, dar entrada no produto colhido e seguir no estoque.
> **Fonte:** NBCTG29R2, itens 3, 13, 26 a 29, 32 e 50(d); NBCTG16R2, itens 3(a), 4 e 20; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades com atividade agrícola; texto da NBC TG 29 (R2), com efeito desde 2016-01-01, e a mudança de 2022 no item 22

## Quando usar

- Na colheita de grãos, café, laranja, cana ou madeira, nas normas completas ou na NBC TG 1000.

## Quando NÃO usar

- Gastos de formação de cafezal, laranjal ou outra planta portadora: vão ao imobilizado (`TG27-22A-PORTADORA-CUSTO`).
- Pequena empresa e microentidade: veja [qual norma por porte](../concepts/qual-norma-por-porte.md).

## Passo a passo

1. Durante o ciclo, acumule os gastos da lavoura no ativo biológico.
2. No fechamento antes da colheita, meça a lavoura a valor justo menos despesa de venda (`TG29-12-VALOR-JUSTO`). Pouco depois do plantio, o custo pode servir de estimativa (`TG29-24-CUSTO-APROXIMA`).
3. Na colheita, meça o produto pelo preço da região na data, menos a despesa de venda (`TG29-13-PRODUTO-COLHIDO`, `TG29-32-PRODUTO-SEMPRE-VJ`).
4. Dê entrada no estoque por esse valor e baixe o saldo da lavoura. A diferença vai ao resultado (`TG29-26-GANHO-RESULTADO`).
5. A partir daí, aplique a NBC TG 16 (`TG29-1-ALCANCE`). Se for prática do setor, o produtor pode manter o estoque pelo valor realizável líquido (`TG16-3-PRODUTOR-VRL`).
6. Na venda, a receita segue a base de [receitas e passivos](../../nbc-receitas-e-passivos/index.md), e o custo da venda é o valor de entrada no estoque.

## Exemplo

Números fictícios. Fazenda Ômega planta 1.000 hectares de soja. Na colheita, o saldo da lavoura no ativo biológico é R$ 5.100.000. A colheita rende 60 sacas por hectare: 60.000 sacas. O preço na região é R$ 120 por saca. Frete até o armazém e comissão somam R$ 4 por saca.

| Linha | Cálculo | R$ |
|---|---|---|
| Produto colhido | 60.000 × (120 − 4) | 6.960.000 |
| Baixa da lavoura | | (5.100.000) |
| **Ganho na colheita, no resultado** | | **1.860.000** |

Meses depois, a soja é vendida a R$ 125 a saca. A receita é R$ 7.500.000. O custo da venda é R$ 6.960.000.

## Como saber que deu certo

- O estoque de soja entrou pelo preço da colheita, não pelo custo de produção.
- A lavoura colhida saiu do ativo biológico; a conciliação mostra a redução por colheita.
- O ganho na colheita aparece separado da receita de venda.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Estoque pelo custo de produção | colheita sem medir o produto | refazer o passo 3 |
| Ganho contado duas vezes | lavoura não baixada | refazer o passo 4 |
| Formação do cafezal no ativo biológico | confusão com planta portadora | levar ao imobilizado |

## Relacionados

- [o que é ativo biológico](../concepts/o-que-e-ativo-biologico.md)
- [mensurar o rebanho](mensurar-rebanho.md)
