# Consolidar as demonstrações do grupo

> **Resolve:** juntar controladora e controladas como se fossem uma empresa só.
> **Fonte:** NBCTG36R3, ITG09R2, NBCTG45R3 e REVNBC33; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2025-01-01

## Quando usar

- Em todo fechamento de quem tem controlada.

## Quando NÃO usar

- Controladora dispensada (`TG36-4-DISPENSA`) ou entidade de investimento (`TG36-31-ENTIDADE-DE-INVESTIMENTO`).
- Coligadas e empreendimentos conjuntos: entram por equivalência.
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Liste as empresas e conclua sobre o controle de cada uma (`TG36-7-CONTROLE`, `TG36-B35-MAIORIA`, `TG36-B74-AGENTE-DE-FATO`).
2. Confira datas (`TG36-B93-DATA`) e período a incluir (`TG36-20-PERIODO`).
3. Ajuste políticas (`TG36-19-POLITICAS`) e converta quem usa outra moeda (`TG02-39-CONVERTER`).
4. Some linha a linha (`TG36-B86-PROCEDIMENTOS`).
5. Elimine o investimento contra o patrimônio da controlada. Leve a mais-valia a cada ativo e o ágio ao intangível.
6. Elimine saldos, receitas e despesas internos.
7. Elimine 100% do lucro que ainda está em ativo do grupo (`ITG09-55-ELIMINAR-CONTROLADA`) e registre o diferido.
8. Separe a parte dos não controladores no patrimônio e no resultado (`TG36-22-NAO-CONTROLADORES`).
9. Trate compras e vendas de cotas (`TG36-23-COMPRA-DE-MINORITARIO`, `TG36-25-PERDA-DE-CONTROLE`).
10. Compare com o individual: lucro e patrimônio dos donos devem ser iguais (`ITG09-64-MUDANCA-DE-PARTICIPACAO`).
11. Monte as notas (`TG45-7-JULGAMENTOS`, `TG45-10-CONTROLADAS`).

## Exemplo

Números fictícios. Continua [a compra da Beta](contabilizar-compra.md). No primeiro ano, a Beta lucrou R$ 400.000 e pagou R$ 100.000 de dividendos. A mais-valia do imóvel (R$ 300.000) é depreciada em 20 anos: R$ 15.000 por ano, R$ 9.900 líquidos de 34%. A marca tem vida indefinida.

| Movimento | Alfa, 80% (R$) | Não controladores, 20% (R$) |
|---|---|---|
| Início | 2.000.000 | 366.000 |
| Lucro ajustado (390.100) | 312.080 | 78.020 |
| Dividendos (100.000) | (80.000) | (20.000) |
| **Fim** | **2.232.080** | **424.020** |

O investimento de R$ 2.232.080 some no consolidado. No lugar entram os ativos e passivos da Beta, a mais-valia e o ágio de R$ 536.000. Os R$ 424.020 ficam no patrimônio líquido, em linha separada.

Se a Alfa tivesse vendido à Beta um estoque com lucro de R$ 50.000, ainda não revendido, seriam eliminados os R$ 50.000 inteiros, com R$ 17.000 de tributo diferido. O efeito de R$ 33.000 seria todo da Alfa, que foi a vendedora.

## Como saber que deu certo

O patrimônio dos donos no consolidado é igual ao do individual. Saldos entre empresas do grupo somam zero.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Saldo interno não zera | datas ou lançamentos diferentes | conciliar antes de eliminar |
| Receita do grupo alta demais | venda interna não eliminada | refazer o passo 6 |
| DRE com o ano todo da empresa comprada em outubro | período errado | refazer o passo 2 |
| Ganho na venda de parte das cotas, com controle mantido | transação entre sócios no resultado | levar ao patrimônio |

## Relacionados

- [que tipo de investimento é](../concepts/tipo-de-investimento.md)
- [aplicar a equivalência](aplicar-equivalencia.md)
