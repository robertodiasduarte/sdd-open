# BUILD REPORT: CARTEIRA_DE_FRENTES_s2 — fatia 2, a tese do projeto

> A tese do projeto (F53, fatia 2): 3 perguntas uma vez por aplicativo, gravadas em `sdd/TESE.md` no mesmo commit da
> primeira inclusão; um leitor só da tese no `carteira.sh` (`tese`, `conferir-tese`, `conferir --tese`); a frente
> que contradiz a tese, por trecho citado palavra por palavra, tem o veredito com teto em estacionar; nada da tese no
> quadro; `sdd-roadmap` 1.6.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES_s2 |
| **Date** | 2026-12-12 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_CARTEIRA_DE_FRENTES_s2.md](../features/DEFINE_CARTEIRA_DE_FRENTES_s2.md) |
| **DESIGN** | [DESIGN_CARTEIRA_DE_FRENTES_s2.md](../features/DESIGN_CARTEIRA_DE_FRENTES_s2.md) |
| **Status** | Complete |

revisão do DESIGN: dispensável pelo `sdd-fluxo.sh review-design`; feita assim mesmo na rodada D5, 0 achados, laço PRONTO (`sdd/reviews/LEDGER_REVISAO_CARTEIRA_DE_FRENTES.md`).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 7/7 |
| **Files Created** | 3 (mais 11 alterados) |
| **Lines of Code** | cerca de 1.300 inserções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-12) |
| **Tests Passing** | 28 testes da fatia 2 e 39 da fatia 1; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `sdd/bin/roadmap-gravar.sh` | LM-064 | ✔ tratado | a tese entra pelo mesmo `montar_commit` em bytes, com a fila e a conta |
| `tests/fixtures/carteira/casos.json` | LM-012 | ✔ tratado | os 7 casos do teto têm notas em texto, sem número longo |
| `sdd/bin/carteira.sh` | LM-014 / LM-015 | ✔ tratado | saída UTF-8 com `\n`, como na fatia 1 |
| sabotagens | LM-068 | ✔ tratado | as 5 sabotagens da fatia 1 rodaram de novo sobre o código novo (`AT-nnn-f1.sabotagem.log`), todas pegas |
| `sdd-roadmap` | LM-035 | N.A. | a skill não está em `scripts/starter/lista.txt` |
| banco | LM-049 | N.A. | sem migração |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `ledger da revisão` `fatia` `sdd-fluxo.sh loop` `teto`
regra: O ledger da revisão é um por frente, e as rodadas do código seguem a numeração da fatia anterior; o `sdd-fluxo.sh loop` conta o teto de 3 pelo número da rodada, e a 1ª rodada da fatia 2 (rodada 5) já sai BLOQUEADO por teto. **Do instead:** na fatia m > 1, passe `--teto <última rodada da fatia anterior + 3>` e diga no BUILD_REPORT de onde vem o número; nunca reinicie a numeração no mesmo ledger.
evidencia: sdd/reports/BUILD_REPORT_CARTEIRA_DE_FRENTES_s2.md (Issues 1: rodada 5 BLOQUEADO por teto na 1ª rodada da fatia)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste e casos falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log`; AT-009 e AT-010 verdes antes (invariantes) |
| 2 | `roadmap.sh ref` | (direct) | ✅ Complete | - | a ref da fila também com a fila vazia |
| 3 | leitor da tese, teto e lista no `carteira.sh` | (direct) | ✅ Complete | - | `calcular` e `texto` por cima da conta da fatia 1 |
| 4 | `--tese`, verbo `tese` e conta conferida por tentativa no gravador | (direct) | ✅ Complete | - | - |
| 5 | `sdd-roadmap` 1.6.0 e `como-falar.md` | (direct) | ✅ Complete | - | - |
| 6 | molde da tese, docs, `cli-conventions`, MANIFEST | (direct) | ✅ Complete | - | - |
| 7 | revisão do código (rodadas 5 a 8) | (direct) | ✅ Complete | - | 3 achados aplicados, 3 rebatidos |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 14 arquivos, acoplados (o gravador chama o `carteira.sh`; os testes chamam os dois) |
| Recomendação | default — um autor lembra nomes e assinaturas entre o leitor e o gravador |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-12 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `sdd/bin/carteira.sh` | os trechos das sabotagens do AT-006 e do AT-008 com a constante nomeada (`TESE_MIN_PALAVRAS`, `nao_sei`) e a linha real do `CONTROLE.search` | revisar a spec | tabela de sabotagens do DESIGN atualizada |
| 2 | `sdd/bin/carteira.sh` | o `conferir` lê a tese só quando a conta a cita (revisão, rodada 5) | desvio aprovado | uma tese fora do molde não barra a conta que não a cita; o `lista` e o `tese` continuam avisando |
| 3 | `sdd/bin/carteira.sh` | o lembrete da tese que falta traz as 3 perguntas numeradas embaixo da 1ª linha (revisão, rodada 6) | desvio aprovado | o AT-004 pede "com as 3 perguntas"; a 1ª linha da UX (U-08) ficou igual |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_f53s2_tese.py` | 380 | (direct) | ✅ | AT-001 a AT-010 |
| `sdd/templates/TESE_TEMPLATE.md` | 18 | (direct) | ✅ | molde da tese |
| `sdd/reports/evidence/CARTEIRA_DE_FRENTES_s2/` | - | (direct) | ✅ | antes, depois e sabotagens |

---

## Verification Results

### Lint

lint: slot vazio

```text
N/A - project.lint_cmd e project.typecheck_cmd vazios (o repositório do pacote não tem sdd/config.yaml)
```

**Status:** ⏭️ Skipped

### Typecheck

```text
N/A - não configurado
```

**Status:** ⏭️ Skipped

### Testes

```text
F53 (fatias 1 e 2), F33, F33S2, F33S3, F40, F26 e sdd_open: 295 testes OK.
Suíte inteira: dentro do Verify Gate (evidence/CARTEIRA_DE_FRENTES_s2/GATE.log).
```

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

**Consulta:** delivery-review · 2026-12-12 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** PRONTO (`sdd-fluxo.sh loop`, rodada 8, 0 grave aberto; `adversarial-review.sh --conferir`: CONFERE)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CARTEIRA_DE_FRENTES.md`
**Proveniência:** revisor `codex`, auditor `openrouter:deepseek/deepseek-v4-flash`; revisor2 dispensado em todas as rodadas (sem superfície de risco)
**Teto:** o ledger é da frente e a fatia 1 usou as rodadas 1 a 4; a fatia 2 começou na 5, e o laço rodou com `--teto 7` (3 rodadas desta fatia); a rodada 8 foi só de conferência do código final, sem nada aplicado

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D5 | revisão do DESIGN | - | sem achados | `EXTERNAL_REVIEW_20261212-062748` |
| 5 | R1: tese fora do molde barrava conta sem trecho, até obrigatória | HIGH | APLICADA | `EXTERNAL_REVIEW_20261212-065111`; `test_at010_tese_fora_do_molde_nao_barra_conta_que_nao_a_cita`, vermelho antes |
| 6 | R1: o lembrete do `lista` sem as 3 perguntas do AT-004 | MED | APLICADA | `EXTERNAL_REVIEW_20261212-065520`; `test_at004_depois_entra_so_com_a_conta_e_o_lista_lembra`, vermelho antes |
| 6 | N1: `TETO_TEXTO` indefinido | HIGH | REBATIDA_EVIDENCIA | constante global na linha 78; o caso "longa" do AT-008 passa |
| 7 | N1 (do auditor): `tese_trecho` e `tese_porque` presentes e vazios passavam | MED | APLICADA | `EXTERNAL_REVIEW_20261212-070031`; `test_at006_trecho_e_porque_vazios_recusados`, vermelho antes |
| 8 | R1: falta um caso de "sem conta" fora do melhor caso | LOW | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261212-070525`; o teto olha só o veredito, e o ramo "sem conta" tem caso |
| 8 | N1 (do auditor): `NAO_FAZER` indefinido no incluir sem `--conta` | HIGH | REBATIDA_EVIDENCIA | global na linha 355 do gravador; o incluir sem conta passa nos testes |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define aplicou o S17 (AT-008); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | a 1ª rodada da fatia (rodada 5) saiu BLOQUEADO por teto: o laço conta pelo número, e o ledger da frente já tinha 4 rodadas | decidido pela recomendação da pergunta D4 ("mais 1 rodada"): `--teto 7`, as 3 rodadas desta fatia; candidato ao playbook | pequeno |
| 2 | a fila vazia não dá o JSON do quadro, e o `carteira.sh` precisava da ref para ler a tese | `roadmap.sh ref` (Decision 5 do DESIGN) | pequeno |
| 3 | o teste da fatia 1 fixava a `sdd-roadmap` 1.5.0 | a versão passou a ser "1.5.0 ou maior" | pequeno |
| 4 | o report-lint recusou o AT-009 com o antes verde: o quadro nunca leu a tese, então o critério é de não-regressão | AT-009 reescrito no DEFINE como `shall continue to` (Revision History 1.2), sem mudar o que se testa | pequeno |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o `conferir` lê a tese só quando a conta cita `tese_trecho` | revisão, rodada 5 | uma tese editada à mão fora do molde só pesa nas contas que a citam |
| o lembrete da tese que falta tem 4 linhas (a 1ª e as 3 perguntas) | revisão, rodada 6 (o AT-004) | a 1ª linha do `lista` é a da UX |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skill e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código (4 rodadas) e as 9 sabotagens (4 da fatia 2, 5 da fatia 1).

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a skill `sdd-roadmap` inclui uma frente e `carteira.sh tese` sai 10 (sem a tese), the system **shall** fazer as 3 perguntas da tese (o problema e para quem; o que muda para a equipe ou o cliente; como o escritório quer ser conhecido), uma por vez, antes da conta, com a saída "depois"; e, com a tese gravada (saída 0), **shall** seguir direto para a conta, sem pergunta da tese | `evidence/CARTEIRA_DE_FRENTES_s2/AT-001.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-001.log` |
| AT-002 | The system **shall** ter um leitor único da tese no `carteira.sh`: `tese` lê `sdd/TESE.md` da branch padrão e sai 0 (gravada, com os aplicativos e as respostas "nao sei"), 10 (sem a tese), 2 (fora do molde) ou 11 (sem fila); `conferir-tese <arquivo>` confere o molde | `evidence/CARTEIRA_DE_FRENTES_s2/AT-002.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-002.log` |
| AT-003 | **When** o aluno responde as 3 perguntas na inclusão, the system **shall** gravar a fila, a conta e `sdd/TESE.md` num commit só (`incluir … --tese <arquivo>`); a troca posterior **shall** ser só pelo verbo `tese <arquivo>` do gravador, e o `incluir --tese` **shall** ser recusado quando a tese já existe na padrão | `evidence/CARTEIRA_DE_FRENTES_s2/AT-003.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-003.log` · `evidence/CARTEIRA_DE_FRENTES_s2/AT-003.sabotagem.log` |
| AT-004 | **If** o aluno responde "depois", **then** the system **shall** incluir a frente só com a conta, sem `sdd/TESE.md`, e o `carteira.sh lista` **shall** mostrar que falta a tese, com as 3 perguntas | `evidence/CARTEIRA_DE_FRENTES_s2/AT-004.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-004.log` |
| AT-005 | **When** a conta traz `tese_trecho` e `tese_porque`, the system **shall** aplicar o teto (fazer agora e fatiar ⇒ estacionar; estacionar, não fazer, sem conta e obrigatória ficam) e mostrar o alerta com o trecho, o porquê, o veredito sem a tese e "a decisão é sua", com um caso por ramo no arquivo de casos | `evidence/CARTEIRA_DE_FRENTES_s2/AT-005.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-005.log` · `evidence/CARTEIRA_DE_FRENTES_s2/AT-005.sabotagem.log` |
| AT-006 | **If** o `tese_trecho` não está numa resposta da tese palavra por palavra (espaços em sequência à parte), tem menos de 3 palavras, é "nao sei", vem sem `tese_porque`, ou não há tese gravada, **then** o gravador **shall** recusar a conta com o conserto, sem gravar a conta nem a fila | `evidence/CARTEIRA_DE_FRENTES_s2/AT-006.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-006.log` · `evidence/CARTEIRA_DE_FRENTES_s2/AT-006.sabotagem.log` |
| AT-007 | **When** o aluno segue outro caminho que não o veredito com teto, the system **shall** exigir o motivo e gravá-lo na conta, e recusar a conta contrariada sem motivo | `evidence/CARTEIRA_DE_FRENTES_s2/AT-007.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-007.log` |
| AT-008 | **If** um valor da tese traz quebra de linha ou caractere de controle, passa de 300 caracteres, falta uma das 3 respostas ou repete o nome de um aplicativo, **then** o gravador **shall** recusar a gravação com o conserto, sem gravar a tese, a conta nem a fila; e a 1ª pergunta da tese **shall** orientar a responder com o tipo de cliente, não com o nome de pessoas | `evidence/CARTEIRA_DE_FRENTES_s2/AT-008.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-008.log` · `evidence/CARTEIRA_DE_FRENTES_s2/AT-008.sabotagem.log` |
| AT-009 | The system **shall continue to** sair do `roadmap.sh quadro` e do `quadro --json` sem nenhum trecho da tese, com `sdd/TESE.md` na branch padrão, e com o mesmo conjunto de chaves por frente que sem ela | `evidence/CARTEIRA_DE_FRENTES_s2/AT-009.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-009.log` |
| AT-010 | The system **shall continue to** dar o mesmo resultado para as contas sem `tese_trecho` (os 22 casos da fatia 1), para filas sem tese, para o `incluir` sem `--tese` e para o `conta <ID> --de` | `evidence/CARTEIRA_DE_FRENTES_s2/AT-010.antes.log` | true | `evidence/CARTEIRA_DE_FRENTES_s2/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 4003 testes, 10 pulados) · `evidence/CARTEIRA_DE_FRENTES_s2/GATE.log`

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida
- [x] Avaliador de contexto fresco: N.A. (1 camada)
