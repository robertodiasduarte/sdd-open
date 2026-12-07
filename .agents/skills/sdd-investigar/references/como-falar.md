# Como falar com o aluno — sdd-investigar

Quem chama a investigação, em geral, chegou com uma pergunta ("hoje isso faz X, certo?") e ainda não sabe que vai
alterar uma regra. A seção "Como falar com o aluno" do `SKILL.md` dá o formato; este arquivo dá as palavras e um
exemplo inteiro.

## Glossário (explique na primeira vez em que o termo aparecer)

- investigação — "olhar como o sistema funciona hoje, com prova, antes de decidir o que mudar";
- só de leitura — "eu olho o código e os dados sem mudar nada; nenhuma consulta grava";
- afirmação — "uma frase do documento sobre o sistema, com um número (I-01, I-02…) e a prova dela";
- classe — "de onde a afirmação vem: do código, dos dados, de um documento, do que alguém disse, de uma dedução, ou
  não deu para verificar";
- consulta — "uma pergunta feita ao banco de dados, que só lê (por exemplo, quantas gravações não têm data)";
- variante — "cada tipo ou categoria da mesma coisa (ex.: dois tipos de encontro ao vivo)";
- caminho — "cada jeito de alguém chegar ao mesmo resultado (ex.: pelo contrato ou por uma matrícula automática)";
- vencer — "a afirmação deixou de valer: o arquivo mudou, ou o número ficou velho (mais de 7 dias)".

Não fale em SQL, query, schema, commit ou lint sem traduzir: "consulta ao banco", "o desenho das tabelas", "a versão
do código", "a conferência automática do documento".

## Status desta skill, preenchido

`Investigação: ✅ 1 Pergunta · ✅ 2 Código · ▶️ 3 Dados · ⬜ 4 Variantes e caminhos · ⬜ 5 Gravar · ⬜ 6 Conferir`

## Exemplo — resposta completa, com decisão (etapa 3 — Dados)

Situação: o aluno perguntou "os alunos acessam todas as gravações das mentorias, certo?". O agente já leu o código do
controle de acesso e não tem acesso ao banco.

**Status** — `Investigação: ✅ 1 Pergunta · ✅ 2 Código · ▶️ 3 Dados · ⬜ 4 Variantes e caminhos · ⬜ 5 Gravar · ⬜ 6 Conferir`

**O que foi feito** — Li o controle de acesso: hoje ele libera toda gravação da turma, sem olhar data (I-01). A data
de cada gravação vem do título, por uma função que só entende um formato (I-02). Nada foi alterado.

**Agora: etapa 3 — Dados** — Para saber quantas gravações a regra nova afetaria, preciso de 2 números do banco. Não
tenho acesso a ele, e é melhor assim: deixo as 2 consultas prontas, só de leitura, para você rodar.

**Sua decisão** — [D2 · muda o produto] **Como pegamos os números?**
- **você roda as 2 consultas e me cola só os números** (recomendado) — eu não preciso de acesso ao banco; as consultas
  só leem e cabem no painel do banco. Cada número vira uma afirmação com a data e "rodada por você".
- **seguir sem os números** — as 2 afirmações ficam "não verificado", com a consulta pronta; o Brainstorm sabe que falta.
- **não sei** — mostro as 2 consultas e onde colá-las no painel.

**Próximo passo** — Com os números, procuro os outros tipos de encontro e os caminhos de acesso.

Formato completo de pergunta e de parada: `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
