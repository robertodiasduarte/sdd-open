# Conferir o requisito que calcula a retenção mensal

> **Resolve:** saber se um requisito de folha, pró-labore, autônomo ou aluguel descreve a retenção completa, na ordem certa e com os números do mês.
> **Fonte:** as regras citadas em cada passo; exemplos da Receita em `casos/`.
> **Vale para:** pagamentos de pessoa jurídica a pessoa física residente, desde 2025-01-01.

## Quando usar

- O sistema calcula imposto retido de pessoa física pela tabela mensal.

## Quando NÃO usar

- 13º, férias e participação nos lucros: cálculo separado, em [verbas-do-trabalho](../concepts/verbas-do-trabalho.md).
- Lucros e dividendos: [conferir-distribuicao-de-lucros](conferir-distribuicao-de-lucros.md). Carnê-leão: [conferir-aluguel-e-carne-leao](conferir-aluguel-e-carne-leao.md).
- Aplicações financeiras: [APLIC-RENDA-FIXA](../rules/APLIC-RENDA-FIXA.md). Rendimentos acumulados: [RRA-ANOS-ANTERIORES](../rules/RRA-ANOS-ANTERIORES.md). Não residente: [conferir-mudanca-de-residencia](conferir-mudanca-de-residencia.md).

## Passo a passo

1. **Data do pagamento.** O requisito escolhe a tabela pela data do pagamento? [TAB-MENSAL-2025-JAN-ABR](../rules/TAB-MENSAL-2025-JAN-ABR.md) até 30/04/2025; [TAB-MENSAL-2025-MAI](../rules/TAB-MENSAL-2025-MAI.md) depois.
2. **Soma do mês.** Soma todos os pagamentos da mesma fonte, com matriz e filiais? [FONTE-SOMA-MES](../rules/FONTE-SOMA-MES.md).
3. **Deduções.** Compara as legais com o desconto simplificado e usa a maior? [DED-SIMPLIF-MENSAL-2025-JAN-ABR](../rules/DED-SIMPLIF-MENSAL-2025-JAN-ABR.md) até 30/04/2025; [DED-SIMPLIF-MENSAL-2025-MAI](../rules/DED-SIMPLIF-MENSAL-2025-MAI.md) depois. A parcela isenta dos 65 anos sai antes, nos dois caminhos: [ISEN-65-ANOS](../rules/ISEN-65-ANOS.md).
4. **Tabela.** Aplica a faixa à base e abate a parcela a deduzir?
5. **Redutor.** Para pagamento desde 01/01/2026, abate o redutor medido pelo rendimento bruto tributável, limitado ao imposto? [TAB-REDUTOR-MENSAL-2026](../rules/TAB-REDUTOR-MENSAL-2026.md).
6. **Mínimo e prazo.** Trata a dispensa de até R$ 10,00 ([FONTE-MINIMO-10](../rules/FONTE-MINIMO-10.md)) e o vencimento ([FONTE-PRAZO](../rules/FONTE-PRAZO.md); doméstico em [FONTE-PRAZO-DOMESTICO](../rules/FONTE-PRAZO-DOMESTICO.md))?
7. **Quem paga o imposto.** Se a fonte assume o ônus, o bruto é reajustado: [FONTE-REAJUSTE](../rules/FONTE-REAJUSTE.md).
8. **Tabela com vigência.** Os números estão em parâmetro com data de início, e não fixos no código?
9. **Centavos.** Diz se arredonda ou corta, e só no valor final? Esta base arredonda, com meio centavo para cima: base de R$ 5.350,50 dá R$ 562,66. As fontes divergem; ver "Centavos" no [índice](../index.md).

## Como saber que deu certo

Os seis casos `irrf-*` de `casos/` dão o imposto esperado, ao centavo.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Salário de R$ 5.000,00 com imposto em 2026 | falta o redutor | passo 5 |
| Redutor em salário acima de R$ 7.350,00 | mediu pela base, e não pelo bruto | passo 5 |
| Aluguel de R$ 6.000,00 com retenção de R$ 741,27 | falta o desconto simplificado | passo 3; o certo em 2025 é R$ 574,29 |
| Imposto muda ao dividir o pagamento em dois | não soma o mês | passo 2 |
| Um centavo a menos que o esperado | corta os centavos, como o totalizador do eSocial | passo 9 |
