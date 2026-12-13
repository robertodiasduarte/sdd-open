# BUILD REPORT: CODIGO_COM_FRASE — código de frente, fatia, tarefa ou decisão sempre com uma frase

> Conserto de comunicação pedido no meio da F62 (a fila que não perde detalhe), antes da fatia 2 dela: a pessoa
> perguntava "o que é a F62 / a s2 / o AT-005?" a cada resposta. A regra entra logo depois da do termo técnico
> nas 25 skills que a têm (versão de patch nova em cada uma), também no modo web de build, define e design e no modo iniciante da release, e o `PERGUNTA_DECISAO.md` ganha a seção dona.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CODIGO_COM_FRASE |
| **Date** | 2026-12-13 |
| **Author** | build-agent |
| **DEFINE** | sem DEFINE — SDD formal dispensado (conserto de texto; decisão da pessoa: "conserto separado, antes da fatia 2") |
| **DESIGN** | sem DESIGN |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 1/1 |
| **Files Created** | 1 teste (mais 40 alterados: 25 skills, 5 JSON de versão, 4 variantes com bloco de fala próprio, 1 fragmento, 1 troca do starter, 1 teste de versão, MANIFEST) |
| **Lines of Code** | cerca de 140 inserções, quase todas uma linha por skill e a versão |
| **Build Time** | 1 sessão (2026-12-13) |
| **Tests Passing** | 4 testes novos; suíte inteira no gate |
| **Agents Used** | 0 (direct) |

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `tests/test_codigo_com_frase.py` | 58 | (direct) | ✅ | a regra nas 25 skills, logo depois da do termo técnico, uma vez só e com a exceção do item 5; nas 4 variantes; a seção no fragmento |
| `sdd/reports/evidence/CODIGO_COM_FRASE/` | - | (direct) | ✅ | antes, depois e gate |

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
Novo: 5 testes OK. Vizinhos do texto das skills (test_conversa, test_check_versions, test_decisoes_lint,
test_f16_textos, test_f17c_textos, test_gerar_starter): OK depois de acertar as cópias da linha de versão.
Suíte inteira: evidence/CODIGO_COM_FRASE/GATE.log.
```

**Status:** ✅ Pass

---

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (f72ed20). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Issues Encountered

| # | Problema | Conserto |
|---|----------|----------|
| 1 | Subir a versão de 25 skills quebrou 5 conferências que guardam a versão em outro lugar | `manifest.json` e `evals/cases.json` de 4 skills, o `MODO_WEB.md` de define, design e build, o `MODO_INICIANTE.md` da release, os exemplos da checar-ambiente, a troca do starter da brainstorm e o teste que fixa as versões da F16 |
| 2 | A `main` andou durante o conserto (v2.54.0, com a skill nova `sdd-seguranca-plataforma`) | rebase; a regra e a versão de patch reaplicadas sobre as versões novas de checar-ambiente, release e seguranca, e a skill nova recebe a regra (25 skills) |
| 3 | Revisão externa: rodada 1 rasa; rodada 2, R1 (as variantes com bloco de fala próprio sem a regra); rodada 3, R1 (a regra curta sem a exceção das opções de pergunta) | os dois aplicados com teste e vermelho antes gravado; ledger em `sdd/reviews/LEDGER_REVISAO_CODIGO_COM_FRASE.md` |
| 4 | A 1ª suíte inteira (18c7602) deu 41 falhas: 40 testes antigos fixam a versão exata das skills; o modo web gerado do build ficou com 501 linhas (teto 500) | as versões trocadas só onde a linha nomeia a skill; entrada nos 4 `CHANGELOG.md` de skill; uma linha do `MODO_WEB.md` do build juntada; a suíte rodou de novo no código final |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 0 (é o próprio pacote: skills e um fragmento)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
**Veredito do avaliador (C1):**

avaliador: N.A. (1 camada). No lugar dele: a revisão externa do código, com o auditor.

---

## Acceptance Test Verification

| ID | Critério | Antes | Resultado | Evidência |
|----|----------|-------|-----------|-----------|
| AT-001 | The system **shall** trazer, logo depois da regra do termo técnico em cada skill que a tem, a regra de que código de frente, fatia, tarefa ou decisão vem sempre com uma frase curta do que é, toda vez que aparece; e o `PERGUNTA_DECISAO.md` **shall** ter a seção dona, antes da Parada | `evidence/CODIGO_COM_FRASE/CODIGO_COM_FRASE.antes.log` | true | `evidence/CODIGO_COM_FRASE/CODIGO_COM_FRASE.log` |

**Verify Gate:** sem DEFINE (`verify-gate.sh --sem-define`); no lugar, a suíte inteira · `evidence/CODIGO_COM_FRASE/GATE.log`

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

**If Complete:** `sdd-release` — código com frase nas 25 skills (v2.54.2)
