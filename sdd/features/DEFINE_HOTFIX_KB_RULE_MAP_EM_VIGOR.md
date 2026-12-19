# DEFINE: HOTFIX_KB_RULE_MAP_EM_VIGOR — o RULE_MAP da sdd-kb para de afirmar "em vigor" sem conferir (F81)

> Sem `vigencia.ate`, a coluna Vigência do RULE_MAP passa a dizer "<de> → sem termo final", e o cabeçalho ganha uma
> legenda fixa: `premissa` e `nao-confirmado` não se aplicam sem ressalva. O mapa continua determinístico.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_KB_RULE_MAP_EM_VIGOR (frente F81; origem: issue robertodiasduarte/sdd-open#51) |
| **Código** | F81.1 |
| **Date** | 2026-12-19 |
| **Author** | define-agent |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

`render_rule_map` (`.agents/skills/sdd-kb/scripts/kb_normativo.py`, linha 196) escreve "em vigor" sempre que
`vigencia.ate` é null, sem olhar o `status` nem a data de início. O exemplo da skill mostra a regra `premissa`
UB12-10-EXC1 como "2026-08-03 → em vigor"; uma regra `nao-confirmado` sai igual; uma regra que começa em 2033 sai
"2033-01-01 → em vigor" e o validador aprova. O `index.md` do exemplo manda ler o RULE_MAP para saber "o que vale numa
data", então a célula afirma o que ninguém conferiu.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Profissional que mantém uma KB normativa | lê o RULE_MAP para decidir se aplica uma regra | o mapa diz "em vigor" para regra que é só interpretação ou que ainda não começou |
| Agente que consulta a KB | lê só o RULE_MAP, como o `index.md` manda | aplica sem ressalva uma regra `premissa` ou futura |
| Quem atualiza a skill num projeto | já tem RULE_MAP gerado pela 2.3.3 | precisa saber que tem de regerar o mapa |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | Sem `ate`, a célula diz "<de> → sem termo final", para qualquer status e qualquer data de início |
| **MUST** | O mapa não depende da data em que é gerado nem da data de hoje (o validador o confere byte a byte) |
| **MUST** | O cabeçalho do RULE_MAP traz a legenda: `premissa` e `nao-confirmado` não se aplicam sem ressalva |
| **MUST** | Nenhuma ocorrência de "em vigor" / "in force" na skill sdd-kb (código, mensagens, referência, exemplo) |
| **MUST** | Regra com `ate` continua "<de> → <ate>"; as colunas e o leitor do `kb-dominios.py` continuam como estão |
| **SHOULD** | As notas da versão dizem que toda KB normativa existente precisa regerar o RULE_MAP |

---

## Medido antes da mudança (2026-12-19, sdd-kb 2.3.3)

| O quê | Resultado |
|---|---|
| Regra `premissa` do exemplo (UB12-10-EXC1) | "2026-08-03 → em vigor" |
| Regra mudada para `nao-confirmado`, `ate: null` | "… → em vigor" |
| Regra com `de: 2033-01-01`, `ate: null`, mapa regerado | "2033-01-01 → em vigor", validador exit 0 |
| Só a troca do rótulo, sem regerar o exemplo | `gate.sh` da skill vermelho; verde depois de regerar |
| Testes do perfil normativo, antes e depois da troca | 62 passam nos dois |
| Testes que prendem o rótulo hoje | nenhum |

---

## Success Criteria

- [ ] 0 ocorrências de "em vigor" no RULE_MAP gerado para regras `confirmado`, `premissa`, `nao-confirmado` e com início em 2033 (hoje: 1 por regra sem `ate`)
- [ ] RULE_MAP byte a byte igual quando gerado com 2 datas de hoje diferentes
- [ ] 1 linha de legenda no cabeçalho, com `premissa` e `nao-confirmado`
- [ ] 0 ocorrências de "em vigor" / "in force" em `.agents/skills/sdd-kb/` (hoje: 7)
- [ ] 62 testes do perfil normativo de hoje continuam passando, mais os novos; `gate.sh` da skill verde
- [ ] sdd-kb 2.3.4 com o CHANGELOG mandando regerar o RULE_MAP

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** `kb_normativo.py rule-map` gera o mapa de uma regra com `vigencia.ate` null, com status `confirmado`, `premissa` ou `nao-confirmado`, a célula Vigência **shall** ser "<de> → sem termo final" e o RULE_MAP **shall** não conter "em vigor" | test |
| AT-002 | State-driven | **While** a regra começa depois da data de geração (`de: 2033-01-01`, `ate: null`), o gerador **shall** escrever "2033-01-01 → sem termo final" e o mapa **shall** sair byte a byte igual com duas datas de hoje diferentes (`SDD_KB_HOJE`) | test |
| AT-003 | Ubiquitous | O cabeçalho do RULE_MAP **shall** ter uma linha de legenda fixa, fora da tabela, dizendo que `premissa` e `nao-confirmado` não se aplicam sem ressalva | test |
| AT-004 | Non-regression | Uma regra com `ate` **shall continue to** sair "<de> → <ate>", com as mesmas 9 colunas, e o `kb-dominios.py` **shall continue to** listar regra → teste de um RULE_MAP com a legenda | test |
| AT-005 | Unwanted | **If** uma KB tem o RULE_MAP gerado pela versão anterior ("→ em vigor"), **then** o `validate_kb.py` **shall** reprovar com "RULE_MAP.md: missing or differs" e o comando que o regera | test |
| AT-006 | Unwanted | **If** a `data_fato` de um caso cai fora da vigência de uma regra sem `ate`, **then** a mensagem do validador **shall** mostrar "(<de> → sem termo final)", nunca "em vigor" | test |
| AT-007 | Ubiquitous | O exemplo normativo **shall** passar no validador e no `gate.sh` da skill, e a pasta `.agents/skills/sdd-kb/` **shall** ter 0 ocorrências de "em vigor" e "in force" | test |
| AT-008 | Ubiquitous | A skill sdd-kb **shall** sair com versão nova de correção e um item no CHANGELOG que manda regerar o RULE_MAP, aprovada pelo `check-versions` e pelo `publish-gate` | test |

| AT-009 | Ubiquitous | Toda base normativa do pacote (`sdd/kb/nbc-*`, 9 bases) **shall** passar no `rule-map --check` da sdd-kb nova, e a semente da `sdd-nbc-review` **shall** levar os mesmos RULE_MAP, sem o rótulo "→ em vigor" | test |

N.A. considerado: **Where** — não há opção nova; a legenda e o rótulo valem para toda KB normativa.

---

## Clarifications

### Session 2026-12-19

- [x] (escopo) Que rótulo sem termo final? → "<de> → sem termo final": deixa de afirmar que a regra vale hoje e resolve também a regra que começa no futuro (Roberto, decisão da frente)
- [x] (dados) Comparar com a data de hoje ou de geração? → não: o validador confere o mapa byte a byte, e um mapa válido hoje reprovaria amanhã (Roberto)
- [x] (UX) Sufixo "(não confirmada)" por linha, como a issue sugere? → não: repete a coluna Status e põe a dúvida na vigência, quando na `premissa` a dúvida é da interpretação. No lugar, uma legenda no cabeçalho (Roberto)
- [x] (terminologia) Redação da legenda → `> Vigência: sem data final, a célula diz "sem termo final" e não afirma que a regra vale numa data; compare a data do fato com de e ate. Status premissa e nao-confirmado não se aplicam sem ressalva escrita.` (agente; texto fixo, o mapa continua determinístico)
- [x] (integrações) A legenda quebra o leitor do `kb-dominios.py`? → não: ele só lê linhas que começam por `|`; o AT-004 prende isso
- [x] (restrições) Os RULE_MAP já existentes nos projetos? → reprovam no validador até regerar; a mensagem já dá o comando, e o CHANGELOG avisa (AT-005, AT-008)
- [x] (escopo) As 9 bases `sdd/kb/nbc-*` e a semente da `sdd-nbc-review`, que chegaram com a v2.62.0 depois do DEFINE? → entram nesta frente (AT-009): o raio de impacto da release achou as 9 reprovando no validador novo e a semente instalando no aluno uma base já reprovada; regerar é o que a frente manda fazer com toda KB normativa existente. A `sdd-nbc-review` sobe para 1.0.1, porque a semente é dela (agente, 2026-12-19)
- [x] (escopo) A cópia do teste no starter (`scripts/starter/raiz/tests/test_sdd_kb_normativo.py`)? → recebe os testes AT-001 a AT-007 que só dependem da skill; ela roda no sdd-starter, com o caminho da skill de lá, e não entra no gate daqui. Ficam só em `tests/` o do `kb-dominios.py` (AT-004) e o AT-009, porque o starter não tem `sdd/bin/` nem `sdd/kb/` (revisão externa, rodada 2, N1)

### Session 2026-12-19 (governança)

- [x] (governança) revisor fresco: REVISADO, 0 lacunas — tema tributo pelo sentido (KB de regras fiscais); G11 (regra com vigência) já coberto pelo esquema `vigencia` e pelos AT-002, AT-005 e AT-006; 19 itens N.A. Ele registrou contaminação: recebeu também o pedido da frente, copiado pelo ambiente, e revisou pelo arquivo

### Segurança

- [x] (segurança) gatilhos: nenhum — gerador local de Markdown e validador; sem login, rota pública, banco, envio de arquivo, IA nem dado de terceiros

### Desempenho

- [x] (desempenho) N.A. — sem tabela, migration nem consulta de banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_sdd_kb_normativo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_sdd_kb*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_kb_dominios.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f32_kb_wiki.py' && bash .agents/skills/sdd-kb/scripts/gate.sh && ! git grep -n -i -e 'em vigor' -e 'in force' -- .agents/skills/sdd-kb"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

**Rastreabilidade:** o AT-009 é o método `test_at009_*` da mesma classe, dentro do `test_sdd_kb*.py` do `cmd` (o `cmd` não mudou). AT-001 a AT-006 têm métodos `test_at00N_*` na classe `RuleMapVigencia` de
`tests/test_sdd_kb_normativo.py`; o AT-004 também é o `test_kb_dominios.py` com o RULE_MAP de teste regerado; o AT-007
é o `gate.sh`, o `git grep` do `cmd` e o método `test_at007_*`; o AT-008 é o `check-versions` e o `publish-gate`.

**Baseline vermelho:** sem a correção, falham AT-001, AT-002, AT-003, AT-005, AT-006, AT-007 e AT-008. O AT-004 já
passa: quem prova que ele avalia algo é a sabotagem do Build (trocar o "<de> → <ate>" ou tirar o leitor da legenda).

---

## Out of Scope

- Gerar o sdd-starter e atualizar o repositório Wordpress: depois, a partir da versão publicada
- Mudar o esquema da regra (campos de `vigencia`, valores de `status`)
- Comentar ou fechar a issue #51: o fecho entrega o texto da resposta para o Roberto postar
- Regerar RULE_MAP de projetos dos alunos: cada um regera depois de atualizar, com o comando da mensagem

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3.9, sem dependência nova; o mapa não lê relógio | rótulo e legenda são texto fixo |
| Compatibilidade | O validador continua conferindo o RULE_MAP byte a byte | toda KB normativa existente reprova até regerar |
| Publicação | Commits citam a issue #51 sem "fixes"/"closes" | a issue fica aberta para o Roberto responder |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-kb/` (scripts, references, assets, CHANGELOG, SKILL.md); `tests/`; `scripts/starter/raiz/tests/` | — |
| **KB Domains** | nenhum | o repositório não tem `sdd/kb/` |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | gerador de Markdown e validador |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — feita em 2026-12-19 fora da frente, resumida em "Medido antes da mudança" | 2026-12-19 |
| **Governança** | GOVERNANCA_REVIEW_HOTFIX_KB_RULE_MAP_EM_VIGOR.md · 0 aplicadas · 0 recusadas · 0 adiadas | 2026-12-19 |
| **Segurança** | N.A. — comando local que gera Markdown, sem login, rota pública, banco, envio de arquivo nem chamada paga | 2026-12-19 |
| **Desempenho** | N.A. — sem tabela, migration nem consulta de banco | 2026-12-19 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | O `kb-dominios.py` só lê linhas que começam por `|` | a legenda viraria cabeçalho da tabela | [x] lido em `sdd/bin/kb-dominios.py:80-86` |
| A-002 | `render_rule_map` não lê data nenhuma hoje | o AT-002 testaria o óbvio | [x] lido; o AT-002 prende que continue assim |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | reproduzido em 3 casos |
| Users | 3 | quem mantém, agente, quem atualiza |
| Goals | 3 | decisão de desenho já tomada |
| Success | 3 | contagens |
| Scope | 3 | exclusões listadas |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

UX review pulado: não há tela; muda o texto de uma coluna e uma linha de legenda num Markdown gerado.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-19 | define-agent | AT-001 a AT-008 |
| 1.1 | 2026-12-19 | release | AT-009: as 9 bases NBC e a semente da sdd-nbc-review, achadas pelo raio de impacto depois da junção com a v2.62.0 |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md`
