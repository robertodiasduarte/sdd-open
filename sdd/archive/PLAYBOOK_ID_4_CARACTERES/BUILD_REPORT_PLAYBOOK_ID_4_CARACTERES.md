# BUILD REPORT: PLAYBOOK_ID_4_CARACTERES, ID de lição com 4 caracteres depois do LM-999

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PLAYBOOK_ID_4_CARACTERES |
| **Date** | 2026-12-08 |
| **DEFINE** | [DEFINE_PLAYBOOK_ID_4_CARACTERES.md](../features/DEFINE_PLAYBOOK_ID_4_CARACTERES.md) |
| **DESIGN** | [DESIGN_PLAYBOOK_ID_4_CARACTERES.md](../features/DESIGN_PLAYBOOK_ID_4_CARACTERES.md) (1.3) |
| **Status** | Complete |

---

## Summary

Os scripts do playbook fixavam o ID da lição em `LM-` + 3 dígitos. Depois do `LM-999`, o curador gravava `LM-1000`; o
lint recusava esse ID, a aplicação seguinte gravava outro `LM-1000`, e os lints de documento o liam como `LM-100`.
Agora:

- **Formato:** `LM-000` a `LM-999`, como antes (nenhum ID é renumerado), e depois `LM-A000` a `LM-ZZZZ`: uma letra
  maiúscula e 3 caracteres de `0-9A-Z`, em base 36, com os dígitos antes das letras (`LM-A009` → `LM-A00A`,
  `LM-A00Z` → `LM-A010`, `LM-AZZZ` → `LM-B000`). Depois de `LM-ZZZZ`, o curador recusa com `IDs de lição esgotados`.
- **Uma gramática só:** `ID_LM` no curador e `ID_AWK` no lint, com fronteira de palavra; o sucessor é calculado sobre
  os ativos e os tombstones (tombstone nunca é reusado).
- **ID fora do formato** (`LM-1000`, `LM-0019`, `LM-A00`, `LM-A0000`, `LM-a000`) é recusado pelo nome inteiro, com a
  mensagem `ID fora do formato: <ID> (…)`, no lint (cabeçalho em qualquer posição), no curador (playbook e delta) e no
  `contexto-lint.sh` e no `patterns-lint.sh` (classe `lm-morto`). Nenhuma saída cita o ID truncado.
- `papel-medir.sh` conta o ID novo; `INV-nnn` não muda (já aceitava 3 ou mais dígitos).
- Docs EN e PT (`playbook-curation.md`) ganham o parágrafo do ID; o MANIFEST lista o teste e as 19 saídas de referência.

Arquivos de `sdd/bin` alterados: `playbook-curator.sh`, `playbook-lint.sh`, `contexto-lint.sh`, `patterns-lint.sh`,
`papel-medir.sh`. Nenhum playbook foi reescrito.

---

## Landmines lidas no build

| Superfície | LM-nnn | Veredito | Como / onde |
|------------|--------|----------|-------------|
| `papel-medir.sh` | LM-040 | N.A. | fala do gabarito do avaliador; aqui só a regex de contagem muda |
| `playbook-lint.sh`, `playbook-curator.sh`, `contexto-lint.sh`, `patterns-lint.sh` | — | — | varredura rodada em 2026-12-08, 0 aplicáveis além das do DESIGN |
| teste novo | LM-001, LM-002, LM-005, LM-006, LM-009, LM-014, LM-018 | ✔ tratado | as do DESIGN (`## Landmines aplicáveis`): execução real, base vermelha, gramática única, referência sem `.git`, sabotagem só na árvore commitada, `encoding="utf-8"`, exit gravado por `bash` |

---

## Candidatos ao playbook

- **Referência gravada não pode depender do relógio nem do awk:** a regressão byte a byte do `--stats` só ficou estável
  depois de normalizar `stale(conf>180d)` (depende da data de hoje) e a ordem das seções (vem de um array associativo
  do awk, que muda entre macOS e Linux).
- **Script de evidência que filtra a saída grava o exit do filtro:** o `base-vermelha.sh` terminava num `grep` e o log
  dizia `[exit=0]` com 49 falhas; o `gate-shell-evidencia.sh` não pega porque o pipe está dentro do script. O script
  passou a sair com o exit do unittest.

---

## Seleção de modo

| Item | Valor |
|---|---|
| Sinais | 5 scripts de `sdd/bin`, 1 teste novo, 2 docs, MANIFEST; tarefas encadeadas pela mesma gramática |
| Recomendação | default |
| Decisão do usuário | pipeline autônomo do Investigar à Release (Roberto, 08/12/2026) |
| Refatorar | ligado |

---

## Drift detectado

| # | Onde | O que divergiu do DESIGN | Decisão | Ação |
|---|---|---|---|---|
| 1 | `tests/test_playbook_id_4_caracteres.py` (AT-008) | o DESIGN 1.2 rodava `git show 580027f:<script>`; numa cópia sem `.git` (LM-006) isso falha | desvio aprovado | saídas de referência de `580027f` gravadas em `sdd/fixtures/playbook/regressao/` (gerador em `evidence/…/gera-regressao.py`); DESIGN 1.3 |

---

## Files Created

| File | Verified |
|------|----------|
| `tests/test_playbook_id_4_caracteres.py` | ✅ |
| `sdd/fixtures/playbook/regressao/*.txt` (19 saídas de referência de `580027f`) | ✅ |

---

## Verification Results

lint: slot vazio (o repositório não tem `project.lint_cmd`)
tipos: slot vazio

**Suíte inteira:** 3.833 testes verdes (10 pulados), exit 0; publish-gate verde (G1 a G5) · `evidence/PLAYBOOK_ID_4_CARACTERES/SUITE.log` (o `publish-gate.sh` em modo ci sobre um
`git archive` de HEAD, depois `unittest discover` de `tests/`).

---

## Qualidade (avisos)

### Complexidade

- não medido: lizard ausente (não está no PATH) — para medir, instale com `python3 -m pip install lizard` e rode de novo

### Duplicação

- não medido: jscpd ausente (não está no PATH) — para medir, instale com `npm install -g jscpd` e rode de novo

---

## Contrato de aceite

N.A. (1 camada): só `sdd/bin`, testes e textos do método; o repositório não tem `layers:`.

---

## Acceptance Test Verification

| ID | Critério (EARS, resumo do DEFINE) | Antes | Resultado | Evidência |
|----|-----------------------------------|-------|-----------|-----------|
| AT-001 | ADD depois do `LM-999` grava `LM-A000`, o lint sai 0, o 2º ADD grava `LM-A001`; o lote da fila também | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-001.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-001.log` |
| AT-002 | sequência exata nas fronteiras: 998→999→A000, A009→A00A, A00Z→A010, AZZZ→B000, tombstone conta | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-002.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-002.log` |
| AT-003 | lint, `--grep`, `--grep-all`, `--check-fichas`, `--stats` com IDs misturados; anti-collapse cita `LM-A000` | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-003.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-003.log` |
| AT-004 | o curador aceita o ID novo em todo delta, conferir, cruzar, validar-inv e aplicar-inv; `papel-medir` conta | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-004.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-004.log` |
| AT-005 | ID fora do formato recusado pelo nome inteiro (lint 2, curador ≠0, sem gravar), sem o ID truncado | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-005.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-005.log` |
| AT-006 | `contexto-lint` e `patterns-lint`: `LM-1000` é `lm-morto` com `ID fora do formato`; `LM-A000` ativo passa | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-006.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-006.log` |
| AT-007 | depois de `LM-ZZZZ`, ADD e colheita saem com `IDs de lição esgotados`, sem gravar | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-007.antes.log` (vermelho) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-007.log` |
| AT-008 | com IDs de 3 dígitos, saída byte a byte igual à de `580027f`; 7 suítes e 4 self-tests verdes | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-008.antes.log` (verde, shall continue to) | true | `evidence/PLAYBOOK_ID_4_CARACTERES/AT-008.log` |

**Antes contra o código de antes:** o `gate-baseline.sh` não se aplica nesta frente, porque leva o `sdd/bin` do build
para a cópia da base, e o código desta frente é o `sdd/bin`. No lugar dele, `evidence/PLAYBOOK_ID_4_CARACTERES/base-vermelha.sh`
roda o teste final numa cópia de `580027f` (sem `.git`): `BASE-VERMELHA.log`, 29 testes, 55 falhas e 1 erro, exit 1;
só o AT-008 (`shall continue to`) e o caso `998 + 1 ADD ⇒ 999` passam.

**Sabotagens (todas pegas, `RESULTADO: VERDE`):** AT-001 · AT-002 (base 36 trocada; tombstone fora do cálculo) ·
AT-003 · AT-005 (`ID_LM` sem fronteira; mensagem do delta; mensagem do cabeçalho; ID antes da 1ª seção, rodada 2) ·
AT-006 · AT-007 · AT-008 (saída do `--stats`, rodada 2); AT-005 também com o dígito Unicode (rodada 3). Logs `AT-nnn.sabotagem*.log`.

**Verify Gate (`sdd/bin/verify-gate.sh <DEFINE>`):** exit 0 · `evidence/PLAYBOOK_ID_4_CARACTERES/verify_gate.log`

---

## Veredito do avaliador

avaliador: N.A. (1 camada). No lugar dele, as sabotagens por AT e a revisão externa do código.

---

## Advisor Ledger

**Ledger da revisão:** `sdd/reviews/LEDGER_REVISAO_PLAYBOOK_ID_4_CARACTERES.md`
**Proveniência:** revisor codex (gpt-6.1-sol) em todas as rodadas; o auditor `openrouter:deepseek/deepseek-v4-flash`
não rodou nas rodadas D1 a 3 (exit 65, sem `OPENROUTER_API_KEY` nesta sessão). Na rodada 4, o codex revisou e auditou
(`--um-engine`): diversidade da auditoria nenhuma, declarada.

| # | Nota | Severidade | Veredito | Evidência |
|---|------|-----------|----------|-----------|
| D1 | revisão do DESIGN | — | sem achados | `EXTERNAL_REVIEW_20261208-143542` |
| 1 | rodada 1 do código | — | sem achados | `EXTERNAL_REVIEW_20261208-144729` |
| R1 (rodada 2) | ID inválido antes da 1ª seção escapava do lint | HIGH | APLICADA | commit `5f38791`; `test_lint_recusa_id_invalido_antes_da_primeira_secao` |
| R2 (rodada 2) | a regressão do AT-008 não comparava o `--stats` | MED | APLICADA | commit `5f38791`; `AT-008.sabotagem-stats.log` |
| R1 (rodada 3) | o `\d` do Python aceitava dígito Unicode (`LM-１２３`) no curador | MED | APLICADA | commit `cc8028f`; `test_digito_unicode_nao_e_digito` |
| 4 | rodada 4, depois do teto de 3 (decisão do Roberto, D4), com `--um-engine` | — | sem achados | `EXTERNAL_REVIEW_20261208-151911` (diversidade nenhuma) |

---

## Segurança

nenhum: o Define registrou Segurança N.A. (só scripts locais de texto; nenhum dado, credencial, rede ou permissão).

---

## Issues Encountered

| # | Issue | Resolution | Time Impact |
|---|-------|------------|-------------|
| 1 | o `gate-baseline.sh` deu "base passou" falso: leva o `sdd/bin` do build para a cópia | trocado pelo `base-vermelha.sh` contra `580027f` | — |
| 2 | o AT-008 dependia de `git archive` e falhava numa cópia sem `.git` (LM-006) | saídas de referência gravadas como fixture | — |
| 3 | a sabotagem do `ID_LM` sem fronteira não derrubava nenhum teste | entrou o teste da colheita com `LM-1000` (DESIGN 1.2) | — |
| 4 | o `base-vermelha.sh` gravava o exit do `grep` | passou a sair com o exit do unittest | — |

---

## Deviations from Design

| Deviation | Reason | Impact |
|-----------|--------|--------|
| AT-008 compara com saídas de referência gravadas, não com `git show 580027f` | o teste precisa rodar sem `.git` (LM-006) | nenhum: as referências saem do mesmo `580027f`, pelo `gera-regressao.py` |

---

## Final Status

### Overall: ✅ COMPLETE

Build completo: 29 testes da frente verdes (vermelhos em `580027f`, exceto o `shall continue to`), 12 sabotagens pegas,
Verify Gate verde, suíte inteira verde (3.833 testes, 10 pulados) em c4beaed.

---

## Next Step

**Ready for:** `/sdd-release PLAYBOOK_ID_4_CARACTERES` (ID de lição de 4 caracteres depois do LM-999)
