# Conferir o requisito que distribui lucros ao sócio

> **Resolve:** saber se um requisito de distribuição de lucros calcula, recolhe e guarda o que a regra de 2026 pede.
> **Fonte:** as regras citadas em cada passo.
> **Vale para:** lucros pagos, creditados, empregados ou entregues desde 2026-01-01.

## Quando usar

- O sistema registra, paga ou capitaliza lucro de pessoa jurídica a pessoa física.

## Quando NÃO usar

- Pró-labore: [TRAB-PRO-LABORE](../rules/TRAB-PRO-LABORE.md). Participação do empregado: [TRAB-PLR](../rules/TRAB-PLR.md).
- Registro contábil da distribuição: é da revisão contábil, e não desta base.

## Passo a passo

1. **Há lucro para distribuir?** O que passa do lucro apurado é rendimento comum: [LUCRO-EXCEDENTE](../rules/LUCRO-EXCEDENTE.md). No Simples sem escrituração, há limite: [LUCRO-SIMPLES-LIMITE](../rules/LUCRO-SIMPLES-LIMITE.md).
2. **De que ano é o lucro e quando foi aprovado?** O requisito guarda ano do resultado, data da aprovação e cronograma? [LUCRO-ATE-2025-SEM-RETENCAO](../rules/LUCRO-ATE-2025-SEM-RETENCAO.md).
3. **Onde mora o sócio?** Não residente segue outra conta: [LUCRO-NRES-2026](../rules/LUCRO-NRES-2026.md).
4. **Quanto o sócio já recebeu desta empresa no mês?** Soma e recalcula? [LUCRO-SOMA-MES-2026](../rules/LUCRO-SOMA-MES-2026.md).
5. **Passou de R$ 50.000,00?** Retém 10% do total? [LUCRO-RETENCAO-2026](../rules/LUCRO-RETENCAO-2026.md).
6. **É capitalização?** A Receita também retém: [LUCRO-CAPITALIZACAO-2026](../rules/LUCRO-CAPITALIZACAO-2026.md).
7. **É empresa do Simples?** A Receita aplica a retenção, contra o texto da LC 123: [LUCRO-SIMPLES-2026](../rules/LUCRO-SIMPLES-2026.md). O contador decide.
8. **Recolhe e informa?** Código, prazo e EFD-Reinf: [LUCRO-PRAZO-2026](../rules/LUCRO-PRAZO-2026.md), [LUCRO-REINF](../rules/LUCRO-REINF.md).

## Como saber que deu certo

Dois pagamentos de R$ 30.000,00 no mesmo mês, da mesma empresa ao mesmo sócio residente, dão R$ 6.000,00 de retenção. Um só de R$ 50.000,00 não dá nenhuma.

## Quando dá errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Retenção de R$ 1.000,00 sobre R$ 60.000,00 | calculou só o excedente | passo 5 |
| Nenhuma retenção em dois pagamentos de R$ 30.000,00 | não soma o mês | passo 4 |
| Retenção sobre lucro de 2024 aprovado em 2025 | falta a data da aprovação | passo 2 |
