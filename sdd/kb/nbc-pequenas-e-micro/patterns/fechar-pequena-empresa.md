# Fechar o ano de uma pequena empresa

> **Resolve:** chegar ao conjunto completo da NBC TG 1001, com notas.
> **Fonte:** NBCTG1001 e ITG1000; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** exercícios iniciados a partir de 2023-01-01, entidade na NBC TG 1001

## Quando usar

- Encerramento anual de cliente com receita bruta acima de R$ 4,8 milhões e até R$ 78 milhões, já enquadrado.

## Quando NÃO usar

- Demonstração intermediária: a norma cuida só das de final de exercício (P8).
- Lucro real ou companhia fechada, sem antes decidir a norma no [quadro geral](../../nbc-quadro-geral/patterns/escolher-norma-por-porte.md).

## Passo a passo

1. Concilie as contas e faça o corte da receita (`TG1001-23-2-RECEITA`). Separe obras e serviços longos (`TG1001-23-6-OBRA`).
2. Clientes: perda esperada (`TG1001-11-10-PERDA`), duplicatas descontadas (`TG1001-11-17-DUPLICATA`) e prazos acima de um ano (`TG1001-11-6-AVP`).
3. Estoque: custo, ociosidade e preço de venda (`TG1001-13-8-ESTOQUE`).
4. Participações: equivalência (`TG1001-14-5-MEP`) e necessidade de consolidar (`TG1001-9-2-CONSOLIDACAO`).
5. Imobilizado e intangível: vida útil, amortização e perda de valor (`TG1001-17-12-DEPRECIACAO`, `TG1001-17-14-PERDA`, `TG1001-18-6-INTANGIVEL`).
6. Passivos: folha (`TG1001-28-3-FOLHA`), processos (`TG1001-21-2-PROVISAO`), adiantamento de sócio (`TG1001-22-2-AFAC`) e curto ou longo prazo (`TG1001-4-6-CIRCULANTE`).
7. Tributos correntes e diferidos (`TG1001-29-10-DIFERIDO`).
8. Eventos até a emissão, inclusive lucros declarados (`TG1001-32-5-LUCROS`).
9. Monte BP, DRE por função (`TG1001-5-4-FUNCAO`), DMPL ou DLPA (`TG1001-6-2-DLPA`) e DFC (`TG1001-7-6-DFC`, `TG1001-7-9-JUROS`).
10. Escreva as notas: declaração de conformidade (`TG1001-3-2-DECLARACAO`), receita bruta e deduções, políticas e estimativas relevantes, contingências, arrendamentos e partes relacionadas (`TG1001-33-3-PARTES`). Em 2026, se o cliente opera no regime regular, inclua a política, a posição e os valores de [CBS e IBS](../../nbc-demonstracoes-contabeis/concepts/cbs-ibs-na-contabilidade.md): é orientação do CFC, não vinculante.
11. Ligue cada linha das demonstrações à sua nota.
12. Obtenha a Carta de Responsabilidade e as assinaturas (ITG 1000, itens 13, 14 e 23).

## Como saber que deu certo

A DFC explica a variação do caixa, a DMPL fecha com o PL, a receita líquida da DRE é a da nota, e cada item do passo 10 existe ou foi avaliado como não aplicável.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| DRE começa pela receita bruta | modelo de microentidade ou fiscal | levar a composição para nota |
| Juros pagos no operacional da DFC | modelo das normas completas | reclassificar para financiamento |
| Aluguel com ativo de direito de uso | NBC TG 06 aplicada | desfazer; despesa linear |
| Presumido pelo caixa sem diferido | só o tributo pago foi lançado | calcular a diferença temporária |

## Relacionados

- [pequena × micro, tema por tema](../reference/comparativo.md)
