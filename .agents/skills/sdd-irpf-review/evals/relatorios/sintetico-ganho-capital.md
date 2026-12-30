# IRPF_REVIEW: GANHO_CAPITAL_IMOVEL

**Resultado:** REVISADO
**DEFINE:** sdd/features/DEFINE_GANHO_CAPITAL_IMOVEL.md
**Escopo:** anos-calendário de 2026 até aberto · residência residente · rendimentos ganho-de-capital
**Data da revisão:** 2026-12-29
**Data-base:** 2026-12-27 · 2 dias
**Bases:** A base ainda não foi revisada por você: irpf-legislacao.
**Anos cobertos:** a base cobre por inteiro até 2026; de 2027 só tem o que já foi publicado, e a declaração do exercício 2027 não está nela.
**Cobertura:** 2 ATs · 1 correções · 9 aprimoramentos · 0 recomendações · 0 de acordo sem achado · 1 fora da base
**Motivo:** —

> Esta revisão não é aconselhamento tributário; a base é sua, tem data-base e pode conter erro.

## Achados

### A1 · AT-001 · divergente · correção · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-UNICO-IMOVEL](../kb/irpf-legislacao/rules/GCAP-UNICO-IMOVEL.md) · data-base 2026-12-27
- **O DEFINE diz:** "tratar o ganho como isento, qualquer que seja o valor da venda, e não gerar guia de pagamento"
- **A regra diz:** A venda do único imóvel só é isenta por até R$ 440.000,00, e se a pessoa não vendeu outro imóvel nos últimos cinco anos, com ou sem imposto. No casal em comunhão, o limite é do imóvel inteiro; no condomínio, da parte de cada um.
- **Sugestão (EARS):** **When** o cliente registra a venda do único imóvel que possui, the system **shall** tratar o ganho como isento por esta regra, sem gerar guia, somente se o valor da venda for de até R$ 440.000,00 e o cliente não tiver vendido outro imóvel nos últimos cinco anos, com ou sem imposto; **if** uma das condições falhar, **then** the system **shall** seguir para as outras isenções e para o cálculo do imposto.
- **Teste com números:** único imóvel, sem outra venda em cinco anos: venda de R$ 440.000,00 → isento; venda de R$ 440.000,01 → não isento por esta regra; venda de R$ 600.000,00 com custo de R$ 400.000,00 → não isento por esta regra, ganho de R$ 200.000,00 segue para o cálculo; venda de R$ 400.000,00 com outro imóvel vendido três anos antes → não isento por esta regra.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A2 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [GCAP-FATO](../kb/irpf-legislacao/rules/GCAP-FATO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: promete calcular o imposto, mas nenhum AT diz como o ganho é apurado
- **A regra diz:** O ganho é a diferença entre o valor de venda e o custo, apurada em cada operação; o prejuízo de uma venda não reduz o ganho de outra. O imposto é separado e definitivo, fora do ajuste anual.
- **Leitura A — GCAP-FATO:** há ganho na venda, permuta, dação em pagamento, cessão de direitos e outras formas de alienação; a Lei 7.713 e a IN SRF 84, em que a regra se apoia, ainda listam a desapropriação, e a base a deixa fora.
- **Leitura B — STJ-RESP-1116460:** a indenização por desapropriação só repõe o valor do bem; não é ganho de capital, e o imposto não incide (Tema 397).
- **Sugestão (EARS):** **When** uma venda não isenta é registrada, the system **shall** apurar o ganho dessa operação como valor de venda menos custo de aquisição, sem compensar prejuízo de outra venda; **where** a saída do imóvel for desapropriação, the system **shall** aplicar a leitura que o contador escolher.
- **Teste com números:** imóvel X vendido por R$ 500.000,00 com custo de R$ 300.000,00, e imóvel Y vendido por R$ 250.000,00 com custo de R$ 280.000,00 → ganho de R$ 200.000,00 em X, antes das reduções; o prejuízo de R$ 30.000,00 em Y não o reduz para R$ 170.000,00.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A3 · novo · incompleto · aprimoramento · Confira antes de aceitar — fontes em conflito

- **Regras:** [GCAP-ALIQUOTAS](../kb/irpf-legislacao/rules/GCAP-ALIQUOTAS.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT traz a alíquota
- **A regra diz:** O ganho paga 15% na parcela até R$ 5.000.000,00, 17,5% até R$ 10.000.000,00, 20% até R$ 30.000.000,00 e 22,5% no que passar. Vendas em partes do mesmo bem somam até o fim do ano seguinte ao da primeira.
- **Leitura A — GCAP-ALIQUOTAS:** faixas de 15% a 22,5%, por parcela do ganho, pela Lei 8.981, art. 21.
- **Leitura B — IN84-2001:** a instrução do ganho de capital ainda traz 15% fixos.
- **Leitura C — IN208-2002:** a instrução de residente e não residente também ainda traz 15% fixos.
- **Sugestão (EARS):** **When** o ganho tributável de uma venda é apurado, the system **shall** calcular o imposto pelas alíquotas da leitura que o contador escolher e, com as faixas, aplicar cada alíquota só à parcela do ganho dentro dela, somando as vendas em partes do mesmo imóvel até o fim do ano seguinte ao da primeira.
- **Teste com números:** ganho tributável de R$ 6.000.000,00 → na leitura A, R$ 750.000,00 + R$ 175.000,00 = R$ 925.000,00; nas leituras B e C, R$ 900.000,00. Ganho tributável de R$ 200.000,00 → R$ 30.000,00 em qualquer das três.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A4 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-CUSTO](../kb/irpf-legislacao/rules/GCAP-CUSTO.md) · [GCAP-VALOR-VENDA](../kb/irpf-legislacao/rules/GCAP-VALOR-VENDA.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: o AT-002 só guarda o valor da venda e o custo, sem dizer o que entra em cada um
- **A regra diz:** O custo é o valor pago, sem correção desde 1996, mais construção e reforma, corretagem paga na compra, ITBI, juros do financiamento e contribuição de melhoria, tudo comprovado; sem comprovação, é zero. Do valor de venda sai a corretagem paga pelo vendedor, e o saldo devedor transferido ao comprador não entra no preço.
- **Sugestão (EARS):** **When** a venda é registrada, the system **shall** compor o custo só com os gastos comprovados que a regra admite, sem correção desde 1996, e descontar do valor de venda a corretagem paga pelo vendedor.
- **Teste com números:** compra de R$ 300.000,00, ITBI de R$ 9.000,00 e reforma de R$ 41.000,00, todos comprovados → custo de R$ 350.000,00; venda de R$ 600.000,00 com corretagem de R$ 30.000,00 paga pelo vendedor → valor de venda de R$ 570.000,00 e ganho de R$ 220.000,00, antes das reduções. Com a reforma sem comprovante → custo de R$ 309.000,00 e ganho de R$ 261.000,00.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A5 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-REDUCAO-IMOVEL](../kb/irpf-legislacao/rules/GCAP-REDUCAO-IMOVEL.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT reduz o ganho pelo tempo de posse
- **A regra diz:** O ganho na venda de imóvel por residente é reduzido por fatores mensais: 1/1,0060 elevado aos meses até novembro de 2005 e 1/1,0035 elevado aos meses de dezembro de 2005, ou da compra, até a venda. Imóvel comprado até 1988 tem ainda redução de 5% a 100%.
- **Sugestão (EARS):** **When** o ganho de um imóvel é apurado, the system **shall** aplicar os fatores de redução pelos meses entre a compra e a venda, e a redução própria do imóvel comprado até 1988, antes de calcular o imposto.
- **Teste com números:** compra em janeiro de 2016 e venda em janeiro de 2026 (120 meses), ganho de R$ 200.000,00 → fator 1/1,0035 elevado a 120 = 0,657529 (arredondado) → ganho reduzido de R$ 131.505,76, calculado com o fator sem arredondar.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A6 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-PRAZO](../kb/irpf-legislacao/rules/GCAP-PRAZO.md) · [GCAP-A-PRAZO](../kb/irpf-legislacao/rules/GCAP-A-PRAZO.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT traz o vencimento da guia nem a venda em parcelas
- **A regra diz:** O residente paga até o último dia útil do mês seguinte ao do recebimento. Na venda a prazo, o percentual de ganho sobre o preço é aplicado a cada parcela recebida, e juros e reajuste da parcela são rendimento comum, fora do ganho.
- **Sugestão (EARS):** **When** o cliente recebe o preço ou uma parcela dele, the system **shall** apurar o imposto sobre a parte do ganho nesse recebimento, sem os juros e o reajuste, e gerar a guia com vencimento no último dia útil do mês seguinte.
- **Teste com números:** venda de R$ 500.000,00 com custo de R$ 300.000,00 (ganho de 40% do preço, sem reduções): parcela de R$ 200.000,00 recebida em 10/03/2026 → ganho de R$ 80.000,00, vencimento em 30/04/2026; parcela de R$ 300.000,00 recebida em 15/05/2026 → ganho de R$ 120.000,00, vencimento em 30/06/2026.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A7 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-IMOVEL-180-DIAS](../kb/irpf-legislacao/rules/GCAP-IMOVEL-180-DIAS.md) · [GCAP-IMOVEL-180-DIAS-PERDA](../kb/irpf-legislacao/rules/GCAP-IMOVEL-180-DIAS-PERDA.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT trata da compra de outro imóvel residencial
- **A regra diz:** O residente que vende imóvel residencial e aplica o dinheiro em outro imóvel residencial no País, em até 180 dias do contrato, não paga imposto sobre o ganho; uso parcial dá isenção proporcional, uma vez a cada cinco anos. Sem a compra no prazo, o imposto é devido com juros, e com multa se não for pago até 30 dias depois dos 180.
- **Sugestão (EARS):** **When** o cliente vende imóvel residencial e informa que vai comprar outro no País, the system **shall** controlar os prazos de 180 e 210 dias do contrato e o uso do benefício nos últimos cinco anos, e isentar o ganho na proporção do valor aplicado, já sem a corretagem; **if** a compra não ocorrer em 180 dias, **then** the system **shall** cobrar o imposto com juros desde o segundo mês seguinte ao recebimento, e com multa depois dos 210 dias.
- **Teste com números:** contrato de 05/01/2026 → limite da compra em 04/07/2026 e da multa em 03/08/2026. Venda de R$ 800.000,00, sem corretagem, ganho de R$ 200.000,00: compra de R$ 800.000,00 no prazo → tudo isento; compra de R$ 600.000,00 (75%) → R$ 150.000,00 isentos e R$ 50.000,00 tributáveis.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A8 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-BEM-COMUM](../kb/irpf-legislacao/rules/GCAP-BEM-COMUM.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT trata do imóvel comum do casal
- **A regra diz:** Na comunhão universal ou parcial, o ganho do bem comum é calculado sobre o bem inteiro, e esse total define as faixas. O imposto é recolhido na proporção de 50% em nome de cada cônjuge.
- **Sugestão (EARS):** **When** o imóvel vendido é bem comum do casal, the system **shall** apurar o ganho e as faixas sobre o imóvel inteiro e só depois dividir o imposto, metade em nome de cada cônjuge.
- **Teste com números:** ganho tributável de R$ 6.000.000,00 num imóvel comum, pelas faixas da leitura A do achado A3 → imposto de R$ 925.000,00, R$ 462.500,00 em nome de cada um. Dividir o ganho antes daria R$ 450.000,00 para cada um, R$ 25.000,00 a menos no total.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A9 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-PEQUENO-VALOR](../kb/irpf-legislacao/rules/GCAP-PEQUENO-VALOR.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT trata do imóvel de pequeno valor, como uma vaga ou um terreno barato
- **A regra diz:** É isento o ganho quando a venda do bem, ou do conjunto de bens da mesma natureza, no mês, é de até R$ 35.000,00. O limite é do valor de venda; passou, todo o ganho é tributado.
- **Sugestão (EARS):** **When** uma venda é registrada, the system **shall** somar as vendas de bens da mesma natureza do cliente no mês e tratar o ganho como isento se a soma for de até R$ 35.000,00.
- **Teste com números:** uma vaga vendida por R$ 35.000,00 no mês → isento; duas vagas de R$ 20.000,00 no mesmo mês → soma de R$ 40.000,00, sem esta isenção, e todo o ganho das duas segue para o cálculo.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

### A10 · novo · incompleto · aprimoramento · Confira antes de aceitar — base ainda não revisada por você

- **Regras:** [GCAP-REARP](../kb/irpf-legislacao/rules/GCAP-REARP.md) · data-base 2026-12-27
- **O DEFINE diz:** nada sobre o tema: nenhum AT pergunta se o valor do imóvel foi atualizado pelo Rearp
- **A regra diz:** O Rearp permitiu atualizar o valor de imóvel comprado até 31/12/2024, pagando 4% definitivos sobre a diferença. A venda do imóvel antes de 5 anos desfaz a atualização, com dedução do imposto já pago.
- **Sugestão (EARS):** **Where** o cliente atualizou o imóvel pelo Rearp, the system **shall** guardar a data da opção, o valor original, o atualizado e o imposto pago; **if** a venda ocorrer antes de 5 anos, **then** the system **shall** apurar o ganho pelo custo original e deduzir o imposto já pago.
- **Teste com números:** custo original de R$ 300.000,00 atualizado para R$ 500.000,00, com R$ 8.000,00 pagos (4% de R$ 200.000,00); venda em 2026 por R$ 600.000,00 → ganho de R$ 300.000,00, e não de R$ 100.000,00, antes das reduções; do imposto apurado saem os R$ 8.000,00.
- **Decisão:** pendente · **Quem:** — · **Quando:** — · **Motivo:** — · **Leitura escolhida:** —

## Fora da base

| AT | O que o DEFINE trata | Por que nenhuma regra do funil cobre |
|---|---|---|
| AT-002 | Guardar a data, o valor da venda, o custo e a escritura | É só registro de dados: o AT não manda calcular, isentar nem recolher imposto. O que entra no custo e no valor de venda está no achado A4. |

## Vereditos por AT

| AT | Veredito | Regras | Achado |
|---|---|---|---|
| AT-001 | divergente | [GCAP-UNICO-IMOVEL](../kb/irpf-legislacao/rules/GCAP-UNICO-IMOVEL.md) | A1 |
| AT-002 | fora da base | — | — |

---

A skill recomenda; o contador decide e responde.
