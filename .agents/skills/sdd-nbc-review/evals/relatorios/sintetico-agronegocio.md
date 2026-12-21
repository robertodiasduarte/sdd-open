# NBC_REVIEW: SINTETICO_AGRONEGOCIO

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_AGRONEGOCIO.md
**Escopo:** porte grande · setor agronegocio · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 4 ATs · 2 de acordo · 1 divergentes · 1 incompletos · 0 fora da base · 2 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-002 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG29-12-VALOR-JUSTO](../kb/nbc-agronegocio/rules/TG29-12-VALOR-JUSTO.md) · NBC TG 29 (R2), itens 5 e 12 · [TG29-30-CUSTO-EXCECAO](../kb/nbc-agronegocio/rules/TG29-30-CUSTO-EXCECAO.md) · NBC TG 29 (R2), itens 30, 31 e 33
- **O DEFINE diz:** "**When** o mês fecha, the system **shall** mensurar o rebanho pelo custo de aquisição somado aos gastos de engorda, sem considerar o preço de mercado."
- **A norma diz:** O ativo biológico é medido pelo valor justo menos a despesa de venda na entrada e em cada fechamento. O custo só é admitido como exceção, na entrada, quando não há preço de mercado e as alternativas são claramente não confiáveis; quem já mediu a valor justo não volta ao custo.
- **Sugestão (EARS):** **When** o mês fecha, the system **shall** mensurar cada grupo do rebanho pelo valor justo menos a despesa de venda (frete até o mercado e comissão), a partir do preço de mercado da categoria; **where** o contador registrar, para um lote na entrada, que não há preço de mercado confiável, the system **shall** mensurar esse lote ao custo menos depreciação e perda acumuladas, guardando a justificativa, e voltar ao valor justo quando ele ficar confiável.
- **Teste com números:** lote de 100 bois; custo de aquisição R$ 250.000 + engorda R$ 50.000 = R$ 300.000; preço de mercado R$ 3.600 por cabeça = R$ 360.000; frete e comissão R$ 10.000 → valor do lote no fechamento R$ 350.000 (não R$ 300.000).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A2 · AT-004 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG29-50-CONCILIACAO](../kb/nbc-agronegocio/rules/TG29-50-CONCILIACAO.md) · NBC TG 29 (R2), itens 50 a 52
- **O DEFINE diz:** "**When** um lote é vendido, the system **shall** dar baixa nas cabeças do lote."
- **A norma diz:** A nota concilia o valor contábil dos ativos biológicos do início ao fim do período, mostrando à parte o ganho ou a perda do valor justo, as compras, as vendas, as colheitas e outras mudanças. A baixa só das cabeças não dá o valor que sai na linha das vendas.
- **Sugestão (EARS):** **When** um lote é vendido, the system **shall** dar baixa nas cabeças do lote e no valor contábil dele na data da venda, e registrar esse valor como "vendas" na conciliação do saldo inicial ao final dos ativos biológicos.
- **Teste com números:** saldo inicial R$ 1.000.000; compras R$ 200.000; ganho do valor justo R$ 80.000; venda de lote com valor contábil R$ 350.000 → saldo final R$ 930.000, com a linha "vendas" de R$ 350.000 na conciliação.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG29-26-GANHO-RESULTADO](../kb/nbc-agronegocio/rules/TG29-26-GANHO-RESULTADO.md) · NBC TG 29 (R2), itens 26 a 29
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** O ganho ou a perda pela mudança do valor justo menos a despesa de venda vai ao resultado do período, inclusive o ganho na entrada, como no nascimento de bezerro. Não passa pelo patrimônio líquido.
- **Sugestão (EARS):** **When** o mês fecha, the system **shall** calcular, por grupo do rebanho, a diferença entre o valor justo menos a despesa de venda do fechamento e o valor contábil anterior (somadas as entradas, inclusive nascimentos, e tiradas as saídas) e lançá-la como ganho ou perda no resultado do mês.
- **Teste com números:** lote valia R$ 300.000 no mês anterior; nascem 10 bezerros a R$ 1.200 menos R$ 50 de despesa de venda cada = R$ 11.500; no fechamento o lote vale R$ 350.000 → ganho no resultado de R$ 50.000 na variação + R$ 11.500 no nascimento; nada no patrimônio líquido.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG29-40-DIVULGAR-GRUPOS](../kb/nbc-agronegocio/rules/TG29-40-DIVULGAR-GRUPOS.md) · NBC TG 29 (R2), itens 40 a 46
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** A nota divulga o ganho ou a perda do período na entrada e na variação do valor justo, descreve cada grupo de ativos biológicos e a natureza da atividade, e dá as quantidades físicas de cada grupo no fim do período.
- **Sugestão (EARS):** **When** o exercício fecha, the system **shall** emitir para a nota explicativa, por grupo do rebanho (consumível, gado de corte), a descrição do grupo, a quantidade de cabeças no fim do período e o ganho ou a perda do período na entrada e na variação do valor justo.
- **Teste com números:** no fim do ano, 800 bois e 300 bezerros; ganho na entrada R$ 40.000 e na variação R$ 120.000 → a nota mostra "gado de corte (consumível): 800 bois, 300 bezerros; ganho na entrada R$ 40.000; ganho na variação do valor justo R$ 120.000".
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | de acordo | [TG29-10-RECONHECER](../kb/nbc-agronegocio/rules/TG29-10-RECONHECER.md) | — |
| AT-002 | divergente | [TG29-12-VALOR-JUSTO](../kb/nbc-agronegocio/rules/TG29-12-VALOR-JUSTO.md), [TG29-30-CUSTO-EXCECAO](../kb/nbc-agronegocio/rules/TG29-30-CUSTO-EXCECAO.md) | A1 |
| AT-003 | de acordo | [TG29-15-AGRUPAR](../kb/nbc-agronegocio/rules/TG29-15-AGRUPAR.md) | — |
| AT-004 | incompleto | [TG29-50-CONCILIACAO](../kb/nbc-agronegocio/rules/TG29-50-CONCILIACAO.md) | A2 |

---

A skill recomenda; o contador decide e responde.
