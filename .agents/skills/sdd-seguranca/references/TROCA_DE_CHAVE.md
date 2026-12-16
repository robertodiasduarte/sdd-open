# Troca de chave — a chave vazou ou pode ter vazado

> Para quando uma chave secreta foi para o repositório, para uma conversa, um print ou um arquivo compartilhado.
> Apagar o texto não desfaz: quem já viu continua com ela. Só a troca fecha a porta.

**Nunca cole a chave na conversa com a IA**, nem inteira, nem em parte. Para falar dela, diga o serviço e onde ela estava.

## Antes: alguém de fora pode ter visto?

| Resposta | Ordem |
|---|---|
| **Sim**, ou **não sei** | desligue a chave antiga primeiro, mesmo que o app pare por alguns minutos; depois crie a nova e publique |
| **Não**: ela nunca saiu deste computador (nem push, nem conversa, nem print) | crie a nova, troque em todo lugar, publique e só então desligue a antiga |

## Para qualquer chave

1. **Revogue ou troque a chave** no painel do serviço que a criou (OpenAI, Anthropic, Stripe, GitHub, AWS, Supabase).
2. **Atualize a variável de ambiente** em todo lugar que usa a chave: a hospedagem, as funções de servidor, as
   automações, o `.env` de cada computador. O valor vai no painel ou no `.env`, nunca no código.
3. **Publique de novo.** Muitos serviços só leem a variável quando o app é publicado.
4. **Confira que a antiga parou:** no painel, ela sumiu da lista ou aparece desativada, e o app funciona com a nova.

Depois: olhe no painel do serviço se houve uso ou gasto estranho no período. Se houve, ou se havia dado de cliente
atrás da chave, siga o modo incidente (`references/INCIDENTE.md`, do passo 2 em diante).

A chave continua no histórico do git. Reescrever o histórico é outra decisão, e não substitui a troca.

## Supabase: chave nova, `sb_secret_`

1. No painel do projeto, abra **Settings › API Keys** e crie outra chave secreta.
2. Troque o valor em todo lugar que usa a antiga: hospedagem, Edge Functions, webhooks do banco, automações.
3. Publique de novo e confira que o app funciona.
4. Apague a antiga. **Apagar não tem volta**: com algum lugar ainda na chave antiga, ele para.

Com sinal de que alguém está usando a chave, apague a antiga logo depois de criar a nova, e conserte o que parar.

## Supabase: chave antiga, `service_role`

A `service_role` **não se troca sozinha**. A saída é passar para as chaves novas e desligar as antigas. Atenção:
desligar a `service_role` desliga **também a `anon`**, a chave pública que o app usa no navegador ou no celular.

1. Em **Settings › API Keys**, crie uma chave secreta (`sb_secret_`) e use a chave pública nova (`sb_publishable_`).
2. Troque a `service_role` pela `sb_secret_` nos servidores, e a `anon` pela `sb_publishable_` no app.
3. Publique de novo. App de celular já instalado só muda quando a pessoa atualiza: até lá, ele para ao desligar a `anon`.
4. Ainda em **Settings › API Keys**, desative as chaves antigas (*legacy*).
5. Na tela de chaves do JWT, passe para as chaves de assinatura novas e revogue o segredo antigo. Siga o tempo de
   espera que a página indica, salvo se alguém estiver usando a chave. Quem estiver logado pode ter de entrar de novo.

**Não reative as chaves antigas** depois: reativar traz de volta a chave que vazou.

Confira também: webhooks que mandam a chave no cabeçalho `Authorization`, e Edge Functions que leem
`SUPABASE_SERVICE_ROLE_KEY`.

## Fontes

Documentação do Supabase, lida em 16/12/2026. Os nomes das telas mudam: na dúvida, vale a página oficial.

- https://supabase.com/docs/guides/api/api-keys
- https://supabase.com/docs/guides/security/rotate-leaked-api-keys
- https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys
- https://supabase.com/docs/guides/auth/signing-keys
