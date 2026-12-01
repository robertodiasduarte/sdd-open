# DESIGN: F36 Conferência automática do app publicado — S2 (o banco visto de fora)

> Como o `seguranca-app.sh` passa a ver, com a chave pública que a página entrega, o que o banco Supabase deixa qualquer
> visitante ler, sem chamar função nem escrever nada. A S1 (DESIGN 1.1 em `sdd/archive/F36_SEGURANCA_APP/`) continua
> valendo: cliente HTTP passivo, teto, lista de domínios, redirecionamento à mão e máscara única.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP (slice s2) |
| **Date** | 2026-12-01 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F36_SEGURANCA_APP.md](./DEFINE_F36_SEGURANCA_APP.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd/config.yaml (app_url, app_dominios)          CATALOGO_SEGURANCA.md (fichas + ## Sondas, 5 linhas novas)
            │                                                    │
            ▼                                                    ▼
 ┌──────────────────────────── seguranca-app.sh (um processo, Python 3.9 stdlib) ─────────────────────────────┐
 │                                                                                                              │
 │  conferir(url) da S1: página → cabeçalhos → 404 → /.env /.git → CORS → JS (lê o texto de cada um)            │
 │        │                                                    │                                                │
 │        │ textos da página e dos JS                          └── sem Supabase achado ──► cadastro_web()       │
 │        ▼                                                                                (1 GET no link de    │
 │  descobrir_banco(textos)  ── endereço + chave pública (JWT anon | sb_publishable_)       cadastro do HTML)    │
 │        │       └── chave de serviço (JWT service_role | sb_secret_) ──► CHAVE (saída 2), nunca usada         │
 │        │ banco fora de app_dominios ──► "não conferido" + linha para acrescentar (0 pedidos)                 │
 │        ▼                                                                                                     │
 │  conferir_banco(base, chave)   pedir_banco(): só GET/HEAD, sem redirecionamento, nunca /rpc/, ≤ 10           │
 │     1. GET  /auth/v1/settings           → A08-cadastro (achado) | A08-aberto (informativo)                   │
 │     2. GET  /rest/v1/                    → nomes de tabela e de função (fechada ⇒ A03 não conferido, parcial)│
 │     3. HEAD /rest/v1/<t>?select=*  + Prefer: count=exact  → A01-tabela quando */N com N > 0               │
 │     4. GET  /storage/v1/object/public/<b>/<sonda>  → A04-bucket quando "Object not found" ou 200           │
 │        nomes: lista da raiz ∪ JS (.from, .rpc, .storage.from, /object/public/<b>/) → nome_valido() (S05)    │
 │                                                                                                              │
 │  escrita única da S1 (mascarar → limpar → cortar → código) + nomes só no terminal (arquivo com --nomes)      │
 └──────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
            │                                     │                                     │
            ▼                                     ▼                                     ▼
   terminal (com os nomes)        sdd/reports/evidence/<F>/APP_PUBLICADO.md     --ficha → linha da ficha
                                  (contagem por ficha; nomes só com --nomes)    (gatilhos + banco, upload)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `descobrir_banco` | acha endereço do Supabase e chaves nos textos já lidos (página + JS); separa chave pública de chave de serviço | regex + decodificação do payload do JWT (`base64`, `json`) |
| `pedir_banco` | o único caminho até o banco: só GET/HEAD, sem seguir 3xx, recusa `/rpc/`, teto próprio de 10, `apikey`/`Authorization` só aqui | embrulho do `pedir` da S1 |
| `conferir_banco` | as 4 perguntas ao banco e a montagem dos achados agregados por sonda | Python 3.9 stdlib |
| `nome_valido` | só `^[A-Za-z_][A-Za-z0-9_]{0,62}$` vira pedido; o resto conta em "nomes recusados" (S05) | regex |
| `cadastro_web` | sem Supabase, 1 GET no link de cadastro que o HTML aponta (dentro da lista) e procura campo de senha | `html.parser` |
| Relatório e terminal | contagem por ficha no arquivo; nomes no terminal (e no arquivo com `--nomes`) | escrita única da S1 |
| `linha_ficha` | o fecho passa a contar `banco` e `upload` como gatilhos da frente | já existe; 1 conjunto muda |
| Catálogo `## Sondas` | 5 linhas: A01-tabela, A03-funcao, A04-bucket, A08-cadastro (achado), A08-aberto (informativo) | Markdown, 5 células |
| Imitação do Supabase | o servidor de teste da S1 responde também `/auth/v1/settings`, `/rest/v1/`, HEAD com contagem e o objeto público | `http.server` |
| Prova à parte | Supabase local com 4 problemas plantados e 4 casos certos | `supabase start`, só com `SDD_SUPABASE_LOCAL=1` |

---

## Key Decisions

### Decision 1: Descoberta pelos textos que a S1 já lê, com a chave classificada pelo papel

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** o script precisa do endereço do banco e da chave pública sem pedir nada a mais; a mesma página pode trazer,
por engano, a chave de serviço, que abre o banco inteiro.

**Choice:** `conferir()` guarda o texto da página e de cada JS lido (`TEXTOS`). `descobrir_banco` procura:
endereço em `createClient("…")`, em `SUPABASE_URL…: "…"` ou qualquer `https://<ref>.supabase.co`; chaves com a forma
de JWT (`eyJ….eyJ….…`, payload decodificado: `role` `anon` = pública, `service_role` = serviço) ou com os prefixos
`sb_publishable_` (pública) e `sb_secret_` (serviço). Chave de serviço vira `CHAVE` e o achado `A11-js` (saída 2),
mascarada, e nunca entra em pedido. Vários endereços: vale o primeiro dentro da lista; os outros vão para "não
conferido". Do endereço achado fica só `esquema://host[:porta]` (`BANCO["base"]`): caminho e barra final caem, e os
caminhos do banco são sempre montados pelo script (revisão D2, R2@claude). A descoberta é **incremental**: roda sobre a
página e sobre cada JS logo que ele é lido, para a reserva de orçamento da Decision 2 valer a partir dali (revisão D2,
R1@claude).

**Rationale:** nenhum pedido novo para descobrir; o papel do JWT é o que diz se a chave é perigosa, não o nome da
variável (a expressão do S11 só pega `SERVICE_ROLE…=eyJ…`).

**Alternatives Rejected:**
1. Exigir o endereço do banco num slot novo - Rejected because o brainstorm decidiu "nenhum slot novo"; a página já
   entrega o endereço a qualquer visitante.
2. Acrescentar `sb_secret_` e JWT de serviço à expressão do S11 no catálogo - Rejected because muda a saída da
   varredura (AT-009 da S1 e AT-022) numa frente que não é dela.

**Consequences:**
- Um app que monta o endereço em tempo de execução (concatenado) não é achado: o relatório diz "Supabase não achado"
  e a conferência segue só com a S1.
- O endereço do banco precisa estar em `security.app_dominios`; o relatório mostra a linha exata para acrescentar.

---

### Decision 2: Um caminho só até o banco, sem redirecionamento e sem `/rpc/`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** a S1 não manda `Authorization`; o banco exige a chave em `apikey` e `Authorization: Bearer`. Um 3xx
seguido levaria a chave para outro endereço (LM-057). Chamar uma função a executa, mesmo em GET.

**Choice:** `pedir_banco(metodo, caminho, extra)` é o único que põe a chave no pedido. Ele: aceita só GET e HEAD;
recusa (`RuntimeError`) caminho que contém `/rpc/`; monta a URL a partir de `BANCO` (host do banco, já conferido na
lista) e nunca de texto de fora; chama `pedir` da S1 (que confere método, lista e teto global de 30) e **não segue
redirecionamento**: um 3xx do banco vira "não conferido". Teto próprio: `TETO_BANCO = 10`, contado em
`ESTADO["banco"]`. Para sobrar orçamento, depois que o banco é achado a leitura de JS para em `TETO - TETO_BANCO`
pedidos; sem banco, a leitura de JS é a da S1, intocada.

**Rationale:** cada guarda é uma linha que uma sabotagem troca e um teste acusa (AT-016).

**Alternatives Rejected:**
1. Usar `seguir` para o banco - Rejected because o redirecionamento repassaria a chave (LM-057).
2. Reservar 10 pedidos sempre - Rejected because muda a leitura de JS da S1 em página sem Supabase (AT-022).

**Consequences:**
- Página com muitos JS e banco achado no fim lê menos JS que na S1; o relatório já diz "não lidos" e a nota fica
  parcial.

---

### Decision 3: As quatro perguntas ao banco e o que cada resposta quer dizer

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** confirmado no Supabase local (CLI 2.100.1), com a chave `anon` e a `sb_publishable_`, sem imprimir chave:
a configuração de login responde; a lista da raiz mostra **todas** as tabelas que o papel pode ver pela permissão
(inclusive as protegidas por RLS) e **só** as funções com `EXECUTE` para o papel; HEAD com `Prefer: count=exact` traz
`0-0/1` (aberta) ou `*/0` (protegida ou vazia), sem corpo; a lista de buckets vem vazia para a chave pública, mas
`GET /storage/v1/object/public/<b>/<inexistente>` responde `Object not found` para bucket público e `Bucket not found`
para privado ou inexistente.

**Choice:**
1. `GET /auth/v1/settings`: `disable_signup` falso **e** `mailer_autoconfirm` verdadeiro ⇒ `A08-cadastro` (achado);
   `disable_signup` falso com confirmação ⇒ `A08-aberto` (informativo); resposta diferente de 200 com JSON ⇒ "não
   conferido".
2. `GET /rest/v1/`: 200 com `paths` ⇒ tabelas = caminhos sem `/rpc/`, funções = caminhos `/rpc/<f>`; cada função
   listada ⇒ `A03-funcao` (a lista só mostra o que o papel executa). Outra resposta ⇒ `A03-funcao` "não conferido" e
   "cobertura parcial".
3. `HEAD /rest/v1/<t>?select=*` com `Prefer: count=exact`, para as tabelas (lista da raiz ∪ `.from('t')` do JS que
   **não** vem de `.storage`, pelo contexto da chamada e não pelo nome: uma tabela e um bucket podem ter o mesmo nome,
   revisão D2, R4@claude): `Content-Range` `*/N` ou `a-b/N` com N > 0 ⇒ `A01-tabela`; N = 0 ⇒ nada, e o relatório diz "vazia ou
   protegida: N tabela(s)"; 401/403/404 ⇒ fechada.
4. `GET /storage/v1/object/public/<b>/sdd-seguranca-app-sonda` para os buckets (`.storage.from('b')` e
   `/object/public/<b>/` no JS): 200, ou corpo com `Object not found` ⇒ `A04-bucket`; `Bucket not found` ⇒ privado.

Os achados saem **agregados por sonda** (um `### S01 · A01-tabela` com "2 tabela(s) legível(is)"), não um por nome.
Ordem: 1, 2, depois os buckets (poucos) e por fim as tabelas, dentro de `TETO_BANCO`; o que não coube vira "não
conferido: sem orçamento".

**Rationale:** cada pergunta é uma leitura que o Supabase responde à chave pública, sem efeito; agregado, um app com 7
tabelas abertas não vira 7 altos (nota F por volume) nem lista nomes no arquivo.

**Alternatives Rejected:**
1. `GET` com `limit=0` em vez de HEAD - Rejected because o HEAD já devolve a contagem sem corpo.
2. Achado por tabela - Rejected because espalha nomes e distorce a nota.

**Consequences:**
- Bucket público de propósito (avatares, imagens do site) sai como achado do S04; o "O que é" da sonda diz para
  confirmar que ele só guarda arquivo público.
- A lista da raiz fechada (projetos novos podem fechá-la) deixa A03 sem cobertura; A01 e A04 seguem pelos nomes do JS.

---

### Decision 4: Nome de fora só vira pedido se for um identificador (S05)

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** os nomes vêm da lista da raiz e do JS, fontes que o app controla; um nome `x?select=*` ou `../rpc/f`
mudaria o pedido.

**Choice:** `NOME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,62}$")`; nome que não casa não vira pedido e soma em
`ESTADO["recusados"]`, mostrado como "nomes recusados: N" (sem o nome). Os nomes válidos também são os únicos que
aparecem no terminal e no arquivo com `--nomes`, o que tira deles quebra de linha e markdown (S17).

**Rationale:** um identificador do Postgres sem aspas é exatamente isso; o que fica de fora é raro e suspeito.

**Alternatives Rejected:**
1. Codificar o nome com `quote` - Rejected because `..` e nomes enormes continuariam passando; recusar é mais simples
   de provar.

**Consequences:**
- Tabela com nome acentuado ou com hífen (só com aspas no Postgres) não é conferida; conta em "nomes recusados".

---

### Decision 5: Nomes no terminal; no arquivo, só com `--nomes`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** o `APP_PUBLICADO.md` vai para o repositório, muitas vezes público; o nome da tabela aberta é o mapa da
falha (perfil de risco do brainstorm; Clarifications do DEFINE).

**Choice:** cada achado do banco guarda dois textos: `lido` (o do arquivo: só contagem) e `lido_tela` (com os nomes).
O terminal imprime `lido_tela`; o arquivo usa `lido`, salvo com a opção nova `--nomes`, que troca pelo `lido_tela`.
A linha da ficha (`--ficha`) já é montada só com Snn e contagens e não muda.

**Rationale:** sem detectar a visibilidade do repositório (nenhuma consulta fora do app), o padrão nunca erra para o
lado perigoso.

**Alternatives Rejected:**
1. Perguntar ao host do repositório pelo `gh` - Rejected because é rede fora do app e só funciona no GitHub.
2. Slot `security.relatorio_nomes` - Rejected because o brainstorm decidiu nenhum slot novo.

**Consequences:**
- Quem roda a release lê os nomes no terminal; quem lê o repositório depois vê só as contagens.

---

### Decision 6: O fecho conta `banco` e `upload` como gatilhos da frente

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** a D5 da S1 tratava achado como pendência da frente só com `rota-publica` ou `login`; os achados do banco
são das frentes com gatilho `banco` (S01, S03) e `upload` (S04).

**Choice:** em `linha_ficha`, `com_gatilho = bool(set(gat) & {"rota-publica", "login", "banco", "upload"})`; o
`references/seguranca.md` da `sdd-release` diz a lista nova; a regra continua uma linha só, nunca 🐛, nunca em
`## Alertas`.

**Rationale:** amplia a D5 da S1 sem refazê-la.

**Alternatives Rejected:**
1. Gatilho por sonda (achado do banco só com `banco`) - Rejected because a linha da ficha é uma só e a nota é do site
   inteiro; dividir por sonda complica a linha sem mudar a decisão de quem lê.

**Consequences:**
- Frente com gatilho só `banco` passa a receber também os achados de cabeçalho como pendência.

---

### Decision 7: Imitação na suíte; Supabase local só com `SDD_SUPABASE_LOCAL=1`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** a suíte roda em Linux, macOS e Windows sem Docker; o A9 pede o banco real. O GitHub tem Docker no Linux,
e um teste que sobe o Supabase sozinho deixaria a suíte lenta e frágil (brainstorm, pergunta 3).

**Choice:** `tests/test_f36_seguranca_app.py` ganha a imitação no `Servidor` (caso `sdd/fixtures/seguranca-app/supabase.json`,
com o endereço do banco e a chave montados na hora). `tests/test_f36_supabase_local.py` pula sem
`SDD_SUPABASE_LOCAL=1`, sem o CLI ou sem Docker, dizendo por quê; com tudo, cria um projeto temporário com a migração
dos 8 casos em portas próprias (`55321`…), sobe com `supabase start -x` (só banco, API, login e storage), lê as chaves
de `supabase status -o env`, serve uma página local com `createClient(<api>, <anon>)`, roda o script e para o
Supabase no fim. O Build roda uma vez com Docker e guarda o log (chaves mascaradas) em
`sdd/reports/evidence/F36_SEGURANCA_APP/SUPABASE_LOCAL-s2.log`.

**Rationale:** a suíte continua portátil; a prova do banco real existe e confere também a imitação.

**Alternatives Rejected:**
1. Pular só por falta de Docker - Rejected because o GitHub tem Docker e subiria o Supabase em todo commit.

**Consequences:**
- O A9 não roda sozinho no GitHub; a evidência é o log do Build.

---

### Decision 8: Versões, textos e starter

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-01 |

**Context:** `check-versions.py` exige versão nova onde o texto muda; a `sdd-define` sobe com o `web/MODO_WEB.md` junto
(LM-053); a `sdd-release` está no teto de 500 linhas (LM-038); o starter troca o texto que cita `sdd/bin/` (LM-035).

**Choice:** script `VERSAO = "1.2.0"`; `sdd-seguranca` 1.2.0; `sdd-release` 2.24.0 (só a versão e o detalhe em
`references/seguranca.md`); `sdd-define` 2.11.0, com o passo 12 citando a linha `(segurança) gatilhos:` e o
`web/MODO_WEB.md` com a mesma linha de identificação e uma frase sobre os gatilhos; troca do starter atualizada.
A versão do Open (`v2.36.0`) sai na release.

**Rationale:** cada arquivo de texto que muda sobe junto, como na S1.

**Alternatives Rejected:**
1. Pôr o texto do banco na `SKILL.md` da `sdd-release` - Rejected because ela está no teto.

**Consequences:**
- O DEFINE da S2 sobe para 2.1: são 5 linhas em `## Sondas` (A08 tem uma linha de achado e uma informativa) e as 4
  suposições do comportamento do Supabase estão confirmadas.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | 5 linhas em `## Sondas` | (general) | None |
| 2 | `sdd/bin/seguranca-app.sh` | Modify | descoberta, `pedir_banco`, 4 perguntas, `nome_valido`, `cadastro_web`, `--nomes`, gatilhos do fecho, 1.2.0 | (general) | 1 |
| 3 | `sdd/fixtures/seguranca-app/supabase.json` e `sdd/fixtures/seguranca-app/README.md` | Create / Modify | caso da imitação (sem chave escrita: `{{ANON}}`, `{{SERVICO}}` montados no teste) | (general) | None |
| 4 | `tests/test_f36_seguranca_app.py` | Modify | imitação no `Servidor`; AT-013, AT-015 a AT-024 | (general) | 2, 3 |
| 5 | `tests/test_f36_supabase_local.py` | Create | AT-014 (Supabase local, opt-in) | (general) | 2 |
| 6 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | modo app publicado: o banco conferido sozinho; 1.2.0 | (general) | 2 |
| 7 | `.agents/skills/sdd-seguranca/evals/cases.json` | Modify | `app-publicado-automatico` e `app-publicado-slot-vazio` revistos; caso novo `app-publicado-banco` | (general) | 6 |
| 8 | `scripts/starter/trocas/sdd-seguranca.md` | Modify | o modo app publicado do starter cita o banco (sem `sdd/bin/` no texto do starter) | (general) | 6 |
| 9 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | fecho com `banco` e `upload` | (general) | 2 |
| 10 | `.agents/skills/sdd-release/SKILL.md` | Modify | versão 2.24.0 | (general) | 9 |
| 11 | `.agents/skills/sdd-define/SKILL.md` e `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | passo 12 com a linha `(segurança) gatilhos:`; 2.11.0 nos dois | (general) | None |
| 12 | `sdd/config.example.yaml` | Modify | comentário de `app_dominios` cita o servidor do banco | (general) | 2 |
| 13 | `docs/security.md` e `docs/pt-BR/security.md` | Modify | o banco visto de fora e `--nomes` | (general) | 2 |
| 14 | `docs/cli-conventions.md` | Modify | `--nomes` na linha do script | (general) | 2 |
| 15 | `MANIFEST.txt` | Modify | arquivos novos que o pacote leva, se houver (LM-037) | (general) | 3, 5 |
| 16 | `sdd/features/DEFINE_F36_SEGURANCA_APP.md` | Modify | 2.1: 5 linhas de sonda, suposições confirmadas | (general) | None |

**Total Files:** 16

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| `urllib` segue 3xx e repassa `Authorization` | `LM-057` | ✔ tratado | Decision 2: `pedir_banco` não segue redirecionamento; a chave só vai ao host do banco (#2, AT-016) |
| chave falsa por extenso no log de evidência | `LM-020` | ✔ tratado | o log do Supabase local passa pela máscara antes de gravar; sabotagens com chave montada (#5, Decision 7) |
| fixture com forma de chave bloqueia o S11 | `LM-054` | ✔ tratado | `supabase.json` com `{{ANON}}`/`{{SERVICO}}`; o JWT é montado no teste (#3, #4) |
| texto com `sdd/bin/` quebra o starter | `LM-035` | ✔ tratado | troca do starter sem `sdd/bin/` (#8); `test_gerar_starter.py` antes do gate |
| arquivo novo sem linha no MANIFEST | `LM-037` | ✔ tratado | #15 no mesmo commit; `publish-gate` no gate |
| `sdd-release` no teto de 500 linhas | `LM-038` | ✔ tratado | texto em `references/seguranca.md`; a `SKILL.md` só muda a versão (#10) |
| versão da `sdd-define` só no SKILL derruba o starter | `LM-053` | ✔ tratado | #11 sobe os dois arquivos juntos |
| cenário de eval nunca executado esconde defeito | `LM-011` | ✔ tratado | os 3 evals rodam em contexto novo no Build |
| número de 11 dígitos no pacote | `LM-012` | N.A. | nenhum hash ou id de run nos textos novos; as portas têm 5 dígitos |

Varredura rodada em 2026-12-01 com 12 termos do manifest (`seguranca-app`, `supabase`, `chave`, `JWT`, `urllib`,
`MANIFEST`, `starter`, `sdd-release`, `sdd-define`, `MODO_WEB`, `evals`, `docker`): 9 entradas, 8 tratadas, 1 N.A.

---

## Contrato de aceite

A preencher no Build (passo 1.5 da `sdd-build`): o manifest toca mais de uma camada (script, skills, testes).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–16 | o repositório não tem agentes especialistas; o Build trata direto |

---

## Code Patterns

Sem `sdd/patterns/` neste repositório: `candidato a pattern: sdd/bin (script com rede só de leitura)`.

### Pattern 1: Linhas novas de `## Sondas`

```markdown
| A01-tabela | S01 | achado | com a chave pública da página, uma tabela responde contagem maior que 0 (HEAD com `Prefer: count=exact`) | o painel do banco mostra a tabela com política, e a política é `true` para todos |
| A03-funcao | S03 | achado | a lista que o banco publica mostra uma função que a chave pública pode executar (nunca chamada) | — |
| A04-bucket | S04 | achado | um bucket responde como público a um arquivo que não existe; confirme que ele só guarda arquivo público | — |
| A08-cadastro | S08 | achado | a configuração de login aceita cadastro sem convite e sem confirmação de e-mail | — |
| A08-aberto | S08 | informativo | o cadastro está aberto com confirmação de e-mail, ou a página aponta um formulário de cadastro com senha: confirme que é de propósito | — |
```

### Pattern 2: O único caminho até o banco

```python
TETO_BANCO = 10
NOME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,62}$")


def pedir_banco(metodo, caminho, extra=None):
    if metodo not in ("GET", "HEAD"):
        raise RuntimeError("método fora do conjunto do banco")
    if "/rpc/" in caminho:
        raise RuntimeError("o script nunca chama função do banco")
    if ESTADO["banco"] >= TETO_BANCO:
        ESTADO["sem_orcamento"] += 1
        return None
    ESTADO["banco"] += 1
    cab = {"apikey": BANCO["chave"], "Authorization": "Bearer " + BANCO["chave"]}
    cab.update(extra or {})
    return pedir(metodo, BANCO["base"] + caminho, cab)      # sem seguir 3xx (LM-057)
```

### Pattern 3: Chave pelo papel

```python
JWT = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")


def papel(chave):
    if chave.startswith("sb_publishable_"):
        return "publica"
    if chave.startswith("sb_secret_"):
        return "servico"
    try:
        carga = json.loads(base64.urlsafe_b64decode(chave.split(".")[1] + "=="))
    except (ValueError, IndexError):
        return None
    return {"anon": "publica", "service_role": "servico"}.get(carga.get("role"))
```

### Pattern 4: Achado com dois textos

```python
def marca_banco(sid, n, nomes, coisa):
    arquivo = escrever_valor("texto", "%d %s" % (n, coisa))
    tela = escrever_valor("texto", "%d %s: %s" % (n, coisa, ", ".join(nomes)))
    ACHADOS.append((sid, tela if op["--nomes"] else arquivo))
    TELA[len(ACHADOS) - 1] = tela
```

---

## Data Flow

```text
1. Lê o slot e o catálogo (S1); confere que as 5 sondas novas têm regra (senão 64)
   │
   ▼
2. conferir(url) da S1; a cada texto lido (página e cada JS): TEXTOS += texto e olhar_banco(texto)
   │  (descoberta incremental; com banco achado, a leitura de JS para em TETO − TETO_BANCO pedidos)
   ▼
3. banco(): o que olhar_banco achou
   │  chave de serviço → CHAVE + A11-js (saída 2), nunca usada
   │  sem endereço ou sem chave pública → "Supabase não achado" → cadastro_web() (1 GET, A08-aberto informativo)
   │  endereço fora da lista → 5 sondas "não conferido" + "acrescente <host> a security.app_dominios"
   ▼
4. conferir_banco: settings → raiz → HEAD por tabela → objeto público por bucket (≤ 10, só GET/HEAD, sem 3xx, sem /rpc/)
   │  nomes: raiz ∪ JS → nome_valido (recusados: N) → pedidos
   ▼
5. Nota (S1, achados do banco com a gravidade da ficha) · relatório (contagens; nomes com --nomes) · terminal (nomes)
   ▼
6. Saída: 2 chave · 1 achados · 0 sem achado · 3 página não respondeu (S1)
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| Supabase do app (`/auth/v1/settings`, `/rest/v1/`, `/storage/v1/object/public/`) | HTTP GET/HEAD, 10 s, sem retry, sem redirecionamento; falha ⇒ "não conferido" | só a chave pública achada na página, em `apikey` e `Authorization` |
| Página de cadastro do app (sem Supabase) | HTTP GET pelo `seguir` da S1 (dentro da lista) | nenhuma |
| Supabase local (só no teste opt-in) | `supabase start`/`status`/`stop` | chaves locais lidas na hora, mascaradas |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | script contra a imitação | `tests/test_f36_seguranca_app.py` | `unittest`, `http.server`, `Sandbox` | AT-013, AT-015 a AT-020, AT-023, AT-024: um `test_at0NN_*` cada |
| Integração real | script contra o Supabase local | `tests/test_f36_supabase_local.py` | `unittest`, CLI do Supabase, Docker | AT-014 (opt-in; log no Build) |
| Texto | `references/seguranca.md`, `linha_ficha`, `sdd-define`, `MODO_WEB.md` | `tests/test_f36_seguranca_app.py` | `unittest` | AT-021, AT-022 |
| Regressão | os 42 testes da S1, varredura, catálogo, starter, versões | suíte inteira, `publish-gate`, `check-versions.py` | gate | AT-022 |

A imitação: o caso `supabase.json` serve uma página com `createClient("{{BANCO}}", "{{ANON}}")` e, no mesmo servidor
(porta própria, listada em `app_dominios`), as rotas do banco. O servidor registra método, caminho, cabeçalhos
`apikey`/`Authorization` e o host, para o AT-016 provar que a chave só foi ao banco e que nenhum caminho tem `/rpc/`.
Dois servidores (app e banco) para o AT-015 (banco fora da lista: o log do banco fica vazio). Um banco que responde
302 para o servidor do app (que está na lista) não pode levar a chave até lá: o AT-016 confere que nenhum pedido ao app
traz `apikey` nem `Authorization` (LM-057; a garantia é estrutural, o `http.client` não segue 3xx, e por isso não há
sabotagem de uma linha para ela).

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-016` | `sdd/bin/seguranca-app.sh` | `TETO_BANCO = 10` | `TETO_BANCO = 100` | mais de 10 pedidos ao banco num caso com 15 tabelas |
| `AT-015` | `sdd/bin/seguranca-app.sh` | `if not dominio_permitido(alvo_banco):` | `if False:` | pedido ao banco fora da lista |
| `AT-019` | `sdd/bin/seguranca-app.sh` | `ACHADOS.append((sid, tela if op["--nomes"] else arquivo))` | `ACHADOS.append((sid, tela))` | nome plantado no `APP_PUBLICADO.md` sem `--nomes` |
| `AT-020` | `sdd/bin/seguranca-app.sh` | `"service_role": "servico"` | `"service_role": "publica"` | chave de serviço usada num pedido e saída diferente de 2 |
| `AT-023` | `sdd/bin/seguranca-app.sh` | `if not NOME.match(nome):` | `if False:` | pedido com `?` ou `..` no caminho |
| `AT-024` | `sdd/bin/seguranca-app.sh` | `return "…" + valor[-4:]` | `return valor` | a chave inteira no terminal, no relatório ou na linha da ficha |

A guarda de `/rpc/` e a de método em `pedir_banco` são uma segunda camada (nenhum caminho do código monta `/rpc/`
nem usa outro método): sabotá-las ficaria mudo. O AT-016 as prova pelo lado de fora, conferindo no log do servidor
imitado que nenhum pedido de nenhum caso tem `/rpc/` nem método além de GET/HEAD ao banco.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Supabase não achado na página | linha "Supabase não achado" em "Não conferido"; `cadastro_web` roda | No |
| Banco fora de `app_dominios` | 5 sondas "não conferido" + a linha exata para acrescentar; 0 pedidos | No |
| Pergunta ao banco sem resposta, 3xx ou JSON ilegível | a sonda "não conferido"; nota "(parcial)" | No |
| Lista da raiz fechada | A03 "não conferido"; "cobertura parcial"; A01/A04 pelos nomes do JS | No |
| Teto do banco atingido | "não conferido: sem orçamento (N)" | No |
| Nome inválido | "nomes recusados: N", sem o nome | No |
| Exceção inesperada no bloco do banco | as sondas do banco "não conferido"; o resto da S1 segue (não vira saída 3) | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `security.app_dominios` | string | `""` | já existe; o servidor do banco entra aqui (ex.: `<ref>.supabase.co`) |
| `--nomes` (opção) | flag | desligada | grava os nomes de tabela, função e bucket no `APP_PUBLICADO.md` |
| `SDD_SUPABASE_LOCAL` (só teste) | env | vazio | `1` liga a prova com Supabase local |

---

## Segurança

1. **Onde mora cada segredo:** o script só usa a chave pública que a página já entrega a qualquer visitante, e só no
   host do banco; a chave de serviço achada nunca é usada e sai mascarada (AT-020, AT-024). No teste local, as chaves
   vêm de `supabase status` na hora e passam pela máscara antes de qualquer log (LM-020).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. para este repositório (não tem banco); é o que o script confere,
   só lendo contagem, nos apps dos alunos.
3. **Credencial de cada agente ou integração:** nenhuma credencial própria; teto de 10 pedidos ao banco dentro dos 30;
   o interruptor continua sendo o slot vazio.
4. **Cabeçalhos e CORS do host:** N.A. (o repositório não publica app).
5. **Itens aplicados no Define:** S05 → `nome_valido`: só identificador vira pedido; o resto é contado, nunca
   enviado (AT-023). S10 → a chave pública e a de serviço passam pelo `mascarar` em terminal, relatório e linha da
   ficha; a de serviço nunca entra em pedido (AT-020, AT-024).

---

## Desempenho

- N.A. — sem tabela, migration, consulta nem função de banco da feature (linha `Desempenho` do DEFINE).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | `APP_PUBLICADO.md`: "banco: <host> · pedidos ao banco: N de 10", contagens por sonda, "cobertura parcial", "nomes recusados" |
| Metrics | achados por gravidade e as duas notas (S1) |
| Tracing | N.A. |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| D1 R1@claude | a sabotagem de "chamar função" do DEFINE some do DESIGN; a guarda de `/rpc/` fica sem teste que a derrube | MED | REBATIDA_EVIDENCIA | nenhum caminho do código monta `/rpc/` (`sdd/bin/seguranca-app.sh`, `pedir_banco` e `conferir_banco`); tornar a guarda alcançável exigiria o script de produção tentar chamar uma função só para o teste, o que é pior que a lacuna; o AT-016 prova por fora (log do servidor) e o DEFINE 2.1 reescreve o MUST |
| D1 R2@claude | a regra "sem seguir 3xx" (LM-057) não tem teste | MED | APLICADA | teste do 302 do banco para o app no AT-016 (Testing Strategy); sem sabotagem: a garantia é estrutural |
| D2 R1@claude | a reserva de orçamento depende de o banco já ter sido achado, mas o Data Flow descobre depois de ler tudo | MED | APLICADA | Decision 1 (descoberta incremental) e Data Flow passo 2 |
| D2 R2@claude | endereço com barra final viraria barra dupla e falso "fechada" | MED | APLICADA | Decision 1 (`BANCO["base"]` só com esquema e host); teste com barra final no AT-013 |
| D2 R3@claude | AT-015 fala em 4 sondas e o resto em 5 | LOW | APLICADA | DEFINE 2.1, AT-015 (4 sondas de achado; o informativo não conta) |
| D2 R4@claude | subtrair buckets das tabelas por nome esconde tabela aberta com o nome de um bucket | LOW | APLICADA | Decision 3 (pelo contexto da chamada); teste com tabela e bucket de mesmo nome no AT-013 |

Rodada D1 (`EXTERNAL_REVIEW_20261201-091402`): revisor `codex` sem achados em 26 s (não conta); 2º revisor `claude`
com 6 achados; auditor `openrouter:deepseek/deepseek-v4-flash` falhou por credencial ausente no ambiente (exit 65): sem
veredito. Rodada D2 (`EXTERNAL_REVIEW_20261201-091722`, a mesma árvore, com a credencial carregada no processo):
`codex` sem achados em 29 s; `claude` com 4 achados; auditor de acordo nos 4. Custo das duas: US$ 1,41. Os 2 achados
médios da D1 que a D2 não repetiu foram decididos assim mesmo (acima).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 2.0 | 2026-12-01 | design-agent | S2 (a S1 está em `sdd/archive/F36_SEGURANCA_APP/DESIGN_F36_SEGURANCA_APP.md`, 1.1) |
| 2.1 | 2026-12-01 | design-agent | Revisão D1 (sem auditor: credencial ausente no ambiente) e D2 (`EXTERNAL_REVIEW_20261201-091722`): descoberta incremental, base só com esquema e host, tabelas pelo contexto da chamada, teste do 302 do banco; a sabotagem de "chamar função" rebatida com evidência |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F36_SEGURANCA_APP.md`
