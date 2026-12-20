# DESIGN: Bases RTC no SDD Open (F87 s1)

> Technical design for implementing as bases `rtc-legislacao` e `rtc-documentos-fiscais` em `sdd/kb/` do Open, com a
> tabela de alcance de cada base.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Date** | 2026-12-20 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_RTC.md](./DEFINE_SDD_RTC.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
plataforma (privada), commit b98450404           SDD Open (público), branch sdd-rtc-review
sdd/kb/reforma-tributaria-consumo/  ──git archive──►  sdd/kb/rtc-legislacao/        (+ alcance.json)
sdd/kb/rtc-documentos-fiscais/      ──git archive──►  sdd/kb/rtc-documentos-fiscais/ (+ alcance.json)
                                     troca do nome antigo em todo texto,
                                     menos fontes/registro-captura-*.txt (SHA-256 no catálogo)
                                                         │
sdd/kb/_index.yaml  ◄── 2 domínios novos, perfil normativo
                                                         │
tests/test_f87_rtc_bases.py ── validate_kb.py (base, links, catálogo)          AT-001, AT-002
                            ── conferir_alcance()  (família por prefixo)       AT-003, AT-004, AT-008
                            ── conferir_rastros()  (+ cpf/cnpj do docs-varredura.py) AT-005
                            ── data-base e PENDENTE                            AT-006
                            ── nbc_review.py funil numa cópia de sdd/kb        AT-007
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Bases copiadas | a lei e os documentos fiscais da reforma, data-base 2026-12-19, PENDENTE DE REVISÃO | Markdown no formato normativo do `sdd-kb` |
| `alcance.json` (1 por base) | família de regra (prefixo do id) → regimes e documentos, com motivo | JSON, lido pela biblioteca padrão |
| `_index.yaml` | registra os 2 domínios como normativos | YAML (texto) |
| `tests/test_f87_rtc_bases.py` | as conferências dos 8 ATs | Python 3 `unittest`, só biblioteca padrão |

---

## Key Decisions

### Decision 1: Cópia fiel do commit de origem, com troca só do nome da pasta

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-20 |

**Context:** as bases foram escritas na plataforma no formato do Open v2.62.1; o nome `reforma-tributaria-consumo`
não segue o padrão `rtc-*` decidido no Brainstorm.

**Choice:** `git archive b98450404` das duas pastas, renomear `reforma-tributaria-consumo` → `rtc-legislacao` e trocar
o nome antigo em todo texto, **menos** em `fontes/registro-captura-*.txt`, que ficam idênticos ao original. Uma
entrada nova no fim de cada `log.md` registra a cópia, o commit e a troca do nome.

**Rationale:** o catálogo de fontes confere o SHA-256 do registro de captura; mudar uma letra dele faz o
`validate_kb.py` reprovar (medido na cópia de trabalho: exit 2), e o registro é a prova de quando as fontes foram
baixadas.

**Alternatives Rejected:**
1. Recatalogar o registro com o hash novo — rejeitada porque apaga a prova de integridade da captura.
2. Manter o nome antigo — rejeitada no Brainstorm (o padrão `rtc-*` agrupa a família).

**Consequences:**
- o nome antigo sobrevive em 2 arquivos de registro, como exceção explícita do AT-002
- o conteúdo tributário fica exatamente o revisado na origem

---

### Decision 2: `alcance.json` na raiz da base, família por prefixo mais longo, critério conservador e motivo obrigatório

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-20 |

**Context:** nenhuma regra diz a que regime ou documento se aplica; o funil da s2 precisa disso. `tabelas/` é
reservado pelo `validate_kb.py` a tabela normativa datada com fonte catalogada.

**Choice:** `sdd/kb/<base>/alcance.json` com `data_base`, `revisado_por`, `como_casa`, `criterio`, `valores` e
`familias[]` (`prefixo`, `regimes`, `documentos`, `motivo`). Uma regra casa com a família cujo prefixo é o id inteiro
ou vem seguido de `-` no id; vence o prefixo mais longo; prefixo repetido é erro. `todos` por padrão; restringe só
quando o título da regra nomeia o regime ou o documento. **Toda** família traz `motivo` (governança G04 pede para as
restritas; exigir de todas é mais simples de conferir e explica também o `todos`).

**Rationale:** prefixo é o que as regras já têm (SIMPLES, NFE, NFSE…); o mais longo permite exceção fina
(`NFE-SIMPLES` dentro de `NFE`) sem lista de ids; erro de inclusão custa uma regra a mais no funil, erro de exclusão
esconde a regra.

**Alternatives Rejected:**
1. Campo novo no frontmatter de cada regra — rejeitada porque muda o formato do `sdd-kb` e as 96 regras.
2. Tabela fixa no programa, como o `ALCANCE` da NBC — rejeitada no Brainstorm (decisão 11).
3. Lista de ids por família — rejeitada porque regra nova da nota técnica ficaria sem alcance em silêncio.

**Consequences:**
- a s2 lê o alcance com 10 linhas de Python; regra nova de família conhecida entra sozinha
- a interpretação de cada restrição fica escrita e conferível pelo contador

---

### Decision 3: as conferências moram no teste; nenhum script novo em `sdd/bin/`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-20 |

**Context:** quem lê o alcance de verdade é a `sdd-rtc-review` (s2), cujo motor ainda não existe.

**Choice:** `conferir_alcance()` e `conferir_rastros()` são funções do `tests/test_f87_rtc_bases.py`; links e formato
das bases ficam com o `validate_kb.py` (reuso); CPF/CNPJ válido usa `cpf_valido`/`cnpj_valido` do
`sdd/bin/docs-varredura.py`, carregado por `importlib`.

**Rationale:** YAGNI: um script em `sdd/bin/` agora seria reescrito pelo motor da s2; o teste já roda no gate e no CI.

**Alternatives Rejected:**
1. `sdd/bin/rtc-alcance.py` — rejeitada porque duplicaria o leitor que a s2 põe no motor.
2. Regex próprio de link Markdown — rejeitada pela LM-062; o `validate_kb.py` já reprova link quebrado.

**Consequences:**
- a s2 move `conferir_alcance()` para o motor e o teste passa a chamá-lo

---

### Decision 4: rastro do repositório privado por hash, fixtures montadas na execução

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-20 |

**Context:** o teste vai para o pacote público; escrever nele o nome do repositório privado, um caminho `/Users/…` ou
um CNPJ válido seria o próprio vazamento e seria barrado pelo `publish-gate` (padrões `/Users/[a-z]+/`, CNPJ
formatado, 11 dígitos seguidos).

**Choice:** o nome privado entra só como os 16 primeiros caracteres hex do SHA-256 (sem 11 dígitos seguidos,
LM-012); as fixtures negativas (caminho, CNPJ válido) são montadas por concatenação e cálculo do dígito na hora.

**Rationale:** prova o lado negativo sem pôr o dado no pacote.

**Alternatives Rejected:**
1. Nome em texto claro — rejeitada: é o vazamento.
2. Pular o nome e conferir só caminho e CNPJ — rejeitada: o nome é o rastro mais provável numa cópia.

**Consequences:**
- quem lê o teste não sabe o nome conferido; o `docs-varredura.sh` da release continua sendo a 2ª barreira

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/kb/rtc-legislacao/` (77 arquivos) | Create | a lei da reforma, copiada de b98450404 com o nome novo e entrada nova no `log.md` | (general) | None |
| 2 | `sdd/kb/rtc-documentos-fiscais/` (67 arquivos) | Create | os documentos fiscais, copiados de b98450404, links para `rtc-legislacao` e entrada nova no `log.md` | (general) | None |
| 3 | `sdd/kb/rtc-legislacao/alcance.json` | Create | 26 famílias da lei | (general) | 1 |
| 4 | `sdd/kb/rtc-documentos-fiscais/alcance.json` | Create | 18 famílias dos documentos | (general) | 2 |
| 5 | `sdd/kb/_index.yaml` | Modify | registra os 2 domínios, `perfil: normativo` | (general) | 1, 2 |
| 6 | `tests/test_f87_rtc_bases.py` | Create | AT-001 a AT-008 | (general) | 3, 4, 5 |
| 7 | `MANIFEST.txt` | Modify | lista o teste novo do pacote | (general) | 6 |

**Total Files:** 7

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Leitor de link Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | Decision 3: links ficam com o `validate_kb.py`; o AT-002 usa o `links_em_prosa` dele |
| 11 dígitos seguidos no pacote barram o `publish-gate` | LM-012 | ✔ tratado | Decision 4: hash com 16 hex; as bases (com SHA-256 inteiros) ficam em `sdd/`, fora do pacote |
| Fixture com forma de chave bloqueia a S11 | LM-054 | N.A. | nenhuma fixture com forma de chave; CNPJ e caminho montados na execução (Decision 4) |
| Módulos de teste em paralelo derrubam teste de tempo | LM-031 | ✔ tratado | a suíte do gate roda em série (`unittest discover`), sem `&` |
| Gate que só confere fiação | LM-001 | ✔ tratado | cada AT executa a conferência sobre os arquivos reais e sobre fixture negativa |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | o Build roda o teste antes das bases existirem (vermelho) e grava `AT-nnn.antes.log` |

---

## Contrato de aceite

N.A. (1 camada: só dados e teste, sem `layers:` no projeto)

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–7 | sem especialista no harness; arquivos acoplados pelo teste |

**Agent Discovery:**
- Scanned: `.claude/agents/` (ausente no projeto)
- Matched by: —

---

## Code Patterns

### Pattern 1: família da regra pelo prefixo mais longo

```python
def familia_de(rid, prefixos):
    casam = [p for p in prefixos if rid == p or rid.startswith(p + "-")]
    return max(casam, key=len) if casam else None
```

### Pattern 2: carregar uma função de um script com hífen no nome

```python
spec = importlib.util.spec_from_file_location("docs_varredura", RAIZ / "sdd" / "bin" / "docs-varredura.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
```

candidato a pattern: testes (carregar script de `sdd/bin/` por caminho)

### Pattern 3: Configuration Structure

```json
{"data_base": "2026-12-19", "revisado_por": "PENDENTE DE REVISÃO",
 "familias": [{"prefixo": "NFSE", "regimes": "todos", "documentos": ["nfse"], "motivo": "o título diz 'NFS-e'"}]}
```

---

## Data Flow

```text
1. git archive b98450404 (2 pastas) → cópia de trabalho fora do projeto
   │
   ▼
2. renomear a pasta da lei; trocar o nome antigo no texto (menos registro-captura); entrada nova no log.md
   │
   ▼
3. alcance.json por base; 2 domínios no _index.yaml
   │
   ▼
4. validate_kb.py na cópia (exit 0) → copiar para sdd/kb/ → tests/test_f87_rtc_bases.py
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| repositório da plataforma (leitura única, `git archive`) | git local | nenhuma (máquina do mantenedor) |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Aceitação | AT-001 a AT-008 | `tests/test_f87_rtc_bases.py` | `unittest` | 8 de 8 ATs |
| Regressão | NBC | `tests/test_f79*.py` | `unittest` | sem mudança |
| Suíte | tudo | `tests/test_*.py` | `unittest` | verde (o vermelho conhecido do resolver só na sessão do Claude passa no CI) |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-003 | `sdd/kb/rtc-documentos-fiscais/alcance.json` | `"prefixo": "CTE"` | `"prefixo": "CTX"` | regra CTE-FIM-FSDA-EPEC-GLOBALIZADO sem família e família CTX sem regra |
| AT-008 | `tests/test_f87_rtc_bases.py` | `        if not str(f.get("motivo") or "").strip():` | `        if False:` | a fixture da família restrita sem motivo passa a ser aceita (teste vermelho) |
| AT-005 | `tests/test_f87_rtc_bases.py` | `        if CAMINHO_ABSOLUTO.search(texto):` | `        if False:` | a fixture com caminho absoluto deixa de reprovar |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| `alcance.json` ausente ou ilegível | a conferência devolve o problema com o nome da base | No |
| regra sem família, família sem regra, prefixo repetido, valor fora da lista, motivo vazio | um problema por linha, com base e família ou regra | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma configuração nova |

---

## Segurança

1. **Segredos:** N.A. — nenhum segredo.
2. **Quem vê e quem muda cada tabela:** N.A. — sem banco; as bases são públicas no repositório e só mudam por commit revisado.
3. **Credencial de agente ou integração:** N.A.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (linha Segurança N.A.); o vazamento do privado é o AT-005.

---

## Desempenho

N.A. — sem banco de dados (linha Desempenho do DEFINE).

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | as mensagens de falha dos testes citam base, família, regra ou arquivo, nunca o trecho achado |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|------|------------|----------|-----------|
| D1 | revisor codex e auditor deepseek: 0 achados (aprovado com a ressalva de que a prova vem no Build) | — | sem achados | `sdd/reports/reviews/EXTERNAL_REVIEW_20261220-070723/` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-20 | design-agent | Initial version |
| 1.1 | 2026-12-20 | build | sabotagem do AT-008 com o trecho real (motivo em branco também reprova) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_RTC.md`
