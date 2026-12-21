# NBC_REVIEW: SINTETICO_DEMONSTRACOES

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_SINTETICO_DEMONSTRACOES.md
**Escopo:** porte pequena, micro · setor nenhum · ano 2026
**Data-base:** 2026-12-18 — as regras citadas são as de `sdd/kb/nbc-*` do projeto nesta data
**Bases:** 9 das 9 bases ainda não foram revisadas por você: nbc-agronegocio, nbc-ativos, nbc-demonstracoes-contabeis, nbc-entidades-sem-fins-lucrativos, nbc-grupos-e-investimentos, nbc-instrumentos-financeiros, nbc-pequenas-e-micro, nbc-quadro-geral, nbc-receitas-e-passivos.
**Cobertura:** 4 ATs · 1 de acordo · 1 divergentes · 1 incompletos · 1 fora da base · 4 requisitos que faltam
**Motivo:** —

> Esta revisão não é aconselhamento contábil; as bases são suas e podem conter erro.

## Achados

### A1 · AT-002 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-5C](../kb/nbc-quadro-geral/rules/ITG1000-5C.md) · ITG 1000, itens 5(c) e 8; [TG1002-P3](../kb/nbc-quadro-geral/rules/TG1002-P3.md) · NBC TG 1002, Introdução, P3
- **O DEFINE diz:** "**When** a receita bruta de um ano passar de R$ 4.800.000,00, the system **shall** classificar o cliente como pequena empresa e aplicar a NBC TG 1001 já às demonstrações desse mesmo ano."
- **A norma diz:** O porte se classifica pela receita bruta do exercício anterior, e pequena empresa é só quem fica acima de R$ 4,8 milhões e até R$ 78 milhões. A microentidade só passa obrigatoriamente à NBC TG 1001 depois de 2 anos consecutivos acima de R$ 4,8 milhões, e a partir do ano seguinte; um único ano acima não obriga a troca (a base usa a ITG 1000 no primeiro enquadramento e os 2 anos para a troca).
- **Sugestão (EARS):** **When** o cliente já enquadrado na NBC TG 1002 tiver receita bruta acima de R$ 4.800.000,00 em 2 exercícios consecutivos, the system **shall** classificá-lo como pequena empresa e aplicar a NBC TG 1001 a partir do exercício seguinte ao segundo; **When** o cliente estiver sendo enquadrado pela primeira vez, the system **shall** classificá-lo pela receita bruta do exercício anterior, como pequena empresa só se ela for maior que R$ 4.800.000,00 e no máximo R$ 78.000.000,00.
- **Teste com números:** cliente na NBC TG 1002 com receita bruta de R$ 3.900.000,00 em 2024 e R$ 5.200.000,00 em 2025 → demonstrações de 2025 e de 2026 seguem na NBC TG 1002; se 2026 também passar de R$ 4.800.000,00 (ex.: R$ 5.500.000,00) → NBC TG 1001 a partir de 2027. Primeiro enquadramento com receita de 2025 de R$ 90.000.000,00 → não é pequena empresa.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A2 · AT-003 · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-5D](../kb/nbc-quadro-geral/rules/ITG1000-5D.md) · ITG 1000, itens 5(d) e 9; [TG1002-P4-RETORNO](../kb/nbc-quadro-geral/rules/TG1002-P4-RETORNO.md) · NBC TG 1002, Introdução, P4 e P5
- **O DEFINE diz:** "**When** a receita bruta do ano for de até R$ 4.800.000,00, the system **shall** aplicar a NBC TG 1002."
- **A norma diz:** É microentidade quem teve receita bruta do exercício anterior de até R$ 4,8 milhões. Quem já adota norma de porte maior só pode voltar à NBC TG 1002 depois de 2 anos consecutivos abaixo de R$ 4,8 milhões, a partir do ano seguinte e por opção, não por obrigação; quem subiu por vontade própria só volta depois de 2 anos consecutivos na norma escolhida.
- **Sugestão (EARS):** **When** o cliente estiver sendo enquadrado pela primeira vez e a receita bruta do exercício anterior for de até R$ 4.800.000,00, the system **shall** aplicar a NBC TG 1002; **When** o cliente que adota norma de porte maior ficar com receita bruta de até R$ 4.800.000,00 em 2 exercícios consecutivos, the system **shall** oferecer a opção de voltar à NBC TG 1002 a partir do exercício seguinte e registrar a escolha, mantendo a norma atual até ela ser feita.
- **Teste com números:** cliente na NBC TG 1001 com receita bruta de R$ 4.500.000,00 em 2025 (2024: R$ 5.100.000,00) → segue na NBC TG 1001 em 2026, sem troca automática; com R$ 4.500.000,00 em 2025 e R$ 4.200.000,00 em 2026 → o sistema oferece a NBC TG 1002 a partir de 2027 e só a aplica se o usuário optar.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-6-PRESTACAO-PUBLICA](../kb/nbc-quadro-geral/rules/ITG1000-6-PRESTACAO-PUBLICA.md) · ITG 1000, item 6, com remissão ao item 1.3 da NBC TG 1000
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** Entidade com obrigação pública de prestação de contas (títulos negociados em mercado ou em emissão, ou ativos em condição fiduciária perante grupo amplo de terceiros como um dos principais negócios) adota as NBC completas, em qualquer porte. Esse teste vem antes do teste de receita.
- **Sugestão (EARS):** **When** o usuário informar que o cliente tem títulos negociados em mercado (ou em emissão) ou mantém ativos em condição fiduciária perante grupo amplo de terceiros como um dos principais negócios, the system **shall** indicar as NBC completas, sem aplicar a NBC TG 1001 nem a NBC TG 1002, qualquer que seja a receita bruta.
- **Teste com números:** cliente com receita bruta de R$ 2.000.000,00 no exercício anterior e debêntures negociadas em mercado → norma indicada: NBC completas (não NBC TG 1002).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-10-LUCRO-REAL](../kb/nbc-quadro-geral/rules/ITG1000-10-LUCRO-REAL.md) · ITG 1000, item 10
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** A pequena empresa e a microentidade qualificadas como companhia fechada ou tributadas pelo lucro real devem seguir a Lei nº 6.404/76 e aplicar a norma contábil mais adequada. A ITG não diz qual é essa norma: é julgamento do profissional, que documenta a escolha.
- **Sugestão (EARS):** **When** o cliente com receita bruta de até R$ 78.000.000,00 for companhia fechada ou tributado pelo lucro real, the system **shall** pedir ao contador a norma escolhida e a justificativa, registrá-las e mostrá-las no topo da verificação, sem aplicar a NBC TG 1001 ou a NBC TG 1002 automaticamente.
- **Teste com números:** cliente no lucro real com receita bruta de R$ 3.000.000,00 no exercício anterior → o sistema não aplica a NBC TG 1002 sozinho; pede a norma e a justificativa, e sem elas a verificação não começa.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A5 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [ITG1000-11-LIMITES](../kb/nbc-quadro-geral/rules/ITG1000-11-LIMITES.md) · ITG 1000, item 11
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** Os limites de R$ 4,8 milhões e R$ 78 milhões estão vinculados ao art. 3º, II, da LC 123/2006 e ao limite do lucro presumido do art. 13 da Lei 9.718/1998. Se a lei mudar, o limite muda para a classificação, mesmo sem atualização da norma contábil.
- **Sugestão (EARS):** The system **shall** ler os limites de R$ 4.800.000,00 e R$ 78.000.000,00 de uma tabela de parâmetros com vigência por exercício, e não de valor fixo no código, e mostrar no topo da verificação o limite usado.
- **Teste com números:** tabela com limite de micro de R$ 4.800.000,00 para 2025 e, hipoteticamente, R$ 5.000.000,00 para 2026 → receita bruta de R$ 4.900.000,00 no exercício 2026 é comparada com R$ 5.000.000,00 (fica abaixo do limite), e a de 2025 com R$ 4.800.000,00 (fica acima).
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

### A6 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [TG1001-P3](../kb/nbc-quadro-geral/rules/TG1001-P3.md) · NBC TG 1001, Introdução, P3; [ITG1000-5B](../kb/nbc-quadro-geral/rules/ITG1000-5B.md) · ITG 1000, itens 5(b) e 7
- **O DEFINE diz:** nada sobre o tema — o requisito que falta
- **A norma diz:** A pequena empresa que ultrapassa R$ 78 milhões por 2 anos consecutivos passa obrigatoriamente à NBC TG 1000 ou às normas completas a partir do ano seguinte. Quem tem receita bruta do exercício anterior acima de R$ 78 milhões e até R$ 300 milhões é de médio porte e adota a NBC TG 1000.
- **Sugestão (EARS):** **When** o cliente enquadrado na NBC TG 1001 tiver receita bruta acima de R$ 78.000.000,00 em 2 exercícios consecutivos, the system **shall** deixar de aplicar a NBC TG 1001 a partir do exercício seguinte e avisar que a verificação de pequena empresa e de microentidade não cobre o cliente (NBC TG 1000 ou normas completas).
- **Teste com números:** cliente na NBC TG 1001 com receita bruta de R$ 80.000.000,00 em 2025 e R$ 82.000.000,00 em 2026 → a partir de 2027, NBC TG 1000 ou completas, e o sistema avisa; com R$ 80.000.000,00 só em 2026 (2025: R$ 70.000.000,00) → segue na NBC TG 1001 em 2027.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** —

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | de acordo | [ITG1000-5D](../kb/nbc-quadro-geral/rules/ITG1000-5D.md), [TG1002-P3](../kb/nbc-quadro-geral/rules/TG1002-P3.md) | — |
| AT-002 | divergente | [ITG1000-5C](../kb/nbc-quadro-geral/rules/ITG1000-5C.md), [TG1002-P3](../kb/nbc-quadro-geral/rules/TG1002-P3.md) | A1 |
| AT-003 | incompleto | [ITG1000-5D](../kb/nbc-quadro-geral/rules/ITG1000-5D.md), [TG1002-P4-RETORNO](../kb/nbc-quadro-geral/rules/TG1002-P4-RETORNO.md) | A2 |
| AT-004 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
