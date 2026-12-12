# DESIGN: CARTEIRA_DE_FRENTES — fatia 1, a conta da frente

> Um script novo, `carteira.sh`, faz a conta da frente em frações exatas a partir de um arquivo de conta por frente
> (`sdd/contas/<ID>.md`), confere esse arquivo e lista as frentes "não fazer" e "sem conta". O gravador da fila leva a
> conta no mesmo commit da inclusão e, quando o aluno aceita "não fazer", grava a decisão com as horas poupadas. O
> quadro mascara qualquer valor em reais. A `sdd-roadmap` 1.4.0 conduz a inclusão na ordem nova: conta primeiro,
> ficha curta depois.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES (frente F53, fatia 1) |
| **Date** | 2026-12-11 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES.md](./DEFINE_CARTEIRA_DE_FRENTES.md) |
| **UX review** | [UX_REVIEW_CARTEIRA_DE_FRENTES.md](../reviews/UX_REVIEW_CARTEIRA_DE_FRENTES.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
aluno ── conversa ──► sdd-roadmap 1.4.0 (Incluir, ordem nova)
                         │ 1. esforço + 4 perguntas, uma por vez
                         │ 2. escreve o rascunho da conta (arquivo temporário)
                         ▼
                    carteira.sh conta --de <rascunho>  ──►  bloco do resultado (texto do aluno) | --json
                         │ 3. veredito; o aluno aceita ou segue outro caminho (motivo)
                         │ 4. "não fazer" ⇒ pula a ficha; senão ficha curta (objetivo, funções; benefícios e
                         │    prioridade rascunhados) e o resumo antes do OK
                         ▼
                    roadmap-gravar.sh incluir <ID> … --conta <arq> [--ficha …] [--push]
                         │ recusa R$ nos textos públicos e quebra de linha na conta
                         │ carteira.sh conferir <arq> (o mesmo juiz da conta)
                         │ escolha "não fazer" ⇒ decisao: descartada <data>, não fazer: <motivo>; poupa <N> h
                         ▼
             1 commit na origin/<padrão>: sdd/ROADMAP.md + sdd/contas/<ID>.md (+ ficha, + investigação)

roadmap.sh quadro --json ── nunca lê sdd/contas/ ── mascara "R$ <número>" em todo texto que publica
carteira.sh lista ── lê o quadro (não fazer, com as horas) e as contas da padrão (sem conta)

tests/fixtures/carteira/casos.json ── fonte única da fórmula ── tests/test_f53_carteira_de_frentes.py
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/carteira.sh` | `conta`, `conferir` e `lista`; a fórmula em frações | bash 3.2 + Python 3.9 stdlib (`fractions`) |
| `tests/fixtures/carteira/casos.json` | entradas e resultado esperado de cada caso | JSON |
| `sdd/templates/CONTA_FRENTE_TEMPLATE.md` | o molde do arquivo da conta | markdown com linhas `- chave: valor` |
| `sdd/bin/roadmap-gravar.sh` | `--conta` no incluir, verbo `conta`, "não fazer", recusas | Python embutido (existente) |
| `sdd/bin/roadmap.sh` | máscara de reais no JSON; recusa de reais nas seções públicas da ficha (`ficha --checar`) | Python embutido (existente) |
| `sdd-roadmap` 1.4.0 | a ordem nova da inclusão, o texto do aluno, a revisão semanal | texto de skill |

---

## Key Decisions

### Decision 1: Um script próprio, `carteira.sh`, com 3 verbos

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** os números do veredito têm de sair de um lugar só, testável, e nunca da conta de cabeça do agente
(DEFINE, AT-001). O `roadmap.sh` promete só leitura da fila e já tem 1.365 linhas.

**Choice:** `sdd/bin/carteira.sh`, no mesmo molde do `roadmap.sh` (cabeçalho `_sdd_0`, `lib/python.sh`, `exec python3 -B -`
com o núcleo embutido, saída UTF-8). Verbos:

- `conta --de <arquivo> [--json]`: lê a conta, calcula e imprime o bloco do resultado (texto do aluno, UX review U-02)
  ou o JSON. Não grava nada. 0 · 2 conta inválida · 64 uso.
- `conferir <arquivo>`: as regras do arquivo (Decision 2) e o veredito gravado igual ao calculado. 0 válida · 2
  reprovou, com uma linha 🛑 causa / → conserto por erro.
- `lista [--raiz <pasta>]`: "não fazer" com as horas poupadas e o total, e "sem conta" com o que falta. 0 · 11 sem fila.

**Rationale:** o gravador chama `conferir` como já chama `roadmap.sh ficha --checar`; os testes chamam `conta --json`
contra o arquivo de casos.

**Alternatives Rejected:** 1. Verbo novo no `roadmap.sh` — mistura cálculo com a leitura da fila e incha o arquivo
mais crítico. 2. A conta no texto da skill — o agente erraria a aritmética e nada seria testável.

**Consequences:** mais um script no pacote e no MANIFEST; ganha um juiz único para a skill, o gravador e os testes.

### Decision 2: O arquivo da conta, `sdd/contas/<ID>.md`

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** a conta mora num arquivo próprio (DEFINE, Clarifications), gravado no mesmo commit da inclusão, e precisa
ser lido por script hoje e pela fatia 3 depois.

**Choice:** markdown com um título e linhas `- chave: valor` (o mesmo jeito da fila), chaves em ASCII, uma por linha,
sem repetição. Chaves:

| Chave | Quando | Valor |
|---|---|---|
| `formula` | sempre | `1` (a versão da fórmula; a G11 fica para a fatia 3, mas o número já vai) |
| `data` | sempre | `AAAA-MM-DD` |
| `tipo` | sempre | `conta` ou `obrigatoria` |
| `obrigatoria` | tipo obrigatoria | `lei`, `seguranca` ou `defeito` |
| `descricao` | tipo obrigatoria | o defeito ou a obrigação, numa frase |
| `quem_faz` | tipo conta | o cargo e como se faz hoje |
| `vezes_mes` | tipo conta | número ou `nao sei` |
| `minutos_vez` | um dos 3 | número ou `nao sei` |
| `reais_vez` | um dos 3 | receita líquida ou saída evitada a cada vez |
| `multa_valor` + `multa_vezes_ano` | um dos 3 | a multa e quantas vezes ela aconteceu num ano |
| `valor_hora` | tipo conta | número ou `nao sei` |
| `manter_reais`, `manter_horas` | tipo conta | número (0 vale) ou `nao sei` |
| `esforco` | tipo conta | `formiga`, `girafa` ou `elefante` |
| `implantacao_horas` | opcional | número informado pelo aluno; ausente ⇒ 8, 24 ou 60 pelo esforço |
| `veredito` | sempre | `fazer agora`, `fatiar`, `estacionar`, `nao fazer`, `sem conta` ou `obrigatoria` |
| `escolha` | sempre | o que o aluno decidiu: um dos 4 vereditos |
| `motivo` | escolha ≠ veredito, ou escolha `nao fazer` | uma frase |

Regras do `conferir`: chave desconhecida ou repetida ⇒ 2; valor com quebra de linha não existe numa linha, mas o
gravador recusa o arquivo cujas linhas de valor tragam `\r` sozinho ou caractere de controle (AT-013); número aceita
vírgula ou ponto decimal, sem separador de milhar; `veredito` ≠ o calculado ⇒ 2 (um valor colado não muda o
veredito gravado); `escolha` ≠ `veredito` sem `motivo` ⇒ 2 (AT-006); `obrigatoria` sem `descricao` ⇒ 2 (AT-007).
Texto livre (`quem_faz`, `descricao`, `motivo`) até 300 caracteres. `valor_hora`, `vezes_mes`, `minutos_vez`,
`reais_vez`, `multa_valor` e `multa_vezes_ano` informados têm de ser maiores que zero ⇒ senão 2, com o conserto
"responda 'nao sei' ou um número maior que zero" (revisão D1, N1: zero dividiria a conta); `manter_reais` e
`manter_horas` aceitam 0; `implantacao_horas`, quando informada, tem de ser maior que zero (revisão D3, N2).

**Rationale:** o formato de linhas é o que o aluno já vê na fila; cada chave vira uma pergunta, e a fatia 3 acrescenta
chaves do realizado sem mudar as atuais.

**Alternatives Rejected:** 1. YAML — o pacote não tem leitor de YAML (stdlib só). 2. JSON — o aluno abre o arquivo e
não o lê.

**Consequences:** a conta fica legível no GitHub do aluno; o valor da hora também (aviso de repositório público,
Decision 6).

### Decision 3: A fórmula em frações, com a regra de arredondamento da G09

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** G09 aplicada no DEFINE: entrada decimal sem `float`, vereditos na fração exata, arredondamento definido.

**Choice:** `num(texto)` troca a vírgula por ponto e devolve `Fraction(texto)` (que lê "0.1" exato). Ganho, manter,
líquido, payback e equilíbrio são `Fraction`. Os vereditos comparam frações (`payback <= 12`, `> 36`). Exibição:
`meio_para_cima(x, casas)` com `Fraction` (`floor(x * 10**casas + 1/2)`); reais com 2 casas e vírgula; semanas =
meses × 52/12; prazo em semanas abaixo de 2 meses, em meses até 24, em anos acima, sempre inteiro e meio para cima;
equilíbrio = `ceil` exato (`-((-a) // b)` em frações). O texto do prazo segue a régua de ordem de grandeza: "cerca de".

**Rationale:** a mesma conta dá sempre o mesmo número, e o arquivo de casos tem fronteiras que uma conta em `float`
erra (AT-012).

**Alternatives Rejected:** `Decimal` — exige contexto de precisão e a divisão por 3 não é exata.

**Consequences:** nenhuma dependência nova; o JSON leva as frações como texto (`"40/3"`) e o valor de exibição.

### Decision 4: "Não fazer" num commit só, pelo gravador

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** AT-005: a conta e a frente com a decisão "não fazer", num commit; o motivo sai no quadro (I-16).

**Choice:** `incluir <ID> … --conta <arquivo>` lê a conta; com `escolha: nao fazer`, o gravador põe na frente
`decisao: descartada <data>, não fazer: <motivo>; poupa <N> h`, com N = as horas de implantação da conta (meio para
cima, inteiro). A ficha não é exigida (UX U-01). O `lista` acha essas frentes pelo prefixo `não fazer:` do motivo no
`roadmap.sh quadro --json` e soma o `poupa <N> h`. Verbo novo `conta <ID> --de <arquivo>`: grava ou troca a conta de
uma frente que já está na fila (o mesmo caminho do verbo `ficha`), para o "sem conta" que ganha os números depois.

**Rationale:** o `descartar` e o leitor da decisão não mudam (I-10); nenhuma chave nova na fila (I-03).

**Alternatives Rejected:** 1. A frente fora da fila, só com a conta — o quadro e o `estado` não mostrariam a decisão.
2. `incluir` e `descartar` em 2 commits — a fila fica num estado intermediário que outra sessão pode ver.

**Consequences:** o motivo do "não fazer" é público; por isso a recusa de reais vale para ele (Decision 5).

### Decision 5: Reais fora do quadro, em duas camadas

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** AT-008; a recusa sozinha não alcança fichas e filas antigas (I-24).

**Choice:** padrão `R\$\s*\d` (`RS_NUM`).
1. **Recusa na gravação:** o gravador recusa (exit 2) `--nome`, `--por-que`, `--proxima`, `--motivo` e o `motivo` da
   conta com escolha `nao fazer` que casem o padrão; o `roadmap.sh ficha --checar` recusa o padrão nas 3 seções
   públicas da ficha. Mensagem: "🛑 O quadro publicado não mostra valores em reais (<campo>: "R$ 1.600")." /
   "→ escreva em horas ("20 horas por mês") ou tire o valor."
2. **Máscara no JSON:** `documento()` do `roadmap.sh` passa nome, próxima, por que, motivo da decisão e as 3 seções da
   ficha por `mascarar(s)`, que troca cada `R$ <número>` por `R$ …`. O conjunto de chaves não muda (`test_f33s3`).

O `lint` da fila não reprova reais (uma fila antiga não quebra depois da atualização).

**Rationale:** a recusa ensina na hora; a máscara garante o aceite para o que já está gravado.

**Alternatives Rejected:** erro no `lint` — a fila de quem já escreveu reais reprovaria depois do upgrade.

**Consequences:** um texto antigo com reais aparece com `R$ …` no quadro, que é o efeito desejado (DEFINE, A-002).

### Decision 6: A `sdd-roadmap` 1.4.0, na ordem nova

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Context:** UX review U-01 (aceito), U-02 a U-12; AT-001, AT-010, AT-013; fatia 2 fora.

**Choice:** a seção Incluir passa a ter, nesta ordem:
1. **Obrigatória?** o agente reconhece pela descrição e confirma (U-11); sim ⇒ tipo, descrição e apetite em horas,
   conta `tipo: obrigatoria`, e segue para a ficha.
2. **Esforço** (pergunta de hoje) e as **4 perguntas**, uma por vez, com "pergunta N de 4", exemplo e unidade (texto do
   UX review), repetindo o entendido com a unidade. A 1ª pede o cargo, não o nome (AT-013).
3. Antes de gravar valor em reais: o aviso de repositório público, uma vez, com a saída de responder em horas (U-10).
4. Rascunho da conta num arquivo temporário ⇒ `carteira.sh conta --de` ⇒ o bloco do resultado, sem conta de cabeça.
5. O veredito e as saídas: aceitar; seguir outro caminho com o motivo (U-07); "fatiar" pergunta o menor pedaço (U-05).
6. "Não fazer" aceito ⇒ o resumo, o OK, `incluir … --conta` e a confirmação com as horas poupadas (U-08). Fim.
7. Senão a ficha: Objetivo e Principais funções perguntados; Benefícios rascunhados da 1ª resposta; Prioridade do
   veredito (fazer agora ou fatiar ⇒ alta; estacionar ⇒ baixa); a investigação como hoje; o Prompt de início cita
   `sdd/contas/<ID>.md`. O resumo mostra tudo antes do OK; o aluno corrige ali.

Revisão semanal: `carteira.sh lista` e "alguma frente sem conta ganhou os números?". `references/como-falar.md`:
glossário (payback, ponto de equilíbrio, os 4 vereditos, sem conta, obrigatória) e um exemplo completo do resultado.

**Rationale:** é o fluxo aceito pelo Roberto; o texto é o do UX review, para o teste com 5 alunos usar o mesmo.

**Consequences:** `sdd-roadmap` 1.3.0 → 1.4.0; a primeira inclusão cai de 10 para 8 perguntas.

### Decision 7: Docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-11 |

**Choice:** `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` ganham a seção "A conta da frente" (as 4 perguntas,
os vereditos, a régua de 12 e 36 meses, o arquivo da conta, o "não fazer", a máscara de reais, o `carteira.sh`);
`docs/cli-conventions.md`, a linha do `carteira.sh` (0 · 2 · 11 · 64) e o 2 novo do gravador. A versão do Open sobe
na Release (minor).

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `tests/fixtures/carteira/casos.json` | Create | fonte única da fórmula: casos do AT-002, AT-003, AT-004, AT-009 e AT-012 | — |
| 2 | `sdd/templates/CONTA_FRENTE_TEMPLATE.md` | Create | molde do arquivo da conta | — |
| 3 | `sdd/bin/carteira.sh` | Create | `conta`, `conferir`, `lista` | 1, 2 |
| 4 | `sdd/bin/roadmap.sh` | Modify | `mascarar()` no JSON; reais nas seções públicas no `ficha --checar` | — |
| 5 | `sdd/bin/roadmap-gravar.sh` | Modify | `--conta`, verbo `conta`, "não fazer", recusa de reais e de controle | 3, 4 |
| 6 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | Incluir na ordem nova, revisão semanal, 1.4.0 | 3, 5 |
| 7 | `.agents/skills/sdd-roadmap/references/como-falar.md` | Modify | glossário e exemplo do resultado | 6 |
| 8 | `docs/fronts-queue.md` | Modify | seção "A conta da frente" | 3, 5 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | o mesmo em português | 3, 5 |
| 10 | `docs/cli-conventions.md` | Modify | exits do `carteira.sh` e do gravador | 3, 5 |
| 11 | `MANIFEST.txt` | Modify | os 4 arquivos novos | 1, 2, 3, 12 |
| 12 | `tests/test_f53_carteira_de_frentes.py` | Create | AT-001 a AT-013 | 1–10 |

**Total Files:** 12

---

## Landmines aplicáveis

Varredura rodada em 2026-12-11 (`playbook-lint.sh --grep`: roadmap, fila, ficha, quadro, json, R$, float, arredond,
Fraction, Windows, UTF-8, git show, push, gravador, decimal); entradas abertas inteiras.

| LM | Veredito | Como |
|---|---|---|
| LM-012 | ✔ tratado | o arquivo de casos e os testes não têm número com 11 dígitos seguidos (os maiores são 4 dígitos) |
| LM-014 / LM-015 | ✔ tratado | o `carteira.sh` reconfigura stdout e stderr para UTF-8 e `\n`, como o `roadmap.sh`; os testes chamam com `encoding="utf-8"` |
| LM-017 | ✔ tratado | o `carteira.sh` usa o cabeçalho `_sdd_0` normalizado do `roadmap.sh` |
| LM-030 | ✔ tratado | os testes não exportam `PYTHONIOENCODING` além do que a suíte já põe |
| LM-042 | ✔ tratado | plataforma pelas constantes de `tests/apoio.py` |
| LM-054 | ✔ tratado | nenhum texto de caso com forma de chave |
| LM-064 | ✔ tratado | o gravador já lê e regrava pelo caminho em bytes (`git_bytes`, `hash-object --stdin`); a conta entra pelo mesmo `montar_commit` |
| LM-004 / LM-016 / LM-034 / LM-048 | N.A. | sem migration, teto de processo, PATH de links nem evidência copiada entre branches |

---

## Code Patterns

### Pattern 1: a fórmula

```python
from fractions import Fraction as Q
PADRAO_ESFORCO = {"formiga": Q(8), "girafa": Q(24), "elefante": Q(60)}

def num(v):
    v = v.strip().replace(",", ".")
    if v == "nao sei":
        return None
    if not re.fullmatch(r"\d+(\.\d+)?", v):
        raise Invalida("número fora do molde: %s" % v)
    return Q(v)

def positivo(chave, q):            # revisão D1, N1: hora, vezes, minutos e reais nunca 0
    if q is not None and q <= 0:
        raise Invalida("%s igual a zero" % chave)
    return q

def calcular(c):                     # só roda sobre a conta que o conferir aceitou (zeros já recusados)
    if c["tipo"] == "obrigatoria":
        return {"veredito": "obrigatoria"}
    I = c.get("implantacao_horas")   # revisão D2, N1: "is None", nunca "or" (0 não vira o padrão calado)
    if I is None:
        I = PADRAO_ESFORCO[c["esforco"]]
    H = c.get("valor_hora")
    if c.get("multa_valor") is not None:
        V, por_vez_r = Q(1), c["multa_valor"] * c["multa_vezes_ano"] / 12
    else:
        V, por_vez_r = c.get("vezes_mes"), c.get("reais_vez")
    M = c.get("minutos_vez")
    if V is None or (M is None and por_vez_r is None):
        return sem_conta("quantas vezes por mês e quanto tempo (ou quanto em reais)")
    precisa_h = por_vez_r is not None or (c.get("manter_reais") or 0) > 0
    if precisa_h and H is None:
        return sem_conta("o valor da hora")
    g1 = M / 60 if M is not None else por_vez_r / H          # ganho por vez, em horas
    melhor = c.get("manter_reais") is None or c.get("manter_horas") is None
    manter = 0 if melhor else c["manter_reais"] / H + c["manter_horas"] if c["manter_reais"] else c["manter_horas"]
    liq = V * g1 - manter
    if liq <= 0:
        return {"veredito": "nao fazer", "nunca": True, ...}
    p = I / liq
    elefante = c["esforco"] == "elefante" or I > 40
    v = "nao fazer" if p > 36 else "fatiar" if elefante else "fazer agora" if p <= 12 else "estacionar"
    if melhor and v in ("fazer agora", "fatiar"):
        v = "sem conta"                                        # melhor caso: só os vereditos ruins valem
        # revisão D3, N1: o bloco do resultado leva "melhor_caso": true e o texto do UX review:
        # "➖ Sem veredito ainda: no melhor caso, sem o custo de manter, ela se paga em cerca de N meses.
        #  Com o custo de manter, posso dizer se vale."  Com "estacionar" ou "não fazer", o veredito vale e o
        #  bloco acrescenta "(no melhor caso, sem o custo de manter)".
    eq = teto((I / 12 + manter) / g1)
    ...
```

O `manter` com `manter_reais = 0` não precisa do valor da hora (tudo em horas: o veredito sai sem H, e o custo por
unidade sai em minutos).

### Pattern 2: máscara no JSON

```python
RS_NUM = re.compile(r"R\$\s*\d[\d.,]*")
def mascarar(s):
    return RS_NUM.sub("R$ …", s) if isinstance(s, str) else s
```

---

## Data Flow

1. O aluno pede para incluir uma frente; a skill faz o esforço e as 4 perguntas.
2. A skill grava o rascunho num temporário e roda `carteira.sh conta --de`; mostra o bloco do resultado.
3. O aluno decide; a skill completa `veredito`, `escolha` e `motivo` e, se a frente entra, monta a ficha curta.
4. OK ⇒ `roadmap-gravar.sh incluir … --conta <arq> [--ficha <arq>] --push`: recusas, `conferir`, 1 commit.
5. `roadmap.sh quadro --json` publica sem ler a conta e com os reais mascarados; `carteira.sh lista` mostra o "não fazer".

---

## Integration Points

| Sistema | Contrato |
|---|---|
| `roadmap.sh quadro --json` | mesmas chaves; textos com `R$ <número>` saem como `R$ …` |
| `roadmap.sh ficha --checar` | 2 também para reais nas 3 seções públicas |
| `roadmap-gravar.sh` | `--conta`, verbo `conta`; exits 0 · 2 · 10 · 11 · 20 · 64 (2 ganha as recusas novas) |
| Plataforma que lê o quadro | nada muda (fora do escopo) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Fórmula | AT-002, AT-003, AT-004, AT-009, AT-012 | `unittest`, `carteira.sh conta --json` contra cada caso de `casos.json` | todo caso igual ao esperado |
| Conferência | AT-006, AT-007, AT-013 | `carteira.sh conferir` e o gravador sobre contas inválidas | exit 2 com a causa |
| Gravador | AT-005, AT-008 | repositório temporário com remoto local (`test_f33s2_roadmap_ligacao.Base`) | 1 commit com fila + conta; decisão com `poupa N h`; recusa de reais |
| Quadro | AT-008, AT-011 | `quadro --json` de uma fila com reais e com conta | 0 `R$` com número; chaves iguais; suítes F33, F38, F40 verdes |
| Texto | AT-001, AT-010, AT-013 | leitura da `sdd-roadmap` e do `como-falar.md` | as 4 perguntas, payback, ponto de equilíbrio, ordem de grandeza, aviso público, cargo |
| Regressão | suíte inteira | `unittest discover` | 0 falhas |

Cada AT tem um método `test_at0NN_*`. Casos mínimos do `casos.json`: conciliação (AT-002), painel (AT-002), conciliação
com IA (AT-003), ganho = manter e ganho < manter (AT-004), receita, multa, sem valor da hora com tudo em horas, "não sei"
na 2ª e na 4ª (melhor caso bom e ruim), valor da hora, vezes por mês e implantação iguais a zero (recusa, revisões D1 e D2), obrigatória, elefante, implantação informada de 41 h, payback 12 e 36 exatos,
centavo terminado em 5, equilíbrio já inteiro e entrada "0,1" (AT-012).

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-004 | `sdd/bin/carteira.sh` | `if liq <= 0:` | `if liq < 0:` | ganho = manter deixa de sair "não fazer" |
| AT-012 | `sdd/bin/carteira.sh` | `v = "nao fazer" if p > NAO_FAZER_ACIMA else` | `v = "nao fazer" if p >= NAO_FAZER_ACIMA else` | payback de 36 meses exatos sai "não fazer" |
| AT-008 | `sdd/bin/roadmap.sh` | `return RS_NUM.sub("R$ …", s) if isinstance(s, str) else s` | `return s` | o JSON traz "R$ 1.600" |
| AT-013 | `sdd/bin/roadmap-gravar.sh` | `if CONTROLE.search(linha.replace("\t", " ")):` | `if False:` | conta com `\r` na linha de valor é gravada |
| AT-006 | `sdd/bin/carteira.sh` | `raise Invalida("A escolha difere do veredito e não tem motivo", "escreva o motivo em uma frase.")` | `pass` | conta contrariada sem motivo passa |

No Build, os trechos acima são os do código (o limite de 36 virou a constante `NAO_FAZER_ACIMA`); a F59 mudou o `incluir`
no meio do Build, e a conta passou a usar o código `F<n>` que o gravador dá (BUILD_REPORT, desvios).

---

## Error Handling

| Error Type | Handling | User Message |
|---|---|---|
| conta inválida | `conferir` e `conta` saem 2, nada gravado | 🛑 a causa (chave, linha) / → o conserto |
| reais em texto público | gravador sai 2 | Decision 5 |
| escolha contrariada sem motivo | 2 | "🛑 A escolha difere do veredito e não tem motivo." / "→ escreva o motivo em uma frase." |
| obrigatória sem descrição | 2 | "🛑 Obrigatória sem a descrição." / "→ diga a lei, o risco ou o defeito numa frase." |

---

## Configuration

Nenhuma chave nova: limites (12 e 36 meses), horas por esforço e equilíbrio em 12 meses são fixos (DEFINE).

---

## Segurança

1. **Onde mora cada segredo:** N.A. — sem segredo. O valor da hora é dado do aluno, no arquivo da conta, com o aviso de
   repositório público.
2. **Quem vê e quem muda cada tabela:** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — o gravador usa o git do aluno, como hoje.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **S17 aplicado:** a linha de valor da conta é uma linha só; o gravador recusa caractere de controle (`\r` e os
   abaixo de 0x20) em toda linha da conta e nos `--motivo`, `--por-que`, `--proxima` e `--nome`; o `conferir`
   recalcula o veredito e recusa o gravado que difere, então um texto colado não troca o veredito; a 1ª pergunta pede
   o cargo, não o nome (AT-013).

## Desempenho

N.A. — sem banco.

---

## Observability

`carteira.sh conta` imprime o bloco do resultado; `conferir` e o gravador, uma linha 🛑 / → por erro; `lista`, as
frentes "não fazer" com o total poupado e as "sem conta".

---

## Advisor Ledger

Rodada D1 (2026-12-11, `EXTERNAL_REVIEW_20261211-163237`): revisor `codex` (gpt-6.1-sol), auditor
`openrouter:deepseek/deepseek-v4-flash`, US$ 0,0029; exigida por `review-design` (4 arquivos novos). O revisor não
apontou defeito; o auditor trouxe 1 achado novo.

| Achado | Severidade | Veredito | Evidência |
|---|---|---|---|
| N1 (auditor) | HIGH | APLICADA | Decision 2: hora, vezes, minutos, reais e multa iguais a zero recusados pelo `conferir` e pelo `conta` (exit 2); Pattern 1 ganha `positivo()`; caso no `casos.json` |

Rodada D2 (2026-12-11, `EXTERNAL_REVIEW_20261211-163445`, US$ 0,0035): o revisor não apontou defeito; o auditor, 1.

| Achado | Severidade | Veredito | Evidência |
|---|---|---|---|
| N1 (auditor) | HIGH | APLICADA | Pattern 1: `implantacao_horas` lida com `is None`, nunca `or`; o `calcular` só roda depois do `conferir`, que recusa 0; caso "implantação 0" no `casos.json` |

Rodada D3 (2026-12-11, `EXTERNAL_REVIEW_20261211-163742`, US$ 0,0038): o revisor não apontou defeito; o auditor, 2.

| Achado | Severidade | Veredito | Evidência |
|---|---|---|---|
| N1 (auditor) | HIGH | APLICADA | Pattern 1: o texto do melhor caso (UX review) e a chave `melhor_caso` no JSON; casos de melhor caso bom e ruim no `casos.json` conferem o texto |
| N2 (auditor) | MED | APLICADA | Decision 2: a frase da implantação deixa de se contradizer (informada, maior que zero) |

Rodada D4 (2026-12-11, `EXTERNAL_REVIEW_20261211-164036`, US$ 0,0031): o revisor não apontou defeito; o auditor, 1.

| Achado | Severidade | Veredito | Evidência |
|---|---|---|---|
| N1 (auditor) | HIGH | REBATIDA_EVIDENCIA | Pattern 1, linha do `manter`: o `if c["manter_reais"]` vale para a expressão inteira, então com `manter_reais = 0` ela devolve `manter_horas` sem dividir; rodado em Python 3: `manter_reais=0, manter_horas=10, H=None` dá `manter = 10` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-11 | design-agent | revisão D3: texto do melhor caso e redação da implantação |
| 1.2 | 2026-12-11 | design-agent | revisão D2: N1 aplicado (implantação 0 não vira o padrão) |
| 1.1 | 2026-12-11 | design-agent | revisão D1: N1 aplicado (zero recusado) |
| 1.0 | 2026-12-11 | design-agent | Decisions 1 a 7, manifest de 12 arquivos (nenhum teste fixa a versão da sdd-roadmap) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CARTEIRA_DE_FRENTES.md`
