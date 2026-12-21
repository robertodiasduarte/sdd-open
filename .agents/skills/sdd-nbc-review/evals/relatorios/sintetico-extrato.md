# NBC_REVIEW: SINTETICO_EXTRATO

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_EXTRATO.md
**Escopo:** porte micro · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 5 ATs · 0 de acordo · 1 divergentes · 0 incompletos · 4 fora da base · 0 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-003 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md) · NBC TG 1002, itens 5.1, 23.2 e 23.4 a 23.7
- **O DEFINE diz:** "**When** entra um PIX recebido de cliente, the system **shall** lançar a débito de Banco e a crédito de Receita de Serviços, na data do PIX."
- **A norma diz:** A receita de serviço é reconhecida quando o serviço é prestado ao cliente; como expediente prático, a microentidade pode usar a emissão da nota fiscal, se isso der demonstrações adequadas. O regime de caixa não é critério de receita: a entrada do dinheiro no banco não define a data nem a existência da receita.
- **Sugestão (EARS):** **When** entra um PIX recebido de cliente, the system **shall** lançar a débito de Banco e a crédito de Clientes (baixa do valor a receber da nota fiscal ou do serviço já prestado), na data do PIX, **and shall** não lançar Receita de Serviços pelo recebimento; a receita é lançada na data da prestação do serviço ou da emissão da nota fiscal, e o PIX sem nota fiscal ou serviço identificado fica para o contador classificar.
- **Teste com números:** nota fiscal de serviço de R$ 1.500,00 emitida em 20/02/2026 e PIX de R$ 1.500,00 recebido em 05/03/2026 → em 05/03/2026, D Banco 1.500,00 / C Clientes 1.500,00; nenhum crédito em Receita de Serviços em março; a receita de R$ 1.500,00 fica em fevereiro.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-004 | lançamento da tarifa bancária como despesa (D Despesas Bancárias / C Banco) | nenhuma regra do funil deste escopo trata de despesa bancária ou da classificação de despesa do extrato |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | fora da base | — | — |
| AT-002 | fora da base | — | — |
| AT-003 | divergente | [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md) | A1 |
| AT-004 | fora da base | — | — |
| AT-005 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
