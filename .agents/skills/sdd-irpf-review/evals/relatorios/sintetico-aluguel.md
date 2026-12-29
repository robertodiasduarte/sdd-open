# IRPF_REVIEW: RETENCAO_ALUGUEL_2025

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_RETENCAO_ALUGUEL_2025.md
**Escopo:** anos-calendário de 2025 até 2025 · residência residente · rendimentos aluguel
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Cobertura:** 2 ATs · 1 correções · 1 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ALUG-PJ](../kb/irpf-legislacao/rules/ALUG-PJ.md) · [DED-SIMPLIF-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/DED-SIMPLIF-MENSAL-2025-MAI.md) · [TAB-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/TAB-MENSAL-2025-MAI.md) · data-base 2026-12-27
- **O DEFINE diz:** "aplicando a tabela progressiva mensal sobre o valor do aluguel: em outubro de 2025, com aluguel de R$ 6.000,00 e sem nenhuma despesa a abater, 27,5% de R$ 6.000,00 menos R$ 908,73, ou R$ 741,27"
- **A regra diz:** No aluguel pago por empresa a pessoa física residente aplica-se o desconto simplificado mensal, de R$ 607,20 desde maio de 2025, no lugar das deduções legais, quando for mais benéfico, sem comprovar despesa. A tabela (27,5% menos R$ 908,73 acima de R$ 4.664,68) incide depois dele, e não sobre o aluguel cheio.
- **Sugestão (EARS):** **When** a empresa paga o aluguel do mês ao locador pessoa física residente, de maio a dezembro de 2025, the system **shall** subtrair do aluguel o que for mais benéfico ao locador, as deduções legais do mês ou o desconto simplificado de R$ 607,20, e aplicar a tabela progressiva mensal vigente desde maio de 2025 sobre o resultado: em outubro de 2025, com aluguel de R$ 6.000,00 e sem deduções legais nem despesa a abater, a retenção é de R$ 574,29.
- **Teste com números:** aluguel de R$ 6.000,00 em outubro de 2025, sem deduções legais → base R$ 6.000,00 − R$ 607,20 = R$ 5.392,80 → 27,5% = R$ 1.483,02 − R$ 908,73 = **R$ 574,29**. Os R$ 741,27 do DEFINE retêm R$ 166,98 a mais no mês.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ALUG-EXCLUSOES](../kb/irpf-legislacao/rules/ALUG-EXCLUSOES.md) · [ALUG-IPTU](../kb/irpf-legislacao/rules/ALUG-IPTU.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: o exemplo do AT-001 supõe "sem nenhuma despesa a abater", mas nenhum AT diz quais despesas saem da base quando existem.
- **A regra diz:** Impostos e taxas sobre o imóvel, condomínio, despesas de cobrança e o aluguel pago pelo imóvel sublocado não entram na base, só quando o ônus foi do locador, e somam-se ao desconto simplificado. O IPTU que passar do aluguel do mês é usado nos meses seguintes, no mesmo imóvel e no mesmo ano-calendário.
- **Sugestão (EARS):** **Where** o locador pagou impostos ou taxas sobre o imóvel, condomínio, despesa de cobrança ou o aluguel do imóvel sublocado, the system **shall** excluir esses valores do aluguel antes do desconto simplificado e da tabela, e levar o IPTU que passar do aluguel do mês aos meses seguintes do mesmo imóvel, só até dezembro do mesmo ano, inclusive o saldo do IPTU pago em 2025 antes de maio.
- **Teste com números:** aluguel de R$ 6.000,00 em outubro de 2025, com condomínio de R$ 500,00 e parcela de IPTU de R$ 200,00 pagos pelo locador no mês, sem deduções legais → R$ 6.000,00 − R$ 700,00 = R$ 5.300,00 − R$ 607,20 = R$ 4.692,80 → 27,5% = R$ 1.290,52 − R$ 908,73 = **R$ 381,79**. Se quem pagou os R$ 700,00 foi a empresa locatária, nada se exclui e a retenção é de R$ 574,29.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | recibo do locador com o valor bruto, a retenção e o valor líquido | O AT só define o conteúdo do recibo; nenhuma regra do funil trata do recibo de aluguel, e o valor da retenção é o do AT-001. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [ALUG-PJ](../kb/irpf-legislacao/rules/ALUG-PJ.md) · [DED-SIMPLIF-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/DED-SIMPLIF-MENSAL-2025-MAI.md) · [TAB-MENSAL-2025-MAI](../kb/irpf-legislacao/rules/TAB-MENSAL-2025-MAI.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
