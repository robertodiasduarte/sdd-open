# HANDOFF: F33 — Roadmap (fila de frentes)

> Ficha da feature — **1 arquivo por feature**.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F33_ROADMAP |
| **Objetivo** | Controle da ordem de execução acima de uma feature (frentes, features, fatias): `sdd/bin/roadmap.sh estado|proximo|lint` sobre uma fila curta e sem status, `sdd/ROADMAP.md`, lida da branch padrão |
| **Status** | 🚢 S1 (só leitura) publicada na **`v2.31.1`** (2026-11-29, `21a0aeb`; Release conferida: `shasum -c` OK, `VERSION` = `v2.31.1`); a tag `v2.31.0` (`23e725d`) ficou sem Release; S2 (ligação) por fazer |
| **Última sessão** | 2026-11-29 |
| **Branch / pasta** | `feat/f33-roadmap` em `~/rdd-worktrees/sdd-open-f33-roadmap` (nunca enviada; publicada por commit único na `main`) |
| **Artefatos** | `sdd/features/` ESCOPO, PESQUISA, BRAINSTORM, DEFINE (1.1), DESIGN (1.3) · `sdd/reports/BUILD_REPORT_F33_ROADMAP.md` · `sdd/reviews/LEDGER_REVISAO_F33_ROADMAP.md` · `sdd/releases/F33_ROADMAP/s1_v2.31.0.yaml` · evidência em `sdd/reports/evidence/F33_ROADMAP/` |
| **Verify Gate** | 🟢 0 com `--strict` no código final (3.091 testes, 6 pulados; `GATE.log`); CI da `v2.31.1` verde na tentativa 2 |
| **Veredito da release** | 🟡 CONCERNS (avisos em "Falta") |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-29 · s1 · 2.31.1 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.31.1 posta à mão no commit; o conserto só toca tests/, fora dos filtros do push) · trilha completa · 21a0aeb
- 2026-11-29 · s1 · 2.31.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.31.0 posta à mão no commit) · trilha completa · 23e725d
<!-- publicado:fim -->

## Falta

1. ✨ **S2 (ligação)**, próxima fatia: skill `sdd-roadmap` (incluir, reordenar, encerrar, descartar), verbo que grava a
   fila só na branch padrão com o OK de push e refaz uma vez com push recusado (G3), `- branch:` gravado pela
   `sdd-new-session` na abertura (D9), `proximo` e contagem de avisos no fecho da `sdd-release` e da `sdd-handoff`,
   `lint` na `sdd-checar-ambiente`, geração para o starter, e a troca da tabela *Estado das frentes* e do cronograma do
   `PLANO_F4_F15_CONSOLIDADO.md` pelo `sdd/ROADMAP.md` do Open (D7). Rascunho da fila do Open:
   `sdd/reports/evidence/F33_ROADMAP/OPEN_estado.log` (as frentes F33, F34 e F23).
2. ⚠️ Revisão externa rasa: o par deepseek/qwen aprovou o DESIGN e o código sem achados nas rodadas D1 e 1; a leitura de
   verdade veio de revisões em contexto fresco do mesmo vendor da sessão (R1 a R8 no DESIGN, C1 a C10 no código, todos
   aplicados). Na S2, que mexe em skills, vale um revisor de outro vendor.
3. ⚠️ `lint` no privado leva 11 s (um `trilha.sh` por worktree sem linha; 35 lá). Sem meta para o privado; se a S2 o
   chamar na release de lá, medir de novo.
4. ⚠️ Avaliador N.A. (1 camada; o Open não tem `layers:`). `lizard` e `jscpd` ausentes: complexidade e duplicação não
   medidas. Lint, drift, landmines, smoke e test-baseline pulados (o Open não tem `sdd/config.yaml`).
5. ✅ O `lint` achou no Open, em 29/11, a worktree `feat/f32-kb-wiki` sem linha; a F32 a apagou no encerramento dela, no mesmo dia (conferido depois da release).
6. ⚠️ A tag `v2.31.0` ficou sem Release: a fatia 14 do CI no Windows caiu num `print` de teste com ▶, que o console
   cp1252 não escreve (o `roadmap.sh` passou lá). Conserto de 1 linha na `v2.31.1`, com a revisão dispensada pelo
   Roberto (diff de 1 linha, rodada 4 rasa). Lição: `print` de teste só com caracteres do cp1252, ou o módulo reconfigura a saída.
7. 🐛 CI do Windows lento: na `v2.31.1`, a fatia 13 estourou o tempo em `test_contexto_lint.Sabotagem` (121,8 s, teto
   120 s) e `test_sdd_open.Projeto[2de4]` (600 s); passou ao repetir os jobs que falharam no mesmo commit (a ponta da
   `main`). Não é da F33; vale uma frente própria se repetir.
8. Custo: revisões US$ 0,81 (5 rodadas pagas pela OpenRouter).

Curadoria: na fila (`sdd/curadoria/fila/F33_ROADMAP/20261129T163107Z`, 14 deltas, 2 candidatos).

## Eventos

- 2026-11-29 — Brainstorm: D1 a D8 (fatia nos dois jeitos, fila só na padrão, markdown estrito, corte por tag ou data,
  decisão na fila, sem aviso de parada, tabela congela na S2, lint reprova escrita e avisa descolamento), D9 `branch:`,
  G1 a G4 (por que, contagem de abertas, gravação concorrente, `formato: 1`) depois da avaliação de SDLC pedida pelo
  Roberto; a saída esperada no Open aceita.
- 2026-11-29 — Define: 10 ATs; governança N.A. (revisor fresco); segurança e desempenho N.A.
- 2026-11-29 — Design: revisão externa rasa (D1) e em contexto fresco (D2: 3 altas e 4 médias aplicadas).
- 2026-11-29 — Build: 32 testes antes do código, 4 sabotagens pegas; revisão do código em contexto fresco achou C1 a C10
  executando, todos consertados com teste; `--fila` de ensaio para a prova no Open e no privado.
- 2026-11-29 — Release: `v2.31.0` (minor: comando novo), tag posta à mão no commit; revisão rodadas 2 e 3 (R1 e R2
  aplicados; dois N1 rebatidos, o da rodada 3 por medição de fuso). O CI do Windows caiu num `print` de teste (▶ em
  cp1252) e a Release não saiu; com o OK do Roberto, `v2.31.1` com o conserto de 1 linha e a revisão dispensada; a
  fatia 13 estourou o tempo (lentidão do runner) e passou ao repetir os jobs que falharam; Release conferida.

## Prompt de retomada

```text
F33 S1 publicada na v2.31.1 (sdd-open; a v2.31.0 ficou sem Release). Leia sdd/handoffs/HANDOFF_F33_ROADMAP.md, seção Falta, item 1 (a S2),
e sdd/features/BRAINSTORM_F33_ROADMAP.md (D3, D7, D9, G3). Abra a S2 como fatia nova da F33 (DEFINE próprio),
na worktree ~/rdd-worktrees/sdd-open-f33-roadmap ou numa nova pela sdd-new-session.
```
