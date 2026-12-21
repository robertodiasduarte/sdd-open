# NBC_REVIEW: REAL_EXTENSAO_NFSE

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_REAL_EXTENSAO_NFSE.md
**Escopo:** porte pequena, micro · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 21 ATs · 0 de acordo · 1 divergentes · 0 incompletos · 20 fora da base · 0 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-015 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md) · NBC TG 1002, itens 5.1, 23.2 e 23.4 a 23.7 · [TG1001-23-2-RECEITA](../kb/nbc-pequenas-e-micro/rules/TG1001-23-2-RECEITA.md) · NBC TG 1001, itens 23.2, 23.3, 23.4 e 23.11(c)
- **O DEFINE diz:** "**When** a equipe abre o mês, the system **shall** mostrar os totais de receitas, compras, despesas e impostos pagos, por cliente e de todos" — totais tirados dos lançamentos do extrato OFX (AT-012 e AT-013).
- **A norma diz:** receita de serviço se reconhece na transferência ao cliente; a microentidade pode usar, como expediente prático, a emissão da nota fiscal, e o regime de caixa da tributação não é critério de receita. Na pequena empresa não há o expediente da nota, e valor cobrado em nome de terceiros não é receita.
- **Sugestão (EARS):** **When** a equipe abre o mês, the system **shall** mostrar como "receitas" o total das notas de serviço emitidas no mês (cliente microentidade) ou dos serviços prestados no mês (cliente pequena empresa), e mostrar à parte, como "recebimentos", os créditos do extrato, sem chamar de receita todo crédito do extrato; compras, despesas e impostos pagos continuam rotulados como valores pagos no mês.
- **Teste com números:** cliente microentidade, dezembro/2026: NFS-e emitida em 10/12 de R$ 5.000 (recebida só em janeiro); extrato de dezembro com crédito de R$ 2.000 (nota de novembro) e R$ 3.000 (empréstimo bancário) → receitas de dezembro = R$ 5.000; recebimentos de dezembro = R$ 5.000, mostrados à parte e não somados como receita.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-012 | um lançamento por movimento do extrato OFX | nenhuma regra do funil trata da escrituração do extrato bancário em lançamentos |
| AT-013 | classificação do lançamento pelo plano de contas do escritório | nenhuma regra do funil trata de plano de contas nem de regras de classificação |
| AT-014 | arquivo de lançamentos com conta a débito e conta a crédito | nenhuma regra do funil trata do layout ou da partida dobrada do arquivo de lançamentos |
| AT-016 | simulação de CBS e IBS sobre as notas de serviço | as regras do funil tratam de como contabilizar CBS e IBS, não da alíquota nem do cálculo do tributo |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | fora da base | — | — |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |
| AT-004 | fora da base | — | — |
| AT-005 | fora da base | — | — |
| AT-006 | fora da base | — | — |
| AT-007 | fora da base | — | — |
| AT-008 | fora da base | — | — |
| AT-009 | fora da base | — | — |
| AT-010 | fora da base | — | — |
| AT-011 | fora da base | — | — |
| AT-012 | fora da base | — | — |
| AT-013 | fora da base | — | — |
| AT-014 | fora da base | — | — |
| AT-015 | divergente | [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md), [TG1001-23-2-RECEITA](../kb/nbc-pequenas-e-micro/rules/TG1001-23-2-RECEITA.md) | A1 |
| AT-016 | fora da base | — | — |
| AT-017 | fora da base | — | — |
| AT-018 | fora da base | — | — |
| AT-019 | fora da base | — | — |
| AT-020 | fora da base | — | — |
| AT-021 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
