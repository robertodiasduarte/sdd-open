# IRPF_REVIEW: SIMULA_DECLARACAO

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SIMULA_DECLARACAO.md
**Escopo:** anos-calendário de 2025 até 2026 · residência residente · rendimentos trabalho
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Cobertura:** 2 ATs · 1 correções · 4 aprimoramentos · 0 recomendações · 1 de acordo sem achado · 0 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [DED-SIMPLIF-ANUAL-2025](../kb/irpf-legislacao/rules/DED-SIMPLIF-ANUAL-2025.md) · [DED-SIMPLIF-ANUAL-2026](../kb/irpf-legislacao/rules/DED-SIMPLIF-ANUAL-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** "calcular o desconto simplificado em 20% dos rendimentos tributáveis, limitado a R$ 16.754,34 em cada um dos dois anos."
- **A regra diz:** O teto de R$ 16.754,34 vale só para o ano-calendário 2025. A partir do ano-calendário 2026, o limite do desconto simplificado de 20% passa a R$ 17.640,00.
- **Sugestão (EARS):** **When** o usuário simula a declaração de um ano-calendário, the system **shall** calcular o desconto simplificado em 20% dos rendimentos tributáveis do ano, limitado a R$ 16.754,34 no ano-calendário 2025 e a R$ 17.640,00 no ano-calendário 2026.
- **Teste com números:** rendimentos tributáveis de R$ 100.000,00 (20% = R$ 20.000,00) → desconto de R$ 16.754,34 em 2025 e de R$ 17.640,00 em 2026; rendimentos de R$ 80.000,00 → R$ 16.000,00 nos dois anos, abaixo dos dois tetos.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TAB-ANUAL-2025](../kb/irpf-legislacao/rules/TAB-ANUAL-2025.md) · [TAB-ANUAL-2026](../kb/irpf-legislacao/rules/TAB-ANUAL-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema (compara os dois resultados, mas não diz com que tabela o imposto é calculado)
- **A regra diz:** Cada ano-calendário tem a sua tabela anual: em 2025, a isenção vai até R$ 28.467,20 e a última faixa é 27,5% menos R$ 10.853,78; em 2026, a isenção vai até R$ 29.145,60 e a última faixa é 27,5% menos R$ 10.904,66.
- **Sugestão (EARS):** **When** o sistema calcula o imposto de cada forma de tributação, the system **shall** aplicar à base de cálculo a tabela anual do ano-calendário simulado (a de 2025 para 2025, a de 2026 para 2026), sem usar a tabela de um ano no outro.
- **Teste com números:** rendimentos tributáveis de R$ 100.000,00, com desconto simplificado → 2025: base de R$ 83.245,66 × 27,5% − R$ 10.853,78 = R$ 12.038,78; 2026: base de R$ 82.360,00 × 27,5% − R$ 10.904,66 = R$ 11.744,34.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TAB-REDUTOR-ANUAL-2026](../kb/irpf-legislacao/rules/TAB-REDUTOR-ANUAL-2026.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema
- **A regra diz:** Desde o ano-calendário 2026, o imposto da tabela anual tem uma redução: de até R$ 2.694,15 com rendimentos tributáveis de até R$ 60.000,00, e de R$ 8.429,73 − (0,095575 × rendimentos) de R$ 60.000,01 a R$ 88.200,00. Acima disso não há redução, e ela nunca passa do imposto da tabela.
- **Sugestão (EARS):** **When** o ano-calendário simulado é 2026, the system **shall** subtrair do imposto da tabela anual, em cada forma de tributação, o redutor anual calculado sobre os rendimentos tributáveis antes das deduções, limitado ao próprio imposto; **when** o ano-calendário é 2025, the system **shall** não aplicar redutor.
- **Teste com números:** com desconto simplificado, em 2026: rendimentos de R$ 60.000,00 → base de R$ 48.000,00, imposto de R$ 2.694,15, redutor de R$ 2.694,15, imposto final zero; rendimentos de R$ 72.000,00 → base de R$ 57.600,00, imposto de R$ 4.935,34, redutor de R$ 1.548,33, imposto final de R$ 3.387,01. Em 2025, rendimentos de R$ 60.000,00 → R$ 2.745,03, sem redutor.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [DED-DEPENDENTE-VALOR](../kb/irpf-legislacao/rules/DED-DEPENDENTE-VALOR.md) · [DED-INSTRUCAO](../kb/irpf-legislacao/rules/DED-INSTRUCAO.md) · [DED-SAUDE](../kb/irpf-legislacao/rules/DED-SAUDE.md) · [DED-PREVIDENCIA-OFICIAL](../kb/irpf-legislacao/rules/DED-PREVIDENCIA-OFICIAL.md) · [DED-PREVIDENCIA-COMPLEMENTAR](../kb/irpf-legislacao/rules/DED-PREVIDENCIA-COMPLEMENTAR.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema (fala em "deduções legais", sem dizer quais são nem os limites)
- **A regra diz:** Na declaração, cada dependente deduz R$ 2.275,08; a instrução, até R$ 3.561,50 por pessoa; a previdência complementar, até 12% dos rendimentos computados na base, para quem também contribui para a previdência oficial. A despesa médica e a previdência oficial não têm limite próprio nos textos lidos pela base.
- **Sugestão (EARS):** **When** o sistema calcula o resultado com as deduções legais, the system **shall** somar R$ 2.275,08 por dependente, a instrução até R$ 3.561,50 por pessoa, as despesas médicas não reembolsadas, a previdência oficial e a previdência complementar até 12% dos rendimentos tributáveis, esta só quando há contribuição à previdência oficial.
- **Teste com números:** 2026, rendimentos tributáveis de R$ 100.000,00; 2 dependentes (R$ 4.550,16); instrução de uma pessoa, pagos R$ 5.000,00 (deduz R$ 3.561,50); despesa médica de R$ 8.000,00; previdência oficial de R$ 9.000,00; previdência complementar, pagos R$ 15.000,00 (deduz R$ 12.000,00) → deduções de R$ 37.111,66, base de R$ 62.888,34, imposto de R$ 6.389,63, menor que os R$ 11.744,34 do desconto simplificado.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A5 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TRAB-13](../kb/irpf-legislacao/rules/TRAB-13.md) · [DAA-BASE](../kb/irpf-legislacao/rules/DAA-BASE.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema (fala em "salários recebidos em 2025 e em 2026", sem separar o 13º)
- **A regra diz:** O 13º salário é tributado exclusivamente na fonte, em separado dos outros rendimentos. Rendimento de tributação exclusiva na fonte não entra na base da declaração anual.
- **Sugestão (EARS):** **When** o sistema soma os rendimentos tributáveis do ano, the system **shall** deixar de fora o 13º salário, tanto na base de cálculo quanto no cálculo dos 20% do desconto simplificado.
- **Teste com números:** 2026, 12 salários de R$ 6.000,00 e 13º de R$ 6.000,00 → rendimentos tributáveis de R$ 72.000,00 (e não R$ 78.000,00) e desconto simplificado de R$ 14.400,00 (e não R$ 15.600,00).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [DED-SIMPLIF-ANUAL-2025](../kb/irpf-legislacao/rules/DED-SIMPLIF-ANUAL-2025.md) · [DED-SIMPLIF-ANUAL-2026](../kb/irpf-legislacao/rules/DED-SIMPLIF-ANUAL-2026.md) | A1 |
| AT-002 | de acordo | [DAA-BASE](../kb/irpf-legislacao/rules/DAA-BASE.md) | — |

---

A skill recomenda; o contador decide e responde.
