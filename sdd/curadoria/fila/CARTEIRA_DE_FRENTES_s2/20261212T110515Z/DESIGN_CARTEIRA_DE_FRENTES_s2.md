# DESIGN: CARTEIRA_DE_FRENTES_s2 — fatia 2, a tese do projeto

> O `carteira.sh` ganha o leitor único da tese (`sdd/TESE.md`): a situação dela na branch padrão (`tese`), a
> conferência do arquivo (`conferir-tese`) e, na conta, o teto em "estacionar" quando a conta cita um trecho da tese
> (`tese_trecho`, `tese_porque`). O gravador leva a tese no mesmo commit da inclusão (`--tese`), troca-a só pelo verbo
> `tese` e confere o trecho da conta contra a tese da própria tentativa. O `roadmap.sh` ganha `ref`, para a tese ser
> lida da mesma ref da fila mesmo com a fila vazia. A `sdd-roadmap` 1.6.0 pergunta a tese antes da conta, uma vez.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES_s2 (frente F53, fatia 2) |
| **Date** | 2026-12-12 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES_s2.md](./DEFINE_CARTEIRA_DE_FRENTES_s2.md) |
| **UX review** | [UX_REVIEW_CARTEIRA_DE_FRENTES_s2.md](../reviews/UX_REVIEW_CARTEIRA_DE_FRENTES_s2.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
aluno ── conversa ──► sdd-roadmap 1.6.0 (Incluir)
                         │ 0. carteira.sh tese ── 10 (sem tese) ⇒ 3 perguntas, uma vez ("depois" pula)
                         │                      ── 0 ⇒ direto para a conta · 2 ⇒ avisa, segue · 11 ⇒ Adoção
                         │ 1. esforço + 4 perguntas da conta (fatia 1)
                         │ 2. o agente lê a tese; contradição só com o trecho copiado ⇒ tese_trecho, tese_porque
                         ▼
                    carteira.sh conta --de <rascunho> ── veredito com teto (fazer agora/fatiar ⇒ estacionar)
                         ▼
                    roadmap-gravar.sh incluir … --conta <c> [--tese <t>] [--ficha …] [--push]
                         │ carteira.sh conferir-tese <t>             (o mesmo leitor)
                         │ por tentativa: a tese = <t> ou sdd/TESE.md da origin/<padrão> recém-buscada
                         │ carteira.sh conferir <c> --tese <tese>    (o trecho tem de estar na tese)
                         ▼
             1 commit: sdd/ROADMAP.md + sdd/contas/<ID>.md + sdd/TESE.md (+ ficha, + investigação)

roadmap-gravar.sh tese --de <t> ── só a tese, commit próprio, com o OK (a troca que o aluno pediu)
roadmap.sh ref ── a ref da fila (origin/<padrão> ou <padrão>), que o carteira.sh tese e o lista usam
roadmap.sh quadro [--json] ── nunca lê sdd/TESE.md (como já não lê sdd/contas/)
carteira.sh lista ── 1ª linha: a situação da tese; depois "não fazer" e "sem conta" (fatia 1)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/carteira.sh` | `ler_tese`, `tese`, `conferir-tese`, o teto na conta, `conferir --tese`, a linha da tese no `lista` | Python 3.9 stdlib embutido (existente) |
| `sdd/templates/TESE_TEMPLATE.md` | o molde de `sdd/TESE.md` | markdown com linhas `- chave: valor` |
| `sdd/bin/roadmap-gravar.sh` | `--tese` no incluir, verbo `tese`, a conta conferida contra a tese da tentativa | Python embutido (existente) |
| `sdd/bin/roadmap.sh` | `ref`: a ref da fila numa linha | Python embutido (existente) |
| `sdd-roadmap` 1.6.0 | a tese antes da conta, o alerta, a revisão semanal | texto de skill |

---

## Key Decisions

### Decision 1: O leitor único da tese mora no `carteira.sh`

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** a tese é lida pelo agente (para saber se falta e para comparar a frente), pelo gravador (para conferir o
arquivo e o trecho da conta) e pela revisão semanal. Na fatia 1, dois leitores do mesmo arquivo divergiram e a
revisão achou isso 3 vezes (landmine da ficha).

**Choice:** uma função `ler_tese(texto)` no `carteira.sh`, chamada por 3 verbos: `tese [--raiz <pasta>]` (situação na
branch padrão), `conferir-tese <arquivo>` (o molde) e `conferir <conta> --tese <arquivo>` (o trecho). O gravador nunca
lê a tese: passa o texto ao `carteira.sh` num arquivo temporário. O `lista` chama a mesma função da situação.

**Rationale:** um parser só não diverge de si mesmo; o gravador da fatia 1 já delega a conta ao `conferir`.

**Alternatives Rejected:** 1. o gravador ler a tese com regex própria — rejeitada: é a divergência da fatia 1. ·
2. um script novo, `tese.sh` — rejeitada: o teto é regra da conta, e a conta já mora no `carteira.sh`.

**Consequences:** o `carteira.sh` cresce cerca de 120 linhas · a forma da tese é conferida num lugar.

### Decision 2: O arquivo `sdd/TESE.md`

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** "uma seção por aplicativo", 3 respostas, conferível por script, uma linha por valor (S17).

**Choice:** molde `sdd/templates/TESE_TEMPLATE.md`:

```markdown
# Tese do projeto

<!-- comentário: como gravar, o aviso de repositório público, o tipo de cliente em vez de nomes -->

## <nome do aplicativo>

- problema: <que problema resolve e para quem>
- muda: <o que muda para a equipe ou para o cliente>
- marca: <como o escritório quer ser conhecido>
- data: AAAA-MM-DD
```

Regras do `ler_tese` (na ordem em que o leitor recusa, cada uma com causa e conserto, UX U-04):

1. BOM e comentários `<!-- … -->` saem, preservando as quebras de linha (como `ler_linhas` da conta).
2. Linha a linha, depois de `\r\n` → `\n`: caractere de controle (a regex `CONTROLE` do gravador: `\x00-\x08`,
   `\x0a-\x1f`, `\x7f`; a tabulação passa) ⇒ recusa com o número da linha (S17). Depois `strip()`.
3. Vazia ou `# <título>` (um `#` só) passam. `## <nome>` abre uma seção: nome não vazio, até 80 caracteres, sem
   repetir (comparado com `casefold()`). `- chave: valor` só dentro de uma seção, chave em `problema`, `muda`,
   `marca`, `data`, sem repetir na seção. Qualquer outra linha ⇒ "linha N fora do molde".
4. Cada seção tem as 4 chaves; `problema`, `muda` e `marca` não vazias, até 300 caracteres (`nao sei` vale); `data`
   em AAAA-MM-DD. Ao menos uma seção.

Devolve `[(nome, {problema, muda, marca, data})]`, na ordem do arquivo.

**Rationale:** o mesmo formato da conta: o aluno, o agente e o leitor veem a mesma coisa, e a S17 é a mesma regra.

**Alternatives Rejected:** 1. texto livre em 3 parágrafos — rejeitada: não dá para conferir que as 3 respostas
existem, nem citar um trecho de uma resposta. · 2. YAML — rejeitada: sem parser na stdlib do Python 3.9.

**Consequences:** resposta longa precisa caber numa linha de 300 caracteres · o aluno edita sem ferramenta.

### Decision 3: A contradição na conta: trecho, porquê e o teto

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** Roberto, 12/12: alerta só com o trecho literal; teto em estacionar. A conferência precisa ser por
script e o veredito, reproduzível.

**Choice:**

- Chaves opcionais novas na conta: `tese_trecho` e `tese_porque` (as duas ou nenhuma; até 300 caracteres; não vazias;
  só em `tipo: conta`: na obrigatória entram na lista "sobra" e são recusadas). `formula` continua `1`.
- `calcular(c)` vira um invólucro: `r = conta(c)` (o cálculo da fatia 1, sem mudança) e, depois, `r["veredito_sem_tese"]
  = r["veredito"]`, `r["tese"]` com o trecho e o porquê, ou `None`, e o teto: com trecho e veredito em fazer agora ou
  fatiar ⇒ `estacionar`. O "sem conta" do melhor caso já saiu do `conta(c)`, então o teto vem depois dele (DEFINE).
- `conferir(campos, tese)`: a regra da fatia 1 (o veredito gravado igual ao calculado, agora com teto; a escolha
  diferente pede motivo) e, com `tese_trecho`: sem `--tese` ⇒ recusa "a conta cita a tese, mas não há tese"; com
  ela, `trecho_vale(trecho, secoes)`:

  ```text
  norm(s) = " ".join(s.split())
  vale ⇔ len(norm(trecho).split()) >= 3
         e norm(trecho).casefold() != "nao sei"
         e existe resposta r em problema/muda/marca de alguma seção, norm(r).casefold() != "nao sei",
           com norm(trecho) contido em norm(r)   (maiúsculas e acentos contam: palavra por palavra)
  ```

- O texto (UX U-03): com o teto mudando o veredito, a 1ª linha é `**⏸️ Estacionar.** (pela tese; sem ela, ✅ Fazer
  agora)`; com trecho, a 2ª é `⚠️ Contradiz a tese: "<trecho>" — <porquê>.`; os números da fatia 1 seguem; antes da
  frase de ordem de grandeza, `A decisão é sua: seguir com a frente pede o motivo em uma frase.` O fatiar que virou
  estacionar não traz a pergunta do menor pedaço.

**Rationale:** o teto é regra sobre o veredito, não sobre a fórmula: as 22 contas da fatia 1 dão o mesmo resultado
(AT-010), e o `conferir` continua a prova de que ninguém escreveu o veredito à mão.

**Alternatives Rejected:** 1. `formula: 2` — rejeitada: invalidaria as contas da fatia 1 sem mudar a conta delas
(a G11 fica para a fatia 3, que guarda as entradas e a versão). · 2. conferir o trecho também no `conta` —
rejeitada: o `conta` roda sobre o rascunho, antes de a tese ser gravada; a conferência é do gravador.

**Consequences:** uma tese trocada depois não reabre as contas antigas (o trecho é conferido na gravação; DEFINE) ·
o JSON da conta ganha `veredito_sem_tese` e `tese`, que nenhum quadro lê.

### Decision 4: O gravador: `--tese`, o verbo `tese` e a conta conferida por tentativa

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** a tese nasce no commit da 1ª inclusão; o trecho da conta depende da tese que estará na padrão depois do
envio, que pode mudar entre a 1ª e a 2ª tentativa (outra sessão).

**Choice:**

- `incluir … --tese <arquivo>` e o verbo `tese --de <arquivo>` (sem ID). O texto lido como a ficha
  (`ler_ficha_arquivo`, UTF-8 estrito, `normalizar`) passa uma vez por `carteira.sh conferir-tese` (`validar_tese`).
- Em cada tentativa, depois do `buscar()`: `tese_atual = doc_em(base, "sdd/TESE.md")`. `incluir --tese` com
  `tese_atual` ⇒ recusa "já existe a tese sdd/TESE.md na origin/<padrão>" com o conserto (incluir sem `--tese`; trocar
  pelo verbo `tese`). Verbo `tese`: igual ao que já está ⇒ 10; outra sessão mudou a tese entre as tentativas ⇒ 20 (a
  regra da ficha e da conta); o commit leva só `sdd/TESE.md`, mensagem `roadmap: tese`. Sem fila ⇒ 11, como os outros
  verbos.
- A validação da conta (`validar_conta`) sai de antes do laço e vai para dentro dele, logo depois do `buscar()`, com a
  tese da tentativa: `TESE_NOVA` se veio `--tese`, senão `tese_atual`. Com tese, o `conferir` recebe `--tese <tmp>`.
  O `NAO_FAZER` sai dessa mesma chamada, antes do `aplicar()`.
- O diff sem `--push` mostra também `sdd/TESE.md`.

**Rationale:** um commit por inclusão é o precedente da ficha e da conta; conferir por tentativa fecha a corrida em
que outra sessão grava uma tese diferente entre as tentativas.

**Alternatives Rejected:** 1. a tese num commit à parte, antes da inclusão — rejeitada: se o envio da frente falha, a
tese fica órfã e o aluno vê só metade. · 2. o verbo `tese` aceitar seção nova por "acréscimo" — rejeitada: o
arquivo inteiro passa pelo OK, e o aluno vê o diff.

**Consequences:** o `conferir` roda uma vez por tentativa (milissegundos) · o agente nunca grava a tese sem o
`--push` que vem depois do OK.

### Decision 5: `roadmap.sh ref`: a ref da fila num lugar só

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** o `carteira.sh lista` pega a ref no `quadro --json`, que não sai com a fila vazia (exit 10, sem JSON); a
1ª inclusão é justamente a de fila vazia. Copiar a regra da ref (`origin/<padrão>` ou `<padrão>`, o slot
`project.default_branch`) para o `carteira.sh` seria um segundo leitor.

**Choice:** `roadmap.sh ref [--raiz <pasta>]` imprime `REF: <nome>` e sai 0 quando a fila existe (vazia ou não); 11
sem `sdd/ROADMAP.md` na padrão, pelo caminho que os outros comandos já têm. O `carteira.sh tese` e o `lista` usam a
mesma função `ref_da_fila(raiz)`; o `lista` deixa de tirar a ref do JSON.

**Rationale:** a ref tem um dono só, o leitor da fila.

**Alternatives Rejected:** 1. `quadro --json` sair com `frentes: []` na fila vazia — rejeitada: muda o exit 10 que o
publicador e os testes da F33 leem. · 2. ler o slot no `carteira.sh` — rejeitada: segundo leitor do slot.

**Consequences:** um comando a mais no uso do `roadmap.sh` (o teste que lista os comandos muda junto, se houver).

### Decision 6: A `sdd-roadmap` 1.6.0

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Choice:** no modo Incluir, antes do passo 1 (obrigatória?), o passo **0. A tese do projeto**: `bash
sdd/bin/carteira.sh tese`; 10 ⇒ a frase do U-01, as 3 perguntas do U-02 com "pergunta N de 3", "não sei" e "depois"
(U-05: o respondido fica, o que falta vira `nao sei`; "depois" na 1ª ⇒ sem tese), o resumo do U-06 junto do aviso de
repositório público e `--tese <arquivo>` no incluir; 0 ⇒ sem pergunta; 2 ⇒ uma frase ("a tese está fora do molde:
<causa>; consertamos depois pelo verbo tese") e segue; 11 ⇒ Adoção. Depois da conta (passo 5), **conferir contra a
tese**: com a tese gravada e a frente não obrigatória, o agente lê `carteira.sh tese` e só alerta quando copia, palavra
por palavra, um trecho de `problema`, `muda` ou `marca` que a frente contraria; grava `tese_trecho` e `tese_porque` no
rascunho e roda o `conta` de novo; sem trecho, sem alerta, nenhuma pergunta. O agente nunca reescreve a tese: troca só
quando o aluno pede, pelo verbo `tese`, com o OK. Revisão semanal: a 1ª linha do `lista` (U-08); com "falta a tese",
oferece as 3 perguntas e grava pelo verbo `tese`. Contagem da inclusão: "3 sobre o aplicativo (uma vez), 5 até o
veredito, mais 2 ou 3 se a frente entrar". Duas linhas em "Por que cada regra existe": a tese pedida pela ausência do
arquivo; o alerta só com o trecho.

**Rationale:** UX review U-01 a U-08; a fatia 1 manteve as regras de gravação e de "uma pergunta por vez".

**Alternatives Rejected:** 1. perguntar a tese na `sdd-new-session` — rejeitada: fora do escopo (DEFINE) e a
inclusão é onde a frente nasce.

### Decision 7: Docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Choice:** `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: subseção "A tese do projeto" dentro de "A conta da
frente" (as 3 perguntas, o arquivo, o "depois", o alerta com trecho, o teto, nada no quadro) e os verbos novos;
`docs/cli-conventions.md`: os exits novos do `carteira.sh` (`10` sem a tese) e o `ref` do `roadmap.sh`. `sdd-roadmap`
1.5.0 → 1.6.0; a versão do Open sobe na Release (minor, a próxima livre). `MANIFEST.txt`: o molde e o teste novos.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `tests/fixtures/carteira/casos.json` | Modify | casos do teto (AT-005), um por ramo | — |
| 2 | `sdd/templates/TESE_TEMPLATE.md` | Create | molde de `sdd/TESE.md` | — |
| 3 | `sdd/templates/CONTA_FRENTE_TEMPLATE.md` | Modify | `tese_trecho` e `tese_porque` nas chaves opcionais | — |
| 4 | `sdd/bin/roadmap.sh` | Modify | `ref` | — |
| 5 | `sdd/bin/carteira.sh` | Modify | `ler_tese`, `tese`, `conferir-tese`, teto, `conferir --tese`, linha da tese no `lista` | 1, 2, 3, 4 |
| 6 | `sdd/bin/roadmap-gravar.sh` | Modify | `--tese`, verbo `tese`, conta conferida por tentativa | 5 |
| 7 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | passo 0, conferir contra a tese, revisão semanal, 1.6.0 | 5, 6 |
| 8 | `.agents/skills/sdd-roadmap/references/como-falar.md` | Modify | glossário (tese, contradiz a tese) e o exemplo do alerta | 7 |
| 9 | `docs/fronts-queue.md` | Modify | "A tese do projeto" | 5, 6 |
| 10 | `docs/pt-BR/fronts-queue.md` | Modify | o mesmo em português | 5, 6 |
| 11 | `docs/cli-conventions.md` | Modify | exits do `carteira.sh` e o `ref` | 4, 5 |
| 12 | `MANIFEST.txt` | Modify | o molde e o teste novos | 2, 13 |
| 13 | `tests/test_f53s2_tese.py` | Create | AT-001 a AT-010 | 1–11 |

**Total Files:** 13

---

## Landmines aplicáveis

Varredura rodada em 2026-12-12 (`playbook-lint.sh --grep`: tese, TESE, carteira, contas, conferir, git show, lista,
quadro, gravador; e os da fatia 1); entradas abertas inteiras.

| LM | Veredito | Como |
|---|---|---|
| LM-064 | ✔ tratado | a tese entra pelo mesmo `montar_commit` em bytes da ficha e da conta; o `doc_em` lê em bytes |
| LM-012 | ✔ tratado | nenhum número de 11 dígitos nos casos novos |
| LM-014 / LM-015 | ✔ tratado | o `carteira.sh` já reconfigura a saída para UTF-8 e `\n`; testes com `encoding="utf-8"` |
| LM-068 | ✔ tratado | o teto e a recusa do trecho são camadas novas: as sabotagens da fatia 1 rodam de novo no Build |
| LM-035 | N.A. | a `sdd-roadmap` não está em `scripts/starter/lista.txt` |
| LM-049 | N.A. | sem migração |
| Dois leitores (landmine da ficha) | ✔ tratado | Decision 1: o gravador não lê a tese nem o trecho; o `carteira.sh` lê |
| Suíte com `&` (landmine da ficha) | ✔ tratado | gate em primeiro plano ou pelo segundo plano da ferramenta |

---

## Code Patterns

### Pattern 1: o teto, depois do cálculo da fatia 1

```python
TESE_CHAVES = ("problema", "muda", "marca")
TETO_TESE = ("fazer agora", "fatiar")


def calcular(c):
    r = conta(c)                                   # o cálculo da fatia 1, intocado
    r["veredito_sem_tese"] = r["veredito"]
    r["tese"] = None
    if c.get("tese_trecho"):
        r["tese"] = {"trecho": c["tese_trecho"], "porque": c["tese_porque"]}
        if r["veredito"] in TETO_TESE:
            r["veredito"] = "estacionar"
    return r
```

### Pattern 2: o trecho

```python
def norm(s):
    return " ".join(s.split())


def trecho_vale(trecho, secoes):
    t = norm(trecho)
    if len(t.split()) < 3 or t.casefold() == NAO_SEI:
        return False
    return any(t in norm(s[k]) for _, s in secoes for k in TESE_CHAVES if norm(s[k]).casefold() != NAO_SEI)
```

### Pattern 3: `roadmap.sh ref`

```python
# depois da leitura da fila (o 11 "sem sdd/ROADMAP.md" já saiu acima)
if CMD == "ref":
    print("REF: %s" % REF_NOME)
    fim(0, "OK")
```

---

## Data Flow

1. Incluir: `carteira.sh tese` (10 ⇒ as 3 perguntas, rascunho da tese num temporário).
2. Esforço e conta; `carteira.sh conta --de <rascunho>`; com a tese gravada, o agente compara e, com trecho, grava
   `tese_trecho`/`tese_porque` e roda o `conta` de novo.
3. Resumo (tese, conta, ficha) e OK ⇒ `incluir … --conta <c> [--tese <t>] --push`: `conferir-tese`, por tentativa o
   `conferir --tese`, 1 commit.
4. `quadro` e `quadro --json` sem ler a tese; `lista` com a situação da tese na 1ª linha.

---

## Integration Points

| Sistema | Contrato |
|---|---|
| `roadmap.sh ref` | `REF: <nome>` · 0 · 11 sem fila · 64 uso |
| `carteira.sh` | `tese` 0 · 2 · 10 · 11 · 64; `conferir-tese` 0 · 2 · 64; `conferir --tese` 0 · 2 · 64 |
| `roadmap-gravar.sh` | `--tese`, verbo `tese`; exits como hoje (2 ganha as recusas da tese) |
| `quadro --json` / publicador | nada muda: as mesmas chaves, nenhum texto da tese |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Teto | AT-005, AT-010 | `carteira.sh conta --json` contra `casos.json` (a classe da fatia 1 roda os casos novos) | um caso por ramo: fazer agora, fatiar, estacionar, não fazer, melhor caso, obrigatória com trecho (recusa) |
| Leitor | AT-002, AT-008 | `conferir-tese` e `tese` sobre arquivos e filas temporárias | exits 0, 2, 10, 11; recusas com causa |
| Trecho | AT-006, AT-007 | `conferir --tese` e o gravador | recusas: fora da tese, 2 palavras, `nao sei`, sem porquê, sem tese; motivo exigido |
| Gravador | AT-003, AT-004 | repositório com remoto local (`BaseGravador` da fatia 1) | 1 commit com fila + conta + tese; `--tese` com tese existente recusado; verbo `tese`; "depois" sem tese e o `lista` |
| Quadro | AT-009 | `quadro` e `quadro --json` com e sem `sdd/TESE.md` | 0 trecho da tese; chaves iguais |
| Texto | AT-001 | leitura da `sdd-roadmap` | `carteira.sh tese`, as 3 perguntas, "depois", "uma vez", trecho palavra por palavra, nunca reescreve |
| Regressão | suíte inteira | `unittest discover` | 0 falhas |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `sdd/bin/carteira.sh` | `        if r["veredito"] in TETO_TESE:` | `        if False:` | caso com trecho e payback de 5 meses sai "fazer agora" |
| AT-006 | `sdd/bin/carteira.sh` | `    if len(t.split()) < TESE_MIN_PALAVRAS or nao_sei(t):` | `    if False:` | trecho de 2 palavras é aceito |
| AT-008 | `sdd/bin/carteira.sh` | `        if CONTROLE.search(bruta.replace("\t", " ")):` | `        if False:` | tese com `\r` no meio de um valor é gravada |
| AT-003 | `sdd/bin/roadmap-gravar.sh` | `if VERBO == "incluir" and tese_atual is not None:` | `if False:` | `incluir --tese` sobrescreve a tese que já existe |

---

## Error Handling

| Error Type | Handling | User Message |
|---|---|---|
| tese fora do molde | `conferir-tese` e `tese` saem 2; gravador 2, nada gravado | 🛑 a causa (linha, chave, seção) / → o conserto |
| trecho fora da tese | `conferir` 2; gravador 2 | 🛑 O trecho citado não está na tese ("…") / → copie a frase da tese palavra por palavra ou tire o alerta |
| conta cita a tese sem tese | 2 | 🛑 A conta cita a tese, mas não há tese gravada / → grave a tese junto (`--tese`) ou tire `tese_trecho` e `tese_porque` |
| `--tese` com tese existente | 2 | 🛑 já existe a tese sdd/TESE.md na origin/<padrão> / → inclua sem `--tese`; para trocar, `roadmap-gravar.sh tese --de <arquivo>` |

---

## Configuration

Nenhuma chave nova: o mínimo de 3 palavras e o teto em estacionar são fixos (DEFINE).

---

## Segurança

1. **Onde mora cada segredo:** N.A. — sem segredo; a tese é texto do aluno no repositório, com o aviso de repositório
   público.
2. **Quem vê e quem muda cada tabela:** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — o gravador usa o git do aluno.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **S17 aplicado:** cada valor da tese é uma linha só; o `ler_tese` recusa caractere de controle em toda linha, com o
   número da linha, antes de qualquer outra regra; a 1ª pergunta pede o tipo de cliente, não nomes (AT-008).

## Desempenho

N.A. — sem banco.

---

## Observability

`carteira.sh tese` imprime as seções e o que está `nao sei`; `conferir-tese`, `conferir` e o gravador, uma linha 🛑 /
→ por erro; `lista`, a situação da tese na 1ª linha.

---

## Advisor Ledger

Rodada D5 (2026-12-12, `EXTERNAL_REVIEW_20261212-062748`; D1 a D4 são da fatia 1 no mesmo ledger): revisor `codex`
(gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`, US$ 0,0026, diversidade de vendor. O `review-design`
disse dispensável (2 arquivos novos, sem superfície de segurança); rodada assim mesmo, porque o prompt da fatia pede a
revisão externa PRONTO. Nenhum achado do revisor nem do auditor; o laço saiu PRONTO na 1ª rodada.

| Achado | Severidade | Veredito | Evidência |
|---|---|---|---|
| — | — | — | 0 achados |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-12 | design-agent | Decisions 1 a 7, manifest de 13 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CARTEIRA_DE_FRENTES_s2.md`
