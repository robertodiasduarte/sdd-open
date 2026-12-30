# HANDOFF: Eval dos revisores externos (F106)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Código** | F106 |
| **Objetivo** | medir, num conjunto fixo de casos públicos, os modelos que podem ocupar cada papel da revisão externa, e recomendar a cadeia; a troca de modelo só acontece com o OK da pessoa |
| **Status** | 🚢 s1 (o programa e o piloto de 12 casos) publicada na main em 2026-12-30. Faltam a s2, a s3 e a s4 |
| **Última sessão** | 2026-12-30 |
| **Branch / pasta** | `sdd-eval-review` · worktree `sdd-open-f106-sdd-eval-review` |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md` · `sdd/features/DEFINE_SDD_EVAL_REVIEW.md` · `sdd/features/DESIGN_SDD_EVAL_REVIEW.md` · `scripts/prova_revisor.py` · `tests/test_f106_prova_revisor.py` · `sdd/evals/SDD_EVAL_REVIEW/` · `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW.md` · `sdd/reports/BUILD_REPORT_SDD_EVAL_REVIEW.md` |
| **Verify Gate** | verde em 2026-12-30, com 55 testes, depois da junção com a main (`sdd/reports/evidence/SDD_EVAL_REVIEW/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-30 · s1 · parcial · CONCERNS · deploy no-op · trilha completa · 63fe8f45
<!-- publicado:fim -->

## Falta

1. ✨ **s2, os outros 28 casos e a recomendação do revisor.** Critérios nesta ordem: formato válido, mínimo de defeitos graves achados e, por último, custo. "Sem diferença comprovada" é resposta válida. Antes de rodar, decidir com o Roberto o teto do gpt-6.1-sol, que nos 40 casos pode passar dos US$ 10 por modelo.
2. 🐛 **Duas travas da prova dos casos, na s2, antes dos casos novos** (achados R1 e R2 da última revisão): escolher o teste da prova pelo nome exato, e recusar caso limpo que traga o campo `teste` preenchido. Os 12 casos de hoje não são atingidos.
3. ✨ **s3, a prova do auditor e do desempate**, com os achados já rebatidos no histórico. Nela entra também a medida do leitor da folha, que hoje é um agente sem ninguém técnico conferindo.
4. ✨ **s4, a skill com conversa guiada**, que grava a escolha só com o OK da pessoa.
5. ✨ **Frente própria, depois da medida:** exigir um revisor aprovado em mudança de risco (decisão do Roberto no Brainstorm). Ainda não está na fila.

Curadoria: na fila (`sdd/curadoria/fila/SDD_EVAL_REVIEW/`).

## Definition of Done

- [x] Formato dos casos, programa e 12 casos provados
- [x] Piloto pago com 2 modelos, dentro do teto
- [x] Regra de correção refeita: ponto só com a leitura
- [x] s1 publicada em 2026-12-30
- [ ] s2, s3 e s4 publicadas

## Veredito

CONCERNS. O placar do piloto não escolhe modelo: são só 10 defeitos. A última versão do Design foi lida junto com o código, sem revisão só dela. A revisão do código foi dispensada depois da junção com a main, com o OK do Roberto, porque as linhas da frente não mudaram.

## ⛔ Landmines desta feature

- Nenhum revisor configurado muda sem o OK do Roberto.
- O programa não dá ponto sozinho. Achado perto do defeito não é acerto: no piloto, 23 dos 60 eram outro defeito.
- Quem lê a folha é um agente que abre só a folha, nunca a `chave.json`, e escreve o motivo de cada resposta. O Roberto não julga achado de código; a ele vão só os casos de fronteira, como pergunta simples.
- Mudar um caso muda a versão do conjunto, e notas de conjuntos diferentes não se comparam.
- As respostas dos modelos (`sdd/evals/SDD_EVAL_REVIEW/runs/`) ficam fora do git, só no computador de quem rodou. A pasta some junto com a worktree: copie o `runs/piloto/` antes de apagá-la, se quiser reaproveitar as respostas.
- Nenhum número nem material de projeto privado entra nos casos ou nos documentos.
- Sequência de 11 ou mais algarismos em arquivo versionado reprova a trava do pacote.

## Casos e testes em aberto

- Piloto, conjunto `80f499f40678`: gpt-6.1-sol com 7 de 10 e glm-5.3-flash com 5 de 10; nos 2 casos limpos, 19 e 15 achados. Gasto: US$ 3,38.
- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.

## Eventos

- 2026-12-29 — Brainstorm fechado e pipeline autônomo até a publicação (OK do Roberto). Piloto pago autorizado até US$ 8.
- 2026-12-29 — O piloto reprovou a regra de correção (8 de 10 na amostra). O Roberto avisou que não julga achado de código e mandou consertar antes de publicar.
- 2026-12-30 — Regra nova no ar, 193 itens lidos às cegas por 2 agentes, e s1 publicada na main sem versão nova do pacote (OK do Roberto).

---

## Prompt de retomada

```text
Retomar a feature SDD_EVAL_REVIEW (F106, a medida dos modelos que fazem a revisão externa) no SDD Open. Responda em português.

Contexto: a s1 está na main desde 2026-12-30: o programa scripts/prova_revisor.py, 12 casos provados e um piloto com 2 modelos. O piloto não escolhe modelo. A s2 completa os 40 casos e recomenda o revisor.
Pasta: a worktree sdd-open-f106-sdd-eval-review · branch sdd-eval-review. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_EVAL_REVIEW.md, sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md, sdd/features/DEFINE_SDD_EVAL_REVIEW.md, sdd/features/DESIGN_SDD_EVAL_REVIEW.md e sdd/evals/SDD_EVAL_REVIEW/README.md.

Setup:
1. git fetch origin && git status -sb
2. git merge origin/main
3. python3 -B scripts/prova_revisor.py casos --provar (os 12 casos têm de passar)

Tarefas:
1. /sdd-define da s2: 30 defeitos (15 reais, 15 plantados) e 10 limpos, 3 passadas, nota por origem só como alerta.
2. Começar pelas duas travas: teste da prova escolhido pelo nome exato; caso limpo com o campo teste preenchido é recusado.
3. Decidir com o Roberto o teto do gpt-6.1-sol nos 40 casos, com a estimativa na tela, antes de qualquer chamada paga.

Não faça: trocar revisor configurado, gastar, push ou Release sem o OK do Roberto; pedir a ele que julgue achado de código; pôr gabarito no pedido ao modelo; usar material de projeto privado.
Verify Gate: bash sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_EVAL_REVIEW.md saiu 0 em 2026-12-30.
No fim: /sdd-release.
```

---

## Histórico de slices

### s1 (programa e piloto de 12 casos) — 2026-12-30

- Quatro subcomandos: provar os casos, rodar com teto e retomada, montar a folha às cegas e calcular o placar.
- Seis rodadas de revisão do código e quatro do Design; o detalhe está no ledger da revisão.
