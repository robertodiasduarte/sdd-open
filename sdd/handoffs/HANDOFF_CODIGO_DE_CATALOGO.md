# HANDOFF: F59 — Código de catálogo

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md`), não na memória de nenhum agente.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59) |
| **Objetivo** | toda frente ganha um código curto e imutável (`F<n>`) dado pelo gravador; na s2, a feature ganha `F<n>.<k>` |
| **Status** | ✅ shipado: s1 na v2.48.0, s2 na v2.50.0 |
| **Última sessão** | 2026-12-11 |
| **Branch / pasta** | `f59-codigo-de-catalogo` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo` |
| **Artefatos** | `sdd/archive/CODIGO_DE_CATALOGO/` (DEFINE, DESIGN, BUILD_REPORT e ledger de revisão da s1 e da s2) · `sdd/releases/CODIGO_DE_CATALOGO/s1_v2.48.0.yaml` · `sdd/releases/CODIGO_DE_CATALOGO/s2_v2.50.0.yaml` |
| **Verify Gate** | 🟢 0 na s2, estrito, depois do merge com a main (`sdd/reports/evidence/CODIGO_DE_CATALOGO_s2/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-11 · s2 · 2.50.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.50.0 no mesmo commit) · trilha completa · sha n/d
- 2026-12-11 · s1 · 2.48.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.48.0 no mesmo commit) · trilha completa · 1332062
<!-- publicado:fim -->

## Feito

- **Decisões D1 a D8** confirmadas pelo Roberto; perguntas abertas respondidas: código da feature pela **posição** na
  linha `features` (s2), numerar frentes antigas fica para outra frente, código no Status desde a s1, **sem sigla do
  projeto** (D7: a plataforma monta `<projeto>/F59.2/s1`).
- **DEFINE** (`3027b37`): AT-001 a AT-008; governança, segurança e desempenho N.A. (revisor fresco).
- **DESIGN** (`33d9201`, revisado em `40d63fc`): Decisions 1–8; revisão D1 codex + deepseek
  (`EXTERNAL_REVIEW_20261211-135058`): N1 (HIGH) aplicada — o "1º envio entrou" do `incluir` é provado pelo sha do
  commit enviado; R1 rebatida com evidência. Ledger: `sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO.md`.
- **Código** (`e5579b5`): `roadmap-gravar.sh` (incluir sem ID, `proximo_codigo`, `preparar`, `{{CODIGO}}`, recálculo
  no reenvio, linhas `CODIGO:`/`CODIGO PROVISÓRIO:`), `roadmap.sh` (avisos do lint), molde da ficha, skills
  `sdd-roadmap` 1.4.0 e `sdd-new-session` 1.16.0, docs EN/PT, troca do starter, testes antigos sem ID.
- **Provas**: `tests/test_f59_codigo_de_catalogo.py` — 20 testes, baseline vermelho (17 falhando antes) em
  `sdd/reports/evidence/CODIGO_DE_CATALOGO/AT-*.antes.log`, verdes em `AT-*.log`; 5 sabotagens pegas
  (`AT-001/002/003/004/006.sabotagem.log`); suítes F33, F38, F40 e textos verdes (242 testes); `check-versions` verde.

## Falta

- 🐛 nenhum.
- ✨ `docs/cli-conventions.md` não cita o ID posicional do `incluir` como erro de uso (64); a `fronts-queue.md` cita.
- ✨ métricas de código não medidas (lizard e jscpd ausentes).
- ✨ o custo da frente (`CUSTO_FRENTE_F59.md`) soma só `CUSTO_CODIGO_DE_CATALOGO.md`: a s2 tem relatório próprio
  (`CUSTO_CODIGO_DE_CATALOGO_s2.md`, US$ ≈16.14 nominal) e fica fora do total, porque a fila lista só a feature.
- Avisos da release que não abortaram: lint, landmines, drift, testes do diff e smokes pulados (slots vazios, o
  repositório do pacote não tem `sdd/config.yaml`); a 1ª rodada da revisão pós-build falhou no codex (exit 67, cota)
  e foi refeita com qwen3.7-plus + deepseek-v4-flash pela OpenRouter, 0 achados.
- Alertas de segurança: nenhum (varredura `NADA ACHADO`; sem banco).
- Avisos da release s2: 3 rodadas da revisão pós-build (as 2 primeiras com N1 rebatido com evidência, a 3ª sobre o
  merge com a main sem achados); a main andou para a v2.49.0 (F53) durante o gate, e a s2 saiu na v2.50.0.
- Curadoria: na fila (`sdd/curadoria/fila/CODIGO_DE_CATALOGO/20261211T200514Z` e
  `sdd/curadoria/fila/CODIGO_DE_CATALOGO_s2/20261212T013620Z`).

## Definition of Done

- [x] `incluir` sem ID dá `F<max+1>` e o diz em `CODIGO:` (AT-001, AT-005)
- [x] reenvio recalcula o código e leva ficha e investigação junto (AT-002)
- [x] `{{CODIGO}}` trocado; título com código à mão recusado; ID posicional ⇒ 64 (AT-003, AT-004)
- [x] lint avisa texto depois da 1ª `F<n>` e zero à esquerda (AT-006); frentes em texto seguem valendo (AT-007)
- [x] skills, molde e docs sem "incluir <ID>" (AT-008)
- [x] Verify Gate 0 · revisão pós-build decidida · BUILD_REPORT com lint 0 · release s1 publicada (v2.48.0)
- [x] s2: `roadmap.sh codigo`, `codigos`/`codigo` no JSON, linha Código no DEFINE, `feature_codigo` no ledger, Status
  das 4 skills e aviso do lint (AT-001 a AT-008) · release s2 publicada (v2.50.0)

## ⛔ Landmines desta feature

- O `MANIFEST.txt` declara todo arquivo do pacote: teste novo fora dele derruba o `publish-gate` (G3) dentro do
  Verify Gate. Faça isto: acrescente a linha junto com o arquivo.
- A troca do starter (`scripts/starter/trocas/sdd-new-session.md`) casa o texto literal da `sdd-new-session`: mudar o
  item 5 dela quebra os testes do starter das F33 S2/S3. Faça isto: mude a troca no mesmo commit.
- No zsh, `$S` com espaços não vira vários argumentos: chame o `sabotagem.sh` por função.

## Casos e testes em aberto

- nenhum.

## Eventos

- 2026-12-11 — Roberto confirmou D1–D8, respondeu as 3 perguntas abertas e decidiu manter a D7 sem sigla.
- 2026-12-11 — Roberto pediu a revisão do Design e o pipeline autônomo até a release; depois "documente, vou
  embarcar": o agente segue o Build e para antes de publicar.
- 2026-12-11 — Roberto deu o OK da release s1 (inclusive o push, quando tudo verde); push na main com a tag
  v2.48.0 (`2450d70`); Release v2.48.0 no ar às 21:04Z (run 48865044094, Linux, Windows e Mac verdes).
- 2026-12-11 — Build: a regra antiga "texto igual ⇒ ENVIADO" ficou nos verbos que não são `incluir` (contrato do
  teste da F33 S2); o teste da F40 da investigação já existente passou a esperar F4 (o número dela fica ocupado).
- 2026-12-11 — Roberto decidiu deixar os 59 ledgers antigos sem `feature_codigo` (sem aviso nem preenchimento).
- 2026-12-11 — Roberto deu o OK da release s2 (inclusive o push, quando tudo verde); merge da main com a F53, push
  na main com a tag v2.50.0 (`6bbe267`).

## Recomendações

- Numerar as frentes antigas (sem `F<n>`) fica para outra frente, como decidido no DEFINE da s1.

## Veredito

- 🟡 CONCERNS na s2: só avisos (slots vazios, 3 rodadas de revisão, versão trocada pelo merge); nenhum achado
  crítico, nada dispensado.
- 🟡 CONCERNS na s1: só avisos (slots vazios, falha do codex na revisão); nenhum achado crítico, nada dispensado.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo && git status` — árvore limpa na branch `f59-codigo-de-catalogo`.
2. `git fetch origin` — para o `check-versions --base origin/main` e o teste de compatibilidade do JSON.

## Tarefas

1. **Conferir a Release v2.50.0** — Pronto quando: `gh release view v2.50.0` mostra o pacote e as somas.

## Ship

- **Publicar:** feito (s1 v2.48.0, s2 v2.50.0).
- **Limpar:** `git worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo` e
  `git branch -D f59-codigo-de-catalogo`, depois de conferir a Release.

---

## Prompt de retomada

```text
Retomar a feature CODIGO_DE_CATALOGO (frente F59): as duas fatias estão publicadas (v2.48.0 e v2.50.0).

Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo · branch f59-codigo-de-catalogo.
Leia primeiro: sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md.
Estado do gate: verde na s2 (Verify Gate estrito 0 em 2026-12-11).

Próxima ação: conferir a Release v2.50.0 (run do release.yml no commit 6bbe267) e limpar a worktree.
Não faça: repetir um run vermelho (conserte e publique por push novo); editar ledger antigo de release.
Landmines: teste novo vai no MANIFEST.txt; chave nova no quadro --json pede o teste de compatibilidade.
```

---

## Histórico de slices

### s2 — 2026-12-11

- Define, Design (revisão D1, R1 rebatida), Build e Release numa sessão. A main andou (F53, v2.49.0) durante o gate:
  merge, conflito no `roadmap.sh` resolvido mantendo os dois lados, versão trocada para v2.50.0, gate e revisão
  refeitos.

### s1 — 2026-12-11

- Define, Design, revisão D1 e Build numa sessão só. A revisão do Design trouxe o N1 (falso positivo do "1º envio
  entrou"), aplicado com a prova pelo sha do commit. O Build achou dois pontos fora do manifest: a troca do starter e
  a linha do `MANIFEST.txt`.
