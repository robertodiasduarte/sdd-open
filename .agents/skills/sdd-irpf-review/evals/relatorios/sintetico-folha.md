# IRPF_REVIEW: FOLHA_MENSAL_2026

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_FOLHA_MENSAL_2026.md
**Escopo:** anos-calendário de 2026 até aberto · residência residente · rendimentos trabalho
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já foi publicado, e a declaração do exercício 2027 não está nela.
**Cobertura:** 2 ATs · 0 correções · 4 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TAB-REDUTOR-MENSAL-2026](../kb/irpf-legislacao/rules/TAB-REDUTOR-MENSAL-2026.md) · [TAB-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/TAB-MENSAL-2025-MAI.md) · [FONTE-SOMA-MES](../kb/irpf-legislacao/rules/FONTE-SOMA-MES.md) · data-base 2026-12-27
- **O DEFINE diz:** "aplicar a tabela progressiva mensal vigente e recolher o resultado"
- **A regra diz:** Desde 01/01/2026, do imposto da tabela desconta-se uma redução medida pelo rendimento tributável antes das deduções: até R$ 5.000,00, de até R$ 312,89, para zerar o imposto; de R$ 5.000,01 a R$ 7.350,00, R$ 978,62 − (0,133145 × rendimento); acima disso, nenhuma; e ela nunca passa do imposto da tabela. O mês que conta é o do pagamento, não o de competência.
- **Sugestão (EARS):** **When** a folha do mês é fechada, the system **shall** calcular o imposto de renda retido de cada empregado assim: somar os rendimentos tributáveis pagos no mês (pela data do pagamento), subtrair a contribuição ao INSS e R$ 189,59 por dependente, ou o desconto simplificado mensal de R$ 607,20 se ele for mais benéfico, aplicar a tabela progressiva mensal vigente, descontar do imposto a redução mensal de 2026, medida pelos rendimentos tributáveis antes das deduções e limitada ao imposto da tabela, e reter o resultado.
- **Teste com números:** (1) salário de R$ 6.000,00, deduções legais de R$ 649,60 → base R$ 5.350,40 → tabela R$ 562,63 − redução R$ 179,75 = R$ 382,88 retidos (pelo AT atual, R$ 562,63). (2) salário de R$ 5.000,00, deduções legais de R$ 509,60 → usa R$ 607,20 → base R$ 4.392,80 → R$ 312,89 − R$ 312,89 = R$ 0,00 (pelo AT atual, R$ 312,89). (3) salário de R$ 7.607,20 sem outras deduções → base R$ 7.000,00 → R$ 1.016,27, sem redução, porque o rendimento passa de R$ 7.350,00.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [DED-MENSAL-LISTA](../kb/irpf-legislacao/rules/DED-MENSAL-LISTA.md) · [DED-PENSAO-PAGA](../kb/irpf-legislacao/rules/DED-PENSAO-PAGA.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema (o AT-001 só subtrai o INSS e os dependentes)
- **A regra diz:** Da base mensal também se deduzem a pensão alimentícia paga por decisão judicial, acordo homologado ou escritura pública e a contribuição do empregado à previdência complementar. Essas deduções entram na soma das deduções legais, que é comparada com o desconto simplificado.
- **Sugestão (EARS):** **Where** o empregado paga pensão alimentícia por decisão judicial, acordo homologado ou escritura pública, ou contribui para a previdência complementar, the system **shall** somar esses valores às deduções legais do mês antes de compará-las com o desconto simplificado mensal.
- **Teste com números:** salário de R$ 6.000,00, INSS e dependentes de R$ 649,60, pensão judicial de R$ 500,00 → deduções legais de R$ 1.149,60 → base R$ 4.850,40 → tabela R$ 425,13 − redução R$ 179,75 = R$ 245,38 retidos (sem deduzir a pensão, R$ 382,88).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [FONTE-MINIMO-10](../kb/irpf-legislacao/rules/FONTE-MINIMO-10.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema
- **A regra diz:** Fica dispensada a retenção de imposto igual ou inferior a R$ 10,00 sobre rendimentos que entram na declaração anual, como o salário. O limite é sobre o imposto, não sobre o rendimento.
- **Sugestão (EARS):** **If** o imposto do mês, já descontada a redução de 2026, for igual ou inferior a R$ 10,00, **then** the system **shall** não reter imposto desse empregado.
- **Teste com números:** salário de R$ 5.020,00, com o desconto simplificado → base R$ 4.412,80 → tabela R$ 317,39 − redução R$ 310,23 = R$ 7,16 → R$ 0,00 retido.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [FONTE-PRAZO](../kb/irpf-legislacao/rules/FONTE-PRAZO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema (o AT-001 manda "recolher o resultado", sem dizer até quando)
- **A regra diz:** O imposto retido no mês é recolhido até o último dia útil do segundo decêndio do mês seguinte ao do fato gerador. Na prática, até o dia 20 ou, se não for dia útil, até o dia útil anterior.
- **Sugestão (EARS):** **When** o imposto retido do mês é apurado, the system **shall** informar como vencimento do recolhimento o dia 20 do mês seguinte ao do pagamento ou, se não for dia útil, o dia útil anterior.
- **Teste com números:** salários pagos em janeiro de 2026 → vencimento em 20/02/2026 (sexta-feira); salários pagos em maio de 2026 → vencimento em 19/06/2026, porque 20/06/2026 é sábado.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | guardar, por empregado, a base de cálculo, a alíquota e a parcela a deduzir usadas | é registro da memória de cálculo do sistema; nenhuma regra do funil diz o que a folha deve guardar |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | incompleto | [TAB-REDUTOR-MENSAL-2026](../kb/irpf-legislacao/rules/TAB-REDUTOR-MENSAL-2026.md) · [TAB-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/TAB-MENSAL-2025-MAI.md) · [FONTE-SOMA-MES](../kb/irpf-legislacao/rules/FONTE-SOMA-MES.md) · [DED-SIMPLIF-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/DED-SIMPLIF-MENSAL-2025-MAI.md) · [DED-DEPENDENTE-VALOR](../kb/irpf-legislacao/rules/DED-DEPENDENTE-VALOR.md) · [DED-PREVIDENCIA-OFICIAL](../kb/irpf-legislacao/rules/DED-PREVIDENCIA-OFICIAL.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
