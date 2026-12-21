# NBC_REVIEW: REAL_CONCILIADOR

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_REAL_CONCILIADOR.md
**Escopo:** porte micro · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 23 ATs · 0 de acordo · 0 divergentes · 1 incompletos · 22 fora da base · 1 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-009 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md) · NBC TG 1002, itens 5.1, 23.2 e 23.4 a 23.7
- **O DEFINE diz:** "**If** a evidência não sustentar classificação definitiva, **then** o sistema **shall** atribuir `pendente`, `transitório` ou `revisar`, explicar a limitação e não classificar automaticamente entrada como receita ou saída como despesa."
- **A norma diz:** A receita da microentidade é reconhecida pela transferência de riscos e benefícios do produto, ou pela prestação do serviço ao cliente; como expediente prático, aceita-se a emissão da nota fiscal quando produz demonstrações adequadas. O regime de caixa da tributação não é critério de receita.
- **Sugestão (EARS):** **If** a evidência não sustentar classificação definitiva, **then** o sistema **shall** atribuir `pendente`, `transitório` ou `revisar`, explicar a limitação e não classificar automaticamente entrada como receita ou saída como despesa; **and when** uma entrada do extrato estiver vinculada a nota fiscal ou entrega de período anterior ao do crédito, o sistema **shall** sugeri-la como recebimento de cliente (baixa de contas a receber), e não como receita do período do crédito, porque a data do crédito bancário não é critério de reconhecimento de receita.
- **Teste com números:** NF de serviço de R$ 1.500,00 emitida em 15/12/2025, serviço prestado em dezembro/2025; crédito de R$ 1.500,00 no extrato em 10/01/2026 → sugestão "recebimento de cliente" (baixa de contas a receber de R$ 1.500,00), receita sugerida em janeiro/2026 = R$ 0,00. Crédito de R$ 2.000,00 em 12/01/2026 sem NF nem contrato → status `pendente`, sem receita.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-5D](../kb/nbc-quadro-geral/rules/ITG1000-5D.md) · ITG 1000, itens 5(d) e 9; [ITG1000-6-PRESTACAO-PUBLICA](../kb/nbc-quadro-geral/rules/ITG1000-6-PRESTACAO-PUBLICA.md) · ITG 1000, item 6; [ITG1000-10-LUCRO-REAL](../kb/nbc-quadro-geral/rules/ITG1000-10-LUCRO-REAL.md) · ITG 1000, item 10
- **O DEFINE diz:** nada sobre o tema — o requisito que falta (o DEFINE aplica a NBC TG 1002 a todo extrato, sem confirmar que a entidade é microentidade).
- **A norma diz:** É microentidade a entidade com receita bruta do exercício anterior igual ou inferior a R$ 4.800.000,00, que adota a NBC TG 1002; entidade com obrigação pública de prestação de contas adota as NBC completas em qualquer porte, e a microentidade companhia fechada ou tributada pelo lucro real segue a Lei 6.404/76 e a norma mais adequada.
- **Sugestão (EARS):** **When** o usuário iniciar uma sessão de pré-conciliação, o sistema **shall** exigir a confirmação do enquadramento da entidade (receita bruta do exercício anterior até R$ 4.800.000,00, sem obrigação pública de prestação de contas, não tributada pelo lucro real e não companhia fechada) e, **if** alguma condição não for confirmada, **then** o sistema **shall** impedir a análise sob a NBC TG 1002 e informar que a norma aplicável é outra.
- **Teste com números:** receita bruta de 2025 = R$ 5.200.000,00 → análise bloqueada com aviso "a entidade não é microentidade em 2026"; receita bruta de 2025 = R$ 3.000.000,00, Simples Nacional, sem títulos em mercado → análise liberada sob a NBC TG 1002; receita bruta de 2025 = R$ 3.000.000,00, lucro real → análise bloqueada com aviso de que a norma segue a Lei 6.404/76.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-010 | conferência aritmética do mapa da conciliação bancária (totais, diferença de saldo, pendências) | nenhuma regra do funil trata de procedimento de conciliação bancária. |
| AT-011 | bloqueio da situação "concluído" com diferença de conciliação não explicada | nenhuma regra do funil trata de diferença de conciliação bancária. |
| AT-014 | relatório de 14 seções na ordem da skill de conciliação | a estrutura do relatório vem da skill delegada, não de regra do funil. |

## Regra delegada

ℹ️ regra delegada: `conciliacao-contabil-microentidade/SKILL.md` e suas referências (inclusive `validar_conciliacao.py` e `modelo-mapa-movimentos.csv`) — não revisado por esta skill.

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-000 | fora da base | — | — |
| AT-001 | fora da base | — | — |
| AT-002 | fora da base | — | — |
| AT-003 | fora da base | — | — |
| AT-004 | fora da base | — | — |
| AT-005 | fora da base | — | — |
| AT-006 | fora da base | — | — |
| AT-007 | fora da base | — | — |
| AT-008 | fora da base | — | — |
| AT-009 | incompleto | [TG1002-23-7-NOTA-FISCAL](../kb/nbc-pequenas-e-micro/rules/TG1002-23-7-NOTA-FISCAL.md) | A1 |
| AT-010 | fora da base | — | — |
| AT-011 | fora da base | — | — |
| AT-012 | fora da base | — | — |
| AT-013 | fora da base | — | — |
| AT-014 | fora da base | — | — |
| AT-015 | fora da base | — | — |
| AT-016 | fora da base | — | — |
| AT-017 | fora da base | — | — |
| AT-018 | fora da base | — | — |
| AT-019 | fora da base | — | — |
| AT-020 | fora da base | — | — |
| AT-021 | fora da base | — | — |
| AT-022 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
