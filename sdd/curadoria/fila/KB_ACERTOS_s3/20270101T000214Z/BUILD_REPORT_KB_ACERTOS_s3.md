# BUILD REPORT: KB_ACERTOS_s3 (F107 s3)

> O Starter está gerado com a `sdd-kb` 2.6.0, e o relatório de custo volta a mostrar valor para o Opus 5.6 e o Sonnet 5.6.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_ACERTOS_s3 |
| **Date** | 2026-12-31 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_KB_ACERTOS_s3.md](../features/DEFINE_KB_ACERTOS_s3.md) (1.2, 9 ATs) |
| **DESIGN** | [DESIGN_KB_ACERTOS_s3.md](../features/DESIGN_KB_ACERTOS_s3.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 4/4 |
| **Files Created** | conferidor, teste final e registro da geração do Starter |
| **Lines of Code** | 276 linhas de conferência; 4 linhas de preço |
| **Build Time** | 1 dia (2026-12-31) |
| **Tests Passing** | Verify Gate exit 0 na 1ª rodada: 9 critérios e 200 testes que já existiam; suíte inteira em Verification Results |
| **Agents Used** | 4 executores e 1 avaliador, em contexto fresco |

---

## Landmines lidas no build

Varredura em 2026-12-31 por precos, starter, custo-feature, publish-gate, evidence e HOME.

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| Gate que só acha a frase | LM-001 | ✔ tratado | o preço é provado rodando o programa de custo; o Starter, gerando de novo |
| Asserção que não avalia nada | LM-002 | ✔ tratado | vermelho medido antes no ensaio e 9 sabotagens, todas acusadas |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | `docs-varredura.sh` verde |
| Módulos ao mesmo tempo derrubam teste de tempo | LM-031 | ✔ tratado | 6 processos em 12 núcleos, com a suíte num clone |
| Texto de skill que o Starter gera | LM-035 | N.A. | nenhuma skill mudou |
| Teste que se pula sem histórico do git | LM-080 | ✔ tratado | o conferidor conta teste pulado como falha |

---

## Candidatos ao playbook

```text
<<<CANDIDATO_PLAYBOOK
secao: Reviews / harness
sup: `adversarial-review.sh` `sdd/reports/` `diff.patch`
regra: a revisão externa não envia `sdd/reports/`: um conferidor ou relatório que mora ali vira achado grave de "arquivo que não existe". **Do instead:** quando a entrega inclui arquivo em `sdd/reports/`, confira antes em `diff.patch` o que foi enviado, e rebata com o commit que criou o arquivo e o log em que ele rodou.
evidencia: sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s3.md
ficha: —
mordeu_antes: —
>>>
```

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Notes |
|---|------|-------|--------|-------|
| 1 | conferidor e teste final | @general-purpose, contexto fresco | ✅ Complete | commit 4fce9766 |
| 2 | preços e lista de modelos | @general-purpose, contexto fresco | ✅ Complete | commit 72d3f8f2 |
| 3 | custo da s1 e da s2 | @general-purpose, contexto fresco | ✅ Complete | commit 65dfd3be |
| 4 | geração do Starter | @general-purpose, contexto fresco | ✅ Complete | commit b39f9bb8; no clone, 7ab714b |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 4 tarefas, texto pronto no anexo |
| Recomendação | default |
| Decisão do usuário | default, pela condução até o fim pedida por Roberto Dias Duarte em 2026-12-31 |
| Refatorar | ligado (padrão); nada a refatorar |

---

## Drift detectado

nenhum prompt fora do inventário.

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/reports/evidence/KB_ACERTOS_s3/conferir.py` | 237 | @general-purpose | ✅ | AT-001 a AT-009 |
| `sdd/reports/evidence/KB_ACERTOS_s3/gate.sh` | 39 | @general-purpose | ✅ | 55 partes, 6 ao mesmo tempo |
| `sdd/reports/evidence/KB_ACERTOS_s3/STARTER.md` | 37 | @general-purpose | ✅ | registro da geração |

---

## Verification Results

### Lint e tipos

lint: slot vazio

### Testes

| Test | Result |
|------|--------|
| Verify Gate, rodada 1 | ✅ exit 0 (`evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log`) |
| Sabotagens | ✅ 9 de 9 acusadas (`evidence/KB_ACERTOS_s3/SABOTAGENS.log`) |
| `docs-varredura` | ✅ verde |
| Suíte inteira, num clone do código final junto com a main | 1401 partes, 5795 testes, 18 pulados e 3 falhas. Uma é a conhecida `test_python_resolver.Limpeza`, que só reprova na sessão do agente. As outras 2, em `test_checar.TestRemoto`, passaram do limite de 12 s por até 0,25 s com a máquina carregada; repetidas sozinhas, com o mesmo limite, 14 de 14 passaram (`evidence/KB_ACERTOS_s3/SUITE.log`) |

---

## Qualidade (avisos)

> Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH)

### Duplicação

- não medido: jscpd ausente (não está no PATH)

---

## Advisor Ledger

Detalhe em `sdd/reviews/LEDGER_REVISAO_KB_ACERTOS_s3.md`. Uma rodada, US$ 0,0184.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|------------|----------|-----------|
| 1 | rodada 1: 2 graves e 1 médio, todos "arquivo que não existe" | HIGH | REBATIDA_EVIDENCIA | `evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log` |

---

## Segurança

nenhum

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 2 | Quatro logs do avaliador traziam o caminho da máquina na 1ª linha | trocado por `<pasta temporária>`; o resto dos logs ficou igual | minutos |
| 1 | O commit local do Starter levava o e-mail pessoal do mantenedor | refeito com o endereço noreply do GitHub, o mesmo do SDD Open; conteúdo igual | minutos |

---

## Deviations from Design

1. O AT-007 passou de comportamento novo para não regressão no Define, depois da construção: o Starter v1.6.2 já passava nas mesmas conferências. A exigência não mudou.
2. Os `AT-nnn.antes.log` foram gravados depois da construção, sobre o commit anterior aos preços (4fce9766) e o Starter v1.6.2.

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (tabelas, relatórios e pacote gerado)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
avaliador: PASS no 1º ciclo, 9 de 9 critérios, nenhum defeito: `sdd/reviews/AVALIACAO_KB_ACERTOS_s3_20261231-2021.md`

---

## Acceptance Test Verification

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** o `custo-feature.sh` lê uma sessão com 1 milhão de tokens de cada um dos 4 tipos em `claude-opus-5-6` e outro tanto em `claude-sonnet-5-6`, com as tabelas reais de `sdd/precos/`, the system **shall** dar 32.2000 e 16.1000 de nominal e escrever `Modelos sem preço: nenhum.` | `evidence/KB_ACERTOS_s3/AT-001.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-001.log`, `evidence/KB_ACERTOS_s3/AVAL-custo.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-002 | The system **shall** ter, nas 4 linhas novas, os números que estão em `fonte-precos.md`, o endereço oficial e a data 2026-12-31 | `evidence/KB_ACERTOS_s3/AT-002.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-002.log`, `evidence/KB_ACERTOS_s3/AVAL-linhas.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-003 | **If** a sessão usa `claude-haiku-5-5`, **then** the system **shall** mostrar `n/d` no nominal e citar o modelo em `Modelos sem preço` | `evidence/KB_ACERTOS_s3/AT-003.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-003.log`, `evidence/KB_ACERTOS_s3/AVAL-custo.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-004 | The system **shall continue to** ter, byte a byte, as 7 linhas de preço que cada tabela já tinha na v2.79.0 | `evidence/KB_ACERTOS_s3/AT-004.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-004.log`, `evidence/KB_ACERTOS_s3/AVAL-linhas.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-005 | **When** os relatórios de custo da s1 e da s2 são refeitos, the system **shall** trazer total nominal sem `n/d` e os mesmos totais de entrada, saída, cache lido e cache criado de antes (na s1, os da v2.79.0; na s2, os do commit `b6de63c9`) | `evidence/KB_ACERTOS_s3/AT-005.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-005.log`, `evidence/KB_ACERTOS_s3/AVAL-rel.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-006 | **When** o Starter é gerado da v2.79.0, the system **shall** ter a `sdd-kb` 2.6.0, com os arquivos iguais aos de uma segunda geração feita num clone limpo, e as outras 22 skills iguais byte a byte às da v1.6.2 | `evidence/KB_ACERTOS_s3/AT-006.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-006.log`, `evidence/KB_ACERTOS_s3/AVAL-starter.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-007 | The system **shall continue to** sair 0 em todas as conferências do próprio Starter, rodadas sobre o gerado (arquivos gerados, conteúdo proibido, versões contra a v1.6.2, testes, validador da `sdd-kb` e montagem), e montar 23 zips | `evidence/KB_ACERTOS_s3/AT-007.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-007.log`, `evidence/KB_ACERTOS_s3/AVAL-starter.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-008 | **If** o Starter conferido tem um arquivo editado à mão ou saiu de outra tag, **then** the system **shall** reprovar com saída diferente de 0 e dizer o arquivo ou a tag | `evidence/KB_ACERTOS_s3/AT-008.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-008.log`, `evidence/KB_ACERTOS_s3/AVAL-starter.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |
| AT-009 | The system **shall continue to** ter a v2.79.0 como última versão do SDD Open: os arquivos da fatia dão `NAO_PUBLICA` no `push-de-papel.py` | `evidence/KB_ACERTOS_s3/AT-009.antes.log` | true | `evidence/KB_ACERTOS_s3/AT-009.log`, `evidence/KB_ACERTOS_s3/AVAL-at009.log`, `evidence/KB_ACERTOS_s3/SABOTAGENS.log` |

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/KB_ACERTOS_s3/DRIVE-gate-r1.log`

---

## Final Status

### Overall: ✅ COMPLETE

O Starter está num commit local. Enviá-lo é publicá-lo, e isso é da `sdd-release`.

---

## Next Step

`/sdd-release` da s3.
