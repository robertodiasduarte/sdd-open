# HANDOFF: UPGRADE_PROJETO_ATRASADO (frente F73, projeto atrasado chega à versão atual)

> Estado em 2026-12-14. Pipeline autônomo do anexo `sdd/anexos/F73/prompt-pipeline.md`. Nada publicado, nada
> enviado para a `main` além das 3 propostas de decisão (DEC-2 a DEC-4), pelo gravador da fila, como o prompt manda.

## Onde estamos

| Fase | Estado | Artefato |
|---|---|---|
| 1 Brainstorm | ✅ | `sdd/features/BRAINSTORM_UPGRADE_PROJETO_ATRASADO.md` |
| 2 Define | ✅ gate `--print` 0 · sem NEEDS CLARIFICATION · governança REVISADO, 0 lacunas | `sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md`, `sdd/reviews/GOVERNANCA_REVIEW_UPGRADE_PROJETO_ATRASADO.md` |
| 3 Drive | ▶️ rodada 1/3 · DESIGN gravado e commitado · **ação atual: `REVISAO_DESIGN`** (revisor fresco despachado) | `sdd/features/DESIGN_UPGRADE_PROJETO_ATRASADO.md` |
| 4 Ensaio na RDD | ⬜ | `sdd/reports/evidence/F73/ENSAIO_RDD.md` (a fazer) |
| 5 Parada | ⬜ | resumo da seção 6 do prompt |

## O que já se sabe (medido)

- O salto já funciona hoje: projeto instalado pela tag v2.47.2 + 1 edição → `upgrade` desta branch em ~5 s:
  269 iguais, 26 novos, 54 trocados, edição preservada, registro na versão nova, 0 commits. Antes: `decisao` dizia
  `verbo desconhecido`; depois, responde ao uso.
- Nenhum arquivo saiu do `MANIFEST.txt` desde a v2.47.2: não há migração que dependa de ordem.
- A "última publicada" é a tag na ponta da branch `publicada` (v2.55.1); esta branch (v2.55.1-31) conta como em dia.

## O que falta construir (manifest do DESIGN, 11 arquivos)

1. `bin/sdd-open.sh` — `pacote_em_dia`: `upgrade` e `init` de pacote atrasado param com exit 64 antes de escrever
2. `sdd/bin/roadmap.sh` — `decisoes --na-ficha [<ID>]` (só leitura)
3. `.agents/skills/sdd-roadmap/SKILL.md` — modo "Decisões que estão nas fichas", versão 1.8.0 → 1.9.0
4–5. `docs/pt-BR/fronts-queue.md`, `docs/fronts-queue.md` — linha do `--na-ficha`
6–7. `docs/pt-BR/atualize-seu-sdd-open.md`, `docs/update-your-sdd-open.md` — página + texto pronto para os alunos
8–9. `docs/pt-BR/upgrade.md`, `docs/upgrade.md` — seção "Pacote atrasado" e link
10. `tests/test_f73_upgrade_atrasado.py` — AT-001 a AT-008 (salto da tag v2.47.2 no CI)
11. `MANIFEST.txt`

## Decisões

- Gravadas na fila como **proposta por agente** (confirme com `bash sdd/bin/roadmap-gravar.sh decisao F73 --confirma DEC-n --por Roberto --push`):
  - DEC-2 salto de uma vez só · DEC-3 decisões das fichas = receita da `sdd-roadmap` + leitor · DEC-4 aviso = página + texto pronto, envio fora da frente
- Decidi sozinho (rotina, no recibo dos documentos): a parada do pacote atrasado vale também para o `init`; sem rede
  ou com `SDD_OPEN_CHECK_UPDATES=0`, segue como hoje (nenhuma flag nova); teste fixo na tag v2.47.2; G14 da
  governança aplicado (o `--por` da receita leva o primeiro nome ou o papel).

## Perguntas críticas até aqui

Nenhuma parada D1–D5 apareceu. A única que sempre resta: **D1 — posso publicar pela `sdd-release`?** (só depois do
drive verde e do ensaio da RDD).

## Prompt de retomada (cole numa sessão nova, aberta nesta pasta)

```text
Frente F73 (projeto atrasado chega à versão atual), pasta ~/rdd-worktrees/sdd-open-f73-upgrade-projeto-atrasado,
branch f73-upgrade-projeto-atrasado. Confira com pwd. Leia sdd/handoffs/HANDOFF_UPGRADE_PROJETO_ATRASADO.md e
sdd/anexos/F73/prompt-pipeline.md e continue o pipeline de onde parou, pela régua de decisão do prompt:
bash sdd/bin/sdd-drive.sh --resume sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md e faça só a ação que ele
mandar (se for REVISAO_DESIGN e o Advisor Ledger do DESIGN já tiver linhas, chame proximo). Depois do drive verde,
faça o ensaio da seção 4 (cópia descartável da RDD, só contagens em sdd/reports/evidence/F73/ENSAIO_RDD.md) e pare
no resumo da seção 6. Não publique.
```
