# ESCOPO — F36 Conferência automática do app publicado (`sdd-seguranca`, modo app publicado)

> **Status:** proposta, antes do Brainstorm · **Data:** 2026-11-30 · **Base:** `origin/main` = `4239d6c` (F33 encerrada)
> **Pedido (Roberto, 30/11):** "aprimorar a avaliação de segurança para deixar mais automática, mais fácil, didática e
> mais completa".
> **Origem:** a primeira execução real do modo **app publicado** num projeto privado que usa o Open (seção 2). Do
> privado entram só a forma dos achados e contagens; nenhum nome, domínio ou caminho.

## 1. Problema

A `sdd-seguranca` acompanha bem a frente do Define à publicação: gatilhos no Define, decisão no Design, frases no Build
e, na publicação, a varredura do repositório (`seguranca-varredura.sh`) e a conferência do diff. O ponto fraco é o
**depois do deploy**:

1. **Tudo é feito à mão.** O modo app publicado cobre 5 dos 22 itens (S13 cabeçalhos, S14 CORS, S15 erro vazando, S08
   cadastro aberto, S07 limites) e só dá passos para a pessoa seguir no navegador. A regra da skill proíbe abrir a URL:
   "quem confere é a pessoa, no navegador dela".
2. **A pessoa acaba num site de terceiros, que é generoso demais.** Para o S13, o caminho natural é um verificador
   público de cabeçalhos. No caso real (seção 2), ele deu nota **A** com `Strict-Transport-Security: max-age=0`, que
   **desliga** o HSTS, e com uma `Content-Security-Policy` que só tem `upgrade-insecure-requests`, que não limita
   nenhum script. O verde só significava que os cabeçalhos existiam.
3. **A linha do fecho é fixa e não olha para a frente.** O item 14 da `sdd-release`
   (`references/seguranca.md`, "Fecho") grava `/sdd-seguranca app <URL>` em **toda** ficha. No caso real, o DEFINE já
   dizia "sem login novo, upload, IA, rota pública, HTML do usuário, CORS nem cabeçalhos novos". Assim S13, S14, S08 e
   S07 conferiram o **site inteiro**, não a mudança publicada.
4. **A ficha classificou a linha como bug.** Ela saiu em `## Falta` como `🐛` e repetida em `## Alertas`. Não é defeito:
   é uma conferência, e o 🐛 aumenta a contagem de pendências.
5. **Os itens de banco só são conferidos no repositório.** S01 (tabela sem RLS), S03 (função que qualquer um chama) e
   S04 (arquivo privado com link público) passam pela varredura de texto. Ninguém confere em produção se a chave pública
   lê a tabela de fato. É a falha mais comum de app feito com IA, e hoje só a busca por texto a pega.

## 2. Caso de origem (projeto privado, 29–30/11/2026, anonimizado)

Frente de uma regra de acesso a gravações (Supabase + WordPress), publicada com a trilha completa. A segurança rodou
em todas as fases:

| Fase | O que aconteceu |
|---|---|
| Define | 2 aplicados (S03, S06) viraram 1 AT; S02 já coberto por outro AT; demais "não se aplicam" com o motivo |
| Design | seção `## Segurança` com o revoke e grant de 8 funções novas e o id do aluno vindo só da sessão |
| Release 0a | varredura com só avisos antigos (`já existia`) e 1 dispensa na linha para o S03 |
| Fecho | a linha fixa `/sdd-seguranca app <URL>`, gravada como `🐛` em `## Falta` e repetida em `## Alertas` |

A pessoa rodou o modo app publicado à mão no dia seguinte:

| Item | Como conferiu | Resultado |
|---|---|---|
| S13 | verificador público de cabeçalhos | nota A, com aviso só "max-age pequeno"; a leitura direta mostrou `max-age=0` e CSP sem restrição de script |
| S14 | passos da skill | ✅ |
| S15 | rota inexistente no navegador | ✅ sem vazamento; **achado de UX**: "Tentar novamente" para uma turma que não existe |
| S08 | janela privada na página de cadastro | em andamento quando o escopo foi escrito |
| S07 | pedir troca de senha 10 vezes | não feito |

Leitura direta dos cabeçalhos com um `curl` comum (GET, sem cache-buster), em 1 requisição:

| Cabeçalho | Valor | Leitura |
|---|---|---|
| Strict-Transport-Security | `max-age=0` | 🔴 HSTS desligado na prática |
| Content-Security-Policy | `upgrade-insecure-requests` | 🟡 presente, mas não limita scripts |
| X-Frame-Options | `SAMEORIGIN` | ✅ |
| X-Content-Type-Options | `nosniff` | ✅ |
| Referrer-Policy | `strict-origin-when-cross-origin` | ✅ |
| Permissions-Policy | `camera=(), microphone=(), geolocation=()` | ✅ |
| http → https | 301 | ✅ |

**Lição:** o que a pessoa fez à mão em 4 passos, com uma ferramenta de terceiros que aprovou um erro, um script faz em
segundos e com regra mais rígida.

## 3. O que já existe e serve de fonte

O projeto privado tem uma **ferramenta de auditoria de segurança** para apps de terceiros (uma função de servidor da
plataforma, fora do Open). Ela já automatiza o que falta aqui, com cerca de 34 regras de verificação em 7 categorias:

| Categoria | Regras (nomes genéricos) | Relação com o catálogo |
|---|---|---|
| Cabeçalhos | HSTS ausente ou curto (< 180 dias), CSP ausente ou fraca (`unsafe-inline` sem nonce nem hash), moldura, `nosniff`, Referrer-Policy, versão do servidor exposta, cookie sem Secure/HttpOnly | S13 (+ ficha nova de cookie) |
| CORS | origem refletida com credenciais; CORS informativo | S14 |
| Segredos | chave secreta no JS da página, chave de serviço exposta, sourcemap público, arquivo exposto (`.env`, `.git`), rotas públicas, `security.txt` | S11, S15 (+ ficha nova de arquivo exposto) |
| Supabase | tabela legível com a chave pública, funções expostas, bucket público, configuração de cadastro, arquivo de storage aberto | S01, S03, S04, S08 ao vivo |
| Firebase | banco aberto | fora da stack do catálogo hoje |
| Bibliotecas | biblioteca com vulnerabilidade conhecida (base pública de vulnerabilidades + probabilidade de exploração) | S19 |
| Domínio | SPF, DMARC, CAA, subdomínios, nota de um observatório público | fora do catálogo hoje |

Ela também tem duas coisas que o Open não tem:

- **Uma camada didática pura**, sem modelo: o texto de cada achado vem de uma tabela, com a procedência ("medido por
  nós" ou "do relatório enviado").
- **Uma guarda contra SSRF**, que impede usar a ferramenta como proxy para a rede interna. Num script local, que roda
  na máquina de quem é dono do app, essa guarda vira o slot de domínio permitido (D9).

## 4. Decisões

### 4.1 Tomadas

| # | Decisão | Quem · quando | Por quê |
|---|---|---|---|
| R1 | **Levar as regras para Python no Open, sem chamar a função da plataforma privada.** | Roberto · 30/11 | O Open é público e precisa funcionar para quem não tem conta na plataforma, sem rede além do próprio app. Custo aceito: duas implementações; mitigação em D11. |
| R2 | A F36 é frente própria, não fatia da F35 (smoke com Playwright). | proposta deste escopo | O smoke confere a tela; esta frente confere o que qualquer visitante recebe por HTTP, sem navegador. Elas se tocam só no ponto em que a `sdd-release` as chama. |

### 4.2 Abertas (para o Brainstorm)

| # | Pergunta | Recomendação inicial |
|---|---|---|
| D1 | Nome e forma do script: `sdd/bin/seguranca-app.sh <URL>` (bash com Python embutido, como a varredura) ou `.py` | seguir o padrão da `seguranca-varredura.sh` |
| D2 | **Mudar a regra "a skill não abre a URL"** para "lê o que qualquer visitante vê, só do domínio do projeto; a pessoa assina" | sim: GET, HEAD e OPTIONS passivos; nada que grave, envie e-mail ou faça login |
| D3 | S07 (limites) com teste ativo: opcional com OK explícito, ou continua à mão | continua à mão na S1–S3; S4 avalia teste opcional sem efeito colateral (nunca troca de senha real) |
| D4 | Consultas a terceiros (base de vulnerabilidades, observatório, DNS público): entram? | só com opção explícita (`--terceiros`); o padrão é falar só com o app |
| D5 | Linha do fecho condicional ao gatilho do DEFINE (`rota-publica`, `login`, `upload`, cabeçalho, CORS); sem gatilho, `N.A.` | sim |
| D6 | Fichas novas no catálogo (S23+): cookie inseguro, arquivo exposto (`.env`/`.git`), domínio de e-mail (SPF/DMARC) | cookie e arquivo exposto sim; domínio de e-mail avaliar (não é falha do app) |
| D7 | Fonte única das regras: um campo novo na ficha (`sonda`) quebra o contrato "exatamente 13 linhas" do catálogo | discutir: campo novo **ou** uma tabela de sondas separada que cite o Snn |
| D8 | Nota A a F, mais rígida que a de verificadores públicos, com o motivo de cada degrau | sim, derivada das gravidades do catálogo (nunca de modelo) |
| D9 | Slot `security.app_url` (e domínios permitidos) no `sdd/config.yaml`; URL fora do slot recusa | sim; substitui a guarda de SSRF da ferramenta de origem |
| D10 | Rodada periódica do site inteiro (Action semanal ou cron) separada da frente, com comparação com a rodada anterior | S4; tira o "site inteiro" de cima de cada frente |
| D11 | Como evitar a divergência entre as duas implementações | casos de teste compartilhados: respostas HTTP gravadas (cabeçalhos + corpo) com o veredito esperado, usadas nos testes dos dois lados |
| D12 | O que a `sdd-release` faz com o resultado: aviso na ficha (exit 1) ou também parada (exit 2 em item `bloqueia: sim`) | aviso; parada só para chave secreta exposta no JS (S11), que já é incidente |

## 5. Fatias propostas

**S1 — automático e na hora certa**
- `seguranca-app` com S13 (HSTS ≥ 180 dias, CSP que limita script, moldura, `nosniff`, Referrer-Policy, cookies),
  S14 (`Origin` falso e reflexo com credenciais) e S15 (rota inexistente sem rastro de pilha, SQL ou caminho; `.map`
  não baixável).
- Evidência em `sdd/reports/evidence/{F}/APP_PUBLICADO.md`; exit 0, 1 ou 2.
- A `sdd-release` roda o script depois do deploy, ao lado do smoke, fora do bloco do OK, porque só lê.
- Fecho condicional (D5), nunca `🐛`, sem duplicar entre `Falta` e `Alertas`.
- Regra da skill reescrita (D2) e slot (D9).

**S2 — mais completo: o banco visto de fora**
- Com a chave pública que a própria página carrega: S01 (tabela legível), S03 (função exposta), S04 (bucket público)
  e S08 (configuração pública de autenticação: cadastro aberto, e-mail sem confirmação).
- Na stack web sem Supabase, S08 por GET na página de cadastro.
- Fichas novas do catálogo (D6, D7).

**S3 — didático**
- Cada achado em 4 linhas, vindas do catálogo: o que é, o risco **neste app**, como consertar e como provar.
- Seção "verde enganoso": o que um verificador público aprovaria e esta conferência não aprova.
- Nota A a F (D8) e comparação com a rodada anterior.
- Para a pessoa, só o que sobra à mão (S07 e a tela do S08), em passos numerados.

**S4 — contínuo**
- Rodada periódica do site (D10).
- S07 ativo opcional (D3).
- Consultas a terceiros opcionais (D4).

## 6. Critérios de pronto (rascunho para o Define)

| # | Critério | Como provar |
|---|---|---|
| A1 | HSTS `max-age=0` e CSP só com `upgrade-insecure-requests` saem como achado, com a gravidade do catálogo | resposta HTTP gravada do caso de origem (cabeçalhos copiados, sem domínio) |
| A2 | Um app com todos os cabeçalhos corretos sai com exit 0 | servidor local de teste |
| A3 | `Origin` falso refletido com `Access-Control-Allow-Credentials: true` sai como achado do S14 | servidor local de teste |
| A4 | Rota inexistente com rastro de pilha sai como achado do S15; sem rastro, não | servidor local de teste |
| A5 | URL fora de `security.app_url` é recusada sem nenhuma requisição | teste sem rede |
| A6 | O script nunca faz POST, PUT, PATCH ou DELETE | teste que intercepta as requisições |
| A7 | A `sdd-release` grava `APP_PUBLICADO.md` depois do deploy sem pedir OK novo | ensaio da release |
| A8 | Ficha de frente sem gatilho no DEFINE sai com `N.A.` no lugar da linha fixa; nenhuma ficha sai com `🐛` para a conferência | `handoff-lint` + teste da ficha |
| A9 | S2: tabela legível com a chave pública sai como achado do S01 em produção, além da varredura do repositório | Supabase local de teste |
| A10 | Os casos de `evals/cases.json` da skill cobrem o modo app publicado automático | rodada dos evals |

## 7. Fora do escopo

- Teste de intrusão ativo, força bruta, varredura de portas ou de outros hosts.
- Chamar a ferramenta da plataforma privada (R1).
- Corrigir o HSTS do projeto de origem: é correção no painel do host desse projeto e vai pela fila dele.
- O achado de UX do S15 (mensagem de "tente de novo" para recurso inexistente): é do projeto de origem.

## 8. Ordem

Entra no `sdd/ROADMAP.md` depois da F34 e da F35, pela `roadmap-gravar.sh`, com OK. A S1 é pequena e independente:
pode ir antes da F35 se a fila permitir.
