# DESIGN: F36 S6 — Rodada semanal do app publicado, com aviso só quando piora

> Um script novo (`sdd/bin/seguranca-semanal.sh`, modos `rodada` e `instalar`) e um modelo de Action
> (`sdd/templates/workflows/seguranca-semanal.yml`). O `seguranca-app.sh` ganha uma linha de máquina (`comparacao:`)
> com a nota anterior e os achados novos; o script semanal lê só as linhas de máquina do relatório novo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F36S6_SEGURANCA_APP_CONTINUO |
| **Date** | 2026-12-03 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md](./DEFINE_F36S6_SEGURANCA_APP_CONTINUO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
GitHub (projeto do aluno)                        sdd/bin (no checkout do projeto)
┌──────────────────────────────────────┐
│ seguranca-semanal.yml                │
│  on: schedule (seg) · workflow_dispatch
│  permissions: contents read, issues write
│  1. checkout (persist-credentials: false)
│  2. run:                              │      ┌──────────────────────────────────────────┐
│     [script ausente ⇒ exit 0]         │      │ seguranca-semanal.sh rodada              │
│     gh issue list --json … > abertas  │─────▶│  --dir $RUNNER_TEMP/rodada               │
│     seguranca-semanal.sh rodada …     │      │  --abertas abertas.json --execucao URL   │
│     rc=10 ⇒ gh issue create           │◀─────│  [--publico]                             │
│        --title "$(cat …)" --body-file │      │   │                                      │
│  3. upload-artifact (APP_PUBLICADO.md)│      │   ├─ seguranca-app.sh --saida <dir>/…    │
└──────────────────────────────────────┘      │   │   (saída capturada, nunca repassada) │
                                              │   │   comparação da S5 acha a base em    │
                                              │   │   sdd/reports/evidence/*/ (versionado)│
                                              │   ├─ lê resultado:/nota:/conferencia:/    │
                                              │   │   comparacao: do relatório novo       │
                                              │   ├─ regra fixa "piorou?"                 │
                                              │   ├─ marca + issues abertas da Action     │
                                              │   └─ TITULO.txt + ISSUE.md · exit 0/10/64 │
                                              └──────────────────────────────────────────┘
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `seguranca-semanal.sh rodada` | roda a conferência, decide "piorou?", escreve a issue | bash 3.2 + Python 3.9 stdlib embutido (`python3 -I -B`) |
| `seguranca-semanal.sh instalar` | copia o modelo para `.github/workflows/` sem sobrescrever | o mesmo script |
| `seguranca-semanal.yml` | o agendamento, a permissão mínima e a issue | GitHub Actions, `gh` do `ubuntu-latest` |
| `seguranca-app.sh` 1.4.0 | linha `comparacao:` | o bloco da comparação da S5 |

---

## Key Decisions

### Decision 1: Uma interface só entre os dois scripts: as linhas de máquina do relatório

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** a regra "piorou?" precisa da nota anterior e dos achados novos. A S5 calcula a comparação, mas só lê ids
da rodada anterior e escreve a comparação em prosa.

**Choice:** o `seguranca-app.sh` escreve, logo abaixo de `conferencia:`, a linha
`comparacao: v1 · anterior=<data>|- · nota-anterior=<A+|A|B|C|D|F>|- · novos=<ids>|- · novos-gravidade=alta:N,media:N,baixa:N`.
A nota anterior sai da linha `nota:` do relatório anterior, por expressão inteira (`^nota: (A\+|A|B|C|D|F)( \(parcial\))? · `);
sem casar, `-`. Sem anterior, ou com erro na comparação: `anterior=-` (ou `erro`) e `nota-anterior=-`, e todo
achado conta como novo (as contagens da issue de primeira rodada saem daí). A gravidade vem da ficha da sonda. O `seguranca-semanal.sh` lê só
`resultado:`, `nota:`, `conferencia:` e `comparacao:` do relatório novo, cada uma por expressão inteira.

**Rationale:** um parser só (o do relatório novo, gerado pelo próprio Open); nada de reimplementar a busca do anterior.

**Alternatives Rejected:** 1. o script semanal achar e ler o relatório anterior — rejeitada porque duplica a busca e a
validação da S5 (S17) · 2. JSON à parte — rejeitada porque é um segundo arquivo para o mesmo dado.

**Consequences:** `seguranca-app.sh` 1.4.0; uma linha a mais no relatório (AT-009).

### Decision 2: A regra "piorou?" (fixa)

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-001 e AT-002.

**Choice:** escada `A+ 6 · A 5 · B 4 · C 3 · D 2 · F 1`. Em ordem:
1. `resultado: DESLIGADA` ⇒ 0, "desligada"; `INCONCLUSIVO` ⇒ 0, "inconclusivo"; sem `resultado:` legível ⇒ 64.
2. `CHAVE EXPOSTA` ⇒ AVISO tipo `incidente`.
3. `anterior` é `-` ou `erro` ⇒ AVISO tipo `primeira` se `achados` ≠ `-`; senão 0.
4. nota atual < nota anterior ⇒ AVISO tipo `piorou` (com `nota-anterior=-`, a nota não é comparada e só os novos
   contam); `novos` ≠ `-` ⇒ AVISO tipo `novos`; senão 0. O "(parcial)" já sai na leitura da linha `nota:`.
AVISO é 10, salvo issue aberta igual (Decision 4), que vira 0. O rc do `seguranca-app.sh` só serve para o 64 com slot
preenchido (Decision 5); a decisão é sempre pelas linhas.

**Rationale:** "sem comparação" e limpeza não entram em `novos` (a S5 já os separa); a nota cobre o caso "sem
comparação" que piora de verdade.

**Alternatives Rejected:** 1. avisar em qualquer achado — rejeitada (decisão 1 do brainstorm: só quando piora).

**Consequences:** um achado novo continua avisando até a próxima release; a marca evita a repetição.

### Decision 3: Texto da issue: só texto fixo e números

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-004, S12, G16; em repositório público, issue e registro são de qualquer um.

**Choice:** `TITULO.txt` (uma linha) e `ISSUE.md`, montados só com: texto fixo do script, as notas da escada, os
números de `novos-gravidade` e o link da execução, que só entra se casar com
`^https://github\.com/[A-Za-z0-9-]+/[A-Za-z0-9._-]+/actions/runs/[0-9]+$` (senão, "veja a aba Actions"). Títulos:
`incidente` "Segurança do app: chave secreta exposta no site (nota F)"; `primeira` "Segurança do app: a primeira
rodada semanal achou problema (nota X)"; `piorou` "Segurança do app: a nota caiu de X para Y"; `novos` "Segurança do
app: N problema(s) novo(s) desde a última publicação (nota Y)". O corpo diz o que fazer em linguagem de aluno (abrir o
relatório anexado; pedir ao agente `/sdd-seguranca app`; fechar a issue depois de consertar e publicar). Última
linha: `<!-- sdd-seguranca-semanal:<marca> -->`, `marca` = 16 primeiros hex de
`sha256("v1|<resultado>|<nota>|<achados ordenados>")`. O script imprime só o título, a nota e o desfecho; a saída do
`seguranca-app.sh` é capturada e descartada.

**Rationale:** nada que veio do app, do relatório anterior ou do catálogo entra no texto, então não há o que escapar.

**Alternatives Rejected:** 1. listar as fichas dos achados — rejeitada pelo perfil de risco (issue curta e sem
detalhe) · 2. repassar a saída do `seguranca-app.sh` — rejeitada: o terminal traz nomes de tabela.

**Consequences:** o aluno precisa abrir o relatório anexado para os detalhes.

### Decision 4: Issue aberta igual, só da conta da Action

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-005, S17: em repositório público qualquer pessoa abre issue, e uma issue forjada com a marca calaria o
aviso.

**Choice:** `--abertas ARQ` com o JSON de `gh issue list --state open --limit 200 --json number,author,body`. Conta só
item com `author.login` em `{"app/github-actions", "github-actions[bot]"}` (as duas formas do AT-005) e corpo com a linha da
marca exata. Arquivo ausente, maior que 1 MiB, JSON inválido ou que não é lista ⇒ uma linha de aviso e segue como
"sem issue aberta" (avisar a mais é melhor que calar). Com a igual: 0, "já existe a issue #N".

**Rationale:** A-001 conferida em 2026-12-03 com `gh issue view` numa issue pública aberta por uma Action:
`"author":{"is_bot":true,"login":"app/github-actions"}`; `github-actions[bot]` é a forma da API REST.

**Alternatives Rejected:** 1. busca do GitHub por texto — rejeitada: índice atrasado e sem filtro de autor · 2. rótulo —
rejeitada: exige criar o rótulo antes.

**Consequences:** se o aluno fechar a issue sem consertar, a próxima rodada abre outra (registrado no DEFINE).

### Decision 5: Desligada, inconclusiva e erro

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-003; o GitHub manda e-mail quando a execução agendada fica vermelha.

**Choice:** o `seguranca-app.sh` já grava `resultado: DESLIGADA` (slot vazio, sem pedido) e `INCONCLUSIVO`; o semanal
sai 0 nos dois, dizendo qual. `ERRO DE USO` no relatório, relatório ausente, `seguranca-app.sh` ausente ou rc fora de
{0,1,2,3,64} ⇒ 64 com o motivo (a linha `motivo:` do relatório, sem caractere de controle, até 300 caracteres).
`--dir` precisa ficar fora de `sdd/reports` (senão 64): o relatório da rodada nunca vira "anterior" de outra.

**Rationale:** só o erro de verdade deixa vermelho.

**Alternatives Rejected:** 1. vermelho no inconclusivo — rejeitada (decisão 7 do brainstorm).

**Consequences:** site fora do ar por semanas passa sem aviso; o relatório anexado diz "inconclusivo".

### Decision 6: O modelo de Action

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-007, S16, S19, S20.

**Choice:** o arquivo da seção Code Patterns: `schedule` `23 9 * * 1` (segunda, 6h23 em Brasília, fora da hora cheia),
`workflow_dispatch`; `permissions` só `contents: read` e `issues: write`; `concurrency` sem cancelar; `timeout-minutes:
10`; `actions/checkout` e `actions/upload-artifact` presos pelos mesmos SHAs do `release.yml` do Open; valores do
evento só em `env:`; `gh issue create --title "$(cat …)" --body-file …`; artefato só o `APP_PUBLICADO.md`, 90 dias.

**Rationale:** o mesmo estilo e os mesmos SHAs já auditados no Open.

**Alternatives Rejected:** 1. `pull_request` como gatilho — rejeitada: pedido de fora não dispara a rodada.

**Consequences:** em repositório público, o GitHub desliga o agendamento depois de 60 dias sem atividade (documentado).

### Decision 7: O instalador

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-008.

**Choice:** `instalar [--raiz DIR]`: a raiz precisa ser a raiz de um repositório git (`git rev-parse --show-toplevel`
igual à pasta) ⇒ senão 64. Modelo lido de `<pasta do script>/../templates/workflows/seguranca-semanal.yml` (ausente ⇒
64). Destino `.github/workflows/seguranca-semanal.yml`: existe (qualquer conteúdo) ou é atalho, ou `.github` /
`.github/workflows` é atalho ⇒ 10, sem tocar. Senão cria as pastas e copia byte a byte ⇒ 0, dizendo o próximo passo
(commit do arquivo; `security.app_url` preenchido).

**Rationale:** nunca sobrescrever o que a pessoa já tem; atalho poderia apontar para fora do projeto.

**Alternatives Rejected:** 1. `--forcar` — YAGNI.

**Consequences:** atualizar o modelo num projeto é apagar e instalar de novo (documentado).

### Decision 8: Textos, versões e pacote

| **Status** | Accepted | · | **Date** | 2026-12-03 |

**Context:** AT-010; LM-035, LM-037, LM-053, LM-061.

**Choice:** `sdd-seguranca` 1.5.0 (passo 4 do modo app publicado: a oferta de instalar; glossário), `sdd-release`
2.24.3 (`references/seguranca.md`, depois do item 10: a oferta numa linha), `docs/security.md` e
`docs/pt-BR/security.md` (seção da rodada semanal, o limite de 60 dias e como religar), `MANIFEST.txt` (script, modelo,
teste). Troca do starter para o passo novo da `sdd-seguranca` (cita `sdd/bin/`). Testes que fixam `1.4.0`/`2.24.2`
mudam junto (`grep -rnF`).

**Rationale:** as landmines de versão e de starter já morderam antes.

**Alternatives Rejected:** nenhuma.

**Consequences:** versão nova do Open (patch, pelo `next-version.sh`).

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `sdd/bin/seguranca-app.sh` | Modify | linha `comparacao:`; 1.4.0 | — |
| 2 | `sdd/templates/workflows/seguranca-semanal.yml` | Create | o modelo de Action | — |
| 3 | `sdd/bin/seguranca-semanal.sh` | Create | `rodada` e `instalar`; 1.0.0 | 1, 2 |
| 4 | `.agents/skills/sdd-seguranca/SKILL.md` | Modify | passo 4 do modo app publicado; 1.5.0 | 3 |
| 5 | `.agents/skills/sdd-seguranca/references/como-falar.md` | Modify | "rodada semanal", "issue" | 4 |
| 6 | `scripts/starter/trocas/sdd-seguranca.md` | Modify | o passo 4 sem `sdd/bin/` no starter | 4 |
| 7 | `.agents/skills/sdd-release/references/seguranca.md` | Modify | a oferta depois do item 10 | 3 |
| 8 | `.agents/skills/sdd-release/SKILL.md` | Modify | 2.24.3 | 7 |
| 9 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | linha de versão (LM-053) | 8 |
| 10 | `docs/security.md` | Modify | a rodada semanal (EN) | 3 |
| 11 | `docs/pt-BR/security.md` | Modify | a rodada semanal (PT) | 3 |
| 12 | `tests/test_f36s6_continuo.py` | Create | AT-001 a AT-010 | 1, 2, 3, 4, 7, 10, 11 |
| 13 | `MANIFEST.txt` | Modify | script, modelo e teste | 2, 3, 12 |

**Total Files:** 13

Testes que fixam `1.4.0` (sdd-seguranca) e `2.24.2` (sdd-release) mudam junto (`grep -rnF`; não listados um a um).

---

## Landmines aplicáveis

Varredura rodada em 2026-12-03 (`workflow`, `Action`, `GitHub`, `issue`, `seguranca-app`, `relatório`, `MANIFEST`,
`starter`, `versão`, `symlink`, `bash 3.2`, `Windows`, `HOME`, `cron`, `gh`, `token`): 9 aplicáveis.

| LM | Veredito |
|---|---|
| LM-069 | ✔ tratado: nada lido do app vai para a issue (Decision 3); o relatório continua mascarado pelo `escrever_valor` |
| LM-012 | ✔ tratado: nenhum id de execução nem hash inteiro em arquivo do pacote; os SHAs das actions têm 40 hex (já aceitos no `release.yml`) — o publish-gate roda no gate |
| LM-037 | ✔ tratado: manifest item 13 no mesmo commit |
| LM-035 / LM-053 | ✔ tratado: troca do starter (item 6) e `MODO_INICIANTE.md` (item 9); `test_gerar_starter.py` antes do gate |
| LM-061 | ✔ tratado: `grep -rnF '1.4.0'` e `'2.24.2'` em `tests/` antes do gate |
| LM-014 | ✔ tratado: os testes usam o `roda` do `tests/apoio.py` (UTF-8) |
| LM-042 | ✔ tratado: plataforma só pelas constantes de `tests/apoio.py`; `test_windows.py` junto antes do gate |
| LM-043 | N.A.: o script não usa `HOME` |

---

## Contrato de aceite

Cada AT tem um método `test_at0NN_*` em `tests/test_f36s6_continuo.py`. O Verify Gate é o do DEFINE.

---

## Agent Assignment Rationale

Build nesta sessão, modo direto: um script, uma linha num script existente, um YAML e textos.

---

## Code Patterns

### Pattern 1: O modelo de Action

```yaml
name: Segurança do app (semanal)
on:
  schedule:
    - cron: "23 9 * * 1"
  workflow_dispatch:
permissions:
  contents: read
  issues: write
concurrency:
  group: seguranca-semanal
  cancel-in-progress: false
jobs:
  rodada:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5.1.0
        with:
          persist-credentials: false
      - name: Conferência semanal do app publicado
        env:
          GH_TOKEN: ${{ github.token }}
          SDD_EXECUCAO: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
          SDD_PRIVADO: ${{ github.event.repository.private }}
        run: |
          if [ ! -f sdd/bin/seguranca-semanal.sh ]; then
            echo "sdd/bin/seguranca-semanal.sh não está neste projeto: nada a conferir."; exit 0
          fi
          D="$RUNNER_TEMP/rodada"; mkdir -p "$D"
          gh issue list --state open --limit 200 --json number,author,body > "$RUNNER_TEMP/abertas.json" || echo "⚠️ não deu para listar as issues abertas"
          PUB="--publico"; [ "$SDD_PRIVADO" = "true" ] && PUB=""
          rc=0; bash sdd/bin/seguranca-semanal.sh rodada --dir "$D" --abertas "$RUNNER_TEMP/abertas.json" --execucao "$SDD_EXECUCAO" $PUB || rc=$?
          if [ "$rc" = 10 ]; then gh issue create --title "$(cat "$D/TITULO.txt")" --body-file "$D/ISSUE.md"
          elif [ "$rc" != 0 ]; then exit "$rc"; fi
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        if: always()
        with:
          name: seguranca-semanal
          path: ${{ runner.temp }}/rodada/APP_PUBLICADO.md
          if-no-files-found: ignore
          retention-days: 90
```

### Pattern 2: A linha `comparacao:`

```python
def linha_comparacao(ant, compara, erro):
    if erro or not ant:
        return "comparacao: v1 · anterior=%s · nota-anterior=- · novos=- · novos-gravidade=alta:0,media:0,baixa:0" % (
            "erro" if erro else "-")
    novos = sorted(s for c, s in compara if c == "novo" and SONDAS[s]["tipo"] == "achado")
    g = {"alta": 0, "media": 0, "baixa": 0}
    for s in novos:
        g[FICHAS[SONDAS[s]["ficha"]]["c"]["gravidade"]] += 1
    return "comparacao: v1 · anterior=%s · nota-anterior=%s · novos=%s · novos-gravidade=alta:%d,media:%d,baixa:%d" % (
        ant["data"], ant.get("nota") or "-", ",".join(novos) or "-", g["alta"], g["media"], g["baixa"])
```

### Pattern 3: Teste com base e rodada semanal

```python
s = self.servidor(s1.caso("correto")); p = self.projeto(s.base + "/")
self.confere(p, feature="F99_BASE")              # a "última publicação": sdd/reports/evidence/F99_BASE/
s.dados = s1.caso("origem")                      # o host mudou
rc, out, d = self.semanal(p)                     # --dir fora do projeto
self.assertEqual(rc, 10); self.assertIn("a nota caiu de A+ para C", (d / "TITULO.txt").read_text())
```

---

## Data Flow

1. `rodada` valida as opções (`--dir` fora de `sdd/reports`, `--execucao` só guardada), apaga `TITULO.txt` e
   `ISSUE.md` velhos do `--dir`.
2. Roda `bash <bin>/seguranca-app.sh --raiz <raiz> --saida <dir>/APP_PUBLICADO.md` com a saída capturada.
3. Lê as 4 linhas de máquina; aplica a Decision 2; com AVISO, calcula a marca e confere as abertas (Decision 4).
4. `--publico` ⇒ acrescenta a linha ao relatório.
5. Escreve `TITULO.txt`/`ISSUE.md` só no 10; imprime `RESULTADO:` e `→`.

---

## Integration Points

| Ponto | Contrato |
|---|---|
| `seguranca-app.sh` | `--saida`, `resultado:`, `nota:`, `conferencia:`, `comparacao:` |
| `gh` (no `ubuntu-latest`) | `issue list --json number,author,body`; `issue create --title --body-file`; `GH_TOKEN` |
| `sdd-release` / `sdd-seguranca` | oferecem `instalar` numa linha, com OK, quando a URL está no slot e o arquivo falta |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| comportamento | AT-001 a AT-006, AT-008, por subprocesso contra o servidor local da F36 | unittest | cada AT vermelho em `origin/main` |
| contrato | AT-009: saídas, pedidos e `--ficha` iguais nas fixtures; só a linha nova | unittest | — |
| texto | AT-007 (o modelo), AT-010 (skills, docs, manifest, versões) | unittest | — |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `sdd/bin/seguranca-semanal.sh` | `elif nota_ant != "-" and ESCADA[nota] < ESCADA[nota_ant]:` | `elif False:` | nota caiu sem aviso |
| AT-004 | `sdd/bin/seguranca-semanal.sh` | `return "\n".join(corpo)` | `return "\n".join(corpo + [achados])` | ids no corpo da issue |
| AT-005 | `sdd/bin/seguranca-semanal.sh` | `if autor not in AUTORES:` | `if False:` | issue forjada cala o aviso |
| AT-007 | `sdd/templates/workflows/seguranca-semanal.yml` | `  contents: read` | `  contents: write` | permissão a mais |

---

## Error Handling

| Error Type | Handling | Retry? |
|------------|----------|--------|
| slot vazio | 0, "desligada" | — |
| app fora do ar | 0, "inconclusivo" | a próxima semana |
| erro de uso, script ausente | 64 com o motivo (vermelho) | — |
| JSON das abertas ruim | aviso, segue sem issue aberta | — |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `security.app_url` | string | `""` | vazio = rodada desligada |
| cron do modelo | texto | `23 9 * * 1` | o aluno pode editar a linha |

---

## Segurança

1. **Onde mora cada segredo:** nenhum segredo novo; o `GITHUB_TOKEN` só por `env:` (`GH_TOKEN`), nunca impresso; o
   checkout com `persist-credentials: false`.
2. **Quem vê e quem muda cada tabela:** N.A., não há banco.
3. **Credencial de cada agente ou integração:** a Action tem só `contents: read` e `issues: write` (S20).
4. **Cabeçalhos e CORS do host:** N.A.
5. **Itens aplicados no Define:** S17 — só issue da conta da Action conta, JSON com teto (Decision 4). S12 — o corpo da
   issue só tem texto fixo, notas e números; o link só por expressão inteira (Decision 3). S16 — nenhum `${{` dentro de
   `run:`; tudo por `env:` (Pattern 1). S19 — actions presas pelos SHAs do `release.yml`. S20 — permissão mínima.

---

## Desempenho

N.A. — sem banco. Uma rodada: até 30 pedidos ao app; a lista de issues com teto de 200 itens e 1 MiB.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | o registro da execução: título, nota e desfecho; nada da saída do `seguranca-app.sh` |
| Metrics | N.A. |

---

## Advisor Ledger

| Rodada | Nota | Veredito | Onde |
|---|---|---|---|
| D1 | R1@codex / R2@claude (MED) aspas internas no `cmd` do gate | REBATIDA_EVIDENCIA | o `verify-gate.sh --print` lê o `cmd` inteiro (o leitor não é um parser YAML); a mesma forma rodou verde no gate da S5 |
| D1 | R1@claude (MED) `nota-anterior=-` com anterior válido | APLICADA | Decision 2, regra 4; teste `test_at001_regra_fixa_nas_combinacoes` |
| D1 | R3@claude (LOW) login `github-actions` puro | APLICADA | Decision 4: só as duas formas do AT-005 |
| D1 | R4@claude (LOW) `--publico` só com `private == false` | APLICADA | Pattern 1: público, salvo `private == true` (na dúvida, o aviso vale) |
| D1 | R5@claude (LOW) `--title-file` no diagrama | APLICADA | diagrama com `--title "$(cat …)"` |
| D1 | N1 (HIGH, auditor) `upload-artifact` precisaria de `actions: write` | REBATIDA_EVIDENCIA | o `publish-gate.yml` do Open anexa com `upload-artifact` tendo só `contents: read` (linhas 15-16 e 286); o anexo usa o token próprio do runner, não as permissões do `GITHUB_TOKEN` |
| D1 | N2 (MED, auditor) "(parcial)" quebra a escada | REBATIDA_EVIDENCIA | a expressão da linha `nota:` (Decision 1) captura só a letra; teste com `parcial=True` em `test_at001_regra_fixa_nas_combinacoes` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-03 | design-agent | revisão D1 (codex 1, claude 5, auditor 2 novos): 4 aplicadas, 3 rebatidas com evidência |
| 1.0 | 2026-12-03 | design-agent | 8 decisões, 13 arquivos; A-001 a A-003 conferidas (A-003: `sdd/reports/evidence/` é versionado, só `bruto/` e `reviews/` ficam fora) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F36S6_SEGURANCA_APP_CONTINUO.md`
