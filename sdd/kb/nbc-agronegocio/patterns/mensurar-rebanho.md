# Mensurar o rebanho no fechamento

> **Resolve:** medir o gado pelo valor justo menos a despesa de venda e separar o ganho em físico e preço.
> **Fonte:** NBCTG29R2, itens 10 a 30 e 50 a 52; ordem dos passos proposta nesta base; exemplo no molde do Exemplo 2 do Apêndice, que acompanha mas não faz parte da norma — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades com atividade agrícola; texto da NBC TG 29 (R2), com efeito desde 2016-01-01, e a mudança de 2022 no item 22

## Quando usar

- No fechamento de fazenda de cria, recria, engorda ou leite, nas normas completas ou na NBC TG 1000 a valor justo.

## Quando NÃO usar

- Pequena empresa ou microentidade: veja [qual norma por porte](../concepts/qual-norma-por-porte.md).
- Valor justo não confiável na entrada: método de custo (`TG29-30-CUSTO-EXCECAO`).

## Passo a passo

1. Faça o inventário físico por categoria, sexo e idade (`TG29-15-AGRUPAR`). Confira com o controle de nascimentos, mortes, compras e vendas (`TG29-10-RECONHECER`).
2. Para cada categoria, obtenha o preço do mercado principal na data, por cabeça ou por arroba.
3. Desconte a despesa de venda: frete e comissão (`TG29-12-VALOR-JUSTO`).
4. Ignore preço de contrato de venda futura (`TG29-16-CONTRATO-FUTURO`).
5. Multiplique quantidade por valor líquido. A diferença para o saldo anterior, depois de compras e vendas, vai ao resultado (`TG29-26-GANHO-RESULTADO`).
6. Separe a variação de preço da variação física, como no exemplo (`TG29-50-CONCILIACAO`).
7. Monte a conciliação e as notas pelo roteiro [fechar e divulgar](fechar-e-divulgar.md).

## Exemplo

Números fictícios, já líquidos da despesa de venda. Fazenda Delta, ano de 20X1.

- Em 1º de janeiro: 200 novilhas de 12 meses, a R$ 2.000 cada.
- Em 1º de julho: nascem 50 bezerros. Valor de um recém-nascido nessa data: R$ 800.
- Em 31 de dezembro: animal de 12 meses vale R$ 2.100; de 24 meses, R$ 3.000; recém-nascido, R$ 850; de 6 meses, R$ 1.000.
- Não houve compra, venda nem morte.

| Linha | Cálculo | R$ |
|---|---|---|
| Saldo em 1º de janeiro | 200 × 2.000 | 400.000 |
| Nascimentos (físico, na entrada) | 50 × 800 | 40.000 |
| Variação de preço das novilhas | 200 × (2.100 − 2.000) | 20.000 |
| Variação de preço dos bezerros | 50 × (850 − 800) | 2.500 |
| Variação física das novilhas | 200 × (3.000 − 2.100) | 180.000 |
| Variação física dos bezerros | 50 × (1.000 − 850) | 7.500 |
| **Saldo em 31 de dezembro** | 200 × 3.000 + 50 × 1.000 | **650.000** |

Ganho no resultado: R$ 250.000. Desse total, R$ 22.500 vêm de preço e R$ 227.500 de mudança física.

## Como saber que deu certo

- Saldo inicial + compras − vendas + ganhos − perdas = saldo final.
- Quantidade de cabeças no balanço igual à do inventário físico.
- Nenhum preço de contrato futuro usado.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Conciliação não fecha | nascimento ou morte fora do controle | refazer o passo 1 |
| Ganho alto sem explicação | preço bruto, sem despesa de venda | refazer o passo 3 |
| Ganho no patrimônio líquido | confusão com ajuste de avaliação | levar ao resultado |
| Rebanho ao custo nas normas completas | uso indevido do item 30 | ver `TG29-30-CUSTO-EXCECAO` |

## Relacionados

- [valor justo menos despesa de venda](../concepts/valor-justo-menos-despesa-de-venda.md)
- [fechar e divulgar](fechar-e-divulgar.md)
