# IRPF_REVIEW: PAGA_LUCROS_2025

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_PAGA_LUCROS_2025.md
**Escopo:** anos-calendário de 2026 até 2026 · residência residente · rendimentos lucros-dividendos
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Cobertura:** 2 ATs · 1 correções · 2 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 0 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — fontes em conflito

- **Regras:** [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) · [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) · [LUCRO-PRAZO-2026](../kb/irpf-legislacao/rules/LUCRO-PRAZO-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** "cuja distribuição foi aprovada em 20/01/2026, the system **shall** pagar o valor integral ao sócio, sem reter os 10%, mesmo que o total do mês passe de R$ 50.000,00"
- **A regra diz:** só fica sem a retenção o lucro apurado até 2025, com distribuição aprovada até 31/12/2025 e pago nos termos do ato de aprovação. A aprovação de 20/01/2026 passou dessa data: a base mantém a data da lei e manda o sistema avisar, para o contador decidir.
- **Leitura A — LUCRO-ATE-2025-SEM-RETENCAO:** vale a data da lei, 31/12/2025. Aprovado em 20/01/2026, o lucro sofre a retenção de 10% sobre o total quando a mesma empresa paga ao mesmo sócio mais de R$ 50.000,00 no mês.
- **Leitura B — RFB-PR-ALTAS-RENDAS-2025:** o manual da Receita (perguntas 7, 8 e 19) exige também que o pagamento ocorra até 2028, limite que a lei não traz para a retenção. O pagamento em 2026 cabe nesse prazo; o que a base registra do manual não resolve a aprovação feita em janeiro de 2026.
- **Leitura C — STF-ADI-7912-MC:** a liminar de 26/12/2025, nas ADIs 7912 e 7914, prorrogou o prazo de aprovação para 31/01/2026. Por ela, a aprovação de 20/01/2026 está no prazo e não há retenção. A decisão ainda não é definitiva: depende do Plenário do STF e pode cair ou ser mantida.
- **Sugestão (EARS):** **When** a empresa agenda em 2026 o pagamento de lucros apurados em 2025 cuja distribuição foi aprovada de 01/01/2026 a 31/01/2026, the system **shall** avisar que a dispensa da retenção depende de liminar do STF ainda sem julgamento final e só liberar o pagamento com a leitura escolhida pelo contador (quem, quando e motivo): pela data da lei, reter 10% do total do mês quando a mesma empresa pagar ao mesmo sócio mais de R$ 50.000,00 e recolher pelo código 1841 até o último dia útil do 2º decêndio do mês seguinte; pela liminar, pagar o valor integral.
- **Teste com números:** aprovação em 20/01/2026; a mesma empresa paga ao mesmo sócio R$ 30.000,00 em 05/03/2026 e R$ 30.000,00 em 20/03/2026 (total de R$ 60.000,00). Sem leitura escolhida → aviso, e nenhum pagamento liberado. Pela data da lei → R$ 60.000,00 × 10% = R$ 6.000,00 retidos no 2º pagamento, sócio recebe R$ 24.000,00 nele e R$ 54.000,00 no mês, recolhimento até 20/04/2026. Pela liminar → retenção zero, sócio recebe R$ 60.000,00. Total do mês de exatamente R$ 50.000,00 → retenção zero nas duas.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · AT-002 · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) · data-base 2026-12-27
- **O DEFINE diz:** "guardar a ata da aprovação e o cronograma dos pagamentos"
- **A regra diz:** o sistema guarda, para cada saldo, o ano do resultado, a data da aprovação e o cronograma aprovado; e a dispensa só vale para o pagamento feito nos termos do ato de aprovação. Falta guardar o ano do resultado e a data da aprovação como dados, e conferir cada pagamento com o cronograma aprovado.
- **Leitura A — LUCRO-ATE-2025-SEM-RETENCAO:** a data da aprovação guardada é comparada com 31/12/2025, a data da lei.
- **Leitura B — RFB-PR-ALTAS-RENDAS-2025:** o manual da Receita (perguntas 7, 8 e 19) acrescenta o limite de pagamento até 2028; o cronograma guardado também é comparado com esse ano.
- **Leitura C — STF-ADI-7912-MC:** a data da aprovação guardada é comparada com 31/01/2026, pela liminar, que ainda não é definitiva.
- **Sugestão (EARS):** **When** um pagamento é agendado, the system **shall** guardar, para cada saldo de lucros, o ano do resultado, a data da aprovação, a ata e o cronograma aprovado, e avisar o contador, antes de pagar, quando a data ou o valor do pagamento sair do cronograma aprovado.
- **Teste com números:** saldo do resultado de 2025, ata de 20/01/2026, cronograma com R$ 60.000,00 em 10/03/2026 e R$ 60.000,00 em 10/06/2026. Agendar R$ 60.000,00 em 10/03/2026 → aceito, com ano 2025, data 20/01/2026, ata e cronograma guardados. Agendar R$ 120.000,00 em 10/03/2026 → aviso de R$ 60.000,00 fora do cronograma. Agendar sem o ano do resultado ou sem a data da aprovação → recusado.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [LUCRO-REINF](../kb/irpf-legislacao/rules/LUCRO-REINF.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema
- **A regra diz:** a empresa obrigada informa os lucros distribuídos na EFD-Reinf: até o dia 15 do mês seguinte e, para os lucros isentos de retenção, até o dia 15 do segundo mês após o trimestre. A base sugere informar também o pagamento sem retenção, como o manual da Receita recomenda.
- **Sugestão (EARS):** **When** a empresa paga lucros a um sócio, the system **shall** separar, por sócio e por mês, o total pago, a parte sujeita à retenção e o imposto retido, para a EFD-Reinf (evento R-4010), com o prazo de entrega de cada caso, mesmo quando não houve retenção.
- **Teste com números:** R$ 60.000,00 pagos a um sócio em 10/03/2026. Sem retenção → rendimento bruto de R$ 60.000,00, imposto retido zero, prazo 15/05/2026 (segundo mês após o 1º trimestre). Com retenção → rendimento bruto de R$ 60.000,00, tributável de R$ 60.000,00, imposto retido de R$ 6.000,00, prazo 15/04/2026.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) · [LUCRO-RETENCAO-2026](../kb/irpf-legislacao/rules/LUCRO-RETENCAO-2026.md) · [LUCRO-SOMA-MES-2026](../kb/irpf-legislacao/rules/LUCRO-SOMA-MES-2026.md) · [LUCRO-PRAZO-2026](../kb/irpf-legislacao/rules/LUCRO-PRAZO-2026.md) | A1 |
| AT-002 | incompleto | [LUCRO-ATE-2025-SEM-RETENCAO](../kb/irpf-legislacao/rules/LUCRO-ATE-2025-SEM-RETENCAO.md) | A2 |

---

A skill recomenda; o contador decide e responde.
