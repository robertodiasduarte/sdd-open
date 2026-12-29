# Conferir o requisito que prepara a declaração anual

> **Resolve:** saber se um requisito de declaração, retificação ou pagamento do saldo cobre o que a regra pede.
> **Fonte:** as regras citadas em cada passo; exemplos da Receita em `casos/`.
> **Vale para:** ano-calendário 2025 (exercício 2026). Para o exercício 2027, os prazos e limites ainda não existem.

## Quando usar

- O sistema junta dados para a declaração, simula o imposto do ano ou controla quotas e multas.

## Quando NÃO usar

- Gerar ou transmitir o arquivo da declaração: fora desta base.
- Retenção do mês: [calcular-irrf-mensal](calcular-irrf-mensal.md).

## Passo a passo

1. **De que ano é a renda?** Prazo e limite vêm de tabela por ano, e não fixos no código? [DAA-PRAZO-2025](../rules/DAA-PRAZO-2025.md), [DAA-OBRIGADOS-2025](../rules/DAA-OBRIGADOS-2025.md).
2. **Testa todos os casos de obrigação?** Um só já obriga, inclusive isentos e bens.
3. **Classifica cada rendimento?** Isento, exclusivo ou no ajuste: [isento-exclusivo-ou-ajuste](../concepts/isento-exclusivo-ou-ajuste.md).
4. **Soma os dependentes e trata o casal sem misturar?** [DAA-DEPENDENTE-SOMA](../rules/DAA-DEPENDENTE-SOMA.md), [DAA-CASAL](../rules/DAA-CASAL.md), [DAA-UNICA-2025](../rules/DAA-UNICA-2025.md).
5. **Compara deduções e desconto simplificado?** [DAA-BASE](../rules/DAA-BASE.md).
6. **Só compensa imposto com rendimento declarado?** [DAA-IMPOSTO-RETIDO](../rules/DAA-IMPOSTO-RETIDO.md).
7. **Cobre todos os bens pelo custo?** [DAA-BENS](../rules/DAA-BENS.md), [DAA-DIVIDAS](../rules/DAA-DIVIDAS.md), [DAA-PATRIMONIO-DESCOBERTO](../rules/DAA-PATRIMONIO-DESCOBERTO.md).
8. **Divide em quotas certas?** [PAG-QUOTAS](../rules/PAG-QUOTAS.md), [PAG-QUOTAS-2025](../rules/PAG-QUOTAS-2025.md).
9. **Trata retificação e atraso?** [DAA-RETIFICAR](../rules/DAA-RETIFICAR.md), [PAG-RETIFICACAO](../rules/PAG-RETIFICACAO.md), [PAG-MULTA-DECLARACAO-2025](../rules/PAG-MULTA-DECLARACAO-2025.md).

## Como saber que deu certo

Imposto devido de R$ 50.000,00, com R$ 70.000,00 já pagos e entrega em atraso, dá multa de R$ 500,00 a R$ 10.000,00: `casos/multa-atraso-devido-50000.json`.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Multa zero para quem tem restituição | calculou sobre o saldo | passo 9 |
| Prazo de 29 de maio repetido para 2027 | data fixa no código | passo 1 |
| Quota de R$ 40,00 em imposto de R$ 100,00 ou mais | não limitou o número de quotas | passo 8 |
| 13º somado aos salários | faltou classificar | passo 3 |
