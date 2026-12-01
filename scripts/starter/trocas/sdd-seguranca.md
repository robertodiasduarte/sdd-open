# Trocas da sdd-seguranca para o starter: sem o seguranca-varredura.sh; cada item já tem a conferência à mão.

## SKILL.md
<<<< antes
compatibility: "Funciona em qualquer agente, inclusive na web sem terminal: cada item tem a conferência à mão. Com bash e Python 3.9, sdd/bin/seguranca-varredura.sh lê o mesmo catálogo e varre o repositório (só leitura, sem rede), e sdd/bin/seguranca-app.sh confere o app publicado (só GET, HEAD e OPTIONS, só nos domínios do slot)."
====
compatibility: "Funciona em qualquer agente, inclusive na web sem terminal: cada item tem a conferência à mão. No SDD Open, um script lê o mesmo catálogo e varre o repositório a cada publicação, e outro confere o app publicado depois do deploy."
>>>> depois

## SKILL.md
<<<< antes
**A stack.** Com terminal: `bash sdd/bin/seguranca-varredura.sh --stack` (o slot `security.stack` do
`sdd/config.yaml` passa por cima da detecção). Sem terminal: pergunte em que o app é feito e anote. Item com
====
**A stack.** Pela pasta do projeto (`package.json`, `supabase/`, `vercel.json`) ou, sem acesso a ela, pergunte
em que o app é feito e anote. Item com
>>>> depois

## SKILL.md
<<<< antes
1. Com terminal: `bash sdd/bin/seguranca-varredura.sh --checklist` lista os itens da stack, os de maior risco
   primeiro, cada um com o "confira". Sem terminal: leia o catálogo, filtre pela stack e pela fase (sem
====
1. Leia o catálogo, filtre pela stack e pela fase (sem
>>>> depois

## manifest.json
<<<< antes
    "varredura determinística da publicação (sdd/bin/seguranca-varredura.sh), para os itens com padrão",
====
    "varredura determinística da publicação, no SDD Open, para os itens com padrão",
>>>> depois

## references/CATALOGO_SEGURANCA.md
<<<< antes
> para quem não roda script. Quem lê este arquivo por máquina são `sdd/bin/seguranca-varredura.sh` (as fichas) e
> `sdd/bin/seguranca-app.sh` (as fichas e a seção `## Sondas`, que confere o app publicado).
====
> para quem não roda script. No SDD Open, dois scripts leem este arquivo por máquina: não mude a forma dos campos
> nem a tabela de `## Sondas`.
>>>> depois

## references/INCIDENTE.md
<<<< antes
prove pelo "confira" e pelo teste do item. Rode `bash sdd/bin/seguranca-varredura.sh` antes de publicar a correção.
====
prove pelo "confira" e pelo teste do item antes de publicar a correção.
>>>> depois

## SKILL.md
<<<< antes
1. Com terminal: `bash sdd/bin/seguranca-app.sh --feature {F}` (a publicação já roda sozinha depois do deploy).
   Ele lê a página do slot `security.app_url` só com GET, HEAD e OPTIONS, no máximo 30 requisições, só nos
   domínios do slot (`security.app_url` e `security.app_dominios`), sem login, cadastro nem formulário, e grava
   `sdd/reports/evidence/{F}/APP_PUBLICADO.md`. Slot vazio (saída 64): diga como preencher e, até o slot existir,
   ofereça o passo 3 sem terminal; nunca leia uma URL fora do slot. O banco só é lido se o servidor dele estiver em
   `security.app_dominios`; fora da lista, nada é pedido a ele: mostre a linha exata a acrescentar
   (`app_dominios: "<servidor>"`), sem editar o `sdd/config.yaml` por conta própria, e diga o que a leitura faria (as quatro coisas abaixo,
   inclusive onde os nomes aparecem). Com o banco, só GET e HEAD, no máximo 10 dos 30 pedidos,
   nenhuma função chamada, nenhuma linha lida (só a contagem). Os nomes de tabela, função e bucket aparecem no
   terminal; o relatório, que pode ir para um repositório público, traz só a contagem, salvo com `--nomes`.
2. Explique o relatório: a nota (A+ a F, pelo valor de cada cabeçalho) ao lado da nota por presença (o que um
   verificador público daria), cada achado em 4 linhas (o que é, o risco neste app, como consertar, como provar)
   e o "verde enganoso". Saída 2 (chave servida no JS): é incidente, `references/INCIDENTE.md`, passo 1. Saída 3:
   o app não respondeu; nunca ✅. Achado do banco é saída 1: diga o que ficou aberto pelo nome que o terminal
   mostrou e o "como consertar" da ficha; chave de serviço do banco servida na página é saída 2 (incidente).
3. O que continua à mão, em passos numerados, um por vez, com o que a pessoa deve ver: S07 (limites) e a tela
   do S08 (cadastro). Sem terminal: o "confira" de cada ficha em passos numerados, como estes.
====
1. Para cada item, o "confira" da ficha em passos numerados, um por vez, com o que a pessoa deve ver na tela:
   S13 (cabeçalhos), S14 (CORS), S15 (código e erro vazando), S23 (arquivo interno exposto), S24 (cookie), S08
   (cadastro) e S07 (limites). Com Supabase, confira também, numa janela anônima e com a chave pública que a página
   usa, se uma tabela responde dados (S01), se um bucket abre arquivo sem login (S04) e, no painel, se o cadastro
   exige confirmação de e-mail (S08). No SDD Open, um script faz a parte que um visitante vê depois do deploy,
   inclusive o banco visto de fora.
2. Um verificador público de cabeçalhos aprova a presença: confira o valor (HSTS com `max-age` de 180 dias ou
   mais; CSP com `script-src` ou `default-src`), não só a nota dele.
>>>> depois

## manifest.json
<<<< antes
    "conferência do app publicado depois do deploy (sdd/bin/seguranca-app.sh), com a seção ## Sondas do catálogo",
====
    "conferência do app publicado depois do deploy, no SDD Open, com a seção ## Sondas do catálogo",
>>>> depois

## manifest.json
<<<< antes
    "Modo app publicado: sdd/bin/seguranca-app.sh lê o que qualquer visitante recebe (só GET, HEAD e OPTIONS, só nos domínios do slot), dá a nota A+ a F pelo valor ao lado da nota por presença, confere o banco Supabase com a chave pública da página (S01, S03, S04, S08, sem chamar função) e deixa à mão só S07 e a tela do S08",
====
    "Modo app publicado: o confira de cada ficha à mão; no SDD Open, um script lê o que qualquer visitante recebe e dá a nota A+ a F pelo valor",
>>>> depois

## SKILL.md
<<<< antes
checklist antes de publicar, app publicado (conferência automática, só de leitura, do que qualquer visitante recebe) e incidente
====
checklist antes de publicar, app publicado (a conferência à mão do que qualquer visitante recebe) e incidente
>>>> depois

## SKILL.md
<<<< antes
- **O app publicado é lido só como um visitante, só nos domínios do slot** — o verificador público de cabeçalhos
  aprova a presença (nota A com HSTS desligado); ler o valor pega o erro, e o slot impede que a ferramenta vire
  ponte para outro endereço. A prova fica no repositório, e quem decide sobre ela é quem responde pelo app.
====
- **A pessoa confere o app publicado pelo valor, não pela nota de um site** — o verificador público de cabeçalhos
  aprova a presença (nota A com HSTS desligado); ler o valor pega o erro, e a prova fica com quem responde pelo app.
>>>> depois

## SKILL.md
<<<< antes
Confere o que **qualquer visitante** recebe do app no ar: cabeçalhos (S13), CORS (S14), código e erro vazando
(S15), chave secreta no JS (S11), arquivo interno exposto (S23) e cookie sem travas (S24). Com Supabase, também o
banco visto de fora, com a chave pública que a própria página entrega: tabela legível (S01), função exposta (S03),
bucket público (S04) e cadastro aberto sem confirmação (S08). A skill lê só o que um visitante vê; quem decide sobre
cada achado, e responde por ele, é a pessoa.
====
Confere o que **qualquer visitante** recebe do app no ar: cabeçalhos (S13), CORS (S14), código e erro vazando
(S15), chave secreta no JS (S11), arquivo interno exposto (S23) e cookie sem travas (S24); com Supabase, também o
que a chave pública da página deixa ler (S01, S03, S04, S08). Quem confere é a pessoa, no navegador dela, e quem
decide sobre cada achado também.
>>>> depois

