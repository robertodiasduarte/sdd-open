# DESIGN: F33 S2 — a fila de frentes ligada ao fluxo

> Como construir o que o `DEFINE_F33S2_ROADMAP_LIGACAO.md` contratou: o gravador da fila, K5 e K6 no leitor, a skill
> `sdd-roadmap` e as ligações condicionais nas 4 skills.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S2_ROADMAP_LIGACAO |
| **Date** | 2026-11-29 |
| **Author** | design-agent (modo autônomo, pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_F33S2_ROADMAP_LIGACAO.md` (AT-001 a AT-010) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 skill sdd-roadmap ──(conversa, 1 OK)──┐        sdd-new-session (Passo 3) ──► modo "Abrir frente" da sdd-roadmap
                                       ▼
   bash sdd/bin/roadmap-gravar.sh <verbo> … [--push]
      │ 1. padrão (slot project.default_branch) · origin obrigatório (senão 64)
      │ 2. GIT_TERMINAL_PROMPT=0 git fetch origin +refs/heads/<p>:refs/remotes/origin/<p>   (falha ⇒ 20)
      │ 3. base = origin/<p> ; texto = git show base:sdd/ROADMAP.md  (ausente: só "criar" segue; outros ⇒ 11)
      │ 4. novo = aplicar(verbo, texto)          (2 recusa · 10 nada muda · 64 uso)
      │ 5. bash roadmap.sh lint --so-fila --fila <tmp>   (≠0 ⇒ 2, com as linhas do leitor)
      │ 6. blob = hash-object -w ; GIT_INDEX_FILE=<tmp> read-tree base ; update-index --cacheinfo ;
      │    write-tree ; commit-tree -p base -m "roadmap: <verbo> <ID>"          (nenhuma pasta de trabalho)
      │ 7. sem --push ⇒ diff + "não enviado" (0) ; com --push ⇒ git push origin <commit>:refs/heads/<p>
      │ 8. recusado ⇒ volta ao 2 uma vez (reaplica o verbo sobre a fila nova) ; 2ª recusa ⇒ 20 ; nunca --force
      ▼
   origin/<p>:sdd/ROADMAP.md  ◄── lido por bash sdd/bin/roadmap.sh estado|proximo|lint (S1, + K5, K6, --so-fila)
                                        ▲            ▲               ▲
                 sdd-release (0 pré-voo: lint; 18: proximo)   sdd-handoff (fecho: proximo)   checar.sh (seção 4b: lint)
```

---

## Components

| Component | Purpose | Location |
|-----------|---------|----------|
| Gravador | Verbos, plumbing, push com uma nova tentativa | `sdd/bin/roadmap-gravar.sh` |
| Leitor (mudanças) | K5, K6/K12, `lint --so-fila` | `sdd/bin/roadmap.sh` |
| Skill | Conversa: onde estou, incluir, reordenar, encerrar, descartar, adoção, revisão semanal, ideia nova, abrir frente | `.agents/skills/sdd-roadmap/` |
| Ligações | Uma frase condicional em cada skill; bloco 4b no `checar.sh` | 4 skills ligadas |
| Trocas do starter | Tiram as frases e o bloco do starter | `scripts/starter/trocas/` |

---

## Key Decisions

### Decision 1: Gravador próprio, no molde do roadmap.sh
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** S2-D1 (b); o `roadmap.sh` promete só leitura (contrato e AT-009 da S1).
**Choice:** `sdd/bin/roadmap-gravar.sh`: wrapper bash 3.2 com `lib/python.sh`, o mesmo bloco `_sdd_c.reconfigure`
(LM-015/LM-051), `exec python3 -B - "$@" <<'PY'`; exporta `SDD_ROADMAP_BIN` e `SDD_ROADMAP_BASH` (LM-029) para chamar
o `roadmap.sh` como validador. Saída `RESULTADO: <PALAVRA>` e exits `0 · 2 · 10 · 11 · 20 · 64`.
**Rationale:** um arquivo no `MANIFEST.txt`; mesmo caminho de chamada das skills.
**Alternatives Rejected:** 1. verbos no `roadmap.sh` — quebra o "só leitura" e mistura rede (V1).
**Consequences:** dois scripts; o leitor estrito continua num lugar só (o gravador o chama).

### Decision 2: Plumbing do git em vez de checkout temporário
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** E1 pede um checkout temporário de `origin/<padrão>`; B2 pede que nenhuma pasta mude.
**Choice:** `git hash-object -w --stdin` do texto novo; índice temporário (`GIT_INDEX_FILE` num `mkdtemp`):
`read-tree <base>`, `update-index --add --cacheinfo 100644,<blob>,sdd/ROADMAP.md`, `write-tree`;
`commit-tree <tree> -p <base> -m "roadmap: <verbo> <ID>"`. O índice temporário é apagado no fim (`finally`).
Identidade: `commit-tree` com `-c user.useConfigOnly=true` (sem ele o git inventa um autor com o nome da máquina; o ambiente `GIT_AUTHOR_*`/`GIT_COMMITTER_*` vale) e rc ≠ 0 ⇒ 64 com o comando que configura. Toda leitura e escrita do texto da fila em **bytes** (`git show` e `hash-object` sem `encoding=`): o modo texto troca `\r\n` por `\n` na leitura e escreve `\r\n` no Windows (revisão D2, itens 1 e 2).
**Rationale:** nada é escrito em pasta de trabalho, índice de worktree, `HEAD` nem branch local; só objetos novos e,
depois do push, o `refs/remotes/origin/<p>`.
**Alternatives Rejected:** 1. `git worktree add --detach` — registra uma worktree que o `lint` e a `checar` veriam
se o processo morrer no meio. 2. clone raso numa pasta temporária — rede e credencial em dobro.
**Consequences:** o hook `pre-commit` do projeto não roda no commit da fila; a validação é o leitor estrito.

### Decision 3: Push só com --push, uma nova tentativa, nunca força
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** S2-D2 (a), G3, AT-003.
**Choice:** sem `--push`: imprime o diff (`difflib.unified_diff`, cabeçalhos `a/sdd/ROADMAP.md` e
`b/sdd/ROADMAP.md`), "não enviado: a skill pede o OK e roda de novo com --push" e sai `0`. Com `--push`:
`GIT_TERMINAL_PROMPT=0 git push origin <commit>:refs/heads/<p>`; rc ≠ 0 ⇒ busca de novo e refaz os passos 3 a 7
(o **verbo** é reaplicado sobre a fila nova, não o diff); 2ª falha ⇒ `20 BLOQUEADO` com a 1ª linha do erro do git.
Nenhum argumento `--force`, `-f` nem `+` no refspec do push (teste por `GIT_TRACE` e por sabotagem).
Depois do push, `git update-ref refs/remotes/origin/<p> <commit> <base>` só se o push não o atualizou.
Na 2ª tentativa: a fila nova já igual ao texto da 1ª ⇒ `0` "já tem esta mudança" (o 1º envio entrou e só a resposta se perdeu); a frente do verbo (fora `criar` e `incluir`) com o bloco diferente do da 1ª busca ⇒ `20`, sem sobrescrever a outra sessão. A mensagem do git é a linha `! [rejected]`/`! [remote rejected]` ou o último `error:`, não o `To <url>`. Sem `--no-verify`: o `pre-push` do projeto roda (um que recuse sai `20`). Remoto sem a padrão (`couldn't find remote ref`) ⇒ `64` (revisão D2, item 4 e 10).
**Rationale:** a 2ª gravação concorrente cai no rc ≠ 0 do 1º push e termina com as duas mudanças (B4).
**Alternatives Rejected:** 1. o script só commita e a skill empurra — duas fontes do comando de push.
**Consequences:** o reaplicar pode mudar o resultado (a frente já incluída pela outra sessão ⇒ `2` ou `10`).

### Decision 4: Edição da fila por blocos, com o leitor como juiz
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** AT-001, AT-004.
**Choice:** o texto vira `cabeça` (linhas antes do 1º `## `) e blocos (`## <ID> <nome>` até o próximo `## `). Cada
bloco guarda as linhas como estão; só as linhas tocadas são reescritas, na forma `- <chave>: <valor>`. Verbos:
- `criar --de <arquivo>`: só sem fila na padrão (com fila ⇒ 64); o texto é o do arquivo.
- `incluir <ID> --nome <n> --features <a,b> [--depois-de <ids>] [--branch <b>] [--proxima <t>] [--por-que <t>]
  [--antes-de <ID>]`: bloco novo na ordem das chaves `features, depois de, branch, proxima, por que`; sem
  `--antes-de`, no fim (S2-D5). ID já na fila ⇒ 2.
- `feature <ID> <FEATURE>`: acrescenta à `features:`; já está nela ⇒ 10.
- `mover <ID> (--antes-de <ID2> | --topo | --fim)`: mesma posição ⇒ 10.
- `editar <ID> [--nome <n>] [--branch <b>] [--depois-de <ids>] [--proxima <t>] [--por-que <t>]`: troca a linha
  (ou acrescenta no fim do bloco); valor vazio apaga; nada muda ⇒ 10.
- `encerrar|descartar <ID> --motivo <t> [--data AAAA-MM-DD]`: acrescenta `- decisao: <tipo> <data>, <motivo>`;
  `decisao` já presente ⇒ 2.
As linhas não tocadas ficam como estão (inclusive o fim de linha do arquivo e o BOM); só se garante uma linha vazia antes de cada bloco e nenhuma vazia no fim. O separador de bloco é o regex do leitor (`^##\s+(\S+)`). ID inexistente ⇒ 2. Valor com quebra de linha ⇒ 64.
O texto final passa pelo `roadmap.sh lint --so-fila --fila <tmp>`: qualquer erro do leitor (formato, chave,
feature em duas frentes, `depois de` inexistente, ciclo, corte que não resolve) ⇒ 2 com as linhas dele.
**Rationale:** uma regra de validade só (a do leitor, AT-006 da S1); o gravador nunca reimplementa o formato.
**Alternatives Rejected:** 1. regerar o arquivo inteiro de um modelo — apagaria comentários e notas da pessoa.
**Consequences:** comentário dentro de um bloco movido vai junto com ele; um `<!-- -->` logo antes de um bloco pertence ao de cima, e o `incluir --antes-de` entra entre ele e o bloco.

### Decision 5: lint --so-fila no leitor
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** o gravador precisa validar o texto sem a análise do disco (worktrees alheias, `fila alterada fora da
padrão`, que não dependem da mudança e travariam toda gravação).
**Choice:** `roadmap.sh lint --so-fila [--fila <arq>]`: lê a fila, resolve o corte e sai `0 OK` ou `2 REPROVOU` com
os erros e as referências quebradas; nada do disco. Só vale com `lint` (outros ⇒ 64).
**Rationale:** mesmo leitor, mesma mensagem.
**Alternatives Rejected:** 1. usar o exit do `proximo` — K5 faz o `proximo` sair 20 numa fila válida.
**Consequences:** a opção entra no USO, no contrato e no doc.

### Decision 6: K5 — dependência descartada bloqueia
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** decisão do Roberto (29/11).
**Choice:** `descartada(f)` = `f.decisao` começa por `descartada`. Dependência satisfeita = `encerrada` e não
descartada. Candidata = não encerrada, **não descartada** (a descartada com a worktree aberta continua `aberta`, mas não é trabalho a fazer; revisão D2, item 3) e todas as dependências satisfeitas. Uma frente com dependência descartada
nunca é candidata; o `estado` mostra `espera <ID> (descartada)`; o `lint` avisa `<F> depende de <D>, que foi
descartada` com `→ tire o "depois de", ou descarte <F> também`. Sem candidata e com alguma frente presa por
descartada, o `proximo` sai `20 BLOQUEADO` nomeando a linha do `depois de`; sem candidata e sem isso, `10`.
**Rationale:** descartar não é entregar.
**Alternatives Rejected:** 1. manter e documentar (recusado pelo Roberto).
**Consequences:** só frentes não encerradas contam como presas; a dependência descartada gera um aviso só (não o "começou antes de … estar encerrada").

### Decision 7: K6 — preferir retomar a aberta
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** decisão do Roberto (29/11), K12.
**Choice:** `proxima_frente()` devolve `(frente, nota)`: entre as candidatas, na ordem da fila, se a 1ª está
`sem começar` e há candidata `aberta` depois dela, devolve a 1ª aberta e a nota `há frente aberta abaixo de <ID1>:
retome-a, ou desça <ID1> na fila.`; senão, a 1ª candidata e nota nenhuma. O `proximo` imprime a nota na linha
depois do `PROXIMO:`; o `estado` marca ▶ na mesma frente e imprime a nota antes do resumo.
**Rationale:** uma função só (P7).
**Alternatives Rejected:** 1. ordem pura (recusado pelo Roberto).
**Consequences:** testes da S1 que esperavam a frente sem começar acima de uma aberta mudam (lista no BUILD_REPORT).

### Decision 8: Ligação por uma frase condicional e troca no starter
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** S2-D4 medido; P11; LM-035, LM-038.
**Choice:**
- `sdd-new-session` (Passo 3, item novo antes da versão nova): com `sdd/bin/roadmap.sh` na frente, seguir o modo
  **Abrir frente** da `sdd-roadmap`; o modo roda `roadmap.sh estado` (11 ⇒ nada, sem frase) e faz **uma** pergunta.
- `sdd-release`: item 0 (pré-voo) roda `roadmap.sh lint` se existir (11 ⇒ nada; 2 ⇒ aviso no bloco do OK; 0 ⇒
  número de avisos no relatório); item 18 termina com `roadmap.sh proximo` (0, 10 ou 20 ⇒ a linha; 11 ⇒ nada). A
  `sdd-release` vai ao starter só pelo `MODO_INICIANTE.md`: nenhuma troca.
- `sdd-handoff` (3b, depois da conferência): `roadmap.sh proximo`; 0 ⇒ a linha `PROXIMO:` no fecho; outros ⇒ nada.
- `sdd-checar-ambiente`: bloco 4b no `checar.sh`, só com `sdd/bin/roadmap.sh` na raiz do projeto: roda o `lint` com `--raiz`
  na raiz; 2 ⇒ um item "a fila de frentes (sdd/ROADMAP.md) tem erro" com o comando; 0 ⇒ para cada worktree cuja
  branch aparece em `worktree sem linha na fila: <branch> (` (procura ASCII com `grep -F`, LM-059), um item; 11 ou
  outro ⇒ nada. Uma linha no item 4 do `SKILL.md`.
- Trocas: `scripts/starter/trocas/sdd-new-session.md`, `sdd-handoff.md`, `sdd-checar-ambiente.md` (frase e bloco).
Versões: `sdd-new-session` 1.9.0, `sdd-release` 2.20.0 (e a linha de identificação no `MODO_INICIANTE.md`),
`sdd-handoff` 2.4.0, `sdd-checar-ambiente` 1.9.0; `sdd-roadmap` 1.0.0.
**Rationale:** o mesmo molde da F22 (`versao-nova.sh`) e da F28 (revisores).
**Alternatives Rejected:** 1. texto em `references/` "que o starter não copia" — premissa falsa (o gerador copia a
pasta inteira).
**Consequences:** o item novo da `sdd-new-session` diz que é o único envio da skill (o "NÃO faz" não muda) e renumera os itens 5 e 6, então a troca existente é reescrita num bloco só (revisão D2, item 6). Chamada pela `sdd-release`, a `sdd-handoff` não repete o `PROXIMO:`. Cada gravação da fila move a `main`: uma release em andamento cai no "base moveu" da `sdd-release` mais vezes (risco aceito; a fila muda pouco).

### Decision 9: Skill sdd-roadmap
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** E2, K10; P12 (toda gravação por script).
**Choice:** `SKILL.md` com o bloco comum da camada de conversa (F4), modos: **Onde estou** (`estado` e `proximo`,
traduzidos), **Abrir frente** (da `sdd-new-session`), **Incluir** (frente ou feature), **Reordenar**, **Encerrar**,
**Descartar** (antes, lista quem depende pelo `depois de` e pergunta junto), **Adoção** (lista worktrees e
branches pelo `lint`, monta o rascunho num arquivo temporário, ensaia com `--fila`, `criar`), **Revisão semanal**
(`lint` → `estado` → reordenar → `proximo`) e **Ideia nova** (a regra de entrada do K10). Toda gravação: o
gravador sem `--push` (mostra a mudança), **uma** pergunta `[D1 · não se desfaz]` de OK, e o mesmo
comando com `--push`. `references/como-falar.md` com o glossário (frente, feature, fatia, fila, padrão) e os
exemplos. Não vai ao starter (S2-D3).
**Rationale:** o roteiro num lugar só; as skills de fase só apontam.
**Alternatives Rejected:** 1. roteiro nas `references/` de cada skill ligada — triplica texto e trocas.
**Consequences:** contagens fixas sobem: 24 → 25 skills (`test_conversa`, `test_docs`), `F4` ganha a skill, ficha no
guia do aluno, README EN e pt-BR, perguntas do `test_decisoes_lint`.

### Decision 10: Fila real do Open depois da release (E7)
| **Status** | Accepted | · | **Date** | 2026-11-29 |

**Context:** D7, S2-D6.
**Choice:** depois da Release conferida: rascunho com `formato: 1`, `corte: v2.31.1` (S2-D6), frentes F33 (`features: F33_ROADMAP, F33S2_ROADMAP_LIGACAO`, sem `branch:` depois do merge), F34
(`depois de: F33`), F23 (Grupo A em espera); ensaio `roadmap.sh lint --fila`; `roadmap-gravar.sh criar --de` sem
`--push`, OK do Roberto, com `--push`; depois o ponteiro na tabela e no cronograma do `PLANO_F4_F15_CONSOLIDADO.md`
num commit de papel.
**Rationale:** a 1ª gravação real é a prova do gravador.
**Alternatives Rejected:** 1. gravar antes da release — o gravador ainda não estaria na `main`.
**Consequences:** a F33 fica aberta na fila até a S3 ou uma decisão de encerrar.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f33s2_roadmap_ligacao.py` | Create | AT-001 a AT-009 com repositórios e bare de fixture, vermelhos antes | (general) | None |
| 2 | `sdd/bin/roadmap.sh` | Modify | K5, K6/K12, `lint --so-fila` (Decisions 5 a 7) e o bloco USO | (general) | 1 |
| 3 | `tests/test_f33_roadmap.py` | Keep | Conferido no build: os 42 casos da S1 passam com K5 e K6 sem mudança (nenhum tinha frente sem começar acima de uma aberta); K9 c e d já estão nele | (general) | 2 |
| 4 | `sdd/bin/roadmap-gravar.sh` | Create | O gravador (Decisions 1 a 4) | (general) | 2 |
| 5 | `.agents/skills/sdd-roadmap/SKILL.md` | Create | A skill (Decision 9) | (general) | 4 |
| 6 | `.agents/skills/sdd-roadmap/references/como-falar.md` | Create | Glossário e exemplos | (general) | 5 |
| 7 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | Frase do Passo 3 e versão | (general) | 5 |
| 8 | `.agents/skills/sdd-release/SKILL.md` | Modify | Itens 0 e 18 e versão | (general) | 2 |
| 9 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | Linha de identificação | (general) | 8 |
| 10 | `.agents/skills/sdd-handoff/SKILL.md` | Modify | Fecho com o `proximo` e versão | (general) | 2 |
| 11 | `.agents/skills/sdd-checar-ambiente/SKILL.md` | Modify | Linha do item 4 e versão | (general) | 12 |
| 12 | `.agents/skills/sdd-checar-ambiente/scripts/checar.sh` | Modify | Bloco 4b | (general) | 2 |
| 13 | `scripts/starter/trocas/sdd-new-session.md` | Modify | Tira a frase | (general) | 7 |
| 14 | `scripts/starter/trocas/sdd-handoff.md` | Modify | Tira a frase | (general) | 10 |
| 15 | `scripts/starter/trocas/sdd-checar-ambiente.md` | Modify | Tira a linha e o bloco | (general) | 11, 12 |
| 16 | `docs/fronts-queue.md` | Modify | Gravar a fila e "Using the queue" (K11) | (general) | 4 |
| 17 | `docs/pt-BR/fronts-queue.md` | Modify | "Gravar a fila" e "Como usar a fila" (K11) | (general) | 16 |
| 18 | `docs/pt-BR/guia-do-aluno.md` | Modify | Ficha `#### sdd-roadmap` | (general) | 5 |
| 19 | `README.md` | Modify | Cita a skill | (general) | 5 |
| 20 | `README.pt-BR.md` | Modify | Cita a skill | (general) | 5 |
| 21 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | Gravador, verbos, `--so-fila`, linha que a `checar` lê | (general) | 4 |
| 22 | `tests/test_conversa.py` | Modify | 25 skills; `sdd-roadmap` em `F4` | (general) | 5 |
| 23 | `tests/test_docs.py` | Modify | 25 skills | (general) | 18 |
| 24 | `tests/test_decisoes_lint.py` | Modify | 44 perguntas em 33 arquivos | (general) | 5, 6 |
| 25 | `MANIFEST.txt` | Modify | 4 arquivos novos (LM-037) | (general) | 1, 4, 5, 6 |
| 26 | `tests/test_skill_lint.py` | Modify | 25 skills (revisão D2, item 5) | (general) | 5 |
| 27 | `tests/test_f21_textos.py` | Modify | "25 skills" nos READMEs | (general) | 19, 20 |
| 28 | `tests/test_f27_textos.py` | Modify | idem | (general) | 19, 20 |
| 29 | `docs/cli-conventions.md` | Modify | K5 no `roadmap.sh` e a linha do `roadmap-gravar.sh` | (general) | 4 |
| 30 | `AGENTS.md.tmpl` | Modify | a skill na tabela das fases | (general) | 5 |
| 31 | `tests/test_f14_textos.py` | Modify | versões novas das skills | (general) | 7, 8, 10 |
| 32 | `tests/test_f14_drive_textos.py` | Modify | versão da `sdd-release` | (general) | 8 |
| 33 | `tests/test_f15_slots_textos.py` | Modify | idem | (general) | 8 |
| 34 | `tests/test_f16_textos.py` | Modify | versões da `sdd-checar-ambiente` e da `sdd-new-session` | (general) | 7, 11 |
| 35 | `tests/test_f18_f20_textos.py` | Modify | versão da `sdd-release` | (general) | 8 |
| 36 | `tests/test_f19_textos.py` | Modify | idem | (general) | 8 |
| 37 | `tests/test_contrato_build_release.py` | Modify | idem | (general) | 8 |
| 38 | `tests/test_f27_textos.py` (versões) | Modify | idem (mesmo arquivo do 28) | (general) | 8 |

**Total Files:** 38

`.gitattributes` não muda: `sdd/bin`, `.agents/skills` e `tests` já estão liberados; `sdd/** export-ignore` tira
o `sdd/ROADMAP.md` do pacote. O AT-010 prova pelo pacote montado.

---

## Landmines aplicáveis

Varredura em 2026-11-29 (`--grep` por `push`, `fetch`, `commit-tree`, `worktree`, `starter`, `trocas`, `SKILL.md`,
`MANIFEST`, `checar`, `Windows`, `print`, `pergunta`, `versão`, `export-ignore`, `bare`; entrada inteira lida).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | gravador testado em bare real dos dois lados; AT-008/009 de texto com a geração real do starter; sabotagens |
| Asserção sem baseline | LM-002 | ✔ tratado | testes rodados vermelhos antes do código (log `*.antes.log`) |
| `exit 0` não prova o efeito | LM-004 | ✔ tratado | o push é provado lendo de volta `git show <bare>:sdd/ROADMAP.md` |
| Número de 11 dígitos | LM-012 | ✔ tratado | só shas curtos nos textos |
| `subprocess` sem encoding | LM-014 | ✔ tratado | `Sandbox.roda`; núcleo com `encoding="utf-8"` |
| Saída do Python no Windows | LM-015, LM-051 | ✔ tratado | bloco `_sdd_c.reconfigure` à letra |
| Vigia por sinal | LM-016 | N.A. | sem teto de tempo novo |
| Fallback calado | LM-017 | ✔ tratado | resolução de `$0` copiada do `roadmap.sh` |
| bash do WSL | LM-029 | ✔ tratado | `SDD_ROADMAP_BASH` chama o `roadmap.sh` |
| `PYTHONIOENCODING` no executor | LM-030 | ✔ tratado | o gravador reconfigura a saída sozinho |
| PATH de links | LM-034 | N.A. | nenhum teste tira ferramenta do PATH |
| Starter cita `sdd/bin` | LM-035 | ✔ tratado | trocas 13 a 15; `test_gerar_starter` antes do gate; AT-008 gera o starter |
| Arquivo fora do MANIFEST | LM-037 | ✔ tratado | item 25 no mesmo commit; publish-gate antes do gate |
| Teto de 500 linhas | LM-038 | ✔ tratado | uma frase por skill; `wc -l` e `test_conversa` antes do gate |
| `os.name` em teste | LM-042 | ✔ tratado | só constantes de `tests/apoio.py` |
| Contagem de perguntas | LM-044 | ✔ tratado | item 24 no mesmo commit |
| Liberação de pasta | LM-045 | N.A. | nenhuma pasta nova liberada |
| CRLF em evidência | LM-048 | ✔ tratado | `sdd/reports/evidence/** -text` já existe |
| Linha de identificação do modo | LM-053 | ✔ tratado | a `sdd-release` também é composta pelo modo: item 9 |
| `discover` sem teste | LM-058 | ✔ tratado | `test -f tests/test_f33s2_roadmap_ligacao.py` no gate |
| Emoji no grep do Windows | LM-059 | ✔ tratado | a `checar` procura trecho ASCII com `grep -F` |
| `print` fora do cp1252 | lição da v2.31.0 | ✔ tratado | prints de teste só ASCII e acentos do cp1252; varredura antes do gate |

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, skills, testes e textos do método; o repositório não tem `layers:`.

---

## Code Patterns

### Pattern 1: Commit sem pasta de trabalho

```python
def montar_commit(base, texto, msg):
    blob = git_ok("hash-object", "-w", "--stdin", entrada=texto).strip()
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(d, "index"))
        git_ok("read-tree", base, env=env)
        git_ok("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, FILA), env=env)
        arvore = git_ok("write-tree", env=env).strip()
    return git_ok("commit-tree", arvore, "-p", base, "-m", msg).strip()
```

### Pattern 2: Push com uma nova tentativa

```python
for tentativa in (1, 2):
    base, texto = buscar()                 # fetch + show; falha ⇒ fim(20)
    novo = aplicar(VERBO, texto)           # 2 · 10 · 64
    validar(novo)                          # roadmap.sh lint --so-fila --fila <tmp>
    commit = montar_commit(base, novo, MSG)
    if not PUSH:
        mostrar_diff(texto, novo); fim(0, "OK", "não enviado: …")
    rc, _, err = git("push", "origin", "%s:refs/heads/%s" % (commit, PADRAO))
    if rc == 0:
        fim(0, "OK")
fim(20, "BLOQUEADO", …)
```

candidato a pattern: `sdd/bin` (gravação de um arquivo de controle na branch padrão sem pasta de trabalho).

---

## Data Flow

```text
1. skill → gravador (verbo, sem --push) → diff · 0
2. skill → 1 pergunta de OK → gravador (mesmo verbo, --push) → 0 · 2 · 10 · 20
3. roadmap.sh (qualquer pasta) lê a origin/<p> nova depois de um git fetch
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| remoto `origin` | `git fetch`/`git push`, `GIT_TERMINAL_PROMPT=0` | a credencial que o git já usa |
| `sdd/bin/roadmap.sh` | processo filho (validador) | nenhuma |

---

## Testing Strategy

Fixtures: bare `origem.git` (caminho local, sem rede), clone `a` (e `b` para concorrência), datas fixas;
`roadmap-gravar.sh` rodado de dentro do clone. Uma fixture "Open" com worktree aberta e índice modificado para B2.

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| CLI | AT-001: fila malformada, `depois de` inexistente, ciclo, ID inexistente, ID repetido, decisão dupla ⇒ 2 e o bare igual | `tests/test_f33s2_roadmap_ligacao.py` | `unittest` | 6 casos |
| CLI | AT-002: foto (os.walk + `git status --porcelain` + `rev-parse HEAD` + `for-each-ref refs/heads`) de duas pastas antes e depois, sem e com `--push`; pai do commit = a origin buscada; diff só `sdd/ROADMAP.md`; mensagem de 1 linha | idem | `unittest` | igualdade |
| CLI | AT-003: push recusado pelo hook `pre-receive` do bare (1ª vez sim, 2ª não; e sempre) ⇒ refaz e sai 0, ou 20; `GIT_TRACE` sem `--force`/`+`; dois clones gravando em sequência intercalada (o 2º com a cópia velha) ⇒ as duas mudanças | idem | `unittest` | 3 casos |
| CLI | AT-004: cada verbo com a fila esperada byte a byte; `incluir` no fim; 10 sem mudança; 11 sem fila; `criar` com fila ⇒ 64; sem `origin` ⇒ 64 | idem | `unittest` | 9 verbos/casos |
| CLI | AT-005: K5 — `proximo` pula a dependente; só ela ⇒ 20 com a linha; `estado` "(descartada)"; `lint` avisa | idem | `unittest` | 4 |
| CLI | AT-006: K6 — 1ª sem começar e aberta abaixo ⇒ a aberta + nota; ▶ igual; 1ª aberta ⇒ sem nota | idem | `unittest` | 3 |
| CLI | AT-007: `checar.sh` em fixture com e sem `sdd/bin/roadmap.sh`, com fila e worktree sem linha, com fila malformada, sem fila: item presente/ausente e saída igual nos casos sem fila | idem | `unittest` | 4 |
| Texto | AT-008: toda linha nova das 4 skills que cita `roadmap` está num item condicional ao script com "11"; o starter gerado (`gerar-starter.py` da árvore) não contém `roadmap` nas 3 skills | idem | `unittest` | 2 |
| Texto | AT-009: `sdd-roadmap` tem os 9 modos, só grava por `roadmap-gravar.sh`, uma pergunta antes do `--push`; frases da new-session, release (0 e 18) e handoff; seção "Como usar a fila"/"Using the queue" | idem | `unittest` | 6 |
| Integração | AT-010: S1 + K9 c/d, suíte, starter, check-versions, publish-gate | Verify Gate | gate | exit 0 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/roadmap-gravar.sh` | `if rc_valida != 0:` | `if False:` | a fila malformada chega ao bare |
| `AT-003` | `sdd/bin/roadmap-gravar.sh` | `for tentativa in (1, 2):` | `for tentativa in (1,):` | o push recusado uma vez não é refeito |
| `AT-002` | `sdd/bin/roadmap-gravar.sh` | `if not PUSH:` | `if False:` | sem `--push`, o bare muda |
| `AT-005` | `sdd/bin/roadmap.sh` | `and not descartada(POR_ID[dep])` | `` | a dependente da descartada volta a ser indicada |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Fora de git, padrão fora do molde, sem `origin`, sem identidade, verbo/opção desconhecidos | 64 com o conserto | No |
| Busca falha (rede, credencial) | 20 com a 1ª linha do git | No |
| Push recusado | busca e refaz | Uma vez |
| Validador falha a rodar (sem python, sem bash) | 64 | No |
| Mudança inválida | 2 com as linhas do leitor | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `project.default_branch` | string | `main` | Já existe; a padrão |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo; o push usa a credencial que o git já tem, com
   `GIT_TERMINAL_PROMPT=0`.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** N.A. — nenhuma nova.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum. S16: os valores vindos da linha de comando entram no texto da fila e no
   git só como argumentos em lista (sem `shell=True`, sem `eval`); o texto final passa pelo leitor estrito.

---

## Desempenho

- N.A. — sem banco. Gravação no Open medida (< 10 s, critério de sucesso).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | Saída do terminal com o diff e a linha `RESULTADO:` |

---

## Advisor Ledger

Revisão do DESIGN exigida (`sdd-fluxo.sh review-design`: 4 arquivos novos). Rodada D1: `adversarial-review.sh` com
revisor `openrouter:deepseek/deepseek-v4-pro` e auditor `openrouter:qwen/qwen3.7-plus` (diversidade: modelo; US$ 0,02
na OpenRouter; desempate claude nominal; `EXTERNAL_REVIEW_20261129-161953`): 1 achado, fora de foco (julgou o DESIGN
como se fosse o código). Lida como rasa. Rodada D2: revisor em contexto fresco (subagente sem a conversa, mesmo vendor
da sessão; diversidade nenhuma) que **executou** casos em bare e clone temporários.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 (D1) | "faltam os arquivos de implementação" | HIGH | REBATIDA_ESCOPO | revisão de DESIGN: o código nasce no Build (manifest itens 1 a 38) |
| 1 (D2) | o git inventa a identidade; `commit-tree` não falha sem `user.*` | alta | APLICADA | Decision 2 (`user.useConfigOnly=true`); `AT004_Bordas.test_sem_identidade_sai_64_sem_inventar_autor` |
| 2 (D2) | modo texto estraga CRLF e cria CRLF no Windows | alta | APLICADA | Decision 2 (bytes) e 4 (fim de linha do arquivo); `AT004_Bordas.test_fila_crlf_continua_crlf_e_so_a_linha_tocada_muda` |
| 3 (D2) | descartada com worktree aberta vira a próxima (K5+K6) | média | APLICADA | Decision 6; `AT006_K6.test_descartada_com_worktree_aberta_nao_e_a_proxima` |
| 4 (D2) | reaplicar sobrescreve a outra sessão ou reprova envio que entrou | média | APLICADA (a, b) · REBATIDA_ESCOPO (c, `--base`) | Decision 3; testes `test_envio_que_ja_tinha_entrado_sai_0` e `test_mesma_frente_mudada_por_outra_sessao_sai_20`; (c): o OK aprova o verbo, que é reaplicado sobre a fila fresca, e a mesma frente mudada já para em 20 |
| 5 (D2) | manifest sem contagens fixas, convenções e AGENTS | média | APLICADA | itens 26 a 38 |
| 6 (D2) | troca da `sdd-new-session` deixa de casar com a renumeração | média | APLICADA | troca reescrita; `AT008_Starter` |
| 7 (D2) | separador de bloco diferente do leitor | baixa | APLICADA | `CABECALHO = ^##\s+(\S+)` no gravador |
| 8 (D2) | `--so-fila` precisa sair antes da leitura do disco | baixa | APLICADA | sai logo depois do `resolver_corte()` |
| 9 (D2) | K5: presa só não encerrada; aviso duplo | baixa | APLICADA | Decision 6 |
| 10 (D2) | mensagem do push, `pre-push`, remoto sem a padrão | baixa | APLICADA | Decision 3 |
| 11 (D2) | releases caem mais no "base moveu"; `PROXIMO:` duplicado | baixa | APLICADA (duplicado) · risco aceito (base) | Decision 8 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-11-29 | build | Item 3 do manifest: `test_f33_roadmap.py` fica como está (rodada 2 do código, R1) |
| 1.1 | 2026-11-29 | design-agent | Revisões D1 (rasa) e D2 (11 achados, todos tratados): identidade, bytes, K5+K6, reaplicar seguro, manifest 38 |
| 1.0 | 2026-11-29 | design-agent | Versão inicial (S2) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F33S2_ROADMAP_LIGACAO.md`
