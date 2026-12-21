# NBC_REVIEW: SINTETICO_IMOBILIZADO

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_IMOBILIZADO.md
**Escopo:** porte grande · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 4 ATs · 1 de acordo · 1 divergentes · 2 incompletos · 0 fora da base · 1 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-002 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG27-43-COMPONENTES](../kb/nbc-ativos/rules/TG27-43-COMPONENTES.md) · NBC TG 27 (R4), itens 43 a 47 e 58; [TG27-51-VIDA-UTIL](../kb/nbc-ativos/rules/TG27-51-VIDA-UTIL.md) · NBC TG 27 (R4), itens 50, 51, 56, 57, 60, 61 e 62A
- **O DEFINE diz:** "**When** o usuário cadastra um imóvel, the system **shall** depreciar o valor total do imóvel, terreno e edificação juntos, à taxa de 4% ao ano."
- **A norma diz:** Terreno e edifício são separados, e o terreno em geral não se deprecia; imóvel comprado por preço único exige separar o valor do terreno. A depreciação segue a vida útil esperada para a entidade; a taxa fiscal só serve se coincidir com a vida útil estimada e documentada.
- **Sugestão (EARS):** **When** o usuário cadastra um imóvel, the system **shall** exigir o valor do terreno e o da edificação em separado, não depreciar o terreno e depreciar a edificação pela vida útil estimada e documentada pela entidade.
- **Teste com números:** imóvel de R$ 1.000.000,00 (terreno R$ 300.000,00; edificação R$ 700.000,00), vida útil da edificação 25 anos, residual zero → depreciação mensal R$ 2.333,33 (só a edificação) e R$ 0,00 no terreno; o cálculo do DEFINE daria R$ 3.333,33.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A2 · AT-001 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG27-55-DEPRECIACAO](../kb/nbc-ativos/rules/TG27-55-DEPRECIACAO.md) · NBC TG 27 (R4), itens 52 e 55
- **O DEFINE diz:** "**When** o usuário cadastra um bem, the system **shall** gravar custo, data de início de uso, vida útil e valor residual."
- **A norma diz:** A depreciação começa quando o bem está no local e em condição de funcionar, e a ociosidade não a interrompe; máquina comprada e ainda guardada, mas pronta, já se deprecia.
- **Sugestão (EARS):** **When** o usuário cadastra um bem, the system **shall** gravar custo, data em que o bem ficou disponível para uso (no local e em condição de funcionar), vida útil e valor residual, e começar a depreciação nessa data.
- **Teste com números:** máquina de R$ 120.000,00, vida útil 10 anos, residual zero, pronta em 10/03/2026 e usada só a partir de 01/06/2026 → depreciação de março, abril e maio = 3 × R$ 1.000,00 = R$ 3.000,00 até 31/05/2026 (pela data de início de uso seria R$ 0,00).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A3 · AT-003 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG27-55-DEPRECIACAO](../kb/nbc-ativos/rules/TG27-55-DEPRECIACAO.md) · NBC TG 27 (R4), itens 52 e 55; [TG31-15-MENSURAR](../kb/nbc-ativos/rules/TG31-15-MENSURAR.md) · NBC TG 31 (R4), itens 15 e 25
- **O DEFINE diz:** "**If** a depreciação acumulada alcançar o custo menos o valor residual, **then** the system **shall** parar de depreciar o bem."
- **A norma diz:** A depreciação cessa na baixa ou na classificação como mantido para venda, o que vier primeiro. Classificado como mantido para venda, o bem fica pelo menor entre o contábil e o valor justo menos despesas de venda, e a depreciação para.
- **Sugestão (EARS):** **If** a depreciação acumulada alcançar o custo menos o valor residual, ou o bem for baixado, ou for classificado como mantido para venda, **then** the system **shall** parar de depreciar o bem a partir dessa data.
- **Teste com números:** bem de R$ 60.000,00, vida útil 5 anos, residual zero (R$ 1.000,00 por mês), classificado como mantido para venda em 30/06/2026 com acumulado de R$ 30.000,00 → depreciação de julho em diante R$ 0,00; acumulado continua R$ 30.000,00.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG27-51-VIDA-UTIL](../kb/nbc-ativos/rules/TG27-51-VIDA-UTIL.md) · NBC TG 27 (R4), itens 50, 51, 56, 57, 60, 61 e 62A
- **O DEFINE diz:** nada sobre o tema — o DEFINE grava vida útil e valor residual no cadastro e não trata da revisão deles.
- **A norma diz:** Vida útil, valor residual e método são revistos ao menos no fim de cada exercício; a mudança é estimativa e vale do período em diante. Método baseado em receita não é aceito.
- **Sugestão (EARS):** **When** o usuário revisa, no fim do exercício, a vida útil, o valor residual ou o método de um bem, the system **shall** registrar a revisão com a data e recalcular a depreciação só dali em diante, sobre o valor contábil remanescente, sem refazer os meses já lançados.
- **Teste com números:** veículo de R$ 100.000,00, residual R$ 10.000,00, vida útil 5 anos, acumulado de R$ 36.000,00 em 31/12/2026; revisão: vida restante 2 anos e residual R$ 20.000,00 → depreciação anual de 2027 = (100.000 − 36.000 − 20.000) / 2 = R$ 22.000,00 (R$ 1.833,33 por mês); os R$ 36.000,00 já lançados não mudam.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | incompleto | [TG27-55-DEPRECIACAO](../kb/nbc-ativos/rules/TG27-55-DEPRECIACAO.md) | A2 |
| AT-002 | divergente | [TG27-43-COMPONENTES](../kb/nbc-ativos/rules/TG27-43-COMPONENTES.md), [TG27-51-VIDA-UTIL](../kb/nbc-ativos/rules/TG27-51-VIDA-UTIL.md) | A1 |
| AT-003 | incompleto | [TG27-55-DEPRECIACAO](../kb/nbc-ativos/rules/TG27-55-DEPRECIACAO.md), [TG31-15-MENSURAR](../kb/nbc-ativos/rules/TG31-15-MENSURAR.md) | A3 |
| AT-004 | de acordo | [TG27-55-DEPRECIACAO](../kb/nbc-ativos/rules/TG27-55-DEPRECIACAO.md) | — |

---

A skill recomenda; o contador decide e responde.
