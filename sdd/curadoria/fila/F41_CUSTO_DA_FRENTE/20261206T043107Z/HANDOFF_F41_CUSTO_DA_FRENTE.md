# HANDOFF: F41 Custo da frente

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Objetivo** | Total de custo por frente (`CUSTO_FRENTE_<ID>.md` e linha na ficha), modelo em cada linha de custo, preços reais do projeto fora do pacote e aviso quando a sessão não está na pasta da frente |
| **Status** | 🔄 s1 (v2.43.0) e s2 (v2.43.1) publicadas; s3 (custo no quadro) em Build, pausada antes do Verify Gate final |
| **Última sessão** | 2026-12-05 |
| **Branch / pasta** | s1: `f41-custo-da-frente` (só local, integrada por squash em `60a0ffc`) · s2: `f41s2-custo-arredondamento` (só local, integrada por squash em `3fe91e9`) · `~/rdd-worktrees/sdd-open-f41-custo-da-frente` |
| **Artefatos** | `sdd/archive/F41_CUSTO_DA_FRENTE/` (s1: DEFINE 1.2, DESIGN 1.3, governança, BUILD_REPORT, ledger da revisão; s2: os mesmos com sufixo `_s2`) · `sdd/releases/F41_CUSTO_DA_FRENTE/` (s1 e s2) · custo `sdd/reports/CUSTO_F41_CUSTO_DA_FRENTE.md` e `CUSTO_FRENTE_F41.md` · evidência `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/` (s2: `-s2` e AT-011, AT-012) |
| **Verify Gate** | s2: verde sobre `82c84e4` (3.688 testes, 10 pulados; `GATE-s2.log`) · s1: verde em `5f92f5f` (3.685) e num clone limpo |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-05 · s2 · 2.43.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.43.1 no commit) · trilha completa · 3fe91e9
- 2026-12-05 · s1 · 2.43.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.43.0 no commit) · trilha completa · 60a0ffc
<!-- publicado:fim -->

## Feito

- **Define e Design** (commits `4428dd8`, `19bab41`, `a5545f3`): 10 ATs; governança G09 (aritmética exata) e G10
  (ficha idempotente, feature repetida conta uma vez) aplicadas pelo Roberto; segurança S17 aplicado, S10 recusado;
  8 decisões. Revisão paga do DESIGN, rodada D1: US$ 0,3865 (saldo antes US$ 11,19); N1 rebatida, N2 aplicada.
- **Build** (commit `e035731`), tudo no `sdd/bin/custo-feature.sh`, sem contador novo:
  sub-linhas `↳ modelo <agente> · <modelo>` com `↳ arredondamento`; `--frente <ID>` (+ `--ficha`) grava
  `sdd/reports/CUSTO_FRENTE_<ID>.md` somando os relatórios gravados; `sdd/precos/precos.tsv` e `precos-cache.tsv` com
  preços copiados de https://platform.claude.com/docs/en/about-claude/pricing (2026-12-04), fora do pacote; seção
  `Modelos sem preço` (CONCERNS na release); aviso `⚠️ Sessão fora da pasta` e `--dir-sessoes <agente>=<pasta>`.
  `sdd-release` 2.27.0, `sdd-new-session` 1.14.0, `MARCA_FASE.md`, docs EN e PT, `MANIFEST.txt`, pinos de versão em
  11 testes, `test_f23_custo.py` ignora as sub-linhas `↳`.
- **Testes:** `tests/test_f41_custo_da_frente.py`, 24 verdes (o 24º veio da revisão R2); vermelho antes em `ANTES.log`; suítes da F23 verdes.
- **Sabotagens:** as 7 do DESIGN (AT-001, 002, 004, 006, 008, 009, 010) pegas, `SABOTAGENS.log` e
  `AT-nnn.sabotagem.log`.
- **Revisão adversarial:** 3 rodadas, dentro do teto (US$ 0,6356; D1 do DESIGN, US$ 0,3865): 1 HIGH real aplicado em
  `3ff05e8` (feature que a fila aceita e o custo não lia sumia da frente, total sem `+ n/d`), com teste vermelho antes e
  sabotagem pega (`REVISAO-R2.*`); o resto rebatido com evidência no ledger da revisão.

## Falta

**s3 — release em andamento (2026-12-05), branch `f41s3-custo-no-quadro`, só local (nada enviado):**
- Feito: Define (AT-013 a AT-023; governança REVISADO, G09 e G10 aplicadas pelo Roberto), Design (Decisions 1 a 6),
  Build (código, 22 testes, docs, skills release 2.28.0 · handoff 2.7.0 · new-session 1.15.0), dados (marcas de F23B2,
  F25, F32, F33 recuperadas dos `.tar.gz` e commitadas; 14 `CUSTO_<F>.md` regenerados, 11 sem marca =
  `sem divisão por fase`; `CUSTO_FRENTE_` de F23, F33, F34, F36, F39, F41, F42), 10 sabotagens pegas, evidência por AT
  (`AT-nnn.antes.log` vermelho em `origin/main`, `AT-nnn.log` verde), `BUILD_REPORT` com report-lint verde.
- Release, Fase 0 (`marca-fase inicio release` gravada): trilha completa; report-lint, exits dos logs, playbook,
  ledger da revisão, varredura de segurança (nada achado), documentos e desempenho (sem banco) verdes; `versao-nova`
  saiu 20 (projeto sem registro de versão); `roadmap.sh lint` 4 avisos, 0 erros; modelo sem preço: codex · gpt-6.1-sol.
- Raio de impacto (`evidence/F41_CUSTO_DA_FRENTE/RAIO-s3.md`): as trocas do starter da sdd-handoff e da
  sdd-new-session e o `MODO_INICIANTE` da sdd-release estavam fora de passo com as skills (`test_gerar_starter` com 26
  falhas); consertado em `f6e8a92`.
- Revisão adversarial em 5 passadas (US$ 0,0458 no auditor; codex na assinatura), ledger
  `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`: rodadas 1 a 4 aplicadas com teste vermelho antes (a 4ª fechou a
  classe do leitor de tabela: linha na forma exata e tabela contígua, `7de905c`); a 5ª, sobre o código que sobe, trouxe
  R1 e R2 (MED), não consertados: viraram as pendências abaixo. `sdd-fluxo loop` = PRONTO.
- Decisão do Roberto antes do Define: custo no quadro só com `roadmap.publicar_custo: sim`; vazio avisa o aluno
  (linha `ℹ️  custo:`, repetida pelas skills); `nao` cala.
- Autorização do Roberto (2026-12-05): a release da s3, push incluído, segue sem parar no bloco do OK quando tudo
  estiver verde; qualquer vermelho para antes de publicar.
- Falta, nesta ordem: (1) Verify Gate `--strict` em `7de905c` (rodando; log
  `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/GATE-s3.log`); (2) `adversarial-review.sh --conferir` (a revisão
  `EXTERNAL_REVIEW_20261205-224643` é desta versão); (3) `test-baseline.sh --touched`, depois do gate; (4) ledger
  `sdd/releases/F41_CUSTO_DA_FRENTE/s3_v2.44.0.yaml` (veredito CONCERNS), commit atômico, `--ledger`, landing por
  cherry-pick num worktree de `origin/main` num commit só, tag `v2.44.0`; (5) push da `main` e da tag, deploy pelo
  `release.yml`, `deploy-do-sha.sh`; (6) papel: custo regenerado com `sdd/traces/F41_CUSTO_DA_FRENTE.jsonl` no mesmo
  commit, ficha, colheita, arquivamento.
- Atenção: a chave do auditor da revisão vem de `~/.config/rdd-eval.env`, carregada só no processo. O gate lê a
  árvore: não mude código enquanto ele roda (duas rodadas do gate foram paradas por isso).

**s2 fechada (2026-12-05):** deploy confirmado pelo commit (run 47544613766); smoke depois do deploy pulado (slot
vazio); conferência do app desligada (sem `security.app_url`: o SDD Open é pacote, sem app); marca da release fechada;
custo da F41 US$ 34,12 + n/d nominal (US$ 0,0262 + n/d pago), frente fechando exata (Fora da conta: 0); linha de custo e
decisões da s3 na ficha da frente (`e073103`); `proxima: s3` na fila (`288d224`); a F41 não foi encerrada.

**s3 — custo no quadro (decidida em 05/12/2026, B + C):**
- Achado: as marcas de fase (`sdd/traces/`, fora do git) sumiram com as pastas das frentes removidas; sobrou cópia só
  em `~/rdd-worktrees/arquivo-sdd-open/*.tar.gz` (F33 s1 e anteriores) e na pasta da F43. Sessões existem para quase
  todas (`~/.claude/projects/-Users-robertoduarte-rdd-worktrees-sdd-open-<pasta>`); faltam F36S6, F36S7, F38 e F40, e a
  da F42 está em outra pasta.
- B: regenerar os `CUSTO_<FEATURE>.md` antigos com os preços de `sdd/precos/` e `--dir-sessoes` pela pasta da frente
  (nunca pelo horário); com marca, por fase; sem marca, "sem divisão por fase"; sem sessão, fica o antigo. Sem
  reconstituir marcas pela hora da chamada da skill (opção A, recusada por ora).
- C: as marcas de fase passam a ser guardadas no git (só os arquivos de marca), commitadas com o papel de cada release.
- Depois: `--frente` também por fase (com modelo dentro da fase) e campo `custo` por frente no JSON do quadro (total,
  fase, modelo, tokens, nominal, pago; `n/d` explícito; marca de medição parcial). A tela na plataforma é outra frente,
  no repositório dela.
- Pergunta ao Roberto antes do Define: os alunos veem o quadro? O custo aparece para eles?
- Recomendação: conduzir a s3 numa sessão nova, aberta nesta pasta, numa branch nova a partir de `origin/main`.

🐛 bug fix
- Fase chamada `total`: o `marca-fase.sh` aceita esse nome, e o leitor do `--frente` o confunde com o total do
  relatório; a feature perde a divisão por fase (revisão da s3, rodada 5, R1; `sdd/bin/custo-feature.sh:1207`). Nenhuma
  skill usa a fase `total`. Conserto: um estado interno que não case com o padrão de fase, ou recusar `total` no
  `marca-fase.sh`.

✨ melhoria
- Escrever no Encerramento da `sdd-release`, fora do bloco "Custo da frente", que `sdd/traces/{F}.jsonl` vai no
  commit do `CUSTO_{F}.md` também em projeto sem a fila (hoje a ordem está só em `MARCA_FASE.md`; revisão da s3,
  rodada 5, R2).
- O modelo `codex · gpt-6.1-sol` não tem preço em `sdd/precos/`: o custo dele sai `n/d` e a release fica CONCERNS.
  Entra quando houver preço oficial publicado (decisão do Roberto no Define: não chutar preço por faixa).
- Slots vazios no SDD Open: lint, landmines, drift, testes do diff e smokes foram pulados na release.
- `roadmap.sh lint` deu 2 avisos na s1 e 3 na s2 (nenhum erro) no pré-voo.
- O commit de merge `d959434` da branch ficou sem a linha `Co-Authored-By` (não corrigido para não reescrever
  histórico; a branch entrou por squash).

Curadoria: na fila (s1: `sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T094733Z`, 5 deltas, 1 promoção; s2:
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T165329Z`, 1 delta, 1 promoção).

## Histórico de slices

### s2 — 2026-12-05

- Pausa pedida pelo Roberto com o deploy da s2 em verificação (fila do GitHub atrasou o run em cerca de 40 min).
- Conserto dos 2 bugs que o relatório real da s1 mostrou; o `trilha.sh` deu completa (5 arquivos) e o Roberto
  escolheu fatia s2 da F41. Testes vermelhos antes, 2 sabotagens pegas, revisão em 1 rodada (US$ 0,0010; uma
  tentativa anterior falhou no auditor, sem custo), OK do Roberto, push da `main` e da tag `v2.43.1`.
- No intervalo, a pedido do Roberto: fichas da F23, F35 e F37 criadas e a da F41 detalhada; o token do quadro foi
  guardado com o `quadro-token.sh` e o quadro voltou a ser enviado à plataforma.

### Release s1 — 2026-12-05

- OK do Roberto depois do bloco com gate, achados, testes e custo; squash sobre a v2.42.1, push da `main` e da tag
  `v2.43.0`.

### Build s1 — fechado em 2026-12-05

- Merge da `main` (v2.42.0, F43; conflito só no pino de versão do `test_f18_f20_textos.py`). O gate saiu 2 com 3
  falhas da F41 (bash pelo nome no `--frente`; última linha da `sdd-new-session`), consertadas em `e104d92`; gate e
  clone verdes.

### Build s1 (pausas) — 2026-12-04

- 2ª pausa (embarque): o gate refeito com `caffeinate` foi parado aos 19 min da suíte inteira; rascunho do BUILD_REPORT
  commitado. Na retomada, o gate roda do zero.

- Pipeline autônomo do Define ao Build no mesmo dia, nesta pasta (para o custo da frente ser medido). Pausa pedida pelo
  Roberto com o gate final e as evidências por AT rodando em segundo plano.

## Prompt de retomada

```text
Retome a release da s3 da F41 (Custo da frente) do SDD Open numa sessão aberta em
~/rdd-worktrees/sdd-open-f41-custo-da-frente, branch f41s3-custo-no-quadro (só local). Leia
sdd/handoffs/HANDOFF_F41_CUSTO_DA_FRENTE.md, seção Falta, "s3 — release em andamento", e siga a /sdd-release do passo
que falta. O sdd/config.yaml desta pasta é local: nunca o commite. O Roberto autorizou o push quando tudo estiver verde;
qualquer vermelho para antes de publicar.
```
