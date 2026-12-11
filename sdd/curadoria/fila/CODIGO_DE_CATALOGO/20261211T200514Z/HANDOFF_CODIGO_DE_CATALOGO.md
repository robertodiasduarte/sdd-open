# HANDOFF: F59 — Código de catálogo

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md`), não na memória de nenhum agente.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_DE_CATALOGO (frente F59) |
| **Objetivo** | toda frente ganha um código curto e imutável (`F<n>`) dado pelo gravador; na s2, a feature ganha `F<n>.<k>` |
| **Status** | 🔨 em andamento — s1 construída, falta o Verify Gate final, a revisão pós-build, o BUILD_REPORT e a release |
| **Última sessão** | 2026-12-11 |
| **Branch / pasta** | `f59-codigo-de-catalogo` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo` |
| **Artefatos** | `sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` · `sdd/features/DESIGN_CODIGO_DE_CATALOGO.md` · `sdd/reports/BUILD_REPORT_CODIGO_DE_CATALOGO.md` (ainda não escrito) |
| **Verify Gate** | 🔴 2 na 1ª rodada (só o `MANIFEST.txt` sem o teste novo; corrigido em `5d44837`); 2ª rodada em andamento — `sdd/bin/verify-gate.sh sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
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

1. Conferir o Verify Gate da 2ª rodada (exit 0) e gravar a saída em `sdd/reports/evidence/CODIGO_DE_CATALOGO/VERIFY_GATE.log`.
2. Rodar a revisão pós-build (`bash sdd/bin/adversarial-review.sh --feature CODIGO_DE_CATALOGO`, com a chave da
   OpenRouter de `~/.config/rdd-eval.env` só no ambiente; saldo em 2026-12-11: US$ 6,19) e decidir os achados no ledger.
3. Escrever `sdd/reports/BUILD_REPORT_CODIGO_DE_CATALOGO.md` e passar no `python3 sdd/bin/report-lint.py`.
4. **Release s1 (v2.48.0)** com `/sdd-release` — **só com o OK do Roberto** (publicar não se desfaz).
5. Depois da s1: DEFINE da s2 (`DEFINE_CODIGO_DE_CATALOGO_s2.md`), com o escopo já fixado no DEFINE da s1.

## Definition of Done

- [x] `incluir` sem ID dá `F<max+1>` e o diz em `CODIGO:` (AT-001, AT-005)
- [x] reenvio recalcula o código e leva ficha e investigação junto (AT-002)
- [x] `{{CODIGO}}` trocado; título com código à mão recusado; ID posicional ⇒ 64 (AT-003, AT-004)
- [x] lint avisa texto depois da 1ª `F<n>` e zero à esquerda (AT-006); frentes em texto seguem valendo (AT-007)
- [x] skills, molde e docs sem "incluir <ID>" (AT-008)
- [ ] Verify Gate 0 · revisão pós-build decidida · BUILD_REPORT com lint 0 · release s1 publicada

## ⛔ Landmines desta feature

- O `MANIFEST.txt` declara todo arquivo do pacote: teste novo fora dele derruba o `publish-gate` (G3) dentro do
  Verify Gate. Faça isto: acrescente a linha junto com o arquivo.
- A troca do starter (`scripts/starter/trocas/sdd-new-session.md`) casa o texto literal da `sdd-new-session`: mudar o
  item 5 dela quebra os testes do starter das F33 S2/S3. Faça isto: mude a troca no mesmo commit.
- No zsh, `$S` com espaços não vira vários argumentos: chame o `sabotagem.sh` por função.

## Casos e testes em aberto

- Revisão pós-build ainda não rodou.

## Eventos

- 2026-12-11 — Roberto confirmou D1–D8, respondeu as 3 perguntas abertas e decidiu manter a D7 sem sigla.
- 2026-12-11 — Roberto pediu a revisão do Design e o pipeline autônomo até a release; depois "documente, vou
  embarcar": o agente segue o Build e para antes de publicar.
- 2026-12-11 — Build: a regra antiga "texto igual ⇒ ENVIADO" ficou nos verbos que não são `incluir` (contrato do
  teste da F33 S2); o teste da F40 da investigação já existente passou a esperar F4 (o número dela fica ocupado).

## Recomendações

- Publicar a s1 antes de começar a s2: a s2 depende de o código da frente já ser dado pelo gravador.
- No DEFINE da s2, decidir primeiro a feature que aparece em duas frentes e o ledger antigo sem `feature_codigo`.

## Veredito

- pendente (release não rodou)

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo && git status` — árvore limpa na branch `f59-codigo-de-catalogo`.
2. `git fetch origin` — para o `check-versions --base origin/main` e o teste de compatibilidade do JSON.

## Tarefas

1. **Conferir o Verify Gate** — Pronto quando: `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_CODIGO_DE_CATALOGO.md` sai 0.
2. **Revisão pós-build** — Pronto quando: `bash sdd/bin/ledger-revisao-lint.sh sdd/reviews/LEDGER_REVISAO_CODIGO_DE_CATALOGO.md` sai 0 com a rodada 1.
3. **BUILD_REPORT** — Pronto quando: `python3 sdd/bin/report-lint.py sdd/reports/BUILD_REPORT_CODIGO_DE_CATALOGO.md` sai 0.
4. **Release s1** — Pronto quando: o Roberto deu o OK e o ledger `sdd/releases/CODIGO_DE_CATALOGO/s1_v2.48.0.yaml` está `shipado`.

## Ship

- **Publicar:** `/sdd-release` da s1 (v2.48.0), depois do OK.
- **Limpar:** a frente só fecha depois da s2; a worktree fica.

---

## Prompt de retomada

```text
Retomar a feature CODIGO_DE_CATALOGO (frente F59, fatia s1).

Contexto: o roadmap-gravar.sh passa a dar o código da frente (F<n>) no incluir, sem ID, recalculado no reenvio; o lint
avisa frente nova sem número. DEFINE, DESIGN (revisado) e código estão commitados; testes verdes e sabotagens pegas.
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f59-codigo-de-catalogo · branch f59-codigo-de-catalogo.
Leia primeiro: sdd/handoffs/HANDOFF_CODIGO_DE_CATALOGO.md, depois sdd/features/DEFINE_CODIGO_DE_CATALOGO.md e
DESIGN_CODIGO_DE_CATALOGO.md.
Estado do gate: 2ª rodada do Verify Gate em andamento em 2026-12-11 (a 1ª saiu 2 só pelo MANIFEST, já corrigido).

Próxima ação: bash sdd/bin/verify-gate.sh sdd/features/DEFINE_CODIGO_DE_CATALOGO.md (espere 0), depois o passo 5c da
sdd-build (adversarial-review.sh --feature CODIGO_DE_CATALOGO) e o BUILD_REPORT.
Não faça: publicar a release sem o OK do Roberto; mudar o formato da fila (formato: 1) ou acrescentar chave nela.
Landmines: teste novo vai no MANIFEST.txt; a troca do starter da sdd-new-session acompanha o texto do item 5.
```

---

## Histórico de slices

### s1 — 2026-12-11

- Define, Design, revisão D1 e Build numa sessão só. A revisão do Design trouxe o N1 (falso positivo do "1º envio
  entrou"), aplicado com a prova pelo sha do commit. O Build achou dois pontos fora do manifest: a troca do starter e
  a linha do `MANIFEST.txt`.
