# HANDOFF: Eval dos revisores externos (F106)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Código** | F106 |
| **Objetivo** | medir, num conjunto fixo de casos públicos, os modelos que podem ocupar cada papel da revisão externa, e recomendar a cadeia; a troca de modelo só acontece com o OK da pessoa |
| **Status** | 🚢 s1 (o programa e o piloto) e s2 (os 40 casos e a recomendação do revisor) publicadas na main em 2026-12-30; s3 (auditor, desempate e leitor da folha), em 2026-12-31. A s4 (roteiro de medição e os dois consertos) está construída e revisada, e falta publicar |
| **Última sessão** | 2027-01-02 |
| **Branch / pasta** | `sdd-eval-review` · worktree `sdd-open-f106-sdd-eval-review` |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_EVAL_REVIEW.md` · `sdd/features/DEFINE_SDD_EVAL_REVIEW.md` · `sdd/features/DESIGN_SDD_EVAL_REVIEW.md` · `scripts/prova_revisor.py` · `tests/test_f106_prova_revisor.py` · `sdd/evals/SDD_EVAL_REVIEW/` · `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW.md` · `sdd/reports/BUILD_REPORT_SDD_EVAL_REVIEW.md` · da s2: `DEFINE_`, `DESIGN_`, `LEDGER_REVISAO_` e `BUILD_REPORT_SDD_EVAL_REVIEW_s2.md`, `tests/test_f106_s2_recomendacao.py` e `sdd/reports/evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md` · da s3: `DEFINE_`, `DESIGN_`, `LEDGER_REVISAO_` e `BUILD_REPORT_SDD_EVAL_REVIEW_s3.md`, `scripts/prova_conferentes.py`, `tests/test_f106_s3_conferentes.py` e os 4 `PLACAR-*.md` de `sdd/reports/evidence/SDD_EVAL_REVIEW_s3/` · da s4: `DEFINE_`, `DESIGN_`, `LEDGER_REVISAO_` e `BUILD_REPORT_SDD_EVAL_REVIEW_s4.md`, `sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md` e `tests/test_f106_s4_roteiro.py` |
| **Verify Gate** | verde em 2026-12-31, da s3 e da s2, com a main junta (`sdd/reports/evidence/SDD_EVAL_REVIEW_s3/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-31 · s3 · parcial · CONCERNS · deploy no-op · trilha completa · 0025073f
- 2026-12-30 · s2 · parcial · CONCERNS · deploy no-op · trilha completa · 2ee40bd2
- 2026-12-30 · s1 · parcial · CONCERNS · deploy no-op · trilha completa · 63fe8f45
<!-- publicado:fim -->

## Falta

1. ✅ **Auditor trocado em 2026-12-31, com o OK do Roberto:** `qwen/qwen3.7-plus` (55 de 60) no lugar do `deepseek/deepseek-v4-flash` (41 de 60, com 7 achados verdadeiros derrubados). Vale no `git config` do computador dele, não no pacote. Desfazer: `git config --local sdd.auditor openrouter:deepseek/deepseek-v4-flash`.
2. 🚢 **Publicar a s4**, com o OK do Roberto. Ela não mexe em nada que gere versão nova do pacote.
3. ✅ **Modelo trocado no meio da medida:** feito na s4. Falta um caso: o codex não informa o modelo, e dele a troca não é percebida. O desempate da revisão em uso também segue o nome genérico `claude`.
4. ✅ **Prova editada à mão com valor de outro tipo:** feito na s4; o programa diz o item e o campo.
5. ✨ **Frente própria:** exigir um revisor aprovado em mudança de risco (decisão do Roberto no Brainstorm). Ainda não está na fila.
6. 🐛 **Falso alarme da F80:** o detector de dado pessoal (`limpeza.py`) toma por CNPJ de letras uma frase comum em minúsculas. Aconteceu com uma frase do DEFINE da s2, que foi reescrita; o detector segue igual.
7. ✅ **Preço do claude-opus-5-6 e do claude-sonnet-5-6:** já está em `sdd/precos/`, conferido em 2026-12-31.
8. 🐛 **Falha não explicada:** o Verify Gate da s2 falhou uma vez (plantado-12 e p57) com a máquina muito carregada, e 60 repetições passaram. O programa agora diz o motivo quando uma prova falha.

Curadoria: na fila (`sdd/curadoria/fila/SDD_EVAL_REVIEW/`, `SDD_EVAL_REVIEW_s2/` e `SDD_EVAL_REVIEW_s3/`).

## Definition of Done

- [x] Formato dos casos, programa e 12 casos provados
- [x] Piloto pago com 2 modelos, dentro do teto
- [x] Regra de correção refeita: ponto só com a leitura
- [x] s1 publicada em 2026-12-30
- [x] 40 casos provados, medida de 3 modelos e recomendação do revisor
- [x] s2 publicada em 2026-12-30
- [x] 60 achados e 60 pares provados; auditor, desempate e leitor medidos
- [x] s3 publicada em 2026-12-31
- [x] s4 construída: roteiro, aviso de modelo trocado e prova de outro tipo
- [ ] s4 publicada

## Veredito

CONCERNS. **s3:** o auditor daquela data (deepseek-v4-flash) reprovou, e a regra recomendou o qwen3.7-plus, já configurado no computador do Roberto; no desempate, o claude-opus-5-5 acertou 59 de 60, sem diferença comprovada para o qwen (57); os dois leitores acertaram 60 de 60. Os textos dessa prova foram escritos por um modelo da família claude, a mesma do desempate e dos leitores. **s2:** a recomendação é o gpt-6.1-sol (20 de 30 defeitos), o modelo que o codex já usa. A vantagem vem dos casos reais, achados na época por codex e claude; nos plantados os três modelos ficam perto. A diferença para o deepseek-v4.1-flash não é comprovada. Nos dois Designs, a última versão foi lida junto com o código, sem revisão só dela, por decisão do Roberto. A revisão final do código da s2, pelo codex, não teve achado grave que proceda.

## ⛔ Landmines desta feature

- Nenhum revisor configurado muda sem o OK do Roberto.
- O programa não dá ponto sozinho. Achado perto do defeito não é acerto: no piloto, 23 dos 60 eram outro defeito.
- Quem lê a folha é um agente que abre só a folha, nunca a `chave.json`, e escreve o motivo de cada resposta. O Roberto não julga achado de código; a ele vão só os casos de fronteira, como pergunta simples.
- Mudar um caso muda a versão do conjunto, e notas de conjuntos diferentes não se comparam.
- As respostas dos modelos (`sdd/evals/SDD_EVAL_REVIEW/runs/`) ficam fora do git, só no computador de quem rodou. A pasta some junto com a worktree: há cópia de todas as medidas em `~/rdd-worktrees/_respostas-f106/`.
- Nenhum número nem material de projeto privado entra nos casos ou nos documentos.
- Revisão externa: usar o codex (`--reviewer codex`), com o auditor `openrouter:qwen/qwen3.7-plus`, que é pago. Se o codex falhar por cota, parar e avisar o Roberto antes de usar modelo pago.
- Medir sempre com o nome inteiro do modelo (`claude:claude-opus-5-5`), e conferir `modelo_informado` nas respostas.
- Depois de juntar a main, rodar a suíte inteira antes do envio: em 2026-12-31 a junção, sem conflito, apagou um conserto da main.
- Se a medida parar por falta de crédito, o mesmo comando retoma sem repetir chamada paga.
- Sequência de 11 ou mais algarismos em arquivo versionado reprova a trava do pacote.

## Casos e testes em aberto

- s3, conjunto `d459196d43d6` (achados) e `a7b0e498cefe` (pares): medidas `auditor1`, `desempate2`, `leitor-opus` e `leitor-sonnet`; a `desempate1` misturou dois modelos e não vale. Gasto: US$ 4,10.
- Medida1, conjunto `4769f0e0a385`: gpt-6.1-sol 20 de 30, deepseek-v4.1-flash 14, glm-5.3-flash 13; 9 defeitos não foram achados por nenhum. Gasto: US$ 14,89.
- Piloto, conjunto `80f499f40678`: gpt-6.1-sol com 7 de 10 e glm-5.3-flash com 5 de 10; nos 2 casos limpos, 19 e 15 achados. Gasto: US$ 3,38.
- `test_python_resolver` (Limpeza) reprova só na sessão do agente, pela proteção contra apagar arquivos.

## Eventos

- 2026-12-29 — Brainstorm fechado e pipeline autônomo até a publicação (OK do Roberto). Piloto pago autorizado até US$ 8.
- 2026-12-29 — O piloto reprovou a regra de correção (8 de 10 na amostra). O Roberto avisou que não julga achado de código e mandou consertar antes de publicar.
- 2026-12-30 — Regra nova no ar, 193 itens lidos às cegas por 2 agentes, e s1 publicada na main sem versão nova do pacote (OK do Roberto).
- 2026-12-30 — s2: regra "até 3 defeitos a menos" e três modelos, escolha do Roberto. Medida paga, parada uma vez por falta de crédito e retomada. 703 achados lidos às cegas por 8 agentes. s2 publicada na main sem versão nova do pacote (OK do Roberto).
- 2026-12-30 — O Roberto escolheu ficar sem revisor reserva: `sdd.revisor1 = codex` no git config do computador dele. Se o codex falhar, a revisão para.
- 2026-12-31 — s3: regra "só com vantagem provada" e modelos de cada papel, escolha do Roberto, que aprovou o gasto e uma 4ª rodada de revisão. Desempate medido de novo com o Opus 5.5 fixo, também por escolha dele. s3 publicada na main sem versão nova do pacote (OK do Roberto).
- 2026-12-31 — A pedido do Roberto, o conserto da saída no Windows foi publicado antes da s3 (`PROVA_SAIDA_WINDOWS`). Quebrou outro teste na main, corrigido no `38518499`.
- 2027-01-02 — s4: roteiro curto só para quem mantém o pacote, com um OK para gastar, um para a tabela dos alunos e um para a troca no computador (escolhas do Roberto). Revisão externa autorizada até US$ 0,50; custou US$ 0,05.

---

## Prompt de retomada

```text
Retomar a feature SDD_EVAL_REVIEW (F106, a medida dos modelos que fazem a revisão externa) no SDD Open. Responda em português.

Contexto: a s1, a s2 e a s3 estão na main. A s4 (o roteiro sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md e os dois consertos no programa) está construída e revisada na branch, e falta publicar. O auditor do Roberto é o qwen/qwen3.7-plus desde 2026-12-31.
Pasta: a worktree sdd-open-f106-sdd-eval-review · branch sdd-eval-review. Abra a sessão dentro dela.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_EVAL_REVIEW.md, sdd/reports/BUILD_REPORT_SDD_EVAL_REVIEW_s4.md, sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md, os PLACAR-*.md de sdd/reports/evidence/ e sdd/evals/SDD_EVAL_REVIEW/README.md.

Setup:
1. git fetch origin && git status -sb
2. git merge origin/main
3. python3 -B scripts/prova_revisor.py casos --provar (40 casos, 60 achados e 60 pares têm de passar)

Tarefas:
1. /sdd-release da s4, com o OK do Roberto.
2. Para medir um modelo novo, seguir o ROTEIRO.md.

Não faça: trocar revisor configurado, gastar, push ou Release sem o OK do Roberto; pedir a ele que julgue achado de código; pôr gabarito no pedido ao modelo; usar material de projeto privado.
Verify Gate: bash sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_EVAL_REVIEW_s4.md saiu 0 em 2027-01-02.
No fim: /sdd-release.
```

---

## Histórico de slices

### s4 (roteiro e consertos) — 2027-01-02

- Roteiro de 9 passos para medir e escolher os modelos, com os comandos executados por teste.
- Medida que misturou dois modelos não recomenda ninguém; prova com valor de outro tipo é acusada pelo item e pelo campo.
- Duas rodadas de revisão do código; o detalhe está no ledger da revisão da s4.

### s3 (quem confere o revisor) — 2026-12-31

- 60 achados e 60 pares com a resposta provada por teste, e um placar para o auditor, o desempate e o leitor da folha.
- Cinco rodadas de revisão do código e três do Design; o detalhe está no ledger da revisão da s3.

### s2 (40 casos e a recomendação do revisor) — 2026-12-30

- 28 casos novos, folha de leitura em partes, teto por modelo e a regra que recomenda um modelo ou nenhum.
- Cinco rodadas de revisão do código, as três últimas pelo codex, e três do Design; o detalhe está no ledger da revisão da s2.

### s1 (programa e piloto de 12 casos) — 2026-12-30

- Quatro subcomandos: provar os casos, rodar com teto e retomada, montar a folha às cegas e calcular o placar.
- Seis rodadas de revisão do código e quatro do Design; o detalhe está no ledger da revisão.
