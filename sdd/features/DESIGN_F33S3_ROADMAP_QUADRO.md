# DESIGN: F33 S3 — o quadro e a ligação com fora

> Como construir o que o `DEFINE_F33S3_ROADMAP_QUADRO.md` contratou: `quadro` e `--json` no leitor, a chave
> `apetite`, o conserto da fatia aberta sem documento, o publicador `roadmap-publicar.sh` e as três chamadas dele.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S3_ROADMAP_QUADRO |
| **Date** | 2026-11-29 |
| **Author** | design-agent (modo autônomo, pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_F33S3_ROADMAP_QUADRO.md` (AT-001 a AT-010) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
                     bash sdd/bin/roadmap.sh estado|quadro [--json] · proximo · lint      (só leitura, sem rede)
                                            │
   ler_fila()  ── + chave "apetite" (molde fechado) ── chave desconhecida ⇒ "pode ser de versão mais nova do pacote"
   derivar(f)  ── + fatia aberta (Decision 5): branch com commits fora da padrão e nascida depois do último ledger
                    ⇒ fase = documento mais avançado mudado na branch desde a base; nenhum ⇒ sem fase (Brainstorm)
   proxima_frente()  (P7, sem mudança)
   coluna(f, p)  ── depois · proximo · em_andamento · publicado · descartada     (K1, K8; uma função só)
   documento(cmd) ── dict "formato": 1  (um só para estado e quadro; sem caminho, sem comando)
            │                        │                               │
   estado (texto, + apetite)   quadro (texto: 4 seções)   --json: stdout = json.dumps(documento) ; prints → stderr
                                                                     │
                       bash sdd/bin/roadmap-publicar.sh  (novo; pode ir à rede pelo comando do projeto)
                          1. lê roadmap.publicar_cmd do sdd/config.yaml   vazio/ausente ⇒ 11
                          2. roadmap.sh quadro --json                      11 ⇒ 11 · outro ≠ 0 ⇒ aviso, 20
                          3. bash -c "<cmd>" na raiz, stdin = JSON, saída do comando descartada, teto 60 s
                          4. 0 ⇒ "publicado: …" (0) · ≠ 0 / teto / não acha ⇒ 1 linha de aviso, sem o comando (20)
                                                                     ▲
              sdd-new-session (item 5) · sdd-release (item 18) · sdd-handoff (3b): frase condicional ao script
```

---

## Components

| Component | Purpose | Location |
|-----------|---------|----------|
| Leitor | `quadro`, `--json`, `apetite`, fatia aberta | `sdd/bin/roadmap.sh` |
| Gravador | `--apetite` no `incluir` e no `editar` | `sdd/bin/roadmap-gravar.sh` |
| Publicador | Slot `roadmap.publicar_cmd`, nunca para quem chama | `sdd/bin/roadmap-publicar.sh` |
| Ligações | Uma frase condicional em 3 skills; `sdd-roadmap` grava a feature nova na abertura | skills |
| Contrato e docs | Comandos, chaves, JSON, slot | `sdd/WORKFLOW_CONTRACTS.yaml`, `docs/fronts-queue.md` (EN, pt-BR) |

---

## Key Decisions

### Decision 1: Quadro em seções verticais, por uma função de coluna
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** K1, K8, AT-001; C1 e C2 do DEFINE.
**Choice:** `coluna(f, p)`, com `p` a frente do `proxima_frente()` (`None` com referência quebrada): `descartada` se a
`decisao` começa por `descartada`; `publicado` se `encerrada`; `em_andamento` se `aberta`; `proximo` se `f is p`
(e ela está `sem começar`); senão `depois`. O texto: o cabeçalho do `estado` (`Quadro · fila lida da …`), uma linha
vazia e, na ordem `DEPOIS (n)`, `PRÓXIMO (n)`, `EM ANDAMENTO (n)`, `PUBLICADO (n)`, as frentes da coluna na ordem
da fila, uma por linha, `▶ ` ou dois espaços, `<ID> <nome>`, e ` · ` com as mesmas partes do `estado` (fase, onde,
espera, apetite, último movimento); coluna vazia ⇒ `  —`. Descartadas ⇒ `Descartadas: F9 (2026-11-20), …` depois de
PUBLICADO. Depois, a nota do K6 (se houver), o resumo do `estado` e `RESULTADO: OK`. Sem frentes ⇒ `10`, como o
`estado`; fila malformada ⇒ `2`; sem fila ⇒ `11` (o código comum já faz).
**Rationale:** o mesmo `DER` e a mesma `proxima_frente()` (P7): quadro e estado não podem discordar.
**Alternatives Rejected:** 1. colunas lado a lado — quebra em 80 colunas e no leitor de tela · 2. descartada em
Publicado — descartar não é entregar (K5).
**Consequences:** a frente do `proximo` aberta (K6) aparece com ▶ em EM ANDAMENTO e PRÓXIMO fica vazio.

### Decision 2: Um documento JSON para estado e quadro
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** K2, AT-002, AT-003; o JSON pode sair do computador pelo publicador.
**Choice:** `--json` só com `estado` e `quadro` (outro comando ⇒ 64). No parse, `SAIDA = sys.stdout; sys.stdout =
sys.stderr`: tudo que o script já imprime (erros, avisos, `RESULTADO:`) vai ao stderr; no fim, `SAIDA.write(
json.dumps(doc, ensure_ascii=False, indent=2) + "\n")` e exit 0. Sem fila (11), fila malformada (2), sem frentes
(10) ⇒ stdout vazio, mesmo exit. Documento (chaves fixas, sempre presentes, `null` quando não há valor):

```text
formato: 1 · comando: "estado"|"quadro"
fila: {ref: "origin/main", commit: <sha 40>, data: "AAAA-MM-DD", ensaio: bool}
corte: {valor, commit|null} | null
proximo: {id, acao, nota|null} | null
referencias_quebradas: int     (> 0 ⇒ o proximo é null porque a fila aponta para o que não existe; revisão D2, item 7)
resumo: {abertas, sem_comecar, encerradas}
frentes: [{id, nome, posicao, estado: "aberta"|"sem_comecar"|"encerrada", coluna: "depois"|"proximo"|
           "em_andamento"|"publicado"|"descartada", fase: "escopo"|…|"release"|null, features: [..],
           depois_de: [..], espera: [{id, descartada}], branch|null, onde: {tipo: "worktree"|"branch", remota: bool}|null,
           ultimo_movimento: "AAAA-MM-DD"|null, fatias: [{slice, rotulo, estado}], proxima|null, por_que|null,
           decisao: {tipo, data, motivo}|null, apetite: {horas: int|null, ate: "AAAA-MM-DD"|null}|null}]
```

O `onde` não leva caminho nem o nome da pasta (a branch já está em `branch`); `proximo.acao` é a ação em palavras,
sem o comando (o de fechar worktree tem caminho absoluto). Datas: `%cs`/`committerdate:short` (fuso do commit, como o
`DD/MM` de hoje). O `ensaio` é só `true`, sem o caminho do `--fila`. O documento de `estado` e o de `quadro` são o
mesmo dict com `comando` trocado.
**Rationale:** um contrato só para a plataforma; nada do computador (pasta, máquina, pessoa) entra porque nenhum
campo vem dessas fontes; o teste de formato fixa o conjunto de chaves (só cresce).
**Alternatives Rejected:** 1. esquema próprio para o quadro — dois contratos para o mesmo cálculo · 2. JSON também
nos erros — o consumidor teria de distinguir dois formatos; o exit já diz.
**Consequences:** `print` direto ao stdout real fica proibido no caminho do `--json` (teste: stdout é JSON válido).

### Decision 3: Apetite no formato 1, molde fechado
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** K7, decisão do Roberto; AT-007, AT-008.
**Choice:** `CHAVES` ganha `apetite`; `APETITE = re.compile(r"^(?:([1-9][0-9]{0,3}) h)?(?:(?:^| )at[ée]
([0-9]{4}-[0-9]{2}-[0-9]{2}))?$")` sobre o valor normalizado em NFC (dígitos só ASCII, sem zero à esquerda; "até" com o
acento separado também casa; revisão D2, item 10), com ao menos um grupo e data do calendário; fora disso, erro na linha com o conserto
`escreva "apetite: 20 h", "apetite: até 2026-12-15" ou os dois ("20 h até 2026-12-15").` `Frente.apetite = (horas,
data)`. No `estado` e no `quadro`, a parte `apetite 20 h até 15/12` (só o que existe) depois de `espera`. Mensagem de
chave desconhecida ganha: `se a chave veio de uma versão mais nova do SDD Open, atualize o pacote nesta pasta
(bin/sdd-open.sh upgrade).`; a de formato desconhecido, a mesma frase. Gravador: `--apetite` em `incluir` e
`editar`, `ORDEM` com `apetite` antes de `decisao`; o `editar` usa o `por_chave` (troca no lugar ou acrescenta depois
da última chave); `""` apaga; a validação é a do leitor (`lint --so-fila`).
**Rationale:** só acréscimo; fila sem `apetite` é lida igual pelo pacote velho.
**Alternatives Rejected:** 1. formato 2 — dois formatos para sempre (Roberto escolheu o 1) · 2. texto livre —
recusado pelo adendo 2.
**Consequences:** o pacote anterior à `v2.33.0` reprova a fila que usar `apetite` (A-003 do DEFINE); a frase nova
só aparece para quem já tem o pacote novo — por isso o doc diz, na seção do apetite, que todas as worktrees precisam
da `v2.33.0`.

### Decision 4: Publicador próprio, que nunca para quem chama
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** K3, AT-004, AT-005, G16; o `roadmap.sh` promete não ir à rede e o `slot.sh` tem contrato de smoke.
**Choice:** `sdd/bin/roadmap-publicar.sh [--raiz <pasta>]`, wrapper bash 3.2 com `lib/python.sh`, o bloco
`_sdd_c.reconfigure` (LM-015), `SDD_ROADMAP_BIN`/`SDD_ROADMAP_BASH` (LM-029). Passos:
1. raiz = `git rev-parse --show-toplevel` (fora de git ⇒ 64); lê `roadmap.publicar_cmd` do `sdd/config.yaml` com o
   mesmo leitor de seção e aspas do `slot.sh` (copiado; aspas sem fechar ⇒ aviso e 20). Vazio, ausente, sem
   config ⇒ `RESULTADO: PULADO`, 11.
2. `bash roadmap.sh quadro --json --raiz <raiz>` (bytes; stderr em `DEVNULL`, para não sair um 2º `RESULTADO:`).
   `11` ou `10` (sem fila, ou fila sem frentes) ⇒ 11 sem frase (revisão D1, N2). Outro ≠ 0 ⇒ aviso `a fila não pôde
   ser lida (roadmap.sh saiu N; …)`, 20.
3. `subprocess.Popen([bash, "-c", cmd], cwd=raiz, stdin=PIPE, stdout=DEVNULL, stderr=DEVNULL,
   start_new_session=True)`; `communicate(json, timeout=TETO)`; `TETO` = 60 s, ou `SDD_ROADMAP_PUBLICAR_TETO`
   (inteiro ≥ 1; para teste). Passou ⇒ `os.killpg(pid, SIGKILL)` (sem `killpg`, `p.kill()`), aviso `passou de N s`.
4. `0` ⇒ `publicado: o quadro (N frentes) foi entregue ao roadmap.publicar_cmd.` e `RESULTADO: OK`. `127` ⇒ aviso
   `o comando não foi encontrado (saiu 127)`; outro ⇒ `o comando saiu N`. Toda falha: **uma** linha
   `⚠️  AVISO · roadmap.publicar_cmd não publicou: <motivo>; a fila e o fluxo seguem.`, depois `RESULTADO: NAO
   PUBLICADO` e `→ confira o comando em sdd/config.yaml (roadmap.publicar_cmd); nada mais foi afetado.` (exit 20).
Nunca imprime o comando nem a saída dele (G16): o stdout e o stderr do comando vão para `DEVNULL`.
**Rationale:** um script com rede separado do leitor; "falha avisa e segue" como o `versao-nova.sh`.
**Alternatives Rejected:** 1. `slot.sh` — `2` reprova, arquivos no fim, os textos fixam 4 slots · 2. `roadmap.sh
publicar` — quebra o "só leitura, sem rede".
**Consequences:** quem depura o comando roda-o à mão (`bash sdd/bin/roadmap.sh quadro --json | <comando>`), dito no
doc; no Windows, o teto mata só o `bash` (A-001).

### Decision 5: A fatia aberta tem a fase da branch
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** achado da abertura, AT-009; Decision 5 da S1 (fase da feature corrente) e D1 (os dois jeitos de fatia).
**Choice:** `fatia_aberta()`, chamada em `derivar(f)` depois do cálculo de hoje, só muda o resultado quando **todas**
estas valem (senão devolve o de hoje):
1. o cálculo de hoje deu fase `Release` (nenhuma feature sem ledger em curso; revisão D2, item 2);
2. `disco` existe e `disco[1]["aberta"]` (a branch tem commits fora da padrão);
3. algum último ledger da frente não é `shipado` (tudo `shipado` ⇒ a branch que sobrou é para fechar; S1, C3);
4. `L` = o caminho do ledger mais recente da frente (o `ler_ledgers` passa a guardá-lo em `campos["caminho"]`) existe
   em `mb = git merge-base <sha> <REF>` (a branch nasceu depois da última fatia publicada);
5. o `git diff --name-only --no-renames <mb> <sha>` das pastas do SDD não toca ledger de nenhuma feature da frente (a
   branch que mexe num ledger está publicando; revisão D1, N1);
6. com ledger em `pausa`, a branch mudou ao menos um documento de fase (senão vale a `proxima:` da fila; D2, item 5).
Então `corrente, fase` = o documento de fase mais avançado do diff, entre as features da frente (empate: a listada por
último na fila); o caminho dele (da branch) vai para `CAMINHO_FATIA[f.id]` e o `proxima_acao()` o usa no comando (o da
padrão, até arquivado, perderia; D2, item 1); nenhum ⇒ `fase = None` ⇒ `("Brainstorm", "/sdd-brainstorm")`.
**Rationale:** o "nasceu depois do último ledger" é um fato do git, igual nos dois jeitos de fatia; ler os
documentos que a branch mudou dá a fase também quando o id da feature se repete (`s1`, `s2`).
**Alternatives Rejected:** 1. só gravar a feature nova na abertura — não cobre a fatia de mesmo id · 2. contar
documento de feature fora da fila — contraria D1 ("a fila declara a pertinência").
**Consequences:** worktree recém-criada sem nenhum commit (a `sdd-new-session` não commita) ainda dá a ação de antes
até o 1º commit, também no 1º quadro publicado por ela: o git não distingue essa worktree da que já foi integrada sem
squash (revisão D2, item 4: REBATIDA_ESCOPO, dito no doc). Custo: até 3 chamadas ao git por frente nesse caso.

### Decision 6: Três chamadas condicionais, fora do starter
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** K4, AT-006, P11, LM-035, LM-038.
**Choice:** uma frase em cada skill, no mesmo parágrafo ou item que já cita o `sdd/bin/roadmap.sh` (o
`AT008_SemFilaNadaMuda` da S2 exige isso), dentro do trecho que as trocas da S2 já tiram do starter; nas três, `20 ou
outro exit ⇒ a linha de aviso, sem parar` (revisão D2, item 9):
- `sdd-new-session` item 5 (Fila de frentes), no fim: "Depois, se a frente tem `sdd/bin/roadmap-publicar.sh`, rode-o:
  0 ou 11 ⇒ nada; 20 ⇒ a linha de aviso dele, sem parar." A troca `sdd-new-session.md` atualiza o bloco "antes".
- `sdd-release` item 18: "… e, com `sdd/bin/roadmap-publicar.sh`, a linha dele (0 publicado, 20 aviso; 11 ⇒ nada;
  nunca para)". Sem troca (o starter leva só o `MODO_INICIANTE.md`).
- `sdd-handoff`, parágrafo "Fila de frentes": "Depois, `bash sdd/bin/roadmap-publicar.sh` (11 ⇒ nada; 20 ⇒ a linha
  de aviso; nunca para). Chamada pela `sdd-release`, pule os dois." A troca `sdd-handoff.md` atualiza o bloco.
- `sdd-roadmap`, Abrir frente: frente existente com a feature da branch fora da linha `features` ⇒ `editar … --branch`
  e `feature <ID> <FEATURE>`, os dois com o mesmo OK (a pergunta diz "2 commits").
Versões: `sdd-new-session` 1.10.0, `sdd-release` 2.21.0 (e o `MODO_INICIANTE.md`), `sdd-handoff` 2.5.0,
`sdd-roadmap` 1.1.0; os testes que fixam versão (`test_f14_textos`, `test_f16_textos`, `test_contrato_build_release`,
`test_f14_drive_textos`, `test_f15_slots_textos`, `test_f33s2_roadmap_ligacao` e os que a busca achar) sobem juntos.
**Rationale:** o molde da S2; uma frase cabe no teto (449, 463, 197, 174 linhas).
**Alternatives Rejected:** 1. o publicador chamado de dentro do `roadmap-gravar.sh` — K4 fixou os pontos.
**Consequences:** a `sdd-release` vai a 464 linhas no máximo (condensar na linha existente).

### Decision 7: Contrato, config e docs
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** SHOULD do DEFINE; test_f12_textos (caminho entre crases existe).
**Choice:** `sdd/WORKFLOW_CONTRACTS.yaml › roadmap`: comando `quadro`, chave `apetite`, `json: "formato 1, …"`,
bloco `publicador` (script, slot, exits `0 · 11 · 20 · 64`, garantias). `sdd/config.example.yaml`: seção `roadmap:`
com `publicar_cmd: ""` e o comentário (JSON no stdin, teto, token por variável de ambiente, nunca no arquivo).
`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: `quadro`, `--json` (esquema), apetite, "Publicar o quadro".
`docs/cli-conventions.md`: `NAO PUBLICADO` e a linha do `roadmap-publicar.sh`. `ROADMAP_TEMPLATE.md`: um exemplo
comentado de `apetite`. `MANIFEST.txt`: o script novo (LM-037).
**Rationale:** um lugar para cada leitor (máquina, aluno, mantenedor).
**Alternatives Rejected:** 1. o slot no `docs/adaptation-guide.md` — lá são os slots do `slot.sh`.
**Consequences:** nenhuma.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f33s3_roadmap_quadro.py` | Create | AT-001 a AT-009, antes do código | build | — |
| 2 | `sdd/bin/roadmap.sh` | Modify | quadro, `--json`, apetite, fatia aberta (Decisions 1, 2, 3, 5) | build | 1 |
| 3 | `sdd/bin/roadmap-gravar.sh` | Modify | `--apetite` (Decision 3) | build | 2 |
| 4 | `sdd/bin/roadmap-publicar.sh` | Create | publicador (Decision 4) | build | 2 |
| 5 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | chamada do publicador; versão 1.10.0 | build | 4 |
| 6 | `.agents/skills/sdd-release/SKILL.md` | Modify | chamada do publicador; versão 2.21.0 | build | 4 |
| 7 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | linha de identificação 2.21.0 (LM-053) | build | 6 |
| 8 | `.agents/skills/sdd-handoff/SKILL.md` | Modify | chamada do publicador; versão 2.5.0 | build | 4 |
| 9 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | feature nova na abertura; quadro e apetite nos modos; versão 1.1.0 | build | 3 |
| 10 | `scripts/starter/trocas/sdd-new-session.md` | Modify | bloco "antes" com a frase nova | build | 5 |
| 11 | `scripts/starter/trocas/sdd-handoff.md` | Modify | bloco "antes" com a frase nova | build | 8 |
| 12 | `sdd/config.example.yaml` | Modify | seção `roadmap:` | build | 4 |
| 13 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | contrato | build | 2, 4 |
| 14 | `docs/fronts-queue.md` | Modify | quadro, JSON, apetite, publicar | build | 2, 4 |
| 15 | `docs/pt-BR/fronts-queue.md` | Modify | idem | build | 2, 4 |
| 16 | `docs/cli-conventions.md` | Modify | `NAO PUBLICADO`, exits do publicador | build | 4 |
| 17 | `sdd/templates/ROADMAP_TEMPLATE.md` | Modify | exemplo de apetite | build | 2 |
| 18 | `MANIFEST.txt` | Modify | o script novo | build | 4 |
| 19 | `tests/test_f14_textos.py` | Modify | versões fixadas | build | 5, 6, 8 |
| 20 | `tests/test_f16_textos.py` | Modify | versão fixada | build | 5 |
| 21 | `tests/test_contrato_build_release.py` | Modify | versão fixada | build | 6 |
| 22 | `tests/test_f14_drive_textos.py` | Modify | versão fixada | build | 6 |
| 23 | `tests/test_f15_slots_textos.py` | Modify | versão fixada | build | 6 |
| 24 | `tests/test_f19_textos.py` | Modify | versão fixada (revisão D2, item 12) | build | 6 |
| 25 | `tests/test_f18_f20_textos.py` | Modify | versão fixada | build | 6 |
| 26 | `tests/test_f27_textos.py` | Modify | versão fixada | build | 6 |
| 27 | `tests/test_matriz_new_session.py` | Modify | versão fixada | build | 5 |
| 28 | `docs/pt-BR/guia-do-aluno.md` | Modify | ficha da `sdd-roadmap`: quadro e apetite no "Como pedir" | build | 9 |

O item 18 (`MANIFEST.txt`) leva o script novo **e** o módulo de testes (revisão D2, item 11).

**Total Files:** 28

---

## Landmines aplicáveis

Varredura rodada em 2026-11-29 (`playbook-lint.sh --grep` com roadmap, json, slot, timeout, starter, SKILL.md,
subprocess, cp1252, MANIFEST, WORKFLOW_CONTRACTS, version, stdin, stderr, killpg, bash -c, config.example).

| LM | Superfície | Veredito | Como / onde |
|----|------------|----------|-------------|
| LM-001, LM-002 | testes novos | ✔ tratado | fixtures dos dois lados; `AT-nnn.antes.log` vermelhos contra `origin/main`; sabotagens abaixo |
| LM-010 | revisão paga, teto | ✔ tratado | saldo de `/credits` antes e depois; auditor `claude` (o qwen estourou 2 vezes na S2) |
| LM-012 | JSON com sha de 40 | ✔ tratado | o sha vai só na saída, nunca em arquivo do pacote; os testes montam o valor na hora |
| LM-014 | subprocess no teste | ✔ tratado | `apoio.Sandbox.roda` com `encoding="utf-8"`; o publicador lê o JSON em bytes |
| LM-022 | versão | N.A. | nenhum arquivo gerado com tag |
| LM-024 | fonte do slot | N.A. | o slot é novo; nada o compara com outra fonte |
| LM-029 | bash do WSL | ✔ tratado | o publicador chama `roadmap.sh` e o comando pelo `SDD_ROADMAP_BASH` |
| LM-035 | starter | ✔ tratado | as frases novas ficam nos trechos que as trocas tiram; `test_gerar_starter` antes do gate; diff do starter gerado `origin/main` × `HEAD` |
| LM-037 | MANIFEST | ✔ tratado | item 18; publish-gate sobre o pacote antes do gate |
| LM-038 | teto de linhas | ✔ tratado | `wc -l` antes e depois; a `sdd-release` só ganha texto numa linha existente |
| LM-053 | linha de identificação | ✔ tratado | `MODO_INICIANTE.md` sobe junto (item 7) |
| LM-054 | forma de chave | ✔ tratado | o doc fala do token em palavras; nenhum exemplo `sk-…` |

---

## Contrato de aceite

N.A. (1 camada): scripts, skills e textos do método; o repositório não tem `layers:`.

---

## Code Patterns

### Pattern 1: JSON no stdout, o resto no stderr

```python
SAIDA = None
if "--json" in resto:
    if CMD not in ("estado", "quadro"):
        uso("--json só vale com estado e quadro", "rode estado --json ou quadro --json.")
    SAIDA, sys.stdout = sys.stdout, sys.stderr      # erros, avisos e RESULTADO: vão ao stderr
...
if SAIDA:
    SAIDA.write(json.dumps(documento(CMD), ensure_ascii=False, indent=2) + "\n")
    SAIDA.flush()
    fim(0, "OK")                                      # RESULTADO: OK no stderr
```

### Pattern 2: comando do projeto com teto, sem repetir nada dele

```python
p = subprocess.Popen([BASH, "-c", cmd], cwd=raiz, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
try:
    p.communicate(dados, timeout=TETO)
    rc = p.returncode
except subprocess.TimeoutExpired:
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except (AttributeError, OSError):
        p.kill()
    p.wait()
    aviso("passou de %d s" % TETO)
```

candidato a pattern: scripts do método (`sdd/bin`).

---

## Data Flow

```text
sdd/ROADMAP.md (origin/main) ─► ler_fila ─► derivar (+ fatia aberta) ─► coluna / documento
      │                                                     │
   estado · quadro (texto)                 estado/quadro --json ─► roadmap-publicar.sh ─► stdin do comando do projeto
```

---

## Integration Points

| System | Direction | Contract |
|--------|-----------|----------|
| Comando do projeto (`roadmap.publicar_cmd`) | saída | JSON `formato: 1` no stdin; exit 0 = publicado |
| `sdd-new-session`, `sdd-release`, `sdd-handoff` | chamada | `0` · `11` nada · `20` uma linha de aviso; nunca param |
| `roadmap-gravar.sh` | validação | `lint --so-fila` (o leitor julga o `apetite`) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| CLI com fixture | AT-001, AT-002, AT-003, AT-007, AT-009 | repositório temporário (molde de `test_f33_roadmap.Base`) | colunas, JSON, apetite, fatia aberta |
| CLI com bare | AT-008 | molde de `test_f33s2_roadmap_ligacao.Base` | `--apetite` no remoto |
| CLI do publicador | AT-004, AT-005 | config temporário; comando que grava o stdin num arquivo, sai 3, dorme (teto 2 s pela variável) | entrega, 11, 20, sem eco |
| Texto | AT-006 | leitura das 4 skills e do starter gerado | frases condicionais; starter sem `roadmap-publicar` |
| Regressão | AT-010 | Verify Gate | suíte inteira |

Testes de JSON: `json.loads(stdout)` (prova "só JSON"), conjunto de chaves igual ao fixado (por frente e no topo),
`estado` = `quadro` fora o `comando`, e a busca de `self.tmp`, `os.path.expanduser("~")`, `socket.gethostname()` e
`user.name`/`user.email` do repositório de teste (configurados com valores próprios) no texto do JSON. Repositório
de teste numa pasta com nome de pessoa montado em tempo de execução.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-003 | `sdd/bin/roadmap.sh` | `"ensaio": bool(ENSAIO)}` | `"ensaio": ENSAIO or False}` | o caminho do `--fila` aparece no JSON |
| AT-005 | `sdd/bin/roadmap-publicar.sh` | `stderr=subprocess.DEVNULL, start_new_session=True)` | `stderr=None, start_new_session=True)` | a saída do comando (com a isca de teste) aparece |
| AT-009 | `sdd/bin/roadmap.sh` | `if not mb or git("cat-file", "-e", mb + ":" + ledgers[-1]["caminho"])[0] != 0:` | `if True:` | a fatia aberta volta a dar `/sdd-new-session` |
| AT-001 | `sdd/bin/roadmap.sh` | `return "descartada"` | `return "publicado"` | descartada em PUBLICADO |

---

## Error Handling

| Error | Handling | Exit |
|-------|----------|------|
| `--json` com `proximo` ou `lint` | uso | 64 |
| `apetite` fora do molde | erro de fila com linha e conserto | 2 |
| slot vazio / sem config / sem fila | `RESULTADO: PULADO` | 11 |
| fila malformada no publicador | 1 aviso | 20 |
| comando ≠ 0, 127, teto, aspas sem fechar | 1 aviso, sem o comando | 20 |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `roadmap.publicar_cmd` | string | `""` | comando do projeto que recebe o JSON do quadro no stdin |
| `SDD_ROADMAP_PUBLICAR_TETO` | env, inteiro | 60 | teto em segundos (para teste) |

---

## Segurança

1. **Segredo:** o token da plataforma, se houver, vem de variável de ambiente lida pelo comando do projeto, nunca
   escrito no `sdd/config.yaml` (versionado); o publicador nunca imprime o comando nem a saída dele (S1/G16, AT-005).
2. **Quem vê e quem muda:** N.A. — sem tabela; o slot é do `sdd/config.yaml`, mudado por commit.
3. **Credencial de integração:** N.A. no Open — a plataforma é frente do privado; o Open não traz endereço.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **Aplicado no Define:** S1 — "segredo fora da saída": `stdout`/`stderr` do comando em `DEVNULL`; a linha de aviso
   leva só o motivo (exit, teto, não encontrado), testado com um comando que imprime um texto-isca.

---

## Desempenho

N.A. — sem banco. O `quadro` custa o mesmo que o `estado` (0,58 s no Open), mais 2 chamadas ao git por frente com
fatia aberta.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logs | evidência em `sdd/reports/evidence/F33S3_ROADMAP_QUADRO/` (antes e depois por AT, telas do Open) |

---

## Advisor Ledger

| # | Nota | Veredito | Evidência |
|---|------|----------|-----------|
| D1-N1 | auditor `claude` (HIGH): o `cat-file -e` dá falso positivo se a branch regrava um ledger que já existe na base | APLICADA | guarda 5 da Decision 5; `AT009_FatiaAberta.test_branch_que_mexe_num_ledger_da_frente_nao_e_fatia_nova` |
| D1-N2 | auditor `claude` (MED): fila sem frentes (exit 10) virava aviso no publicador | APLICADA | Decision 4, passo 2; `AT005_NuncaPara.test_fila_sem_frentes_sai_11_sem_aviso` |
| D2-1 | fresco (alta): o comando apontava o documento da padrão (até o arquivado) em vez do da branch | APLICADA | `CAMINHO_FATIA`; `AT009_FatiaAberta.test_documento_arquivado_da_padrao_nao_vira_o_comando` |
| D2-2 | fresco (média): com feature sem ledger em curso, um documento mexido de outra feature mudava a fase | APLICADA | guarda 1; `test_feature_sem_ledger_em_curso_segue_o_calculo_de_antes` |
| D2-3 | fresco (média): a guarda do ledger no diff não estava no DESIGN | APLICADA | guarda 5 (o mesmo do D1-N1) |
| D2-4 | fresco (média): a `sdd-new-session` não commita; a worktree recém-aberta mostra a ação de antes | REBATIDA_ESCOPO | o git não distingue da worktree integrada sem squash; Consequences e doc (EN, pt-BR) dizem; com feature nova na fila (Decision 6), já dá Brainstorm |
| D2-5 | fresco (baixa): ledger em pausa e nada escrito perdia a `proxima:` da fila | APLICADA | guarda 6; `test_pausa_sem_documento_mantem_a_proxima_da_fila` |
| D2-6 | fresco (baixa): texto descrevia `campos["caminho"]` como existente; desempate ambíguo | APLICADA | Decision 5 reescrita |
| D2-7 | fresco (baixa): `proximo: null` ambíguo com referência quebrada | APLICADA | `referencias_quebradas`; `AT002_Json.test_referencia_quebrada_aparece_no_documento` |
| D2-8 | fresco (média): fila sem frentes no publicador | APLICADA | o mesmo do D1-N2 |
| D2-9 | fresco (baixa): 2º `RESULTADO:` do leitor e exit 64 nas skills | APLICADA | stderr do leitor em `DEVNULL`; "20 ou outro" nas 3 skills |
| D2-10 | fresco (baixa): regex aceitava dígito não ASCII e zero à esquerda; NFD recusado | APLICADA | Decision 3; casos `２０ h` e `0020 h` em `AT007_Apetite.test_fora_do_molde_reprova_com_linha_e_conserto` |
| D2-11 | fresco (alta): `MANIFEST.txt` lista os testes | APLICADA | item 18 com o módulo de testes |
| D2-12 | fresco (média): 4 testes fixam versão fora do manifest | APLICADA | itens 24 a 27 |
| D2-13 | fresco (baixa): frase do publicador tem de morar no parágrafo do `roadmap.sh`; guia do aluno | APLICADA | Decision 6; item 28 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-11-29 | build | Revisões D1 (2 achados do auditor) e D2 (13, contexto fresco): Decision 5 com 6 guardas e o caminho da branch, `referencias_quebradas`, regex do apetite, publicador com 10 ⇒ 11, manifest 24 → 28 |
| 1.0 | 2026-11-29 | design-agent | Versão inicial |

---

## Next Step

`/sdd-build sdd/features/DESIGN_F33S3_ROADMAP_QUADRO.md`
