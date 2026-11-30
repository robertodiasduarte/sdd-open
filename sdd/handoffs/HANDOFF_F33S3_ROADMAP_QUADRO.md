# HANDOFF: F33 S3 — o quadro e a ligação com fora

> Ficha da fatia S3 da frente F33 (feature com id próprio). A ficha da frente é `sdd/handoffs/HANDOFF_F33_ROADMAP.md`,
> que aponta para cá: o `ficha-publicado.py` lê os ledgers de uma feature só.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F33S3_ROADMAP_QUADRO (frente F33, `slice_id: s3`) |
| **Objetivo** | `roadmap.sh quadro` (Depois · Próximo · Em andamento · Publicado), `--json` no `estado` e no `quadro`, a chave `apetite`, a fase da fatia aberta numa branch nova, e o `roadmap-publicar.sh` com o slot `roadmap.publicar_cmd` chamado no fim da `sdd-new-session`, da `sdd-release` e da `sdd-handoff` |
| **Status** | ✅ publicada na **`v2.33.1`** (2026-11-30, `c5ecc56`; Release conferida: `shasum -c` OK, `VERSION` = `v2.33.1`; CI verde); a tag `v2.33.0` (`93b47cd`) ficou sem Release; fecha o Anexo B da F33 |
| **Última sessão** | 2026-11-29 |
| **Branch / pasta** | `f33-s3-roadmap` em `~/rdd-worktrees/sdd-open-f33-s3-roadmap` (publicada por commit único na `main`) |
| **Artefatos** | `sdd/archive/F33S3_ROADMAP_QUADRO/` (BRAINSTORM, DEFINE 1.1, DESIGN 1.1, BUILD_REPORT, GOVERNANCA_REVIEW, LEDGER_REVISAO) · `sdd/releases/F33S3_ROADMAP_QUADRO/s3_v2.33.0.yaml` · evidência em `sdd/reports/evidence/F33S3_ROADMAP_QUADRO/` |
| **Verify Gate** | 🟢 0 com `--strict` em `10daba9` (3.164 testes, 6 pulados; `GATE-v2.33.1.log`); antes, verde em `ba0a0ae` (`GATE.log`) e vermelho na 1ª passada por 1 teste de estilo (`GATE-1-vermelho.log`) |
| **Veredito da release** | 🟡 CONCERNS (avisos em "Falta") |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-30 · s3 · 2.33.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.33.1 posta à mão no commit) · trilha completa · c5ecc56
- 2026-11-29 · s3 · 2.33.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.33.0 posta à mão no commit) · trilha completa · 93b47cd
<!-- publicado:fim -->

## Falta

1. ✨ **Encerrar a frente F33** na fila (`roadmap-gravar.sh encerrar F33 --motivo …`, com o OK do Roberto) e fechar a
   worktree `f33-s3-roadmap`; depois o `proximo` aponta a F34.
2. ✨ `README.md` e `README.pt-BR.md` ainda listam só `estado`, `proximo` e `lint`: acrescentar `quadro`, `--json` e o
   publicador (o `docs/fronts-queue.md` já tem). Ficou fora para não invalidar a revisão conferida.
3. ⚠️ A tag `v2.33.0` ficou sem Release: a fatia 13 do CI do Windows reprovou 1 teste que comparava a pasta onde o
   comando roda em duas grafias (`CI-v2.33.0-windows13.log`); conserto só no teste, na `v2.33.1`. Lição (candidato ao
   playbook): teste que compara caminho usa o `caminho_neutro` de `tests/apoio.py`, nunca `realpath` do `pwd` do Git Bash.
4. ⚠️ A revisão exclui `sdd/reviews` do diff, mas não `sdd/archive`: registrar uma rodada no ledger da revisão já
   arquivado muda o diff revisado e pede rodada nova (custou a rodada 5). Candidato ao playbook: registre a rodada antes
   de arquivar, ou no ledger da release.
5. ⚠️ No Windows, o teto do publicador mata só o `bash`, não o grupo de processos (A-001 do DEFINE); o CI do Windows
   roda o teste sem a conferência do filho morto.
6. ⚠️ A worktree recém-aberta, antes do 1º commit, ainda mostra a ação antiga no `proximo` (e no 1º quadro publicado
   pela `sdd-new-session`); com a feature nova gravada na fila pela abertura, já dá Brainstorm (revisão D2, item 4).
7. ⚠️ Revisão externa: o revisor deepseek não achou nada em 3 de 6 rodadas e deu 1 achado refutado em 2 delas (3 e 4); os achados
   vieram do auditor `claude` (3) e das revisões em contexto fresco que executam casos (DESIGN 13, código 6), do mesmo
   vendor da sessão.
8. ⚠️ Avaliador N.A. (1 camada); lint, drift, landmines, smoke e testes do diff pulados (o Open não tem
   `sdd/config.yaml`); complexidade e duplicação não medidas (`lizard` e `jscpd` ausentes).
9. 🧹 A fila de curadoria passou de 5 publicações: rodar o lote da `sdd-playbook` quando quiser.
10. Custo das revisões: US$ 0,46 na OpenRouter (6 rodadas; saldo de US$ 10,08 para US$ 9,62) e o auditor `claude` pela
   assinatura (US$ 5,15 nominal).

Curadoria: na fila (`sdd/curadoria/fila/F33S3_ROADMAP_QUADRO/20261130T015846Z`, 12 deltas, 1 candidato).

## Eventos

- 2026-11-29 — Abertura: a feature entrou na linha da F33 da fila (`6c989f7`, com o OK do Roberto); o achado da
  abertura (worktree nova com "Release · /sdd-new-session") virou o AT-009.
- 2026-11-29 — Brainstorm: o Roberto decidiu o K7 (chave `apetite` no formato 1) e recarregou a OpenRouter; o resto
  pela evidência: quadro em seções verticais, um JSON para os dois comandos, publicador próprio (não o `slot.sh`, não o
  `roadmap.sh`), conserto da fatia aberta no leitor.
- 2026-11-29 — Define: 10 ATs; governança REVISADO, 0 lacunas, G16 da 2ª camada aplicado (o publicador nunca mostra o
  comando nem a saída); segurança S1 aplicado; desempenho N.A.
- 2026-11-29 — Design: revisão D1 paga (2 achados do auditor) e D2 em contexto fresco (13, provados em repositórios
  reais); DESIGN 1.1 com a Decision 5 em 6 guardas.
- 2026-11-29 — Build: testes antes do código, 5 sabotagens pegas; revisão do código paga (rodadas 1 a 3: 1 achado
  aplicado, 1 refutado) e fresca (6 defeitos, todos com teste); 1º gate vermelho por estilo, 2º verde.
- 2026-11-29 — Release: `v2.33.0` (minor), commit único e tag no mesmo push atômico, com o push autorizado antes pelo
  Roberto ("quando tudo ok"). O CI do Windows reprovou 1 teste (grafia de caminho) e a tag ficou sem Release.
- 2026-11-30 — Release `v2.33.1`: conserto só no teste, gate verde, rodadas 4 (1 achado refutado) e 5 (sem achados);
  CI verde e Release conferida, dentro da mesma autorização de push.

## Prompt de retomada

```text
F33 S3 publicada na v2.33.0 (sdd-open). Leia sdd/handoffs/HANDOFF_F33S3_ROADMAP_QUADRO.md (Falta) e
sdd/handoffs/HANDOFF_F33_ROADMAP.md. Próximo, na main e fora de release:
1. bash sdd/bin/roadmap-gravar.sh encerrar F33 --motivo "Anexo B entregue: S1 v2.31.1, S2 v2.32.0, S3 v2.33.0"
   (sem --push), mostrar ao Roberto, pedir o OK e repetir com --push;
2. fechar a worktree, de fora dela: git worktree remove ~/rdd-worktrees/sdd-open-f33-s3-roadmap e
   git branch -D f33-s3-roadmap;
3. bash sdd/bin/roadmap.sh proximo (a F34 Investigação da frente).
```
