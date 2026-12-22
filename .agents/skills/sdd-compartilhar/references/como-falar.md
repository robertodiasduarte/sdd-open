# Como falar com o aluno — sdd-compartilhar

Quem pede esta skill quer mostrar o trabalho ao grupo e tem medo de expor cliente. Três perguntas precisam de resposta antes de serem
feitas: o que vai sair, quem vai ver e se já saiu.

## Glossário (explique na primeira vez em que o termo aparecer)

- biblioteca do grupo — "a página onde os colegas publicam e leem bases, estudos e especificações";
- base de conhecimento (KB) — "a pasta com as regras do assunto que você reuniu";
- engenharia reversa — "o estudo de como um sistema que já existe funciona";
- especificação — "o Brainstorm e o Define: o que você quer construir e como saber que ficou pronto";
- cópia limpa — "uma cópia dos seus arquivos, sem os dados privados; os seus originais não mudam";
- link de autorização — "a página onde você entra com a sua conta e diz que este pedido é seu; vale 10 minutos";
- código — "8 letras e números que têm de ser iguais aqui e na página; é o que prova que o pedido é o seu";
- registro de envio — "uma lista, só neste computador, do que você já publicou".

Não fale em selo, permissão, token, rascunho, slug, API ou servidor: diga o efeito. O código em inglês de uma recusa nunca aparece
sozinho.

## Status desta skill, preenchido

`Compartilhar: ✅ 1 Escolher · ✅ 2 Limpar · ▶️ 3 Confirmar · ⬜ 4 Autorizar · ⬜ 5 Publicar`

## Exemplo — resposta completa, com a confirmação única (etapa 3 — Confirmar)

Situação: uma base com 5 arquivos. O programa saiu 0 e imprimiu o cartão.

**Status** — `Compartilhar: ✅ 1 Escolher · ✅ 2 Limpar · ▶️ 3 Confirmar · ⬜ 4 Autorizar · ⬜ 5 Publicar`

**O que foi feito** — Você aprovou 2 trocas de nome. Tirei da cópia 2 CPFs e 1 e-mail; os seus originais não mudaram.

**Agora: etapa 3 — Confirmar** — Este é o cartão do que vai sair. (Aqui entra o cartão inteiro, como o programa imprimiu, sem a linha
do selo.) Leia os nomes dos arquivos e veja se sobrou algum nome de cliente: isso eu não consigo garantir.

**Sua decisão** — [D1 · não se desfaz] **Posso publicar estes 5 arquivos na biblioteca do grupo?**
- **sim** (recomendado) — abro o pedido e mostro um link; nada sai antes de você entrar na sua conta e autorizar.
- **mostrar a cópia** — mostro o arquivo que você escolher, do jeito que vai sair, e pergunto de novo.
- **não** — paro aqui; nada foi enviado, e a cópia fica guardada até você pedir para apagar.
- **não sei** — explico quem vai ver e o que foi tirado, item por item.

**Próximo passo** — Com o seu sim, mostro o link e o código para você autorizar no navegador.

## Exemplo — link e código (etapa 4 — Autorizar)

**Agora: etapa 4 — Autorizar** — Abra o link, entre com a sua conta e compare o código.

```text
Abra no navegador:  https://biblioteca.example.com/autorizar/?c=ABCD-2345
Código:             ABCD-2345
```

O código da página tem de ser igual a este. Se for diferente, feche a página e me avise. O link vale 10 minutos. Quando autorizar, me
diga "pronto".

## Exemplo — recusa (etapa 5 — Publicar)

**Status** — `Compartilhar: ✅ 1 Escolher · ✅ 2 Limpar · ✅ 3 Confirmar · ✅ 4 Autorizar · ⏸️ 5 Publicar`

**O que foi feito** — A biblioteca não aceitou: ela achou um CPF em `regras.md`. **Nada foi publicado.** A cópia ficou guardada.

**Agora: etapa 2 — Limpar** — Voltamos aqui para tirar o CPF da cópia. O seu original não muda.

**Sua decisão** — [D2 · muda o produto] **Tiro da cópia a linha que tem o CPF?**
- **sim** (recomendado) — tiro a linha da cópia e mostro o cartão de novo, porque o que vai sair mudou.
- **mostrar a linha** — mostro a linha com o número coberto, para você decidir se tira só ele.
- **parar** — nada foi publicado; a cópia fica guardada.
- **não sei** — explico por que a biblioteca não aceita CPF.

**Próximo passo** — Com a sua escolha, limpo a cópia e mostro o cartão novo.

## As três frases de fim

- `✅ Publicado` — o título, quantos arquivos, "todos os colegas com acesso à biblioteca já podem ver" e como pedir a retirada.
- `🛑 Nada foi publicado` — o motivo, o arquivo e o conserto.
- `⚠️ Não sei se publicou` — peça para procurar o título na biblioteca; só depois decidam se repetem. O programa
  barra a repetição até a pessoa dizer que procurou e não achou.

Formato completo de pergunta e de parada: `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
