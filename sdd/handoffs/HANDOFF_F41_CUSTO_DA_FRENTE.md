# HANDOFF: F41 Custo da frente

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Objetivo** | Total de custo por frente (`CUSTO_FRENTE_<ID>.md` e linha na ficha), modelo em cada linha de custo, preços reais do projeto fora do pacote e aviso quando a sessão não está na pasta da frente |
| **Status** | ✅ s1 (v2.43.0), s2 (v2.43.1), s3 (v2.44.0) e s4 (v2.44.1) publicadas; F41 encerrada em 2026-12-06 |
| **Última sessão** | 2026-12-06 |
| **Branch / pasta** | s1: `f41-custo-da-frente` · s2: `f41s2-custo-arredondamento` · s3: `f41s3-custo-no-quadro` · s4: `f41s4-fase-total-e-traces` (todas só locais, integradas por squash em `60a0ffc`, `3fe91e9`, `31c75d8` e `5e9b6ca`) · `~/rdd-worktrees/sdd-open-f41-custo-da-frente` |
| **Artefatos** | `sdd/archive/F41_CUSTO_DA_FRENTE/` (s1: DEFINE, DESIGN, governança, BUILD_REPORT, ledger da revisão; s2 a s4: os mesmos com sufixo `_s2`, `_s3` e `_s4`) · `sdd/releases/F41_CUSTO_DA_FRENTE/` (s1 a s4) · custo `sdd/reports/CUSTO_F41_CUSTO_DA_FRENTE.md` e `CUSTO_FRENTE_F41.md` · marcas de fase `sdd/traces/F41_CUSTO_DA_FRENTE.jsonl` (no git desde a s3) · evidência `sdd/reports/evidence/F41_CUSTO_DA_FRENTE/` (s3: AT-013 a AT-023, `GATE-s3.log`, `RAIO-s3.md`; s4: AT-024 a AT-029, `GATE-s4.log`, `RAIO-s4.md`) |
| **Verify Gate** | s4: `--strict` verde em `5bd8f7b` (3.719 testes, 10 pulados; `GATE-s4.log`; o 1º, vermelho por 1 teste sem `encoding`, em `GATE-s4-vermelho.log`) · s3: `--strict` verde em `70dc6e4` (3.710 testes, 10 pulados; `GATE-s3.log`; o anterior, vermelho por 3 pinos de texto, em `GATE-s3-vermelho.log`) · s2: verde (3.688) · s1: verde (3.685) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-06 · s4 · 2.44.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main ⇒ v2.44.1) · trilha completa · 5e9b6ca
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

**s4 fechada (2026-12-06):** deploy confirmado pelo commit (run 47657056731, Release `v2.44.1` com o pacote e o `SHA256SUMS.txt`). Veredito 🟡 CONCERNS: slots vazios (lint, landmines,
drift, testes do diff e os 3 smokes pulados), `versao-nova.sh` 20 e `roadmap.sh lint` 4 avisos (0 erros). Conferência do
app publicado desligada (sem `security.app_url`: o SDD Open é pacote, sem app). As 2 pendências da s3 (fase `total` e a
ordem de commitar as marcas) foram consertadas na s4; o raio de impacto achou o item 16 da `sdd-release` em contradição
com o texto novo, consertado antes do OK. Custo da F41, s1 a s4: US$ ≈79,56 + n/d nominal (US$ 0,0941 + n/d pago), já
com o `codex · gpt-6.1-sol` pelo pior caso; o `n/d` que sobra é da rodada da revisão da s3 que parou sem a chave da
OpenRouter (exit 65). A F41 foi encerrada na fila (decisão do Roberto no OK da s4).

✨ melhoria
- Preço por faixa de tamanho do prompt na `sdd/precos/` (para outra frente: muda o formato que os scripts da revisão
  leem). Hoje o `claude-haiku-5-5` fica fora (sai `n/d` se usado) e o `codex · gpt-6.1-sol` entra pela faixa mais cara
  (4.00 / 15.00, cache 0.20 / 10.00; decisão do Roberto em 06/12/2026: "melhor ter orçamento mais pessimista"), então o
  custo dele sai igual ou acima do real.
- Slots vazios no SDD Open: lint, landmines, drift, testes do diff e smokes foram pulados nas 4 releases.
- `roadmap.sh lint`: 4 avisos, nenhum erro, no pré-voo da s3 e da s4.
- O commit de merge `d959434` da branch da s1 ficou sem a linha `Co-Authored-By` (não corrigido para não reescrever
  histórico; a branch entrou por squash).

Curadoria: na fila (s1: `sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T094733Z`, 5 deltas, 1 promoção; s2:
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261205T165329Z`, 1 delta, 1 promoção; s3:
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261206T043107Z`, 4 deltas, 1 promoção; s4:
`sdd/curadoria/fila/F41_CUSTO_DA_FRENTE/20261206T134756Z`, 4 deltas, 1 promoção). A fila passou de 5 publicações: rode
o lote da curadoria (`sdd-playbook`).

## Histórico de slices

### s4 — 2026-12-06

- O Roberto pediu a s4 com as 2 pendências da s3 e o pipeline até o OK da release. Governança: G09 aplicada (AT-026:
  a feature de nome reservado fecha inteira em `fora das fases`). Achado no Define: `arredondamento` também colidia.
- Durante a release, o Roberto pediu a pesquisa do preço do `gpt-6.1-sol` e decidiu o pior caso (AT-029).
- Revisão do código em 3 rodadas (US$ 0,0185 no auditor; codex na assinatura), todas PRONTO, achados rebatidos com
  evidência (o `sdd/config.yaml` local, não rastreado; o número da linha do trace no teste do AT-025).
- OK do Roberto ("pode"), com o encerramento da F41; squash sobre `43b8429`, push da `main` (v2.44.1 pelo workflow).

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
A F41 (Custo da frente) do SDD Open está encerrada (s1 a s4 publicadas, v2.43.0 a v2.44.1). Para o preço por faixa de
tamanho do prompt (claude-haiku-5-5 fora da tabela; gpt-6.1-sol pelo pior caso), abra uma frente nova pela sdd-roadmap,
lendo a seção Falta de sdd/handoffs/HANDOFF_F41_CUSTO_DA_FRENTE.md e o comentário de sdd/precos/precos.tsv.
```
