# HANDOFF: UPGRADE_PROJETO_ATRASADO

> Ficha da feature, 1 arquivo por feature. Frente F73 da fila (projeto atrasado chega à versão atual).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | UPGRADE_PROJETO_ATRASADO |
| **Objetivo** | Um projeto instalado a partir da v2.47 chega à versão atual num upgrade só, sem perder o que a pessoa editou, e as decisões escritas nas fichas passam para o registro datado. |
| **Status** | ✅ publicada em `v2.58.0` (SHA `a36b017f`), 2026-12-15; testes do GitHub verdes nos três workflows e Release no ar. Falta o upgrade de verdade da RDD (item 1 de Falta). |
| **Última sessão** | 2026-12-15 |
| **Branch / pasta** | `f73-upgrade-projeto-atrasado` · `~/rdd-worktrees/sdd-open-f73-upgrade-projeto-atrasado` |
| **Artefatos** | `sdd/archive/UPGRADE_PROJETO_ATRASADO/` · `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/` · `sdd/releases/UPGRADE_PROJETO_ATRASADO/s1_v2.58.0.yaml` |
| **Verify Gate** | 🟢 0 em `5f4ae85c` (`--strict`; suíte inteira, 4232 testes, 11 pulados) — `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/GATE.log` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-15 · s1 · 2.58.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.58.0 no mesmo commit) · trilha completa · a36b017f
<!-- publicado:fim -->

## Feito

- Um teste monta a cada push um projeto da v2.47.2 e salta para a versão da árvore: troca o que não foi editado, preserva o editado com o `.novo` e o `.diff` ao lado, não faz commit, e o `decisao` passa a responder (AT-001 a AT-003).
- O `upgrade` e o `init` param com 64, antes de escrever, quando o pacote está atrás da última publicada, com o conserto para clone e para pasta baixada; sem rede ou com a checagem desligada, seguem (AT-004, AT-005).
- `roadmap.sh decisoes --na-ficha [<ID>]` lista as decisões escritas nas fichas, só lendo; a `sdd-roadmap` 1.10.0 tem a receita para gravá-las uma por vez, com OK (AT-006, AT-007).
- Páginas `docs/pt-BR/atualize-seu-sdd-open.md` e `docs/update-your-sdd-open.md`, com o texto pronto para os alunos (AT-008).
- Ensaio numa cópia descartável da RDD: passou; o relatório ficou fora do Open (DEC-5).

## Falta

1. ✨ **Upgrade de verdade da RDD**, em outra sessão, numa worktree da RDD: o prompt está no fim de `sdd/archive/UPGRADE_PROJETO_ATRASADO/BUILD_REPORT_UPGRADE_PROJETO_ATRASADO.md`.
2. ✨ **Aviso aos alunos**: o texto pronto está na página nova; o envio é do Roberto.
3. **Confirmar as 3 propostas do agente** (DEC-2, DEC-3, DEC-4): `bash sdd/bin/roadmap-gravar.sh decisao F73 --confirma DEC-<n> --por Roberto --push`.
4. 🐛 `tests/test_f62_decisao.py:22` e `tests/test_f62_fatia.py:26` guardam a data de hoje ao carregar: a suíte que atravessa a meia-noite reprova 12 testes. Calcular a data na hora da conferência, ou fixá-la no comando.
5. ✨ No `--na-ficha`, um bloco de código dentro de `## Decisões` vira um item; a pessoa o recusa na receita.
6. ✨ O `init` consulta a versão publicada duas vezes (a checagem nova e o `doctor` do fim): sem rede, até 5 s a mais.
7. ✨ Os quickstarts e o guia do aluno não citam a parada do pacote atrasado; a mensagem dela traz o conserto.
8. Lint, landmines, drift, testes do diff e smokes pulados: o repositório do pacote não tem `sdd/config.yaml`; a suíte inteira rodou à parte.
9. **Curadoria: na fila** (`sdd/curadoria/fila/UPGRADE_PROJETO_ATRASADO/20261215T043135Z`): 12 deltas, 2 promoções, 0 candidatos; o lote da `sdd-playbook` julga.

Veredito 0d: 🟡 CONCERNS (itens 4 a 8); nada WAIVED.

## ⛔ Landmines desta feature

- Suíte longa: tampa aberta, na tomada, sob `caffeinate`, e sem atravessar a meia-noite (item 4 de Falta).
- Se o arquivo editado no projeto for o próprio `sdd/bin/roadmap.sh`, o `decisoes` só existe depois de mesclar o `.novo`.

## Prompt de retomada

```text
A F73 está publicada (v2.58.0). Leia sdd/handoffs/HANDOFF_UPGRADE_PROJETO_ATRASADO.md. O que falta no sdd-open são os itens 3 a 7 de
"Falta"; o upgrade da RDD (item 1) é outra sessão, numa worktree da RDD, com o prompt do fim do BUILD_REPORT arquivado.
```

## Eventos

- 2026-12-14 — avaliador, ciclo 1: NEEDS_WORK (a main tinha avançado para a v2.57.0); merge e `sdd-roadmap` 1.10.0; ciclo 2: PASS.
- 2026-12-14 — DEC-6 (Roberto): AT-001 a AT-003 viraram non-regression, porque o salto já funcionava.
- 2026-12-14 — revisão externa, 3 rodadas: 3 achados aplicados com teste, 3 rebatidos com prova.
- 2026-12-15 — um Verify Gate vermelho por atravessar a meia-noite; refeito inteiro, verde.
