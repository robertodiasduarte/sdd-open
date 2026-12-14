# BUILD REPORT: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2 da F62, o verbo decisao

> O verbo `decisao` do gravador da fila (F62, fatia 2): decisão datada por acréscimo em `sdd/decisoes/<ID>.md`, com
> código `DEC-<n>` dado pelo gravador, `proposta` por padrão e `decidida` só com quem decidiu; substituir e confirmar
> gravam uma linha nova; as que valem no fim do Prompt de início; `roadmap.sh decisoes`; nada no quadro; o caminho do
> pedido de eliminação de dado pessoal no guia da fila (G14); `sdd-roadmap` 1.8.0.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 |
| **Date** | 2026-12-13 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md](../features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md) |
| **DESIGN** | [DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md](../features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md) |
| **Status** | Complete |

revisão do DESIGN: sem rodada (o DESIGN registra: a revisão externa roda sobre o código final, antes da release).

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 9/9 |
| **Files Created** | 2 (`sdd/bin/decisoes.py`, `tests/test_f62_decisao.py`), mais 7 alterados |
| **Lines of Code** | cerca de 760 inserções em código, testes, skill e docs |
| **Build Time** | 1 sessão (2026-12-13) |
| **Tests Passing** | 27 testes da s2; vizinhas do gravador OK; suíte inteira no Verify Gate |
| **Agents Used** | 0 (direct) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `MANIFEST.txt` | LM-037 | ✔ tratado | as linhas de `sdd/bin/decisoes.py` e `tests/test_f62_decisao.py` no mesmo commit dos arquivos |
| `.agents/skills/sdd-roadmap/SKILL.md` | LM-061 | ✔ tratado | `grep -rnF '1.7.1' tests` sem resultado; a skill não tem `manifest.json`, `evals/cases.json`, CHANGELOG, modo web nem modo iniciante que citem a versão |
| `tests/test_f62_decisao.py` | LM-012 | ✔ tratado | o CPF de teste nasce pelo dígito verificador em tempo de execução, como na s1 |
| (nenhum arquivo gerado) | LM-022 | N.A. | nenhum gerador nesta fatia |

---

## Candidatos ao playbook

nenhum

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | teste falhando (baseline vermelho) | (direct) | ✅ Complete | - | `AT-nnn.antes.log` numa cópia da `origin/main`; AT-009 verde antes (não regressão) |
| 2 | `sdd/bin/decisoes.py`: molde, leitura, quem vale, linha e arquivo novos | (direct) | ✅ Complete | - | um lugar só para o gravador e o leitor |
| 3 | verbo `decisao` no gravador: opções, recusas, varredura, reenvio, uso | (direct) | ✅ Complete | - | `--confirma` copia o texto da proposta |
| 4 | `roadmap.sh decisoes`, `decisoes --checar` e o bloco no `ficha --prompt` | (direct) | ✅ Complete | - | decididas primeiro, propostas depois |
| 5 | molde da ficha aponta o verbo | (direct) | ✅ Complete | - | - |
| 6 | `sdd-roadmap` 1.8.0 | (direct) | ✅ Complete | - | quando usar; o OK antes do `--push`; sem dado pessoal de terceiros |
| 7 | `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md` | (direct) | ✅ Complete | - | o verbo, os 2 limites e o caminho do G14 |
| 8 | `tests/test_f62_decisao.py` e `MANIFEST.txt` | (direct) | ✅ Complete | - | AT-001 a AT-010 |
| 9 | revisão do código | (direct) | ✅ Complete | - | 7 rodadas: 6 achados aplicados (rodadas 1 a 3 e 6), 2 do auditor rebatidos com prova; rodadas 4, 5 e 7 sem achados do revisor |

**Legend:** ✅ Complete | 🔄 In Progress | ⏳ Pending | ❌ Blocked

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 9 arquivos, acoplados (o gravador e o leitor importam o mesmo `decisoes.py`; a skill e as docs citam o uso) |
| Recomendação | default — um autor mantém o molde da linha igual no gravador, no leitor e nos testes |
| Decisão do usuário | default, pipeline autônomo pedido pelo Roberto, 2026-12-13 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | manifest do DESIGN | o projeto não tem `CHANGELOG.md` na raiz | revisar a spec | tirado do manifest; a versão vai no registro da release em `sdd/releases/` (DESIGN 1.1) |
| 2 | `sdd/bin/roadmap-gravar.sh` | os trechos das sabotagens do AT-002, AT-004 e AT-005 ajustados ao código real | revisar a spec | tabela de sabotagens do DESIGN atualizada |
| 3 | `sdd/bin/roadmap-gravar.sh` | o `--confirma` recusa uma proposta com a dispensa da varredura (revisão, rodada 1, R1) | desvio aprovado | coberto pelo AT-005 |
| 4 | `sdd/bin/roadmap-gravar.sh` | `--data ""` é data fora do molde, não hoje (revisão, rodada 1, R2) | desvio aprovado | coberto pelo AT-004 |
| 5 | `sdd/bin/decisoes.py` | o nome em "decidida por" e "proposta por" começa por caractere visível que não é "·" (revisão, rodadas 2 e 3) | desvio aprovado | coberto pelo AT-007 |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/bin/decisoes.py` | 106 | (direct) | ✅ | o molde da linha, num lugar só |
| `tests/test_f62_decisao.py` | 351 | (direct) | ✅ | AT-001 a AT-010 |
| `sdd/reports/evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/` | - | (direct) | ✅ | antes, depois, sabotagens, gate e o vermelho da revisão |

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
s2: 27 testes OK. Vizinhas do gravador (F62 anexo, F38, F33 fatia 2): OK, 108 testes com a s2.
Suíte inteira: dentro do Verify Gate (evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/GATE.log).
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (7351b18). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review · 2026-12-13 · sdd/bin/adversarial-review.sh
**VERDICT do advisor:** APROVADO na rodada 7, revisor e auditor completos, 0 achados (`sdd-fluxo.sh loop --teto 7`: PRONTO; `adversarial-review.sh --conferir`: CONFERE, diversidade vendor)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`
**Proveniência:** revisor `codex` (gpt-6.1-sol) nas 7 rodadas; auditor `openrouter:deepseek/deepseek-v4-flash` nas 7 (chave carregada só no comando); desempate `claude` na rodada 1; nenhuma engine trocada; revisor2 dispensado nas 7 (sem superfície de risco)
**Teto:** o laço tem teto de 3 rodadas; a rodada 4 conferiu o conserto leve da 3 (`--teto 4`) e a 5, o teste do AT-009 refeito para não depender do verbo novo (`--teto 5`); a 6 revisou a frente integrada sobre a main nova (outra frente publicou a v2.55.0 no meio) e achou o R1 do reenvio, conferido pela 7 (`--teto 7`)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1 | R1: o `--confirma` copiaria uma proposta editada à mão com a dispensa da varredura | HIGH | APLICADA | `EXTERNAL_REVIEW_20261213-215444`; `test_a_proposta_editada_a_mao_com_a_dispensa_nao_e_confirmada`, vermelho antes |
| 1 | R2: `--data ""` virava a data de hoje | MED | APLICADA | `test_recusa_sem_commit`, vermelho antes |
| 1 | R3: o teste sem gitleaks era pulado junto com a classe | MED | APLICADA | `test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias` |
| 1 | N1 (auditor): `sem_codigo` "não visível" | HIGH | REBATIDA_EVIDENCIA | função Python no nível do módulo; o AT-008 passa |
| 2 | R1: "decidida por" ou "proposta por" com o nome em branco passava no `--checar` e sumia do prompt | MED | APLICADA | `EXTERNAL_REVIEW_20261213-220218`; `test_checar`, vermelho antes |
| 3 | R1: o nome podia começar pelo próprio "·" | LOW | APLICADA | `EXTERNAL_REVIEW_20261213-220614`; `test_checar`, vermelho antes |
| 4 | sem achados do revisor; N1 (auditor): "substitui DEC-n" no meio do texto | HIGH | REBATIDA_EVIDENCIA | `EXTERNAL_REVIEW_20261213-220925`; o SUBST é ancorado no fim; `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/REVISAO-R4-N1.log` |
| 5 | sem achados (revisor e auditor) | - | - | `EXTERNAL_REVIEW_20261213-230605` |
| 6 | R1: no reenvio depois de um push recusado, uma linha igual já substituída contava como o 1º envio, e a decisão pedida não era gravada | HIGH | APLICADA | `EXTERNAL_REVIEW_20261214-001103`; `test_a_igual_ja_substituida_nao_conta_como_enviada`, vermelho antes |
| 7 | sem achados (revisor e auditor) | - | - | `EXTERNAL_REVIEW_20261214-001540` |

---

## Segurança

| Item | Decisão | Motivo |
|---|---|---|
| nenhum | - | o Define registrou S10 e S17 como já atendidos (AT-005, AT-004); nada recusado nem adiado |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o 1º `AT-009.antes.log` saiu vermelho: a classe tinha um teste do verbo novo | refeito só com o teste do quadro, que é o "continua igual" | pequeno |
| 2 | o `REVISAO-R1-R2-R3.antes.log` saiu com erro de lista: o zsh não divide `$var` | refeito com `bash -c` numa cópia do código de antes dos consertos | pequeno |
| 3 | os documentos da fatia saíram com a data de UTC (2026-12-14) | trocada pela data local, 2026-12-13 | pequeno |
| 4 | o 1º Verify Gate, sobre o código de antes dos consertos, foi interrompido no meio da suíte (sinal de término, rc=143), sem teste vermelho; rodava ao mesmo tempo que a revisão | refeito sozinho, sobre o código final | médio |
| 5 | os `AT-nnn.antes.log` rodavam o comando sem o `-v` do log de depois, e o teste do `encerrar` (AT-009) usava o verbo novo para preparar a decisão, o que o fazia falhar na main; o `report-lint` recusou | os 10 refeitos numa cópia da `origin/main` com o teste final e o mesmo comando: 9 vermelhos (exit 1) e o AT-009 verde; o teste do `encerrar` passou a gravar a decisão direto no repositório de teste, como o do quadro | médio |
| 6 | outra frente publicou a v2.55.0 na main no meio da release, mexendo na mesma linha de versão da `sdd-roadmap` (1.7.2, com a linha de abertura) | os commits da frente refeitos sobre a main nova; a skill ficou na 1.8.0 com a linha de abertura apontando 1.8.0; esta fatia sai na v2.56.0; revisão (rodadas 6 e 7) e Verify Gate refeitos na base integrada | médio |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| o `--confirma` recusa uma proposta com a dispensa da varredura | revisão, rodada 1, R1 | uma proposta editada à mão não vira decidida com a dispensa |
| `--data ""` recusado como data fora do molde | revisão, rodada 1, R2 | vale também em `encerrar` e `descartar` |
| o pulo por falta do gitleaks só nos testes que precisam dele | revisão, rodada 1, R3 | o caminho sem gitleaks roda sempre |
| no reenvio, só a linha que ainda vale conta como o 1º envio | revisão, rodada 6, R1 | coberto pelo AT-008 |
| o molde exige um nome visível depois de "por" | revisão, rodadas 2 e 3 | um arquivo editado à mão com o nome em branco dá erro no `--checar` e o aviso no prompt |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (o projeto não tem `sdd/config.yaml` com `layers:`; é o próprio pacote: scripts, skill e docs)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código e as 3 sabotagens.

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a pessoa roda `roadmap-gravar.sh decisao <ID> --texto <t> --push` com uma frente da fila, the system **shall** acrescentar a linha `- DEC-<n> · <hoje> · proposta · <t>` a `sdd/decisoes/<ID>.md` na `origin/<padrão>` num commit só (`roadmap: decisao <ID> DEC-<n>`), criando o arquivo com o cabeçalho na 1ª vez, sem mudar `sdd/ROADMAP.md` nem a pasta de trabalho; e, sem `--push`, **shall** mostrar o diff e não enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-001.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-001.log` |
| AT-002 | The system **shall** dar a cada linha o código 1 + o maior `DEC-<n>` do arquivo, manter as linhas anteriores byte a byte, gravar `decidida por <quem>` com `--decidida --por`, `proposta por <quem>` com só `--por`, e a data do `--data` quando ela vem | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-002.sabotagem.log` |
| AT-003 | **When** a pessoa passa `--substitui DEC-<m>` (que vale), the system **shall** terminar a linha nova em ` · substitui DEC-<m>`; e, **when** passa `--confirma DEC-<m> --por <quem>` (uma proposta que vale), **shall** gravar `decidida por <quem>` com o texto de `DEC-<m>` idêntico e ` · substitui DEC-<m>` | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-003.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-003.log` |
| AT-004 | **If** a frente não está na fila, `--decidida` ou `--confirma` vêm sem `--por`, o alvo de `--substitui` ou `--confirma` não existe ou já não vale, `--confirma` aponta uma decidida ou vem com `--texto`, `--substitui` ou `--decidida`, o texto está vazio, passa de 500 caracteres ou termina em `· substitui DEC-<n>`, o `--por` passa de 60 caracteres ou tem ` · `, ou a data está fora do molde ou no futuro, **then** the system **shall** recusar (exit 2, ou 64 no erro de uso) com o conserto e sem enviar nada | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-004.sabotagem.log` |
| AT-005 | **If** a varredura acha segredo, e-mail de pessoa ou CPF/CNPJ válido no texto ou no `--por`, inclusive com a dispensa `docs-varredura: aceito` na mesma linha, **then** the system **shall** recusar com exit 2 sem o trecho; **where** a varredura sai NÃO CONFERIDO, **shall** recusar sem `--aceito-nao-conferido` e, com ele, ainda aplicar as regras próprias da varredura | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.log` · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-005.sabotagem.log` |
| AT-006 | **When** a frente tem decisões na branch padrão, `roadmap.sh ficha <ID> --prompt` **shall** imprimir, depois do prompt e da linha dos anexos, uma linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as decididas que valem e, sob `Propostas, a confirmar com a pessoa:`, as propostas que valem, sem as substituídas; e, sem arquivo, **shall** imprimir o mesmo de hoje | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-006.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-006.log` |
| AT-007 | **When** a pessoa roda `roadmap.sh decisoes <ID>`, the system **shall** listar todas as linhas com `vale` ou `substituída por DEC-<m>`; e `decisoes --checar <arquivo>` **shall** sair 0 no molde e 2 com a linha e o motivo fora dele (código repetido, substitui de código que não existe, linha sem os campos) | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-007.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-007.log` |
| AT-008 | **When** o 1º push é recusado porque outra sessão acrescentou uma decisão à mesma frente, the system **shall** refazer a linha sobre a padrão nova com o próximo código e dizer que o código mudou; **if** o alvo de `--substitui` ou `--confirma` deixou de valer nesse meio, **then** **shall** recusar com exit 2; e, se a padrão já tem a linha pedida, **shall** sair 0 dizendo que o envio tinha entrado | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-008.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-008.log` |
| AT-009 | The system **shall continue to** dar o mesmo `quadro` e `quadro --json` com e sem `sdd/decisoes/`, a mesma chave `decisao:` da fila nos verbos `encerrar` e `descartar`, e a mesma saída dos outros verbos | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-009.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-009.log` |
| AT-010 | The system **shall** documentar o verbo no `-h` do gravador, na skill `sdd-roadmap` (quando usar; `proposta` por padrão e `decidida` só com a resposta da pessoa; o OK antes do `--push`; sem dado pessoal de terceiros; a diferença da chave `decisao:` da fila), no molde da ficha (seção "Decisões") e em `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`, com o caminho para um pedido de eliminação de dado pessoal (G14) e os 2 limites conhecidos | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-010.antes.log` | true | `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/AT-010.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 (`--strict`, 4164 testes, 11 pulados, sobre o código final `b73ba29`) · `evidence/ROADMAP_SEM_PERDA_DE_DETALHE_s2/GATE.log`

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

**If Complete:** `sdd-release` — o verbo `decisao` do gravador (F62, fatia 2)
