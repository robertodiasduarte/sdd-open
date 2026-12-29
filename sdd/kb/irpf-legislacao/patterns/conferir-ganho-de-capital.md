# Conferir o requisito que calcula ganho de capital ou resultado em bolsa

> **Resolve:** saber se um requisito de venda de bens, ações ou criptoativos chega ao imposto certo, no mês certo.
> **Fonte:** as regras citadas em cada passo; exemplo da Receita em `casos/`.
> **Vale para:** vendas feitas por residente desde 2025-01-01.

## Quando usar

- O sistema registra compra e venda de imóvel, participação, veículo, ação, cota de fundo ou criptoativo.

## Quando NÃO usar

- Vendedor não residente: [NRES-GANHO-CAPITAL](../rules/NRES-GANHO-CAPITAL.md).
- Renda fixa e fundos comuns, em que o banco retém: [APLIC-RENDA-FIXA](../rules/APLIC-RENDA-FIXA.md), [APLIC-FUNDOS-COME-COTAS](../rules/APLIC-FUNDOS-COME-COTAS.md).

## Passo a passo

1. **Onde está o bem ou a instituição?** No exterior, a conta muda: [EXT-APLICACOES](../rules/EXT-APLICACOES.md), [EXT-DEMAIS-BENS](../rules/EXT-DEMAIS-BENS.md).
2. **É bolsa?** Apuração mensal, com perdas separadas: [APLIC-BOLSA-ALIQUOTAS](../rules/APLIC-BOLSA-ALIQUOTAS.md), [APLIC-BOLSA-PERDAS](../rules/APLIC-BOLSA-PERDAS.md). Senão, venda a venda: [GCAP-FATO](../rules/GCAP-FATO.md).
3. **Guarda o custo e a prova?** [GCAP-CUSTO](../rules/GCAP-CUSTO.md), [GCAP-PARTICIPACAO](../rules/GCAP-PARTICIPACAO.md).
4. **Testa a isenção certa, pelo valor de venda?** [APLIC-BOLSA-ISENCAO-20-MIL](../rules/APLIC-BOLSA-ISENCAO-20-MIL.md), [GCAP-PEQUENO-VALOR](../rules/GCAP-PEQUENO-VALOR.md), [GCAP-UNICO-IMOVEL](../rules/GCAP-UNICO-IMOVEL.md), [GCAP-IMOVEL-180-DIAS](../rules/GCAP-IMOVEL-180-DIAS.md).
5. **É imóvel?** Aplica os fatores de redução? [GCAP-REDUCAO-IMOVEL](../rules/GCAP-REDUCAO-IMOVEL.md).
6. **Alíquota certa?** Fora da bolsa, por parcela do ganho: [GCAP-ALIQUOTAS](../rules/GCAP-ALIQUOTAS.md). Em bolsa, 15%, ou 20% no day trade: [APLIC-BOLSA-ALIQUOTAS](../rules/APLIC-BOLSA-ALIQUOTAS.md). Cota de fundo imobiliário, 20%: [APLIC-FII-GANHO](../rules/APLIC-FII-GANHO.md).
7. **Venda a prazo?** Imposto a cada parcela, com juros à parte: [GCAP-A-PRAZO](../rules/GCAP-A-PRAZO.md).
8. **Vencimento no mês seguinte?** [GCAP-PRAZO](../rules/GCAP-PRAZO.md).

## Como saber que deu certo

Permuta de imóvel de custo R$ 60.000,00 com torna de R$ 10.000,00 dá ganho de R$ 1.428,57, antes da redução: `casos/gcap-permuta-com-torna-mai2025.json`.

Ganho de R$ 6.000.000,00 dá R$ 925.000,00: 15% sobre 5 milhões e 17,5% sobre 1 milhão. É conta desta base.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Ganho de R$ 6.000.000,00 taxado inteiro a 17,5% | faixa aplicada ao total | passo 6 |
| Isenção pelo lucro pequeno | limite comparado com o ganho | passo 4 |
| Perda de day trade abatida de operação comum sem separação | um saldo só | passo 2 |
| Imposto só na declaração | faltou o vencimento mensal | passo 8 |
