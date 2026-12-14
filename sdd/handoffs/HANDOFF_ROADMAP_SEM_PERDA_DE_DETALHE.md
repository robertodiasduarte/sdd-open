# HANDOFF: Fila sem perda de detalhe (F62, fatias 1 e 2 de 4: os verbos anexo e decisao)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Código** | F62.1 |
| **Objetivo** | a fila do SDD Open guardar documento de apoio, decisão datada, fatia planejada e investigação com mais de um destino, sem o detalhe se perder entre as sessões |
| **Status** | 🚢 fatia 1 na v2.53.0 (2026-12-13) e fatia 2 na v2.56.0 (2026-12-14); fatias 3 e 4 por fazer |
| **Última sessão** | 2026-12-14 |
| **Branch / pasta** | `f62-roadmap-sem-perda-de-detalhe` · `~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe` |
| **Artefatos** | `sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md` · s2: os mesmos nomes com `_s2` |
| **Verify Gate** | s1: `--strict` exit 0 sobre `98011bd` (4.057 testes) · s2: `--strict` exit 0 sobre `b73ba29`, na base da v2.55.0 (4.164 testes) |
| **Curadoria** | na fila: s1 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE/20261213T191609Z` (9 deltas, 1 candidato) · s2 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s2/20261214T041026Z` (3 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-14 · s2 · 2.56.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.56.0 no mesmo commit) · trilha completa · dbc3c99d
- 2026-12-13 · s1 · 2.53.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.53.0 no mesmo commit) · trilha completa · 19379b8d
<!-- publicado:fim -->

## Feito

- **Fatiamento decidido pelo Roberto:** 4 fatias, anexo primeiro. s1 anexo (D-1, D-9); s2 decisão datada (D-4); s3 fatia planejada na fila (D-2, D-7, D-8); s4 investigação com mais de um destino (D-3). Os itens menores (D-5) entram na fatia em que encostam.
- **s1 no ar:** `roadmap-gravar.sh anexo <ID> --de <arquivo> [--nome <nome>] --push` grava `sdd/anexos/<ID>/<nome>.<ext>`. A varredura de dado e segredo roda antes do envio, no anexo e na investigação; o `ficha <ID> --prompt` termina com a lista dos anexos; nada aparece no quadro. `sdd-roadmap` 1.7.0.
- **s2 no ar:** `roadmap-gravar.sh decisao <ID> --texto … [--decidida --por <quem>] [--substitui DEC-<n>] --push` e `--confirma DEC-<n> --por <quem>` gravam por acréscimo em `sdd/decisoes/<ID>.md` (código DEC-<n>, proposta por padrão); `roadmap.sh decisoes <ID>` e `--checar`; o `ficha <ID> --prompt` termina com as decisões que valem; o guia da fila tem o caminho do pedido de eliminação de dado pessoal (G14). `sdd-roadmap` 1.8.0.
- **v2.53.0 no ar** (Release em 2026-12-13T20:27:51Z, run 49152087657, `deploy-do-sha.sh`: NO AR): testes no Linux, nas 16 fatias do Windows e no macOS verdes antes de publicar. Os 3 smokes foram pulados (slots vazios).

## Falta

- 🐛 **A Release v2.56.0 não saiu** (o código e a tag estão na main): o `release.yml` espera os testes, e os do `test_f66_abertura` falham no Windows desde a v2.55.0 (frente F66, a linha de abertura em toda skill). Quando a F66 consertar e publicar uma versão nova, a Release dela leva a s2 junto; nada a fazer nesta frente.
- ✨ **Fatia 3: a fatia planejada na fila** (D-2), com as perguntas abertas D-7 e D-8, e a conferência da versão do gravador (D-5, I-46), que o Roberto mandou para a s3.
- ✨ **Fatia 4: a investigação com mais de um destino** (D-3).
- ✨ **A varredura dos documentos lê como e-mail** a linha nova de um decorador do unittest num `diff.patch` de revisão (o sinal de mais colado na arroba): o `diff.patch` da revisão rodada 1 da s2 ficou fora do git.
- ✨ **Texto a afinar na s2, sem quebra** (raio de impacto): a `sdd-new-session` diz "nunca mostre as Decisões" (a seção da ficha, não `sdd/decisoes/`); o aviso de linha fora do molde no prompt sai sem a linha em branco antes; `docs/cli-conventions.md` e `sdd/WORKFLOW_CONTRACTS.yaml` ainda não citam os exits de `decisoes`.
- ✨ **Apagar um anexo** não tem verbo: ficou fora da s1 (YAGNI do BRAINSTORM). Hoje só por commit à mão.
- 🧹 A fila da curadoria tem 8 publicações esperando julgamento: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa completa (revisor e auditor) sobre o código final, sem achados
- [x] Fatia 2: Verify Gate `--strict` 0 e revisão externa conferida (7 rodadas, a última sem achados)
- [ ] Fatias 3 e 4

## ⛔ Landmines desta feature

- O auditor da revisão externa (`openrouter:deepseek`) precisa da `OPENROUTER_API_KEY`, que fica em `~/.config/rdd-eval.env`: carregar só essa linha no comando da revisão, nunca imprimir.
- No zsh, `set -- $var` e `cmd $lista` não separam palavras: laço de evidência e lista de commits vão por `bash -c`.
- O log "antes" de um AT grava o exit do próprio comando (`[exit=$?]` logo depois dele, sem pipe); o `report-lint` recusa `FAILED` com `[exit=0]`.
- O log "antes" roda **o mesmo comando** do log de depois (com o `-v`), e um teste de "continua igual" não pode usar o verbo novo para preparar o cenário: o `report-lint` compara os comandos.
- Outra sessão publica na main em paralelo: antes do push, `git fetch`; se a main andou, refaça a frente sobre ela (a versão sobe para a próxima livre) e rode de novo a revisão e o gate.
- O `--cmd` da `sabotagem.sh` roda na raiz da cópia: teste que importa `apoio` precisa de `cd tests && … test_x.Classe`.

## Eventos

- 2026-12-13 — Roberto: 4 fatias, anexo primeiro; vários anexos por frente numa pasta; varredura que recusa no vermelho e pede OK no não conferido; perfil de risco confirmado; amostras públicas deste repositório; abordagem A (a lista sai da pasta).
- 2026-12-13 — Roberto: "execute o pipeline autonomo ate o release" e "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-13 — o auditor não rodou nas rodadas D1 a 3 (credencial); Roberto apontou `~/.config/rdd-eval.env`, e a rodada 4 completou sem achados.
- 2026-12-13 — v2.53.0 enviada (`19379b8`, tag no mesmo commit) e publicada às 20:27Z.
- 2026-12-13 — Roberto, s2: código DEC-<n>, data, estado e quem; arquivo próprio da frente; as que valem no Prompt de início; mesmo perfil de risco; `--confirma`; conferência da versão do gravador para a s3; G14 no guia; gravar as decisões da sessão depois da release, mostrando cada uma antes.
- 2026-12-14 — outra frente publicou a v2.55.0 no meio da release da s2: a frente foi refeita sobre a main nova e saiu na v2.56.0 (`dbc3c99`, tag no mesmo commit). A Release v2.56.0 **não saiu**: o `release.yml` (run 49210371787) reprovou nas fatias 9 e 16 do Windows, nos testes `test_f66_abertura` (`CacheDoDia`, 5 FAIL; `NuncaBloqueia.test_destino_do_cache_que_e_atalho_ou_pasta`, 1 ERROR), os mesmos que já barraram a Release da v2.55.0 (run 49199585145); nenhum teste da F62 falhou.

## Veredito

- v2.53.0: CONCERNS (avisos no `s1_v2.53.0.yaml`), estado parcial (fatia 1 de 4).
- v2.56.0: CONCERNS (avisos no `s2_v2.56.0.yaml`), estado parcial (fatia 2 de 4).

## Prompt de retomada

```text
Frente F62 (a fila que não perde detalhe), fatia 3 (a fatia planejada na fila). Pasta:
~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe; antes de tudo, git fetch origin e recrie o ramo sobre a main
(git switch -C f62-roadmap-sem-perda-de-detalhe origin/main): as fatias 1 e 2 já estão na main. Leia
sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md, sdd/decisoes/F62.md e sdd/investigacoes/F62.md (D-2, D-5, D-7,
D-8, I-46). A s1 (verbo anexo) está na v2.53.0 e a s2 (verbo decisao) na v2.56.0. Comece por /sdd-brainstorm da
fatia 3, com o nome ROADMAP_SEM_PERDA_DE_DETALHE_s3.
```
