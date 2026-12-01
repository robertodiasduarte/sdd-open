# DESIGN: F36 Conferência automática do app publicado

> Como construir o `seguranca-app.sh`, a seção `## Sondas` do catálogo e a ligação com a `sdd-release`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Date** | 2026-11-30 |
| **Author** | design-agent (com Roberto) |
| **DEFINE** | [DEFINE_F36_SEGURANCA_APP.md](./DEFINE_F36_SEGURANCA_APP.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
sdd-release, FASE 2, item 10 (deploy confirmado)
   │
   ├── smoke depois do deploy (como hoje)
   │
   └── bash sdd/bin/seguranca-app.sh --feature F --saida evidence/F/APP_PUBLICADO.md
          │
          ├─ sdd/config.yaml ── security.app_url · security.app_dominios ── fora da lista ⇒ 64, 0 requisições
          ├─ CATALOGO_SEGURANCA.md ── ## Itens (fichas) + ## Sondas (1 linha por sonda → Snn)
          │
          ├─ GET/HEAD/OPTIONS ──▶ app publicado (só domínios do slot, ≤ 30, sem cookie,
          │                       redirecionamento seguido à mão e só dentro da lista)
          │        página · rota inexistente · .map · /.env · /.git/HEAD · OPTIONS com Origin falso · JS (≤ 20)
          │
          ├─ julgar (Python) ─▶ achados · avisos de limpeza · informativos · não conferidos
          ├─ nota A+–F (nossa, pelo valor) + nota por presença (verificador público, calculada aqui)
          ├─ grava APP_PUBLICADO.md  (mascarar → escapar → cortar)
          └─ --ficha --define DEFINE ─▶ 1 linha pronta ─▶ a release copia na ficha e no ledger
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `seguranca-app.sh` | casca bash: ajuda, Python pronto (`lib/python.sh`), `exec python3 -B -` | bash 3.2 |
| núcleo Python embutido | slot, catálogo, cliente HTTP, sondas, nota, relatório, linha da ficha | Python 3.9 stdlib (`urllib`, `http.client`, `re`, `html.parser`) |
| `## Sondas` | metadados de cada sonda (id, Snn, reprova quando, verde enganoso) | tabela markdown no catálogo |
| fichas S23 e S24 | arquivo exposto; cookie sem Secure/HttpOnly | contrato de 13 linhas |
| respostas gravadas | casos de teste servidos por `http.server` | arquivos em `sdd/fixtures/seguranca-app/` |

---

## Key Decisions

### Decision 1: Script irmão da varredura, sem tocar no comportamento dela

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** a varredura promete "só lê, sem rede" e roda antes do OK; o novo trabalho fala com a rede depois do deploy.

**Choice:** `sdd/bin/seguranca-app.sh`, mesmo molde (bash + Python embutido, `lib/python.sh`, `RESULTADO:`/`→`), com leitura
própria do catálogo. Na varredura muda só o comentário "único leitor".

**Rationale:** um portão que já protege a publicação não ganha risco; cada script tem um momento e um contrato.

**Alternatives Rejected:**
1. Modo `--app` na varredura - Rejected because mistura "sem rede" com rede e dá dois sentidos ao exit 2.
2. Módulo Python compartilhado - Rejected because mexe na varredura e cria o primeiro módulo de `lib/` que `init` e `sync` teriam de copiar.

**Consequences:**
- ~40 linhas de leitura do catálogo duplicadas; o AT-009 exige que os dois leitores vejam as mesmas fichas e gravidades.
- A varredura fica idêntica.

---

### Decision 2: `## Sondas` no catálogo, depois de `## Itens`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** o contrato de 13 linhas por ficha é lido por máquina; uma ficha pode ter várias sondas.

**Choice:** tabela `| sonda | ficha | tipo | reprova quando | verde enganoso |` sob `## Sondas`, depois de `## Itens`.
`tipo` ∈ `achado`, `limpeza`, `informativo`. A lógica de julgar fica no Python, indexada pelo id da sonda; sonda da tabela
sem lógica, lógica sem linha na tabela, ou Snn inexistente ⇒ 64.

**Rationale:** o leitor da varredura desliga a leitura em qualquer `## ` fora de `## Itens`
(`sdd/bin/seguranca-varredura.sh:213-218`), então a tabela não quebra nada; o texto didático fica no catálogo.

**Alternatives Rejected:**
1. Campo `sonda` na ficha - Rejected because quebra o contrato e não comporta as várias sondas do S13.
2. Arquivo separado - Rejected because dois arquivos para manter em sincronia.

**Consequences:**
- O catálogo passa a ter dois leitores; a frase do topo e a troca do starter mudam.
- A gravidade de um achado é sempre a da ficha (uma fonte só).

---

### Decision 3: Cliente HTTP passivo com teto, domínio e redirecionamento à mão

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** o script só pode ver o que um visitante vê e não pode virar proxy (LM-057: `urllib` segue 3xx sozinho).

**Choice:** um opener com `HTTPRedirectHandler` que devolve `None`; o script segue até 5 redirecionamentos à mão, cada
destino passando por `dominio_permitido`. Métodos só GET, HEAD e OPTIONS (conjunto fixo, conferido antes de cada envio).
Sem `Cookie`, sem `Authorization`; `User-Agent: sdd-seguranca-app/<versão>`. Teto de 30 requisições por rodada, 10 s
cada; corpo lido até 512 KiB. Orçamento: ~10 para as sondas fixas, até 20 para JS dos domínios do slot; JS além disso
viram "não lidos: N" no relatório.

**Rationale:** cada guarda é uma linha testável (AT-006, AT-007).

**Alternatives Rejected:**
1. Seguir redirecionamento pelo `urllib` - Rejected because sai da lista sem perguntar.
2. Sem teto - Rejected because a página com 200 JS viraria 200 requisições à produção.

**Consequences:**
- JS servido por CDN de terceiro não é lido (fica como "fora da lista: N").
- Uma página muito grande é julgada pelos primeiros 512 KiB.

---

### Decision 4: Nota A+–F pelo valor, com a nota "por presença" ao lado

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** o verificador público deu A a um HSTS desligado; o DEFINE fixou os degraus.

**Choice:** escada lida de cima para baixo (a primeira que casa vale): **F** chave no JS (exit 2) ou ≥ 2 altos ·
**D** 1 alto ou ≥ 4 médios · **C** 2–3 médios, ou 1 médio + ≥ 1 baixo, ou ≥ 3 baixos · **B** 1 médio, ou 1–2 baixos ·
**A** só limpeza · **A+** nada. Informativos não mudam a nota (revisão D1, R2 e R6). "Por presença": os 6 cabeçalhos presentes = A
(com limpeza, A também), 5 = B, 4 = C, 3 = D, menos = F; calculada pela mesma leitura, sem chamar ninguém. Com sonda
"não conferido", a nota leva "(parcial)". Exit 3 ⇒ sem nota.

**Rationale:** regra que a pessoa refaz de cabeça; a coluna "por presença" mostra o verde enganoso com o mesmo dado.

**Alternatives Rejected:**
1. Pontos por achado - Rejected because difícil de explicar e refazer à mão.
2. Só a nossa nota - Rejected because some a explicação de por que o "A" público enganava.

**Consequences:**
- A escala por presença é a nossa aproximação do que um verificador público faz, dita assim no relatório.

---

### Decision 5: Mascarar, escapar e cortar antes de escrever qualquer coisa

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** o relatório e a ficha são públicos e permanentes; o texto vem do servidor conferido (AT-008, AT-011, AT-012).

**Choice:** toda saída (terminal, relatório, linha da ficha) passa por uma função só, `escrever_valor`, que:
`Set-Cookie` → só nome e flags (`so_nome_cookie`); chave → `"…" + valor[-4:]` (`mascarar`); `/.env` e `/.git/HEAD` →
`"%d bytes"`; URL → sem `?…` e sem `#…`; depois `limpar_md` (controle e quebra de linha viram espaço; `|` vira `\|`
para a tabela), cortado em 200 caracteres, e `em_codigo`: o trecho de código é delimitado por uma crase a mais do que a
maior sequência de crases do valor, com espaço dos dois lados (CommonMark: barra invertida não escapa dentro de código;
revisão D1, R5). O ramo da chave chama `mascarar` (revisão D1, R1). Corpo de resposta nunca é escrito; do rastro de pilha sai só o tipo
("rastro de pilha", "SQL", "caminho de arquivo").

**Rationale:** um ponto de saída só é um ponto de teste só; as sabotagens trocam exatamente essas linhas.

**Alternatives Rejected:**
1. Mascarar em cada sonda - Rejected because uma sonda nova esqueceria.

**Consequences:**
- O relatório perde detalhe útil (a query da URL); quem precisa abre a URL à mão.

---

### Decision 6: A linha da ficha sai do script (`--ficha --define`)

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** a release é texto que o agente segue; sem uma linha pronta, o AT-010 e o AT-011 não são testáveis.

**Choice:** `seguranca-app.sh --ficha --define <DEFINE>` imprime, sem rede, a partir do `APP_PUBLICADO.md` da feature,
1 linha. **Toda rodada regrava o relatório**, inclusive a 3 e a 64 de slot vazio (só o cabeçalho, com `resultado:`,
data, hora e commit), então a linha nunca vem de uma rodada antiga (revisão D1, R3). Gatilho: a linha
`- [x] (segurança) gatilhos: <lista>` da sessão `### Segurança` das Clarifications do DEFINE, que a `sdd-seguranca`
passa a gravar no modo Define; DEFINE antigo sem ela ⇒ algum Snn da linha `| **Segurança** |` com `rota-publica` ou
`login` no catálogo, e a linha da ficha acrescenta "(o DEFINE não registra os gatilhos)" (revisão D1, R4). Com gatilho ⇒ `- 🔒 App publicado: nota <X> · <n> achado(s): <Snn …> → APP_PUBLICADO.md`; sem gatilho ⇒
`- ℹ️ Site: nota <X>, <n> aviso(s), não vêm desta frente (APP_PUBLICADO.md)`; sem relatório por slot vazio ⇒
`- ℹ️ Conferência do app publicado desligada: preencha security.app_url em sdd/config.yaml`; exit 3 ⇒
`- ℹ️ Conferência do app publicado inconclusiva: <motivo>`. Nunca 🐛; a release a põe em `## Falta` e nunca em `## Alertas`.

**Rationale:** regra determinística e testável em toda máquina; os gatilhos vêm de quem os achou (o passo 1 do modo
Define), porque uma ficha do catálogo lista vários gatilhos e o Snn sozinho erra nos dois sentidos (o S10 tem `login`).

**Alternatives Rejected:**
1. O agente decide lendo o DEFINE - Rejected because não testável.
2. Sempre pendência - Rejected because volta o site inteiro em toda ficha.

**Consequences:**
- A `sdd-seguranca` grava uma linha a mais no DEFINE; a `sdd-define` não muda.
- Sem a linha de gatilhos e sem a linha `| **Segurança** |`, a ficha trata como sem gatilho e diz isso.

---

### Decision 7: Na release, depois do deploy, sem OK novo; exit 2 é a segunda parada

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** a release diz "a única parada possível é o smoke vermelho depois do deploy" (`.agents/skills/sdd-release/SKILL.md:4` e `:269`).

**Choice:** no item 10, quando o smoke depois do deploy roda (deploy confirmado), roda também o script. 0, 1, 3 e 64 ⇒
seguem, com a linha `--ficha`. 2 ⇒ para: "a chave já foi servida; troque-a antes de tudo" e o modo incidente; sem
opção de reverter. O detalhe vai para `references/seguranca.md` (LM-038: a SKILL tem 467 de 500 linhas); a SKILL
ganha no máximo 5 linhas. Sem espera de propagação: o relatório registra data, hora e o commit publicado.

**Rationale:** só lê, então não precisa de OK; chave servida é incidente, e voltar a versão não a desvaza.

**Alternatives Rejected:**
1. Antes do OK - Rejected because o que importa é o que está no ar depois do deploy.
2. Exit 2 como aviso - Rejected because a chave servida a qualquer visitante já é incidente.

**Consequences:**
- A frase da "única parada" muda nos 2 lugares da SKILL e no teste que a fixa.

---

### Decision 8: Versões e starter

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-11-30 |

**Context:** `check-versions.py` exige bump de skill alterada; o starter não tem `sdd/bin/` (LM-035).

**Choice:** `sdd-seguranca` 1.0.4 → 1.1.0 (SKILL, linha da versão na 1ª resposta); `sdd-release` 2.22.0 → 2.23.0. No
starter, troca nova em `scripts/starter/trocas/sdd-seguranca.md` que devolve ao modo app publicado os passos à mão
(sem o script), e a troca da frase do catálogo passa a casar com o texto novo. A `sdd-release` do starter vem de
`references/MODO_INICIANTE.md`, que não cita a segurança: nada muda lá.

**Rationale:** a mesma skill serve o Open (com script) e o starter (à mão) sem duas cópias.

**Alternatives Rejected:**
1. Script também no starter - Rejected because o starter não tem terminal garantido.

**Consequences:**
- `test_gerar_starter.py` roda antes do gate inteiro (LM-035).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/fixtures/seguranca-app/` (8 respostas: `origem`, `correto`, `cors-refletido`, `cors-estrela`, `rastro-404`, `map-env-git`, `cookie`, `forjado`) | Create | casos de teste, sem domínio e sem chave escrita (LM-054); fora do pacote | (general) | None |
| 2 | `.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md` | Modify | fichas S23 e S24; `## Sondas`; frase "dois leitores" | (general) | None |
| 3 | `sdd/bin/seguranca-varredura.sh` | Modify | só o comentário do "único leitor" | (general) | 2 |
| 4 | `sdd/bin/seguranca-app.sh` | Create | o script | (general) | 2 |
| 5 | `sdd/config.example.yaml` | Modify | `security.app_url` e `security.app_dominios`, comentados | (general) | 4 |
| 6 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | modo app publicado, regra e "por quê" reescritos; modo Define grava `(segurança) gatilhos:`; 1.1.0 | (general) | 4 |
| 7 | `.agents/skills/sdd-seguranca/evals/cases.json` e `manifest.json` | Modify | casos e caminhos do modo automático | (general) | 6 |
| 8 | `scripts/starter/trocas/sdd-seguranca.md` | Modify | starter: modo app à mão; frase do catálogo | (general) | 2, 6 |
| 9 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | seção "depois do deploy" e fecho novo | (general) | 4 |
| 10 | `.agents/skills/sdd-release/SKILL.md` | Modify | item 10 chama o script; "duas paradas"; item 14 sem a linha fixa; 2.23.0 | (general) | 9 |
| 11 | `MANIFEST.txt` | Modify | `sdd/bin/seguranca-app.sh` e `tests/test_f36_seguranca_app.py` (LM-037) | (general) | 4, 15 |
| 12 | `docs/security.md` e `docs/pt-BR/security.md` | Modify | a conferência do app publicado | (general) | 4 |
| 13 | `docs/cli-conventions.md` | Modify | saídas 0 · 1 · 2 · 3 · 64 do script novo | (general) | 4 |
| 14 | `tests/test_f18_f20_textos.py` | Modify | o termo fixado da linha antiga vira o texto novo | (general) | 10 |
| 15 | `tests/test_f36_seguranca_app.py` | Create | AT-001 a AT-012 | (general) | 1, 4, 9, 10 |

**Total Files:** 15

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| `urllib` segue 3xx sozinho | `LM-057` | ✔ tratado | Decision 3: redirecionamento à mão, só dentro da lista (#4, AT-006) |
| chave de exemplo bloqueia o S11 | `LM-054` | ✔ tratado | fixtures sem chave escrita; o teste monta o valor na hora (#1, #15) |
| texto com `sdd/bin/` quebra o starter | `LM-035` | ✔ tratado | troca nova (#8); `test_gerar_starter.py` antes do gate |
| arquivo novo sem linha no MANIFEST | `LM-037` | ✔ tratado | #11 no mesmo commit; `publish-gate` antes do gate |
| `sdd-release` no teto de 500 linhas | `LM-038` | ✔ tratado | detalhe em `references/seguranca.md` (#9); SKILL ≤ +5 linhas; `test_conversa.py` antes |
| discover vazio sai 0 | `LM-058` | ✔ tratado | `test -f tests/test_f36_seguranca_app.py` no gate |
| `subprocess` sem `encoding` no Windows | `LM-014` | ✔ tratado | `Sandbox` de `tests/apoio.py` (#15) |
| plataforma por `os.name` | `LM-042` | ✔ tratado | constantes de `tests/apoio.py`; `test_windows.py` junto |
| `PYTHONIOENCODING` mascarando | `LM-030` | ✔ tratado | ambiente do aluno pelo `Sandbox` (#15) |
| fallback silencioso no caminho do Windows | `LM-017` | ✔ tratado | casca copiada da varredura com `lib/python.sh` (#4) |
| saldo da OpenRouter | `LM-008` | N.A. | sem provedor de modelo |
| número de 11 dígitos no pacote | `LM-012` | N.A. | nenhum hash nem id de run nos textos novos |
| teto por grupo de processos | `LM-016` | N.A. | o teto é por requisição (`timeout` do socket), não por sinal |
| gerador com tag em cada arquivo | `LM-022` | N.A. | nenhum gerador novo |
| slot comparado com a mesma fonte | `LM-024` | N.A. | os slots novos não são comparados com outra fonte |
| PATH de links no Windows | `LM-034` | N.A. | os testes não restringem o PATH |
| CRLF em evidência | `LM-048` | N.A. | `APP_PUBLICADO.md` é escrito com `newline="\n"` |
| linha de identificação do modo web | `LM-053` | N.A. | nem `sdd-define`, `sdd-design` nem `sdd-build` mudam |

Varredura rodada em 2026-11-30 com 23 termos do manifest: 18 entradas, 10 tratadas, 8 N.A.

---

## Contrato de aceite

A preencher no Build (passo 1.5 da `sdd-build`): o manifest toca mais de uma camada (script, skills, testes).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–15 | o repositório não tem agentes especialistas; o Build trata direto |

---

## Code Patterns

Sem `sdd/patterns/` neste repositório: `candidato a pattern: sdd/bin (script com rede só de leitura)`.

### Pattern 1: Casca do script (copiada da varredura)

```bash
#!/usr/bin/env bash
# seguranca-app.sh — confere o app publicado como qualquer visitante o vê (GET, HEAD, OPTIONS), só nos domínios do slot.
# USO-INICIO
#   seguranca-app.sh [--raiz DIR] [--catalogo ARQ] [--url URL] [--feature F] [--saida ARQ]
#   seguranca-app.sh --ficha --define DEFINE [--feature F]      a linha da ficha, sem rede
#   0 SEM ACHADO · 1 ACHADOS · 2 CHAVE EXPOSTA · 3 INCONCLUSIVO · 64 ERRO DE USO
# USO-FIM
set -u
_sdd_0="${0//\\//}"
if [ "${_sdd_0%/*}" = "${_sdd_0}" ]; then _sdd_bin=.; else _sdd_bin="${_sdd_0%/*}"; fi
if [ -f "${_sdd_bin}/lib/python.sh" ]; then . "${_sdd_bin}/lib/python.sh"
else sdd_python_pronto() { command -v python3 >/dev/null 2>&1; }; sdd_python_exigir() { :; }
  export PYTHONIOENCODING="${PYTHONIOENCODING:-utf-8}"; fi
exec python3 -B - "$@" <<'PY'
...
PY
```

### Pattern 2: Guardas do cliente HTTP (as linhas que as sabotagens trocam)

```python
METODOS = ("GET", "HEAD", "OPTIONS")
TETO = 30
HSTS_MIN = 15552000          # 180 dias


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None          # LM-057: o 3xx volta como resposta; quem segue é pedir()


def pedir(metodo, url, extra=None):
    if metodo not in METODOS:
        raise RuntimeError("método fora do conjunto")
    host = urllib.parse.urlsplit(url).hostname or ""
    if not dominio_permitido(host):
        return None          # nunca sai da lista
    if ESTADO["n"] >= TETO:
        ESTADO["sem_orcamento"] += 1
        return None
    ESTADO["n"] += 1
    ...
```

### Pattern 3: Saída única (mascarar → escapar → cortar)

```python
def mascarar(valor):
    return "…" + valor[-4:]


def em_codigo(texto):
    maior = max([len(m) for m in re.findall(r"`+", texto)] or [0])
    cerca = "`" * (maior + 1)
    return "%s %s %s" % (cerca, texto, cerca)


def escrever_valor(tipo, valor):
    if tipo == "chave":
        return em_codigo(mascarar(valor))
    if tipo == "cookie":
        valor = so_nome_cookie(valor)
    elif tipo == "arquivo":
        resumo = "%d bytes" % len(corpo_de(valor))
        return em_codigo(resumo)
    elif tipo == "url":
        valor = sem_query(valor)
    texto = valor
    texto = limpar_md(texto)
    return em_codigo(texto[:200])
```

### Pattern 4: Linhas da tabela `## Sondas` (exemplos)

```text
| sonda | ficha | tipo | reprova quando | verde enganoso |
|---|---|---|---|---|
| A13-hsts | S13 | achado | HSTS ausente ou max-age < 15552000 (180 dias); max-age=0 desliga | presente conta como verde, mesmo com max-age=0 |
| A13-csp | S13 | achado | CSP ausente, sem script-src/default-src, ou com unsafe-inline sem nonce nem hash | só upgrade-insecure-requests conta como CSP |
| A13-xss-obsoleto | S13 | limpeza | X-XSS-Protection presente | — |
| A13-coop | S13 | informativo | Cross-Origin-Opener-Policy ausente | — |
| A14-reflexo | S14 | achado | Origin falso refletido com Access-Control-Allow-Credentials: true | só o * é apontado |
| A11-js | S11 | achado | expressão do S11 casa num JS servido pela página | — |
| A23-env | S23 | achado | /.env ou /.git/HEAD responde 200 com conteúdo | — |
| A24-cookie | S24 | achado | Set-Cookie sem Secure ou sem HttpOnly | — |
```

### Pattern 5: Configuration Structure

```yaml
security:
  stack: ""
  max_warnings: 5
  # app_url: a página que a conferência do app publicado lê depois do deploy (https://…). Vazio = desligada.
  app_url: ""
  # app_dominios: outros domínios que ela pode ler (JS, redirecionamento), separados por vírgula. O de app_url já vale.
  app_dominios: ""
```

---

## Data Flow

```text
1. Lê security.app_url e security.app_dominios (vazio ⇒ 64, relatório só com o cabeçalho e a linha ℹ️; URL fora da lista ⇒ 64; 0 requisições)
   │
   ▼
2. Lê o catálogo: fichas (13 linhas) + ## Sondas; sonda ↔ lógica ↔ Snn conferidos (divergência ⇒ 64)
   │
   ▼
3. GET da página (redirecionamento à mão, só na lista); sem resposta ⇒ 3 INCONCLUSIVO, sem nota, relatório só com o cabeçalho
   │
   ▼
4. Sondas fixas: rota inexistente, .map, /.env, /.git/HEAD, OPTIONS com Origin falso
   │
   ▼
5. JS da página nos domínios da lista (até o teto), cada um contra a expressão do S11
   │
   ▼
6. Achados (gravidade da ficha) · limpeza · informativos · não conferidos ⇒ nota nossa e nota por presença
   │
   ▼
7. escrever_valor em tudo ⇒ APP_PUBLICADO.md (4 linhas por achado, verde enganoso, passos à mão S07/S08)
   │
   ▼
8. Saída 0 · 1 · 2 · 3; a release chama --ficha --define e copia a linha
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| App publicado do projeto | HTTP GET/HEAD/OPTIONS | nenhuma (visitante anônimo; sem cookie) |
| `sdd-release` | chamada no item 10 e linha `--ficha` | — |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | script contra servidor local com as respostas gravadas | `tests/test_f36_seguranca_app.py` | `unittest` + `http.server` em thread, `Sandbox` de `tests/apoio.py` | AT-001 a AT-009, AT-011, AT-012: um `test_at0NN_*` cada |
| Texto | `sdd-release`, `references/seguranca.md`, `sdd-seguranca` | `tests/test_f36_seguranca_app.py` | `unittest` | AT-010 |
| Regressão | varredura e catálogo | `tests/test_seguranca_*.py`, `test_f18_f20_textos.py` | suíte inteira | AT-009 |
| Pacote | MANIFEST, versões, starter | `publish-gate.sh`, `check-versions.py`, `test_gerar_starter.py`, `test_conversa.py` | gate | 0 quebra |

O servidor de teste registra cada requisição (método, caminho, `Cookie`) para AT-006 e AT-007; a chave do AT-005 e os
marcadores do AT-008/AT-011/AT-012 são montados na hora (LM-054). O AT-001 usa as linhas de cabeçalho do caso de
origem, sem domínio. O AT-010 roda `--ficha` com 3 DEFINEs (com a linha `gatilhos: rota-publica`, com `gatilhos: dado-de-terceiros` e S10 aplicado, e antigo sem a linha) e com um relatório antigo A+ seguido de uma rodada 3, que precisa dar "inconclusiva". O AT-012 planta uma crase no valor.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/seguranca-app.sh` | `HSTS_MIN = 15552000` | `HSTS_MIN = 0` | `max-age=0` deixa de ser achado |
| `AT-005` | `sdd/bin/seguranca-app.sh` | `return "…" + valor[-4:]` | `return valor` | a chave inteira no relatório |
| `AT-006` | `sdd/bin/seguranca-app.sh` | `return host in PERMITIDOS` | `return True` | requisição a domínio fora da lista (Build: a guarda tem duas camadas, `seguir` e `pedir`; a sabotagem de uma só fica muda, então mira o ponto único `dominio_permitido`) |
| `AT-007` | `sdd/bin/seguranca-app.sh` | `TETO = 30` | `TETO = 300` | mais de 30 requisições numa página com 40 JS |
| `AT-008` | `sdd/bin/seguranca-app.sh` | `valor = so_nome_cookie(valor)` | `valor = valor` | o marcador do cookie no relatório |
| `AT-011` | `sdd/bin/seguranca-app.sh` | `resumo = "%d bytes" % len(corpo_de(valor))` | `resumo = corpo_de(valor)[:80]` | conteúdo do `/.env` na tela e na linha da ficha |
| `AT-012` | `sdd/bin/seguranca-app.sh` | `cerca = "`" * (maior + 1)` | `cerca = "`"` | a crase do valor fecha o trecho de código e o texto forjado sai como markdown vivo (Build: quebra de linha não chega ao relatório, o `urllib` e o `http.client` a descartam; o risco que sobra é a crase, R5) |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Página do slot sem resposta (DNS, recusa, tempo) | exit 3 INCONCLUSIVO, sem nota; a ficha diz "inconclusiva: <motivo>", nunca ✅ | No |
| Uma sonda sem resposta | linha "não conferido" no relatório; nota com "(parcial)" | No |
| Teto atingido | sondas restantes como "não conferido: sem orçamento"; JS como "não lidos: N" | No |
| Slot vazio, URL fora da lista, catálogo ilegível, sonda órfã | exit 64 com a causa e a seta, como a varredura | No |
| Sem Python 3.9 | exit 64 PAROU, mesma mensagem dos outros de `sdd/bin` | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `security.app_url` | string | `""` | página que a conferência lê; vazio = desligada |
| `security.app_dominios` | string | `""` | outros domínios permitidos, separados por vírgula |
| `security.max_warnings` | int | `5` | já existe; vale também para os achados na tela |

---

## Segurança

1. **Onde mora cada segredo:** o script não usa segredo nenhum. Chave achada no JS (S11) ou `/.env` servido (S23) só aparece mascarada ou como tamanho, em toda saída (Decision 5).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco (a S2, que lê tabelas com a chave pública, fica para a versão seguinte).
3. **Credencial de cada agente ou integração:** nenhuma; o script é um visitante anônimo, com teto de 30 requisições, só nos domínios do slot, e o interruptor é o slot vazio.
4. **Cabeçalhos e CORS do host:** N.A. para este repositório (não publica app); é exatamente o que o script confere nos apps dos alunos.
5. **Itens aplicados no Define:** S10 → nenhum valor secreto sai em claro em nenhuma saída, por `escrever_valor` (AT-011). S17 → todo texto vindo do app passa por `limpar_md`, entre crases, cortado, sem query (AT-012).

---

## Desempenho

- N.A. — sem banco: nenhuma tabela, migration, consulta nem função de banco (linha `Desempenho` do DEFINE).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | `APP_PUBLICADO.md` com data, hora, commit publicado e contagem de requisições |
| Metrics | contagem de achados por gravidade e as duas notas, no relatório |
| Tracing | N.A. |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1@claude | Pattern 3 sem ramo de chave; `mascarar` nunca chamada | MED | APLICADA | Pattern 3 e Decision 5 (ramo `chave`) |
| R2@claude | AT-002 (A+ com informativos) contradiz a regra da nota | MED | APLICADA | DEFINE, regra da nota; Decision 4 (informativo fora da nota) |
| R3@claude | `--ficha` podia copiar nota de relatório antigo em 3/64 | MED | APLICADA | Decision 6 (toda rodada regrava); Data Flow 1 e 3; AT-010 no Testing Strategy |
| R4@claude | gatilho pelos Snn diverge do gatilho do DEFINE | MED | APLICADA | auditor discordou, mas o S10 tem `gatilho: login, dado-de-terceiros` (`.agents/skills/sdd-seguranca/references/CATALOGO_SEGURANCA.md:174`); Decision 6 e AT-010; decisão do Roberto |
| R5@claude | barra invertida não escapa crase dentro de código | MED | APLICADA | Decision 5 e Pattern 3 (`em_codigo`); AT-012 planta crase |
| R6@claude | escada da nota sem 2 baixos ou baixo + médio | LOW | APLICADA | DEFINE, regra da nota; Decision 4 |

Rodada D1 (`EXTERNAL_REVIEW_20261130-181708`): revisor `codex` sem achados em 24 s (não conta como revisão); 2º revisor
`claude` (mesmo fornecedor do autor) com os 6 achados; auditor `openrouter:deepseek/deepseek-v4-flash` de acordo em 5,
contra no R4. Custo US$ 0,65.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-11-30 | design-agent | Initial version |
| 1.1 | 2026-11-30 | design-agent | Revisão D1: R1 a R6 aplicados (escada da nota, informativo fora da nota, toda rodada regrava, gatilhos gravados pela sdd-seguranca, código com cerca de crases, ramo da chave) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F36_SEGURANCA_APP.md`
