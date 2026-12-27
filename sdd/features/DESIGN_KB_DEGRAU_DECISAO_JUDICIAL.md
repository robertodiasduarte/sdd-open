# DESIGN: Atos interpretativos na sdd-kb — tipos, ficha do ato e travas (F93 s1)

> Uma ficha por ato em `fontes/fichas/`, lida por uma função nova do `validate_kb.py`; três tipos novos na lista de
> degraus; o campo `apoio` na regra e na célula Fonte do RULE_MAP. Nada muda para a base que não usa os três.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL |
| **Código** | F93.1 |
| **Date** | 2026-12-27 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md](./DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md) |
| **Protótipo** | [s1-prototipo.patch](../anexos/F93/s1-prototipo.patch), o texto completo de cada mudança |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 base normativa                                 sdd-kb 2.4.0
 ┌─────────────────────────────┐
 │ fontes/CATALOGO.md          │──▶ read_catalogo ──┐        (8 colunas, sem mudança)
 │ fontes/fichas/<id>.md  NOVO │──▶ read_fichas ────┤
 │ rules/*.md  (+ apoio)       │──▶ read_rules ─────┤
 └──────────────┬──────────────┘                    ▼
                │                        validate_kb.check_normativo
                │                          └─ check_fichas  NOVA
                │                               ├─ check_ficha: a ficha, sozinha (campos, datas, CPF, tamanho)
                │                               ├─ catálogo ⇄ ficha: falta ficha (FAIL ou WARN)
                │                               ├─ ficha → regra: suspende/afasta pede conflito_com
                │                               └─ regra → ficha: teto do status, superada, vinculada, apoio
                ▼
      render_rule_map(rules, catálogo) ──▶ RULE_MAP.md   (apoio na célula Fonte; NÃO lê ficha)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `kb_normativo.py` | tipos novos, listas de valores da ficha, `read_fichas`, `apoio` no RULE_MAP | Python 3.9+, stdlib |
| `validate_kb.py` | `check_ficha` (uma ficha) e `check_fichas` (o que cada ficha permite às regras) | idem |
| `FICHA_TEMPLATE.md` | molde da ficha | Markdown |
| exemplo normativo | um ato fictício com ficha, apoio de uma regra | Markdown |
| `gate.sh` | 3 casos bons e 9 ruins a mais: 10 aceitas, 26 rejeitadas | bash 3.2 |
| `references/`, `SKILL.md` | os dois grupos de fonte, a tabela do teto, a ficha nos modos, a tradução das mensagens | Markdown |
| testes | 37 testes `test_f93_at001_` a `test_f93_at013_`, na suíte do Open e na cópia do starter | unittest |

---

## Key Decisions

### Decision 1: A ficha é um arquivo por ato, fora do catálogo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-27 |

**Context:** quem o ato obriga e se ainda vale são dados novos; o validador exige as 8 colunas exatas do catálogo.

**Premissas:**
- coluna nova no catálogo reprova toda base existente — origem: codigo `.agents/skills/sdd-kb/scripts/kb_normativo.py:40` · estado: conferida

**Choice:** `fontes/fichas/<id do catálogo>.md`, com cabeçalho na gramática do `parse_frontmatter` atual e até 80 linhas.

**Rationale:** a base antiga não muda, e a ficha cabe uma explicação que a célula de tabela não comporta.

**Alternatives Rejected:**
1. Coluna nova no catálogo - quebra a base de todo aluno.
2. Campos na regra - o mesmo ato sustenta várias regras, e a classificação dele se repetiria.

**Consequences:**
- mais um arquivo por ato; só decisão judicial e administrativa são obrigadas a ter.

---

### Decision 2: O validador confere a coerência, em duas passadas

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-27 |

**Context:** campo de tipo errado não pode virar `Traceback`, e ficha ausente não pode passar por falta de item a conferir.

**Choice:** `check_ficha` olha uma ficha por vez e só devolve verdadeiro quando todo campo é confiável; `check_fichas`
cruza com o catálogo e as regras usando só as fichas confiáveis. A ausência é conferida a partir do **catálogo**, não
da pasta. A chamada fica depois do `sanitize_rule`, antes da conferência de `conflito_com`.

**Rationale:** ficha quebrada já reprovou na primeira passada, então a segunda não precisa se defender de tipo errado.

**Alternatives Rejected:**
1. Reaproveitar `sanitize_rule` para a ficha - os campos e as mensagens são outros.
2. Parar na primeira ficha ruim - a pessoa consertaria uma por rodada.

**Consequences:**
- regra apoiada em ficha quebrada só mostra o erro da ficha; consertada a ficha, o teto aparece na rodada seguinte.

---

### Decision 3: Só a `fonte` decide o teto; o RULE_MAP não lê a ficha

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-27 |

**Context:** o motor dos revisores gera o RULE_MAP numa pasta só com `rules/` e o catálogo.

**Premissas:**
- `render_rule_map` só recebe regras e catálogo — origem: codigo `.agents/skills/sdd-kb/scripts/kb_normativo.py` (`def render_rule_map`) · estado: conferida

**Choice:** `apoio` entra no fim da célula Fonte (`… · ato-tecnico · apoio: A, B`), sem coluna nova e sem dizer nada da ficha.
Apoio fraco não rebaixa a regra que tem norma; apoio forte não promove a que tem só o ato.

**Rationale:** as 9 colunas continuam, e quem lê o mapa hoje continua lendo.

**Alternatives Rejected:**
1. Décima coluna Apoio - muda toda linha de toda base e obriga a regerar.
2. Mostrar `vincula` no mapa - o motor não teria a ficha à mão e o mapa divergiria.

**Consequences:**
- quem quiser saber a força do apoio abre a ficha.

---

### Decision 4: Decisão que suspende ou afasta exige o conflito na regra, mesmo depois de superada

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-27 |

**Context:** a regra atingida é a que o software lê; a ficha sozinha não avisa ninguém.

**Choice:** cada id de `regras_afetadas` que existe na base tem de citar em `conflito_com` o ato, ou uma regra que tenha o
ato como `fonte`. Vale também para a regra atingida que tem o próprio ato como `fonte`; citar a si mesma não conta. A
exigência não some quando o ato vira `superada`.

**Rationale:** o fato ocorrido durante a suspensão continua precisando do aviso; o índice conta o desfecho.

**Alternatives Rejected:**
1. Fechar a regra com `ate:` por conta própria - decisão provisória não revoga a norma; quem decide é a pessoa.

**Consequences:**
- a pessoa que quiser apagar o rastro tira a regra de `regras_afetadas`, com entrada no `log.md`.

---

### Decision 5: O protótipo completo vai num anexo, e cada tarefa lê o seu trecho

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-27 |

**Context:** são 25 arquivos, e cada tarefa é feita por um agente novo que só recebe o caminho deste DESIGN.

**Choice:** `sdd/anexos/F93/s1-prototipo.patch` traz o texto proposto de cada arquivo, menos a cópia do starter. A tarefa 1
grava os testes e os vê falhar no código atual; as outras leem o trecho do seu arquivo, revisam linha a linha contra o
DEFINE e aplicam só ele: `git apply --include='<arquivo>' sdd/anexos/F93/s1-prototipo.patch`.

**Rationale:** o texto já foi provado junto (gate verde, 37 testes, 11 bases iguais), e 25 agentes não o reinventam de 25 jeitos.

**Alternatives Rejected:**
1. Todo o código em Code Patterns - 1.500 linhas dentro do DESIGN.

**Consequences:**
- mudança no protótipo durante a revisão deste DESIGN é feita no anexo; depois do primeiro commit de código, vale o código.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_sdd_kb_normativo.py` | Modify | classe `AtosInterpretativos` (AT-001 a AT-013); `import json` no topo; a contagem de fontes do exemplo passa a 5. **Vermelho esperado** no código atual, ver "Verificação por tarefa" | (general) | None |
| 2 | `.agents/skills/sdd-kb/scripts/kb_normativo.py` | Modify | tipos novos, listas da ficha, `read_fichas`, `apoio` no RULE_MAP | (general) | 1 |
| 3 | `.agents/skills/sdd-kb/scripts/validate_kb.py` | Modify | `check_ficha`, `check_fichas`, a chamada e a mensagem de `orientacao-oficial` | (general) | 2 |
| 4 | `.agents/skills/sdd-kb/assets/FICHA_TEMPLATE.md` | Create | o molde da ficha | (general) | 3 |
| 5 | `.agents/skills/sdd-kb/assets/CATALOGO_FONTES_TEMPLATE.md` | Modify | os grupos de fonte | (general) | 2 |
| 6 | `.agents/skills/sdd-kb/assets/RULE_TEMPLATE.md` | Modify | `apoio` e o que `confirmado` quer dizer | (general) | 2 |
| 7 | `.agents/skills/sdd-kb/assets/example-kb-normativo/fontes/fichas/ATO-FICTICIO-2026.md` | Create | a ficha do ato fictício | (general) | 3 |
| 8 | `.agents/skills/sdd-kb/assets/example-kb-normativo/fontes/CATALOGO.md` | Modify | a linha do ato fictício e os grupos | (general) | 7 |
| 9 | `.agents/skills/sdd-kb/assets/example-kb-normativo/rules/UB12-10-EXC1.md` | Modify | `apoio: [ATO-FICTICIO-2026]` | (general) | 8 |
| 10 | `.agents/skills/sdd-kb/assets/example-kb-normativo/RULE_MAP.md` | Modify | regerado pelo `kb_normativo.py rule-map`, nunca à mão | (general) | 9 |
| 11 | `.agents/skills/sdd-kb/assets/example-kb-normativo/index.md` | Modify | cita o ato e a ficha | (general) | 10 |
| 12 | `.agents/skills/sdd-kb/assets/example-kb-normativo/log.md` | Modify | entrada `ingerir` com a classificação | (general) | 11 |
| 13 | `tests/test_sdd_kb.py` | Modify | a linha verde do gate: 10 aceitas, 26 rejeitadas | (general) | 12 |
| 14 | `.agents/skills/sdd-kb/scripts/gate.sh` | Modify | 3 casos bons e 9 ruins | (general) | 13 |
| 15 | `.agents/skills/sdd-kb/references/normativo.md` | Modify | seção dos atos, tabela do teto, `apoio` | (general) | 3 |
| 16 | `.agents/skills/sdd-kb/references/sourcing.md` | Modify | os grupos de fonte e as três regras | (general) | 3 |
| 17 | `.agents/skills/sdd-kb/references/kb-protocol.md` | Modify | a ficha na lista de tipos | (general) | 3 |
| 18 | `.agents/skills/sdd-kb/references/manutencao.md` | Modify | a ficha no Ingerir e no Revisar | (general) | 3 |
| 19 | `.agents/skills/sdd-kb/references/como-falar.md` | Modify | glossário e a tradução de cada mensagem | (general) | 3 |
| 20 | `.agents/skills/sdd-kb/SKILL.md` | Modify | versão 2.4.0, passo 6, moldes, checklist, 26 casos | (general) | 14, 15 |
| 21 | `.agents/skills/sdd-kb/CHANGELOG.md` | Modify | entrada 2.4.0 com a compatibilidade | (general) | 20 |
| 22 | `tests/test_f32_kb_wiki.py` | Modify | a versão esperada em `evals/cases.json` | (general) | 21 |
| 23 | `.agents/skills/sdd-kb/evals/cases.json` | Modify | versão e o caso `ingerir-instrucao-no-ato` | (general) | 22 |
| 24 | `scripts/starter/raiz/tests/test_sdd_kb_normativo.py` | Modify | a mesma classe da linha 1; a única diferença é o validador chamado sem `-B`, como no resto dessa cópia | (general) | 1, 23 |
| 25 | `MANIFEST.txt` | Modify | o molde e a ficha do exemplo | (general) | 4, 7 |

**Total Files:** 25

### Verificação por tarefa

Comandos a partir de `tests/`: `python3 -B -m unittest test_sdd_kb_normativo.AtosInterpretativos.<teste>` (sem `-k` amplo).

| Tarefa | Está pronta quando |
|---|---|
| 1 | os 37 testes `test_f93_` são encontrados; no código atual, 36 falham e só `test_f93_at010_catalogo_segue_com_8_colunas` passa (é não regressão). O vermelho aqui é o esperado: marque a tarefa e escreva a contagem no commit. Dos testes antigos, só `test_example_passes_with_pending_warning` fica vermelho, até a tarefa 8 |
| 2 | `test_f93_at007_apoio_aparece_na_celula_fonte_do_mapa` passa; `kb_normativo.py rule-map --check` continua `PASS` nas 11 bases de `sdd/kb/` |
| 3 | verdes: todos os `at001` a `at009`, `at011_instrucao…`, `at013_quem…` e `at013_classificada_hoje…`; as 11 bases com a saída idêntica à do commit 342b6d9a |
| 4 | `test_f93_at010_molde_da_ficha` |
| 5 a 6 | o trecho do anexo aplicado; `test_sdd_kb.TextoDaSkill` verde |
| 7 a 9 | o exemplo fica incoerente até a tarefa 10: confira só o arquivo da tarefa contra o anexo e marque |
| 10 | `test_f93_at010_exemplo…`, `test_example_passes_with_pending_warning` e `rule-map --check` no exemplo |
| 11 a 12 | `validate_kb.py` no exemplo sem `FAIL`; `test_f32_kb_wiki` verde |
| 13 | vermelho esperado em `test_sdd_kb` até a tarefa 14 (a linha verde nova): marque |
| 14 | `bash .agents/skills/sdd-kb/scripts/gate.sh` diz `10 aceitas, 26 rejeitadas`; `test_sdd_kb` verde |
| 15 a 19 | 18: `at011_texto…` depende da 23, confira só a parte do `manutencao.md`; `at013_ingerir…` verde; 19: `at012_cada_mensagem…` verde |
| 20 a 23 | 20: `at012_textos…`; 22: vermelho esperado até a 23; 23: `at012_versao…`, `at011_texto…` e `test_f32_kb_wiki` verdes |
| 24 | `test_gerar_starter` verde; `diff` com a linha 1 mostra só `-B`, o cabeçalho e os 2 testes que já faltavam lá |
| 25 | `montar-pacote.sh` e `publish-gate.sh` sem achado |

---

## Recuperação

N.A. — nenhum efeito persistente: só arquivos do repositório; `git revert` do commit da release desfaz.

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Revisão lê a árvore sem commit | LM-003 | ✔ tratado | DESIGN e código commitados antes de cada rodada da revisão |
| 11 dígitos seguidos barram a publicação | LM-012 | ✔ tratado | CPF, CNPJ e número de processo montados em pedaços nos testes e no `gate.sh` |
| `sdd/bin` em texto que vai ao starter | LM-035 | ✔ tratado | nenhum texto novo cita `sdd/bin/`; `test_gerar_starter` no gate |
| Arquivo novo fora do pacote | LM-037 | ✔ tratado | tarefa 25; o pacote sai do commit, então o gate roda depois dele |
| Modo novo sem linha em `modos.tsv` | LM-053 | N.A. | a fatia não cria modo; o Pesquisar é a s2 |
| Versão da skill em lugar esquecido | LM-061 | ✔ tratado | `git grep -nF '2.3.4' -- tests .agents/skills/sdd-kb`: tarefas 20 a 23; o `2.3.4` de `tests/test_f14_textos.py` é da `sdd-playbook` |
| Expressão regular testada por um exemplo só | LM-062 | ✔ tratado | 6 documentos em 5 vizinhanças reprovam, e 4 números que não são documento passam (AT-005) |
| Ledger de outra frente | LM-083 | ✔ tratado | `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL.md` |
| Troca do starter que deixa de casar | LM-088 | ✔ tratado | os 2 trechos de `scripts/starter/trocas/sdd-kb.md` não mudam |

---

## Contrato de aceite

N.A. — uma camada só (scripts e textos de uma skill).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 25 | Python stdlib, bash e Markdown; nenhum agente especialista do projeto cobre a skill |

---

## Code Patterns

O texto inteiro está no anexo. Aqui, só o que não pode mudar de forma na Build.

### Pattern 1: a ausência é conferida pelo catálogo

```python
for sid, rec in catalogo.items():
    if rec["degrau"] in kn.COM_FICHA and sid not in lidas:
        ...
        if rec["degrau"] in kn.FICHA_OBRIGATORIA:
            ok = fail(msg)
        else:
            warn(msg)          # solucao-de-consulta: o tipo é mais antigo que a ficha
```

### Pattern 2: o teto

```python
if fm.get("status") == "confirmado" and not (f["vincula"] == "administracao" and f["situacao"] in ("vigente", "superada")):
    ok = fail(...)             # "mark it premissa"
if f["situacao"] == "superada" and not (fm.get("vigencia") or {}).get("ate"):
    ok = fail(...)             # "close it with vigencia.ate"
```

### Pattern 3: CPF e CNPJ, sem pegar número de processo

```python
CPF_CNPJ = re.compile(r"(?<!\d)(?:\d{3}\.\d{3}\.\d{3}-\d{2}"
                      r"|[0-9A-Z]{2}\.[0-9A-Z]{3}\.[0-9A-Z]{3}/[0-9A-Z]{4}-\d{2}"
                      r"|(?=[A-Za-z.]*\d)[0-9A-Za-z]{2}\.[0-9A-Za-z]{3}\.[0-9A-Za-z]{3}/[0-9A-Za-z]{4}-\d{2})(?!\d)")
```

Colado em letra, hífen, ponto ou sublinhado também reprova; só um dígito vizinho afasta, porque é assim que o número
antigo de processo do CARF aparece. Com letra minúscula, pede um dígito antes da barra, para não pegar endereço de site.

A mensagem diz o arquivo e o conserto, nunca o número. Esta conferência vem **antes** de todas as outras da ficha e, quando
acusa, é a única mensagem daquela ficha (se o número está no nome do arquivo, o nome sai coberto): as demais citam o conteúdo do arquivo, inclusive a de cabeçalho que não abre.

---

## Data Flow

```text
1. A pessoa cataloga o ato e preenche a ficha (vincula, situacao, efeito, quem classificou e quando)
   │
2. validate_kb.py lê catálogo, regras e fichas; ficha ilegível vira FAIL dela, as outras seguem
   │
3. Teto, regra aberta sobre ato superado, conflito e apoio: FAIL com arquivo, campo e conserto; prazos: WARN
   │
4. kb_normativo.py rule-map escreve o apoio na célula Fonte; quem consome lê o status já limitado
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| `sdd/bin/kb-dominios.py`, `scripts/motor_revisao.py`, `sdd-nbc-review`, `sdd-rtc-review` | leem o RULE_MAP e chamam o `kb_normativo.py`; nenhum muda nesta fatia | N.A. |

---

## Segurança

| Item | Decisão do DEFINE | Como o DESIGN atende |
|---|---|---|
| S18, instrução escondida em conteúdo externo | aplicado (AT-011) | o validador só lê campos de lista fechada; o texto da ficha não entra em decisão nem em mensagem. `manutencao.md` diz que o texto do ato é dado; caso negativo em `evals/cases.json` |
| dado de terceiros | coberto pelo AT-005 | CPF e CNPJ formatados reprovam sem repetir o número; o nome fica com o procedimento |

---

## Desempenho

N.A. — sem banco de dados; a ficha é lida uma vez por validação.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unidade e contrato | AT-001 a AT-013 | `tests/test_sdd_kb_normativo.py` | unittest; cada caso copia o exemplo, muda uma coisa e confere o código **e** a mensagem | os 13 ATs |
| Gate da skill | 36 casos | `gate.sh` | bash | 10 aceitas, 26 rejeitadas |
| Não regressão | 11 bases de `sdd/kb/` contra o validador do commit 342b6d9a | Verify Gate do DEFINE | `cmp` | 11 de 11 |
| Starter | cópia gerada | `test_gerar_starter`, `test_f30_starter`, `test_f26_marca_starter` | unittest | verde |

Rastreabilidade: o número no nome do teste é o do AT.

**Sabotagens** (rodadas no protótipo em 2026-12-27, todas acusadas; o trecho aparece 1 vez no arquivo):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if rec["degrau"] in kn.FICHA_OBRIGATORIA:` | `if False:` | decisão sem ficha só avisa |
| `AT-002` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if fm.get("status") == "confirmado" and not (f["vincula"]` | `if False and not (f["vincula"]` | ato entre as partes sustenta `confirmado` |
| `AT-003` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if f["situacao"] == "superada" and not (fm.get("vigencia")` | `if False and not (fm.get("vigencia")` | regra aberta sobre ato superado passa |
| `AT-004` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if k not in FICHA_CAMPOS:` | `if False:` | `regra_afetada` digitado errado passa |
| `AT-005` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if CPF_CNPJ.search(f"{path.name}\n{texto}"):` | `if False:` | CPF na ficha passa |
| `AT-006` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `elif not (do_ato - {rid}) &` | `elif False and not (do_ato - {rid}) &` | regra suspensa sem conflito passa |
| `AT-007` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `elif a == fid:` | `elif False:` | apoio igual à fonte passa |
| `AT-008` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `if f.get("vinculada_a"):` | `if False:` | solução vinculada vira fonte |
| `AT-009` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `_dt.date.fromisoformat(f["reconferir_em"]) < hoje()` | `_dt.date.fromisoformat(f["reconferir_em"]) <= hoje()` | avisa no próprio dia |
| `AT-013` | `.agents/skills/sdd-kb/scripts/validate_kb.py` | `fm["classificada_em"]) > hoje():` | `fm["classificada_em"]) > _dt.date.max:` | data futura passa |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| ficha que não é UTF-8, sem cabeçalho ou ilegível | `FAIL` com o nome dela; as outras fichas são conferidas | Sim, depois de corrigir |
| campo de tipo errado | `FAIL` nomeando o campo; a ficha não entra nas checagens de regra | idem |
| `fontes/fichas/` ausente | nenhuma linha a mais, salvo tipo que pede ficha | N.A. |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `SDD_KB_HOJE` | AAAA-MM-DD | data do sistema | já existe; passa a valer para `reconferir_em` e `classificada_em` |

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | saída `FAIL`/`WARN` do validador; `log.md` da base, pelo procedimento |
| Metrics | N.A. — script local |
| Tracing | N.A. |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| — | revisão externa do DESIGN: ver `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL.md` | — | — | — |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-27 | design-agent | Initial version |
| 1.1 | 2026-12-27 | design-agent | Revisão externa D1: a trava de CPF e CNPJ vem primeiro e sozinha (R1); a regra que tem o ato como fonte também declara o conflito (R2) |
| 1.2 | 2026-12-27 | design-agent | Revisão externa D2: CPF e CNPJ colados em letra, hífen ou ponto também reprovam (R1) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL.md`
