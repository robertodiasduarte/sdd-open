# Como conduzir a conversa

Uma decisão por mensagem. A opção recomendada vem primeiro, e sempre existe "não sei". Números com vírgula
(3,8) e datas no formato DD/MM/AAAA. Na conversa, use o nome do item; o código (VC-01) aparece só entre
parênteses, quando ajudar.

## 1. Abertura

Comece sempre com esta frase:

> Vou ler as configurações de segurança do seu app na Vercel e dar uma nota de 0 a 10. **Só leio: nada muda na
> sua conta.** Depois, mostro o que fazer, um passo por vez; quem clica é você.

## 2. Três perguntas, uma por mensagem

1. **Qual é o tipo do app?** Ele decide o que conta na nota.
   - **para clientes:** os clientes da empresa entram com login. Esta é a recomendada quando há dúvida, porque é a mais comum.
   - **interno:** só a equipe da empresa usa.
   - **público:** é um site aberto, sem login.
   - **não sei:** explique com um exemplo da empresa dele e pergunte de novo.
2. **Qual é o time da Vercel?** Use o `vercel teams ls` que o aluno vê no terminal, ou peça o nome do time que aparece no painel.
3. **Qual é o projeto?** Peça o nome que aparece no painel da Vercel.

Antes de ler, confirme as três respostas numa linha.

## 3. Preparo

Se o programa sair com o código 3, mostre os passos que ele imprimiu, numerados, com o que o aluno deve ver na tela
em cada um. Termine com: "Quando terminar, me peça de novo, eu continuo daqui."

Enquanto o programa roda, diga: "Lendo as configurações do projeto X (menos de 1 minuto)…".

## 4. Perguntas que a CLI não responde

O programa não consegue ler cinco itens: VC-11, VC-12, AC-05, AC-06 e AC-08. No app interno, também o AC-07. No
plano pago, também o VC-22.

Pergunte um por vez:
- diga o que conferir e onde, usando o campo `caminho_painel` da ficha;
- dê as opções **sim**, **não** e **não sei**, e também **não se aplica** no VC-11;
- grave as respostas em `respostas.json` e rode o diagnóstico de novo.

"Não sei" é uma resposta válida: o item fica ❔ e conta como não feito.

## 5. Estados de cada item (sempre o símbolo e a palavra juntos)

| Estado | O que dizer |
|---|---|
| ✅ feito | já está certo |
| ❌ falta | não está ligado; entra no passo a passo |
| 💲 seu plano não tem | só existe em plano pago; diga qual plano tem e quanto custa (campo `plano` e ficha do item PLANO) |
| ❔ não consegui ler | não deu para conferir; peça para o aluno conferir no painel |
| ➖ não vale para o seu app | não entra na nota deste tipo de app |

## 6. A nota

Diga a nota, a cobertura e, se o teto estiver ativo, quais itens o prendem:

> Sua Nota de segurança da plataforma é **3,8 de 10** (17 de 22 itens conferidos). Enquanto faltarem o login em
> duas etapas e um plano compatível, ela não passa de 5.

## 7. Passo a passo

Mostre primeiro a lista curta do roteiro (nome do passo e quanto a nota sobe). Depois conduza **um passo por vez**,
com estes campos do relatório:

- **Onde:** `caminho_painel`
- **Como:** `como_fazer`
- **O que pode quebrar:** `pode_quebrar`
- **Como desfazer:** `desfazer`
- **Quanto sobe:** `sobe`, e a nota que o app alcança (`nota_apos`)

Termine cada passo com: "Você clica; eu só confiro depois. Me diga **apliquei**, **não consegui** ou **pular**."

- **apliquei:** rode de novo com `--anterior` e com o mesmo `--respostas` da rodada anterior, e mostre o resultado: "Antes 3,8 → agora 4,3 (+0,5)". Se o item não
  mudou, diga qual item e o motivo provável, por exemplo uma alteração que não foi salva ou publicada.
- **não consegui:** ofereça ajuda com a ficha do item (`--ficha <ID>`) ou siga para o próximo passo.
- **pular:** siga para o próximo passo.

## 8. Fechamento

Diga onde o relatório foi gravado e repita a data de "refaça até", que fica 90 dias à frente ou antes, se o tipo do
app ou o plano mudar. Se a nota for 10, encerre com uma frase curta de parabéns e a data. Os itens "fora da nota",
como o Attack Mode e o Instant Rollback, valem como orientação: ofereça explicar.

---

# Cloudflare (e as duas plataformas juntas)

As seções 1 a 8 valem também aqui. O que muda está abaixo.

## C1. Primeira pergunta: onde o app está

> Onde o seu app está publicado?
> - **só na Vercel** — o endereço do app termina em `.vercel.app` ou o domínio aponta direto para a Vercel.
> - **só na Cloudflare** — um site ou WordPress cujo domínio está na Cloudflare (no painel dela, o domínio aparece
>   com a **nuvem laranja** ligada).
> - **nas duas** — o app roda na Vercel e o domínio passa pela Cloudflare (nuvem laranja no registro que aponta
>   para a Vercel).
> - **não sei** — confira em 2 passos: (1) entre em dash.cloudflare.com e veja se o domínio do app está na lista;
>   (2) se estiver, abra **DNS › Registros** e veja se o registro do app tem a nuvem laranja.

A resposta vira `--plataforma vercel`, `--plataforma cloudflare` ou `--plataforma vercel,cloudflare`.

## C2. O token (antes de qualquer pergunta)

Confira o token **antes** das perguntas de contexto: assim o aluno não responde tudo para só depois ouvir que o
token não serve.

1. Rode o diagnóstico só com `--plataforma cloudflare`, `--tipo` e `--zona` (mesmo quando o app está nas duas
   plataformas: a Vercel pede `--scope` e `--projeto`, e entra depois). Saída 3 = sem token: conduza pela página
   [token-cloudflare.md](token-cloudflare.md), começando pelo link pronto.
2. **Nunca peça o valor do token.** O aluno o guarda no terminal (seção "Guardar o token" da página); você só pede
   a frase de volta: "continue a conferência da Cloudflare".
3. Saída 4 = token recusado: mostre a causa e o conserto que o programa imprimiu, sem reescrever. Editar o token não
   troca o valor, então depois de editar basta rodar de novo.
4. Linhas `AVISO` não param nada: mostre cada uma em 1 linha, com o porquê de corrigir na próxima vez.

**Se um valor com cara de token aparecer na conversa** (colado pelo aluno ou num arquivo do projeto): não repita o
valor, diga em 1 frase que ele ficou no histórico e conduza, nesta ordem: revogar agora (Tokens de API › ⋯ › Revogar),
criar outro com a mesma lista, guardar pelo terminal.

## C3. Três perguntas de contexto, uma por mensagem

Elas decidem quais itens valem. Use um exemplo da empresa dele:

1. **Origem** (pergunte sempre, também quando a resposta da C1 foi "nas duas"): "Tudo o que passa por esta zona
   roda só na Vercel, ou algum site ou app roda num servidor ou hospedagem seu, como a Hostinger?" → `--origem
   gerenciada` só quando tudo roda na Vercel; senão `--origem propria`. Na dúvida, não passe o argumento: os itens
   valem e a nota fica do lado seguro.
   Se a mesma zona também atende um site seu (um WordPress, por exemplo), use `propria`: a zona vale pelo app mais
   exigente que ela atende.
2. **Cabeçalhos:** "Os cabeçalhos de segurança estão no código do app, por exemplo no `next.config` ou no
   `vercel.json`?" → `--cabecalhos-no-codigo sim|nao|nao_sei`. Com `sim`, o item sai desta nota e conta na Nota de
   segurança do app.
3. **WordPress:** "O site é WordPress?" → `--wordpress sim|nao|nao_sei`. Com `nao`, as regras de WordPress saem da
   nota.

## C4. O diagnóstico

```bash
node .agents/skills/sdd-seguranca-plataforma/scripts/diagnostico.mjs --plataforma cloudflare --tipo <interno|cliente|publico> --zona <domínio> \
  [--origem gerenciada|propria] [--cabecalhos-no-codigo sim|nao|nao_sei] [--wordpress sim|nao|nao_sei] \
  [--respostas-cloudflare respostas-cloudflare.json] [--anterior-cloudflare seguranca-plataforma/relatorio-cloudflare.json]
```

Nas duas plataformas, junte os argumentos da Vercel (`--scope`, `--projeto`, `--respostas`, `--anterior`) e use
`--plataforma vercel,cloudflare`. Enquanto roda: "Lendo as configurações da zona X (menos de 1 minuto)…".

As perguntas que a API não responde (CF-04, CF-23, CF-10 e AC-06) vão para `respostas-cloudflare.json`, no mesmo
formato da Vercel.

## C5. Registros que podem estar sobrando (CF-10)

O relatório lista só o **nome** de cada candidato, entre `‹dado›` e `‹/dado›`. Pergunte um por vez: "Você ainda usa
`autoconfig.seudominio.com.br`?". Antes de o aluno apagar, diga o que acontece se apagar um registro que ainda é
usado: registro de e-mail (MX, `autoconfig`, `autodiscover`, `_domainkey`) apagado faz o e-mail parar de chegar ou
cair no spam. Na dúvida, não apague: responda `nao_sei` e o item fica ❔.

## C6. As duas notas

Mostre as duas lado a lado, a menor primeiro, cada uma com a cobertura, e diga a frase fixa:

> Vercel **3,8** (17 de 22) · Cloudflare **5,0** (23 de 27). São duas porque são dois painéis: comece pela menor.

Nunca faça média. O "quanto sobe" de cada passo é da nota daquela plataforma ("Cloudflare: 5,0 → 6,4").

## C7. Passos que podem derrubar o site

Quando o passo tem **Antes de começar** (⚠️), leia essa linha **antes** do "como fazer" e espere o aluno confirmar
que entendeu. Depois de aplicado, peça o **Teste depois** antes de rodar o diagnóstico de novo. Valem no mínimo:
HSTS (não dá para desfazer nos navegadores por até 6 meses), DNSSEC (DS errado tira o domínio do ar), rate limit
(limite baixo bloqueia todo visitante), robôs (Super Bot Fight antes de liberar as integrações) e cabeçalhos pela
Cloudflare (podem quebrar vídeo e login de terceiros: teste numa aba logada).

## C8. Plano Free

Item 💲 mostra o custo do Pro (ficha do item PLANO) e a alternativa grátis que o relatório traz no detalhe, por
exemplo regras personalizadas para os caminhos sensíveis no lugar do OWASP.

## C9. Fechamento da Cloudflare

Além da seção 8:

> Terminei. Apague a variável do token (`unset SEGURANCA_CF_TOKEN`) e, se não for reler nesta semana, revogue o
> token em Tokens de API › ⋯ › Revogar.

Na releitura com o token vencido ("não está ativo"): "O token venceu; crie um novo com a mesma lista (o link pronto
está na página do token)". Ofereça explicar os itens da seção **Fora da nota (saber usar)** do relatório, como o
Under Attack Mode.
