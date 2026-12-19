# DESIGN: HOTFIX_KB_RULE_MAP_EM_VIGOR — RULE_MAP sem "em vigor" (F81)

> Uma constante de rótulo e uma de legenda no `kb_normativo.py`, usadas pelo gerador e pela mensagem do validador;
> o exemplo regerado; a referência, a receita do exemplo e o teste do `kb-dominios` acertados; sdd-kb 2.3.4.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_KB_RULE_MAP_EM_VIGOR |
| **Código** | F81.1 |
| **Date** | 2026-12-19 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md](./DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
rules/<ID>.md ──read_rules──▶ kb_normativo.render_rule_map ──▶ RULE_MAP.md
                                   │  título
                                   │  RULE_MAP_LEGENDA  (linha "> …", fixa)
                                   │  tabela: Vigência = "<de> → <ate>" | "<de> → " + SEM_TERMO_FINAL
                                   ▼
validate_kb.py ── compara byte a byte com render_rule_map ── "RULE_MAP.md: missing or differs … run …"
              └── caso fora da vigência: "(<de> → <ate> | SEM_TERMO_FINAL)"   (mesma constante)
sdd/bin/kb-dominios.py ── lê só as linhas que começam por "|" (a legenda não entra)
```

Nenhuma leitura de relógio entra no gerador: o rótulo e a legenda são texto fixo.

---

## Components

| Componente | Papel | Muda |
|---|---|---|
| `kb_normativo.py` | gera o RULE_MAP | `SEM_TERMO_FINAL`, `RULE_MAP_LEGENDA`, célula Vigência |
| `validate_kb.py` | confere a KB | mensagem do caso fora da vigência e a do `ate` inválido |
| exemplo normativo | prova e modelo da skill | RULE_MAP regerado; passo 3 da receita |
| `references/normativo.md` | contrato do campo | "`ate: null` sem termo final" e a legenda no `## RULE_MAP` |
| testes | prova | classe `RuleMapVigencia` (já commitada, vermelha); fixture do `test_kb_dominios.py` |

---

## Key Decisions

### Decision 1: Rótulo fixo "sem termo final", sem relógio

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** o mapa é conferido byte a byte; o rótulo atual afirma vigência efetiva.
**Choice:** `ate` null ⇒ `"<de> → sem termo final"`, para todo status e toda data de início.
**Rationale:** diz só o que o arquivo da regra diz; vale igual hoje e daqui a 10 anos (decisão do Roberto na frente).
**Alternatives Rejected:** 1. comparar `de` com a data de geração — rejeitada porque um mapa válido hoje reprovaria amanhã · 2. sufixo "(não confirmada)" por linha — rejeitada porque repete a coluna Status e põe a dúvida na vigência.
**Consequences:** todo RULE_MAP existente reprova até regerar · o mapa deixa de afirmar o que ninguém conferiu.

### Decision 2: Legenda numa linha `>` entre o título e a tabela

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** quem lê só o mapa precisa saber que `premissa` e `nao-confirmado` pedem ressalva.
**Choice:** constante `RULE_MAP_LEGENDA`, uma linha:
`> Vigência: sem data final, a célula diz "sem termo final" e não afirma que a regra vale numa data; compare a data do fato com \`de\` e \`ate\`. Status \`premissa\` e \`nao-confirmado\` não se aplicam sem ressalva escrita.`
**Rationale:** fora da tabela, o `kb-dominios.py` não a lê (só linhas com `|`); texto fixo mantém o mapa determinístico.
**Alternatives Rejected:** 1. juntar ao título (`RULE_MAP_HEADER`) — rejeitada porque o título é procurado por outros textos e ficaria longo · 2. nota de rodapé — rejeitada porque quem lê a primeira tela não a vê.
**Consequences:** +2 linhas no topo de todo RULE_MAP.

### Decision 3: Uma constante para o gerador e para o validador

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** "em vigor" estava escrito em dois scripts.
**Choice:** `validate_kb.py` usa `kn.SEM_TERMO_FINAL` (já importa `kb_normativo as kn`); a mensagem do `ate` inválido passa a "use null when there is no end date".
**Rationale:** um lugar só para o rótulo; o AT-007 varre a pasta inteira da skill.
**Alternatives Rejected:** 1. repetir o texto nos dois — rejeitada porque foi assim que os dois ficaram errados juntos.
**Consequences:** nenhuma nova dependência.

### Decision 4: sdd-kb 2.3.4, aviso de regerar no CHANGELOG

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** correção que muda a saída de um gerador conferido byte a byte.
**Choice:** versão de correção 2.3.4 no `SKILL.md` (frontmatter, linha da primeira resposta e `--versao` da Abertura) e no `evals/cases.json` e item no CHANGELOG com o comando `python3 .agents/skills/sdd-kb/scripts/kb_normativo.py rule-map sdd/kb/<slug>`.
**Rationale:** o esquema não muda; só o texto gerado.
**Alternatives Rejected:** 1. 2.4.0 — rejeitada porque não há função nova para quem usa.
**Consequences:** a release do pacote é de correção.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|---|---|---|---|---|
| 1 | `.agents/skills/sdd-kb/scripts/kb_normativo.py` | Modify | constantes e célula Vigência | executor | — |
| 2 | `.agents/skills/sdd-kb/scripts/validate_kb.py` | Modify | 2 mensagens | executor | 1 |
| 3 | `.agents/skills/sdd-kb/assets/example-kb-normativo/RULE_MAP.md` | Modify | regerado pelo item 1 | executor | 1 |
| 4 | `.agents/skills/sdd-kb/assets/example-kb-normativo/patterns/conferir-vigencia-antes-de-usar.md` | Modify | passo 3 sem "em vigor" | executor | — |
| 5 | `.agents/skills/sdd-kb/references/normativo.md` | Modify | campo `ate` e a legenda | executor | — |
| 6 | `.agents/skills/sdd-kb/SKILL.md` | Modify | versão 2.3.4 | executor | 9 |
| 7 | `.agents/skills/sdd-kb/CHANGELOG.md` | Modify | item 2.3.4, regerar o RULE_MAP | executor | — |
| 8 | `tests/test_kb_dominios.py` | Modify | fixture com a legenda e "sem termo final" | executor | 1 |
| 9 | `.agents/skills/sdd-kb/evals/cases.json` | Modify | `version` 2.3.4, igual ao SKILL.md (o `check-versions` confere) | executor | — |
| 10 | `tests/test_f32_kb_wiki.py` | Modify | a versão que o teste espera do `evals/cases.json` passa a 2.3.4 | executor | 9 |

| 11 | `sdd/kb/nbc-*/RULE_MAP.md` (9 bases) | Modify | regerados pelo item 1 | release | 1 |
| 12 | `.agents/skills/sdd-nbc-review/semente/nbc-kb.json` | Modify | regerada por `nbc_review.py semente .` | release | 11 |
| 13 | `.agents/skills/sdd-nbc-review/SKILL.md`, `manifest.json`, `evals/cases.json` | Modify | versão 1.0.1 | release | 12 |

**Total Files:** 13

Já commitados no Define (b7b3208): `tests/test_sdd_kb_normativo.py` e `scripts/starter/raiz/tests/test_sdd_kb_normativo.py`.
Nenhum arquivo novo: o `MANIFEST.txt` não muda.

---

## Landmines aplicáveis

Varredura rodada em 2026-12-19 (`RULE_MAP`, `kb_normativo`, `validate_kb`, `sdd-kb`, `CHANGELOG`, `versão da skill`, `starter`, `MANIFEST`).

| LM | Veredito | Como |
|---|---|---|
| LM-035 (skill gerada pelo starter) | ✔ tratado | `sdd-kb` está em `scripts/starter/lista.txt`; nenhum texto novo cita `sdd/bin/`; rodar `test_gerar_starter.py` antes do gate |
| LM-037 (arquivo novo fora do MANIFEST; pacote sai do commit) | ✔ tratado | nenhum arquivo novo; commitar o build antes do gate |
| LM-012 (11 dígitos seguidos) | ✔ tratado | nenhum hash nem número longo no texto novo |
| LM-053 (versão em `modos.tsv`) | N.A. | `sdd-kb` não está em `scripts/starter/modos.tsv` |
| LM-062 (regex de links do `validate_kb.py`) | N.A. | o leitor de links não muda |
| LM-078 (scanner lê a pasta da skill) | N.A. | não é conserto de selo; o CHANGELOG não tem vocabulário de alerta |

---

## Contrato de aceite

O `cmd` do Verify Gate do DEFINE, sem mudança. Os 8 testes `test_at00N_*` da classe `RuleMapVigencia` estão
commitados e 6 deles vermelhos (`sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/baseline-vermelho.log`).

---

## Agent Assignment Rationale

Uma tarefa só, pequena e acoplada (o RULE_MAP do exemplo depende do gerador): um executor.

---

## Code Patterns

### Pattern 1: célula Vigência (candidato a pattern: python)

```python
SEM_TERMO_FINAL = "sem termo final"
RULE_MAP_LEGENDA = ("> Vigência: sem data final, a célula diz \"sem termo final\" e não afirma que a regra vale numa "
                    "data; compare a data do fato com `de` e `ate`. Status `premissa` e `nao-confirmado` não se "
                    "aplicam sem ressalva escrita.")
...
lines = [RULE_MAP_HEADER, "", RULE_MAP_LEGENDA, "", "| Regra | Vigência | …", "|---|…"]
...
f"{_cell(vig.get('de'))} → {_cell(vig.get('ate')) if vig.get('ate') else SEM_TERMO_FINAL}",
```

### Pattern 2: mensagem do validador

```python
f"... is outside the vigência of {rid} ({vig['de']} → {vig.get('ate') or kn.SEM_TERMO_FINAL})"
```

---

## Data Flow

1. `rule-map <dir>` lê `rules/*.md` e `fontes/CATALOGO.md`; escreve o título, a legenda e a tabela.
2. `validate_kb.py` gera o mesmo texto em memória e compara com o arquivo; diferente ⇒ FAIL com o comando.
3. `kb-dominios.py` lê as linhas `|` do mapa e lista regra → teste.

---

## Integration Points

| Consumidor | Contrato | Efeito |
|---|---|---|
| `sdd/bin/kb-dominios.py` | linhas `|`, cabeçalho com "Teste" | nenhum (AT-004) |
| KBs normativas dos projetos | RULE_MAP byte a byte | reprovam até regerar (AT-005, CHANGELOG) |
| sdd-starter | copia a skill e a cópia do teste | fora do escopo; gerado depois da release |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| unidade/integração | AT-001 a AT-007 | `tests/test_sdd_kb_normativo.py::RuleMapVigencia` | 8 verdes |
| regressão | 62 testes normativos + `test_sdd_kb.py`, `test_kb_dominios.py`, `test_f32_kb_wiki.py` | unittest | todos verdes |
| gate da skill | exemplo aceito, casos ruins rejeitados | `gate.sh` | exit 0 |
| pacote | AT-008 | `check-versions`, `publish-gate` | exit 0 |
| starter | LM-035 | `test_gerar_starter.py` | verde |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-004 | `.agents/skills/sdd-kb/scripts/kb_normativo.py` | `{_cell(vig.get('ate')) if vig.get('ate') else SEM_TERMO_FINAL}` | `{SEM_TERMO_FINAL}` | `test_at004_regra_com_ate_e_colunas_continuam` vermelho (ALIQ-REF-2026 perde o `2026-12-31`) |
| AT-003 | `.agents/skills/sdd-kb/scripts/kb_normativo.py` | as linhas `RULE_MAP_LEGENDA,` e `"",` da lista `lines` | nada | `test_at003_*` vermelho |
| AT-006 | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `vig.get('ate') or kn.SEM_TERMO_FINAL` | `vig.get('ate') or 'em vigor'` | `test_at006_*` vermelho |

---

## Error Handling

Sem caminho de erro novo: `vigencia` inválida continua reprovada pelas mensagens de hoje; só o texto do `ate` inválido muda.

---

## Configuration

Nenhuma.

---

## Segurança

1. Segredos: N.A. — nenhum.
2. Tabelas: N.A. — sem banco.
3. Credencial de agente ou integração: N.A.
4. Cabeçalhos e CORS: N.A. — sem host.
5. Itens aplicados no Define: N.A. — linha Segurança N.A.

---

## Desempenho

N.A. — sem tabela, migration nem consulta (linha Desempenho do DEFINE).

---

## Observability

A mensagem do validador já diz o comando que regera o mapa; nada novo.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| — | — | — | — | — |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-19 | design-agent | 4 decisões, 8 arquivos |
| 1.1 | 2026-12-19 | design-agent | CORRIGIR na rodada 1: `evals/cases.json` entra no manifest (item 9); o executor do SKILL.md parou porque o `check-versions` exige a mesma versão nos dois |
| 1.2 | 2026-12-19 | design-agent | CORRIGIR depois do gate da rodada 1: `tests/test_f32_kb_wiki.py` fixa a versão do `evals/cases.json` (item 10) |
| 1.4 | 2026-12-19 | release | itens 11 a 13: o raio de impacto achou as bases NBC (vindas com a v2.62.0) e a semente da sdd-nbc-review no formato antigo; AT-009 |
| 1.3 | 2026-12-19 | build | sabotagem do AT-003 descrita pelo trecho real (a legenda fica em linhas próprias da lista `lines`) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_HOTFIX_KB_RULE_MAP_EM_VIGOR.md`
