# Encerrar estoques

> **Resolve:** chegar ao saldo de estoque correto no fechamento.
> **Fonte:** NBCTG16R2; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01

## Quando usar

- Fechamento anual de comércio ou indústria.

## Quando NÃO usar

- Produto agrícola e commodities a valor justo: fora desta base.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Concilie a contagem física com o controle e com a contabilidade. Trate o corte de mercadoria em trânsito.
2. Confira o custo de compra: sem tributo recuperável e sem desconto comercial (`TG16-11-CUSTO-AQUISICAO`).
3. Na indústria, compare produção real com capacidade normal e tire a ociosidade (`TG16-13-CAPACIDADE-NORMAL`).
4. Retire desperdício anormal, armazenagem comum e gasto de venda (`TG16-16-FORA-DO-CUSTO`).
5. Confirme PEPS ou média, igual para itens semelhantes (`TG16-25-PEPS-OU-MEDIO`).
6. Compare custo e valor realizável líquido, item a item (`TG16-29-ITEM-A-ITEM`). Comece por itens sem giro, vencidos e com margem negativa.
7. Reavalie as perdas de anos anteriores (`TG16-33-REVERSAO`).
8. Monte a nota (`TG16-36-NOTA`).

## Exemplo

Números fictícios. Capacidade normal de 10.000 unidades, custo fixo de R$ 200.000 e produção de 6.000. O fixo por unidade é R$ 20,00. Vão ao custo da produção R$ 120.000, e R$ 80.000 são despesa do período.

## Como saber que deu certo

O saldo por item bate com a contagem, nenhum item está acima do valor realizável líquido e a ociosidade aparece em despesa.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Custo unitário sobe em ano fraco | ociosidade no estoque | refazer o passo 3 |
| Perda calculada sobre o total | média esconde itens ruins | refazer item a item |
| Margem negativa em janeiro | valor realizável não testado | ver se a condição já existia em dezembro |

## Relacionados

- [o que entra no custo](../concepts/o-que-entra-no-custo.md)
