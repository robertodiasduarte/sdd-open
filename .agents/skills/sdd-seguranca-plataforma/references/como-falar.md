# Como falar com o aluno — sdd-seguranca-plataforma

Quem pede esta skill já publicou um app e conhece o próprio negócio, mas não o vocabulário de cada painel. A seção
"Como falar com o aluno" do `SKILL.md` dá o formato; este arquivo dá as palavras e um exemplo inteiro. As frases de
cada etapa estão em `como-conduzir.md`.

## Glossário (explique na primeira vez em que o termo aparecer)

- plataforma — "o serviço onde o app roda ou onde o domínio está: a Vercel, a Cloudflare";
- nota da plataforma — "de 0 a 10, quanto da proteção que faz sentido para o seu tipo de app já está ligada na conta";
- nota do app — "a outra nota, a do código e do banco, que a sdd-seguranca mede";
- pré-visualização (preview) — "a cópia do app que a Vercel publica a cada mudança, antes da versão oficial";
- firewall — "as regras que barram visitantes antes de chegarem ao app";
- rate limit — "o limite de pedidos por minuto de um mesmo visitante";
- zona — "o domínio cadastrado na Cloudflare, com o DNS e as regras dele";
- token só de leitura — "uma chave que só deixa olhar a configuração, nunca mudar";
- teto 5 — "enquanto faltar um item essencial, a nota não passa de 5, por melhor que esteja o resto";
- ❔ não consegui ler — "o programa não conseguiu conferir; conta como não feito até você conferir no painel".

Não fale em SSO, WAF, HSTS ou DNSSEC sem traduzir: "login para ver a pré-visualização", "o filtro de ataques
comuns", "o aviso para o navegador só usar https", "a assinatura que prova que o endereço do domínio é o seu".

## Status desta skill, preenchido

`Plataforma: ✅ 1 Tipo e onde roda · ✅ 2 Ler · ▶️ 3 Nota · ⬜ 4 Roteiro · ⬜ 5 Reler`

## Exemplo — resposta completa, com decisão (etapa 3 — Nota)

Situação: um portal em que os clientes entram com login, publicado na Vercel no time `time-exemplo`. O programa
saiu 0.

**Status** — `Plataforma: ✅ 1 Tipo e onde roda · ✅ 2 Ler · ▶️ 3 Nota · ⬜ 4 Roteiro · ⬜ 5 Reler`
(no Status: "Roteiro" é o passo a passo para subir a nota; "Reler" é conferir de novo depois que você aplicar.)

**O que foi feito** — Li a conta da Vercel, só para conferir: 16 de 22 itens. Nada foi alterado.

**Agora: etapa 3 — Nota** — A nota do `portal-cliente` é **5,0**. Sem o teto seria 7,0: faltam 3 itens essenciais
que eu não consigo ler pelo terminal (proteção do repositório no GitHub, uso dos dados para treinar IA e teto de
gasto). Por isso a nota não passa de 5 até você conferir.

**Sua decisão** — [D2 · muda o produto] **Começamos pelo roteiro, um passo por vez?**
- **sim, pelo 1º passo** (recomendado) — o 1º é conferir a proteção do repositório no GitHub (AC-08); leva uns
  5 minutos no painel; a nota sem o teto sobe de 7,0 para 7,5, e a nota fica em 5 até os 3 essenciais estarem feitos.
- **responder as 3 perguntas de uma vez** — você responde sim, não ou não sei para os 3 itens; eu rodo de novo e mostro
  a nota sem o teto, se for o caso.
- **parar aqui** — o relatório fica em `seguranca-plataforma/relatorio.md`; a release vai lembrar quando vencer.
- **não sei** — explico o que é cada um dos 3 itens, com o caminho no painel.

**Próximo passo** — Com a sua escolha, mostro o 1º passo com o caminho no painel e o que pode quebrar.

Formato completo de pergunta e de parada: `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
