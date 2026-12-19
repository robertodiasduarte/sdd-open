# Contabilizar um arrendamento (arrendatário)

> **Resolve:** levar aluguel ao balanço, do contrato à nota.
> **Fonte:** NBCTG06R3 e REVNBC31; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2019-01-01

## Quando usar

- Contrato novo, renovação ou revisão dos aluguéis no fechamento.

## Quando NÃO usar

- NBC TG 1001 ou 1002: o tratamento é outro. Use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).
- Quem aluga o bem para terceiros: veja `TG06-62-ARRENDADOR`.

## Passo a passo

1. Levante os contratos, inclusive os de serviço com equipamento dedicado (`TG06-9-IDENTIFICAR`).
2. Separe as isenções e decida se serão usadas (`TG06-5-ISENCOES`).
3. Defina o prazo, com renovações razoavelmente certas (`TG06-18-PRAZO`).
4. Liste os pagamentos que entram: fixos, ligados a índice, multa e compra provável (`TG06-22-BALANCO`).
5. Defina a taxa: a implícita ou a incremental, com memória de cálculo.
6. Calcule o valor presente e lance ativo e passivo.
7. Todo mês: juros no passivo, pagamento e depreciação do ativo (`TG06-32-DEPRECIACAO`).
8. No reajuste ou na mudança de contrato, remensure (`TG06-42-REAJUSTE`).
9. No balanço, separe curto e longo prazo e apresente conforme `TG06-50-APRESENTACAO`. A partir de 2027, veja `TG06-49-JUROS-2027`.

## Exemplo

Números fictícios: aluguel de R$ 10.000 por mês, pago no fim do mês, por 36 meses, com taxa de 1% ao mês.

| Passo | Valor |
|---|---|
| Passivo e ativo no início | R$ 301.075,05 |
| Juros do 1º mês | R$ 3.010,75 |
| Redução do principal no 1º mês | R$ 6.989,25 |
| Depreciação mensal (36 meses) | R$ 8.363,20 |
| Despesa do 1º mês | R$ 11.373,95, contra R$ 10.000 no aluguel linear |

## Como saber que deu certo

O passivo zera no último pagamento, o ativo zera no fim do prazo, e a soma de juros e depreciação é igual ao total pago.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Passivo não zera | pagamento no início do mês tratado como no fim | refazer o fluxo |
| Todo aluguel anual fora do balanço | prazo contratual usado sem avaliar renovação | refazer o passo 3 |
| Reajuste lançado em despesa | passivo não remensurado | refazer o passo 8 |

## Relacionados

- [onde classificar o bem](../concepts/classificar-o-ativo.md)
