# HANDOFF: F41 Custo da frente

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Objetivo** | Total de custo por frente (`CUSTO_FRENTE_<ID>.md` e linha na ficha), modelo em cada linha de custo, preços reais do projeto fora do pacote e aviso quando a sessão não está na pasta da frente |
| **Status** | ✅ publicada na v2.43.0 (2026-12-05) |
| **Última sessão** | 2026-12-05 |
| **Branch / pasta** | `f41-custo-da-frente` (só local, já integrada por squash em `60a0ffc`) · `~/rdd-worktrees/sdd-open-f41-custo-da-frente` |
| **Artefatos** | `sdd/archive/F41_CUSTO_DA_FRENTE/` (DEFINE 1.2, DESIGN 1.3, governança, BUILD_REPORT, ledger da revisão) · `sdd/releases/F41_CUSTO_DA_FRENTE/s1_v2.43.0.yaml` · custo `sdd/reports/CUSTO_F41_CUSTO_DA_FRENTE.md` e `sdd/reports/CUSTO_FRENTE_F41.md` · evidência `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/` |
| **Verify Gate** | verde em `5f92f5f`: 24 testes da F41 e 3.685 da suíte (10 pulados); verde também num clone limpo (em `e104d92`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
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

🐛 bug fix
- No `CUSTO_F41_CUSTO_DA_FRENTE.md` o `**total**` (arredondado da soma exata) fica US$ 0,0001 abaixo da soma das fases
  escritas: o `↳ arredondamento` fecha cada fase com os seus modelos, mas não o total com as fases. No `--frente`, a
  diferença vira `— · sem modelo` −0.0001 e "Fora da conta: 1", embora o DESIGN reserve `sem modelo` para relatório
  anterior à F41. O total da frente segue exato; conserto: resíduo também no nível do total (ou o `--frente` aceitá-lo
  como arredondamento sem contar fora da conta), com teste vermelho antes.
- A sub-linha `↳ modelo claude · ?` sai com tudo zero (mensagem de sessão sem modelo); deveria ser omitida.

✨ melhoria
- O modelo `codex · gpt-6.1-sol` não tem preço em `sdd/precos/`: o custo dele sai `n/d` e a release fica CONCERNS.
  Entra quando houver preço oficial publicado (decisão do Roberto no Define: não chutar preço por faixa).
- Slots vazios no SDD Open: lint, landmines, drift, testes do diff e smokes foram pulados na release.
- `roadmap.sh lint` deu 2 avisos (nenhum erro) no pré-voo.
- O commit de merge `d959434` da branch ficou sem a linha `Co-Authored-By` (não corrigido para não reescrever
  histórico; a branch entrou por squash).

Curadoria: na fila (`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T094733Z`: 5 deltas, 1 promoção).

## Histórico de slices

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
A F41 está publicada na v2.43.0. O custo de cada feature sai com o modelo em cada linha e o total da frente em
sdd/reports/CUSTO_FRENTE_<ID>.md (bash sdd/bin/custo-feature.sh --frente <ID>). Pendência: preço do codex · gpt-6.1-sol
em sdd/precos/precos.tsv quando houver preço oficial publicado, copiado da página com URL e data.
```
