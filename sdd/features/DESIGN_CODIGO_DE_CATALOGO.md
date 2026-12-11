# DESIGN: F59 — Código de catálogo (s1: o gravador dá o código da frente)

> Como construir o que `sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` contratou (AT-001 a AT-008). O gravador calcula o
> código `F<n>` a cada tentativa, sobre a padrão que acabou de buscar; ficha e investigação trazem o marcador
> `{{CODIGO}}`; o lint ganha dois avisos; as skills deixam de escolher o número.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s1) |
| **Date** | 2026-12-11 |
| **Author** | design-agent |
| **DEFINE** | `sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 skill sdd-roadmap (Incluir / Abrir frente)
        │  incluir --nome N --features A [--ficha f] [--investigacao i] [--push]      (sem ID: Decision 3)
        ▼
 roadmap-gravar.sh ─────────────────────────────────────────────────────────────────────────────────┐
   argumentos → POS vazio no incluir (posicional ⇒ 64, antes da rede)                                │
   for tentativa in (1, 2):                                                                         │
     buscar() ──► base (origin/<padrão>), texto da fila                                             │
     proximo_codigo(base, texto) ──► F<max+1>  (IDs F<n> da fila ∪ sdd/frentes/F<n>.md ∪            │
     │                                          sdd/investigacoes/F<n>.md em <base>)    Decision 1  │
     preparar(FID): MSG, CAMINHO_FICHA, CAMINHO_INVEST, ficha e investigação com                    │
     │              {{CODIGO}} → FID (Decision 2), validar_ficha(texto já trocado)                  │
     aplicar(texto) ──► fila nova com "## FID Nome"                                                 │
     validar(novo) ──► roadmap.sh lint --so-fila (juiz de sempre)                                   │
     sem --push: diff + "CODIGO PROVISÓRIO: FID …" → exit 0                                         │
     push ok: "CODIGO: FID" + "ENVIADO: …" → exit 0                                                 │
     push recusado: volta ao topo; o código é recalculado (Decision 4) ─────────────────────────────┘

 roadmap.sh lint (com git)
   primeiro_commit_da_frente(fid) → (sha, data)   (o mesmo -G "^## <ID>( |$)" do cadastro da F40)
   ordem dos commits da fila → frente em texto cadastrada depois da 1ª F<n> ⇒ AVISO   (Decision 5)
   ID F0… ⇒ AVISO
```

---

## Components

| Componente | Muda | Responsabilidade |
|---|---|---|
| `roadmap-gravar.sh` | sim | alocar o código, trocar o marcador, recalcular no reenvio, dizer o código na saída |
| `roadmap.sh` | sim (só o lint e um helper) | dois avisos novos; `cadastro()` passa a usar o helper com cache, mesma saída |
| `FICHA_FRENTE_TEMPLATE.md` | sim | título com `{{CODIGO}}`; comentário com o `incluir` sem ID |
| skills `sdd-roadmap`, `sdd-new-session` | sim | `incluir` sem ID, código lido da linha `CODIGO:` e mostrado no Status |
| docs EN/PT da fila | sim | o `incluir` novo, o marcador, a regra do número, o aviso do lint |

---

## Key Decisions

### Decision 1: O número sai da padrão buscada, a cada tentativa

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** D3 da ficha: um alocador só, o gravador, que já grava por commit sobre a `origin/<padrão>` recém-buscada.
O número precisa ser o próximo **naquele** estado da padrão, não no da worktree.

**Choice:** `proximo_codigo(base, texto)` = `"F%d" % (1 + max(nums))`, com `nums` = os `n` de todo ID `^F([1-9][0-9]*)$`
em `Fila(texto).ids()` mais os nomes `^F([1-9][0-9]*)\.md$` de
`git ls-tree --name-only <base> -- sdd/frentes/ sdd/investigacoes/`; sem nenhum, `max` = 0 ⇒ `F1`. IDs com zero à
esquerda (`F059`) e IDs em texto não contam.

**Rationale:** a fila nunca perde frentes pelo gravador (não há verbo de remover), mas uma ficha ou investigação solta
(o lint já avisa) ocuparia o número; contá-las evita que o `incluir` caia na recusa "já existe a ficha".

**Alternatives Rejected:** 1. Contador numa chave da fila (`- proximo: 61`) — rejeitada porque é chave nova, e o leitor
de pacote velho recusaria a fila. 2. Menor número livre (preencher buracos como o F43) — rejeitada porque o número
de uma frente apagada à mão voltaria a ser usado com outro significado.

**Consequences:** buracos na numeração ficam (F43 nunca volta) · nenhuma colisão entre worktrees, porque o push sem
`--force` só aceita sobre a padrão de que o número saiu.

### Decision 2: Marcador `{{CODIGO}}` na ficha e na investigação

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** a ficha e a investigação são escritas pelo agente antes de o código existir, e o código pode mudar no
reenvio. O `<ID>` do molde não serve, porque aparece em texto que cita caminhos (`sdd/frentes/<ID>.md`, a própria
investigação da F59).

**Choice:** o token literal `{{CODIGO}}`. No `incluir`, a cada tentativa, `texto.replace("{{CODIGO}}", FID)` na ficha
e na investigação, **antes** de `validar_ficha`, do diff e do commit. Regra do título: no `incluir --ficha`, se a ficha
tem uma linha `# ` (título), a 1ª delas tem de conter `{{CODIGO}}`; senão, recusa 2 ("o título da ficha traz um
código escrito à mão; use `{{CODIGO}}`"), sem buscar. Nos verbos `ficha <ID>` e `investigacao <ID>`, o marcador vira o
`<ID>` dado (a mesma ficha serve nos dois caminhos).

**Rationale:** `{{…}}` não aparece em nenhuma ficha ou investigação da padrão (conferido em 2026-12-11) e não é
sintaxe de markdown; troca simples, sem regex.

**Alternatives Rejected:** 1. Reescrever o primeiro token do título — rejeitada porque o código também aparece no
Prompt de início ("Abra a frente F59"), que a troca do título não pega. 2. Exigir o marcador também no corpo —
rejeitada porque uma ficha pode não citar o código fora do título.

**Consequences:** a skill escreve `{{CODIGO}}` onde citaria o número · ficha sem título continua aceita (o
`ficha --checar` aceita hoje).

### Decision 3: `incluir` sem ID; posicional é erro de uso

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** D3: o agente não escolhe o número. Aceitar `incluir F60` "se for o próximo" manteria dois caminhos e a
colisão no reenvio.

**Choice:** `incluir` usa `exige(0, "--nome e --features, sem o ID: o gravador dá o código")`. A seta da recusa:
"tire o ID: o gravador dá o código da frente (F<n>, o próximo número)". O exemplo do erro "incluir pede --nome e
--features" deixa de citar `F35`. O 64 sai antes de `buscar()`: nada vai à rede.

**Rationale:** um alocador só; worktree com pacote velho ainda grava com ID escrito, e o lint (Decision 5) avisa se ela
gravar ID em texto.

**Alternatives Rejected:** 1. Aceitar ID `F<n>` igual ao calculado — rejeitada porque obriga a skill a adivinhar o
número e falha no reenvio. 2. Aceitar ID em texto (nome) — rejeitada porque é o caso que a F59 corrige.

**Consequences:** os testes das F33/F38/F40 que chamam `incluir F3 …` passam a chamar sem ID (Decision 7) · script de
aluno com ID quebra com uma mensagem que diz o conserto.

### Decision 4: Estado por tentativa e "o código mudou" no reenvio

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** hoje `MSG`, `CAMINHO_FICHA`, `CAMINHO_INVEST` e o nome do arquivo de `validar_ficha` saem de `POS[0]`,
calculados uma vez. No `incluir` o código só existe depois de `buscar()` e pode mudar na 2ª tentativa
(`roadmap-gravar.sh`, laço das linhas 625–699).

**Choice:** uma função `preparar(fid)` define, a cada tentativa, `FID`, `MSG`, `CAMINHO_FICHA`, `CAMINHO_INVEST`,
`FICHA_DA_VEZ` e `INVEST_DA_VEZ` (texto já trocado). Nos outros verbos, `preparar(POS[0])` uma vez, antes do laço, e
nada muda para eles. No `incluir`:

- tentativa 1: `primeiro = (texto, novo, ficha_atual, invest_atual, FID, FICHA_DA_VEZ, INVEST_DA_VEZ)`;
- tentativa 2, **detecção de "o 1º push entrou"**: a ponta buscada (`base`) é o **próprio commit** que a 1ª
  tentativa montou e enviou (`base == commit_1`) ⇒ `ENVIADO` com `CODIGO: <1º>`, exit 0; conteúdo igual vindo de
  outra sessão não conta como o nosso envio (revisão do DESIGN, N1). Nos outros verbos fica a regra de hoje (texto
  igual ⇒ `ENVIADO`, exit 0): o resultado é o pedido, e o teste `test_envio_que_ja_tinha_entrado_sai_0` da F33 S2 a
  fixa (ajuste no build);
- senão, recalcula: `fid2 = proximo_codigo(...)`; se `fid2 != primeiro[4]`, imprime
  `⚠️  o código mudou: F60 → F61 (outra sessão incluiu uma frente)` e segue com `preparar(fid2)`. As travas de
  "a ficha desta frente mudou" (linhas 643–646) não valem no `incluir`: o caminho é novo por construção.
- `ficha_atual` e `invest_atual` são lidos no caminho do código da vez; se existirem (ficha solta com o número que a
  Decision 1 não viu, o que não deve acontecer), a recusa 2 de hoje continua.

**Rationale:** recalcular é o pedido do DEFINE (AT-002); a frase "o código mudou" evita que a skill mostre o número
provisório antigo.

**Alternatives Rejected:** 1. Parar com 20 quando outra sessão incluiu uma frente — rejeitada porque a inclusão de
outra frente não conflita com a nossa; reaplicar é seguro. 2. Recalcular só a fila e deixar a ficha com o código velho
— rejeitada porque a ficha iria para `sdd/frentes/F60.md` com a frente F61 (o defeito do AT-002).

**Consequences:** a saída tem `CODIGO:` sempre igual ao código gravado · duas recusas seguidas continuam 20.

### Decision 5: Avisos do lint por ordem de commit, não por data

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** "frente nova sem número" precisa de um marco. A data do `cadastro` (F40) é por dia, e várias frentes
entram no mesmo dia.

**Choice:** helper `primeiro_da_frente(fid)` (com cache) devolve `(sha, data)` do 1º commit da padrão em que a fila
ganhou `^## <ID>( |$)`, com o mesmo `git log --reverse -G` do `cadastro()` e `--format=%H %ci`; o `cadastro()` passa a
ler a data dali (mesma saída). A ordem vem de `git rev-list --reverse <REF> -- sdd/ROADMAP.md` (índice por sha). Avisos:

1. frente cujo ID não casa `^F[1-9][0-9]*$`, com sha de cadastro **depois** do menor sha de cadastro entre as frentes
   `F<n>` ⇒ `⚠️  AVISO · frente <ID> com código fora do molde F<n>, cadastrada depois da <Fk>` → "frente nova recebe
   o código do gravador (roadmap-gravar.sh incluir, sem ID); a pasta com pacote velho grava ID escrito: atualize o
   pacote nela";
2. ID `^F0[0-9]+$` ⇒ `⚠️  AVISO · frente <ID> com zero à esquerda` → "o código não tem zeros à esquerda (F59, não
   F059); o nome continua valendo".

Sem cadastro (frente só no ensaio `--fila`, ou fila sem commit) ⇒ sem o aviso 1. No `--so-fila` nenhum dos dois
roda (o lint sai antes, como hoje).

**Rationale:** o sha dá ordem total; o `-G` já é pago pelo `cadastro` do JSON, e o cache evita a 2ª chamada.

**Alternatives Rejected:** 1. Data do cadastro — rejeitada porque empata no mesmo dia. 2. Posição na fila — rejeitada
porque a posição é prioridade, não idade.

**Consequences:** as 30 frentes em texto de um projeto antigo não geram aviso até ele ter a 1ª `F<n>` · um aviso a
mais por frente gravada por pacote velho.

### Decision 6: A saída diz o código numa linha própria

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** a skill precisa do código para o Status e para a ficha (`ficha <ID> --prompt`); ler de dentro de
`ENVIADO: … (roadmap: incluir F60)` acopla a skill à mensagem do commit.

**Choice:** no `incluir`, antes do `ENVIADO`, a linha `CODIGO: F60`; sem `--push`, depois do diff,
`CODIGO PROVISÓRIO: F60 (pode mudar no envio, se outra sessão incluir uma frente antes)`. A mensagem do commit
continua `roadmap: incluir F60`.

**Rationale:** linha fixa, fácil de achar pela skill e pelo teste.

**Alternatives Rejected:** 1. Só a mensagem do commit — rejeitada pelo acoplamento. 2. JSON na saída — rejeitada:
nenhum outro verbo do gravador fala JSON.

**Consequences:** um contrato de saída novo, documentado na skill e nas docs.

### Decision 7: Testes antigos passam a incluir sem ID

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** 15 chamadas `incluir F<n> …` em `test_f33s2`, `test_f33s3`, `test_f38` e `test_f40` quebram com a
Decision 3.

**Choice:** cada chamada perde o ID. A fila de teste tem F1 e F2, então o código dado é F3, o que essas chamadas já
usavam; as asserções seguem iguais. Casos que dependiam do ID escolhido mudam de alvo:
`incluir F1 … # id repetido` (F33S2) vira o caso do ID posicional (64); `incluir F0 --antes-de F1` passa a esperar
`## F4` antes de `## F1`, porque o F3 já entrou no mesmo teste; o caso `incluir F4` depois da outra sessão (F33S2,
linha 229) continua esperando `## F4 Quatro`: a 1ª tentativa calcula F3, a outra sessão grava F3 e o recálculo dá F4 (o próprio cenário do AT-002).

**Rationale:** os testes antigos continuam provando o que provavam (posição, ficha, investigação, reenvio), agora pelo
caminho único.

**Alternatives Rejected:** 1. Deixar o posicional aceito só nos testes (variável de ambiente) — rejeitada porque
seria um caminho que o aluno não usa, testado no lugar do real.

**Consequences:** o diff dos testes antigos é mecânico, e o Build confere cada um.

### Decision 8: Versões

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** as skills `sdd-roadmap` (1.3.0) e `sdd-new-session` (1.15.0) mudam de texto, e o `check-versions.py`
exige subir a versão. Três testes fixam `1.15.0` (LM-061).

**Choice:** `sdd-roadmap` 1.4.0 · `sdd-new-session` 1.16.0 · Open v2.48.0 (minor: o comportamento do `incluir` muda) ·
os testes `test_matriz_new_session.py`, `test_f14_textos.py` e `test_f16_textos.py` passam a fixar 1.16.0.

**Rationale:** a worktree com pacote velho continua funcionando (a fila não mudou de formato); só deixa de alocar.

**Alternatives Rejected:** 1. Major — rejeitada porque nenhum formato muda, só a forma de chamar um verbo.

**Consequences:** `grep -rnF '1.15.0' tests` e `grep -rnF '1.3.0' tests` antes do gate (LM-061).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/roadmap.sh` | Modify | `primeiro_da_frente` com cache; `cadastro` por ele; avisos do código fora do molde e do zero à esquerda (Decision 5) | (general) | None |
| 2 | `sdd/bin/roadmap-gravar.sh` | Modify | `incluir` sem ID, `proximo_codigo`, `preparar`, marcador, recálculo, linhas `CODIGO` (Decisions 1–4, 6); uso no cabeçalho | (general) | 1 |
| 3 | `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | Modify | título `# {{CODIGO}} <nome da frente>`; comentário com o `incluir` sem ID | (general) | 2 |
| 4 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | verbos e modos Incluir e Abrir frente sem ID; `{{CODIGO}}` na ficha; código da linha `CODIGO:` no Status; v1.4.0 | (general) | 2, 3 |
| 5 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | Passo 3: o código da frente na resposta; v1.16.0 | (general) | 4 |
| 6 | `docs/fronts-queue.md` | Modify | `incluir` sem ID, marcador, regra do número, aviso do lint | (general) | 2 |
| 7 | `docs/pt-BR/fronts-queue.md` | Modify | o mesmo, em português | (general) | 2 |
| 8 | `tests/test_f59_codigo_de_catalogo.py` | Create | AT-001 a AT-008 sobre remoto temporário (base `test_f40`/`test_f38`/`test_f33s2`) | (general) | 1, 2, 3, 4, 5, 6, 7 |
| 9 | `tests/test_f33s2_roadmap_ligacao.py` | Modify | `incluir` sem ID; casos de ID repetido, `F0` e reenvio (Decision 7) | (general) | 2 |
| 10 | `tests/test_f33s3_roadmap_quadro.py` | Modify | `incluir` sem ID | (general) | 2 |
| 11 | `tests/test_f38_ficha_da_frente.py` | Modify | `incluir` sem ID | (general) | 2 |
| 12 | `tests/test_f40_quadro_datas_investigacao.py` | Modify | `incluir` sem ID | (general) | 2 |
| 13 | `tests/test_matriz_new_session.py` | Modify | versão 1.16.0 | (general) | 5 |
| 14 | `tests/test_f14_textos.py` | Modify | versão 1.16.0 | (general) | 5 |
| 15 | `tests/test_f16_textos.py` | Modify | versão 1.16.0 | (general) | 5 |
| 16 | `scripts/starter/trocas/sdd-new-session.md` | Modify | a troca do starter acompanha a linha nova do item 5 da `sdd-new-session` (achado no build: os testes do starter da F33 casam o trecho) | (general) | 5 |

**Total Files:** 16

---

## Landmines aplicáveis

Varredura rodada em 2026-12-11 (`playbook-lint.sh --grep` nos termos roadmap-gravar, push, fila, ficha, lint, incluir,
regex, SKILL.md, bash 3.2, python, Windows, exit 0, baseline, sabotagem); entradas inteiras abertas.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação fica verde com `if (true)` | LM-001 | ✔ tratado | os testes executam o gravador num remoto temporário, com o caso que passa e o que falha; sabotagens abaixo |
| Asserção sem baseline vermelho não prova nada | LM-002 | ✔ tratado | cada classe roda contra o gravador de `origin/main` antes do código (o AT-007 é o contrato que fica, verde nos dois lados) |
| `unittest discover` sem teste sai 0 no Python 3.9 | LM-058 | ✔ tratado | o gate começa por `test -f tests/test_f59_codigo_de_catalogo.py` |
| Versão de skill fixada em testes | LM-061 | ✔ tratado | Decision 8: manifest 13–15; `grep -rnF` das versões antigas antes do gate |
| `SKILL.md` com teto de 500 linhas | LM-038 | ✔ tratado | `sdd-roadmap` tem 211 e `sdd-new-session` 462: o texto novo da `sdd-new-session` cabe em ≤ 3 linhas, trocando, não somando |
| Contagem fixa de perguntas de decisão | LM-044, LM-063 | ✔ tratado | nenhuma pergunta nova: a do Abrir frente muda só o texto de uma opção ("o código é dado pelo gravador") |
| `subprocess` sem `encoding` no Windows | LM-014 | ✔ tratado | o teste usa `self.roda` de `tests/apoio.py` (já com encoding); o gravador já reconfigura a saída (LM-015) |
| Plataforma por `os.name` nos testes | LM-042 | ✔ tratado | o teste novo não pergunta plataforma; se precisar, importa de `tests/apoio.py` |
| Sabotagem com `git checkout --` apaga conserto não commitado | LM-009 | ✔ tratado | o Build commita antes de rodar as sabotagens |
| Camada nova cala a sabotagem da antiga | LM-068 | ✔ tratado | as sabotagens miram a única camada de cada AT (o `+1`, o `replace`, o recálculo, o `exige(0)`) |
| PYTHONIOENCODING, executor que mascara | LM-015, LM-030 | N.A. | nenhum script `.py` novo chamado direto; o gravador é bash + heredoc, já protegido |
| Exceções do lint por linha | LM-023 | N.A. | os avisos novos não têm lista de exceções |
| Regex de prosa, juiz de LLM, e-mail, links | LM-026, LM-028, LM-046, LM-062 | N.A. | os regexes novos são de ID curto (`^F[1-9][0-9]*$`), ancorados e sem quantificador aninhado |
| Migration "aplicada" por exit 0 | LM-004 | N.A. | sem banco |
| Vigia de tempo, links simbólicos, CRLF de evidência, caminho do Windows | LM-016, LM-017, LM-034, LM-048 | N.A. | nada de teto por sinal, PATH montado, evidência copiada nem `$0` novo |
| Aviso "dito uma vez" calado por `2>/dev/null` | LM-019 | N.A. | nenhuma chamada nova a `sdd_python_pronto` |

---

## Contrato de aceite

N.A. (1 camada: scripts de terminal e texto de skill; sem a 2ª camada que pede a negociação).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–15 | o projeto não tem agentes especialistas; o Build trata direto |

---

## Code Patterns

Sem `sdd/patterns/` para scripts do pacote; snippets abaixo. Candidato a pattern: `gravador` (estado por tentativa).

### Pattern 1: O próximo código

```python
CODIGO = re.compile(r"^F([1-9][0-9]*)$")
MARCADOR = "{{CODIGO}}"


def proximo_codigo(base, texto):
    """Decision 1: 1 + o maior n entre os IDs F<n> da fila e as fichas e investigações F<n>.md da padrão."""
    nums = [int(m.group(1)) for m in (CODIGO.match(i) for i in (Fila(texto).ids() if texto else [])) if m]
    for nome in git_ok("ls-tree", "--name-only", base, "--", FICHAS + "/", INVESTIGACOES + "/").splitlines():
        m = CODIGO.match(os.path.basename(nome)[:-3]) if nome.endswith(".md") else None
        if m:
            nums.append(int(m.group(1)))
    return "F%d" % (max(nums or [0]) + 1)
```

### Pattern 2: Estado por tentativa

```python
def preparar(fid):
    global FID, MSG, CAMINHO_FICHA, CAMINHO_INVEST, FICHA_DA_VEZ, INVEST_DA_VEZ
    FID = fid
    MSG = "roadmap: %s %s" % (VERBO, fid)
    CAMINHO_FICHA = "%s/%s.md" % (FICHAS, fid)
    CAMINHO_INVEST = "%s/%s.md" % (INVESTIGACOES, fid)
    FICHA_DA_VEZ = FICHA_NOVA.replace(MARCADOR, fid) if FICHA_NOVA is not None else None
    INVEST_DA_VEZ = INVEST_NOVA.replace(MARCADOR, fid) if INVEST_NOVA is not None else None
    if FICHA_DA_VEZ is not None:
        validar_ficha(FICHA_DA_VEZ)   # o arquivo temporário passa a se chamar <fid>.md
```

### Pattern 3: Título da ficha com o marcador

```python
def titulo_sem_marcador(texto):
    for l in texto.splitlines():
        if l.startswith("# ") or l == "#":
            return MARCADOR not in l
    return False   # ficha sem título: aceita
```

---

## Data Flow

1. A skill monta a ficha com `# {{CODIGO}} <nome>` e o Prompt de início com `{{CODIGO}}`, e roda `incluir … --ficha f`
   sem `--push`: vê o diff e `CODIGO PROVISÓRIO: F60`.
2. Com o OK, roda o mesmo com `--push`: `buscar()` → `proximo_codigo` → `preparar` → `aplicar` → `validar` →
   `montar_commit` (fila + `sdd/frentes/F60.md` + `sdd/investigacoes/F60.md`) → push.
3. Push recusado: `buscar()` de novo; o 1º entrou? ⇒ fim 0; senão recalcula (F61), avisa e envia.
4. A skill lê `CODIGO: F61` e mostra "frente F61" no Status; a `sdd-new-session` repete o código na resposta.

---

## Integration Points

| Sistema | Contato | Muda? |
|---|---|---|
| Remoto git (`origin/<padrão>`) | fetch e push sem força | não |
| `roadmap.sh lint --so-fila` (juiz do gravador) | chamado com a fila nova | não |
| `quadro --json` / plataforma | — | não (a s1 não acrescenta chave; AT-007) |
| Worktree com pacote velho | lê a fila gravada pelo novo | não: formato 1, sem chave nova |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | gravador e leitor sobre remoto bare temporário | `tests/test_f59_codigo_de_catalogo.py` | `unittest` (Python 3.9, `/bin/bash`) | AT-001 a AT-008, uma classe `AT0NN_*` cada |
| Regressão | suítes das F33, F38, F40 com `incluir` sem ID | manifest 9–12 | `unittest` | verdes |
| Suíte inteira | tudo | `tests/` | `unittest discover` | verde no piso |

Blocos por AT (cada um imprime `AT-0NN ✅|❌ <resumo> (PASS a · FAIL b)`):

- **AT-001** — fila F1, F2 ⇒ F3; fila com ficha solta `sdd/frentes/F9.md` ⇒ F10; fila só com IDs em texto
  (`LOJA`, `BLOG`) ⇒ F1; fila com `F059` ⇒ não conta (F3). Saída com `CODIGO: F<n>` e `ENVIADO`.
- **AT-002** — `outra_sessao()` (helper da F33S2) inclui `## F3` entre a busca e o push; o gravador envia `F4`, com
  `sdd/frentes/F4.md` cujo título tem `F4`, nenhum `sdd/frentes/F3.md` nosso, e a frase "o código mudou: F3 → F4".
  Caso "o 1º push entrou": hook que aceita o push e devolve erro ⇒ exit 0, uma frente só.
- **AT-003** — ficha e investigação com `{{CODIGO}}` no título e no corpo ⇒ 0 marcadores nos arquivos da padrão e o
  código nos dois; ficha com `# F77 Agenda` ⇒ exit 2, nada no remoto; `ficha F1 --de` com marcador ⇒ `F1` no texto.
- **AT-004** — `incluir F3 --nome …` ⇒ 64, `RESULTADO: ERRO DE USO`, a seta "tire o ID", remoto intocado e
  nenhum fetch (o remoto pode até não existir).
- **AT-005** — sem `--push`: exit 0, `CODIGO PROVISÓRIO: F3 (pode mudar no envio…`, remoto intocado.
- **AT-006** — fila com `F1`, depois `LOJA` (commit posterior) ⇒ aviso citando `LOJA`; `BLOG` cadastrada antes de
  `F1` ⇒ sem aviso; `F059` ⇒ aviso de zero à esquerda; exit 0; `--so-fila` sem esses avisos.
- **AT-007** — fila com IDs em texto: `feature`, `mover`, `editar`, `encerrar`, `descartar`, `ficha`,
  `investigacao` saem 0; `estado --json` e `quadro --json` iguais aos do `roadmap.sh` de `origin/main` (extraído com
  `git show origin/main:sdd/bin/roadmap.sh` para um arquivo temporário) na mesma fila.
- **AT-008** — skills e docs: `sdd-roadmap` sem "próximo número livre", com `incluir --nome` (sem `<ID>` depois de
  `incluir`), `{{CODIGO}}` e `CODIGO:`; `sdd-new-session` com o código na resposta; docs EN/PT com `incluir --nome` e
  `{{CODIGO}}`.

**Sabotagens** (a fila e a ficha são dado publicado: superfície de risco; uma por AT de comportamento):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/roadmap-gravar.sh` | `return "F%d" % (max(nums or [0]) + 1)` | `return "F%d" % (max(nums or [0]) + 2)` | F5 em vez de F3 |
| `AT-002` | `sdd/bin/roadmap-gravar.sh` | `        fid = proximo_codigo(base, texto)` | `        fid = primeiro[4] if primeiro else proximo_codigo(base, texto)` | F3 repetido, ou ficha em `F3.md` com a frente F4 |
| `AT-003` | `sdd/bin/roadmap-gravar.sh` | `FICHA_NOVA.replace(MARCADOR, fid)` | `FICHA_NOVA` | `{{CODIGO}}` na ficha gravada |
| `AT-004` | `sdd/bin/roadmap-gravar.sh` | `    if POS:` | `    if False:` | incluir com ID não sai 64 |
| `AT-006` | `sdd/bin/roadmap.sh` | `if fsha in ORDEM_FILA and ORDEM_FILA[fsha] > primeira_numerada:` | `if False:` | o aviso de `LOJA2` some |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| ID posicional no `incluir` | 64, antes da rede, seta "tire o ID" | No |
| Título da ficha sem o marcador | 2, antes da rede, seta "use `{{CODIGO}}` no título" | No |
| Push recusado (outra sessão incluiu) | recalcula o código e reenvia uma vez; avisa "o código mudou" | Yes (1) |
| Push recusado duas vezes | 20, nada enviado (como hoje) | No |
| Ficha já existe no caminho do código (ficha solta não contada) | 2 (recusa de hoje) | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova; `project.default_branch` continua dizendo a padrão |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo novo; o push usa a credencial git de sempre.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — o gravador continua só com fetch e push sem `--force`.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** N.A. — a linha Segurança do DEFINE é N.A.

---

## Desempenho

N.A. — sem banco. Custo novo: um `git ls-tree` por tentativa no gravador e, no lint, um `git rev-list` da fila (o
`-G` por frente já é pago pelo `cadastro`, agora com cache).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | linhas `CODIGO:` / `CODIGO PROVISÓRIO:` / "o código mudou" na saída do gravador; avisos do lint |
| Metrics | — |
| Tracing | o commit `roadmap: incluir F<n>` na padrão |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 | aspas duplas internas no `cmd` do Verify Gate invalidariam o YAML | MED | REBATIDA_EVIDENCIA | o `verify-gate.sh` não carrega YAML: `field()` lê a linha e tira só as aspas das pontas (`sdd/bin/verify-gate.sh:240-245`); `verify-gate.sh --print` mostra o `cmd` íntegro; a mesma forma no DEFINE da F40 (`sdd/archive/F40_QUADRO_DATAS_INVESTIGACAO/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md:110`), publicada |
| N1 | "1º push entrou" por igualdade de texto daria falso positivo se outra sessão gravasse o mesmo conteúdo | HIGH | APLICADA | Decision 4: a detecção passa a ser `base == commit_1` (o sha que esta sessão enviou); teste `AT002_Reenvio.test_primeiro_envio_entrou_e_nao_duplica` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-11 | design-agent | Decisions 1–8, manifest de 15 arquivos |
| 1.2 | 2026-12-11 | build | manifest 16 (troca do starter); Decision 4: a regra antiga do texto igual fica nos outros verbos; sabotagens com os trechos do código |
| 1.1 | 2026-12-11 | design-agent | revisão D1 (codex + deepseek, EXTERNAL_REVIEW_20261211-135058): N1 aplicada na Decision 4; R1 rebatida |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CODIGO_DE_CATALOGO.md`
