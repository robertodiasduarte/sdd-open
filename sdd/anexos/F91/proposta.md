# Proposta: sessão no navegador e script de terceiro na revisão de segurança

> Insumo da frente. Origem: revisão de um app real com login (supabase-js no navegador), em 21/12/2026.
> Os números abaixo são desse app e servem só de ordem de grandeza.

## O caso que a revisão não pegou

- O token de acesso e o de renovação ficam no `localStorage` (configuração de fábrica do `supabase-js`:
  `persistSession: true`, `storage: localStorage`).
- As páginas não enviam CSP.
- O `supabase-js` vem de `https://esm.sh/@supabase/supabase-js@2` (major flutuante) e há outros scripts de CDN
  sem `integrity`.
- A saída de um conversor de markdown (`marked`) vai para `innerHTML` sem sanitizador.
- O padrão da S12 casou 1.112 vezes em 129 arquivos.

Qualquer script que rode na origem lê os dois tokens e mantém a sessão fora do navegador da vítima.

## 1. Por que as fichas atuais não acusaram

| Ficha ou sonda | O que confere | Por que passou |
|---|---|---|
| S24 e `A24-cookie` | cookie sem `Secure` ou `HttpOnly` | token em `localStorage` não gera cookie: nada a reprovar. É um verde enganoso: o app mais exposto (token legível por script) passa, e o que usa cookie é o único cobrado |
| S09 | validade do token e conferência da assinatura no servidor | não pergunta onde o navegador guarda o token |
| S12 | `innerHTML` e equivalentes por expressão regular | no app medido casou 1.112 vezes; com esse volume ninguém faz a triagem. Não distingue saída de sanitizador, e não cita renderizador de markdown, cuja saída é HTML |
| S13 e `A13-csp` | CSP ausente ou fraca no app publicado | depende do slot `security.app_url`; no app medido o slot estava vazio, então a sonda não rodava. E não reprova CSP que libera hospedagem aberta de código |
| S19 | dependência instalada por gerenciador de pacotes | script carregado por URL em tempo de execução não é pacote instalado |

## 2. Ficha nova: token de sessão legível pelo JavaScript da página

No formato do `references/CATALOGO_SEGURANCA.md` (13 linhas). Numeração a confirmar no catálogo atual do Open;
na cópia deste repositório a última é S24.

```
### S25 — Token de sessão legível pelo JavaScript da página
- stack: web
- fase: design
- gravidade: media
- bloqueia: nao
- agents: nao
- gatilho: login
- padrao: re:`(local|session)Storage\.(get|set)Item\([^)]*(token|jwt|auth|session)|storage:\s*(window\.)?(local|session)Storage|persistSession:\s*true`
- arquivos: *.js, *.jsx, *.ts, *.tsx, *.mjs, *.cjs, *.vue, *.svelte, *.astro, *.html, *.php
- frase: O token de sessão fica em cookie `HttpOnly`; se ficar no armazenamento do navegador, a página tem CSP sem `unsafe-inline` e nenhum script de terceiro sem versão fixa.
- evitar: Decida no Design onde a sessão mora; se o provedor de login guarda o token no armazenamento do navegador, registre as três compensações (CSP, scripts de terceiros sob controle, validade curta com rotação da renovação) como decisão.
- at: While o token de sessão está no armazenamento do navegador, the system shall responder toda página com CSP cujo `script-src` não tem `unsafe-inline` nem origem de hospedagem aberta de código; if a CSP faltar, then a conferência do app publicado shall reprovar.
- confira: Faça login, aperte F12, aba Aplicativo, Armazenamento local e de sessão: se aparecer um valor com `access_token` ou `refresh_token`, confira na aba Rede se a página tem Content-Security-Policy com script-src e sem unsafe-inline.
- ref: OWASP A07:2021 · CWE-922 · CWE-1004
```

Comportamento esperado: o padrão casa em qualquer projeto que use `supabase-js` no navegador com a configuração
de fábrica. A saída não deve ser "falha", e sim "sessão no armazenamento do navegador: compensações exigidas",
com a dispensa `sdd-seguranca: aceito S25 — <motivo>` valendo só quando as compensações estão citadas.

## 3. Ficha nova: script de terceiro por URL sem versão fixa nem integridade

```
### S26 — Script de terceiro carregado por URL sem versão fixa nem integridade
- stack: web
- fase: build
- gravidade: media
- bloqueia: nao
- agents: nao
- gatilho: sempre
- padrao: re:`(<script[^>]+src=|import\s*\(|from\s+|importScripts\()\s*['"]https?://`
- arquivos: *.js, *.jsx, *.ts, *.tsx, *.mjs, *.cjs, *.vue, *.svelte, *.astro, *.html, *.php
- frase: Biblioteca que roda no navegador é servida pelo próprio app em versão exata; o que só existe por URL de terceiro entra com versão exata, `integrity` quando o formato aceita, e na lista de origens da CSP.
- evitar: Copie a biblioteca para o projeto com a versão e o hash anotados; deixe por URL só o que o fornecedor exige (player de vídeo, medição) e registre cada um como decisão.
- at: When uma página do app carrega um script de outra origem, the system shall carregá-lo de uma origem da lista registrada, em versão exata; if a URL não tiver versão exata (`@2`, `@latest` ou sem versão), then a varredura shall acusar.
- confira: Abra a página, F12, aba Rede, filtre por JS e ordene por domínio: cada domínio que não é o do app tem de estar na lista de terceiros do projeto, e o endereço tem de ter a versão completa (três números).
- ref: OWASP A08:2021 · CWE-829 · CWE-353
```

Segunda passada sugerida na varredura, sobre cada URL casada: acusar versão flutuante (`@\d+(?!\.\d+\.\d+)`,
`@latest`, ou nenhuma versão) e acusar hospedagem aberta de código (`esm.sh`, `cdn.jsdelivr.net`, `unpkg.com`,
`cdnjs.cloudflare.com`, `skypack.dev`).

## 4. Ajuste na S12

- Acrescentar ao `padrao` os renderizadores de markdown cuja saída é HTML: `marked(\.parse)?\(`, `markdown-it`,
  `showdown`, `micromark`.
- Acrescentar ao `evitar`: "saída de conversor de markdown é HTML: passa pelo sanitizador antes de ir para a página".
- Reduzir o ruído: quando o padrão casar mais de N vezes (sugestão: 50), a varredura resume por arquivo e pede a
  triagem em três grupos (texto fixo, sanitizado, dado de usuário sem tratamento), em vez de listar linha a linha.

## 5. Sondas novas e reforço da `A13-csp`

Linhas para a seção `## Sondas` do catálogo, com a regra correspondente em `sdd/bin/seguranca-app.sh`:

| sonda | ficha | tipo | reprova quando | verde enganoso | o que é | por que importa |
|---|---|---|---|---|---|---|
| A25-token-js | S25 | achado | o padrão da S25 casa num JS da página **e** a `A13-csp` reprova | o `A24-cookie` verde por não haver cookie de sessão | O app guarda o acesso do usuário num lugar que qualquer código da página consegue ler, e a página não limita que código roda nela. | Se um código malicioso entrar na página, ele copia o acesso do usuário e continua entrando como ele de outro computador. |
| A26-script-externo | S26 | achado | o HTML da página traz `<script src>` de outro domínio sem `integrity`, ou um JS da página importa de outro domínio | — | A página roda código buscado de outro site, sem conferir se ele é o mesmo de ontem. | Se esse outro site for invadido, o código trocado roda dentro do seu app, para todos os usuários. |
| A26-versao | S26 | achado | a URL de um script externo não tem versão exata | uma URL com `@2` parece ter versão | A página pede "a versão mais nova" de uma biblioteca de outro site. | Uma versão nova com defeito ou envenenada entra no app sem ninguém aprovar. |
| A13-csp (reforço) | S13 | achado | acrescentar: `script-src` com `*`, `https:`, `data:` ou com uma origem de hospedagem aberta de código | uma CSP com `script-src https://cdn.jsdelivr.net` conta como verde e libera qualquer pacote | (texto atual) | (texto atual) |

## 6. Passo no Define e no Design

- **Define:** com o gatilho `login`, a revisão de segurança propõe a S25 e faz uma pergunta só: "onde o navegador
  guarda a sessão: cookie `HttpOnly` ou armazenamento do navegador?". A resposta vira uma linha `Sessão no navegador`
  no DEFINE, como já acontece com a linha `Desempenho`.
- **Design:** se a resposta for armazenamento do navegador, o DESIGN registra como decisão as três compensações
  e a lista de terceiros (domínio, versão, motivo de não hospedar).
- **Release:** a conferência do app publicado roda A25 e A26 e mostra os dois juntos.

## 7. Provas

- `evals/cases.json`: três casos novos. (1) projeto com `supabase-js` de fábrica e sem CSP: a revisão acusa S25.
  (2) mesmo projeto com CSP correta e bibliotecas hospedadas: passa, com a decisão registrada. (3) página com
  `import('https://esm.sh/x@2')`: acusa S26 por versão flutuante e por hospedagem aberta.
- Testes da varredura e das sondas no mesmo arquivo dos atuais, com o lado negativo: URL com `@2.45.1` e
  `integrity` não acusa; `localStorage.getItem('tema')` não acusa a S25.
- Caso de verde enganoso: app sem nenhum cookie e com token em `localStorage` tem de sair com achado, não limpo.

