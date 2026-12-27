# Conferir o requisito que trata aluguel ou carnê-leão

> **Resolve:** saber se um requisito de administração de aluguéis, plataforma de temporada ou carnê-leão chega ao imposto certo.
> **Fonte:** as regras citadas em cada passo; exemplos da Receita em `casos/`.
> **Vale para:** rendimentos recebidos por residente desde 2025-01-01.

## Quando usar

- O sistema cobra, repassa ou declara aluguel de pessoa física.
- O sistema calcula o carnê-leão de autônomo, locador ou de quem recebe do exterior.

## Quando NÃO usar

- Imóvel que pertence a pessoa jurídica.
- Ganho na venda do imóvel: [conferir-ganho-de-capital](conferir-ganho-de-capital.md). Aplicações no exterior: [renda-no-exterior](../concepts/renda-no-exterior.md).

## Passo a passo

1. **Quem paga?** Empresa retém ([ALUG-PJ](../rules/ALUG-PJ.md)); pessoa física, não ([ALUG-PF](../rules/ALUG-PF.md)).
2. **Quem é o dono do rendimento?** Vários donos, usufruto, cessão: [ALUG-CONDOMINOS](../rules/ALUG-CONDOMINOS.md), [ALUG-CEDIDO-TERCEIROS](../rules/ALUG-CEDIDO-TERCEIROS.md).
3. **Que data vale?** A do pagamento do inquilino: [ALUG-DATA](../rules/ALUG-DATA.md).
4. **O que soma?** Multa, juros, luvas e taxas: [ALUG-ACRESCIMOS](../rules/ALUG-ACRESCIMOS.md), [ALUG-TEMPORADA](../rules/ALUG-TEMPORADA.md).
5. **O que sai?** Só a lista da lei, e só se o locador pagou: [ALUG-EXCLUSOES](../rules/ALUG-EXCLUSOES.md), [ALUG-NAO-DEDUTIVEL](../rules/ALUG-NAO-DEDUTIVEL.md), [ALUG-IPTU](../rules/ALUG-IPTU.md).
6. **Deduções ou desconto simplificado?** Compara e usa o maior, sem repetir o que já foi usado na fonte: [CLEAO-DEDUCOES](../rules/CLEAO-DEDUCOES.md).
7. **Tabela e, desde 2026, redutor:** [CLEAO-REDUTOR-2026](../rules/CLEAO-REDUTOR-2026.md).
8. **Moeda estrangeira?** [CLEAO-CONVERSAO](../rules/CLEAO-CONVERSAO.md), [CLEAO-IMPOSTO-EXTERIOR](../rules/CLEAO-IMPOSTO-EXTERIOR.md).
9. **Prazo e código:** [CLEAO-PRAZO](../rules/CLEAO-PRAZO.md).

## Como saber que deu certo

Aluguel de R$ 3.500,00 com multa de R$ 175,00 e comissão de 10%, recebido de pessoa física em outubro de 2025, dá R$ 20,36: `casos/cleao-aluguel-3675-out2025.json`.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Imposto de R$ 101,97 no exemplo acima | falta o desconto simplificado | passo 6 |
| Sistema manda o inquilino pessoa física reter | não perguntou quem paga | passo 1 |
| Juros do financiamento abatidos | campo de outras despesas | passo 5 |
