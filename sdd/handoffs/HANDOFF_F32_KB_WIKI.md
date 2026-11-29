# HANDOFF: F32 — KB Wiki

> Ficha da feature — **1 arquivo por feature**.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F32_KB_WIKI |
| **Objetivo** | A `sdd-kb` (2.2.5 → 2.3.0) ganha o ciclo de manutenção do "LLM Wiki" (Karpathy) sem o modelo de autoria dele: `log.md` só de acréscimo, checks de órfão, link quebrado, log, alterados e prazo de revisão no `validate_kb.py`, e os modos Ingerir, Arquivar, Revisar e Adotar; o profissional continua respondendo pelo conteúdo |
| **Status** | ✅ Publicada na `v2.30.0` (2026-11-29, `a2923d4`; Release conferida) e starter **`v1.5.35`** (2026-11-29) |
| **Última sessão** | 2026-11-29 |
| **Branch / pasta** | publicado pelo commit único da branch `f32-publicar` (PR #49); a branch de trabalho `feat/f32-kb-wiki` e a pasta dela foram apagadas em 2026-11-29 (nunca enviadas) |
| **Artefatos** | arquivados em `sdd/archive/F32_KB_WIKI/` (ESCOPO, BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT) · `sdd/reviews/LEDGER_REVISAO_F32_KB_WIKI.md` · `sdd/releases/F32_KB_WIKI/unica_v2.30.0.yaml` · `sdd/reports/evidence/F32_KB_WIKI/` |
| **Verify Gate** | 🟢 0 no código final (3.049 testes, 7 pulados; `GATE.log`); CI 18 de 18 no PR #49 |
| **Veredito da release** | 🟡 CONCERNS (avisos em "Falta") |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-29 · unica · 2.30.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.30.0 posta à mão no commit) · trilha completa · a2923d4
<!-- publicado:fim -->

## Falta

1. ⚠️ **Revisão dispensada** para os 2 consertos da rodada 5 (`log.md` fora do check de link; cerca dentro de citação), por decisão do Roberto. Cada um tem teste que falhava antes. As 5 rodadas de código acharam, quase todas, formas de link Markdown que o leitor por regex não via (candidato ao playbook na fila).
2. ✨ `references/normativo.md` ("KB consumido por software") ainda não diz que o `--strict` também recusa a lista "Alterado desde a última revisão" não vazia. É só texto.
3. ✨ Próxima frente: o plano de documentação por área das features (`PLANO_DOC_FEATURES_SDD.md`). Ele é quase todo do repositório privado (fases F1, F3, F4 e F6) e traz dados de lá, então não entra no Open. Ao Open cabem só F2 (seção opcional `## Substitui` no DEFINE) e F5 (o `sdd-define` lê a página da área), depois do piloto no privado. O arquivo está no pacote local do item 4.
4. ⚠️ A evidência das 2 bases reais (0 FAIL, só o aviso de log ausente) ficou fora do git: o log nomeia as bases do projeto privado. Está, com o plano do item 3, as pastas das revisões e os traces, no pacote local `F32_KB_WIKI-v2.30.0-documentos-revisoes-traces.tar.gz` da pasta de arquivo das frentes do Open (não publicar).
5. ⚠️ `lizard` e `jscpd` ausentes: complexidade e duplicação não medidas. Lint, drift, landmines, smoke e test-baseline pulados (o Open não tem `sdd/config.yaml`).
6. ✅ Starter: 19ª geração pela tag `v2.30.0` publicada na `v1.5.35` (2026-11-29).
7. Custo: revisões US$ 6,28 (3 rodadas no DESIGN e 5 no código; codex na assinatura); sessões 1h20 de tempo ativo, sem preço registrado para os modelos (`sdd/reports/CUSTO_F32_KB_WIKI.md`).

Curadoria: na fila (`sdd/curadoria/fila/F32_KB_WIKI/20261129T114804Z`, 15 deltas, 1 candidato).

## Eventos

- 2026-11-28 — Brainstorm: `fontes/` opcional no geral (sem SHA, dado de cliente fora); prazo de revisão 90/180 dias; órfão é FAIL; starter pela geração da tag; modo Adotar com uma entrada de hoje, sem histórico reconstruído.
- 2026-11-28 — Define: 11 ATs; governança N.A. (revisor fresco); S17, S18 e S20 aplicados (AT-011).
- 2026-11-28 — Design: 3 rodadas (D1 e D2 com o codex raso; D3 com os papéis trocados), 8 achados aplicados e 1 rebatido.
- 2026-11-28 — Build: 51 testes antes do código; 4 sabotagens pegas; cenários 14/14 no texto novo (2/6 no antigo); 3 rodadas de código.
- 2026-11-29 — Release: a suíte inteira achou 2 regressões (total fixo de perguntas de decisão; e-mail de exemplo que o publish-gate do pacote reprova); nomes e números das bases do projeto privado tirados dos documentos (decisão do Roberto); rodadas 4 e 5 além do teto, a 5ª sem rodada nova sobre os consertos; commit único, PR #49 com CI 18/18; push atômico `main` + tag `v2.30.0`, com o push autorizado antes pelo Roberto ("push previamente autorizado quando tudo ok"); Release conferida (run 46258942223; `shasum -c`, `VERSION` `v2.30.0`, 799 = 799 do `MANIFEST`, `sdd-kb` 2.3.0 no pacote).
- 2026-11-29 — starter: 19ª geração pela tag `v2.30.0` num clone limpo (`5c66e65`; check-gerado VERDE, check-versions e publish-check PASS, testes e gate da KB), PR #28 com CI verde; com o OK do Roberto ("pode avançar a main do starter quando o PR estiver verde"), avanço direto da `main`; Auto Release 46259371882 verde, `v1.5.35` com 19 zips OK no `shasum -c` (`sdd-kb` 2.3.0); branch `gen/v2.30.0` apagada.
- 2026-11-29 — Encerramento: a branch local `feat/f32-kb-wiki` foi movida para a `main` publicada (o histórico com o log das bases privadas deixou de ser alcançável) e depois apagada com a pasta; os arquivos locais foram guardados no pacote do item 4; relatório de custo incluído.

## Prompt de retomada

```text
F32 publicada na v2.30.0 (sdd-open). Leia sdd/handoffs/HANDOFF_F32_KB_WIKI.md, seção Falta.
Starter v1.5.35 publicado (item 6). Frente encerrada e limpa (branch e pasta apagadas).
Próxima frente possível: documentação por área (item 3), começando pelo repositório privado.
```
