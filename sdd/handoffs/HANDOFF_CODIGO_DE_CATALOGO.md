# HANDOFF: F59 — Código de catálogo

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md`), não na memória de nenhum agente.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59) |
| **Objetivo** | toda frente ganha um código curto e imutável (`F<n>`) dado pelo gravador; na s2, a feature ganha `F<n>.<k>` |
| **Status** | 🚢 s1 publicada na v2.48.0 (parcial); falta a s2 |
| **Última sessão** | 2026-12-11 |
| **Branch / pasta** | `f59-codigo-de-catalogo` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo` |
| **Artefatos** | `sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` · `sdd/features/DESIGN_CODIGO_DE_CATALOGO.md` · `sdd/reports/BUILD_REPORT_CODIGO_DE_CATALOGO.md` · `sdd/releases/CODIGO_DE_CATALOGO/s1_v2.48.0.yaml` |
| **Verify Gate** | 🟢 0 na 2ª rodada (`sdd/reports/evidence/CODIGO_DE_CATALOGO/GATE.log`), com publish-gate e a suíte inteira |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-11 · s1 · 2.48.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.48.0 no mesmo commit) · trilha completa · 2450d70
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

1. **Conferir a Release v2.48.0**: o run 48865044094 do `release.yml` (commit `2450d70`) passou de 40 min sem
   terminar (o job do Mac leva 70–80 min). Confira com `bash sdd/bin/deploy-do-sha.sh --commit 2450d703164aae97f4969fac261428a948557504 --workflow release.yml --branch main`
   e `gh release view v2.48.0`. Vermelho ⇒ não repita o run antigo: conserte e publique por um push novo.
2. **s2**: DEFINE `DEFINE_CODIGO_DE_CATALOGO_s2.md` (código da feature `F<n>.<k>` na fila, no DEFINE, no ledger e no
   quadro), com o escopo já fixado na seção "Fatia s2" do DEFINE da s1.
- 🐛 nenhum.
- ✨ `docs/cli-conventions.md` não cita o ID posicional do `incluir` como erro de uso (64); a `fronts-queue.md` cita.
- ✨ métricas de código não medidas (lizard e jscpd ausentes).
- Avisos da release que não abortaram: lint, landmines, drift, testes do diff e smokes pulados (slots vazios, o
  repositório do pacote não tem `sdd/config.yaml`); a 1ª rodada da revisão pós-build falhou no codex (exit 67, cota)
  e foi refeita com qwen3.7-plus + deepseek-v4-flash pela OpenRouter, 0 achados.
- Alertas de segurança: nenhum (varredura `NADA ACHADO`; sem banco).
- Curadoria: na fila (`sdd/curadoria/fila/CODIGO_DE_CATALOGO/20261211T200514Z`).

## Definition of Done

- [x] `incluir` sem ID dá `F<max+1>` e o diz em `CODIGO:` (AT-001, AT-005)
- [x] reenvio recalcula o código e leva ficha e investigação junto (AT-002)
- [x] `{{CODIGO}}` trocado; título com código à mão recusado; ID posicional ⇒ 64 (AT-003, AT-004)
- [x] lint avisa texto depois da 1ª `F<n>` e zero à esquerda (AT-006); frentes em texto seguem valendo (AT-007)
- [x] skills, molde e docs sem "incluir <ID>" (AT-008)
- [x] Verify Gate 0 · revisão pós-build decidida · BUILD_REPORT com lint 0 · release s1 publicada (v2.48.0)

## ⛔ Landmines desta feature

- O `MANIFEST.txt` declara todo arquivo do pacote: teste novo fora dele derruba o `publish-gate` (G3) dentro do
  Verify Gate. Faça isto: acrescente a linha junto com o arquivo.
- A troca do starter (`scripts/starter/trocas/sdd-new-session.md`) casa o texto literal da `sdd-new-session`: mudar o
  item 5 dela quebra os testes do starter das F33 S2/S3. Faça isto: mude a troca no mesmo commit.
- No zsh, `$S` com espaços não vira vários argumentos: chame o `sabotagem.sh` por função.

## Casos e testes em aberto

- nenhum na s1.

## Eventos

- 2026-12-11 — Roberto confirmou D1–D8, respondeu as 3 perguntas abertas e decidiu manter a D7 sem sigla.
- 2026-12-11 — Roberto pediu a revisão do Design e o pipeline autônomo até a release; depois "documente, vou
  embarcar": o agente segue o Build e para antes de publicar.
- 2026-12-11 — Roberto deu o OK da release s1 (inclusive o push, quando tudo verde); push na main com a tag
  v2.48.0 (`2450d70`); o run do release.yml ainda rodava aos 40 min.
- 2026-12-11 — Build: a regra antiga "texto igual ⇒ ENVIADO" ficou nos verbos que não são `incluir` (contrato do
  teste da F33 S2); o teste da F40 da investigação já existente passou a esperar F4 (o número dela fica ocupado).

## Recomendações

- No DEFINE da s2, decidir primeiro a feature que aparece em duas frentes e o ledger antigo sem `feature_codigo`.

## Veredito

- 🟡 CONCERNS na s1: só avisos (slots vazios, falha do codex na revisão); nenhum achado crítico, nada dispensado.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo && git status` — árvore limpa na branch `f59-codigo-de-catalogo`.
2. `git fetch origin` — para o `check-versions --base origin/main` e o teste de compatibilidade do JSON.

## Tarefas

1. **DEFINE da s2** — Pronto quando: `sdd/features/DEFINE_CODIGO_DE_CATALOGO_s2.md` tem Clarity ≥ 12 e o bloco do gate.

## Ship

- **Publicar:** a s2 por `/sdd-release`, depois do OK.
- **Limpar:** a frente só fecha depois da s2; a worktree fica.

---

## Prompt de retomada

```text
Retomar a feature CODIGO_DE_CATALOGO (frente F59), fatia s2.

Contexto: a s1 foi publicada na v2.48.0 (o roadmap-gravar.sh dá o código da frente F<n> no incluir). A s2 dá o código
da feature (F<n>.<k>, pela posição na linha features) na fila, no DEFINE, no ledger e no quadro.
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo · branch f59-codigo-de-catalogo.
Leia primeiro: sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md e a seção "Fatia s2" de sdd/features/DEFINE_CODIGO_DE_CATALOGO.md.
Estado do gate: s1 verde (Verify Gate 0 em 2026-12-11); a s2 ainda não tem DEFINE.

Próxima ação: conferir a Release v2.48.0 (item 1 do Falta da ficha); depois git fetch origin && git merge origin/main e /sdd-define da s2 (DEFINE_CODIGO_DE_CATALOGO_s2.md).
Não faça: mudar o formato da fila (formato: 1); chave nova no quadro --json sem o teste de compatibilidade.
Landmines: teste novo vai no MANIFEST.txt; a troca do starter da sdd-new-session acompanha o texto do item 5.
```

---

## Histórico de slices

### s1 — 2026-12-11

- Define, Design, revisão D1 e Build numa sessão só. A revisão do Design trouxe o N1 (falso positivo do "1º envio
  entrou"), aplicado com a prova pelo sha do commit. O Build achou dois pontos fora do manifest: a troca do starter e
  a linha do `MANIFEST.txt`.
