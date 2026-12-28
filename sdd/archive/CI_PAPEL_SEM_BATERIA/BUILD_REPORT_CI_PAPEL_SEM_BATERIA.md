# BUILD REPORT: CI_PAPEL_SEM_BATERIA, push só de papel da fila não roda a bateria (F104)

> Um push na main que só mexe em papel da fila passa a usar 2 jobs do `publish-gate.yml` (a entrada e a varredura dos
> documentos), e não 18. Qualquer outro push, pull request, disparo manual ou dúvida roda a bateria inteira.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_PAPEL_SEM_BATERIA |
| **Date** | 2026-12-28 |
| **Author** | build-agent (pipeline autônomo) |
| **DEFINE** | [DEFINE_CI_PAPEL_SEM_BATERIA.md](../features/DEFINE_CI_PAPEL_SEM_BATERIA.md) (1.1) |
| **DESIGN** | [DESIGN_CI_PAPEL_SEM_BATERIA.md](../features/DESIGN_CI_PAPEL_SEM_BATERIA.md) (1.2) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 8/8 (File Manifest) |
| **Files Created** | 2 novos e 6 alterados |
| **Lines of Code** | `papel-sem-bateria.py` 129 e `test_f104_papel_sem_bateria.py` 446 (novos) |
| **Build Time** | 1 dia (2026-12-28) |
| **Tests Passing** | 5111 no teste final, 0 falhas, 12 pulados |
| **Agents Used** | executores de contexto fresco, um por tarefa, e 1 avaliador |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| teste do workflow | LM-001 | ✔ tratado | o teste executa o programa e a varredura, e avalia as condições `if` lidas do YAML |
| teste do workflow | LM-002 | ✔ tratado | testes vermelhos na versão anterior; 8 sabotagens pegas |
| sabotagem | LM-009, LM-089, LM-080 | ✔ tratado | depois do commit, em cópia sem `.git`, com `cd tests` |
| documentos e logs | LM-012 | ✔ tratado | CPF montado em pedaços; nenhum id de execução; caminhos da máquina trocados por `<temporario>` |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os 2 arquivos novos declarados |
| lista de papel | LM-045 | ✔ tratado | a conferência usa o `.gitattributes` real num repositório de teste |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `publish-gate.yml` `papel-sem-bateria.py` `gh run list`
regra: Desde a F104, uma execução verde do `publish-gate.yml` na main pode não ter rodado teste nenhum, porque o push era só papel da fila. **Do instead:** para saber se um commit de código passou, olhar o job `gate` da execução dele; `skipped` não é verde.
evidencia: sdd/features/DESIGN_CI_PAPEL_SEM_BATERIA.md (Decision 1)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `rglob` `os.walk` `MANIFEST.txt` `tests/`
regra: Teste que varre o repositório inteiro lê também a fila e os documentos: um texto da fila reprova a bateria do próximo push de código, de outra pessoa. **Do instead:** teste que promete conferir o pacote lê a lista do `MANIFEST.txt`.
evidencia: sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/MEDIDA-A002.log
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `scripts/papel-sem-bateria.py` | executor fresco | ✅ Complete | - | 43113e7c; ajustes em 71be0be7 e no commit dos achados R2 e R3 |
| 2 | `.github/workflows/publish-gate.yml` | executor fresco | ✅ Complete | - | b87b3690 |
| 3 | `tests/test_f17_textos.py` | executor fresco | ✅ Complete | - | 59816f73 |
| 4 | `tests/test_release_workflow.py` | executor fresco | ✅ Complete | - | c90b1403 |
| 5 | `tests/test_f97_uma_bateria.py` | executor fresco | ✅ Complete | - | c7555f0d |
| 6 | `tests/test_f104_papel_sem_bateria.py` | executor fresco | ✅ Complete | - | 42b7a6ee; ajustes nos mesmos commits do item 1 |
| 7 | `MANIFEST.txt` | executor fresco | ✅ Complete | - | 47afe875 |
| 8 | `tests/test_seguranca_catalogo.py` | (direct) | ✅ Complete | - | 71be0be7 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 8 arquivos, 5 deles de teste; o programa, o workflow e os testes dependem um do outro |
| Recomendação | piloto (`sdd-drive`), um executor fresco por tarefa |
| Decisão do usuário | pipeline autônomo, no pedido da frente (2026-12-28) |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `tests/test_seguranca_catalogo.py` | lia o repositório inteiro, com a fila; não estava no File Manifest | revisar a spec | DESIGN 1.1, item 8 |
| 2 | lista de papel | `DEFINE_*.md` guardado em pasta da fila é medido por um teste da F87 | revisar a spec | DEFINE 1.1 e DESIGN 1.1 |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/papel-sem-bateria.py` | 129 | executor fresco | ✅ | novo |
| `tests/test_f104_papel_sem_bateria.py` | 446 | executor fresco | ✅ | novo; AT-001 a AT-008 |

Alterados: `.github/workflows/publish-gate.yml`, `MANIFEST.txt`, `tests/test_f17_textos.py`, `tests/test_f97_uma_bateria.py`,
`tests/test_release_workflow.py` e `tests/test_seguranca_catalogo.py`.

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio. Landmines, drift e smoke também saem pulados: o `sdd/config.yaml` desta pasta é local e só liga o
encadeamento das etapas.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Falhas | Causa |
|---|---|---|---|
| medida: suíte num clone da versão anterior com o papel trocado | 5079 | 3 (12 pulados) | os 2 testes que dependiam do papel e o `test_python_resolver.Limpeza`: `evidence/CI_PAPEL_SEM_BATERIA/MEDIDA-A002.log` |
| avaliador: suíte num clone do código final com o papel trocado | 5111 | 4 | 3 testes de prazo sob carga, verdes sozinhos, e o `test_python_resolver.Limpeza`: `evidence/CI_PAPEL_SEM_BATERIA/AVAL-suite-papel-trocado.log` |
| teste final do piloto, `8174735f` | 5111 | 0 (12 pulados) | exit 0: `evidence/CI_PAPEL_SEM_BATERIA/DRIVE-gate-r1.log` |

**Status:** ✅ Pass

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** plan-review (DESIGN) e delivery-review (código) · 2026-12-28 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** DESIGN com 2 rodadas sem achados; código com 2 rodadas, 0 achado aberto, loop em PRONTO
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CI_PAPEL_SEM_BATERIA.md`
**Proveniência:** revisor openrouter:openai/gpt-6.1-sol, no lugar do `codex` configurado, que está sem crédito; 2º revisor claude; auditor openrouter:deepseek/deepseek-v4-flash; diversidade de modelo

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1·R1 e 2·R1 | o `bateria-da-main.py` poderia ler o verde do publish-gate | MED e HIGH | REBATIDA_EVIDENCIA | `scripts/bateria-da-main.py:56` só consulta o `release.yml` |
| 1·R2 | a busca de leituras não via função leitora | LOW | APLICADA | `test_at007_a_busca_acha_cada_forma_de_ler` |
| 1·R3 | a exceção dependia da caixa das letras | LOW | APLICADA | `test_at007_excecao_com_outra_caixa_e_codigo` |
| 1·N1 | a varredura poderia olhar o commit errado | HIGH | REBATIDA_EVIDENCIA | sem `concurrency`; o checkout é o do próprio push |
| 1·N2 | a lista não excluiria outras pastas de documento | MED | REBATIDA_EVIDENCIA | `scripts/papel-sem-bateria.py:25` é lista de permissão |
| 2·N1 | falha ao gravar a saída | MED | REBATIDA_EVIDENCIA | exceção deixa a entrada vermelha, e a bateria roda |

---

## Segurança

nenhum

---

## Decidi sozinho

| Decisão | Como desfazer |
|---|---|
| A lista de papel inclui contas, investigações, apontamentos e `TESE.md`, porque o gravador os envia no mesmo commit | tirar a pasta de `PAPEL`, em `scripts/papel-sem-bateria.py` |
| Só `.md` é papel; apagar papel e código posto e tirado no mesmo push rodam a bateria | aceitar o estado `D` em `papel_neutro` |
| `DEFINE_*.md` guardado numa pasta da fila conta como código | tirar o `(?!(?i:DEFINE_))` da lista |
| `test_f17_textos.py` e `test_seguranca_catalogo.py` leem só o pacote; `sdd/kb/`, `sdd/precos/` e `GOVERNANCA_PADRAO.md` saem dessas duas buscas | reverter 59816f73 e a parte do 71be0be7 |
| A varredura dos documentos virou um job próprio: push de código passa de 18 para 20 jobs | devolver o passo ao job `gate` |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | Dois testes liam a fila inteira e um termo escrito nela reprovaria o próximo push de código | passam a ler o `MANIFEST.txt` | pequeno |
| 2 | `test_python_resolver.Limpeza` reprova dentro do Claude Code, pela proteção do `rm` da sessão | o teste final rodou sem a proteção só nesse comando, com autorização do Roberto em 2026-12-28; o teste sozinho também rodou uma vez assim, na preparação, fora da autorização | médio |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| nenhum além dos 2 itens de "Drift detectado" | — | — |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (CI)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 1 · achados: 2 leves, de cobertura de teste (nenhum teste protege o `--ignore-submodules=none` nem o link que volta a ser arquivo comum; o programa acerta os dois casos), pendências da ficha · `AVALIACAO_CI_PAPEL_SEM_BATERIA_20261228-1205.md`

Com 1 camada o avaliador não é exigido; rodou porque o pedido da frente manda.

---

## Acceptance Test Verification

As 8 sabotagens do DESIGN, sobre o código final, derrubaram o teste certo: `evidence/CI_PAPEL_SEM_BATERIA/AT-00N.sabotagem.log`.

O AT-008 é um "continua como está": o par da tabela é o `test_release_workflow.py`, verde antes e depois. A parte nova
(`test_at008_*`) tem o próprio par: `AT-008.novo.antes.log` vermelho e `AT-008.novo.log` verde.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** um push na main só cria ou altera papel da lista, em um ou mais commits, the system **shall** pular os três jobs de teste, rodar a varredura dos documentos e imprimir o motivo | `evidence/CI_PAPEL_SEM_BATERIA/AT-001.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-001.log` |
| AT-002 | **If** um push só de papel traz segredo ou CPF válido num documento, **then** the system **shall** terminar com o job da varredura vermelho | `evidence/CI_PAPEL_SEM_BATERIA/AT-002.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-002.log` |
| AT-003 | **If** algum commit do push mexe em arquivo fora da lista, em qualquer posição e mesmo desfeito por outro commit do mesmo push, **then** the system **shall** rodar os três jobs de teste | `evidence/CI_PAPEL_SEM_BATERIA/AT-003.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-003.log` |
| AT-004 | **If** há dúvida (ver Regras), **then** the system **shall** rodar os três jobs de teste | `evidence/CI_PAPEL_SEM_BATERIA/AT-004.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-004.log` |
| AT-005 | **While** o evento é `pull_request` ou `workflow_dispatch`, the system **shall** rodar os três jobs de teste, com qualquer resultado e qualquer saída da entrada | `evidence/CI_PAPEL_SEM_BATERIA/AT-005.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-005.log` |
| AT-006 | **If** o arquivo tem nome só parecido com o da lista, foi apagado, renomeado de código para papel, virou link ou ficou executável, **then** the system **shall** rodar os três jobs de teste | `evidence/CI_PAPEL_SEM_BATERIA/AT-006.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-006.log` |
| AT-007 | **If** o papel é lido por algum teste ou vai no pacote (sem `export-ignore`), **then** the system **shall** tratá-lo como código | `evidence/CI_PAPEL_SEM_BATERIA/AT-007.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-007.log` |
| AT-008 | The system **shall continue to** testar e publicar a versão com tag pelo `release.yml` sem mudança, e manter no `publish-gate.yml` as mesmas conferências, só leitura, sem cancelar execução em andamento | `evidence/CI_PAPEL_SEM_BATERIA/AT-008.antes.log` | true | `evidence/CI_PAPEL_SEM_BATERIA/AT-008.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 na 1ª rodada, sobre `8174735f` · `evidence/CI_PAPEL_SEM_BATERIA/DRIVE-gate-r1.log`

**Sem prova ainda:** que o `github.event.before` traz a ponta anterior da main e que uma gravação da fila usa só 2 jobs. As
duas coisas só se provam no GitHub, no push desta mudança e na gravação do encerramento.

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**If Complete:** `sdd-release` da F104: push na main, sem tag e sem versão nova.
