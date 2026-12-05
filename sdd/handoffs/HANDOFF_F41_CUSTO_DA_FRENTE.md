# HANDOFF: F41 Custo da frente

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Objetivo** | Total de custo por frente (`CUSTO_FRENTE_<ID>.md` e linha na ficha), modelo em cada linha de custo, preços reais do projeto fora do pacote e aviso quando a sessão não está na pasta da frente |
| **Status** | ⏸️ release pronta (v2.43.0), esperando o OK do Roberto para publicar (2026-12-05) |
| **Última sessão** | 2026-12-04 |
| **Branch / pasta** | `f41-custo-da-frente` (só local, sem push) · `~/rdd-worktrees/sdd-open-f41-custo-da-frente` |
| **Artefatos** | `sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md` (1.2) · `sdd/features/DESIGN_F41_CUSTO_DA_FRENTE.md` (1.2) · `sdd/reviews/GOVERNANCA_REVIEW_F41_CUSTO_DA_FRENTE.md` · `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md` (rodada D1) · `sdd/reports/BUILD_REPORT_F41_CUSTO_DA_FRENTE.md` (rascunho) · evidência `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/` |
| **Verify Gate** | verde em `5f92f5f`: 24 testes da F41 e 3.685 da suíte (10 pulados); verde também num clone limpo (em `e104d92`) |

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
- **Testes:** `tests/test_f41_custo_da_frente.py`, 23 verdes; vermelho antes em `ANTES.log`; suítes da F23 verdes.
- **Sabotagens:** as 7 do DESIGN (AT-001, 002, 004, 006, 008, 009, 010) pegas, `SABOTAGENS.log` e
  `AT-nnn.sabotagem.log`.
- **Depois do `e035731`, ainda sem commit:** DEFINE 1.2 (texto do AT-005) e DESIGN 1.2 (trechos reais das
  sabotagens), rascunho do BUILD_REPORT
  com `GATE_PENDENTE` e `FINAL_PENDENTE`, esta ficha.

## Falta

1. ✅ Verify Gate verde em `e104d92` (depois do merge da v2.42.0 e do conserto de 3 falhas da F41): 3.684 testes,
   10 pulados (`GATE.log`).
2. ✅ Evidências por AT gravadas e commitadas: os 10 `AT-nnn.log` verdes; os `AT-nnn.antes.log` vermelhos, menos o
   AT-005 (shall continue to, verde antes por definição).
3. ✅ Suíte num clone limpo verde (`CLONE.log`).
4. ✅ BUILD_REPORT fechado (report-lint verde) e marca do build fechada.
5. ✅ Revisão adversarial em 3 rodadas (US$ 0,6356 no total): 1 HIGH real aplicado (`3ff05e8`), o resto rebatido com
   evidência; `sdd-fluxo loop` = PRONTO; ledger da release `sdd/releases/F41_CUSTO_DA_FRENTE/s1_v2.43.0.yaml`.
6. **Parar antes de publicar** e mostrar ao Roberto gate, achados, testes e custo; a pré-autorização da F42 não vale
   para a F41.

## Histórico de slices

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
Retome a F41 (Custo da frente) do SDD Open numa sessão aberta em ~/rdd-worktrees/sdd-open-f41-custo-da-frente, branch
f41-custo-da-frente, pelo fluxo autônomo. Leia sdd/handoffs/HANDOFF_F41_CUSTO_DA_FRENTE.md e siga a seção Falta, na
ordem. O sdd/config.yaml desta pasta é local: nunca o commite. Pare antes de publicar a release e mostre gate, achados,
testes e custo para o meu OK.
```
