# Aplicar a equivalência patrimonial

> **Resolve:** chegar ao saldo do investimento em coligada, empreendimento conjunto ou controlada no balanço individual.
> **Fonte:** NBCTG18R4, ITG09R2, NBCTG36R3 e NBCTG45R3; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2025-01-01

## Quando usar

- Em todo fechamento com coligada ou empreendimento controlado em conjunto.
- No balanço individual da controladora.

## Quando NÃO usar

- Participação sem influência: veja [instrumentos financeiros](../../nbc-instrumentos-financeiros/index.md).
- Operação em conjunto (`TG19-20-CONTABILIZAR`).
- Investimento dispensado (`TG18-17-DISPENSAS`) ou à venda (`TG18-20-VENDA-PLANEJADA`).
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Confirme a classificação em [que tipo de investimento é](../concepts/tipo-de-investimento.md).
2. Peça o balanço da investida na mesma data. Se não der, veja o limite (`TG18-34-DATA-DO-BALANCO`).
3. Ajuste as políticas contábeis (`TG18-35-POLITICAS`).
4. Na compra, separe patrimônio, mais-valia e ágio (`TG18-32-AGIO`, `ITG09-23-TRES-PARTES`).
5. Ajuste o lucro da investida pela realização da mais-valia.
6. Retire o lucro não realizado: na coligada, `TG18-28-LUCRO-NAO-REALIZADO` e `ITG09-49-ELIMINAR-COLIGADA`; na controlada, `ITG09-55-ELIMINAR-CONTROLADA`.
7. Aplique a porcentagem. Lucro vai ao resultado; outros resultados abrangentes vão ao patrimônio (`TG18-10-METODO`).
8. Deduza os dividendos.
9. Se o saldo chegou a zero, pare e procure obrigações (`TG18-38-PERDAS`).
10. Avalie perda de valor (`TG18-40-PERDA-DE-VALOR`, `ITG09-38-COLIGADA`).
11. Se a participação mudou, veja `TG18-25-REDUCAO`, `TG18-22-FIM-DO-METODO` ou `ITG09-64-MUDANCA-DE-PARTICIPACAO`.
12. Monte a nota (`TG45-21-COLIGADAS`).

## Exemplo

Números fictícios. A Alfa comprou 30% da Gama por R$ 900.000. O patrimônio da Gama é R$ 2.500.000, igual ao valor justo líquido. A parte é R$ 750.000 e o ágio é R$ 150.000.

No ano, a Gama lucrou R$ 500.000 e pagou R$ 200.000 de dividendos. A Alfa vendeu a ela, por R$ 600.000, um estoque que custou R$ 500.000 e ainda está lá. O lucro, líquido de 34% de tributos, é R$ 66.000. A parte não realizada é 30%: R$ 19.800.

| Movimento | R$ |
|---|---|
| Custo | 900.000 |
| 30% do lucro | 150.000 |
| Lucro não realizado | (19.800) |
| 30% dos dividendos | (60.000) |
| **Saldo final** | **970.200** |

Equivalência no resultado: R$ 130.200.

## Como saber que deu certo

O saldo é igual à soma das partes: 30% do patrimônio final (R$ 840.000), mais ágio (R$ 150.000), menos lucro não realizado (R$ 19.800).

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Dividendo em receita | método do custo por hábito | abater do investimento |
| Investimento negativo | perdas além do zero | refazer o passo 9 |
| Lucro individual diferente do consolidado | eliminação parcial em controlada | refazer o passo 6 |
| Saldo não bate com as partes | mais-valia sem controle | refazer o passo 5 |

## Relacionados

- [ágio e mais-valia](../concepts/agio-e-mais-valia.md)
- [consolidar as demonstrações](consolidar.md)
