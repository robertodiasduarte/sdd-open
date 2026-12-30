# IRPF_REVIEW: PAGA_DIVIDENDOS

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_PAGA_DIVIDENDOS.md
**Escopo:** anos-calendário de 2026 até aberto · residência residente · rendimentos lucros-dividendos
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já foi publicado, e a declaração do exercício 2027 não está nela.
**Cobertura:** 2 ATs · 1 correções · 3 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** "reter 10% sobre a parte que passa de R$ 50.000,00: com R$ 60.000,00 no mês, a retenção é de R$ 1.000,00"
- **A regra diz:** Quando a mesma empresa paga mais de R$ 50.000,00 no mês à mesma pessoa física residente, os 10% incidem sobre o total, sem nenhuma dedução, e não sobre o excedente. Havendo mais de um pagamento no mês, a retenção é recalculada sobre o total do mês.
- **Sugestão (EARS):** **When** a empresa paga ou credita dividendos a um sócio pessoa física residente e o total do mês, da mesma empresa ao mesmo sócio, passa de R$ 50.000,00, the system **shall** reter 10% sobre o total do mês, sem dedução, descontando o que já reteve no mesmo mês: com R$ 60.000,00 no mês, a retenção é de R$ 6.000,00.
- **Teste com números:** um pagamento de R$ 60.000,00 → 10% × 60.000,00 = R$ 6.000,00 retidos, líquido de R$ 54.000,00 (o DEFINE reteria R$ 1.000,00, ou R$ 5.000,00 a menos) · R$ 30.000,00 no dia 5 e R$ 30.000,00 no dia 20 → R$ 0,00 no primeiro e R$ 6.000,00 no segundo · exatamente R$ 50.000,00 no mês → R$ 0,00
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: o sistema paga desde janeiro de 2026 e não pergunta de que ano é o lucro nem quando a distribuição foi aprovada
- **A regra diz:** Não sofre a retenção de 10% o lucro apurado até o ano-calendário 2025, com distribuição aprovada até 31/12/2025, exigível pela lei civil ou empresarial e pago nos termos do ato de aprovação. As três condições valem juntas.
- **Leitura A — LUCRO-ATE-2025-SEM-RETENCAO:** a aprovação tem de ser até 31/12/2025, a data da lei. A lei não dá ano final de pagamento para a retenção; a base adota 2028 como limite prudente.
- **Leitura B — RFB-PR-ALTAS-RENDAS-2025:** o manual da Receita (perguntas 7, 8 e 19) exige que o pagamento ocorra até 2028, limite que a lei não traz para a retenção.
- **Leitura C — STF-ADI-7912-MC:** a liminar nas ADIs 7912 e 7914 prorrogou o prazo de aprovação para 31/01/2026. A decisão ainda não é definitiva: falta o julgamento final, e ela pode cair ou ser mantida.
- **Sugestão (EARS):** **When** a empresa paga dividendos de lucro apurado até 2025, the system **shall** exigir o ano do resultado, a data da aprovação e o cronograma aprovado, e deixar de reter os 10% só quando as três condições forem cumpridas, com a data-limite de aprovação e o ano final de pagamento da leitura que o contador escolher; aprovação em janeiro de 2026 ou pagamento depois de 2028 gera aviso ao contador.
- **Teste com números:** lucro de 2024, aprovado em 10/12/2025, R$ 60.000,00 pagos em março de 2026 conforme o ato, único pagamento do mês → R$ 0,00 retido nas três leituras · o mesmo valor, de lucro de 2025 aprovado em 20/01/2026 → R$ 6.000,00 pela data da lei (leitura A) ou R$ 0,00 pela liminar (leitura C), com aviso · o mesmo valor, de lucro de 2026 → R$ 6.000,00
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [LUCRO-EXCEDENTE](../kb/irpf-legislacao/rules/LUCRO-EXCEDENTE.md) · [TAB-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/TAB-MENSAL-2025-MAI.md) · [DED-SIMPLIF-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/DED-SIMPLIF-MENSAL-2025-MAI.md) · [TAB-REDUTOR-MENSAL-2026](../kb/irpf-legislacao/rules/TAB-REDUTOR-MENSAL-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: todo valor pago é tratado como dividendo, sem conferir se há lucro que o cubra
- **A regra diz:** O valor pago ao sócio que ultrapassa o lucro contábil, os lucros acumulados e as reservas de lucros é rendimento tributável, retido pela tabela mensal. O sistema precisa saber quanto lucro existe, e não só quanto foi pago.
- **Sugestão (EARS):** **If** o valor a pagar ao sócio passa do lucro disponível informado pela contabilidade, **then** the system **shall** separar a parte sem lucro que a cubra, tratá-la como rendimento tributável com retenção pela tabela mensal e avisar o contador antes de confirmar o pagamento.
- **Teste com números:** R$ 40.000,00 a pagar em março de 2026, com R$ 30.000,00 de lucro disponível para o sócio, sem outro rendimento da mesma empresa no mês e com o desconto simplificado → R$ 30.000,00 como dividendo, sem os 10%; R$ 10.000,00 pela tabela: (10.000,00 − 607,20) × 27,5% − 908,73 = R$ 1.674,29, sem redutor, porque passa de R$ 7.350,00 → líquido de R$ 38.325,71
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [LUCRO-PRAZO-2026](../kb/irpf-legislacao/rules/LUCRO-PRAZO-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema nos ATs, embora o problema descrito seja o recolhimento que "saiu com valor diferente do que a contabilidade esperava"
- **A regra diz:** A retenção sobre o sócio residente vence no último dia útil do segundo decêndio do mês seguinte ao do fato gerador. O código é 1841, IRRF - Lucros ou Dividendos.
- **Sugestão (EARS):** **When** o sistema retém imposto sobre dividendos de sócio residente, the system **shall** informar o valor a recolher, o código 1841 e o vencimento, no último dia útil do segundo decêndio do mês seguinte ao do pagamento ou crédito.
- **Teste com números:** R$ 60.000,00 pagos em 15/01/2026 → recolher R$ 6.000,00, código 1841, até 20/02/2026 (sexta-feira) · R$ 60.000,00 pagos em 11/05/2026 → R$ 6.000,00 até 19/06/2026, porque 20/06/2026 é sábado
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | Recibo do sócio com valor bruto, retenção e líquido | Nenhuma regra do funil trata do conteúdo do recibo; a retenção que ele mostra vem do AT-001, corrigida no A1. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
