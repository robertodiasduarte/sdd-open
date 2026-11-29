# DESIGN: F33 — Roadmap, fatia S1 (só leitura)

> Como construir o `sdd/bin/roadmap.sh` (`estado`, `proximo`, `lint`) que o `DEFINE_F33_ROADMAP.md` contratou.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33_ROADMAP |
| **Date** | 2026-11-29 |
| **Author** | design-agent (modo autônomo, pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_F33_ROADMAP.md` (AT-001 a AT-010) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
                 bash sdd/bin/roadmap.sh estado|proximo|lint [--raiz <pasta>]
                                   │
       wrapper bash 3.2 ── lib/python.sh (resolve o python3) ── exporta SDD_ROADMAP_BASH, SDD_ROADMAP_BIN
                                   │
                         python3 -B embutido (<<'PY')
   ┌───────────────────────────────┼─────────────────────────────────────────────┐
   │ 1. padrão  ← sdd/config.yaml project.default_branch (main) → origin/<p>, senão <p> local
   │ 2. fila    ← git show <padrão>:sdd/ROADMAP.md  ── ausente ⇒ 11 PULADO (AT-001)
   │ 3. leitor estrito → Fila{formato, corte, frentes[ id, nome, features, depois, branch, proxima, porque, decisao ]}
   │                   + erros[linha, motivo, conserto]  (AT-006)
   │ 4. disco (só leitura, sem rede; git -c color.ui=never -c core.quotePath=false)
   │      ls-tree -r <padrão> sdd/features sdd/archive sdd/reports sdd/releases  → documentos e ledgers
   │      cat-file --batch                                                     → estado/slice/versão dos ledgers
   │      worktree list --porcelain · for-each-ref refs/heads refs/remotes/origin → abertas = ponta fora da padrão
   │      log --diff-filter=A --name-only <padrão>                             → 1º commit de cada feature (corte)
   │      rev-list <corte>                                                     → conjunto "anterior ao corte"
   │      ls-tree -r <branch> (frente aberta com branch:)                      → fase lida na branch (M3)
   │ 5. derivação: Frente → começada? aberta? encerrada? fase, fatias, onde, último movimento
   │ 6. uma função só: proxima_frente(fila, derivado)  (P7)
   └───────────────────────────────┼─────────────────────────────────────────────┘
             estado (tabela)    proximo (PROXIMO: …)    lint (ERRO/AVISO + Ignorados)
             0 · 10 · 2         0 · 10 · 20 · 2          0 · 2          (64 uso · 11 pulado nos três)
```

Nada é gravado (AT-009). O único processo filho além do `git` é o `trilha.sh` (P10), chamado com o bash do wrapper.

---

## Components

| Component | Purpose | Location |
|-----------|---------|----------|
| Wrapper | Uso, resolvedor do Python, caminho do bash e da pasta `bin`, `exec` do núcleo | `sdd/bin/roadmap.sh` (topo) |
| Leitor da fila | Formato estrito, erros com linha e conserto | heredoc, `ler_fila()` |
| Leitor do disco | Documentos, ledgers, worktrees, branches, corte | heredoc, `Disco` |
| Derivação | Estado de cada frente; `proxima_frente()` | heredoc |
| Saídas | `estado`, `proximo`, `lint` com `RESULTADO:` | heredoc |
| Molde | Fila vazia comentada para quem cria a sua | `sdd/templates/ROADMAP_TEMPLATE.md` |

---

## Key Decisions

### Decision 1: Um arquivo `.sh` com o Python embutido
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** o pacote chama scripts por `bash sdd/bin/x.sh`; o Windows precisa do resolvedor de Python (F16).
**Choice:** `roadmap.sh` no molde do `custo-feature.sh`: wrapper bash 3.2, `lib/python.sh`, `exec python3 -B - "$@" <<'PY'`, com o bloco `_sdd_c.reconfigure(…)` copiado à letra no início do heredoc (LM-015, LM-051).
**Rationale:** um arquivo só no `MANIFEST.txt`; o mesmo caminho de chamada das skills na S2; as guardas de UTF-8 já cobrem o molde.
**Alternatives Rejected:** 1. `.py` separado — rejeitada porque duplica a entrada e foge do contrato `bash sdd/bin/<x>.sh` · 2. bash puro — rejeitada porque o leitor estrito e a derivação em bash 3.2 seriam frágeis.
**Consequences:** arquivo grande (~600 linhas); o `-h` lê o bloco `USO-INICIO/USO-FIM` como os vizinhos.

### Decision 2: A fila é lida da branch padrão, nunca da worktree
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** D3 (um escritor só) e C3 do DEFINE; a resposta tem de ser a mesma em qualquer pasta.
**Choice:** `git show <ref>:sdd/ROADMAP.md`, com `<ref>` = `refs/remotes/origin/<padrão>` se existir, senão `refs/heads/<padrão>`; o slot `project.default_branch` é lido do `sdd/config.yaml` da raiz pelo mesmo leitor de linha do `slot.sh` (só a chave, sem aspas especiais). Sem nenhum dos dois refs ⇒ 64 com o conserto. A saída diz qual ref leu, o sha curto, a data do commit e, se existir `FETCH_HEAD`, há quantos dias foi a última busca (V1).
**Rationale:** a mesma fonte do `trilha.sh` (`--base` padrão `origin/<project.default_branch>`), sem a armadilha da LM-024 (dois leitores comparando fontes diferentes).
**Alternatives Rejected:** 1. ler o arquivo do disco — rejeitada porque cada worktree teria a sua fila · 2. `git fetch` antes — rejeitada pela V1.
**Consequences:** quem quer a fila fresca roda `git fetch` antes; a saída mostra a idade.

### Decision 3: Leitor estrito por linha
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** D2 e G4; o leitor recusa campo de status.
**Choice:** linhas aceitas, fora disso erro com o número da linha: vazia; `<!-- … -->` numa linha; `# Título`; `> nota`; `formato: N` (a 1ª linha com conteúdo depois de título e notas; só `1`); `corte: <tag|AAAA-MM-DD>` (no máximo 1, antes da 1ª frente); `## <ID> <nome>` com `ID` em `[A-Za-z0-9_]+` único; `- <chave>: <valor>` com a chave entre `features`, `depois de`, `branch`, `proxima`, `por que` e `decisao`, cada uma no máximo 1 vez por frente. `features` e `depois de` são listas separadas por vírgula. Nomes de feature e de branch casam `^[A-Za-z0-9_][A-Za-z0-9_./-]*$` (C4). `decisao` casa `encerrada|descartada AAAA-MM-DD, motivo` (regex com 4, 2 e 2 dígitos) com data do calendário. Frente sem `features` é erro.
**Rationale:** o formato aceito é pequeno o bastante para o erro sempre dizer a linha e o conserto.
**Alternatives Rejected:** 1. aceitar e ignorar o desconhecido — rejeitada porque abre a porta ao "status: quase pronto".
**Consequences:** `estado` e `proximo` com fila malformada saem `2` e mandam rodar `lint`.

### Decision 4: Estado da frente com "vale o mais baixo"
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** D1, D5, P8, AT-004.
**Choice:** por frente: `aberta_no_disco` = existe worktree no `branch:` dela, ou o `branch:` existe (local ou `origin/`) com a ponta fora da padrão. `ultimo(f)` = o ledger mais recente de cada feature, pela chave (`data:` de dentro do ledger, `versao:` de dentro — ou a do nome do arquivo — comparada como números, nome do arquivo); o nome é `{slice}_{versão-ou-data}.yaml` (`ledger.md`), então a versão no nome é só desempate. `encerrada` = (`decisao` presente **ou** toda feature tem `ultimo` = `shipado`) **e** não `aberta_no_disco` **e** nenhum `ultimo` em `pausa`. `começada` = algum documento ou ledger da frente (na padrão ou na branch) ou `aberta_no_disco`. Estados: `encerrada` · `aberta` (começada e não encerrada) · `sem começar`.
**Rationale:** o estado mais alto exige todas as evidências; qualquer sinal de trabalho vivo puxa para baixo.
**Alternatives Rejected:** 1. confiar na `decisao` sozinha — rejeitada porque a worktree esquecida sumiria.
**Consequences:** uma frente com a branch velha não apagada continua aberta até a branch ser apagada; o `lint` avisa.

### Decision 5: Fase e próxima ação
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** AT-002, AT-003, C1 do DEFINE, M3.
**Choice:** só contam os prefixos `ESCOPO`, `BRAINSTORM`, `DEFINE`, `DESIGN` e `BUILD_REPORT` e as pastas `releases/<F>/` e `archive/<F>/` (lista fechada: `CUSTO_*`, `PLANO_*`, `PESQUISA_*`, `briefs/` e outros não criam feature; revisão R6). Ordem `Escopo < Brainstorm < Define < Design < Build < Release`; artefatos: `sdd/features/<FASE>_<F>.md` (FASE = ESCOPO, BRAINSTORM, DEFINE ou DESIGN), o mesmo em `sdd/archive/<F>/`, `sdd/reports/BUILD_REPORT_<F>.md` (também em `sdd/archive/<F>/`), e Release = algum ledger `sdd/releases/<F>/*.yaml` (fora `CURATOR-*`). A **feature corrente** da frente é a mais avançada entre as que ainda não têm ledger (trabalho em curso; empate fica com a listada por último); sem nenhuma assim, é a de ledger mais recente. A fase mostrada é a da feature corrente (revisão R3). Lida na árvore do `branch:` quando a frente está aberta no disco, senão na padrão. Próxima ação: sem nada ⇒ Brainstorm; `Escopo` ⇒ Brainstorm; `Brainstorm` ⇒ Define; `Define` ⇒ Design; `Design` ⇒ Build; `Build` ⇒ Release; `Release` com algum último ledger `parcial` ou `pausa` ⇒ a `proxima:` (ou "decidir a próxima fatia"), comando `/sdd-new-session`; `Release` com todos `shipado` e a frente aberta só pela branch ⇒ "fechar a branch <b>" (comando `git worktree remove <pasta>` ou `git branch -d <b>`). O comando das outras é `/sdd-<etapa> <documento da fase atual>`.
**Rationale:** o mesmo critério do `RESUMO_ETAPA.md` (artefato presente), num nível acima.
**Alternatives Rejected:** 1. fase só da última feature — rejeitada porque a ordem das features na lista não é garantia de cronologia.
**Consequences:** a amostra do brainstorm passa a mostrar a F23 em Release (C1).

### Decision 6: Corte pelo conjunto de commits do ponto de corte
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** D4, AT-005, AT-007, AT-008, M2.
**Choice:** `corte:` com `AAAA-MM-DD` ⇒ `git rev-list -1 --before=<data>T23:59:59 <ref>`; senão `git rev-parse --verify -q <valor>^{commit}`. Vazio ⇒ erro de corte (lint 2, proximo 20). `antes = set(rev-list <corte>)`. 1º commit de cada feature: um `git log --diff-filter=A --name-only --format=@%H <ref> -- sdd/features sdd/archive sdd/reports sdd/releases`, guardando o mais antigo por feature; feature anterior ao corte ⇔ esse commit ∈ `antes`. Branch sem worktree anterior ao corte ⇔ a data do commit da ponta ≤ a data do commit do corte. Worktree aberta ignora o corte. Sem `corte:`, nada é anterior.
**Rationale:** duas chamadas ao git para todas as features, em vez de uma por feature.
**Alternatives Rejected:** 1. `merge-base --is-ancestor` por feature — rejeitada pelo custo no privado (84 features).
**Consequences:** feature renomeada parece nova (A-001 do DEFINE).

### Decision 7: Aberta = ponta fora da padrão; conserto pequeno só para worktree
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** AT-006, AT-007, P10 consertada, C2.
**Choice:** branches de `refs/heads` e `refs/remotes/origin` (o remoto só quando não há local de mesmo nome), fora a própria padrão e `HEAD`; aberta ⇔ listada por `git for-each-ref --no-merged=<ref>` (uma chamada só). **Fila alterada fora da padrão (AT-006, revisão R4):** para cada branch aberta, `git diff --name-only <merge-base> <ponta> -- sdd/ROADMAP.md` não vazio; para a pasta atual fora da padrão, `git diff --name-only <merge-base> -- sdd/ROADMAP.md` (o commitado mais o que não foi). Branch só atrasada em relação à padrão não acusa. Worktrees por `git worktree list --porcelain`, fora a que está na padrão e as `prunable`; a destacada (sem branch) com a ponta fora da padrão é avisada pelo caminho. Uma worktree sem frente é conserto pequeno ⇔ nenhum documento de fase novo (abaixo) **e** `bash trilha.sh ROADMAPSONDA --base <ref>` (rodado com `cwd` na worktree; o nome começa por letra porque o `trilha.sh:43` recusa `_`, revisões N1 e R1) sai `0`; o filtro de documento vem antes, para chamar a trilha só quando preciso. Documento de fase novo: nenhum `sdd/features/<FASE>_*.md` (as mesmas 4 fases) aparece no `git diff --name-only <merge-base>` nem no `git ls-files --others --exclude-standard` da worktree. Branch sem worktree não tem a exceção.
**Rationale:** reusar a regra da trilha curta, sem copiar os limites (3 arquivos, 100 linhas).
**Alternatives Rejected:** 1. reimplementar a trilha em Python — rejeitada porque duas regras de "conserto pequeno" descolariam.
**Consequences:** branch de conserto sem worktree e posterior ao corte gera aviso; o conserto é apagar a branch ou dar uma linha.

**Último movimento e dependência (revisão R7):** último movimento = a data do commit mais recente entre a ponta do `branch:` aberto e `git log -1 <ref> -- <caminhos achados das features da frente>`, no fuso do commit (`DD/MM`). "Trabalho antes da dependência" = a frente está começada e uma dependência não está encerrada **agora**.

**Raiz dos documentos (revisão R2):** só `sdd/` (o desenho do pacote). Documento de um SDD antigo em outra pasta (como `.claude/sdd/`) não é lido; num projeto assim, o corte cobre o passado.

### Decision 8: Saída fixa e exit codes
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** AT-001 a AT-005, convenção `docs/cli-conventions.md`.
**Choice:** última linha sempre `RESULTADO: <PALAVRA>`: `OK` (0), `REPROVOU` (2, com fila malformada nos três comandos), `NADA A FAZER` (10), `PULADO` (11), `BLOQUEADO` (20), `ERRO DE USO` (64). Erros `🛑 ERRO · sdd/ROADMAP.md, linha N: <motivo>` + `→ <conserto>`; avisos `⚠️  AVISO · <motivo>` + `→ <conserto>`. O `lint` termina com `Ignorados: …` e `<a> aviso(s), <e> erro(s)`. Datas `DD/MM`.
**Rationale:** as telas aceitas no brainstorm, com a palavra da convenção (`REPROVOU`, não `REPROVADO`).
**Alternatives Rejected:** 1. JSON — rejeitada: a S2 só precisa do exit e da linha `PROXIMO:`.
**Consequences:** a S2 lê `PROXIMO:` e o exit, nada mais.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f33_roadmap.py` | Create | AT-001 a AT-009 com repositórios git de fixture, vermelhos antes | (general) | None |
| 2 | `sdd/bin/roadmap.sh` | Create | O script (Decisions 1 a 8) | (general) | 1 |
| 3 | `sdd/templates/ROADMAP_TEMPLATE.md` | Create | Molde da fila | (general) | 2 |
| 4 | `docs/fronts-queue.md` | Create | Doc EN: fila, comandos, regras, exit codes | (general) | 2 |
| 5 | `docs/pt-BR/fronts-queue.md` | Create | Doc pt-BR | (general) | 4 |
| 6 | `docs/cli-conventions.md` | Modify | Linha do `roadmap.sh` e palavras do `RESULTADO` | (general) | 2 |
| 7 | `README.md` | Modify | Link para o doc | (general) | 4 |
| 8 | `README.pt-BR.md` | Modify | Link para o doc | (general) | 5 |
| 9 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | Entrada `roadmap` (script, comandos, exits, molde) | (general) | 2 |
| 10 | `MANIFEST.txt` | Modify | 5 arquivos novos (LM-037) | (general) | 1, 2, 3, 4, 5 |

**Total Files:** 10

`.gitattributes` não muda: `sdd/** export-ignore` já tira o `sdd/ROADMAP.md` do pacote, e `sdd/bin` e
`sdd/templates` já estão liberados com as duas linhas (LM-045). O AT-010 prova pelo pacote montado.

---

## Landmines aplicáveis

Varredura em 2026-11-29 (`--grep` por `sup:` deu 0; busca no texto inteiro por `worktree`, `branch`, `ledger`,
`MANIFEST`, `gitattributes`, `Windows`, `python3`, `merge-base`, `CRLF`, `fixture`, `exit 0`, `TMPDIR`, `git`;
entrada inteira lida para cada LM).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | Testes executam o script em repositórios git reais, dos dois lados; 3 sabotagens |
| Asserção que não avalia nada | LM-002 | ✔ tratado | Testes rodados vermelhos antes do script (log em `evidence/`) |
| Número de 11 dígitos no pacote | LM-012 | ✔ tratado | Nenhum hash inteiro nem id de run nos textos; shas curtos de 7 |
| `subprocess` sem encoding | LM-014 | ✔ tratado | Testes por `Sandbox.roda` de `tests/apoio.py`; o núcleo lê o git com `encoding="utf-8", errors="replace"` |
| Saída do Python no Windows | LM-015, LM-051 | ✔ tratado | Bloco `_sdd_c.reconfigure(…)` copiado à letra no início do heredoc |
| Fallback calado do caminho | LM-017 | ✔ tratado | Wrapper copia a resolução de `$0` com `\`→`/` do `custo-feature.sh` |
| Valor de fonte trocada | LM-024 | ✔ tratado | Padrão vem do mesmo slot que o `trilha.sh` usa (Decision 2) |
| `bash` do WSL pelo Python | LM-029 | ✔ tratado | O wrapper exporta `SDD_ROADMAP_BASH="${BASH}"`; o núcleo chama o `trilha.sh` por esse caminho |
| Saída do git com cor | LM-033 | ✔ tratado | Todo `git` com `-c color.ui=never -c core.quotePath=false`, e `--no-color` onde existe |
| Arquivo novo fora do `MANIFEST.txt` | LM-037 | ✔ tratado | Item 10, no mesmo commit; publish-gate sobre o pacote antes do gate |
| Plataforma por `os.name` | LM-042 | ✔ tratado | Testes só com as constantes de `tests/apoio.py`; `test_windows.py` roda junto |
| Liberação de pasta no export | LM-045 | N.A. | Nenhuma pasta nova liberada; o AT-010 confere o pacote |
| `mktemp -d` sem molde no Mac | LM-052 | N.A. | O script não cria pasta temporária |
| `discover` sem teste sai 0 | LM-058 | ✔ tratado | `test -f tests/test_f33_roadmap.py` no gate |
| Emoji no grep do Windows | LM-059 | N.A. | Ninguém procura emoji na saída com `grep`; os testes leem em Python |
| Teto de skill, starter, versão de skill, perguntas | LM-035, LM-038, LM-044, LM-053, LM-055 | N.A. | A S1 não toca skill |
| CRLF em evidência | LM-048 | ✔ tratado | `sdd/reports/evidence/** -text` já existe |
| Sinal, PATH, calço, paralelismo | LM-016, LM-030, LM-031, LM-032, LM-034 | N.A. | Sem sinal, sem PATH restrito, sem calço novo; suíte em série |

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin` e textos do método; o repositório não tem `layers:` configurado.

---

## Code Patterns

### Pattern 1: Git só de leitura

```python
def git(*args, cwd=None, ok=(0,)):
    p = subprocess.run(["git", "-c", "color.ui=never", "-c", "core.quotePath=false", *args],
                       cwd=cwd or RAIZ, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       encoding="utf-8", errors="replace")
    return p.returncode, p.stdout
```

Proibidos no núcleo (o teste de não-escrita os pega): `fetch`, `pull`, `worktree prune`, `gc`, `update-ref`,
`status` (refresca o índice), qualquer `open(…, "w")`.

### Pattern 2: Uma função só para a próxima (P7)

```python
def proxima_frente(fila, d):
    for f in fila.frentes:
        if d.estado[f.id] == "encerrada":
            continue
        if all(d.estado.get(dep) == "encerrada" for dep in f.depois):
            return f
    return None
```

O `estado` marca com `▶` a frente devolvida por esta mesma função.

candidato a pattern: `sdd/bin` (leitor estrito de arquivo de controle em markdown).

---

## Data Flow

```text
1. wrapper → python: argv, SDD_ROADMAP_BASH, SDD_ROADMAP_BIN
2. padrão → ref; git show ref:sdd/ROADMAP.md (ausente ⇒ 11)
3. ler_fila → Fila + erros   (erros ⇒ lint 2; estado/proximo 2)
4. Disco(ref, fila) → documentos, ledgers, branches, worktrees, corte
5. derivar → estado, fase, fatias, onde, último movimento por frente
6. comando → saída + RESULTADO + exit
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| git local | processo filho, só leitura | nenhuma |
| `sdd/bin/trilha.sh` | processo filho (bash do wrapper) | nenhuma |

---

## Testing Strategy

Fixtures: repositórios git temporários (`Sandbox.repo()` de `tests/apoio.py`) com `GIT_COMMITTER_DATE` e
`GIT_AUTHOR_DATE` fixos, `refs/remotes/origin/main` posto por `update-ref` (sem rede) e o remoto `origin` com URL
inválida. A fixture "Open de 29/11" reproduz: F23 (3 features, ledgers `s1`, `b3`, `b2` `parcial`, `BUILD_REPORT`),
F25 e F32 publicadas antes do corte, tag `v2.30.0`, worktree `feat/f32-kb-wiki` com a ponta fora da `main` e 17 s
anterior à tag, worktree `f32-publicar` já na `main`, 4 branches antigas, e a worktree `feat/f33-roadmap` com ESCOPO e
BRAINSTORM.

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit/CLI | AT-001: sem fila; fila só na worktree | `tests/test_f33_roadmap.py` | `unittest` | 3 comandos × 2 casos saem 11 |
| Unit/CLI | AT-002, AT-003: fase (padrão, `archive`, branch), fatias, onde, último movimento, contagem, ▶ = `PROXIMO`, 10 sem candidata | idem | `unittest` | cada coluna com o lado que muda |
| Unit/CLI | AT-004: `decisao` com worktree aberta, todos `shipado` com branch aberta, `pausa` | idem | `unittest` | aberta nos 3; aviso no 1º |
| Unit/CLI | AT-005: `depois de` inexistente, tag inexistente, data antes do 1º commit | idem | `unittest` | proximo 20, lint 2 |
| Unit/CLI | AT-006: cada erro do leitor (formato, chave, decisão, duplicata, sem features, nome fora do molde, alterada fora da padrão) e uma fila válida que passa | idem | `unittest` | 8 erros + 1 verde |
| Unit/CLI | AT-007, AT-008: worktree sem linha, só-documentos, conserto pequeno, worktree pré-corte, branch pré-corte, feature pós e pré-corte por tag e por data, trabalho antes da dependência | idem | `unittest` | avisa / não avisa em cada par |
| Unit/CLI | AT-009: foto de `os.walk` da raiz e das worktrees (fora de todo `index` e do `FETCH_HEAD`) antes e depois dos 3 comandos; `GIT_TRACE` num arquivo e nenhum `fetch`, `ls-remote` nem `remote-` nele, com o `origin` numa URL https (revisão R5); as 4 telas da fixture "Open de 29/11" | idem | `unittest` | igualdade byte a byte |
| Unit/CLI | R6: arquivos intrusos (`CUSTO_X.md`, `PLANO_Y.md`, `briefs/z.md`) não viram feature; ledger nomeado por data ordena pelo `data:` | idem | `unittest` | nenhum aviso de feature-fantasma |
| Integration | AT-010 | suíte inteira, `check-versions.py`, publish-gate sobre o pacote | Verify Gate | exit 0 |
| Real | Open e privado, só leitura (critérios de sucesso) | log em `sdd/reports/evidence/F33_ROADMAP/` (do privado, só contagens) | `roadmap.sh` | < 10 s no Open |

Cada teste imprime a contagem por AT (`AT-nnn … (PASS n · FAIL n)`, F31).

**Sabotagens** (sem superfície de dano; três assim mesmo, LM-001):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-005` | `sdd/bin/roadmap.sh` | `if dep not in ids:` | `if False:` | o `depois de` inexistente deixa de bloquear |
| `AT-004` | `sdd/bin/roadmap.sh` | `and not disco and not pausa` | `and not pausa` | a frente com worktree aberta vira encerrada |
| `AT-001` | `sdd/bin/roadmap.sh` | `sys.exit(11)` | `sys.exit(0)` | sem fila, o comando deixa de sair 11 |
| `AT-009` | `sdd/bin/roadmap.sh` | `rc, top, _ = git(` | `git("fetch", "-q", "origin"); rc, top, _ = git(` | o `GIT_TRACE` mostra o `fetch` |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Fora de um repositório git | 64, "rode dentro do projeto" | No |
| Padrão sem ref local nem `origin/` | 64, "confira `project.default_branch` ou crie a branch" | No |
| `git` falha numa leitura | 64 com o comando e a 1ª linha do erro; nunca um estado inventado | No |
| Ledger ilegível ou sem `estado:` | a feature conta como `parcial` (vale o mais baixo) e o `lint` avisa | No |
| `trilha.sh` sai 2 ou 64 | a worktree não é conserto pequeno (vale o aviso) | No |
| Python ausente | 64 com a mensagem do resolvedor | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `project.default_branch` | string | `main` | Já existe; define a padrão |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — nenhuma; o script não usa rede.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum. S16 (`sempre`): nome vindo da fila só vira argumento de `git` depois do molde da Decision 3, numa lista de argumentos, sem `shell=True` nem `eval`.

---

## Desempenho

- N.A. — sem banco. Tempo de leitura do git medido no Open (< 10 s) e no privado (registrado).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | Saída do terminal; `lint` resume o ignorado por tipo, para conferir à mão |

---

## Advisor Ledger

Revisão do DESIGN exigida (`sdd-fluxo.sh review-design`: 5 arquivos novos). Rodada D1: `adversarial-review.sh` com revisor `openrouter:deepseek/deepseek-v4-pro` e auditor `openrouter:qwen/qwen3.7-plus` (diversidade: modelo; US$ 0,03; `EXTERNAL_REVIEW_20261129-095503`). O revisor aprovou em 22 s sem achados, e o script avisa que isso não conta como revisão. Rodada D2: revisor em contexto fresco (subagente sem a conversa; mesmo vendor da sessão, diversidade nenhuma), pedida por isso.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| N1 (D1) | `trilha.sh _ROADMAP` não funciona | HIGH | APLICADA | `trilha.sh:43` recusa nome que começa por `_`; Decision 7 usa `ROADMAPSONDA` |
| R1 (D2) | o mesmo, com a causa exata | alta | APLICADA | idem; AT-007 tem o par conserto pequeno × documento |
| R2 (D2) | ledger nomeado por data e documentos em `.claude/sdd/` no privado | alta | APLICADA (ordem pelo `data:`) · REBATIDA_ESCOPO (raiz `.claude/sdd/`) | Decision 4; `ledger.md:1` `{versão-ou-data}`; a raiz antiga fica coberta pelo corte |
| R3 (D2) | próxima ação com feature nova depois de outra publicada; frente só com a branch aberta | alta | APLICADA | Decision 5: feature corrente e ação "fechar a branch" |
| R4 (D2) | como detectar a fila alterada fora da padrão | média | APLICADA | Decision 7, pelo `merge-base` |
| R5 (D2) | a prova de "sem rede" passava com um `fetch` calado | média | APLICADA | `GIT_TRACE` no AT-009 e 4ª sabotagem |
| R6 (D2) | feature-fantasma de `CUSTO_*`, `PLANO_*`, `briefs/` | média | APLICADA | lista fechada de prefixos (Decision 5) e teste de intruso |
| R7 (D2) | último movimento e "antes da dependência" sem algoritmo | média | APLICADA | Decision 7, parágrafo próprio |
| R8 (D2) | `index` de worktree reescrito pelo `git diff` | baixa | APLICADA | a foto exclui todo arquivo `index` |
| Custo (D2) | uma chamada por branch | — | APLICADA | `for-each-ref --no-merged` e trilha só depois do filtro |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-11-29 | build | Revisão do código em contexto fresco: C1 a C10 consertados, um teste cada (BUILD_REPORT, Advisor Ledger). Regras novas: `--raiz` inexistente sai 64; feature listada sem nada no disco vira a corrente (Brainstorm); branch aberta se a local **ou** a `origin/` está fora da padrão; corte por data pela data do commit no fuso dele (`%cs`); corte por tag só de `refs/tags/` e ancestral da padrão; dependência circular é erro de referência; frente sem feature reprova; BOM aceito e chave só no formato `- chave: valor` minúsculo; fechar branch remota por `git push origin --delete`, local por `git branch -D`; `estado` sem ▶ quando o `proximo` bloqueia. Contrato sem crases em `sdd/ROADMAP.md` (`test_f12_textos`) |
| 1.2 | 2026-11-29 | build | Sem `CHANGELOG.md` no pacote (a versão vem da tag): item 11 sai. Opção `--fila <arquivo>` (ensaio) para provar no Open e no privado sem gravar na padrão; teste `Ensaio`. Sabotagens com os trechos do código escrito |
| 1.1 | 2026-11-29 | design-agent | Revisões D1 e D2 aplicadas (Advisor Ledger); saída do `estado` em blocos por frente (o mesmo conteúdo da amostra, sem colunas fixas, para nomes longos) |
| 1.0 | 2026-11-29 | design-agent | Versão inicial (S1) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F33_ROADMAP.md`
