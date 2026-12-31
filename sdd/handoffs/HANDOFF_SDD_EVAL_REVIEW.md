# HANDOFF: Eval dos revisores externos (F106)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Código** | F106 |
| **Objetivo** | medir, num conjunto fixo de casos públicos, os modelos que podem ocupar cada papel da revisão externa, e recomendar a cadeia; a troca de modelo só acontece com o OK da pessoa |
| **Status** | 🚢 s1 (o programa e o piloto) e s2 (os 40 casos e a recomendação do revisor) publicadas na main em 2026-12-30. Faltam a s3 e a s4 |
| **Última sessão** | 2026-12-30 |
| **Branch / pasta** | `sdd-eval-review` · worktree `sdd-open-f106-sdd-eval-review` |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md` · `sdd/features/DEFINE_SDD_EVAL_REVIEW.md` · `sdd/features/DESIGN_SDD_EVAL_REVIEW.md` · `scripts/prova_revisor.py` · `tests/test_f106_prova_revisor.py` · `sdd/evals/SDD_EVAL_REVIEW/` · `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW.md` · `sdd/reports/BUILD_REPORT_SDD_EVAL_REVIEW.md` · da s2: `DEFINE_`, `DESIGN_`, `LEDGER_REVISAO_` e `BUILD_REPORT_SDD_EVAL_REVIEW_s2.md`, `tests/test_f106_s2_recomendacao.py` e `sdd/reports/evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md` |
| **Verify Gate** | verde em 2026-12-30, com 99 testes das duas fatias, depois da junção com a main (`sdd/reports/evidence/SDD_EVAL_REVIEW_s2/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-30 · s2 · parcial · CONCERNS · deploy no-op · trilha completa · 2ee40bd2
- 2026-12-30 · s1 · parcial · CONCERNS · deploy no-op · trilha completa · 63fe8f45
<!-- publicado:fim -->

## Falta

1. ✨ **Decisão do Roberto: a reserva do revisor.** Hoje é o glm-5.3-flash, que falhou em 14 de 120 chamadas e foi eliminado pela regra. O deepseek-v4.1-flash falhou em 1, mas também ficou abaixo do mínimo de graves (12 de 26). Nada muda sem o OK dele.
2. ✨ **s3, a prova do auditor e do desempate**, com os achados já rebatidos no histórico. Nela entra também a medida do leitor da folha, que hoje é um agente sem ninguém técnico conferindo.
3. 🐛 **Na s3, a frase da recomendação** diz "custou" sem o "até" quando falta o valor cobrado de alguma chamada (achado R1 da rodada 5). A tabela do placar já diz "até"; a medida1 não foi atingida.
4. ✨ **s4, a skill com conversa guiada**, que grava a escolha só com o OK da pessoa.
5. ✨ **Frente própria, depois da medida:** exigir um revisor aprovado em mudança de risco (decisão do Roberto no Brainstorm). Ainda não está na fila.
6. 🐛 **Falso alarme da F80:** o detector de dado pessoal (`limpeza.py`) toma por CNPJ de letras uma frase comum em minúsculas. Aconteceu com uma frase do DEFINE da s2, que foi reescrita; o detector segue igual.
7. ✨ **Preço do claude-opus-5-6** falta em `sdd/precos/`: o custo da sessão sai `n/d`.

Curadoria: na fila (`sdd/curadoria/fila/SDD_EVAL_REVIEW/` e `sdd/curadoria/fila/SDD_EVAL_REVIEW_s2/`).

## Definition of Done

- [x] Formato dos casos, programa e 12 casos provados
- [x] Piloto pago com 2 modelos, dentro do teto
- [x] Regra de correção refeita: ponto só com a leitura
- [x] s1 publicada em 2026-12-30
- [x] 40 casos provados, medida de 3 modelos e recomendação do revisor
- [x] s2 publicada em 2026-12-30
- [ ] s3 e s4 publicadas

## Veredito

CONCERNS. A recomendação é o gpt-6.1-sol (20 de 30 defeitos), o modelo que o codex já usa. A vantagem vem dos casos reais, achados na época por codex e claude; nos plantados os três modelos ficam perto. A diferença para o deepseek-v4.1-flash não é comprovada. Nos dois Designs, a última versão foi lida junto com o código, sem revisão só dela, por decisão do Roberto. A revisão final do código da s2, pelo codex, não teve achado grave que proceda.

## ⛔ Landmines desta feature

- Nenhum revisor configurado muda sem o OK do Roberto.
- O programa não dá ponto sozinho. Achado perto do defeito não é acerto: no piloto, 23 dos 60 eram outro defeito.
- Quem lê a folha é um agente que abre só a folha, nunca a `chave.json`, e escreve o motivo de cada resposta. O Roberto não julga achado de código; a ele vão só os casos de fronteira, como pergunta simples.
- Mudar um caso muda a versão do conjunto, e notas de conjuntos diferentes não se comparam.
- As respostas dos modelos (`sdd/evals/SDD_EVAL_REVIEW/runs/`) ficam fora do git, só no computador de quem rodou. A pasta some junto com a worktree: há cópia do `piloto` e da `medida1` em `~/rdd-worktrees/_respostas-f106/`.
- Nenhum número nem material de projeto privado entra nos casos ou nos documentos.
- Revisão externa: usar o codex (`--reviewer codex`), com o auditor deepseek-v4-flash. Se o codex falhar por cota, parar e avisar o Roberto antes de usar modelo pago.
- Se a medida parar por falta de crédito, o mesmo comando retoma sem repetir chamada paga.
- Sequência de 11 ou mais algarismos em arquivo versionado reprova a trava do pacote.

## Casos e testes em aberto

- Medida1, conjunto `4769f0e0a385`: gpt-6.1-sol 20 de 30, deepseek-v4.1-flash 14, glm-5.3-flash 13; 9 defeitos não foram achados por nenhum. Gasto: US$ 14,89.
- Piloto, conjunto `80f499f40678`: gpt-6.1-sol com 7 de 10 e glm-5.3-flash com 5 de 10; nos 2 casos limpos, 19 e 15 achados. Gasto: US$ 3,38.
- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.

## Eventos

- 2026-12-29 — Brainstorm fechado e pipeline autônomo até a publicação (OK do Roberto). Piloto pago autorizado até US$ 8.
- 2026-12-29 — O piloto reprovou a regra de correção (8 de 10 na amostra). O Roberto avisou que não julga achado de código e mandou consertar antes de publicar.
- 2026-12-30 — Regra nova no ar, 193 itens lidos às cegas por 2 agentes, e s1 publicada na main sem versão nova do pacote (OK do Roberto).
- 2026-12-30 — s2: regra "até 3 defeitos a menos" e três modelos, escolha do Roberto. Medida paga, parada uma vez por falta de crédito e retomada. 703 achados lidos às cegas por 8 agentes. s2 publicada na main sem versão nova do pacote (OK do Roberto).

---

## Prompt de retomada

```text
Retomar a feature SDD_EVAL_REVIEW (F106, a medida dos modelos que fazem a revisão externa) no SDD Open. Responda em português.

Contexto: a s1 e a s2 estão na main desde 2026-12-30: o programa scripts/prova_revisor.py, 40 casos provados e a medida de 3 modelos. A regra recomendou o gpt-6.1-sol, o modelo que o codex já usa. A s3 mede o auditor, o desempate e o agente que lê a folha.
Pasta: a worktree sdd-open-f106-sdd-eval-review · branch sdd-eval-review. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_EVAL_REVIEW.md, sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md, sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md, sdd/features/DESIGN_SDD_EVAL_REVIEW_s2.md, sdd/reports/evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md e sdd/evals/SDD_EVAL_REVIEW/README.md.

Setup:
1. git fetch origin && git status -sb
2. git merge origin/main
3. python3 -B scripts/prova_revisor.py casos --provar (os 40 casos têm de passar)

Tarefas:
1. Se ainda estiver aberta, a decisão do Roberto sobre a reserva do revisor (item 1 de Falta).
2. /sdd-define da s3: a prova do auditor e do desempate, com os achados já rebatidos no histórico, e a medida do leitor da folha.
3. Consertar a frase "custou" sem "até" (item 3 de Falta).

Não faça: trocar revisor configurado, gastar, push ou Release sem o OK do Roberto; pedir a ele que julgue achado de código; pôr gabarito no pedido ao modelo; usar material de projeto privado.
Verify Gate: bash sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md saiu 0 em 2026-12-30.
No fim: /sdd-release.
```

---

## Histórico de slices

### s2 (40 casos e a recomendação do revisor) — 2026-12-30

- 28 casos novos, folha de leitura em partes, teto por modelo e a regra que recomenda um modelo ou nenhum.
- Cinco rodadas de revisão do código, as três últimas pelo codex, e três do Design; o detalhe está no ledger da revisão da s2.

### s1 (programa e piloto de 12 casos) — 2026-12-30

- Quatro subcomandos: provar os casos, rodar com teto e retomada, montar a folha às cegas e calcular o placar.
- Seis rodadas de revisão do código e quatro do Design; o detalhe está no ledger da revisão.
