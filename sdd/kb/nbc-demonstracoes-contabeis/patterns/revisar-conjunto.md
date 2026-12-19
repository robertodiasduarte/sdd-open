# Revisar o conjunto de demonstrações contábeis

> **Resolve:** achar erros de apresentação antes de assinar ou publicar.
> **Fonte:** CPC26R1, CPC03R2, CPC09R1, CTG07R1 e OTCFC1; ordem dos passos proposta nesta base — ver [catálogo](../fontes/CATALOGO.md).
> **Vale para:** exercícios iniciados de 2024-01-01 a 2026-12-31, normas completas

## Quando usar

- Antes da assinatura das demonstrações anuais.
- Ao receber demonstrações de terceiros para análise.

## Quando NÃO usar

- Pequena empresa ou microentidade na NBC TG 1001 ou 1002: o conjunto é outro. Veja o [quadro geral](../../nbc-quadro-geral/index.md).
- Exercícios iniciados a partir de 2027: use as regras `TG51-` do [RULE_MAP](../RULE_MAP.md).

## Passo a passo

1. Confira se o conjunto está completo, com comparativos (`TG26-10-CONJUNTO`, `TG26-38-COMPARATIVO`). Houve reapresentação material? Procure o terceiro balanço (`TG26-40A-TERCEIRO-BALANCO`).
2. Teste as amarrações:
   - caixa final da DFC = caixa do BP, ou nota que concilie;
   - lucro líquido da DRE = início da DRA = DMPL;
   - saldos da DMPL = PL do BP;
   - DVA: total a distribuir = total distribuído, e capital próprio = lucro líquido (`TG09-15-FECHAMENTO`).
3. No balanço, revise os empréstimos contra os contratos e os covenants (`TG26-69-PASSIVO-CIRCULANTE`, `TG26-72B-COVENANTS`). Confira se há tributo diferido no circulante.
4. Na DRE, procure item "extraordinário" (`TG26-87-EXTRAORDINARIO`), receita compensada com despesa (`TG26-32-COMPENSACAO`) e a nota de despesas por natureza (`TG26-104-NATUREZA`).
5. Na DFC, procure compra financiada lançada como se fosse caixa (`TG03-43-NAO-CAIXA`) e juros e dividendos fora do padrão sem nota (`TG03-34A-JUROS-ATE-2026`).
6. Pergunte se há risco sacado, forfait ou confirming. Se sim, exija a nota (`TG03-44F-RISCO-SACADO`).
7. Nas notas, corte transcrição de norma e política que não se aplica (`CTG07-32-SEM-COPIA`). Confira julgamentos, estimativas e continuidade (`TG26-117-POLITICA-MATERIAL`, `TG26-25-CONTINUIDADE`).
8. Verifique se as notas tratam da entrada da NBC TG 51, se o efeito for relevante.
9. No exercício de 2026, confira a política de CBS e IBS: receita sem os tributos (`OTCFC1-5-RECEITA-LIQUIDA`), créditos fora do custo (`OTCFC1-12-CREDITO`) e nota com a posição e os valores, mesmo não reconhecidos (`OTCFC1-30-NOTA-2026`).

## Como saber que deu certo

As quatro amarrações do passo 2 fecham, e cada exceção dos passos 3 a 9 tem uma nota ou um ajuste registrado.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| DVA não fecha | receita com tributos e insumos sem tributos | aplicar `TG09-14-TRIBUTOS` |
| DFC não bate com o BP | equivalente de caixa mal classificado ou conta garantida | rever `TG03-7-EQUIVALENTES` e a nota de composição |
| Empréstimo longo com covenant quebrado | perdão do banco após o balanço | reclassificar para o circulante |
| Notas longas e genéricas | cópia de modelo | cortar pelo critério de materialidade |

## Relacionados

- [o que cada demonstração responde](../concepts/conjunto-de-demonstracoes.md)
- [circulante e covenants](../concepts/circulante-e-covenants.md)
- [CBS e IBS](../concepts/cbs-ibs-na-contabilidade.md)
