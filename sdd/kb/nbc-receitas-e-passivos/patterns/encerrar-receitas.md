# Encerrar receitas

> **Resolve:** conferir se a receita do ano está no valor e no período certos.
> **Fonte:** NBCTG47 e NBCTG12R1; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01

## Quando usar

- Fechamento anual, ou entrada de um tipo novo de contrato.

## Quando NÃO usar

- Aluguéis (NBC TG 06), seguros e instrumentos financeiros.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Agrupe os contratos por tipo e leia um modelo de cada (`TG47-9-CONTRATO`).
2. Liste o que é prometido em cada tipo (`TG47-22-OBRIGACOES`) e veja se a entidade é principal ou agente (`TG47-B34-PRINCIPAL-AGENTE`).
3. Tire do preço o que é de terceiros (`TG47-47-PRECO`) e estime descontos, bônus e multas (`TG47-56-VARIAVEL`).
4. Separe juros de venda longa (`TG47-60-FINANCIAMENTO`, `TG12-26-QUANDO`, `TG12-13-REVERSAO`).
5. Divida o preço dos pacotes (`TG47-74-ALOCAR`).
6. Defina se a receita é no momento ou ao longo do tempo (`TG47-31-CONTROLE`, `TG47-35-AO-LONGO-DO-TEMPO`). Licenças: `TG47-B56-LICENCA`.
7. Teste o corte: compare entregas e notas dos últimos dias de dezembro e dos primeiros de janeiro.
8. Ajuste devoluções e garantias (`TG47-B21-DEVOLUCAO`, `TG47-B28-GARANTIA`).
9. Trate aditivos (`TG47-20-MODIFICACAO`) e custos de contrato (`TG47-91-CUSTO-DE-OBTER`, `TG47-95-CUSTO-DE-CUMPRIR`).
10. Separe recebíveis, ativos e passivos de contrato (`TG47-105-SALDOS`).
11. Monte as notas e a conciliação com a receita fiscal (`TG47-112A-CONCILIACAO`, `TG47-114-NOTA`).

## Exemplo

Números fictícios: venda de R$ 100.000 para receber em 12 meses, com taxa de 1% ao mês. A receita é R$ 88.744,92, e os R$ 11.255,08 restantes são receita de juros ao longo do prazo.

## Como saber que deu certo

A receita da DRE se concilia com a fiscal, e toda diferença tem nome: corte, juros, pacote, devolução ou agente.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Receita igual ao total das notas, sempre | passos 2 a 8 não feitos | revisar por tipo de contrato |
| Adiantamento de cliente parado | entrega feita sem baixa | conferir entregas |
| Margem muito baixa em intermediação | agente registrado como principal | refazer o passo 2 |

## Relacionados

- [receita em cinco passos](../concepts/receita-em-cinco-passos.md)
