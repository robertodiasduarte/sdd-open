# DESIGN: F59 — Código de catálogo (s2: o código da feature e da fatia)

> Como construir o que `sdd/features/DEFINE_CODIGO_DE_CATALOGO_s2.md` contratou (AT-001 a AT-008). O leitor da fila
> ganha uma função só, `posicao(feature)`, de onde saem o verbo `codigo`, as chaves novas do JSON e o aviso do lint;
> o molde do DEFINE, o ledger e as 4 skills de fase passam a gravar e mostrar o código lido do verbo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59, slice s2) |
| **Date** | 2026-12-11 |
| **Author** | design-agent |
| **DEFINE** | `sdd/features/DEFINE_CODIGO_DE_CATALOGO_s2.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd/ROADMAP.md (origin/<padrão>)
        │ ler_fila() → FRENTES (cada uma com features em ordem)
        ▼
 posicao(x) ──► (frente, k)   k = posição de x na linha features, a partir de 1       (Decision 1)
 codigo_da_feature(x) ──► "F<n>.<k>" se a frente casa ^F[1-9][0-9]*$, senão None
 alvo_do_nome(nome) ──► (feature, fatia): nome inteiro primeiro; senão sem o sufixo _s<m>
        │
        ├── roadmap.sh codigo <FEATURE>   (logo depois de ler a fila; não lê o disco)       (Decision 1)
        │      0  "CODIGO: F59.1" ou "CODIGO: F59.1/s2"
        │      10 fora da fila, ou frente com ID em texto (sem linha CODIGO:)
        │      11 sem fila · 2 fila malformada (como todo verbo) · 64 nome fora do molde
        │
        ├── documento() do estado/quadro --json                                              (Decision 2)
        │      frente: + "codigos": {feature: "F<n>.<k>", …} | null (ID em texto)
        │      fatias[i]: + "codigo": "F<n>.<k>/s<m>" | null
        │
        └── lint (disco da padrão)                                                           (Decision 3)
               DEFINE_<tok>.md em sdd/features/ e sdd/archive/*/  → linha | **Código** | …
               sdd/releases/<F>/*.yaml                             → feature_codigo: …
               parte F<n>.<k> gravada ≠ codigo_da_feature  ⇒  AVISO citando o arquivo (exit 0)

 skills sdd-define · sdd-design · sdd-build · sdd-release                                    (Decisions 4 e 5)
        roadmap.sh codigo <FEATURE> saiu 0 ⇒ Status termina com " · F59.1/s2"
        sdd-define grava a linha Código; sdd-release grava feature_codigo; exit ≠ 0 ⇒ ficam de fora
```

---

## Components

| Componente | Muda | Responsabilidade |
|---|---|---|
| `roadmap.sh` | sim | `posicao`, `codigo_da_feature`, `alvo_do_nome`; verbo `codigo`; `codigos` e `codigo` no JSON; aviso do lint |
| `DEFINE_TEMPLATE.md` (`sdd/templates/`) | sim | linha `Código` na Metadata, com a regra de omitir |
| skills de fase | sim | regra do código no fim do Status; `sdd-define` grava a linha, `sdd-release` grava o campo |
| `references/ledger.md` da `sdd-release` | sim | `feature_codigo` no exemplo e na regra |
| docs EN/PT da fila | sim | o verbo, a regra da posição, as chaves do JSON e o aviso |
| `web/assets/DEFINE_TEMPLATE.md` da `sdd-define` | não | o modo web não tem terminal nem `roadmap.sh` (Decision 4) |

---

## Key Decisions

### Decision 1: Uma função de posição e o verbo antes do disco

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** o código sai da posição da feature na fila (D1 da frente). Três lugares precisam dele (verbo, JSON, lint),
e as skills chamam o verbo a cada fase: ele tem de ser rápido e dar sempre a mesma resposta que o JSON.

**Choice:** `posicao(x)` percorre `FRENTES` e devolve `(frente, k)`; `codigo_da_feature(x)` monta `F<n>.<k>` só quando
o ID da frente casa `^F[1-9][0-9]*$` (a constante `CODIGO` do lint da s1 sobe para o topo do script e é reusada).
`alvo_do_nome(nome)` tenta o nome inteiro primeiro e só então tira o sufixo `_s<m>` (`^(.+)_s([1-9][0-9]*)$`), o que
garante a A-002 mesmo que um dia uma feature se chame `X_s2`. O verbo `codigo <FEATURE>` entra na lista de comandos,
recebe o nome como posicional (como o `<ID>` da `ficha`) e roda logo depois do bloco que reprova a fila malformada,
antes de `resolver_corte()` e de toda leitura de disco. `--json` com `codigo` é erro de uso (regra que já existe).

**Rationale:** uma fonte só para os três consumidores; o verbo custa um `git show` da fila.

**Alternatives Rejected:** 1. Gravar o código na fila (`- codigos:`) — rejeitada porque o DEFINE proíbe chave nova na
fila e a posição já é a informação. 2. Calcular no gravador — rejeitada porque as skills leem do leitor, que não grava.

**Consequences:** o código muda se alguém reordenar a linha `features` à mão (o gravador só acrescenta: A-001); o lint
da Decision 3 avisa. Fila malformada sai 2 também no `codigo`, como em todo verbo.

---

### Decision 2: `codigos` por frente e `codigo` por fatia, só acréscimo

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** o DEFINE deixou o nome das chaves para o Design. A plataforma lê `features` (lista de nomes) e `fatias`
(itens `{slice, rotulo, estado}`), e não pode quebrar (A-003, como a F40).

**Choice:** cada frente ganha `"codigos"`: um objeto `{nome da feature: "F<n>.<k>"}` na ordem da linha `features`, ou
`null` quando o ID da frente é texto. Cada item de `fatias` ganha `"codigo"`: `F<n>.<k>/<slice_id>` quando o ledger
mora em `sdd/releases/<feature>/` de uma feature com código e o `slice_id` casa `^s[1-9][0-9]*$`; senão `null`
(`unica`, `fix-1`, `b3`, ou frente com ID em texto). O código do JSON sai sempre da posição, nunca do `feature_codigo`
gravado no ledger.

**Rationale:** um objeto por nome é lido sem depender de índice (`codigos[feature]`); a lista `features` continua a
mesma. Nas fatias, a forma `/s<m>` é a mesma do verbo; um `slice_id` fora dela não tem código no molde, e inventar um
(`F59.1/fix-1`) criaria uma segunda forma para a plataforma tratar.

**Alternatives Rejected:** 1. Lista paralela `codigos: ["F59.1", …]` — rejeitada porque acopla pela posição e quebra em
silêncio se alguém filtrar uma das listas. 2. Trocar `features` por objetos — rejeitada porque muda chave existente.
3. `feature` + `codigo` em cada fatia — rejeitada por ser além do contrato; fica para a frente da plataforma.

**Consequences:** `formato` continua 1; `test_f33s3_roadmap_quadro.py` passa a fixar `codigos` no conjunto da frente e
`codigo` no item de fatia; o AT-007 da s1 passa a comparar com o leitor da main tirando só essas duas chaves (Decision 6).

---

### Decision 3: O aviso do lint lê a padrão e compara só `F<n>.<k>`

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** o código gravado num DEFINE ou ledger pode descolar da posição se a linha `features` for reordenada à
mão. Ledger não se edita (decisão do Roberto); ledger e DEFINE antigos sem código não podem avisar (AT-005).

**Choice:** depois dos avisos de hoje, o lint lista na padrão (`ls-tree`) os `DEFINE_<tok>.md` de `sdd/features/` e de
`sdd/archive/*/`; para cada um cujo `alvo_do_nome(tok)` dá uma feature com código, lê o blob (um `git cat-file
--batch` para todos) e procura a linha `| **Código** | <valor> |`. Nos ledgers já lidos (`ler_ledgers`, que passa a
pegar também `feature_codigo`) de features com código, o mesmo. O valor que casa `^(F[1-9][0-9]*\.[1-9][0-9]*)(/s[1-9][0-9]*)?$`
é comparado pela parte `F<n>.<k>`; diferente ⇒ `⚠️ AVISO · código gravado diferente da posição: <arquivo> diz
<gravado>, a fila dá <código>`. Valor fora desse molde, linha ausente, ou feature sem código ⇒ nada.

**Rationale:** só a parte da feature pode descolar (a fatia vem do nome do documento, que não muda). Ler só a padrão
segue o resto do lint (a fila e os documentos publicados); o DEFINE de uma fatia em andamento chega à padrão na release.

**Alternatives Rejected:** 1. Ler as branches abertas também — rejeitada porque duplicaria avisos a cada worktree e o
documento da branch ainda pode mudar. 2. Reprovar (exit 2) — rejeitada: o DEFINE pede aviso, e o ledger não tem
conserto (não se edita). 3. Avisar valor fora do molde — rejeitada por ser além do contrato; o lint não é revisor de DEFINE.

**Consequences:** o conserto do aviso diz as duas saídas: no DEFINE, corrigir a linha pela saída do verbo; no ledger,
devolver a feature à posição antiga ou deixar o aviso como registro (o ledger não se edita). Custo: um `ls-tree` e um
`cat-file --batch` com os DEFINEs das features da fila (dezenas).

---

### Decision 4: Onde o código mora em cada documento

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** o DEFINE e o ledger gravam o código (AT-006); quem grava é o agente, pela saída do verbo.

**Choice:** no molde do DEFINE, a linha `| **Código** | {F<n>.<k> ou F<n>.<k>/s<m>: a linha CODIGO: do roadmap.sh
codigo <FEATURE>; sem código (saída ≠ 0), apague a linha} |` logo abaixo de `Feature`. No ledger, `feature_codigo:
F7.2` logo abaixo de `feature_id`, só a parte da feature (a fatia já está em `slice_id`). A `sdd-define` diz que preenche
a linha ao gravar o DEFINE; a `sdd-release` e o `references/ledger.md` dizem que gravam o campo quando o verbo sai 0
(com o token da fatia, a parte antes da `/`). O molde do modo web (`web/assets/DEFINE_TEMPLATE.md`) não muda: sem
terminal não há verbo, e a regra de omitir já cobre esse caso.

**Rationale:** uma linha na Metadata não muda nenhuma seção que os lints conferem; no ledger, a chave nova é ignorada
pelo leitor velho (o regex do `ler_ledgers` só pega as chaves que conhece).

**Alternatives Rejected:** 1. `feature_codigo: F7.2/s2` no ledger — rejeitada porque repete o `slice_id` e cria duas
fontes da fatia. 2. Código no título do DEFINE — rejeitada porque o título é livre e lido por pessoas.

**Consequences:** DEFINE e ledger antigos ficam como estão (AT-005, Out of Scope do DEFINE).

---

### Decision 5: O código no fim do Status, lido uma vez por fase

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** o Status começa pelo nome da fase (`tests/test_conversa.py`). O aluno precisa ver o código sem que cada
resposta rode um comando.

**Choice:** cada uma das 4 skills ganha, junto da definição do Status, uma frase: "Com `bash sdd/bin/roadmap.sh codigo
<FEATURE>` saindo 0 (rode uma vez, ao começar a fase), a linha termina com ` · <código>` (ex.: `· F59.1/s2`); com
outra saída, nada muda." O `<FEATURE>` é o token dos documentos da fase (com `_s<m>` na fatia com DEFINE próprio).

**Rationale:** o começo da linha não muda; um comando por fase.

**Alternatives Rejected:** 1. Código no começo do Status — rejeitada porque quebra a regra conferida por teste.
2. Fragmento compartilhado em `sdd/templates/fragments/` — rejeitada: uma frase não paga um arquivo novo no pacote.

**Consequences:** `sdd-release` (487 linhas) cresce no máximo 2 linhas, abaixo do teto de 500 (LM-038).

---

### Decision 6: Testes antigos que fixam o JSON

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** `test_f59_codigo_de_catalogo.py::AT007_FrentesEmTexto.test_json_igual_ao_da_main` compara o JSON inteiro
com o do leitor de `origin/main`; `test_f33s3_roadmap_quadro.py` fixa o conjunto de chaves da frente e o item de fatia.

**Choice:** o teste da s1 passa a tirar `codigos` de cada frente e `codigo` de cada fatia dos dois documentos antes de
comparar (assim ele vale antes e depois da s2 chegar à main) e a conferir que o novo traz `codigos: null` na fila em
texto. O da F33 S3 acrescenta `codigos` ao conjunto `FRENTE` ("F59 s2: só acréscimo") e `"codigo": "F5.1/s1"` ao item.

**Rationale:** os dois testes continuam guardando o que guardavam (nada some, nada muda de valor).

**Alternatives Rejected:** 1. Pular o teste da s1 até a release — rejeitada: ele é o AT-007 publicado.

**Consequences:** a s2 não precisa de um terceiro comparador: o AT-003 dela compara com a main do mesmo jeito.

---

### Decision 7: Versões

| **Status** | Accepted | · | **Date** | 2026-12-11 |
|---|---|---|---|---|

**Context:** 4 skills mudam de texto; o `check-versions.py` exige subir a versão; 7 testes fixam as versões atuais
(LM-061).

**Choice:** `sdd-define` 2.12.0 · `sdd-design` 2.14.0 · `sdd-build` 2.20.0 · `sdd-release` 2.29.0 (minor: regra nova) ·
Open v2.50.0 (a v2.49.0 saiu com a F53, no meio do build) (minor: verbo e chaves novos). Pinos: `test_f27_textos.py`, `test_contrato_build_release.py`,
`test_f19_textos.py`, `test_f14_textos.py`, `test_f15_slots_textos.py`, `test_f18_f20_textos.py`,
`test_f36s6_continuo.py`. A linha de versão de cada skill (`sdd-build v2.19.0 · dez/2026`) acompanha.

**Rationale:** nenhum formato muda; pacote velho continua lendo a fila e os ledgers.

**Alternatives Rejected:** 1. Patch — rejeitada porque o comportamento das skills muda (gravam e mostram o código).

**Consequences:** antes do gate, `grep -rnF` das 4 versões antigas em `tests/` e `scripts/` (só pinos de versão de
skill são trocados; a `v2.19.0` dos fixtures da F33 e da F23B3 é versão de release inventada e fica).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/bin/roadmap.sh` | Modify | `posicao`, `codigo_da_feature`, `alvo_do_nome`; verbo `codigo` e uso; `codigos`/`codigo` no JSON; `feature_codigo` no `ler_ledgers`; aviso do lint (Decisions 1–3) | (general) | None |
| 2 | `sdd/templates/DEFINE_TEMPLATE.md` | Modify | linha `Código` na Metadata (Decision 4) | (general) | 1 |
| 3 | `.agents/skills/sdd-define/SKILL.md` | Modify | regra do Status; preencher a linha `Código` pelo verbo; v2.12.0 | (general) | 1, 2 |
| 4 | `.agents/skills/sdd-design/SKILL.md` | Modify | regra do Status; v2.14.0 | (general) | 1 |
| 5 | `.agents/skills/sdd-build/SKILL.md` | Modify | regra do Status; v2.20.0 | (general) | 1 |
| 6 | `.agents/skills/sdd-release/SKILL.md` | Modify | regra do Status; `feature_codigo` no ledger; v2.29.0 | (general) | 1, 7 |
| 7 | `.agents/skills/sdd-release/references/ledger.md` | Modify | `feature_codigo` no exemplo e nas regras | (general) | 1 |
| 8 | `docs/fronts-queue.md` | Modify | verbo `codigo`, regra da posição, `codigos`/`codigo` no JSON, aviso do lint | (general) | 1 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | o mesmo, em português | (general) | 1 |
| 10 | `tests/test_f59s2_codigo_da_feature.py` | Create | AT-001 a AT-008 (base `test_f33_roadmap.Base` e `test_f59_codigo_de_catalogo`) | (general) | 1–9 |
| 11 | `tests/test_f59_codigo_de_catalogo.py` | Modify | AT-007 compara sem `codigos`/`codigo` (Decision 6) | (general) | 1 |
| 12 | `tests/test_f33s3_roadmap_quadro.py` | Modify | `codigos` em `FRENTE`; `codigo` no item de fatia (Decision 6) | (general) | 1 |
| 13 | `MANIFEST.txt` | Modify | linha de `tests/test_f59s2_codigo_da_feature.py` | (general) | 10 |
| 14 | `tests/test_f27_textos.py` | Modify | versões de `sdd-define`, `sdd-design`, `sdd-release` | (general) | 3, 4, 6 |
| 15 | `tests/test_contrato_build_release.py` | Modify | versão da `sdd-build` | (general) | 5 |
| 16 | `tests/test_f19_textos.py` | Modify | versões da `sdd-build` e da `sdd-release` | (general) | 5, 6 |
| 17 | `tests/test_f14_textos.py` | Modify | versões da `sdd-release` e da `sdd-define` | (general) | 3, 6 |
| 18 | `tests/test_f15_slots_textos.py` | Modify | versões da `sdd-release` e da `sdd-build` | (general) | 5, 6 |
| 19 | `tests/test_f18_f20_textos.py` | Modify | versões das 4 skills | (general) | 3, 4, 5, 6 |
| 20 | `tests/test_f36s6_continuo.py` | Modify | versão da `sdd-release` | (general) | 6 |
| 21 | `tests/test_f40_quadro_datas_investigacao.py` | Modify | AT-008 da F40 aceita `codigos` entre as chaves novas (achado no gate) | (general) | 1 |
| 22 | `tests/test_f38_ficha_da_frente.py` | Modify | a compatibilidade da F38 aceita `codigos` (mesmo motivo) | (general) | 1 |
| 23 | `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | linha de versão igual à do `SKILL.md` (o starter confere) | (general) | 3 |
| 24 | `.agents/skills/sdd-design/web/MODO_WEB.md` | Modify | idem | (general) | 4 |
| 25 | `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | idem | (general) | 5 |
| 26 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | idem | (general) | 6 |
| 27 | `tests/test_f14_drive_textos.py` | Modify | versão da `sdd-release` | (general) | 6 |
| 28 | `tests/test_f36s5_didatico.py` | Modify | versão da `sdd-release` | (general) | 6 |
| 29 | `tests/test_correcoes_w0.py` | Modify | versão da `sdd-build` | (general) | 5 |

**Total Files:** 29

---

## Landmines aplicáveis

Varredura rodada em 2026-12-11 (`playbook-lint.sh --grep` nos termos roadmap, fila, quadro --json, JSON, ledger,
DEFINE_TEMPLATE, molde, SKILL.md, versão, bash 3.2, python, Windows, lint, baseline, sabotagem, chave nova, Status,
500 linhas, discover, pino); entradas inteiras abertas.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | AT-001 a AT-005 executam o leitor em repositório temporário, com o caso que passa e o que falha; sabotagens abaixo |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | cada classe roda contra o leitor, o molde e as skills de `origin/main` antes do código (o AT-005 é o contrato que fica, verde nos dois lados) |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | o gate começa por `test -f tests/test_f59s2_codigo_da_feature.py` |
| Versão de skill fixada em testes | LM-061 | ✔ tratado | Decision 7: manifest 14–20; `grep -rnF` das versões antigas antes do gate |
| Teto de 500 linhas por `SKILL.md` | LM-038 | ✔ tratado | `sdd-release` 487 → ≤ 489; as outras abaixo de 460 |
| Contagem fixa de perguntas de decisão | LM-044, LM-063 | N.A. | nenhuma pergunta `[Dn · …]` nova: só regra de texto |
| Review de "não commitado" revisa o vazio | LM-003 | ✔ tratado | DEFINE e DESIGN commitados antes da revisão adversarial; `git diff --stat` conferido |
| `PIPESTATUS` no zsh esvazia o exit da evidência | LM-018 | ✔ tratado | os logs dos ATs são gravados por `bash`, com `rc=$?` sem pipe, como na s1 |
| Número de 11 dígitos no pacote | LM-012 | ✔ tratado | fixtures e docs só com códigos curtos (`F7.2/s2`) e versões; nenhum hash ou id de run no texto do pacote |
| Texto com forma de chave secreta | LM-054 | N.A. | nenhum fixture com `sk-`; os nomes de feature são inventados (`LOJA_CARRINHO`) |
| `subprocess` sem `encoding` no Windows | LM-014 | ✔ tratado | o teste usa `self.roda` de `tests/apoio.py` |
| Plataforma por `os.name` | LM-042 | ✔ tratado | o teste não pergunta plataforma; se precisar, importa de `tests/apoio.py` |
| Sabotagem com `git checkout --` | LM-009 | ✔ tratado | o Build commita antes das sabotagens |
| Camada nova cala a sabotagem da antiga | LM-068 | ✔ tratado | cada sabotagem mira a única camada do AT (`posicao`, o JSON, a comparação do lint) |
| PYTHONIOENCODING, executor que mascara | LM-015, LM-030 | N.A. | nenhum `.py` novo chamado direto; o leitor já reconfigura a saída |
| Exceções do lint por linha | LM-023 | N.A. | o aviso novo não tem lista de exceções |
| Vigia de tempo, links simbólicos, CRLF, caminho do Windows | LM-016, LM-017, LM-034, LM-048 | N.A. | nada de teto por sinal, PATH montado, evidência copiada nem `$0` novo |
| Aviso "dito uma vez" calado | LM-019 | N.A. | nenhuma chamada nova a `sdd_python_pronto` |

---

## Contrato de aceite

N.A. (1 camada: script de terminal e texto de skill; sem a 2ª camada que pede a negociação).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–20 | o projeto não tem agentes especialistas; o Build trata direto |

---

## Code Patterns

Sem `sdd/patterns/` para scripts do pacote; snippets abaixo. Candidato a pattern: nenhum (função local do leitor).

### Pattern 1: Posição, código e alvo

```python
CODIGO = re.compile(r"^F[1-9][0-9]*$")                    # F59: código da frente (sobe do lint da s1)
FATIA_DOC = re.compile(r"^(.+)_s([1-9][0-9]*)$")           # F59 s2: X_s2 é a fatia 2 da feature X (padrão da F41)
FATIA_LED = re.compile(r"^s[1-9][0-9]*$")
GRAVADO = re.compile(r"^(F[1-9][0-9]*\.[1-9][0-9]*)(?:/s[1-9][0-9]*)?$")


def posicao(x):
    """F59 s2: (frente, k) da feature x na fila, k a partir de 1; None fora da fila."""
    for f in FRENTES:
        for k, (y, _) in enumerate(f.features, 1):
            if y == x:
                return f, k
    return None


def codigo_da_feature(x):
    p = posicao(x)
    return "%s.%d" % (p[0].id, p[1]) if p and CODIGO.match(p[0].id) else None


def alvo_do_nome(nome):
    """(feature, fatia): o nome inteiro primeiro (A-002); senão, sem o sufixo _s<m>."""
    if posicao(nome):
        return nome, None
    m = FATIA_DOC.match(nome)
    if m and posicao(m.group(1)):
        return m.group(1), "s" + m.group(2)
    return None, None
```

### Pattern 2: O verbo

```python
if CMD == "codigo":
    feat, fatia = alvo_do_nome(ALVO)
    if feat is None:
        print("a feature %s não está na fila (%s)." % (ALVO, REF_NOME))
        fim(10, "NADA A FAZER", "sem código: grave o DEFINE e o ledger sem ele (a skill sdd-roadmap põe a feature "
            "numa frente).")
    cod = codigo_da_feature(feat)
    if cod is None:
        print("a frente %s tem ID em texto: a feature %s não tem código." % (posicao(feat)[0].id, feat))
        fim(10, "NADA A FAZER", "o código existe nas frentes F<n>; grave o DEFINE e o ledger sem ele.")
    print("CODIGO: %s%s" % (cod, "/" + fatia if fatia else ""))
    fim(0, "OK")
```

### Pattern 3: O código da fatia no JSON

```python
def codigo_da_fatia(c):
    m = RE_LED.match(c["caminho"])
    cod = codigo_da_feature(m.group(1)) if m else None
    return "%s/%s" % (cod, c["slice_id"]) if cod and FATIA_LED.match(c["slice_id"]) else None
```

---

## Data Flow

1. `sdd-define` começa: `roadmap.sh codigo CODIGO_DE_CATALOGO_s2` → `CODIGO: F59.1/s2`; o Status termina com
   `· F59.1/s2` e a Metadata do DEFINE ganha `| **Código** | F59.1/s2 |`.
2. `sdd-design` e `sdd-build` rodam o verbo uma vez e mostram o mesmo código no Status.
3. `sdd-release` grava `feature_codigo: F59.1` no ledger `sdd/releases/CODIGO_DE_CATALOGO/s2_v2.50.0.yaml`.
4. `quadro --json` publica `codigos: {"CODIGO_DE_CATALOGO": "F59.1"}` e, na fatia, `codigo: "F59.1/s2"`.
5. Alguém reordena a linha `features` à mão: o `lint` avisa cada DEFINE e ledger cujo código descolou.

---

## Integration Points

| Sistema | Contato | Muda? |
|---|---|---|
| `quadro --json` / plataforma (`roadmap-publicar.sh`) | duas chaves novas | só acréscimo (A-003, como a F40) |
| Worktree com pacote velho | lê a fila e os ledgers com `feature_codigo` | não: o regex do leitor velho ignora a chave |
| `roadmap-gravar.sh` | — | não (só acrescenta features no fim) |
| `verify-gate.sh`, lints do DEFINE | linha nova na Metadata | não: nenhum confere a Metadata linha a linha |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | leitor sobre repositório temporário (base `test_f33_roadmap.Base`) | `tests/test_f59s2_codigo_da_feature.py` | `unittest` (Python 3.9, `/bin/bash`) | AT-001 a AT-008, uma classe `AT0NN_*` cada |
| Regressão | JSON da s1 e da F33 S3, pinos de versão | manifest 11, 12, 14–20 | `unittest` | verdes |
| Suíte inteira | tudo | `tests/` | `unittest discover` | verde no piso |

Blocos por AT (cada um imprime `AT-0NN ✅|❌ <resumo> (PASS a · FAIL b)`):

- **AT-001** — fila `F7` com `LOJA_A, LOJA_B, LOJA_C`: `codigo` dá `F7.1`, `F7.2`, `F7.3`; `LOJA_B_s2` dá `F7.2/s2`;
  uma feature listada com o nome `LOJA_D_s3` dá `F7.4` (nome inteiro primeiro, A-002); exit 0 e `RESULTADO: OK`.
- **AT-002** — `NADA` fora da fila ⇒ 10 sem `CODIGO:`; feature da frente `LOJA` (ID em texto) ⇒ 10; frente `F059`
  ⇒ 10; repositório sem fila ⇒ 11; `codigo "a b"` e `codigo` sem nome ⇒ 64; `codigo X --json` ⇒ 64.
- **AT-003** — fila `F5` com ledger `s1` e `fix-1`, mais a frente `LOJA`: `codigos` = `{"A": "F5.1", "B": "F5.2"}`,
  `null` em `LOJA`; fatias `F5.1/s1` e `null` (`fix-1`); `estado --json` igual; os dois documentos sem as chaves novas
  iguais aos do leitor de `origin/main` na mesma fila (`git show` para arquivo temporário); `formato` 1.
- **AT-004** — DEFINE `sdd/features/DEFINE_B.md` com `Código` `F5.1` (a fila dá `F5.2`), DEFINE arquivado
  `sdd/archive/A/DEFINE_A_s2.md` com `F5.2/s2`, ledger de `A` com `feature_codigo: F5.9`: 3 avisos com o caminho, o
  gravado e o da posição; exit 0; com os códigos certos, 0 avisos desses.
- **AT-005** — ledger sem `feature_codigo` e DEFINE sem a linha: 0 avisos de código; feature em duas frentes ⇒ lint 2
  e `codigo` 2; feature duas vezes na mesma frente ⇒ 2.
- **AT-006** — o molde do DEFINE tem `**Código**` e `roadmap.sh codigo`; a `sdd-define` cita a linha `Código` e o
  verbo; a `sdd-release` e o `references/ledger.md` citam `feature_codigo`, o verbo e a regra de omitir.
- **AT-007** — as 4 skills têm a frase do Status com `roadmap.sh codigo` e `· F59.1/s2`; a definição do Status
  continua começando pelo nome da fase (a regra do `test_conversa.py` roda junto na suíte).
- **AT-008** — `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` citam `roadmap.sh codigo`, `codigos`, a posição
  a partir de 1 e o aviso do lint.

**Sabotagens** (o JSON é dado publicado: superfície de risco; uma por AT de comportamento). O Build confere que cada
trecho aparece uma vez no arquivo e ajusta o texto ao código escrito (como na s1):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/roadmap.sh` | `for k, (y, _) in enumerate(f.features, 1):` | `for k, (y, _) in enumerate(f.features, 0):` | `F7.0` em vez de `F7.1` |
| `AT-002` | `sdd/bin/roadmap.sh` | `return "%s.%d" % (p[0].id, p[1]) if p and CODIGO.match(p[0].id) else None` | `return "%s.%d" % (p[0].id, p[1]) if p else None` | `LOJA.1` em vez de exit 10 |
| `AT-003` | `sdd/bin/roadmap.sh` | `if cod and FATIA_LED.match(c["slice_id"]) else None` | `if cod else None` | `F5.1/fix-1` em vez de `null` |
| `AT-004` | `sdd/bin/roadmap.sh` | `    if g and g.group(1) != cod:` | `    if False:` | os 3 avisos somem |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Nome fora do molde ou ausente | 64, `ERRO DE USO`, seta com o uso | No |
| Feature fora da fila / frente com ID em texto | 10, `NADA A FAZER`, sem linha `CODIGO:` | No |
| Sem fila na padrão | 11, `PULADO` (caminho de hoje) | No |
| Fila malformada | 2, `REPROVOU` (caminho de hoje) | No |
| DEFINE ilegível no `cat-file` | sem aviso para ele (o lint não inventa) | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo; o verbo e o lint só leem o git local.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — nenhuma integração nova; o JSON vai pelo publicador de sempre.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** N.A. — a linha Segurança do DEFINE é N.A.

---

## Desempenho

N.A. — sem banco. Custo novo: no `codigo`, nenhum além da leitura da fila; no lint, um `ls-tree` de `sdd/features` e
`sdd/archive` e um `cat-file --batch` com os DEFINEs das features da fila.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | linha `CODIGO:` do verbo; aviso `código gravado diferente da posição` do lint |
| Metrics | — |
| Tracing | — |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 | aspas duplas internas no `cmd` do Verify Gate invalidariam o YAML | MED | REBATIDA_EVIDENCIA | o `verify-gate.sh` não carrega YAML: `field()` lê a linha e tira só as aspas das pontas (`sdd/bin/verify-gate.sh:240-245`); `verify-gate.sh --print` mostra o `cmd` íntegro; a mesma nota foi rebatida na s1 (`sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO.md`) |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-11 | design-agent | Decisions 1–7, manifest de 20 arquivos |
| 1.1 | 2026-12-11 | design-agent | revisão D1 (codex + deepseek, EXTERNAL_REVIEW_20261211-195317): R1 rebatida |
| 1.2 | 2026-12-11 | build | manifest 29 (pinos de versão que o grep inicial não pegou, cópias web da linha de versão, compatibilidade da F38 e da F40); sabotagem do AT-004 com o trecho do código; as frases que citam o `roadmap.sh` dizem "ou sem o script" (regra da F33 S2 para as skills ligadas à fila) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CODIGO_DE_CATALOGO_s2.md`
