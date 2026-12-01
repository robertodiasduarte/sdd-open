# BRAINSTORM: F36 Conferência automática do app publicado — S2 (o banco visto de fora)

> Sessão exploratória da **S2** sobre `sdd/archive/F36_SEGURANCA_APP/ESCOPO_F36_SEGURANCA_APP.md` (seção 5, "S2 — mais
> completo"; critério A9), partindo do que a S1 entregou na `v2.35.0`. As decisões da S1 (brainstorm, DEFINE 1.3,
> DESIGN 1.1, em `sdd/archive/F36_SEGURANCA_APP/`) não são reabertas.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP (slice s2) |
| **Date** | 2026-12-01 |
| **Author** | brainstorm-agent (com Roberto) |
| **Status** | Ready for Define |

---

## Initial Idea

**Raw Input:** "o banco visto de fora": com a chave pública que a própria página publicada carrega, ver de fora, só
lendo, S01 (tabela legível), S03 (função exposta), S04 (bucket público) e S08 (configuração pública de autenticação);
sem Supabase, S08 por GET na página de cadastro. O servidor do banco entra pela lista `security.app_dominios`, nunca
fora dela. Continua passivo: só GET/HEAD/OPTIONS, teto de requisições, nenhuma escrita, nenhuma chave de serviço.

**Context Gathered:**
- `sdd/bin/seguranca-app.sh` (S1, ~800 linhas): cliente HTTP passivo com teto de 30 requisições, redirecionamento à mão
  só dentro da lista, máscara única (`escrever_valor`), nota A+–F, `--ficha`/`--commit`, exits 0/1/2/3/64. O
  `conferir()` já lê o HTML e os JS dos domínios do slot e procura a chave do S11: achar o endereço do banco e a chave
  pública cabe no mesmo laço.
- Catálogo: S01, S03 e S04 têm `stack: supabase`; S08 tem `stack: web` e `padrao: só à mão`. S01 é `bloqueia: sim`.
  A seção `## Sondas` tem 19 linhas (S11, S13, S14, S15, S23, S24) e exige linha **e** regra no script.
- O Supabase oferece 3 leituras sem efeito: a configuração de login (`/auth/v1/settings`: cadastro aberto, confirmação
  de e-mail), HEAD com contagem numa tabela (só o número de linhas, sem dado) e a lista da raiz (`/rest/v1/`), que mostra
  as tabelas e funções que o papel alcança (o acesso dela pela chave pública vem sendo fechado em projetos novos:
  confirmar no Supabase local).
- Chamar uma função pela API **executa** a função, mesmo num GET: a S03 não pode chamar.
- Ambiente: CLI do Supabase 2.100.1 instalado; Docker parado nesta máquina no dia do brainstorm (o A9 depende dele).
- Pendências da ficha: `sdd-define` passo 12 sem a linha `(segurança) gatilhos:`; evals `app-publicado-automatico` e
  `app-publicado-slot-vazio` não executados; revisão externa dos consertos da rodada 4 e do raio de impacto da S1
  dispensada na S1 (D4).

**Technical Context Observed (for Define):**

| Aspect | Observation | Implication |
|--------|-------------|-------------|
| Likely Location | `sdd/bin/seguranca-app.sh` (bloco novo no `conferir()`), `## Sondas` do catálogo, `sdd-seguranca`, `sdd-release` (fecho), `sdd-define` (passo 12) e `web/MODO_WEB.md`, `sdd/config.example.yaml` (comentário), `tests/test_f36_seguranca_app.py`, `evals/cases.json` da skill | mesmo script, mesmo padrão |
| Relevant KB Domains | N/A | — |
| IaC Patterns | Supabase local (`supabase start`) só na prova à parte | a suíte não depende de Docker |

---

## Discovery Questions & Answers

| # | Question | Answer | Impact |
|---|----------|--------|--------|
| 1 | S03: o script chama a função ou só confere a exposição? | **Só confere a exposição, sem chamar.** Sem a lista do banco, a S03 sai "não conferido" com o motivo | nenhuma função roda em produção; a S03 depende da lista da raiz |
| 2 | De onde vêm os nomes de tabelas, funções e buckets? | **Das duas fontes juntas:** lista da raiz quando aberta + nomes no JS (`.from(`, `.rpc(`, `.storage.from(`); sem a lista, o relatório avisa que a cobertura é parcial | não depende de como o Supabase trata a lista; pega a tabela esquecida quando a lista está aberta |
| 3 | Como a S2 é testada? | **Imitação do Supabase no servidor local da suíte (3 sistemas) + Supabase local como prova à parte**, que pula sem Docker e roda uma vez no Build como evidência do A9; a prova confirma também que a imitação responde como o real | suíte leve e portátil; A9 provado com o banco real |
| 4 | Quais pendências da ficha entram? | **As duas:** passo 12 da `sdd-define` (com `web/MODO_WEB.md`) e os evals, reescritos para a S2 e rodados em contexto novo | versão nova da `sdd-define`; evals provam também o modo novo |
| 5 | Amostra (Roberto delegou: "avalie, recomende") | **(c) só o dado verificado:** Supabase local com o resultado conhecido; forma e configuração do projeto privado ficam na D11, fora do Open | prova reproduzível por qualquer um; nada do privado entra |

**Minimum Questions:** 3 ✅

---

## Perfil de risco

| Pergunta | Resposta |
|---|---|
| Quem pode ver? | Quem lê o repositório lê `APP_PUBLICADO.md`. A chave pública sai só com os 4 últimos caracteres; nenhuma linha de tabela é gravada. **Nome de tabela, função ou bucket aberto sai sempre no terminal e no arquivo só quando o repositório é privado**; em repositório público (ou quando não dá para saber), o arquivo grava só a contagem por ficha ("S01: 2 tabelas legíveis"), para não publicar o mapa da falha antes do conserto |
| Quem pode mudar? | Ninguém pelo script: nenhuma escrita, nenhuma função chamada, nenhuma chave de serviço usada (chave de serviço achada no JS é o S11 de hoje: saída 2). A lista de domínios só muda por commit |
| Quanto alguém pode pedir? | Teto de 30 requisições por rodada, só GET/HEAD/OPTIONS, uma por vez, 10 s cada; **até 10 delas para o banco**, o resto vira "não conferido: N" |

---

## Sample Data Inventory

| Type | Location | Count | Notes |
|------|----------|-------|-------|
| Input files | Supabase local montado no teste (migração e seed do teste) | 1 banco | 1 tabela aberta e 1 fechada; 1 função liberada para `anon` e 1 revogada; 1 bucket público e 1 privado; cadastro aberto sem confirmação de e-mail |
| Output examples | respostas imitadas no servidor da suíte | ~8 | configuração de login (aberto/fechado, com e sem confirmação), contagem > 0 e = 0 e recusada, lista da raiz aberta e fechada, lista de buckets |
| Ground truth | veredito do Supabase local | 8 | exatamente os 4 achados plantados e nenhum dos 4 casos certos |
| Related code | `sdd/bin/seguranca-app.sh`, `tests/test_f36_seguranca_app.py` | 2 | cliente HTTP, máscara, servidor de teste e chaves montadas em tempo de execução |

**How samples will be used:**
- A imitação serve os testes da suíte (todos os ATs da S2) nos três sistemas.
- O Supabase local é a prova do A9; a chave dele sai de `supabase status` em tempo de execução, nunca literal no
  repositório, e aparece mascarada nos logs (inclusive de sabotagem).
- D11 continua fora do Open: Roberto roda a ferramenta privada e registra só a contagem de divergências.

---

## Approaches Explored

### Approach A: estender o `seguranca-app.sh` ⭐ Recommended

**Description:** a S2 vira um bloco depois da leitura dos JS no `conferir()`, usando o mesmo cliente HTTP (teto,
lista de domínios, redirecionamento à mão), a mesma máscara e o mesmo relatório; 4 linhas novas em `## Sondas`.

**Pros:**
- Um relatório, uma nota, uma chamada na release.
- As guardas revisadas em 4 rodadas e as 7 sabotagens da S1 valem também para o banco.

**Cons:**
- O script passa de ~800 para ~1.000 linhas.

**Why Recommended:** o que é delicado é o cliente HTTP; não vale ter dois.

---

### Approach B: script irmão `seguranca-banco.sh`

**Pros:** separa o banco.

**Cons:** copia as guardas do cliente HTTP; dois relatórios e duas notas; a release teria de chamar e juntar os dois.

---

### Approach C: módulo Python compartilhado em `sdd/bin/lib/`

**Pros:** código único.

**Cons:** na S1 ficou para quando aparecer um terceiro leitor do catálogo; mexe na varredura e no que `init`/`sync`
copiam.

---

## Selected Approach

| Attribute | Value |
|-----------|-------|
| **Chosen** | Approach A |
| **User Confirmation** | 2026-12-01 |
| **Reasoning** | uma só implementação das guardas do cliente HTTP |

---

## Key Decisions Made

| # | Decision | Rationale | Alternative Rejected |
|---|----------|-----------|----------------------|
| 1 | Descoberta: endereço do Supabase e chave pública (token com papel `anon` ou `sb_publishable_`) procurados no HTML e nos JS já lidos. Banco fora de `security.app_dominios`: nada é pedido, sai "não conferido" com a linha exata para acrescentar | o servidor do banco é outro domínio e só entra pela lista | aceitar o domínio do banco por estar na página |
| 2 | A01: HEAD com contagem em cada tabela; contagem > 0 é achado; contagem 0 não é achado e o relatório diz que vazia e protegida não se distinguem | a contagem prova sem ler dado | ler uma linha |
| 3 | A03: função que a lista da raiz mostra para a chave pública é achado; nenhuma é chamada | chamar executa, mesmo em GET | chamar as `stable`/`immutable` |
| 4 | A04: bucket público (lista de buckets + nomes do JS) é achado | — | listar arquivos (exige POST) |
| 5 | A08 com Supabase: configuração de login com cadastro aberto **e** e-mail sem confirmação é achado; cadastro aberto com confirmação é informativo ("confirme que é de propósito") | cadastro aberto pode ser intencional (a ficha aceita "aberto com motivo escrito") | cadastro aberto sempre como achado |
| 6 | A08 sem Supabase: GET na página de cadastro apontada no HTML; formulário com campo de senha é informativo | sem ver a confirmação de e-mail, não há como afirmar a falha | nada sem Supabase |
| 7 | Até 10 das 30 requisições vão para o banco; o resto vira "não conferido: N" | o teto da S1 não muda | teto próprio para o banco |
| 8 | Gravidade da ficha; os achados do banco entram na nota A+–F como S23 e S24; a nota "por presença" continua só de cabeçalhos | mesma regra da S1 | nota separada do banco |
| 9 | Achado do banco é **saída 1** (aviso na ficha); a segunda parada continua só para chave secreta (D12 da S1 não reaberta), mesmo com S01 `bloqueia: sim` — esse "bloqueia" vale para Define e Release, não para a conferência depois do deploy | o deploy já aconteceu; a parada é para incidente | S01 como saída 2 |
| 10 | Nomes abertos no arquivo só com repositório privado; na dúvida, público | não publicar o mapa da falha | gravar sempre os nomes |
| 11 | Fecho da release: achado vira pendência da frente também com os gatilhos `banco` e `upload` (além de `rota-publica` e `login` da S1); sem eles, fica na linha informativa do site | amplia a D5 da S1, não a reabre | manter só os gatilhos da S1 |
| 12 | Nenhuma ficha nova e nenhum slot novo; o comentário de `security.app_dominios` no `config.example.yaml` cita o servidor do banco | S01/S03/S04/S08 já existem | slot `security.banco_url` |
| 13 | Versões: `sdd-seguranca` 1.2.0, `sdd-release` 2.24.0, `sdd-define` versão menor; Open `v2.36.0`; starter, docs PT e EN, READMEs e `MANIFEST.txt` como na S1 | — | — |
| 14 | Revisão externa: codex revisor + `openrouter:deepseek/deepseek-v4-flash` auditor, cobrindo o diff da S2 **e** os consertos da rodada 4 e do raio de impacto da S1 | pendência da ficha (D4 da S1) | só o diff da S2 |

---

## Features Removed (YAGNI)

| Feature Suggested | Reason Removed | Can Add Later? |
|-------------------|----------------|----------------|
| Listar arquivos de um bucket (arquivo de storage aberto) | o Supabase só lista arquivos por POST | Não — quebra o "só lê" |
| Ler uma linha da tabela como exemplo | a contagem já prova; uma linha é dado de terceiro | Não |
| Chamar a função (S03) | executa, mesmo em GET (pergunta 1) | Não |
| Conferir logado com 2 contas | exige login; a S1 proíbe | Avaliar — S4 |
| GraphQL do Supabase (`/graphql/v1`) | segundo caminho para as mesmas tabelas; a contagem pela API já pega | Sim — S4 |
| Provedores de login social da configuração | só informativo | Sim |
| Firebase e outros bancos | fora da stack do catálogo | Não previsto |
| Supabase local na suíte do GitHub | só Linux, minutos de subida, quebra com a imagem (pergunta 3) | Avaliar |
| Fichas novas no catálogo | S01, S03, S04 e S08 existem; S23 e S24 vieram na S1 | — |

---

## Incremental Validations

| Section | Presented | User Feedback | Adjusted? |
|---------|-----------|---------------|-----------|
| Bloco 1 — o script (descoberta, 4 sondas, teto, gravidade e nota, saída 1, máscara e nomes) | ✅ | confirmado | Não |
| Bloco 2 — catálogo, configuração, release (gatilhos `banco` e `upload`), skills e versões, testes e sabotagens, evals, revisão externa | ✅ | confirmado | Não |

---

## Suggested Requirements for /define

### Problem Statement (Draft)
A falha mais comum de app feito com IA (tabela, função ou bucket que a chave pública alcança, e cadastro aberto sem
confirmação) só é conferida hoje pela busca de texto no repositório; ninguém confere em produção o que a chave pública,
que a própria página entrega a qualquer visitante, consegue ver.

### Target Users (Draft)
| User | Pain Point |
|------|------------|
| Quem publica um app com Supabase pelo SDD Open | não sabe que a chave pública lê a tabela; a varredura de texto não vê o painel do banco |
| Quem mantém a frente (ficha) | precisa saber se a falha é da frente (gatilho `banco`/`upload`/`login`) ou do site |

### Success Criteria (Draft)
- [ ] A9: no Supabase local com 4 problemas plantados, o script acha exatamente A01 (tabela aberta), A03 (função liberada), A04 (bucket público) e A08 (cadastro aberto sem confirmação), e nenhum dos 4 casos certos.
- [ ] S2-a: o script nunca chama função do banco (nenhum pedido a `/rpc/`), nunca usa método além de GET/HEAD/OPTIONS e nunca passa de 10 requisições ao banco nem de 30 no total.
- [ ] S2-b: banco fora de `security.app_dominios` não recebe nenhuma requisição e sai "não conferido" com a linha para acrescentar.
- [ ] S2-c: tabela com contagem 0 não é achado; lista da raiz fechada deixa a S03 "não conferido" e o relatório diz que a cobertura é parcial.
- [ ] S2-d: cadastro aberto com confirmação de e-mail sai informativo; sem Supabase, formulário de cadastro com senha sai informativo.
- [ ] S2-e: em repositório público (ou indeterminado), o `APP_PUBLICADO.md` não contém nome de tabela, função ou bucket, só contagem por ficha; o terminal mostra os nomes. A chave pública sai só com os 4 últimos caracteres em arquivo, terminal e log de sabotagem.
- [ ] S2-f: achado do banco dá saída 1; chave de serviço achada no JS continua saída 2.
- [ ] S2-g: a ficha trata achado do banco como pendência da frente com gatilho `banco` ou `upload`; sem gatilho, linha informativa.
- [ ] S2-h: as 4 sondas novas estão em `## Sondas` citando fichas existentes, e cada uma tem regra no script.
- [ ] S2-i: sabotagens (chamar função, pedir ao banco fora da lista, gravar nome em repositório público) quebram teste.
- [ ] S2-j: o passo 12 da `sdd-define` e o `web/MODO_WEB.md` citam a linha `(segurança) gatilhos:`.
- [ ] S2-k: os evals `app-publicado-automatico`, `app-publicado-slot-vazio` e o novo do banco rodam em contexto novo, com resultado registrado.
- [ ] S2-l: a revisão externa cobre o diff da S2 e os consertos da rodada 4 e do raio de impacto da S1.

### Constraints Identified
- Repositório público: do projeto privado só a forma dos achados e contagens; regras reescritas a partir do comportamento.
- R1: regras em Python no Open, sem chamar a ferramenta da plataforma privada.
- Chave de teste nunca literal no repositório nem impressa sem máscara em log de sabotagem.
- bash 3.2 + Python 3.9 stdlib; Windows pela `lib/python.sh`; a suíte não depende de Docker.
- Decisões da S1 (DEFINE 1.3, DESIGN 1.1) não reabertas; a D5 é ampliada (gatilhos), não refeita.

### Out of Scope (Confirmed)
- Tudo da tabela YAGNI acima; toda a S4 (rodada periódica, S07 ativo, terceiros).
- Teste de intrusão ativo, força bruta, varredura de portas ou de outros hosts.
- Qualquer escrita, chamada de função ou uso de chave de serviço.

---

## Session Summary

| Metric | Value |
|--------|-------|
| Questions Asked | 5 (+ perfil de risco) |
| Approaches Explored | 3 |
| Features Removed (YAGNI) | 9 |
| Validations Completed | 2 |
| Duration | 1 sessão |

---

## Next Step

**Ready for:** `/sdd-define sdd/features/BRAINSTORM_F36_SEGURANCA_APP.md` (slice s2). ⚠️ O A9 precisa do Docker ligado
no Build.
