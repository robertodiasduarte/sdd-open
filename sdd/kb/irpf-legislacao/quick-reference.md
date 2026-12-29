# Imposto de renda da pessoa física — consulta rápida

> Para quem já entende o domínio e só precisa lembrar. Data-base 27/12/2026, **pendente de revisão**.

## Decisão rápida

| Se você quer... | Faça |
|---|---|
| Saber se uma regra vale na data | [patterns/conferir-vigencia-da-regra.md](patterns/conferir-vigencia-da-regra.md) e o [RULE_MAP.md](RULE_MAP.md) |
| Conferir um cálculo de retenção | [patterns/calcular-irrf-mensal.md](patterns/calcular-irrf-mensal.md) |
| Conferir uma distribuição de lucros | [patterns/conferir-distribuicao-de-lucros.md](patterns/conferir-distribuicao-de-lucros.md) |
| Conferir aluguel ou carnê-leão | [patterns/conferir-aluguel-e-carne-leao.md](patterns/conferir-aluguel-e-carne-leao.md) |
| Conferir a declaração anual | [patterns/conferir-declaracao-anual.md](patterns/conferir-declaracao-anual.md) |
| Conferir venda de bens, ações ou criptoativos | [patterns/conferir-ganho-de-capital.md](patterns/conferir-ganho-de-capital.md) |
| Conferir quem sai do Brasil ou chega | [patterns/conferir-mudanca-de-residencia.md](patterns/conferir-mudanca-de-residencia.md) |
| Classificar uma rubrica de folha | [concepts/verbas-do-trabalho.md](concepts/verbas-do-trabalho.md) |

## Tabela mensal

| Base de cálculo até | Alíquota | Deduzir, jan. a abr./2025 | Deduzir, desde mai./2025 |
|---|---|---|---|
| 2.259,20 (até abr./2025) ou 2.428,80 (desde maio) | zero | — | — |
| 2.826,65 | 7,5% | 169,44 | 182,16 |
| 3.751,05 | 15% | 381,44 | 394,16 |
| 4.664,68 | 22,5% | 662,77 | 675,49 |
| acima | 27,5% | 896,00 | 908,73 |

## Valores que se esquece

| O quê | Valor | Regra |
|---|---|---|
| Redutor mensal de 2026 | zera até R$ 5.000,00; até R$ 7.350,00, 978,62 − 0,133145 × rendimento bruto tributável | [TAB-REDUTOR-MENSAL-2026](rules/TAB-REDUTOR-MENSAL-2026.md) |
| Redutor anual de 2026 | zera até R$ 60.000,00; até R$ 88.200,00, 8.429,73 − 0,095575 × rendimento | [TAB-REDUTOR-ANUAL-2026](rules/TAB-REDUTOR-ANUAL-2026.md) |
| Isento na tabela anual | R$ 28.467,20 (2025); R$ 29.145,60 (2026) | [TAB-ANUAL-2025](rules/TAB-ANUAL-2025.md), [TAB-ANUAL-2026](rules/TAB-ANUAL-2026.md) |
| Desconto simplificado mensal | R$ 564,80 até abr./2025; R$ 607,20 desde maio | [DED-SIMPLIF-MENSAL-2025-JAN-ABR](rules/DED-SIMPLIF-MENSAL-2025-JAN-ABR.md), [DED-SIMPLIF-MENSAL-2025-MAI](rules/DED-SIMPLIF-MENSAL-2025-MAI.md) |
| Desconto simplificado anual | 20%, até R$ 16.754,34 (2025) ou R$ 17.640,00 (2026) | [DED-SIMPLIF-ANUAL-2025](rules/DED-SIMPLIF-ANUAL-2025.md), [DED-SIMPLIF-ANUAL-2026](rules/DED-SIMPLIF-ANUAL-2026.md) |
| Dependente | R$ 189,59 por mês; R$ 2.275,08 por ano | [DED-DEPENDENTE-VALOR](rules/DED-DEPENDENTE-VALOR.md) |
| Instrução | R$ 3.561,50 por pessoa, só no ano | [DED-INSTRUCAO](rules/DED-INSTRUCAO.md) |
| Previdência complementar | até 12% dos rendimentos do ano | [DED-PREVIDENCIA-COMPLEMENTAR](rules/DED-PREVIDENCIA-COMPLEMENTAR.md) |
| Retenção de até R$ 10,00 | dispensada | [FONTE-MINIMO-10](rules/FONTE-MINIMO-10.md) |
| Recolhimento da retenção | último dia útil do 2º decêndio do mês seguinte | [FONTE-PRAZO](rules/FONTE-PRAZO.md) |
| Lucros e dividendos, desde 2026 | 10% do total, se passar de R$ 50.000,00 no mês, por empresa e sócio | [LUCRO-RETENCAO-2026](rules/LUCRO-RETENCAO-2026.md) |
| Lucros a não residente, desde 2026 | 10% sobre qualquer valor, recolhidos no dia | [LUCRO-NRES-2026](rules/LUCRO-NRES-2026.md) |
| Código da retenção sobre lucros | 1841 | [LUCRO-PRAZO-2026](rules/LUCRO-PRAZO-2026.md) |
| Juros sobre capital próprio | 15% (2025); 17,5% (2026) | [LUCRO-JCP-2025](rules/LUCRO-JCP-2025.md), [LUCRO-JCP-2026](rules/LUCRO-JCP-2026.md) |
| Tributação mínima | acima de R$ 600.000,00 no ano; alíquota % = base ÷ 60.000 − 10, até 10% | [MINIMA-ALIQUOTA](rules/MINIMA-ALIQUOTA.md) |
| Carnê-leão | último dia útil do mês seguinte, código 0190 | [CLEAO-PRAZO](rules/CLEAO-PRAZO.md) |
| Aluguel de não residente | 15%, recolhidos no dia, código 9478 | [ALUG-NRES](rules/ALUG-NRES.md) |
| Imóvel cedido de graça | 10% do valor venal, na declaração | [ALUG-CESSAO-GRATUITA](rules/ALUG-CESSAO-GRATUITA.md) |
| Obriga a declarar, exercício 2026 | tributáveis acima de R$ 35.584,00; isentos, R$ 200.000,00; bens, R$ 800.000,00; e outros casos | [DAA-OBRIGADOS-2025](rules/DAA-OBRIGADOS-2025.md) |
| Prazo da declaração, exercício 2026 | 29/05/2026; o de 2027 não havia saído | [DAA-PRAZO-2025](rules/DAA-PRAZO-2025.md) |
| Quotas do saldo | até 8, de no mínimo R$ 50,00; abaixo de R$ 100,00, quota única | [PAG-QUOTAS](rules/PAG-QUOTAS.md) |
| Atraso na declaração | 1% ao mês do imposto devido, de R$ 165,74 a 20% | [PAG-MULTA-DECLARACAO](rules/PAG-MULTA-DECLARACAO.md), [PAG-MULTA-DECLARACAO-2025](rules/PAG-MULTA-DECLARACAO-2025.md) |
| Atraso no pagamento | 0,33% ao dia, até 20%, mais Selic e 1% | [PAG-MULTA-MORA](rules/PAG-MULTA-MORA.md) |
| Isenção aos 65 anos | R$ 1.903,98 por mês | [ISEN-65-ANOS](rules/ISEN-65-ANOS.md) |
| Renda fixa | 22,5%, 20%, 17,5% ou 15%, pelo prazo | [APLIC-RENDA-FIXA](rules/APLIC-RENDA-FIXA.md) |
| LCI, LCA, CRI, CRA e LIG | isentas se emitidas e integralizadas até 31/12/2026; 5% desde 2027 | [APLIC-LCI-LCA-2027](rules/APLIC-LCI-LCA-2027.md) |
| Ações | 15%, ou 20% no day trade; isento até R$ 20.000,00 de vendas no mês, menos no day trade | [APLIC-BOLSA-ALIQUOTAS](rules/APLIC-BOLSA-ALIQUOTAS.md), [APLIC-BOLSA-ISENCAO-20-MIL](rules/APLIC-BOLSA-ISENCAO-20-MIL.md) |
| Ganho de capital | 15% a 22,5% por parcela; bem de até R$ 35.000,00 no mês é isento | [GCAP-ALIQUOTAS](rules/GCAP-ALIQUOTAS.md), [GCAP-PEQUENO-VALOR](rules/GCAP-PEQUENO-VALOR.md) |
| Único imóvel | isento até R$ 440.000,00, sem venda em cinco anos | [GCAP-UNICO-IMOVEL](rules/GCAP-UNICO-IMOVEL.md) |
| Aplicações no exterior | 15% na declaração | [EXT-APLICACOES](rules/EXT-APLICACOES.md) |
| Atividade rural | livro-caixa acima de R$ 56.000,00; digital acima de R$ 4.800.000,00 | [RURAL-LIVRO-CAIXA](rules/RURAL-LIVRO-CAIXA.md), [RURAL-LCDPR](rules/RURAL-LCDPR.md) |
| Loteria | 30% acima da primeira faixa mensal | [PREMIO-LOTERIA](rules/PREMIO-LOTERIA.md) |
| Não residente | trabalho 25%; aposentadoria pela tabela; venda de bens 15% a 22,5%; lucros 10%; demais 15%; país com tributação favorecida tem regra própria | [NRES-TRABALHO](rules/NRES-TRABALHO.md), [NRES-APOSENTADORIA](rules/NRES-APOSENTADORIA.md), [NRES-GANHO-CAPITAL](rules/NRES-GANHO-CAPITAL.md), [LUCRO-NRES-2026](rules/LUCRO-NRES-2026.md), [NRES-DEMAIS](rules/NRES-DEMAIS.md), [NRES-PAIS-FAVORECIDO](rules/NRES-PAIS-FAVORECIDO.md) |
| Saída definitiva | Comunicação até fevereiro; Declaração até abril | [SAIDA-DECLARACAO](rules/SAIDA-DECLARACAO.md) |
