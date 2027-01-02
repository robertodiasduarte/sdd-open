# BUILD REPORT: SDD_EVAL_REVIEW_s4, fatia 4 da F106 (o roteiro para medir e escolher os modelos)

> Quem mantém o pacote pede "medir os revisores", e o agente segue um roteiro de 9 passos, com um OK separado para gastar, para mudar a tabela
> dos alunos e para trocar o modelo do computador.
> - **Modelo trocado no meio:** o programa para de chamar aquele nome e não recomenda ninguém. No codex isso não é percebido: ele não informa o modelo.
> - **Prova com valor de outro tipo:** o programa diz o item e o campo, sem erro interno.
> - **Medidas antigas:** a `desempate1`, que misturou dois modelos (7 e 53 respostas), deixou de dar resultado. As outras três refeitas mantiveram o delas.
> - **Nada foi trocado nem publicado.** Nenhuma medida paga foi feita.

---

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s4 |
| **Date** | 2027-01-02 |
| **Author** | build-agent (sessão do Roberto) |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s4.md](../features/DEFINE_SDD_EVAL_REVIEW_s4.md) (10 ATs) |
| **DESIGN** | [DESIGN_SDD_EVAL_REVIEW_s4.md](../features/DESIGN_SDD_EVAL_REVIEW_s4.md) (1.0) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 6/6 (File Manifest), mais 2 rodadas de revisão externa do código |
| **Tests Passing** | 159 testes, 0 falhas no Verify Gate; suíte inteira: 5.836 testes, 1 falha conhecida, 18 pulados |
| **Agents Used** | 1 agente de contexto novo na governança do DEFINE; revisor externo `codex`, auditor `openrouter:qwen/qwen3.7-plus` |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| gate que só confere fiação | LM-001 | ✔ tratado | os comandos do roteiro são executados, e a linha de tabela é lida pelo `diagnosticar.sh` |
| sabotagem desfeita com `git checkout` apaga conserto | LM-009 | ✔ tratado | as sabotagens rodam em cópia, depois do commit |
| arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | o teste entrou no mesmo commit |
| matriz de interrupção do executor | LM-041 | ✔ tratado | retomada, última chamada e chamadas em paralelo têm teste |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é a da s1, montada na hora |
| `--cmd` da sabotagem falha no import de `apoio` | LM-089 | ✔ tratado | o comando entra em `tests/` antes |
| cópia da sabotagem não tem `sdd/evals/` | LM-101 | ✔ tratado | a sabotagem do roteiro rodou em clone descartável |
| nome genérico mede o modelo padrão da máquina | LM-113 | ✔ tratado | é o que esta fatia conserta; no codex continua sem detecção |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `ROTEIRO.md` `README.md` `<id>`
regra: Teste que troca a marca de um comando por um valor escolhido à mão esconde a colisão que o texto causa: o roteiro mandava usar o id da medida, e o teste usava outro. **Do instead:** executar os comandos na ordem do texto, com os mesmos valores e com os arquivos que o passo anterior deixou
evidencia: tests/test_f106_s4_roteiro.py (test_s4_at006_desvio_do_leitor_com_a_medida_ja_aberta, vermelho no roteiro do commit e56391a0)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | programa, roteiro, README, teste dos 10 ATs e `MANIFEST.txt` | (direct) | ✅ Complete | - | e56391a0 |
| 2 | evidências e sabotagens | (direct) | ✅ Complete | - | 2cb6d5cc |
| C1 | revisão 1: desfazer a troca de quem não tinha par; id próprio para o leitor | (direct) | ✅ Complete | - | de92cdcf |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 6 arquivos, quase todos dependentes uns dos outros |
| Recomendação | default — um autor só |
| Decisão do usuário | [auto · de rotina] default |

---

## Drift detectado

- `prompt-drift-scan.sh --conteudo`: saiu 0 nos 5 arquivos da fatia; ela não tem prompt próprio.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/prova_revisor.py` | 1449 | (direct) | ✅ | alterado: modelo trocado, aviso do nome genérico, tipo dos campos da prova |
| `scripts/prova_conferentes.py` | 596 | (direct) | ✅ | alterado: as mesmas defesas nos achados, nos pares e no placar |
| `sdd/evals/SDD_EVAL_REVIEW/ROTEIRO.md` | 117 | (direct) | ✅ | novo: os 9 passos |
| `sdd/evals/SDD_EVAL_REVIEW/README.md` | 184 | (direct) | ✅ | alterado: aponta o roteiro e explica a medida misturada |
| `tests/test_f106_s4_roteiro.py` | 384 | (direct) | ✅ | novo: os 10 ATs |
| `MANIFEST.txt` | 1237 | (direct) | ✅ | alterado: declara o teste |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Resultado |
|---|---|---|
| Verify Gate, na versão final do código | 159 testes, 0 falhas | exit 0 · `evidence/SDD_EVAL_REVIEW_s4/VERIFY_GATE.log` |
| suíte inteira | 5.836 testes, 1 falha conhecida, 18 pulados | `evidence/SDD_EVAL_REVIEW_s4/SUITE.log` · a falha é a `test_python_resolver.Limpeza`, já conhecida, só na sessão do agente, e nada desta fatia toca nela. A suíte começou no 2cb6d5cc e atravessou o conserto da revisão 1 (de92cdcf), que só mudou o roteiro e o teste dele; esse módulo inteiro rodou de novo no Verify Gate final |
| placar das 4 medidas guardadas, antes e depois | — | só a `desempate1` mudou de resultado · `evidence/SDD_EVAL_REVIEW_s4/AT-002.log` |
| 12 provas adulteradas sobre cópia dos arquivos reais | 12 | as 12 dizem o item e o campo · `evidence/SDD_EVAL_REVIEW_s4/AT-005.log` |

O `test-baseline.sh` foi pulado (`project.test_cmd` vazio).

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main`. Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2027-01-02 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 2, sobre a versão final do código: o codex não achou defeito; os 2 pontos do auditor não procedem
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_EVAL_REVIEW_s4.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol), auditor `openrouter:qwen/qwen3.7-plus`; sem desempate e sem fallback
**Gasto:** US$ 0,0507 (0,0230 + 0,0277), de um teto de US$ 0,50 autorizado pelo Roberto

| Rodada | Achados | Aplicados | Rebatidos |
|---|---|---|---|
| 1 | 2 do revisor, 1 do auditor | R1, R2 | N1 |
| 2 | 2 do auditor | — | N1, N2 |

A revisão externa do DESIGN foi dispensada pela regra: `review-design` respondeu DISPENSÁVEL (2 arquivos novos, sem superfície de segurança).

---

## Segurança

Do Define: S07 (uso sem teto), S11 (chave no código), S18 (instrução escondida em conteúdo externo) e S20 (agente com poder demais) atendidos.
Itens recusados ou adiados: nenhum.

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o roteiro reusava o id da medida para medir o leitor, e o teste escondia isso com outro id | id próprio no roteiro, e teste com a pasta da medida já aberta | - |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o aviso de medida já misturada aparece também na estimativa, antes do OK do gasto | não faz sentido pedir OK para uma medida que não vale | nenhum gasto a mais |
| o comando que desfaz tem duas formas, com par anterior e sem ele | achado R1 da revisão 1 | quem não tinha revisor volta a não ter |

---

## Decidi sozinho

| Decisão | Como desfazer |
|---|---|
| o nome cujo modelo mudou para de ser chamado, além do aviso | pedir só o aviso: tirar a parada de `confere_quem` em `scripts/prova_revisor.py` |
| trocar só o provedor não conta como troca de modelo | `quem_respondeu`, no mesmo arquivo |
| o desempate não ganhou linha na tabela de sugestões | frente própria, pela `sdd-configurar-revisores` |
| a 2ª rodada da revisão, mesmo com o método já dando por pronta | não se aplica: a publicação pede a revisão da versão final |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (ferramenta de linha de comando)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** N.A. (1 camada)

avaliador: N.A. (1 camada)

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **If** uma resposta informa um modelo diferente do que as anteriores do mesmo nome informaram na medida, inclusive depois de uma retomada, **then** `rodar` **shall** não começar outra chamada desse nome, guardar as respostas que já vieram, dizer os dois modelos e a saída (medida nova, com o nome inteiro) e terminar com o código 4; os outros modelos da medida **shall** seguir até o fim | `evidence/SDD_EVAL_REVIEW_s4/AT-001.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-001.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s4/AT-001.sabotagem.log` |
| AT-002 | **If** as respostas guardadas de um mesmo nome vieram de mais de um modelo, **then** `placar`, nos papéis de revisor, auditor e desempate, **shall** não recomendar ninguém e dizer o nome e quantas respostas vieram de cada modelo | `evidence/SDD_EVAL_REVIEW_s4/AT-002.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-002.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s4/AT-002.sabotagem.log` |
| AT-003 | **If** só o provedor muda (`x/y via A` e `x/y via B`), ou a resposta não informa o modelo, **then** `rodar` e `placar` **shall** não tratar isso como troca de modelo; o placar **shall** dizer quantas respostas não informaram o modelo, e a soma delas com as de cada modelo **shall** ser o total de respostas daquele nome | `evidence/SDD_EVAL_REVIEW_s4/AT-003.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-003.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s4/AT-003.sabotagem.log` |
| AT-004 | **When** `rodar` recebe um nome sem o modelo, como `claude`, the system **shall** avisar na estimativa, antes do OK do gasto, que o modelo pode mudar no meio, e mostrar a forma com o nome inteiro | `evidence/SDD_EVAL_REVIEW_s4/AT-004.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-004.log` |
| AT-005 | **If** um campo da prova (`modulo`, `teste`, `sem`, `patch` ou `testes_de`) de um caso, achado ou par tem valor que não é texto, **then** `casos` **shall** terminar com o código 2, dizer o id desse item e o nome do campo, não acusar nenhum item certo e não mostrar erro interno; `rodar` **shall** não chamar nenhum modelo | `evidence/SDD_EVAL_REVIEW_s4/AT-005.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-005.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s4/AT-005.sabotagem.log` |
| AT-006 | O roteiro **shall** levar os três papéis do pedido à recomendação, uma pergunta por vez, e todo comando do programa citado nele **shall** ser aceito pelo programa; o comando com `--ok-gasto` **shall** vir só depois da pergunta com a estimativa, o teto e o saldo, e a cópia das respostas pagas para fora da pasta da frente, com o `placar` rodado sobre ela e o mesmo resultado, antes de qualquer troca; o saldo **shall** ser o crédito da conta, e não o limite da chave, anotado antes e depois da medida; e nenhum comando **shall** mostrar a chave, gravá-la em arquivo ou passá-la como argumento | `evidence/SDD_EVAL_REVIEW_s4/AT-006.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-006.log` · sabotagem pega: `evidence/SDD_EVAL_REVIEW_s4/AT-006.sabotagem.log` |
| AT-007 | **When** a recomendação de revisor ou de auditor é um modelo do OpenRouter e o mantenedor aceita levá-la aos alunos, o roteiro **shall** dar a linha de `sdd/review/sugestoes.tsv` e a de `sdd/review/precos.tsv`, numa forma que o `diagnosticar.sh` da `sdd-configurar-revisores` lê e passa a sugerir, com o preço da lista pública do OpenRouter, em US$ por milhão de tokens, a fonte e a data da consulta, e nunca o da tabela da medida, que é o mais alto entre os provedores; para desempate ou modelo por assinatura, **shall** só mostrar o resultado | `evidence/SDD_EVAL_REVIEW_s4/AT-007.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-007.log` |
| AT-008 | **When** o mantenedor aceita a troca neste computador, o roteiro **shall** usar só o `diagnosticar.sh --gravar`, mostrar antes o par atual e o comando que desfaz, e nunca propor o mesmo modelo nos dois papéis, nem por caminhos diferentes (o codex e o modelo que ele usa, pago no OpenRouter) | `evidence/SDD_EVAL_REVIEW_s4/AT-008.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-008.log` |
| AT-009 | O roteiro **shall** ficar fora do pacote dos alunos e fora dos caminhos que publicam versão nova, e a skill `sdd-configurar-revisores` **shall** ficar igual à da main | `evidence/SDD_EVAL_REVIEW_s4/AT-009.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-009.log` |
| AT-010 | Os ATs da s1, da s2 e da s3 **shall continue to** passar; os 40 casos, os 60 achados e os 60 pares **shall continue to** ter os mesmos conjuntos; e nenhum comando do programa **shall** gravar `sdd/config.yaml`, `git config`, `sugestoes.tsv` ou `sdd/review/precos.tsv` | `evidence/SDD_EVAL_REVIEW_s4/AT-010.antes.log` | true | `evidence/SDD_EVAL_REVIEW_s4/AT-010.log` |

O que nenhum teste prova: se o agente obedece ao roteiro. Isso se vê na primeira medida conduzida por ele.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/SDD_EVAL_REVIEW_s4/VERIFY_GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release`, com o OK do mantenedor
