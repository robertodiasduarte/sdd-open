# HANDOFF: Fila sem perda de detalhe (F62, fatias 1 a 3 de 4: os verbos anexo, decisao e fatia)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Código** | F62.1 |
| **Objetivo** | a fila do SDD Open guardar documento de apoio, decisão datada, fatia planejada e investigação com mais de um destino, sem o detalhe se perder entre as sessões |
| **Status** | 🚢 fatias 1 (v2.53.0), 2 (v2.56.0) e 3 (v2.57.0) publicadas; a ordem das que faltam está em `sdd/bin/roadmap.sh fatias F62` |
| **Última sessão** | 2026-12-14 |
| **Branch / pasta** | `f62-roadmap-sem-perda-de-detalhe` · `~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe` |
| **Artefatos** | `sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md` · s2 e s3: os mesmos nomes com `_s2` e `_s3` |
| **Verify Gate** | s1: `--strict` exit 0 sobre `98011bd` (4.057 testes) · s2: exit 0 sobre `b73ba29` (4.164 testes) · s3: exit 0 sobre `5af28ecd` (4.220 testes, 11 pulados) |
| **Curadoria** | na fila: s1 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE/20261213T191609Z` · s2 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s2/20261214T041026Z` · s3 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s3/20261214T180443Z` (4 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-14 · s3 · 2.57.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.57.0 no mesmo commit) · trilha completa · 00374ab2
- 2026-12-14 · s2 · 2.56.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.56.0 no mesmo commit) · trilha completa · dbc3c99d
- 2026-12-13 · s1 · 2.53.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.53.0 no mesmo commit) · trilha completa · 19379b8d
<!-- publicado:fim -->

## Feito

- **Fatiamento decidido pelo Roberto:** 4 fatias, anexo primeiro. s1 anexo (D-1, D-9); s2 decisão datada (D-4); s3 fatia planejada na fila (D-2, D-7, D-8); s4 investigação com mais de um destino (D-3). Os itens menores (D-5) entram na fatia em que encostam.
- **s1 no ar (v2.53.0):** verbo `anexo` (documento de apoio em `sdd/anexos/<ID>/`), com varredura de dado e segredo.
- **s2 no ar (código e tag v2.56.0 na main):** verbo `decisao` e `roadmap.sh decisoes`; as decisões que valem no Prompt de início.
- **s3 enviada (v2.57.0, commit `00374ab2`, 2026-12-14):** verbo `fatia` e `roadmap.sh fatias`; o estado de cada fatia é calculado; o gravador recusa quando a pasta tem uma versão antiga dele ou de um arquivo que ele roda (D-5, I-46). Decisões gravadas na fila (DEC-7 a DEC-11) e a fatia s4 planejada pelo próprio verbo novo. A Release é criada pelo workflow `release.yml`; às 15h11 ele ainda rodava, sem falha (runs 49355452123 e 49355452090): conferir com `gh release list`. Sessão encerrada: ficha da frente na fila atualizada (commit `6edd28b`) e quadro publicado, sem o custo.
- **F66 (a linha de abertura em toda skill):** consertada; a Release v2.55.1 saiu em 2026-12-14.

## Decidido pelo agente na s3 (sem perguntar; dizer se algum não vale)

- Publicar sem perguntar de novo: o Roberto autorizou antes, com tudo verde.
- Perfil de risco igual ao da s1 e s2; amostras públicas deste repositório; o estado de cada fatia é calculado, não escrito; as fatias somam todas as features da frente (antes era só a última: na conferência da release, uma fatia já publicada voltava a aparecer como planejada quando a frente ganhava um segundo nome); tetos de 80 (nome), 300 (entrega) e 200 (motivo) caracteres; revisão do DESIGN dispensada (o script disse que dava).

## Falta

- ✨ **Fatia 4: a investigação com mais de um destino** (D-3).
- 🐛 **A Release v2.56.0 não saiu** (o código e a tag estão na main); a da v2.57.0 leva o código da s2 junto. Conferir que ela saiu.
- ✨ **Frente toda publicada com fatia planejada aparece encerrada:** se o último ledger da feature for `shipado`, o `estado` a fecha e o `proximo` não oferece a fatia que falta. Regra antiga, que a fatia planejada passa a expor.
- ✨ **O gate não reconhece a investigação da frente** (`sdd/investigacoes/<ID>.md`) na linha Investigação do DEFINE: avisa "ausente" mesmo preenchida (não bloqueia).
- ✨ **Dois testes de tempo reprovam quando o Mac dorme no meio da suíte** (`test_checar`, janela de login; `test_deploy_do_sha`, teto de 1 min): passam sozinhos.
- ✨ **A varredura dos documentos lê como e-mail** a linha nova de um decorador do unittest num `diff.patch` de revisão: o da revisão rodada 1 da s2 ficou fora do git.
- ✨ **Texto a afinar na s2, sem quebra:** a `sdd-new-session` diz "nunca mostre as Decisões" (a seção da ficha, não `sdd/decisoes/`); o aviso de linha fora do molde no prompt sai sem a linha em branco antes; `docs/cli-conventions.md` ainda não cita os exits de `decisoes`.
- ✨ **Apagar um anexo** não tem verbo: ficou fora da s1 (YAGNI do BRAINSTORM).
- 🐛 **O passo de custo da `sdd-release` grava "RESULTADO: OK" dentro da ficha da frente:** `roadmap.sh ficha <ID> > arquivo` leva a linha de resultado junto. Aconteceu nas releases da s1 e da s2; limpo à mão em 2026-12-14.
- ✨ **O custo da frente soma só o relatório sem sufixo:** `CUSTO_FRENTE_F62.md` traz a s1; a s2 e a s3 ficam de fora.
- ✨ **Cada gravação da fila dispara o publish-gate inteiro** (`publish-gate.yml` sem filtro de pasta) e a Release espera atrás na fila do GitHub.
- ✨ **O `lint` trata o nome com sufixo como outra frente:** "feature sem frente na fila: ..._s2" e "..._s3".
- 🧹 A fila da curadoria tem 10 publicações esperando julgamento: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa completa (revisor e auditor) sobre o código final, sem achados
- [x] Fatia 2: Verify Gate `--strict` 0 e revisão externa conferida (7 rodadas, a última sem achados)
- [x] Fatia 3: Verify Gate 0 sobre a base final, revisão conferida (7 rodadas), release enviada com a tag v2.57.0
- [ ] Release v2.57.0 publicada no GitHub (workflow `release.yml`)
- [ ] Fatia 4

## ⛔ Landmines desta feature

- O auditor da revisão externa (`openrouter:deepseek`) precisa da `OPENROUTER_API_KEY`, que fica em `~/.config/rdd-eval.env`: carregar só essa linha no comando da revisão, nunca imprimir.
- No zsh, `set -- $var` e `cmd $lista` não separam palavras: laço de evidência e lista de commits vão por `bash -c`.
- O log "antes" de um AT grava o exit do próprio comando (`[exit=$?]` logo depois dele, sem pipe); o `report-lint` recusa `FAILED` com `[exit=0]`.
- O log "antes" roda **o mesmo comando** do log de depois (com o `-v`), e um teste de "continua igual" não pode usar o verbo novo para preparar o cenário: o `report-lint` compara os comandos.
- Outra sessão publica na main em paralelo: antes do push, `git fetch`; se a main andou, refaça a frente sobre ela (a versão sobe para a próxima livre) e rode de novo a revisão e o gate.
- A suíte inteira (Verify Gate) leva cerca de 1 hora e roda sozinha, em segundo plano; outra sessão grava na fila da `main` o tempo todo, então a `main` costuma andar durante a espera.
- O `--cmd` da `sabotagem.sh` roda na raiz da cópia: teste que importa `apoio` precisa de `cd tests && … test_x.Classe`.

## Eventos

- 2026-12-14 — Roberto: "atualize o roadmap, o quadro. documente. encerre. limpe." A frente F62 segue aberta (a fatia s4 está planejada); a pasta dela fica, porque guarda os registros locais das revisões externas, que o git ignora.
- 2026-12-14 — s3 publicada (v2.57.0). A conferência da release achou uma fatia publicada voltando a "planejada" em frente com duas features: consertado antes de publicar. O 1º gate da base final reprovou em 2 testes de tempo com o Mac dormindo; o 2º passou inteiro.
- 2026-12-14 — Roberto: "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-14 — Roberto, s3: aceitou as 5 recomendações do brainstorm (arquivo próprio; nada no quadro; um comando por mudança, com descarte com motivo; sem migrador; gravador antigo recusa).
- 2026-12-13 — Roberto: 4 fatias, anexo primeiro; vários anexos por frente numa pasta; varredura que recusa no vermelho e pede OK no não conferido; perfil de risco confirmado; amostras públicas deste repositório; abordagem A (a lista sai da pasta).
- 2026-12-13 — Roberto: "execute o pipeline autonomo ate o release" e "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-13/14 — s1 publicada (v2.53.0); s2 enviada (v2.56.0) depois de refeita sobre a v2.55.0 de outra frente; a Release dela não saiu pelo teste da F66 no Windows (run 49210371787).

## Veredito

- v2.53.0: CONCERNS (avisos no `s1_v2.53.0.yaml`), estado parcial (fatia 1 de 4).
- v2.56.0: CONCERNS (avisos no `s2_v2.56.0.yaml`), estado parcial (fatia 2 de 4).
- v2.57.0: CONCERNS (avisos no `s3_v2.57.0.yaml`), estado parcial (fatia 3 de 4).

## Prompt de retomada

```text
Frente F62 (a fila que não perde detalhe), fatia 4 (a investigação com mais de um destino, D-3). Responda em PT-BR; o
Roberto é leigo: explique simples, com prós e contras, e recomende. Leia sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md,
as decisões (bash sdd/bin/roadmap.sh decisoes F62), as fatias (bash sdd/bin/roadmap.sh fatias F62) e
sdd/investigacoes/F62.md. Antes: conferir que a Release v2.57.0 saiu (gh release list). Depois: /sdd-new-session e
/sdd-brainstorm com o nome ROADMAP_SEM_PERDA_DE_DETALHE_s4.
```
