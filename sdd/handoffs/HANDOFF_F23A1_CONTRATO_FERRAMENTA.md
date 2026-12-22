# HANDOFF: F23A1 contrato de ferramenta

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_F23A1_CONTRATO_FERRAMENTA.md`), não na memória de nenhum agente.
> Faz parte da F23 (`HANDOFF_F23_ECONOMIA_MENSURAVEL.md`), Grupo A: IA confiável.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F23A1_CONTRATO_FERRAMENTA |
| **Objetivo** | Quando o produto do aluno dá ferramentas à IA, o DESIGN declara o contrato de cada uma (efeito, se desfaz, alternativa só de leitura, confirmação humana, argumentos com efeito fora, quem a usa), o lint recusa contrato vazio ou incoerente e a Build lê o contrato antes de ligar a ferramenta. |
| **Status** | 🚢 slice S1 publicada em `v2.45.0` (`main` = `23bf299`), 2026-12-06; o Grupo A da F23 termina aqui (Roberto, 2026-12-21: A3 e A4 não serão feitas; as frentes de eval cobrem) |
| **Última sessão** | 2026-12-06 |
| **Branch / pasta** | `f23a-ia-confiavel` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f23a-ia-confiavel` |
| **Artefatos** | `sdd/features/{DEFINE,DESIGN}_F23A1_CONTRATO_FERRAMENTA.md` · `sdd/reports/BUILD_REPORT_F23A1_CONTRATO_FERRAMENTA.md` · `sdd/reviews/LEDGER_REVISAO_F23A1_CONTRATO_FERRAMENTA.md` · `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/` · `sdd/releases/F23A1_CONTRATO_FERRAMENTA/s1_v2.45.0.yaml` |
| **Verify Gate** | 🟢 0 em `0b2a118` (3.792 testes, 15 pulados, `--strict`) — `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md`; no pouso sobre a `main`, 543 testes tocados verdes |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-06 · s1 · 2.45.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.45.0 no commit) · trilha completa · 23bf299
<!-- publicado:fim -->

## Feito

- Tipo `ferramenta` no inventário de prompts e bloco `#### Ferramenta N:` com 6 campos, conferido por `python3 sdd/bin/design-lint.py` — prova: `tests/test_design_lint.py` (classe `Ferramentas`) e `tests/test_f23a1_ferramenta.py`.
- A frase "a confirmação é do código, não do prompt" nas 11 superfícies de texto, modo normal e modo web, com mutante por frase — prova: `python3 -B -m unittest test_f23a1_ferramenta` em `tests/`.
- DESIGNs existentes saem do lint como saíam antes — prova: `test_designs_de_features_saem_como_saiam_antes_da_frente`.

## Falta

1. ~~🐛~~ feito em 2026-12-21 (branch `f23a2-conferir-e-medir`, `ddd57129`): `sdd-build/web/references/llm-prompt-gate.md:63` cita `sdd-design/web/references/llm-prompts.md`; no starter a pasta `web/` não existe, então o caminho certo lá é `sdd-design/references/llm-prompts.md`. Reescrever sem caminho ou criar uma troca em `scripts/starter/trocas/`. **Conserte antes da 10ª geração do starter.**
2. ~~🐛~~ feito em 2026-12-21 (`ddd57129`): `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:82` cita `design-lint.py`, que o starter não tem; acrescentar uma troca em `scripts/starter/trocas/_moldes/LLM_PROMPTS_DESIGN.md` (a linha 6 já tem). **Conserte antes da 10ª geração do starter.**
3. 🐛 `{0, 1, 2}` em "Argumentos com efeito externo" é lido como molde (falso positivo do lint); contorno: escrever "0, 1 ou 2".
4. ✨ `sdd/templates/fragments/LLM_PROMPTS_BUILD_REPORT.md:16,19,32` ainda dizem `Tipo (one-shot · loop)` e não têm exemplo de linha `ferramenta`; `WORKER_BRIEF.md:53` só nomeia `one-shot` e `loop`.
5. ✨ O starter fala `tool`, `LP-nnn` e rótulos em inglês (Effect, Reversible?, …); as skills construtoras citam `Tipo=ferramenta` e `#### Ferramenta N:` em português.
6. **10ª geração do starter**: não autorizada; é decisão do Roberto, depois dos itens 1 e 2.
7. ~~Fatia F23A2_CONFERIR_E_MEDIR~~ — não será feita (Roberto, 2026-12-21): as frentes de eval (F90) cobrem a medição; a A3 e a planilha sem terminal só entram lá, se necessário.
8. **Curadoria: na fila** (`sdd/curadoria/fila/F23A1_CONTRATO_FERRAMENTA/20261206T235918Z`): 8 deltas, 1 candidato (nunca use `git add -f` em pasta: levou 2 `.pyc` ao commit e custou uma rodada do gate); o lote da `sdd-playbook` julga.

## Definition of Done

- [x] Contrato de ferramenta declarado, conferido pelo lint e lido pela Build (9 ATs com log antes/depois).
- [x] Revisão externa com ledger e `--conferir` CONFERE (6 rodadas, uma além do teto, com OK do Roberto).
- [x] Verify Gate `--strict` verde e release `v2.45.0`.

## ⛔ Landmines desta feature

- `git add -f` em pasta arrasta `.pyc` ignorados e derruba o G3 do `publish-gate`: adicione por caminho exato e confira `git ls-files | grep -c '\.pyc'`.
- `--cmd` de sabotagem com pipe esconde o exit e dá falso vermelho: sem `| tail`.
- Uma regex de "não se aplica" solta casa "Na tela…": `NA` sozinho não vale.

## Casos e testes em aberto

- `{0, 1, 2}` (item 3 de Falta). Nenhum teste vermelho.

## Eventos

- 2026-12-06 — a revisão passou do teto de 3 rodadas; o Roberto escolheu mais 1 revisão sobre o código final e publicar, sem mais código.
- 2026-12-06 — release `v2.45.0` publicada com push autorizado de antemão (veredito CONCERNS, só avisos conhecidos).

## Recomendações

- Faça os itens 1 e 2 de Falta no começo da F23A2: são duas linhas de texto e destravam a geração do starter.

## Veredito

CONCERNS: o código e os testes estão verdes; os avisos são o falso positivo adiado e as lacunas de texto do starter.

## Prompt de retomada

```text
Leia sdd/handoffs/HANDOFF_F23A1_CONTRATO_FERRAMENTA.md e sdd/handoffs/SESSION_PROMPT_F23A_IA_CONFIAVEL.md.
O S1 (contrato de ferramenta) está publicado em v2.45.0. Faça os itens 1 e 2 de Falta (texto do starter) e
siga com a F23A2_CONFERIR_E_MEDIR (A3 e A4). A 10ª geração do starter e qualquer gasto pago acima de US$ 20
nominais dependem de pergunta ao Roberto.
```
