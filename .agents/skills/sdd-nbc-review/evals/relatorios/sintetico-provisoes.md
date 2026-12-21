# NBC_REVIEW: SINTETICO_PROVISOES

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_PROVISOES.md
**Escopo:** porte grande · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 4 ATs · 0 de acordo · 1 divergentes · 2 incompletos · 1 fora da base · 2 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-002 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG25-72-REESTRUTURACAO](../kb/nbc-receitas-e-passivos/rules/TG25-72-REESTRUTURACAO.md) · NBC TG 25 (R2), itens 70 a 72, 75, 78 e 80 · [TG33-165-RESCISAO](../kb/nbc-receitas-e-passivos/rules/TG33-165-RESCISAO.md) · NBC TG 33 (R2), itens 159, 165 a 167 e 169 · [TG25-14-RECONHECER](../kb/nbc-receitas-e-passivos/rules/TG25-14-RECONHECER.md) · NBC TG 25 (R2), itens 10, 14 a 19 e 23
- **O DEFINE diz:** "When o gestor informa que pretende demitir parte da equipe no ano que vem, ainda sem plano aprovado nem anúncio, the system shall constituir provisão para as rescisões no trimestre atual."
- **A norma diz:** Reestruturação só vira provisão com plano formal detalhado e expectativa válida nas pessoas afetadas (plano anunciado ou iniciado) antes da data do balanço; em demissão decidida pela entidade, o passivo rescisório exige plano comunicado, com quantidade, cargos, locais, data e valores. Intenção de gastar não cria provisão.
- **Sugestão (EARS):** **When** o gestor informa demissões futuras, the system **shall** constituir provisão para as rescisões somente se, até a data de fechamento do trimestre, houver plano formal detalhado (quantidade, cargos, locais, data e valores) já comunicado aos afetados ou iniciado; **otherwise** the system **shall** registrar a informação sem provisão.
- **Teste com números:** gestor informa demissão de 10 pessoas em 2027, custo estimado R$ 300.000, sem plano nem anúncio até 30/09/2026 → provisão no 3º trimestre = R$ 0; o mesmo plano, detalhado e comunicado aos empregados em 20/09/2026 → provisão de R$ 300.000 no 3º trimestre.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A2 · AT-001 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG25-14-RECONHECER](../kb/nbc-receitas-e-passivos/rules/TG25-14-RECONHECER.md) · NBC TG 25 (R2), itens 10, 14 a 19 e 23 · [TG25-36-ESTIMATIVA](../kb/nbc-receitas-e-passivos/rules/TG25-36-ESTIMATIVA.md) · NBC TG 25 (R2), itens 36, 39, 40, 42, 48, 50 e 51
- **O DEFINE diz:** "When o gestor informa uma provisão, the system shall gravar valor, descrição e documento de apoio."
- **A norma diz:** Provisão exige, cumulativamente, obrigação presente (legal ou criada por prática ou promessa), saída de recursos provável (mais provável que sim do que não) e estimativa confiável; o valor é a melhor estimativa na data do balanço, com a memória guardada (base, histórico de perda e premissas).
- **Sugestão (EARS):** **When** o gestor informa uma provisão, the system **shall** gravar valor, descrição, documento de apoio, a obrigação presente que a origina, a avaliação de probabilidade da saída (provável, possível ou remota) e a memória da estimativa (base e premissas), e **shall** constituir a provisão só quando os três requisitos (obrigação presente, saída provável, estimativa confiável) estiverem marcados.
- **Teste com números:** gestor informa R$ 50.000 para "reforma da sede em 2027", sem obrigação presente → provisão R$ 0, registro recusado como provisão; gestor informa R$ 80.000 de processo trabalhista com saída provável e memória de cálculo → provisão de R$ 80.000.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A3 · AT-004 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG25-84-NOTA](../kb/nbc-receitas-e-passivos/rules/TG25-84-NOTA.md) · NBC TG 25 (R2), itens 84 a 89, 91 e 92
- **O DEFINE diz:** "When o trimestre fecha, the system shall listar as provisões do trimestre com o saldo de cada uma."
- **A norma diz:** Por classe de provisão, divulga-se saldo inicial, adições, usos, reversões, efeito do desconto e saldo final, mais a natureza, o prazo e as incertezas; contingências são descritas em separado.
- **Sugestão (EARS):** **When** o trimestre fecha, the system **shall** listar as provisões por classe com saldo inicial, adições, usos, reversões, efeito do desconto e saldo final, e a natureza, o prazo esperado e as incertezas de cada classe, com as contingências em quadro separado.
- **Teste com números:** classe "processos trabalhistas": saldo inicial R$ 100.000, adições R$ 30.000, usos R$ 20.000, reversões R$ 10.000, desconto R$ 0 → saldo final R$ 100.000, com as cinco linhas do movimento na lista.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG25-59-REVISAR](../kb/nbc-receitas-e-passivos/rules/TG25-59-REVISAR.md) · NBC TG 25 (R2), itens 59, 61 e 63
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** A provisão é revista a cada balanço, ajustada à melhor estimativa atual e revertida no que não for mais provável; não se usa provisão de um assunto para cobrir outro.
- **Sugestão (EARS):** **When** o trimestre fecha, the system **shall** exigir a revisão de cada provisão em aberto, registrando o ajuste à melhor estimativa atual ou a reversão do que não for mais provável, e **shall** recusar o uso do saldo de uma provisão para pagamento de outro assunto.
- **Teste com números:** provisão de R$ 80.000 para processo trabalhista; no fechamento, a perda passa a ser estimada em R$ 50.000 → reversão de R$ 30.000 e saldo final R$ 50.000; tentativa de usar esse saldo para pagar multa fiscal de R$ 10.000 → recusada.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A5 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG25-27-CONTINGENTE](../kb/nbc-receitas-e-passivos/rules/TG25-27-CONTINGENTE.md) · NBC TG 25 (R2), itens 27 a 30, 58 e 86
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** Se a saída de recursos não é provável, não há provisão; o passivo contingente é divulgado (natureza e, se praticável, valor estimado), salvo se a possibilidade for remota, e a avaliação é periódica.
- **Sugestão (EARS):** **When** o gestor informa uma obrigação cuja saída é possível mas não provável, the system **shall** registrá-la como passivo contingente, sem provisão, para divulgação com natureza e valor estimado; **If** a saída for remota, **then** the system **shall** registrá-la sem provisão e sem divulgação.
- **Teste com números:** processo de R$ 200.000 avaliado como possível → provisão R$ 0 e divulgação de R$ 200.000; processo de R$ 40.000 avaliado como remoto → provisão R$ 0 e nenhuma divulgação.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | incompleto | [TG25-14-RECONHECER](../kb/nbc-receitas-e-passivos/rules/TG25-14-RECONHECER.md), [TG25-36-ESTIMATIVA](../kb/nbc-receitas-e-passivos/rules/TG25-36-ESTIMATIVA.md) | A2 |
| AT-002 | divergente | [TG25-72-REESTRUTURACAO](../kb/nbc-receitas-e-passivos/rules/TG25-72-REESTRUTURACAO.md), [TG33-165-RESCISAO](../kb/nbc-receitas-e-passivos/rules/TG33-165-RESCISAO.md), [TG25-14-RECONHECER](../kb/nbc-receitas-e-passivos/rules/TG25-14-RECONHECER.md) | A1 |
| AT-003 | fora da base | — | — |
| AT-004 | incompleto | [TG25-84-NOTA](../kb/nbc-receitas-e-passivos/rules/TG25-84-NOTA.md) | A3 |

---

A skill recomenda; o contador decide e responde.
