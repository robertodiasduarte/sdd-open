# DESIGN: PLAYBOOK_ID_4_CARACTERES

> Uma definição do ID de lição (formato, ordem, sucessor) no curador e a mesma regex no lint e nos 3 leitores; nada
> mais muda no comportamento.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PLAYBOOK_ID_4_CARACTERES |
| **Date** | 2026-12-08 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_PLAYBOOK_ID_4_CARACTERES.md](./DEFINE_PLAYBOOK_ID_4_CARACTERES.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
                 ID_LM = LM-(000-999 | [A-Z][0-9A-Z]{3}), token inteiro
                                   │
   ┌───────────────────────────────┼─────────────────────────────────────────┐
   │ playbook-curator.sh (Python)  │ playbook-lint.sh (awk/grep)              │
   │  ID_LM → RE_LM, RE_BULLET,    │  ID_AWK → PARSE_AWK, HDR_RE, TOMB_RE      │
   │  RE_INV, RE_DESC, deltas,     │  (b) cabeçalho com ID inválido ⇒          │
   │  colheita relida              │      "ID fora do formato: LM-1000"        │
   │  ordinal_lm / id_lm           │  grep · anti-collapse · stats herdam      │
   │   → proximo_id, ADD, CANDIDATO│                                           │
   │   → esgotado ⇒ falha          │                                           │
   ├───────────────────────────────┴─────────────────────────────────────────┤
   │ contexto-lint.sh · patterns-lint.sh: token LM-[0-9A-Za-z]+ → válido? confere │
   │   no playbook : inválido com dígito e ≥3 ⇒ lm-morto "ID fora do formato"     │
   │ papel-medir.sh: LM-(\d{3,}|[A-Z][0-9A-Z]{3})                                 │
   └──────────────────────────────────────────────────────────────────────────────┘
```

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `ID_LM`, `ordinal_lm`, `id_lm`, `proximo_id` | Formato, ordem e sucessor do ID | Python 3.9 (no heredoc do curador) |
| `ID_AWK` | Mesma gramática no lint | awk POSIX, classes explícitas |
| `checa_landmines` | Leitura do ID em CONTEXTO e padrões | bash 3.2 + grep -E |

---

## Key Decisions

### Decision 1: Ordinal inteiro para numerar

| **Status** | Accepted | · | **Date** | 2026-12-08 |

**Context:** `proximo_id` faz `int(id[3:])` (I-01): quebra com letra.

**Choice:** cada ID vira um ordinal: `LM-nnn` ⇒ `nnn`; `LM-XYZW` ⇒ `1000 + base36(XYZW) − base36(A000)`. O sucessor é
`id_lm(max(ordinal) + 1)`; `id_lm` devolve `None` depois de `LM-ZZZZ`.

**Rationale:** a aritmética que já existe (`self.proximo + self.candidatos - 1`, `nid += 1`) continua a mesma; só o
formatador muda. Para ordinal ≤ 999 a saída é `"LM-%03d" % o`, idêntica à de hoje (AT-008).

**Alternatives Rejected:** 1. Ordenar strings por (tamanho, texto) — rejeitada porque o incremento de string em base 36
fica espalhado em 2 lugares · 2. Letra + 3 dígitos (`LM-A000`…`LM-Z999`) — rejeitada porque o DEFINE fechou `[0-9A-Z]`
nas 3 últimas posições.

**Consequences:** uma função de ida e uma de volta, testadas nas fronteiras (AT-002).

### Decision 2: Uma regex do ID, com fronteira à direita

| **Status** | Accepted | · | **Date** | 2026-12-08 |

**Context:** 17 regex do curador repetem `LM-\d{3}`, algumas sem fronteira à direita (I-11).

**Choice:** `ID_LM = r"LM-(?:\d{3}|[A-Z][0-9A-Z]{3})(?![0-9A-Za-z])"`, concatenada em todas as regex do curador. No
lint, `ID_AWK = LM-([0-9][0-9][0-9]|[A-Z][0-9A-Z][0-9A-Z][0-9A-Z])` com `\]` logo depois, que já é a fronteira.

**Rationale:** uma definição só (D-3 da investigação); a fronteira impede `LM-1000` de casar como `LM-100` (I-07).

**Alternatives Rejected:** 1. Trocar só o `{3}` por `{3,4}` — rejeitada porque aceitaria `LM-1000` e não letra.

**Consequences:** `LM-020x` deixa de casar como `LM-020` em texto livre da colheita (antes casava); nenhuma fixture
tem esse caso.

### Decision 3: Mensagem própria para ID fora do formato

| **Status** | Accepted | · | **Date** | 2026-12-08 |

**Context:** hoje `LM-1000` sai "cabeçalho fora da gramática" (lint) ou "linha fora da gramática" (delta), que não diz
o porquê.

**Choice:** texto fixo `ID fora do formato: <ID inteiro> (vale LM-000 a LM-999 e, depois, LM-A000 a LM-ZZZZ: letra
maiúscula e 3 de 0-9A-Z)`, no lint (cabeçalho `- [LM-…]` com ID inválido), no curador (bullet do playbook ⇒ falha;
linha de delta que começa por ID ⇒ erro da linha) e nos 2 lints de documento (classe `lm-morto`).

**Rationale:** AT-005 e AT-006 pedem a mensagem certa com o ID inteiro.

**Alternatives Rejected:** 1. Aceitar `LM-1000` como sinônimo de `LM-A000` — rejeitada: dois nomes para uma lição.

**Consequences:** um playbook com `- [LM-1000]` faz o curador parar antes de aplicar qualquer coisa.

### Decision 4: Os lints de documento classificam o token inteiro

| **Status** | Accepted | · | **Date** | 2026-12-08 |

**Context:** `grep -oE 'LM-[0-9]{3}'` corta `LM-1000` (I-07, I-08).

**Choice:** extrair `LM-[0-9A-Za-z]+`; válido ⇒ confere como hoje; com dígito e 3 ou mais caracteres depois do hífen e
inválido ⇒ `lm-morto` com "ID fora do formato"; o resto (`LM-nnn`, `LM-00`) é ignorado, como hoje.

**Rationale:** o marcador `LM-nnn` dos documentos não pode virar erro (fora do escopo, I-25).

**Alternatives Rejected:** 1. Recusar todo token inválido — rejeitada: `LM-nnn` é marcador legítimo.

**Consequences:** `LM-020x` num CONTEXTO passa a ser erro (antes era lido como `LM-020`).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_playbook_id_4_caracteres.py` | Create | AT-001 a AT-008; nasce vermelho | (general) | None |
| 2 | `sdd/bin/playbook-curator.sh` | Modify | `ID_LM`, ordinal, sucessor, esgotado, mensagem de ID inválido | (general) | 1 |
| 3 | `sdd/bin/playbook-lint.sh` | Modify | `ID_AWK` no parser, HDR_RE, TOMB_RE; mensagem de ID inválido | (general) | 1 |
| 4 | `sdd/bin/contexto-lint.sh` | Modify | `checa_landmines` por token inteiro | (general) | 1 |
| 5 | `sdd/bin/patterns-lint.sh` | Modify | `checa_landmines` por token inteiro | (general) | 1 |
| 6 | `sdd/bin/papel-medir.sh` | Modify | `CONTAGEM_RE`, `MUDANCA_RE` com o ID novo | (general) | 1 |
| 7 | `docs/playbook-curation.md` | Modify | Formato do ID depois do LM-999 | (general) | 2 |
| 8 | `docs/pt-BR/playbook-curation.md` | Modify | Idem, em português | (general) | 2 |
| 9 | `MANIFEST.txt` | Modify | Inclui o teste novo | (general) | 1 |

**Total Files:** 9

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | Os testes executam os scripts com fixtures dos dois lados; sabotagem por AT |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | Teste novo rodado antes da mudança (`AT-nnn.antes.log`) |
| Review sobre diff vazio | LM-003 | ✔ tratado | Commit antes da revisão externa |
| Conserto que estreita heurística | LM-005 | ✔ tratado | Uma função/regex só do ID (Decision 2); o curador e o lint usam a mesma gramática |
| Self-test fora de cópia sem `.git` | LM-006 | ✔ tratado | O teste de AT-008 roda a versão antiga numa pasta temporária; o gate roda os self-tests |
| Sabotagem que apaga conserto não commitado | LM-009 | ✔ tratado | `sabotagem.sh` só com a árvore commitada |
| Teste removido por corte | LM-013 | N.A. | Nenhum teste existente é editado |
| `subprocess` sem encoding | LM-014 | ✔ tratado | `encoding="utf-8", errors="replace"` em todo `subprocess` do teste novo |
| `PIPESTATUS` no zsh | LM-018 | ✔ tratado | Logs de evidência gravados por script `bash` com `rc=$?` |
| Regex sem teto | LM-046 | ✔ tratado | `LM-[0-9A-Za-z]+` é linear; sem alternância aninhada |
| Heredoc Python sem o bloco UTF-8 | LM-051 | N.A. | Nenhum heredoc novo; os existentes não mudam no início |
| Camada nova cala sabotagem antiga | LM-068 | ✔ tratado | Sabotagens rodadas de novo depois de cada conserto |

---

## Contrato de aceite

N.A. (1 camada: `sdd/bin`; os testes são da mesma camada).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 9 | Mudança pequena e acoplada: um autor só lembra a gramática |

---

## Code Patterns

### Pattern 1: ID, ordinal e sucessor (curador)

```python
ID_LM = r"LM-(?:\d{3}|[A-Z][0-9A-Z]{3})(?![0-9A-Za-z])"
B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A000 = 10 * 36 ** 3            # base 36 de "A000": o 1º ID de 4 caracteres
ZZZZ = 36 ** 4 - 1

def ordinal_lm(lm):
    s = lm[3:]
    if len(s) == 3:
        return int(s)
    v = 0
    for c in s:
        v = v * 36 + B36.index(c)
    return 1000 + v - A000

def id_lm(o):
    if o <= 999:
        return "LM-%03d" % o
    v = o - 1000 + A000
    if v > ZZZZ:
        return None
    s = ""
    for _ in range(4):
        v, r = divmod(v, 36)
        s = B36[r] + s
    return "LM-" + s
```

### Pattern 2: token inteiro no lint de documento (bash 3.2)

```bash
grep -oE 'LM-[0-9A-Za-z]+' "${f}" | sort -u > "${TMP}/lms.txt"
while IFS= read -r id; do
  if printf '%s\n' "${id}" | grep -qE '^LM-([0-9]{3}|[A-Z][0-9A-Z]{3})$'; then : # confere no playbook, como hoje
  elif printf '%s\n' "${id#LM-}" | grep -qE '^.{3,}$' && printf '%s\n' "${id}" | grep -q '[0-9]'; then
    erro "lm-morto" "${nome}: ID fora do formato: ${id} (…)"
  fi
done < "${TMP}/lms.txt"
```

---

## Data Flow

Delta ou colheita → curador (valida com `ID_LM`, numera com `id_lm`) → playbook novo no stdout → `playbook-lint.sh`
(valida com `ID_AWK`) → hook H4 (`--anti-collapse`).

---

## Integration Points

| System | Integration | Notes |
|--------|-------------|-------|
| Projeto que usa o Open | `sdd-open.sh upgrade` copia `sdd/bin` | O conserto chega pela versão nova do pacote |
| Hook pre-commit H4 | chama `--anti-collapse` | Herda o parser novo sem mudança no hook |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|-----------|------|
| execução | AT-001 a AT-007 | `tests/test_playbook_id_4_caracteres.py` (uma classe por AT) | vermelho em `580027f`, verde depois |
| regressão | AT-008 | mesmo arquivo: saídas de referência de `580027f` gravadas em `sdd/fixtures/playbook/regressao/` (geradas uma vez por `evidence/PLAYBOOK_ID_4_CARACTERES/gera-regressao.py`) × atual sobre as fixtures de 3 dígitos; 7 suítes e 4 self-tests | byte a byte igual; tudo verde |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `sdd/bin/playbook-curator.sh` | `    v = o - 1000 + A000` | `    v = o - 1001 + A000` | AT-001 vermelho (sai LM-9ZZZ/ID errado depois do 999) |
| AT-002 | `sdd/bin/playbook-curator.sh` | `B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"` | `B36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXZY"` | AT-002 vermelho (a fronteira `AZZZ→B000` e a ordem quebram) |
| AT-002 | `sdd/bin/playbook-curator.sh` | `    return max(ordinal_lm(b["id"]) for b in bullets) + 1` | `    return max(ordinal_lm(b["id"]) for b in bullets if b["tipo"] == "ativo") + 1` | AT-002 vermelho (tombstone reusado: colisão) |
| AT-003 | `sdd/bin/playbook-lint.sh` | `\|[${L_AZ}][0123456789${L_AZ}][0123456789${L_AZ}][0123456789${L_AZ}])"` | `)"` | AT-003 vermelho (LM-A000 some do parser) |
| AT-005 | `sdd/bin/playbook-lint.sh` | `if (lm !~ ("^" ID "$")) {` | `if (0) {` | AT-005 vermelho (o lint volta à mensagem genérica) |
| AT-005 | `sdd/bin/playbook-curator.sh` | `ID_LM = r"LM-(?:\d{3}\|[A-Z][0-9A-Z]{3})(?![0-9A-Za-z])"` | `ID_LM = r"LM-(?:\d{3}\|[A-Z][0-9A-Z]{3})"` | AT-005 vermelho (a colheita lê LM-1000 como LM-100) |
| AT-005 | `sdd/bin/playbook-curator.sh` | `            erros.append((n, "ID fora do formato: %s (%s)" % (m.group(1), FORMATO_LM)))` | `            pass` | AT-005 vermelho (delta com ID inválido deixa de ser recusado com a mensagem) |
| AT-006 | `sdd/bin/contexto-lint.sh` | `grep -oE 'LM-[0-9A-Za-z]+'` | `grep -oE 'LM-[0-9]{3}'` | AT-006 vermelho (LM-100 citado no lugar de LM-1000) |
| AT-007 | `sdd/bin/playbook-curator.sh` | `    if v > ZZZZ:` | `    if v > ZZZZ + 1:` | AT-007 vermelho (grava ID de 5 caracteres) |

O texto exato de cada `Trocar` é conferido no Build (1 ocorrência no arquivo); ajuste aqui fica em Revision History.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| ID fora do formato no playbook (curador) | `falha(...)` exit 2, nada no stdout | Não |
| ID fora do formato em delta | erro da linha, `DELTA INVÁLIDO`, exit 2 | Não |
| IDs esgotados | `falha("IDs de lição esgotados …")` exit 2 | Não |

---

## Configuration

Nenhum slot novo.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — sem segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem tabela.
3. **Credencial de cada agente ou integração:** N.A. — scripts locais.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (linha Segurança N.A.).

---

## Desempenho

N.A. — sem tabela, migration nem consulta.

---

## Observability

N.A.

---

## Advisor Ledger

| # | Nota | Fonte | Decisão | Evidência |
|---|------|-------|---------|-----------|
| D1 | 0 achados (revisor codex · gpt-6.1-sol; formato, sucessor, tombstone, esgotado e leitores coerentes com o DEFINE) | `sdd/reports/reviews/EXTERNAL_REVIEW_20261208-143542/reviewer.md` | — | auditor `openrouter:deepseek/deepseek-v4-flash` não rodou: exit 65, `OPENROUTER_API_KEY` ausente nesta sessão; diversidade: nenhuma |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-08 | design | Initial version |
| 1.1 | 2026-12-08 | build | Sabotagem do AT-003 com o texto real de `ID_AWK` (classes por extenso, `L_AZ`); o AT-005 ganhou 2 sabotagens (a mensagem do delta no curador e a do cabeçalho no lint) |
| 1.2 | 2026-12-08 | build | A sabotagem do `ID_LM` sem fronteira não derrubava nenhum teste (as regex de delta já exigem espaço ou `]` depois do ID): o AT-005 ganhou o caso da colheita com `LM-1000` num DESIGN, e o mutante passou a produzir `DELTA LM-100` (pego) |
| 1.3 | 2026-12-08 | build | AT-008 compara com saídas de referência gravadas (sem `.git` na cópia, LM-006), com `--stats` (revisão rodada 2); revisão: ID inválido antes da 1ª seção no lint (rodada 2) e `[0-9]` no lugar de `\d` na gramática (rodada 3) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_PLAYBOOK_ID_4_CARACTERES.md`
