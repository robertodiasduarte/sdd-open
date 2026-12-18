# Contabilizar empréstimos, do contrato à renegociação

> **Resolve:** registrar a dívida pelo custo amortizado e tratar tarifas, renegociação e baixa.
> **Fonte:** NBCTG48, NBCTG39R5, NBCTG40R3 e REVNBC33; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** entidades nas normas completas; exercícios iniciados a partir de 2018-01-01, com as regras de pagamento eletrônico e de evento contingente a partir de 2026-01-01

## Quando usar

- Dívida nova, aditivo de contrato e fechamento.

## Quando NÃO usar

- Arrendamento: veja [ativos](../../nbc-ativos/index.md).
- Juros capitalizados em obra: NBC TG 20, também em [ativos](../../nbc-ativos/index.md).
- NBC TG 1001 ou 1002: use a [base de pequenas e microempresas](../../nbc-pequenas-e-micro/index.md).

## Passo a passo

1. Leia o contrato e confirme que é dívida, não capital (`TG39-15-ESSENCIA`). Se for conversível, veja `TG39-28-COMPOSTO`.
2. Procure derivativo embutido (`TG48-4.3.3-DERIVATIVO-EMBUTIDO`) e classifique (`TG48-4.2.1-PASSIVOS`).
3. Registre o valor recebido, líquido dos custos da transação (`TG48-5.1.1-MEDICAO-INICIAL`).
4. Se a taxa for subsidiada pelo governo, separe a subvenção: veja [contabilizar subvenção](../../nbc-receitas-e-passivos/patterns/contabilizar-subvencao.md).
5. Calcule a taxa efetiva e monte a planilha de juros (`TG48-5.4.1-JUROS-EFETIVOS`).
6. Houve aditivo? Faça o teste de 10% (`TG48-3.3.2-RENEGOCIACAO`).
7. No fim do ano, confira pagamentos enviados e ainda não liquidados (`TG48-B3.3.8-PAGAMENTO-ELETRONICO`).
8. Baixe só o que foi extinto (`TG48-3.3.1-BAIXA-DE-PASSIVO`).
9. Verifique cláusulas descumpridas e a divisão entre circulante e não circulante.
10. Monte as notas: garantias e atrasos (`TG40-14-GARANTIA-E-ATRASO`), vencimentos (`TG40-31-RISCOS`), valor justo (`TG40-25-VALOR-JUSTO`) e taxa ligada a evento (`TG40-20C-EVENTO-CONTINGENTE`).

## Exemplo

Números fictícios. Empréstimo de R$ 100.000 em 12 parcelas iguais, a 1,5% ao mês. A parcela é de R$ 9.168,00. O banco cobrou tarifa de R$ 2.000, e entraram R$ 98.000. O passivo inicial é R$ 98.000. A taxa efetiva passa a 1,83% ao mês, e os juros do primeiro mês são R$ 1.789,31, não R$ 1.500.

Teste de 10%: os fluxos restantes valem R$ 80.000 pela taxa efetiva original. Os novos, com tarifas e pela mesma taxa, valem R$ 84.000. A diferença é de 5%, e por esse teste a dívida continua a mesma.

## Como saber que deu certo

O saldo da planilha zera na última parcela, e o extrato do banco se concilia com ela. A diferença é só a tarifa ainda não amortizada.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Tarifa inteira na despesa do dia | taxa efetiva não usada | refazer os passos 3 e 5 |
| Aditivo sem cálculo | teste de 10% não feito | refazer o passo 6 |
| Dívida menor que a do banco em dezembro | pagamento agendado baixado cedo | refazer o passo 7 |

## Relacionados

- [como classificar](../concepts/classificacao.md)
