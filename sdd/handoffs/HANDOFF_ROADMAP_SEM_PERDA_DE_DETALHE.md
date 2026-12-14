# HANDOFF: Fila sem perda de detalhe (F62, fatias 1 e 2 de 4: os verbos anexo e decisao)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Código** | F62.1 |
| **Objetivo** | a fila do SDD Open guardar documento de apoio, decisão datada, fatia planejada e investigação com mais de um destino, sem o detalhe se perder entre as sessões |
| **Status** | 🚢 fatia 1 na v2.53.0 (2026-12-13) e fatia 2 na v2.56.0 (2026-12-14); fatia 3 construída e revisada, **ainda não publicada**; fatia 4 por fazer |
| **Última sessão** | 2026-12-14 |
| **Branch / pasta** | `f62-roadmap-sem-perda-de-detalhe` · `~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe` |
| **Artefatos** | `sdd/features/BRAINSTORM_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/GOVERNANCA_REVIEW_ROADMAP_SEM_PERDA_DE_DETALHE.md` · `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE.md` · s2 e s3: os mesmos nomes com `_s2` e `_s3` |
| **Verify Gate** | s1: `--strict` exit 0 sobre `98011bd` (4.057 testes) · s2: `--strict` exit 0 sobre `b73ba29`, na base da v2.55.0 (4.164 testes) · s3: `--strict` exit 0 antes de atualizar a base (4.213 testes), a repetir sobre a main nova |
| **Curadoria** | na fila: s1 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE/20261213T191609Z` (9 deltas, 1 candidato) · s2 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s2/20261214T041026Z` (3 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-14 · s2 · 2.56.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.56.0 no mesmo commit) · trilha completa · dbc3c99d
- 2026-12-13 · s1 · 2.53.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.53.0 no mesmo commit) · trilha completa · 19379b8d
<!-- publicado:fim -->

## Feito

- **Fatiamento decidido pelo Roberto:** 4 fatias, anexo primeiro. s1 anexo (D-1, D-9); s2 decisão datada (D-4); s3 fatia planejada na fila (D-2, D-7, D-8); s4 investigação com mais de um destino (D-3). Os itens menores (D-5) entram na fatia em que encostam.
- **s1 no ar (v2.53.0):** verbo `anexo` (documento de apoio em `sdd/anexos/<ID>/`), com varredura de dado e segredo.
- **s2 no ar (código e tag v2.56.0 na main):** verbo `decisao` e `roadmap.sh decisoes`; as decisões que valem no Prompt de início.

## Onde a fatia 3 parou (2026-12-14, commits locais, nada enviado)

- **Feito:** o verbo `fatia` (incluir, editar, descartar) grava `sdd/fatias/<ID>.md`; o gravador recusa quando a pasta tem uma versão antiga dele (D-5, I-46); `roadmap.sh fatias <ID>`, a linha `fatias:` do `estado`, o `proximo` e o fim do Prompt de início leem o arquivo; `sdd-roadmap` 1.9.0, `sdd-release` 2.32.0 e os dois guias da fila.
- **Provas:** 48 testes novos; antes e depois de cada requisito; 4 defeitos plantados pegos pelos testes; revisão externa em 5 rodadas (8 achados consertados, 3 rebatidos com prova, a 5ª sem achados), ledger em `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`.
- **Falta, na ordem:** (1) refazer a frente sobre a `main` nova (ela só ganhou gravações da fila e documentos, sem código); (2) rodar de novo a revisão externa e o Verify Gate; (3) release `v2.57.0`, conferindo se a tag continua livre, com `push --atomic` da `main` e da tag anotada; (4) depois da release, gravar as decisões da s3 e a fatia s4 (linhas abaixo).
- **F66 (a linha de abertura em toda skill):** consertada. A Release v2.55.1 saiu em 2026-12-14, então a da s3 tem como sair.

## Linhas a gravar depois da release (esperando o OK do Roberto)

```text
decisao F62 (decidida por Roberto):
1. s3 (a fatia planejada na fila): as fatias planejadas de uma frente moram num arquivo próprio, sdd/fatias/<ID>.md, uma linha por fatia, na ordem planejada
2. s3: o arquivo de fatias não vai para o quadro publicado nesta fatia
3. s3: um comando por mudança: incluir, editar (inclusive a posição) e descartar com motivo; a linha descartada fica
4. s3: sem migrador automático; fatias escritas em texto passam para o arquivo à mão, uma por vez
5. s3: o gravador da pasta que é uma versão antiga do da branch padrão recusa; o que só é diferente avisa e grava; se a padrão não tem o arquivo, não confere nada

fatia F62 (o código s<m> é dado pelo gravador; hoje seria s4):
nome: investigação com mais de um destino
entrega: a frente pode ter várias investigações e apontar para a de outra frente, com um resumo que sai para outro repositório (D-3)
```

## Decidido pelo agente na s3 (sem perguntar; dizer se algum não vale)

- Perfil de risco igual ao da s1 e s2; amostras públicas deste repositório; o estado de cada fatia é calculado, não escrito; a fatia vale para a última feature da frente; tetos de 80 (nome), 300 (entrega) e 200 (motivo) caracteres; revisão do DESIGN dispensada (o script disse que dava).

## Falta

- 🐛 **A Release v2.56.0 não saiu** (o código e a tag estão na main). A F66 (a linha de abertura em toda skill) consertou o Windows e publicou a v2.55.1; a próxima Release (a da s3) leva a s2 junto.
- ✨ **Fatia 3: publicar** o que está em "Onde a fatia 3 parou".
- ✨ **Fatia 4: a investigação com mais de um destino** (D-3).
- ✨ **A varredura dos documentos lê como e-mail** a linha nova de um decorador do unittest num `diff.patch` de revisão (o sinal de mais colado na arroba): o `diff.patch` da revisão rodada 1 da s2 ficou fora do git.
- ✨ **Texto a afinar na s2, sem quebra** (raio de impacto): a `sdd-new-session` diz "nunca mostre as Decisões" (a seção da ficha, não `sdd/decisoes/`); o aviso de linha fora do molde no prompt sai sem a linha em branco antes; `docs/cli-conventions.md` e `sdd/WORKFLOW_CONTRACTS.yaml` ainda não citam os exits de `decisoes`.
- ✨ **Apagar um anexo** não tem verbo: ficou fora da s1 (YAGNI do BRAINSTORM). Hoje só por commit à mão.
- ✨ **O gate não reconhece a investigação da frente** (`sdd/investigacoes/<ID>.md`) na linha Investigação do DEFINE: avisa "ausente" mesmo preenchida (não bloqueia).
- 🧹 A fila da curadoria tem 8 publicações esperando julgamento: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa completa (revisor e auditor) sobre o código final, sem achados
- [x] Fatia 2: Verify Gate `--strict` 0 e revisão externa conferida (7 rodadas, a última sem achados)
- [ ] Fatia 3: Verify Gate 0 sobre a base final, revisão conferida, release e Release publicada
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

- 2026-12-14 — Roberto, s3: aceitou as 5 recomendações do brainstorm (arquivo próprio; nada no quadro; um comando por mudança, com descarte com motivo; sem migrador; gravador antigo recusa).
- 2026-12-13 — Roberto: 4 fatias, anexo primeiro; vários anexos por frente numa pasta; varredura que recusa no vermelho e pede OK no não conferido; perfil de risco confirmado; amostras públicas deste repositório; abordagem A (a lista sai da pasta).
- 2026-12-13 — Roberto: "execute o pipeline autonomo ate o release" e "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-13/14 — s1 publicada (v2.53.0); s2 enviada (v2.56.0) depois de refeita sobre a v2.55.0 de outra frente; a Release dela não saiu pelo teste da F66 no Windows (run 49210371787).

## Veredito

- v2.53.0: CONCERNS (avisos no `s1_v2.53.0.yaml`), estado parcial (fatia 1 de 4).
- v2.56.0: CONCERNS (avisos no `s2_v2.56.0.yaml`), estado parcial (fatia 2 de 4).

## Prompt de retomada

```text
Frente F62 (a fila que não perde detalhe), fatia 3 (a fatia planejada na fila). Pasta:
~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe, ramo f62-roadmap-sem-perda-de-detalhe. NÃO use git switch -C (apagaria
os commits locais da fatia 3, que ainda não foram enviados): para atualizar, rebaseie. Responda em PT-BR; o Roberto é leigo.
Leia sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md (seções "Onde a fatia 3 parou" e "Linhas a gravar"),
sdd/reports/BUILD_REPORT_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md e sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md.
Modo: pipeline autônomo até a release, inclusive o push, autorizado pelo Roberto se o gate, a revisão externa e o
ledger estiverem verdes. Decisões críticas (D1 a D5 do PERGUNTA_DECISAO.md) se perguntam.
1. Ver o Verify Gate: bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md
   (sozinho, em segundo plano, cerca de 1 h).
2. git fetch; a main andou: refazer a frente sobre origin/main, rodar a revisão externa
   (bash sdd/bin/adversarial-review.sh --feature ROADMAP_SEM_PERDA_DE_DETALHE_s3; a OPENROUTER_API_KEY está em
   ~/.config/rdd-eval.env: carregar só essa linha, sem imprimir) e o gate de novo.
3. /sdd-release da v2.57.0 (conferir se a tag está livre), push --atomic da main com a tag anotada.
4. Depois da release: gravar as linhas de "Linhas a gravar depois da release" pelos verbos decisao e fatia, mostrando
   antes de cada envio e só depois do push da release.
Alertas: não mexer no código da F66; não pôr dado do repositório privado em documento do Open; o diff.patch da
revisão fica fora do git se trouxer trecho que a varredura lê como e-mail.
```
