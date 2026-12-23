# BUILD REPORT: CI_UMA_BATERIA, uma bateria de testes por publicação (F97)

> Quando o commit enviado à main já leva uma tag vX.Y.Z e a execução dessa tag existe, a execução da main do
> `release.yml` para em verde no job de entrada; a da tag testa e publica. Em qualquer dúvida, a main roda tudo.
> O `release` só roda com os três jobs de teste verdes, agora por escrito na condição.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CI_UMA_BATERIA |
| **Date** | 2026-12-23 |
| **Author** | build-agent (pipeline autônomo) |
| **DEFINE** | [DEFINE_CI_UMA_BATERIA.md](../features/DEFINE_CI_UMA_BATERIA.md) (1.2) |
| **DESIGN** | [DESIGN_CI_UMA_BATERIA.md](../features/DESIGN_CI_UMA_BATERIA.md) (1.1) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 5/5 (File Manifest) |
| **Files Created** | 2 novos e 3 alterados |
| **Lines of Code** | `bateria-da-main.py` 129 e `test_f97_uma_bateria.py` 353 (novos) |
| **Build Time** | 1 dia (2026-12-23) |
| **Tests Passing** | 4987 no Verify Gate final, 0 falhas, 12 pulados |
| **Agents Used** | (direct), mais 2 avaliadores de contexto fresco |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| teste do workflow | LM-001 | ✔ tratado | o teste executa o programa e avalia as condições `if` lidas do YAML |
| teste do workflow | LM-002 | ✔ tratado | os testes `test_at001_` a `test_at007_` vermelhos antes do código; 7 sabotagens pegas |
| sabotagem | LM-009, LM-089 | ✔ tratado | depois do commit, em cópia, com `cd tests` |
| documentos e logs | LM-012 | ✔ tratado | nenhum id de execução; caminhos da máquina trocados por `<temporario>` |
| saída do programa | LM-014 | ✔ tratado | UTF-8 na leitura e o laço padrão no `__main__` (A1 do avaliador) |
| `gh` de mentira | LM-034, LM-042 | ✔ tratado | entra na frente do PATH, com `gh.bat`; `WINDOWS` do `apoio.py` |
| tempo limite | LM-016 | ✔ tratado | `timeout` do `subprocess`; no Actions o programa roda no Ubuntu |
| `MANIFEST.txt` | LM-037 | ✔ tratado | os 2 arquivos novos declarados |
| main que anda | LM-081 | ✔ tratado | merge da main antes do gate final |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `release.yml` `deploy-do-sha.sh` `bateria-da-main.py`
regra: Desde a F97, a execução da main do `release.yml` pode terminar verde sem testar nem publicar, porque a da tag assumiu. **Do instead:** numa versão com tag, conferir a publicação com `deploy-do-sha.sh --branch vX.Y.Z` e a Release no ar; main verde não prova Release.
evidencia: sdd/features/DESIGN_CI_UMA_BATERIA.md (Integration Points)
ficha: —
mordeu_antes: —
>>>
```

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `release.yml` `needs` `deploy-espera-testes.py`
regra: No GitHub Actions, o `success()` implícito olha a cadeia inteira de `needs`: um job de entrada vermelho ou pulado pula também o job que publica, mesmo com os testes verdes. **Do instead:** no job que publica, exigir `needs.<job>.result == 'success'` de cada teste com `cancelled() == false`; `!cancelled()` nesse job faz o `deploy-espera-testes.py` responder NAO.
evidencia: sdd/reports/BUILD_REPORT_CI_UMA_BATERIA.md (Issues Encountered, item 1)
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | `scripts/bateria-da-main.py` | (direct) | ✅ Complete | - | cda6d043, 7dca0975 e 324d96c8 |
| 2 | `.github/workflows/release.yml` | (direct) | ✅ Complete | - | cda6d043 |
| 3 | `tests/test_f97_uma_bateria.py` | (direct) | ✅ Complete | - | cda6d043, 7dca0975 e 324d96c8 |
| 4 | `tests/test_release_workflow.py` | (direct) | ✅ Complete | - | cda6d043 |
| 5 | `MANIFEST.txt` | (direct) | ✅ Complete | - | cda6d043 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 5 arquivos, 2 deles de teste; o programa e o workflow dependem um do outro |
| Recomendação | default: um agente só, porque o risco está no encaixe entre o programa e as condições |
| Decisão do usuário | pipeline autônomo, no pedido da frente (2026-12-23) |
| Refatorar | ligado (padrão) |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `.github/workflows/release.yml`, job `release` | `cancelled() == false` no lugar de `!cancelled()` | desvio aprovado | DESIGN 1.1, Decision 3 |
| 2 | `cmd` do Verify Gate | a suíte roda por módulo, 3 processos ao mesmo tempo | desvio aprovado | DEFINE 1.1 e 1.2; nenhum AT mudou |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `scripts/bateria-da-main.py` | 129 | (direct) | ✅ | novo |
| `tests/test_f97_uma_bateria.py` | 353 | (direct) | ✅ | novo; AT-001 a AT-007 |

Alterados: `.github/workflows/release.yml`, `tests/test_release_workflow.py` e `MANIFEST.txt`.

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

| Rodada | Testes | Falhas | Causa |
|---|---|---|---|
| 1 (suíte completa sobre `7dca0975`) | 4986 | 2 (12 pulados) | `test_f16w2_saida` (A1 do avaliador, consertado) e `test_python_resolver.Limpeza` (guarda do `rm` da sessão) |
| 2 (Verify Gate, `ce8123e5`, 6 processos) | 4987 | 2 subcasos (12 pulados) | `test_f75_chave_e_data.Volta` (Issues 5) |
| 3 (Verify Gate, `c63c29db`, 6 processos) | 4987 | 1 subcaso (12 pulados) | o mesmo teste |
| 4 (Verify Gate, `50cefcc7`, 3 processos) | 4987 | 0 (12 pulados) | exit 0: `evidence/CI_UMA_BATERIA/GATE.log` |

**Status:** ✅ Pass

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** delivery-review (passo 5c) · 2026-12-23 · `sdd/bin/adversarial-review.sh`
**VERDICT do advisor:** rodada 1 com 1 médio, aplicado; rodadas 2 e 3 sem achados; o loop deu PRONTO
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_CI_UMA_BATERIA.md`
**Proveniência:** revisor openrouter:openai/gpt-6.1-sol, auditor openrouter:deepseek/deepseek-v4-flash; diversidade de modelo; 2º revisor dispensado pela regra (sem superfície de risco)

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| 1·R1 | execução da tag sem endereço autorizava a main a parar | MED | APLICADA | commit `7dca0975`; `test_at004_na_duvida_roda_tudo` |

---

## Segurança

nenhum

---

## Decidi sozinho

| Decisão | Como desfazer |
|---|---|
| A main só para quando a execução da tag existe, e não ao ver a tag | trocar a consulta pela presença da tag; volta o risco de versão sem Release |
| Execução da tag terminada em vermelho ou cancelada conta como dúvida: a main roda tudo | aceitar qualquer estado em `bateria-da-main.py` |
| O `deploy-do-sha.sh` e o `deploy-espera-testes.py` não mudaram nesta frente, porque vão no pacote do aluno | abrir uma frente para cada um |
| O Verify Gate passou de 6 para 3 processos depois de 2 rodadas vermelhas pelo mesmo teste da F75 | voltar `--paralelo 6` no DEFINE |
| O commit local `7dca0975` ficou no histórico com o nome da pasta temporária do macOS nos logs de sabotagem (sem usuário nem projeto); a versão atual está limpa | reescrever o histórico local antes do push |

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | Com `!cancelled()` no `release`, o `deploy-espera-testes.py` passou a responder NAO | `cancelled() == false`, de mesmo efeito no GitHub; o detector voltou a SIM | pequeno |
| 2 | A1 do avaliador: o programa novo não seguia o laço padrão de saída, e `test_f16w2_saida` ficava vermelho | laço padrão no `__main__` | médio: um ciclo a mais |
| 3 | A2 do avaliador: a espera podia chegar a 61 s | a última consulta usa só o tempo que resta; teste vermelho antes | pequeno |
| 4 | Uma mutação do avaliador escapou dos testes | `test_at004_evento_que_nao_diz_branch_roda_tudo` | pequeno |
| 5 | O Verify Gate ficou vermelho 2 vezes só por `test_f75_chave_e_data.Volta` (Ctrl-C, SIGTERM e SIGHUP num terminal simulado), código que a F97 não toca. O sinal que chega antes de o `read` do bash 3.2 começar a esperar se perde, e o teste para 30 s. Medido: 0 falha em 8 sozinho, 18 em 48 com 24 processos juntos (`evidence/CI_UMA_BATERIA/F75-sinal-sob-carga.log`) | gate com 3 processos em vez de 6, com os mesmos testes; o risco diminui e não some. Consertar o teste fica como sugestão de frente, porque mudaria código depois da última rodada da revisão | médio: 2 gates a mais |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| nenhum além dos 2 itens de "Drift detectado" | — | — |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (publicação)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):** PASS · ciclos: 2 · achados: 2 no ciclo 1 (resolvidos) e 1 informativo no ciclo 2 · `AVALIACAO_CI_UMA_BATERIA_20261223-1555.md`

Com 1 camada o avaliador não é exigido; rodou porque o pedido da frente manda. O ciclo 1 (`NEEDS_WORK`) está em
`AVALIACAO_CI_UMA_BATERIA_20261223-1441.md`. O informativo B1 (aviso "commit sem tag" quando o commit não existe no
clone; a decisão é a segura) fica como está.

---

## Acceptance Test Verification

As 7 sabotagens do DESIGN, sobre o código final, derrubaram o teste certo: `evidence/CI_UMA_BATERIA/AT-00N.sabotagem.log`.

O AT-007 é um "continua como está": o par da tabela é o `test_release_workflow.py`, verde no commit eda70aad e verde
com a F97. A parte nova (permissões e tempos do job de entrada, `test_at007_*`) tem o próprio par:
`evidence/CI_UMA_BATERIA/AT-007.novo.antes.log` vermelho e `AT-007.novo.log` verde.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a execução da main começa num commit cuja maior tag vX.Y.Z tem execução do `release.yml` por push, no mesmo commit, na fila, rodando ou terminada em verde, the system **shall** pular os três jobs de teste e o `release`, terminar sem job vermelho e imprimir um aviso com a tag e o endereço da execução dela | `evidence/CI_UMA_BATERIA/AT-001.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-001.log` |
| AT-002 | **When** a execução da main começa num commit sem tag vX.Y.Z (inclusive com tag fora do padrão, como v2.3.0-rc1), the system **shall** rodar os três jobs de teste e, com os três verdes, o `release` | `evidence/CI_UMA_BATERIA/AT-002.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-002.log` |
| AT-003 | **While** a execução é de uma tag, the system **shall** rodar os três jobs de teste e, com os três verdes, o `release`, com o passo de entrada verde, vermelho ou pulado, e com qualquer saída dele | `evidence/CI_UMA_BATERIA/AT-003.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-003.log` |
| AT-004 | **If** há dúvida (consulta que falha, sai do tempo ou devolve resposta ilegível; tag sem execução; execução de outro commit, de outro evento ou terminada sem verde; estado desconhecido; git que falha; job de entrada vermelho ou sem saída), **then** the system **shall** rodar na main os três jobs de teste e, com os três verdes, o `release` | `evidence/CI_UMA_BATERIA/AT-004.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-004.log` |
| AT-005 | **If** algum dos três jobs de teste termina vermelho, cancelado ou pulado, **then** the system **shall** não rodar o `release`, na main e na tag | `evidence/CI_UMA_BATERIA/AT-005.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-005.log` |
| AT-006 | **If** a execução da tag ainda não aparece na primeira consulta, **then** the system **shall** consultar de novo por no máximo 60 s e, sem achar, rodar tudo | `evidence/CI_UMA_BATERIA/AT-006.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-006.log` |
| AT-007 | The system **shall continue to** dar escrita só ao job `release`, manter uma fila por ref sem cancelar, e manter iguais aos de hoje os passos dos jobs de teste e do `release` (versão, pacote, atestado, Release e branch `publicada`) | `evidence/CI_UMA_BATERIA/AT-007.antes.log` | true | `evidence/CI_UMA_BATERIA/AT-007.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 na 3ª rodada, sobre `50cefcc7` (a árvore juntada com a main da v2.71.2) · `evidence/CI_UMA_BATERIA/GATE.log` · as 2 rodadas vermelhas estão em `GATE-rodada-1.log` e `GATE-rodada-2.log`

**Sem prova ainda:** uma bateria só por publicação, a Release no ar e o `actions: read` com o token do job (A-004) só
se provam na primeira publicação que dispare a main e a tag. O resultado vai para a ficha da F97.

---

## Final Status

### Overall: ✅ COMPLETE

**Completion Checklist:**

- [x] All tasks from manifest completed
- [x] All verification checks pass
- [x] All tests pass
- [x] No blocking issues
- [x] Acceptance tests verified — todo `true` com evidência lida (nenhum "por raciocínio")
- [x] Avaliador de contexto fresco: PASS com `AVALIACAO_*.md` persistido
- [x] Pronto para a `sdd-release`

---

## Next Step

**If Complete:** `sdd-release` da F97: a main para quando a execução da tag vai testar e publicar.
