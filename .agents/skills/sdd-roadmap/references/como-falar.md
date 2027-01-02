# Como falar com o aluno — sdd-roadmap

Quem chama a roadmap quer saber o que fazer agora, ou mudar a ordem das frentes. A seção "Como falar com o aluno" do
`SKILL.md` dá o formato; este arquivo dá as palavras e um exemplo inteiro.

## Glossário (explique na primeira vez em que o termo aparecer)

- frente — "um trabalho grande, com uma ou mais features (ex.: o relatório mensal)";
- feature — "uma parte da frente que passa pelas fases do SDD, do brainstorm à publicação";
- fatia — "uma entrega menor de uma feature, publicada sozinha";
- fila (`sdd/ROADMAP.md`) — "a lista, em ordem, das frentes; a primeira é a próxima";
- branch padrão — "a versão principal do projeto, de onde todas as frentes nascem (em geral, a main)";
- aberta — "frente com trabalho começado e não terminado";
- cartão de retomada — "até 8 linhas que lembram qual é o trabalho desta pasta e em que tarefa ele parou";
- descartada — "frente que saiu da fila sem ser entregue: quem dependia dela fica bloqueado";
- ficha — "uma página por frente com o objetivo, os benefícios, as funções e o que já se sabe dela";
- prioridade — "uma etiqueta (alta, média, baixa) que não muda a ordem da fila";
- esforço — "o tamanho: formiga até 1 dia, girafa de 2 a 5 dias, elefante mais de 1 semana";
- conta da frente — "a conta de quanto a frente devolve por mês, quanto custa para manter e em quanto tempo ela se
  paga; é de ordem de grandeza: separa 5 semanas de 30 anos, não 5 de 6 meses";
- payback — "o tempo para recuperar as horas investidas na implantação, já descontado o custo de manter";
- ponto de equilíbrio — "quantas vezes por mês a tarefa precisa acontecer para a frente se pagar em 12 meses";
- fazer agora — "se paga em até 12 meses: entra na fila";
- fatiar — "grande demais (elefante, ou mais de 40 horas): ache o menor pedaço que já devolve alguma coisa";
- estacionar — "se paga entre 12 e 36 meses: entra na fila, com prioridade baixa";
- não fazer — "não se paga em 36 meses, ou nunca se paga: fica registrada fora da fila, com as horas poupadas";
- sem conta — "faltou um número para a conta; a frente entra assim mesmo e a revisão semanal pergunta de novo";
- obrigatória — "lei, segurança ou defeito em algo já publicado: entra sem conta, com um teto de horas";
- tese do projeto — "3 respostas sobre o aplicativo (o problema e para quem, o que muda, como o escritório quer ser
  conhecido), dadas uma vez só; ficam em sdd/TESE.md e não saem no quadro publicado";
- contradiz a tese — "a frente vai contra uma frase da sua tese, citada palavra por palavra; ela fica no máximo em
  estacionar, e a decisão é sua".

## Exemplo — o cartão de retomada (Onde estou)

O aluno volta de uma reunião e escreve "voltei". O cartão vem do `bash sdd/bin/cartao.sh`, como está; só a linha
"Espera de você" é trocada pela última pergunta sem resposta da conversa:

> Frente: Relatório mensal (F4)
> Para quê: O cliente recebe o relatório do mês sem ninguém montar planilha.
> Fatia: s1: A pessoa escolhe o mês e vê os totais na tela.
> Fase: Build em andamento, tarefa 3 de 5
> Agora: Somar o que entrou e o que saiu no mês.
> Espera de você: escolher se o relatório abre no mês atual ou no anterior
> Fila inteira: peça "mostra a fila"

Para continuar, diga *continue*; para ver as outras frentes, peça *mostra a fila*.

Os textos em palavras simples vêm do topo do DEFINE, da linha da fatia e da seção "Tarefas em palavras simples" do DESIGN;
documento antigo, sem eles, mostra o texto técnico.

## Exemplo — pergunta curta da ficha (Incluir)

**Sua decisão** — [D2 · muda o produto] **Qual é o esforço da F4 Relatório mensal?**
- **girafa** (recomendado) — de 2 a 5 dias: o tamanho que você descreveu (2 telas e 1 relatório).
- **formiga** — até 1 dia.
- **elefante** — mais de 1 semana.
- **não sei** — deixo em branco; dá para pôr depois, sem mexer na fila.

## Exemplo — o resultado da conta (Incluir)

O bloco vem do `bash sdd/bin/carteira.sh conta --de <rascunho>`, como está, sem refazer a conta:

> **✅ Fazer agora.**
> Se paga em cerca de 5 meses (o payback: o tempo para recuperar as 40 horas da implantação), já descontado o custo de manter.
> Só se paga em 12 meses com pelo menos 460 vezes por mês (o ponto de equilíbrio); hoje são 600.
> Custo de cada vez: hoje R$ 1,67; com a solução, R$ 1,00.
> A conta é de ordem de grandeza: serve para separar 5 semanas de 30 anos, não 5 de 6 meses.

Os outros estados, nas palavras do script: "➖ Sem conta: faltou o valor da hora. A frente entra na fila assim mesmo;
na revisão semanal eu pergunto de novo." · "➖ Sem veredito ainda: no melhor caso, sem o custo de manter, ela se paga
em cerca de 2 meses." · "⛔ Não fazer: o custo de manter (12 horas por mês) é maior ou igual ao que ela devolve (10
horas). Ela nunca se paga." Nunca chame esses estados de erro.

## Exemplo — o alerta da tese (Incluir)

Com a tese gravada e um trecho que a frente contraria, o mesmo bloco ganha a origem do veredito e o trecho citado:

> **⏸️ Estacionar.** (pela tese; sem ela, ✅ Fazer agora)
> ⚠️ Contradiz a tese: "atende pessoalmente cada cliente" — a frente troca o atendimento por um robô.
> Se paga em cerca de 5 meses (o payback: o tempo para recuperar as 40 horas da implantação), já descontado o custo de manter.
> A decisão é sua: seguir com a frente pede o motivo em uma frase.
> A conta é de ordem de grandeza: serve para separar 5 semanas de 30 anos, não 5 de 6 meses.

Sem a tese, o lembrete é: "📝 Falta a tese do projeto (3 perguntas sobre o aplicativo, uma vez só):", com as 3 perguntas numeradas embaixo. Nunca chame isso
de erro.

Não fale em commit, push, refspec ou plumbing sem traduzir: "uma linha gravada na fila", "enviar para o GitHub".

## Status desta skill, preenchido

`Roadmap: ✅ 1 Ler · ✅ 2 Decidir · ✅ 3 Mostrar · ▶️ 4 Gravar`

## Exemplo — resposta completa, com decisão (etapa 4 — Gravar)

Situação: o aluno pediu para pôr o "relatório mensal" no fim da fila; a fila tem 3 frentes, 1 aberta.

**Status** — `Roadmap: ✅ 1 Ler · ✅ 2 Decidir · ✅ 3 Mostrar · ▶️ 4 Gravar`

**O que foi feito** — Li a fila: 3 frentes, a do cadastro de clientes aberta e em Build. Montei a mudança sem enviar:
uma frente nova, F4 Relatório mensal, com a feature RELATORIO_MENSAL, depois da F3.

**Agora: etapa 4 — Gravar** — A mudança fica na versão principal do projeto, que todas as frentes leem. A próxima
continua sendo o cadastro de clientes.

**Sua decisão** — [D1 · não se desfaz] **Gravo a F4 Relatório mensal no fim da fila?**
- **gravar** (recomendado) — envio 1 linha ao GitHub, e todas as frentes passam a ver a fila nova; se outra sessão
  tiver gravado antes, refaço sobre a fila nova uma vez.
- **ajustar** — mudo a posição ou o nome e mostro de novo, sem enviar nada.
- **não gravar** — nada é enviado; a fila fica como está.
- **não sei** — mostro a fila de agora e onde a F4 entraria.

**Próximo passo** — Com a sua resposta, gravo a fila e digo qual é a próxima frente.

Formato completo de pergunta e de parada: `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
