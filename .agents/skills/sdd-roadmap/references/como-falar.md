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
- descartada — "frente que saiu da fila sem ser entregue: quem dependia dela fica bloqueado";
- ficha — "uma página por frente com o objetivo, os benefícios, as funções e o que já se sabe dela";
- prioridade — "uma etiqueta (alta, média, baixa) que não muda a ordem da fila";
- esforço — "o tamanho: formiga até 1 dia, girafa de 2 a 5 dias, elefante mais de 1 semana".

## Exemplo — pergunta curta da ficha (Incluir)

**Sua decisão** — [D2 · muda o produto] **Qual é o esforço da F4 Relatório mensal?**
- **girafa** (recomendado) — de 2 a 5 dias: o tamanho que você descreveu (2 telas e 1 relatório).
- **formiga** — até 1 dia.
- **elefante** — mais de 1 semana.
- **não sei** — deixo em branco; dá para pôr depois, sem mexer na fila.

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
