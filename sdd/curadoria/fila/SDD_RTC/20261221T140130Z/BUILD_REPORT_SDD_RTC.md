# BUILD REPORT: SDD_RTC, fatia 1 da F87 (bases RTC no SDD Open)

> As duas bases da reforma tributária do consumo chegam ao SDD Open, que passa a ser a base mãe:
> `sdd/kb/rtc-legislacao` (53 regras, antes `reforma-tributaria-consumo`) e `sdd/kb/rtc-documentos-fiscais`
> (43 regras), data-base 2026-12-19, `PENDENTE DE REVISÃO`. Cada uma traz `alcance.json`, a tabela que diz a que
> regime e a que documento cada família de regras se aplica: é o que o funil da `sdd-rtc-review` (fatia 2) vai ler.
> Nenhum script novo: a conferência mora no teste `tests/test_f87_rtc_bases.py`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Date** | 2026-12-20 |
| **Author** | build-agent |
| **DEFINE** | [DEFINE_SDD_RTC.md](../features/DEFINE_SDD_RTC.md) |
| **DESIGN** | [DESIGN_SDD_RTC.md](../features/DESIGN_SDD_RTC.md) |
| **Status** | Complete |

---

## Summary

| Metric | Value |
|--------|-------|
| **Tasks Completed** | 7/7 (entradas do File Manifest) |
| **Files Created** | 146 nas duas bases (78 + 68, com os 2 `alcance.json`) e `tests/test_f87_rtc_bases.py`; alterados `sdd/kb/_index.yaml`, `MANIFEST.txt` e `tests/test_sdd_kb_normativo.py` |
| **Lines of Code** | `tests/test_f87_rtc_bases.py` 431 |
| **Build Time** | 1 sessão (2026-12-20) |
| **Tests Passing** | 32 testes da F87; a suíte inteira no Verify Gate (seção Acceptance Test Verification) |
| **Agents Used** | nenhum no Build (revisor de governança fresco no Define; revisão externa no Design) |

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `tests/test_f87_rtc_bases.py` | LM-012 | ✔ tratado | o nome do repositório privado fica só como prefixo de 16 hex do SHA-256; o CNPJ das fixtures é montado em tempo de execução; publish-gate GREEN |
| `tests/test_f87_rtc_bases.py` | LM-062 | ✔ tratado | links pelo `links_em_prosa` do `validate_kb.py` e CPF/CNPJ pelo `docs-varredura.py`, sem regex nova |
| `tests/test_f87_rtc_bases.py` | LM-014 | ✔ tratado | `encoding="utf-8", errors="replace"` nos 2 `subprocess.run` (o `test_windows` pegou a falta na 1ª rodada do gate) |
| `tests/test_f87_rtc_bases.py` | LM-077 | ✔ tratado | `-B` nos comandos de teste |
| `sdd/kb/rtc-*/fontes/registro-captura-*.txt` | LM-054 | ✔ tratado | bytes idênticos ao original: o `CATALOGO.md` confere o SHA-256 deles |
| `MANIFEST.txt` | LM-037 | ✔ tratado | a linha do teste novo no mesmo commit |

---

## Task Execution with Agent Attribution

| # | Task | Agent | Status | Duration | Notes |
|---|------|-------|--------|----------|-------|
| 1 | cópia fiel das 2 bases (commit b98450404 da plataforma) com o nome novo | (direct) | ✅ Complete | - | itens 1 e 2 do manifest; entrada `adotar` no `log.md` |
| 2 | `alcance.json` das 2 bases | (direct) | ✅ Complete | - | itens 3 e 4; 26 + 18 famílias, motivo em todas |
| 3 | registro no `sdd/kb/_index.yaml` | (direct) | ✅ Complete | - | item 5 |
| 4 | `tests/test_f87_rtc_bases.py` | (direct) | ✅ Complete | - | item 6; AT-001 a AT-008 |
| 6 | achados da revisão externa do diff (rodadas 1 a 5) | (direct) | ✅ Complete | - | 6 aplicados, 3 rebatidos com prova; ledger da revisão |
| 5 | `MANIFEST.txt` | (direct) | ✅ Complete | - | item 7 |

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 7 entradas, 1 camada (dados e teste), nenhuma skill nem script |
| Recomendação | default, um autor |
| Decisão do usuário | default, pelo pipeline autônomo pedido por Roberto em 2026-12-20 |
| Refatorar | ligado (padrão) |

---

## Drift detectado

nenhum

---

## Files Created

| File | Lines | Agent | Verified | Notes |
| ---- | ----- | ----- | -------- | ----- |
| `sdd/kb/rtc-legislacao/` | 78 arquivos | (direct) | ✅ | 53 regras; `validate_kb.py` exit 0 |
| `sdd/kb/rtc-documentos-fiscais/` | 68 arquivos | (direct) | ✅ | 43 regras; `validate_kb.py` exit 0 |
| `sdd/kb/rtc-legislacao/alcance.json` | - | (direct) | ✅ | 26 famílias; 3 restritas por regime |
| `sdd/kb/rtc-documentos-fiscais/alcance.json` | - | (direct) | ✅ | 18 famílias; 11 restritas por regime ou documento (EVT, SPLIT e o regime da NFE-SIMPLES abertos na revisão externa) |
| `tests/test_f87_rtc_bases.py` | 431 | (direct) | ✅ | 32 testes |

---

## Verification Results

### Lint

lint: slot vazio

**Status:** ⏭️ Skipped

### Typecheck

N/A: slot vazio.

**Status:** ⏭️ Skipped

### Testes

Suíte inteira dentro do Verify Gate (`evidence/SDD_RTC/VERIFY_GATE.log`); o resultado está na seção Acceptance Test Verification.

**Status:** ✅ Pass

## Qualidade (avisos)

> Só o código novo ou alterado desde `origin/main` (36ae841). Aviso: não reprova.

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Advisor Ledger

**Consulta:** plan-review · 2026-12-20 · sdd/bin/adversarial-review.sh (rodada D1, sobre o DESIGN)
**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_SDD_RTC.md`
**Proveniência:** revisor `codex`, auditor `openrouter:deepseek/deepseek-v4-flash`
**VERDICT do advisor:** 0 achados na rodada D1 (`EXTERNAL_REVIEW_20261220-070723`). A revisão externa do diff inteiro rodou 5 vezes: 10 achados, 7 aplicados (3 com teste que falha no código antigo e dano de publicação: caminho `/home/` sem letra minúscula ou sem letra, nome privado com sufixo), 3 rebatidos com prova; a 5ª (`EXTERNAL_REVIEW_20261220-101326`) fechou sem achados e o `--conferir` bate com o código final. A 4ª rodada passou do teto de 3 (D4) sem achado aberto, pela opção recomendada. O 2º revisor ficou dispensado em todas, sem superfície de risco.

---

## Segurança

nenhum (nada recusado nem adiado no Define)

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | trocar o nome antigo dentro de `fontes/registro-captura-*.txt` quebrou o SHA-256 do catálogo (`validate_kb.py` exit 2) | arquivos de volta aos bytes originais; a exceção entrou no AT-002 e na Decisão 1 do DESIGN | pequeno |
| 2 | o verbo `copiar` não é aceito no `log.md` da base | trocado por `adotar` | pequeno |
| 3 | os baselines do AT-002 e do AT-005 passavam sem as bases (teste vazio), e o AT-004 e o AT-008 só olhavam fixtures | asserções de que as bases existem e mutações de uma cópia da base real | pequeno |
| 4 | 1ª rodada do gate: `test_windows` (subprocess sem encoding, LM-014) e `test_sdd_kb_normativo` AT-009 (contava toda base com RULE_MAP como se estivesse na semente da NBC) | encoding nos 2 subprocess; a semente conferida só contra as bases `nbc-*`, e o `rule-map --check` continua valendo para todas | médio (uma rodada da suíte, 76 min) |
| 5 | revisão externa: o alcance restringia sem base 3 famílias (EVT e SPLIT ao documento, NFE-SIMPLES ao regime) e a conferência aceitava motivo sem trecho do título | famílias abertas para `todos`; a conferência exige trecho citado do título que nomeie cada dimensão restrita | médio (5 rodadas de revisão, US$ 0,09) |
| 6 | rodadas do gate interrompidas por mim (código mudou durante a revisão): o trace guarda uma linha `exit: 0` às 12:59:02Z que é dessa interrupção, não de um gate que passou | só vale o `VERIFY_GATE.log` da rodada sobre o código final | - |
| 7 | `test_python_resolver.Limpeza` vermelho só dentro da sessão do Claude Code, pela guarda de `rm` no PATH (o mesmo da F79, issue 2) | fora do código desta frente; ver Acceptance Test Verification | - |

---

## Deviations from Design

| # | O que | Por quê |
|---|---|---|
| 1 | `tests/test_sdd_kb_normativo.py` alterado (fora do File Manifest) | o AT-009 da F79 contava as bases com RULE_MAP como se todas estivessem na semente da `sdd-nbc-review`; agora a semente é conferida só contra as `nbc-*`. A F79 s2 não toca esse arquivo |
| 2 | o molde do escopo RTC, os 4 casos sintéticos e o gabarito foram para a fatia 2 | decidido no Brainstorm: criar a pasta da skill sem `SKILL.md` reprova o lint de skills, e o gabarito depende do formato de achado da fatia 2 |

---

## Contrato de aceite (C2) e avaliador de contexto fresco (C1)

**Camadas do manifest:** 1 (bases e teste, sem banco nem interface web)
**Contrato de aceite (passo 1.5 da `sdd-build`):** N.A. (1 camada)
avaliador: N.A. (1 camada: bases normativas e o teste que as confere, sem código de produto)

---

## Acceptance Test Verification

O `.antes.log` de cada AT é o mesmo comando rodado sobre a árvore sem as bases, com o arquivo de testes da F87: tudo falha,
menos o AT-007 (não regressão), que já passava antes e tem de continuar passando. As sabotagens dos ATs 3, 5 e 8 trocam a
regra ou a conferência e o teste fica vermelho (`*.sabotagem*.log`, exit 1). Os `.depois.log` são do Build; a
rodada final dos 32 testes da F87, depois da revisão externa, está dentro do Verify Gate.

| ID | Critério (EARS, verbatim do DEFINE) | Antes | Resultado | Evidência |
|----|-------------------------------------|-------|-----------|-----------|
| AT-001 | **When** a suíte lê `sdd/kb/`, the system **shall** achar `rtc-legislacao` com 53 regras e `rtc-documentos-fiscais` com 43, cada uma registrada no `sdd/kb/_index.yaml` com `perfil: normativo`, e o `validate_kb.py` **shall** sair 0 em cada uma | `evidence/SDD_RTC/AT-001.antes.log` | true | `evidence/SDD_RTC/AT-001.depois.log` |
| AT-002 | Todo link relativo dentro das duas bases **shall** apontar para um arquivo que existe, e nenhum arquivo **shall** citar o nome antigo `reforma-tributaria-consumo`, salvo os `fontes/registro-captura-*.txt`, que ficam idênticos ao original porque o catálogo confere o SHA-256 deles | `evidence/SDD_RTC/AT-002.antes.log` | true | `evidence/SDD_RTC/AT-002.depois.log` |
| AT-003 | Cada base **shall** trazer `alcance.json` em que toda regra casa com exatamente 1 família (prefixo do id), com `regimes` em {regular, simples, simples-por-fora, mei} e `documentos` em {nfe, nfce, nfse, cte, bpe, nenhum}, ou a palavra `todos` | `evidence/SDD_RTC/AT-003.antes.log` | true | `evidence/SDD_RTC/AT-003.depois.log` · `evidence/SDD_RTC/AT-003.sabotagem.log` |
| AT-004 | **If** uma regra não casa com nenhuma família, casa com duas, ou uma família traz valor fora das listas, **then** a conferência do alcance **shall** reprovar citando a regra ou a família (fixture negativa) | `evidence/SDD_RTC/AT-004.antes.log` | true | `evidence/SDD_RTC/AT-004.depois.log` |
| AT-005 | **If** um arquivo das duas bases contém caminho absoluto de máquina (`/Users/`, `/home/`, `C:\`), o nome do repositório privado da plataforma ou CPF/CNPJ válido, **then** a conferência **shall** reprovar citando o arquivo (fixture negativa) | `evidence/SDD_RTC/AT-005.antes.log` | true | `evidence/SDD_RTC/AT-005.depois.log` · `evidence/SDD_RTC/AT-005.sabotagem.log` |
| AT-006 | O `index.md` de cada base **shall** manter `Data-base: 2026-12-19` e `Revisado por: PENDENTE DE REVISÃO`, e o `alcance.json` **shall** trazer a mesma data-base e `revisado_por: PENDENTE DE REVISÃO` | `evidence/SDD_RTC/AT-006.antes.log` | true | `evidence/SDD_RTC/AT-006.depois.log` |
| AT-007 | The system **shall continue to** listar no funil da `sdd-nbc-review` só regras de `sdd/kb/nbc-*` (0 regras de `rtc-*` com qualquer escopo NBC) e a passar os testes `test_f79*` sem mudança | `evidence/SDD_RTC/AT-007.antes.log` | true | `evidence/SDD_RTC/AT-007.depois.log` |
| AT-008 | **If** uma família do `alcance.json` traz `regimes` ou `documentos` diferente de `todos` sem um `motivo` não vazio com o trecho do título da regra que limita o alcance, **then** a conferência do alcance **shall** reprovar citando a base e a família (fixture negativa; governança G04) | `evidence/SDD_RTC/AT-008.antes.log` | true | `evidence/SDD_RTC/AT-008.depois.log` · `evidence/SDD_RTC/AT-008.sabotagem.log` · `evidence/SDD_RTC/AT-008.sabotagem-trecho.log` · `evidence/SDD_RTC/AT-008.sabotagem-dimensao.log` |

**Verify Gate (`sdd/bin/verify-gate.sh --strict <DEFINE>`):** VERMELHO, exit 2 (4443 testes, 1 falha, 11 pulados) · `evidence/SDD_RTC/VERIFY_GATE.log`
A única falha é `test_python_resolver.Limpeza` (issue 7): anterior a esta frente, vermelha só dentro da sessão do Claude Code
pela guarda de `rm`, verde no CI. Dispensa (WAIVED) decidida pelo Roberto em 2026-12-20, antes do resultado;
o `release.yml` roda a suíte inteira antes de publicar. `test_f87*` 32/32 e `test_f79*` 51/51 verdes no mesmo gate.
(nos logs, o caminho absoluto da pasta foi trocado por `<projeto>`: o repositório é público)

**Pontos conhecidos (não bloqueiam):**
- a tabela de alcance é uma leitura do título de cada regra, também `PENDENTE DE REVISÃO`: famílias sem limite claro
  ficaram `todos`, que mantém a regra no funil (erra para mais, nunca some regra);
- a base envelhece rápido (nota técnica quase mensal); a atualização é a fatia 4, e o aviso de base velha, a fatia 2.

**Sem prova:** nada aqui mostra que o alcance corta as regras certas num DEFINE real; isso vem com o gabarito da fatia 2.

---

## Final Status

### Overall: ✅ COMPLETE

---

## Next Step

**If Complete:** `sdd-release`, a fatia 1 da F87 (bases RTC no SDD Open)
