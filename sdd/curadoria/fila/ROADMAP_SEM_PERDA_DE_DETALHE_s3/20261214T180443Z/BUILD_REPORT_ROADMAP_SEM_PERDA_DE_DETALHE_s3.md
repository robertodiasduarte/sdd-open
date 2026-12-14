# BUILD REPORT: ROADMAP_SEM_PERDA_DE_DETALHE_s3 — fatia 3 da F62, a fatia planejada na fila

> A fatia planejada na fila (F62, fatia 3): o verbo `fatia` do gravador inclui, edita e descarta uma linha em
> `sdd/fatias/<ID>.md`, com o código `s<m>` dado pelo gravador e o descarte com motivo, sem apagar; o estado
> (publicada, em construção, planejada) é derivado do disco; `roadmap.sh fatias <ID>`, a linha `fatias:` do `estado`, a
> próxima ação e o fim do Prompt de início leem o arquivo; e, em todo verbo, o gravador igual a uma versão antiga do da
> branch padrão recusa (D-5, I-46). `sdd-roadmap` 1.9.0, `sdd-release` 2.32.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s3 |
| **Date** | 2026-12-14 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md](../features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md) |
| **DESIGN** | [DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md](../features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md) |
| **Status** | Complete |

revisão do DESIGN: sem rodada (o `review-design` disse DISPENSAVEL; a revisão externa rodou sobre o código final).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 10/10 |
| **Files Created** | 2 (`sdd/bin/fatias.py`, `tests/test_f62_fatia.py`), mais 19 alterados |
| **Lines of Code** | cerca de 1400 inserções em código, testes, skills e docs |
| **Build Time** | 1 sessão (2026-12-14) |
| **Tests Passing** | 55 testes da s3; F62 inteira (107) e vizinhas da fila OK; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as linhas de `sdd/bin/fatias.py` e `tests/test_f62_fatia.py` no mesmo commit dos arquivos |
| `.agents/skills/sdd-release/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '2.31.2'` nos tests/, na skill e no `references/MODO_INICIANTE.md`: os 9 testes e as 4 linhas trocados para 2.32.0; a skill não tem `manifest.json`, `evals/cases.json` nem CHANGELOG próprio; `check-versions.py --base origin/main` VERDE |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '1.8.0'` sem teste que o fixe; versão, linha de versão e **Abertura** em 1.9.0 |
| `.agents/skills/sdd-release/SKILL.md` | LM-038 | ✔ tratado | a frase do handoff entrou numa linha existente: continua com 493 linhas (teto 500) |
| `tests/test_f62_fatia.py` | LM-012 | ✔ tratado | o CPF e o e-mail de teste nascem em tempo de execução, como na s1 e na s2 |
| (nenhum arquivo gerado) | LM-022 | N.A. | nenhum gerador nesta fatia |

---

## Candidatos ao playbook

nenhum

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log` numa cópia da `origin/main` com o teste final e o mesmo comando; AT-009 verde antes |
| 2 | `sdd/bin/fatias.py`: molde, leitura, ciclo, linha e arquivo depois de incluir, trocar e mover | (direct) | ✅ Complete | - | um lugar só para o gravador e o leitor |
| 3 | verbo `fatia` no gravador: opções, recusas, código, varredura, reenvio, uso | (direct) | ✅ Complete | - | 3 operações; "mover" é opção do editar |
| 4 | `conferir_versao` em todo verbo | (direct) | ✅ Complete | - | o gravador e 4 vizinhos contra o histórico de `sdd/bin/<nome>` na padrão |
| 5 | `roadmap.sh fatias`, `fatias --checar`, estado derivado, linha `fatias:`, próxima ação, bloco no `ficha --prompt` | (direct) | ✅ Complete | - | quadro e `--json` não leem `sdd/fatias/` |
| 6 | `sdd-roadmap` 1.9.0 | (direct) | ✅ Complete | - | seção "Fatia planejada" e a recusa por versão antiga |
| 7 | `sdd-release` 2.32.0 e `references/MODO_INICIANTE.md` | (direct) | ✅ Complete | - | o handoff cita `roadmap.sh fatias <ID>`, condicional ao script |
| 8 | `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | (direct) | ✅ Complete | - | o verbo, a versão do gravador e `sdd/fatias/` no caminho do G14 |
| 9 | `tests/test_f62_fatia.py`, os 9 testes de versão e `MANIFEST.txt` | (direct) | ✅ Complete | - | AT-001 a AT-010 |
| 10 | revisão do código | (direct) | ✅ Complete | - | 5 rodadas: 8 achados aplicados (rodadas 1 a 4), 3 do auditor rebatidos com prova; rodada 5 sem achados |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 19 arquivos, acoplados (o gravador e o leitor importam o mesmo `fatias.py`; skills e docs citam o uso; 9 testes fixam a versão da `sdd-release`) |
| Recomendação | default — um autor mantém o molde da linha igual no gravador, no leitor e nos testes |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-14 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `sdd/bin/roadmap-gravar.sh` | o reenvio do editar e do descartar confere a linha e a posição pedidas, não o arquivo inteiro (revisão, rodada 1, R3) | desvio aprovado | coberto pelo AT-007 |
| 2 | `sdd/bin/roadmap-gravar.sh` | o histórico da versão usa `--full-history -m` (revisão, rodada 1, R1) | desvio aprovado | coberto pelo AT-008 |
| 3 | `sdd/bin/fatias.py` | o sufixo de descarte é o primeiro da linha; cada linha guarda o próprio fim de linha (revisão, rodadas 1, 3 e 4) | desvio aprovado | coberto pelo AT-002 |
| 4 | `sdd/bin/roadmap.sh` | o Prompt de início traz as publicadas só do ledger e o ⚠️ da dependência (revisão, rodadas 2 e 4) | desvio aprovado | coberto pelo AT-006 |
| 6 | `sdd/bin/roadmap.sh` e `sdd/bin/roadmap-gravar.sh` | o raio de impacto da release: as fatias somam todas as features da frente (antes só a última, o que fazia uma publicada voltar a planejada), e a conferência de versão cobre `carteira.sh` e `docs-varredura.py`; o contrato e `docs/cli-conventions.md` atualizados | desvio aprovado (DEFINE 1.3, DESIGN 1.1) | AT-001, AT-003, AT-005, AT-008, AT-010; vermelho antes em `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R6-R1-RAIO.antes.log` |
| 5 | tabela de sabotagens do DESIGN | os trechos exatos fixados no código real (o do AT-002 mudou na rodada 3) | revisar a spec | os 4 logs citam o trecho usado |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/fatias.py` | 192 | (direct) | ✅ | o molde da linha, num lugar só |
| `tests/test_f62_fatia.py` | 665 | (direct) | ✅ | AT-001 a AT-010 |
| `sdd/reports/evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/` | - | (direct) | ✅ | antes, depois, sabotagens, gate e o vermelho de cada conserto da revisão |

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
s3: 55 testes OK. F62 inteira (anexo, decisao, fatia): 107 OK. Vizinhas da fila (F33, F38, F40, F53, F59) e os
9 testes de versão: OK. Suíte inteira: dentro do Verify Gate (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (e0f7fa0). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-14 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** APROVADO na rodada 5, revisor e auditor completos, 0 achados (`sdd-fluxo.sh loop`: PRONTO)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol) nas 5 rodadas; auditor `openrouter:deepseek/deepseek-v4-flash` nas 5 (chave carregada só no comando); nenhuma engine trocada; revisor2 dispensado nas 5 (sem superfície de risco)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | R1: a versão antiga trocada num merge passava como "difere" | HIGH | APLICADA | `EXTERNAL_REVIEW_20261214-053147`; `test_versao_antiga_trocada_num_merge_tambem_recusa`, vermelho antes |
| 1 | R2: um motivo com "· descartada <data>:" no meio confundia o leitor | MED | APLICADA | `test_motivo_com_outro_descarte_no_meio_le_inteiro`, vermelho antes |
| 1 | R3: o reenvio recusava a edição já aplicada quando outra linha também mudou | MED | APLICADA | `test_o_mesmo_pedido_ja_na_padrao_com_outra_linha_nova_sai_0`, vermelho antes |
| 2 | R1: o Prompt de início não trazia as publicadas que só têm ledger | MED | APLICADA | `EXTERNAL_REVIEW_20261214-053917`; `test_ficha_prompt_traz_as_publicadas_so_do_ledger`, vermelho antes |
| 2 | N1 (auditor): versão antiga que sai num merge escaparia | HIGH | REBATIDA_EVIDENCIA | `--full-history -m` compara o merge com cada pai; o teste do merge passa |
| 2 | N2 (auditor): cache `FEAT_DISP` contaminada | MED | REBATIDA_EVIDENCIA | não existe `FEAT_DISP` no código; cada comando é um processo |
| 3 | R1: o fim de linha misturado era uniformizado | HIGH | APLICADA | `EXTERNAL_REVIEW_20261214-054432`; `test_fim_de_linha_misturado_fica_byte_a_byte`, vermelho antes |
| 4 | R1: a última linha sem quebra ganhava uma | MED | APLICADA | `EXTERNAL_REVIEW_20261214-055132`; `test_ultima_linha_sem_quebra_fica_sem_quebra`, vermelho antes |
| 4 | R2: o Prompt de início sem o ⚠️ da dependência que não existe | MED | APLICADA | `test_ficha_prompt_avisa_a_dependencia_que_nao_existe`, vermelho antes |
| 4 | N1 (auditor): o ciclo acusaria só uma fatia | HIGH | REBATIDA_EVIDENCIA | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/REVISAO-R4-N1.log`: as duas acusadas, exit 2 |
| 5 | sem achados (revisor e auditor) | - | - | `EXTERNAL_REVIEW_20261214-055722` |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou S10 e S17 como já atendidos (AT-004, AT-010); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | a frase nova da `sdd-release` citava o `roadmap.sh` sem a condição; o teste da F33 (frases condicionais) reprovou | reescrita com "com `sdd/bin/roadmap.sh` … sem o script, nada" | pequeno |
| 2 | 1ª versão do teste do AT-008 sobrescrevia o `roda` da base de teste | trocado por um método de outro nome | pequeno |
| 3 | o `verify-gate.sh` avisa "linha Investigação ausente" com o valor `sdd/investigacoes/F62.md · conferida em …` (só reconhece `INVESTIGACAO_<F>.md`, `N.A.` e `pulada`); o mesmo aviso saiu na s1 e na s2 | valor mantido, que é verdadeiro; anotado como melhoria na ficha | nenhum |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| reenvio do editar e do descartar confere a linha e a posição pedidas | revisão, rodada 1, R3 | outra linha nova no meio não vira conflito |
| histórico da versão com `--full-history -m` | revisão, rodada 1, R1 | a versão trocada num merge também recusa |
| cada linha guarda o próprio fim de linha; a última sem quebra fica sem quebra | revisão, rodadas 3 e 4 | a linha que não muda volta byte a byte |
| o Prompt de início traz as publicadas só do ledger e o ⚠️ | revisão, rodadas 2 e 4 | o mesmo que o `roadmap.sh fatias` mostra |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skills e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 4 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa roda `roadmap-gravar.sh fatia <ID> --nome <n> --entrega <e> [--depois-de s<j>] [--antes-de s<j>] --push` com uma frente da fila, the system **shall** pôr a linha `- s<m> · <n> · <e>[ · depois de s<j>]` em `sdd/fatias/<ID>.md` na `origin/<padrão>` (no fim, ou antes de `s<j>`), com `<m>` = 1 + o maior entre o arquivo, os ledgers e os documentos da feature, num commit só (`roadmap: fatia <ID> s<m>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-001.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-001.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-001.sabotagem.log` |
| AT-002 | **When** a pessoa roda `fatia <ID> s<m>` com `--nome`, `--entrega`, `--depois-de` (vazio tira), `--antes-de s<j>` ou `--fim`, the system **shall** mudar só a linha `s<m>` (e a posição dela, se pedida), manter as outras byte a byte e o código; e, **when** roda `fatia <ID> s<m> --descartar --motivo <t>`, **shall** acrescentar ` · descartada <data>: <t>` à linha, que fica no arquivo | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-002.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-002.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-002.sabotagem.log` |
| AT-003 | **If** a frente não está na fila ou não tem feature, `s<m>` não está no arquivo (editar, descartar), a fatia é publicada (descartar) ou já descartada (editar, descartar), o `s<j>` de `--depois-de` ou `--antes-de` não existe, é a própria ou fecha ciclo, o nome está vazio, passa de 80 caracteres ou tem `·`, o "o que entrega" está vazio, passa de 300 ou termina como sufixo, o motivo está vazio ou passa de 200, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada; e, se a mudança não muda nada, **shall** sair 10 | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-003.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-003.log` |
| AT-004 | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no nome, no "o que entrega" ou no motivo, inclusive com a dispensa `docs-varredura: aceito`, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-004.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-004.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-004.sabotagem.log` |
| AT-005 | **When** a frente tem fatias, `roadmap.sh fatias <ID>` **shall** listar as publicadas fora do arquivo (do ledger) e depois as linhas do arquivo, cada uma com o estado derivado (`publicada <rótulo>`, `em construção`, `planejada`, `descartada <data>: <motivo>`), o nome, o que entrega e a dependência; e `fatias --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, dependência da própria linha ou em ciclo, linha sem os campos); e, **if** uma linha depende de um código que não está no arquivo nem publicado, **then** `fatias <ID>` **shall** marcá-la com ⚠️ | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-005.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-005.log` |
| AT-006 | **When** a frente tem fatias no arquivo, `roadmap.sh estado` **shall** acrescentar à linha `fatias:` as não publicadas e não descartadas (`s<m> em construção (<nome>)`, `s<m> planejada (<nome>)`), a próxima ação de uma frente sem `proxima:` que hoje seria "decidir a próxima fatia" **shall** ser `s<m> <nome>` da primeira planejada, e `ficha <ID> --prompt` **shall** terminar com `Fatias da frente (sdd/fatias/<ID>.md):` e as fatias não descartadas | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-006.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-006.log` |
| AT-007 | **When** o 1º push é recusado porque outra sessão mudou `sdd/fatias/<ID>.md`, the system **shall**, na inclusão, refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou, e, no editar e no descartar, **shall** recusar com exit 20 se a linha `s<m>` mudou nesse meio; e, se a padrão já tem o resultado pedido, **shall** sair 0 dizendo que o envio tinha entrado | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-007.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-007.log` |
| AT-008 | **If** o gravador, ou um arquivo que ele roda ao lado (`roadmap.sh`, `decisoes.py`, o módulo das fatias, `carteira.sh`, `docs-varredura.sh` e `.py`), é igual a uma versão antiga do `sdd/bin/<nome>` no histórico da `origin/<padrão>`, **then** the system **shall** recusar com exit 2, em qualquer verbo e mesmo sem `--push`, dizendo o arquivo e como atualizar a pasta, sem enviar nada; **where** ele é diferente e fora do histórico, **shall** imprimir uma linha de aviso e gravar; e, **where** a padrão não tem o arquivo, **shall** gravar sem aviso | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-008.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-008.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-008.sabotagem.log` |
| AT-009 | The system **shall continue to** dar o mesmo `quadro`, `quadro --json`, `estado` e `ficha --prompt` sem `sdd/fatias/`, o mesmo `sdd/ROADMAP.md` depois de qualquer gravação do verbo `fatia`, e a mesma saída dos outros verbos quando o gravador é o da padrão | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-009.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-009.log` |
| AT-010 | The system **shall** documentar o verbo e a conferência de versão no `-h` do gravador e do leitor, na skill `sdd-roadmap` (quando usar; o código dado pelo gravador; o OK antes do `--push`; descartar em vez de apagar; a migração à mão de uma ficha com fatias em texto; o que fazer quando o gravador recusa por versão antiga; sem dado pessoal de terceiros no nome, no que entrega e no motivo), na `sdd-release` (o handoff cita `roadmap.sh fatias <ID>` em vez de reescrever a ordem) e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho do pedido de eliminação de dado pessoal (G14) valendo também para `sdd/fatias/` | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-010.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 4220 testes, 11 pulados, sobre `5af28ecd`) · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s3/GATE.log`

---

## Performance Notes

| Metric | Expected | Actual | Status |
|--------|----------|--------|--------|
| desempenho | N.A. (sem banco; o DEFINE marca N.A.) | - | ✅ |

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
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` — a fatia planejada na fila (F62, fatia 3)
