# IRPF_REVIEW: PAGA_DIVIDENDOS

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_PAGA_DIVIDENDOS.md
**Escopo:** anos-calendário de 2026 até aberto · residência residente · rendimentos lucros-dividendos
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já foi publicado, e a declaração do exercício 2027 não está nela.
**Cobertura:** 2 ATs · 1 correções · 1 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** "reter 10% sobre a parte que passa de R$ 50.000,00: com R$ 60.000,00 no mês, a retenção é de R$ 1.000,00"
- **A regra diz:** Quando a mesma empresa paga à mesma pessoa física residente mais de R$ 50.000,00 no mês, a retenção é de 10% sobre o total, sem nenhuma dedução, e não sobre o excedente. Havendo mais de um pagamento no mês, ela é recalculada sobre o total do mês.
- **Sugestão (EARS):** **When** a empresa paga, credita, emprega ou entrega dividendos a um sócio pessoa física residente e o total do mês dessa empresa para esse sócio passa de R$ 50.000,00, the system **shall** reter 10% sobre o total do mês, sem dedução, descontando o que já reteve no mesmo mês; com total de até R$ 50.000,00, não retém.
- **Teste com números:** R$ 60.000,00 no mês → 10% × 60.000,00 = R$ 6.000,00 retidos, líquido de R$ 54.000,00 (o DEFINE retém R$ 1.000,00, ou R$ 5.000,00 a menos); R$ 50.000,00 → retenção zero; R$ 30.000,00 no dia 5 e R$ 30.000,00 no dia 20 → zero no primeiro e R$ 6.000,00 no segundo.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: o sistema paga desde janeiro de 2026 e não separa os lucros apurados até 2025
- **A regra diz:** Não sofre a retenção o lucro que cumpre três condições: resultado apurado até 2025, distribuição aprovada até 31/12/2025 e valor exigível pela lei civil ou empresarial, com pagamento nos termos do ato de aprovação.
- **Leitura A — LUCRO-ATE-2025-SEM-RETENCAO:** a aprovação vai até 31/12/2025, a data da lei; a lei não dá ano final para o pagamento, e a base adota 2028 como limite prudente.
- **Leitura B — RFB-PR-ALTAS-RENDAS-2025:** o manual da Receita (perguntas 7, 8 e 19) exige que o pagamento ocorra até 2028.
- **Leitura C — STF-ADI-7912-MC:** a liminar prorrogou o prazo de aprovação para 31/01/2026; ela ainda não é definitiva, porque falta o julgamento final.
- **Sugestão (EARS):** **When** a empresa paga a um sócio pessoa física residente lucros de resultado apurado até 2025, the system **shall** conferir o ano do resultado, a data da aprovação e o cronograma aprovado, guardados para cada saldo, e não reter os 10% se as três condições forem cumpridas, com os prazos da leitura que o contador escolher; se a aprovação foi em janeiro de 2026, avisar o contador antes de pagar.
- **Teste com números:** R$ 60.000,00 de lucro de 2025, aprovado em 15/12/2025 e pago em março de 2026 conforme o cronograma → retenção zero, líquido de R$ 60.000,00, nas três leituras; o mesmo valor aprovado em 20/01/2026 → aviso ao contador, com retenção de R$ 6.000,00 pela data da lei (leitura A) ou zero pela liminar (leitura C).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | recibo do sócio com o valor bruto, a retenção e o valor líquido | O AT trata só do conteúdo do recibo; o cálculo da retenção que ele mostra é do AT-001, e nenhuma regra do funil trata desse recibo. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
