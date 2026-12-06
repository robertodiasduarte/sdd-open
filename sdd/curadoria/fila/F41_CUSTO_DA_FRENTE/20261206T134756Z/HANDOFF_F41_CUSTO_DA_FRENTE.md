# HANDOFF: F41 Custo da frente

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Objetivo** | Total de custo por frente (`CUSTO_FRENTE_<ID>.md` e linha na ficha), modelo em cada linha de custo, preços reais do projeto fora do pacote e aviso quando a sessão não está na pasta da frente |
| **Status** | ✅ s1 (v2.43.0), s2 (v2.43.1) e s3 (v2.44.0) publicadas; a F41 continua aberta: 2 pendências da revisão da s3 em Falta |
| **Última sessão** | 2026-12-06 |
| **Branch / pasta** | s1: `f41-custo-da-frente` · s2: `f41s2-custo-arredondamento` · s3: `f41s3-custo-no-quadro` (todas só locais, integradas por squash em `60a0ffc`, `3fe91e9` e `31c75d8`) · `~/rdd-worktrees/sdd-open-f41-custo-da-frente` |
| **Artefatos** | `sdd/archive/F41_CUSTO_DA_FRENTE/` (s1: DEFINE, DESIGN, governança, BUILD_REPORT, ledger da revisão; s2 e s3: os mesmos com sufixo `_s2` e `_s3`) · `sdd/releases/F41_CUSTO_DA_FRENTE/` (s1, s2, s3) · custo `sdd/reports/CUSTO_F41_CUSTO_DA_FRENTE.md` e `CUSTO_FRENTE_F41.md` · marcas de fase `sdd/traces/F41_CUSTO_DA_FRENTE.jsonl` (no git desde a s3) · evidência `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/` (s3: AT-013 a AT-023, `GATE-s3.log`, `RAIO-s3.md`) |
| **Verify Gate** | s3: `--strict` verde em `70dc6e4` (3.710 testes, 10 pulados; `GATE-s3.log`; o anterior, vermelho por 3 pinos de texto, em `GATE-s3-vermelho.log`) · s2: verde (3.688) · s1: verde (3.685) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-06 · s3 · 2.44.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.44.0 no commit) · trilha completa · 31c75d8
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

**s3 fechada (2026-12-06):** deploy confirmado pelo commit (run 47603275780, Release `v2.44.0` com o pacote e o
`SHA256SUMS.txt`). Veredito 🟡 CONCERNS: modelo sem preço (codex · gpt-6.1-sol), slots vazios (lint, landmines, drift,
testes do diff, 3 smokes pulados), `versao-nova.sh` 20, `roadmap.sh lint` 4 avisos e os 2 achados da rodada 5 da revisão
(abaixo). Conferência do app publicado desligada (sem `security.app_url`: o SDD Open é pacote, sem app). Custo da F41,
s1 a s3: US$ 59,34 + n/d nominal (US$ 0,0756 + n/d pago); linha de custo da frente gravada na ficha da fila (`aa30a07`).
A frente F41 não foi encerrada.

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
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T165329Z`, 1 delta, 1 promoção; s3:
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261206T043107Z`, 4 deltas, 1 promoção).

## Histórico de slices

### s3 — 2026-12-05 a 2026-12-06

- Pergunta ao Roberto antes do Define: custo no quadro só se o projeto ligar, com aviso ao aluno para decidir. G09 e G10
  aplicadas. Pipeline autônomo até a release; uma pausa (embarque) antes do Verify Gate final.
- Revisão do código em 6 passadas (US$ 0,0494 no auditor; codex na assinatura): 1 a 4 com achados aplicados e teste
  vermelho antes (a 4ª fechou a classe do leitor de tabela do `--quadro`); 5ª com 2 achados deixados para a próxima
  fatia; 6ª sem achados. O raio de impacto achou as trocas do starter e o `MODO_INICIANTE` fora de passo (consertados).
  O 1º gate da release saiu 2 com 3 pinos de texto de outras frentes, ajustados sem mudar código.
- O Roberto autorizou o push quando tudo estivesse verde; squash sobre a v2.43.1, push da `main` e da tag `v2.44.0`.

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
Abra a próxima fatia da F41 (Custo da frente) do SDD Open numa sessão aberta em
~/rdd-worktrees/sdd-open-f41-custo-da-frente, numa branch nova a partir de origin/main (git fetch antes). Leia
sdd/handoffs/HANDOFF_F41_CUSTO_DA_FRENTE.md, seção Falta: as pendências 🐛 (fase chamada `total` confunde o leitor
do custo, sdd/bin/custo-feature.sh, ler_fases) e ✨ (ordem de commitar sdd/traces/{F}.jsonl no Encerramento da
sdd-release, fora do bloco da frente). Pergunte ao Roberto se viram fatia s4 ou ficam para outra frente. O
sdd/config.yaml desta pasta é local: nunca o commite. Pare antes de publicar e mostre gate, achados, testes e custo.
```
