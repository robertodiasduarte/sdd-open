# BRAINSTORM: F36 Conferência automática do app publicado

> Sessão exploratória sobre `sdd/features/ESCOPO_F36_SEGURANCA_APP.md`, antes do Define.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Date** | 2026-11-30 |
| **Author** | brainstorm-agent (com Roberto) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** "aprimorar a avaliação de segurança para deixar mais automática, mais fácil, didática e mais completa",
no modo **app publicado** da `sdd-seguranca` (escopo, seção 1). R1 já tomada: as regras vão para Python no Open, sem
chamar a ferramenta da plataforma privada.

**Context Gathered:**
- O modo app publicado é todo à mão e cobre S13, S14, S15, S08 e S07; a skill proíbe abrir a URL
  (`.agents/skills/sdd-seguranca/SKILL.md`, "Modo app publicado" e "Por que cada regra existe").
- A linha fixa `/sdd-seguranca app <URL>` vai para os alertas **por regra**, não por engano do agente:
  `.agents/skills/sdd-release/SKILL.md:340` manda pô-la entre os alertas, e `tests/test_f18_f20_textos.py:92` fixa o texto.
- O leitor do catálogo (`sdd/bin/seguranca-varredura.sh:213-218`) só lê fichas dentro de `## Itens`; outra seção `## …`
  desliga a leitura e só quebra se tiver `### Snn`. Uma seção `## Sondas` cabe sem mudar o contrato de 13 linhas.
- A varredura promete "só lê, sem rede" e roda antes do OK (0a, item 10); a regra "a única parada possível depois do
  deploy é o smoke vermelho" está na `sdd-release`.
- O slot `security:` do `sdd/config.example.yaml` tem hoje `stack` e `max_warnings`.

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/seguranca-app.sh` (novo), catálogo, `sdd-seguranca/SKILL.md`, `sdd-release` (SKILL e `references/seguranca.md`), `sdd/config.example.yaml`, `tests/` | script irmão da varredura, mesmo padrão |
| Relevant KB Domains | N/A | — |
| IaC Patterns | N/A | só leitura HTTP; teste com servidor local (`http.server`) |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | D2 — a skill passa a ler a URL publicada? | **Sim**, só GET/HEAD/OPTIONS, só os domínios do slot, com teto de requisições; a release roda sozinha depois do deploy; a pessoa decide sobre cada achado | a regra "a skill não acessa a URL" é reescrita; "só o domínio" vira **lista de domínios** (a S2 fala com o servidor do banco, de outro domínio) |
| 2 | D7 — onde moram as regras de sonda? | **Seção `## Sondas` no próprio catálogo**, uma linha por sonda citando o Snn | contrato de 13 linhas intacto; o catálogo passa a ter dois leitores; a lógica de julgar fica em Python |
| 3 | Relatório num repositório que pode ser público | **Gravar no repositório, mascarando o sensível** | nunca valor de cookie, corpo de resposta, chave (só os 4 últimos caracteres) ou linha de tabela |
| 4 | O que entra na 1ª versão | **S1 + núcleo da S3**; a S2 vem na versão seguinte da mesma frente | ver YAGNI |
| 5 | Itens no limite (S11 no JS, arquivo exposto, cookie) | **Os três**, com exit 2 só para chave secreta no JS | fichas novas S23 e S24; segunda parada depois do deploy na release |
| 6 | Chamar um verificador público de cabeçalhos ou reproduzir o que ele faz? | **Reproduzir tudo o que ele confere, sem chamá-lo, com escala A+ a F, mas por valor**; o relatório mostra lado a lado a nota "por presença" (o que um verificador público daria, calculada por nós) e a nossa | sondas a mais: COOP/COEP/CORP (informativos), `X-Powered-By` (S15), `X-XSS-Protection` obsoleto (aviso de limpeza); o verificador é citado só como "verificador público de cabeçalhos", sem nome nem endereço |

**Minimum Questions:** 3 ✅

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório lê `APP_PUBLICADO.md`. Ele grava só nome e valor dos cabeçalhos de segurança, status HTTP e a forma do achado; nunca valor de cookie, corpo, chave (mascarada, 4 últimos caracteres) nem linha de tabela |
| Quem pode mudar? | Ninguém pelo script: não grava nada em produção. A lista de domínios só muda por commit no `sdd/config.yaml` |
| Quanto alguém pode pedir? | Até 30 requisições por rodada, uma por vez, 10 s cada; nunca login, cadastro, troca de senha nem e-mail (S07 continua à mão) |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | escopo, seção 2 (cabeçalhos do caso de origem, sem domínio) | 1 | HSTS `max-age=0`, CSP só `upgrade-insecure-requests`, demais corretos, http→https 301 |
| Output examples | a escrever no Build: respostas sintéticas | 6–8 | app certo (exit 0), HSTS desligado, CSP vazia, CORS refletido com credenciais, rastro de pilha no 404, `.map` baixável, `/.env` exposto, chave no JS |
| Ground truth | veredito esperado de cada caso | 6–8 | escrito junto do caso |
| Related code | `sdd/bin/seguranca-varredura.sh`, `tests/test_seguranca_varredura.py`, `tests/test_seguranca_catalogo.py` | 3 | padrão de script, de teste e de leitura do catálogo |

**How samples will be used:**

- Respostas servidas por um servidor local nos testes do script (A1–A6).
- D11: Roberto roda a ferramenta privada contra os mesmos casos, **fora do repositório**; no Open entra só a contagem de
  divergências.

---

## Approaches Explored

### Approach A: script irmão `sdd/bin/seguranca-app.sh` ⭐ Recommended

**Description:** bash com Python embutido, igual à varredura (`lib/python.sh`, Python 3.9 stdlib, exits 0/1/2/64), com
leitura própria das fichas e da seção `## Sondas`.

**Pros:**
- A varredura continua "sem rede" e intocada; a release chama cada script num ponto diferente.
- Mesmo padrão de uso, de Windows e de teste dos outros scripts de `sdd/bin/`.

**Cons:**
- Segundo leitor do catálogo (~40 linhas duplicadas); mitigado por teste que exige as mesmas fichas e gravidades nos dois.

**Why Recommended:** menos risco para um portão de publicação que já funciona e tem testes.

---

### Approach B: modo `--app <URL>` dentro da varredura

**Pros:** reaproveita a leitura do catálogo.

**Cons:** quebra a promessa "sem rede" de um script que roda antes do OK; arquivo de ~650 para ~1.100 linhas; o exit 2
ganha dois sentidos.

---

### Approach C: módulo Python compartilhado em `sdd/bin/lib/`

**Pros:** código mais limpo, leitura única do catálogo.

**Cons:** mexe na varredura e cria o primeiro módulo Python da `lib/`, que `init` e `sync` teriam de passar a copiar. Vale
como refatoração se aparecer um terceiro leitor.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-11-30 |
| **Reasoning** | não arriscar a varredura que já protege a publicação |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | D2: a skill lê a URL publicada; só GET/HEAD/OPTIONS, domínios do slot, ≤ 30 requisições, sem cookie, login ou formulário, sem seguir redirecionamento para fora da lista | só automático tira a pessoa do verificador público que aprovou o HSTS desligado | comando entregue mas nunca rodado; continuar à mão |
| 2 | D7: seção `## Sondas` no catálogo | fonte única, contrato de 13 linhas intacto | campo `sonda` na ficha; arquivo separado |
| 3 | D9: slots `security.app_url` e `security.app_dominios`; URL fora da lista sai 64 sem nenhuma requisição | substitui a guarda de SSRF da ferramenta de origem | aceitar qualquer URL |
| 4 | D5: fecho por gatilho do DEFINE (`rota-publica`, `login`): com gatilho, achados como pendência e o que sobra à mão em passos; sem gatilho, 1 linha informativa ("site: nota X, N avisos, não vêm desta frente"); slot vazio, 1 linha ℹ️; nunca 🐛, nunca repetido em `## Alertas` | a linha fixa conferia o site inteiro e contava como bug | linha fixa em toda ficha |
| 5 | O script roda em **toda** publicação com slot preenchido, depois do deploy, ao lado do smoke, fora do bloco do OK | barato, só lê, e pega mudança do painel do host que nenhum diff mostra | rodar só com gatilho |
| 6 | D12: exit 1 = aviso na ficha; exit 2 só para chave secreta no JS servido (S11, `bloqueia: sim`); a release passa a ter **duas** paradas depois do deploy e abre o modo incidente, sem reverter o deploy | a chave já foi servida: é incidente, e voltar a versão não a desvaza | chave no JS como aviso |
| 7 | D8: nota **A+ a F**, julgada **pelo valor** (HSTS ≥ 180 dias, CSP que limita script…) e derivada das gravidades do catálogo, com o motivo de cada degrau; A+ exige todos os cabeçalhos com valor correto e nenhum aviso. Ao lado, a nota "por presença" que um verificador público daria, calculada localmente pela mesma leitura, para mostrar o verde enganoso (caso de origem: A por presença, C pela nossa) | o "A" público era só "os cabeçalhos existem"; reproduzir o que ele confere, sem chamá-lo, dá a mesma cobertura com regra mais rígida | chamar o verificador público; escala A–F sem a coluna por presença |
| 8 | D6: fichas novas S23 (arquivo exposto: `/.env`, `/.git/HEAD`) e S24 (cookie sem Secure/HttpOnly), no contrato de 13 linhas, `padrao: só à mão`, `bloqueia: nao` | falhas que um visitante explora sem esforço | deixar para a S2 |
| 9 | Relatório `sdd/reports/evidence/{F}/APP_PUBLICADO.md` no repositório, com o sensível mascarado | a prova fica junto da versão | só resumo; fora do git |
| 10 | Didática (núcleo da S3): cada achado em 4 linhas (o que é · risco neste app · como consertar ← `evitar` · como provar ← `confira`), seção "verde enganoso", passos à mão só para o que sobra (S07, tela do S08) | o texto vem do catálogo, sem modelo | texto gerado por modelo |
| 11 | D1: abordagem A | ver acima | B, C |
| 12 | D3: S07 continua à mão | teste ativo tem efeito colateral | teste ativo |
| 13 | D4: sem consultas a terceiros | o script fala só com o app | `--terceiros` agora |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| S2: S01, S03, S04, S08 vistos de fora com a chave pública | precisa de Supabase local para o teste (A9) | Sim — versão seguinte **desta** frente |
| Comparação com a rodada anterior | só faz sentido com rodada periódica | Sim — S4 |
| Rodada periódica do site (D10) | o automático por frente vem antes | Sim — S4 |
| S07 com teste ativo (D3) | efeito colateral | Avaliar — S4 |
| Consultas a terceiros: vulnerabilidades, observatório, SPF/DMARC/CAA (D4) | o script fala só com o app | Sim — S4, com `--terceiros` |
| Ficha de domínio de e-mail (D6) | não é falha do app | Avaliar |
| Chamar qualquer verificador público de cabeçalhos | reproduzido localmente (decisão 7); a regra é falar só com o app | Não |
| Firebase, `security.txt`, lista de rotas públicas | fora da stack do catálogo ou só informativo | Não previsto |
| Módulo Python compartilhado do catálogo (abordagem C) | mexe na varredura sem necessidade agora | Sim — se surgir um terceiro leitor |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1 — o script (slot, métodos, teto, sondas, relatório, saídas, testes) | ✅ | confirmado | Não |
| Bloco 2 — release, ficha, segunda parada, skill, catálogo, conferência fora do Open | ✅ | confirmado, inclusive a segunda parada | Não |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A conferência do app publicado é toda à mão, depende de verificadores públicos generosos (nota A com HSTS desligado) e
entra em toda ficha como uma linha fixa marcada como bug, sem olhar se a frente mudou algo exposto.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem publica um app com o SDD Open (em geral sem experiência de segurança) | não sabe ler cabeçalhos; confia no "A" de um site de terceiros; não sabe o que fazer com a linha fixa |
| Quem mantém a frente (ficha) | pendência 🐛 que não é defeito e que repete o site inteiro em toda frente |

### Success Criteria (Draft)
- [ ] A1: HSTS `max-age=0` e CSP só com `upgrade-insecure-requests` saem como achado do S13, com a gravidade do catálogo (resposta do caso de origem, sem domínio).
- [ ] A2: app com todos os cabeçalhos corretos sai com exit 0 (servidor local).
- [ ] A3: `Origin` falso refletido com `Access-Control-Allow-Credentials: true` sai como achado do S14.
- [ ] A4: rota inexistente com rastro de pilha sai como achado do S15; sem rastro, não. `.map` baixável sai como achado do S15.
- [ ] A5: URL fora de `security.app_url`/`security.app_dominios` sai 64 sem nenhuma requisição; redirecionamento para fora da lista não é seguido.
- [ ] A6: o script nunca usa método além de GET, HEAD e OPTIONS e nunca passa de 30 requisições.
- [ ] A7: a `sdd-release` grava `APP_PUBLICADO.md` depois do deploy, sem OK novo; exit 2 (chave no JS) para e aponta o modo incidente.
- [ ] A8: frente sem gatilho sai com a linha informativa (ou ℹ️ com slot vazio) no lugar da linha fixa; nenhuma ficha sai com 🐛 para a conferência; nada repetido em `## Alertas`.
- [ ] A9′: chave secreta (expressão do S11) num JS servido sai como exit 2, mascarada; `/.env` servido sai como S23; `Set-Cookie` sem Secure/HttpOnly sai como S24.
- [ ] A10: `evals/cases.json` da skill cobre o modo app publicado automático.
- [ ] A11: o relatório nunca contém valor de cookie, corpo de resposta nem chave inteira (teste com marcador no corpo e no cookie).
- [ ] A12: a varredura e o script novo leem as mesmas fichas, com a mesma gravidade; toda sonda cita um Snn existente (senão 64).
- [ ] A13: o relatório traz nota A+–F (pelo valor) com o motivo, 4 linhas por achado e a seção "verde enganoso".
- [ ] A14: o relatório mostra, ao lado da nossa, a nota "por presença" de um verificador público, calculada localmente; no caso de origem, presença dá A e a nossa não passa de C.
- [ ] A15: a conferência cobre tudo o que um verificador público de cabeçalhos confere: os 6 cabeçalhos, `Server`/`X-Powered-By`, `Access-Control-Allow-Origin: *`, flags de `Set-Cookie`, COOP/COEP/CORP (informativo) e `X-XSS-Protection` (obsoleto), seguindo redirecionamento só dentro dos domínios do slot.

### Constraints Identified
- Repositório público: do projeto privado só a forma dos achados e contagens; regras reescritas a partir do comportamento.
- O verificador público de cabeçalhos é citado só de forma genérica (sem nome nem endereço); o que ele confere é reproduzido pelo comportamento observável, nunca chamado.
- bash 3.2 + Python 3.9 stdlib; Windows pela `lib/python.sh`.
- A varredura continua sem rede e sem mudança de comportamento.
- Catálogo: fichas em exatamente 13 linhas; S23 e S24 seguem o contrato; `## Sondas` fora de `## Itens`.

### Out of Scope (Confirmed)
- A S2 nesta versão (vem na seguinte da mesma frente); toda a S4.
- Teste de intrusão ativo, força bruta, varredura de portas ou de outros hosts.
- Chamar a ferramenta da plataforma privada (R1).
- Corrigir o HSTS ou a UX do projeto de origem.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 6 (+ perfil de risco) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 9 |
| Validations Completed | 2 |
| Duration | 1 sessão |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F36_SEGURANCA_APP.md` — antes, registrar a F36 no `sdd/ROADMAP.md`
pela `roadmap-gravar.sh`, com OK.
