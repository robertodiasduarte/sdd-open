# HANDOFF: Fila sem perda de detalhe (F62, fatia 1 de 4: o verbo anexo)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Código** | F62.1 |
| **Objetivo** | a fila do SDD Open guardar documento de apoio, decisão datada, fatia planejada e investigação com mais de um destino, sem o detalhe se perder entre as sessões |
| **Status** | 🚢 fatia 1 publicada na v2.53.0 (2026-12-13); fatias 2 a 4 por fazer |
| **Última sessão** | 2026-12-13 |
| **Branch / pasta** | `f62-roadmap-sem-perda-de-detalhe` · `~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe` |
| **Artefatos** | `sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md` |
| **Verify Gate** | `--strict` exit 0 sobre `98011bd`, o código publicado (4.057 testes) |
| **Curadoria** | na fila: `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE/20261213T191609Z` (9 deltas, 1 candidato ao playbook) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-13 · s1 · 2.53.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.53.0 no mesmo commit) · trilha completa · 19379b8
<!-- publicado:fim -->

## Feito

- **Fatiamento decidido pelo Roberto:** 4 fatias, anexo primeiro. s1 anexo (D-1, D-9); s2 decisão datada (D-4); s3 fatia planejada na fila (D-2, D-7, D-8); s4 investigação com mais de um destino (D-3). Os itens menores (D-5) entram na fatia em que encostam.
- **s1 no ar:** `roadmap-gravar.sh anexo <ID> --de <arquivo> [--nome <nome>] --push` grava `sdd/anexos/<ID>/<nome>.<ext>`. A varredura de dado e segredo roda antes do envio, no anexo e na investigação; o `ficha <ID> --prompt` termina com a lista dos anexos; nada aparece no quadro. `sdd-roadmap` 1.7.0.
- **v2.53.0 no ar** (Release em 2026-12-13T20:27:51Z, run 49152087657, `deploy-do-sha.sh`: NO AR): testes no Linux, nas 16 fatias do Windows e no macOS verdes antes de publicar. Os 3 smokes foram pulados (slots vazios).

## Falta

- ✨ **Fatia 2: o verbo `decisao`** (D-4): decisão datada por acréscimo, no molde do handoff (I-52). Corrige o "decidida" escrito antes da decisão da pessoa (I-26).
- ✨ **Fatia 3: a fatia planejada na fila** (D-2), com as perguntas abertas D-7 e D-8.
- ✨ **Fatia 4: a investigação com mais de um destino** (D-3).
- ✨ **G14 da governança adiado** no DEFINE da s1 (`GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md`).
- ✨ **Apagar um anexo** não tem verbo: ficou fora da s1 (YAGNI do BRAINSTORM). Hoje só por commit à mão.
- 🧹 A fila da curadoria passou de 5 publicações: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa completa (revisor e auditor) sobre o código final, sem achados
- [ ] Fatias 2, 3 e 4

## ⛔ Landmines desta feature

- O auditor da revisão externa (`openrouter:deepseek`) precisa da `OPENROUTER_API_KEY`, que fica em `~/.config/rdd-eval.env`: carregar só essa linha no comando da revisão, nunca imprimir.
- No zsh, `set -- $var` e `cmd $lista` não separam palavras: laço de evidência e lista de commits vão por `bash -c`.
- O log "antes" de um AT grava o exit do próprio comando (`[exit=$?]` logo depois dele, sem pipe); o `report-lint` recusa `FAILED` com `[exit=0]`.
- O `--cmd` da `sabotagem.sh` roda na raiz da cópia: teste que importa `apoio` precisa de `cd tests && … test_x.Classe`.

## Eventos

- 2026-12-13 — Roberto: 4 fatias, anexo primeiro; vários anexos por frente numa pasta; varredura que recusa no vermelho e pede OK no não conferido; perfil de risco confirmado; amostras públicas deste repositório; abordagem A (a lista sai da pasta).
- 2026-12-13 — Roberto: "execute o pipeline autonomo ate o release" e "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-13 — o auditor não rodou nas rodadas D1 a 3 (credencial); Roberto apontou `~/.config/rdd-eval.env`, e a rodada 4 completou sem achados.
- 2026-12-13 — v2.53.0 enviada (`19379b8`, tag no mesmo commit) e publicada às 20:27Z.

## Veredito

- v2.53.0: CONCERNS (avisos no `s1_v2.53.0.yaml`), estado parcial (fatia 1 de 4).

## Prompt de retomada

```text
Frente F62, fatia 2 (o verbo decisao). Pasta: ~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe, branch
f62-roadmap-sem-perda-de-detalhe; antes de tudo, git fetch origin e git rebase origin/main (a fatia 1 entrou na main por
cherry-pick, e o rebase descarta os commits já aplicados). Leia sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md e
sdd/investigacoes/F62.md (D-4, I-26, I-52). A fatia 1 (verbo anexo) está na v2.53.0. Comece por /sdd-brainstorm
da fatia 2, com o nome ROADMAP_SEM_PERDA_DE_DETALHE_s2.
```
