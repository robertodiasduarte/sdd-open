# HANDOFF: Fila sem perda de detalhe (F62, as 4 fatias publicadas: anexo, decisao, fatia e a investigação com mais de um destino)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE |
| **Código** | F62.1 |
| **Objetivo** | a fila do SDD Open guardar documento de apoio, decisão datada, fatia planejada e investigação com mais de um destino, sem o detalhe se perder entre as sessões |
| **Status** | ✅ as 4 fatias publicadas: 1 (v2.53.0), 2 (v2.56.0), 3 (v2.57.0) e 4 (v2.67.0); nenhuma fatia pendente |
| **Última sessão** | 2026-12-22 |
| **Branch / pasta** | `f62-roadmap-sem-perda-de-detalhe` · `~/rdd-worktrees/sdd-open-f62-roadmap-sem-perda-de-detalhe` |
| **Artefatos** | arquivados em `sdd/archive/ROADMAP_SEM_PERDA_DE_DETALHE/`: BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, GOVERNANCA_REVIEW e LEDGER_REVISAO de cada fatia (sem sufixo, `_s2`, `_s3` e `_s4`) |
| **Verify Gate** | s1: `--strict` exit 0 sobre `98011bd` (4.057 testes) · s2: exit 0 sobre `b73ba29` (4.164 testes) · s3: exit 0 sobre `5af28ecd` (4.220 testes, 11 pulados) · s4: exit 2 sobre `0f4633ef` (4.672 testes, a única falha de ambiente, dispensada pelo Roberto: WAIVED no ledger) |
| **Curadoria** | na fila: s1 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE/20261213T191609Z` · s2 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s2/20261214T041026Z` · s3 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s3/20261214T180443Z` (4 deltas, 0 candidatos) · s4 `sdd/curadoria/fila/ROADMAP_SEM_PERDA_DE_DETALHE_s4/20261222T194715Z` (6 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-22 · s4 · 2.67.0 · shipado · WAIVED · deploy release automática pelo workflow release.yml (push na main com a tag v2.67.0 no mesmo commit) · trilha completa · a171831f
- 2026-12-14 · s3 · 2.57.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.57.0 no mesmo commit) · trilha completa · 00374ab2
- 2026-12-14 · s2 · 2.56.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.56.0 no mesmo commit) · trilha completa · dbc3c99d
- 2026-12-13 · s1 · 2.53.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.53.0 no mesmo commit) · trilha completa · 19379b8d
<!-- publicado:fim -->

## Feito

- **Fatiamento decidido pelo Roberto:** 4 fatias, anexo primeiro. s1 anexo (D-1, D-9); s2 decisão datada (D-4); s3 fatia planejada na fila (D-2, D-7, D-8); s4 investigação com mais de um destino (D-3). Os itens menores (D-5) entram na fatia em que encostam.
- **s1 no ar (v2.53.0):** verbo `anexo` (documento de apoio em `sdd/anexos/<ID>/`), com varredura de dado e segredo.
- **s2 no ar (código e tag v2.56.0 na main):** verbo `decisao` e `roadmap.sh decisoes`; as decisões que valem no Prompt de início.
- **s3 enviada (v2.57.0, commit `00374ab2`, 2026-12-14):** verbo `fatia` e `roadmap.sh fatias`; o estado de cada fatia é calculado; o gravador recusa quando a pasta tem uma versão antiga dele ou de um arquivo que ele roda (D-5, I-46). Decisões gravadas na fila (DEC-7 a DEC-11) e a fatia s4 planejada pelo próprio verbo novo. A Release v2.57.0 foi publicada pelo workflow `release.yml` em 2026-12-14, às 16h43 (runs 49355452123 e 49355452090, os dois com os 19 jobs verdes). Sessão encerrada: ficha da frente na fila atualizada (commit `6edd28b`) e quadro publicado, sem o custo.
- **s4 no ar (v2.67.0, commit `13cade31`, 2026-12-22):** `investigacao <ID> --nome` grava investigações a mais; o verbo `apontamento` liga uma frente à investigação ou ao anexo de outra; `roadmap.sh investigacoes <ID>` e o Prompt de início mostram cada investigação com a data; `investigacao-resumo.sh` grava fora do repositório só o que foi escolhido, varrido antes; o gate reconhece `sdd/investigacoes/<ID>.md`. A publicação levou 4 tentativas, todas barradas na CI do Windows (ver Eventos).
- **F66 (a linha de abertura em toda skill):** consertada; a Release v2.55.1 saiu em 2026-12-14.

## Decidido pelo agente na s3 (sem perguntar; dizer se algum não vale)

- Publicar sem perguntar de novo: o Roberto autorizou antes, com tudo verde.
- Perfil de risco igual ao da s1 e s2; amostras públicas deste repositório; o estado de cada fatia é calculado, não escrito; as fatias somam todas as features da frente (antes era só a última: na conferência da release, uma fatia já publicada voltava a aparecer como planejada quando a frente ganhava um segundo nome); tetos de 80 (nome), 300 (entrega) e 200 (motivo) caracteres; revisão do DESIGN dispensada (o script disse que dava).

## Falta

- 🐛 **DEC-12 na fila (proposta pela F23) descreve uma falha que a s4 já consertou:** os dois testes do Windows (`AT003_Recusas`, `AT001_Extra`) foram ajustados no commit `a72b4925`, sem mudar o código. Falta registrar a decisão que a encerra (pede o OK do Roberto).
- 🐛 **O bloco Publicado cita `a171831f` para a s4:** é o commit que criou o ledger; a tag v2.67.0 está em `13cade31`. O `ficha-publicado.py` pega o 1º commit do ledger, não o da tag.
- ✨ **Raio de impacto da s4, melhorias sem quebra:** as skills `sdd-define` e `sdd-investigar` ainda não citam `sdd/investigacoes/<ID>.md`; `docs/cli-conventions.md` cita o exit 64 de `investigacoes` só como erro de uso; o próximo código de frente não olha as investigações extras nem os apontamentos (só importa se uma frente sair da fila à mão); o conserto do aviso de investigação extra fora da fila cita só `<ID>.md`.
- ✨ **WAIVED da s4:** `test_python_resolver.Limpeza` falha só na sessão do Claude (a guarda de `rm` no PATH); passa no CI. O gate da próxima fatia rodado fora do Claude não precisa da dispensa.
- ✨ **`test_f79_nbc_s2.FalhaDeAcesso` falhou uma vez no Windows** (2 não conferidas em vez de 1), no run da 1ª tag v2.67.0; passou no seguinte. Parece instável.
- ✨ **Frente toda publicada com fatia planejada aparece encerrada:** se o último ledger da feature for `shipado`, o `estado` a fecha e o `proximo` não oferece a fatia que falta.
- ✨ **Dois testes de tempo reprovam quando o Mac dorme no meio da suíte** (`test_checar`, janela de login; `test_deploy_do_sha`, teto de 1 min): passam sozinhos.
- ✨ **A varredura dos documentos lê como e-mail** a linha nova de um decorador do unittest num `diff.patch` de revisão.
- ✨ **Texto a afinar na s2, sem quebra:** a `sdd-new-session` diz "nunca mostre as Decisões" (a seção da ficha, não `sdd/decisoes/`); o aviso de linha fora do molde no prompt sai sem a linha em branco antes; `docs/cli-conventions.md` ainda não cita os exits de `decisoes`.
- ✨ **Apagar um anexo** não tem verbo: ficou fora da s1 (YAGNI do BRAINSTORM).
- 🐛 **O passo de custo da `sdd-release` grava "RESULTADO: OK" dentro da ficha da frente:** `roadmap.sh ficha <ID> > arquivo` leva a linha de resultado junto. Aconteceu de novo na s4; limpo antes de gravar.
- ✨ **O custo da frente soma só o relatório sem sufixo:** `CUSTO_FRENTE_F62.md` diz "1 de 1 features"; a s2, a s3 e a s4 ficam de fora.
- ✨ **Cada gravação da fila dispara o publish-gate inteiro** (`publish-gate.yml` sem filtro de pasta) e a Release espera atrás na fila do GitHub.
- ✨ **O `lint` trata o nome com sufixo como outra frente:** "feature sem frente na fila: ..._s2", "..._s3" e "..._s4".

## Definition of Done

- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa completa (revisor e auditor) sobre o código final, sem achados
- [x] Fatia 2: Verify Gate `--strict` 0 e revisão externa conferida (7 rodadas, a última sem achados)
- [x] Fatia 3: Verify Gate 0 sobre a base final, revisão conferida (7 rodadas), release enviada com a tag v2.57.0
- [x] Release v2.57.0 publicada no GitHub (workflow `release.yml`), 2026-12-14 às 16h43
- [x] Fatia 4: revisão externa conferida (9 rodadas, a última sem achados), Verify Gate com a falha de ambiente dispensada pelo Roberto, Release v2.67.0 publicada em 2026-12-22

## ⛔ Landmines desta feature

- O auditor da revisão externa (`openrouter:deepseek`) precisa da `OPENROUTER_API_KEY`, que fica em `~/.config/rdd-eval.env`: carregar só essa linha no comando da revisão, nunca imprimir.
- No zsh, `set -- $var` e `cmd $lista` não separam palavras: laço de evidência e lista de commits vão por `bash -c`.
- O log "antes" de um AT grava o exit do próprio comando (`[exit=$?]` logo depois dele, sem pipe); o `report-lint` recusa `FAILED` com `[exit=0]`.
- O log "antes" roda **o mesmo comando** do log de depois (com o `-v`), e um teste de "continua igual" não pode usar o verbo novo para preparar o cenário: o `report-lint` compara os comandos.
- Outra sessão publica na main em paralelo: antes do push, `git fetch`; se a main andou, refaça a frente sobre ela (a versão sobe para a próxima livre) e rode de novo a revisão e o gate.
- A suíte inteira (Verify Gate) leva cerca de 1 hora e roda sozinha, em segundo plano; outra sessão grava na fila da `main` o tempo todo, então a `main` costuma andar durante a espera.
- O `--cmd` da `sabotagem.sh` roda na raiz da cópia: teste que importa `apoio` precisa de `cd tests && … test_x.Classe`.

## Eventos

- 2026-12-22 — s4 publicada como v2.67.0 depois de 4 tentativas barradas na CI do Windows: (1) v2.65.0 em `ae9c30a5`, 2 testes da s4 com argumento que o Git Bash muda, consertados; (2) v2.65.0 em `58c24818`, um teste da F88 (barra do caminho) consertado só depois; a tag v2.65.0 foi apagada sem Release e o Roberto escolheu republicar como v2.67.0; (3) v2.67.0 em `a171831f`, o `adversarial-review.sh` travava o bash do Git no Windows (consertado pela F88 em `04a4248f`); (4) tag recriada em `13cade31`, verde, Release no ar às 19h46.
- 2026-12-22 — Roberto: "Aceitar a falha como de ambiente" (WAIVED do `test_python_resolver.Limpeza`), "Republicar como v2.67.0" e "release, incluindo push, previamente autorizado quando tudo ok".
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
- v2.67.0: WAIVED (`s4_v2.67.0.yaml`: a falha de ambiente dispensada pelo Roberto, com o registro completo), estado shipado (fatia 4 de 4).

## Prompt de retomada

```text
Frente F62 (a fila que não perde detalhe): as 4 fatias estão publicadas (v2.53.0, v2.56.0, v2.57.0 e v2.67.0).
Responda em PT-BR; o Roberto é leigo: explique simples, com prós e contras, e recomende. Leia
sdd/handoffs/HANDOFF_ROADMAP_SEM_PERDA_DE_DETALHE.md (seção Falta) e as decisões (bash sdd/bin/roadmap.sh decisoes F62).
Uma fatia nova começa por /sdd-new-session e /sdd-brainstorm com o nome ROADMAP_SEM_PERDA_DE_DETALHE_s5.
```
