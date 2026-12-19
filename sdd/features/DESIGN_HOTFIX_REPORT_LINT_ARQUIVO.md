# DESIGN: HOTFIX_REPORT_LINT_ARQUIVO

> O `report-lint.py` ganha uma função, `pastas_da_feature`, que devolve a pasta de trabalho e as duas pastas arquivadas
> da própria feature; os 4 pontos que hoje olham só `sdd/features/` ou `sdd/reviews/` passam a usá-la. É o patch da
> issue #50 (@pauloferreiracontabil), reimplementado, com testes a mais para a fatia, o DESIGN, os ATs do DEFINE e os 3
> casos reais do repositório.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_REPORT_LINT_ARQUIVO |
| **Date** | 2026-12-19 |
| **Author** | design-agent (frente F82, delegada) |
| **DEFINE** | [DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md](./DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd/bin/report-lint.py
 ├─ pastas_da_feature(root, pasta, F)  ── NOVA ──►  [root/pasta, root/sdd/archive/F, root/sdd/archive/<base>]
 │        ▲            ▲             ▲           ▲
 │        │            │             │           └─ prova_avaliacao      (existência: AVALIACAO_F_<data>*.md)
 │        │            │             └─ evidence_ok + check (veredito)   (AVALIACAO citada por caminho ou nome)
 │        │            └─ design_da_feature / caminho_do_design (NOVA) / camadas_do_design   (DESIGN)
 │        └─ define_gate_kind / ats_do_define                            (DEFINE)
 │
 └─ mensagens de violação: continuam dizendo sdd/reviews/ (onde gravar a avaliação nova)

 tests/test_report_lint_arquivo.py ── Sandbox (repo descartável) + 3 BUILD_REPORTs reais de sdd/archive/
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `pastas_da_feature` | lista fixa e ordenada das pastas onde a família da feature pode estar | Python stdlib |
| `caminho_do_design` | o caminho do DESIGN achado (o nome sozinho não basta: a pasta pode ser a arquivada) | Python stdlib |
| Teste da frente | AT-001 a AT-005 | `unittest` + `tests/apoio.py` (`Sandbox`) |

---

## Key Decisions

### Decision 1: Uma lista fixa de pastas por feature, não uma busca em `sdd/archive/`

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** A família arquivada fica em `sdd/archive/{F}/` (item 15 da `sdd-release`); a fatia pode ter sido
arquivada na pasta do nome base. Uma busca em todo `sdd/archive/` acharia arquivo de outra feature com nome parecido.

**Choice:** `pastas_da_feature(root, pasta, F)` devolve `[root/pasta, root/sdd/archive/F, root/sdd/archive/<base>]`
(sem repetição quando `F` não tem sufixo), com `<base>` pela mesma expressão que o lint já usa
(`_S\d+[A-Za-z]?$`). Os 4 pontos iteram essa lista, a pasta de trabalho primeiro. Para o DEFINE e o DESIGN a
**pasta manda antes do nome**: pasta por pasta e, em cada uma, o nome exato e depois o base (`defines_da_feature` e
`caminho_do_design(root, F)` → `(nome, caminho)`). Revisão externa, R1: o patch da issue procurava o nome exato em todas
as pastas antes do base, e um `DEFINE_{base}_S2.md` arquivado passava na frente do `DEFINE_{base}.md` de `sdd/features/`.
No DEFINE, o glob aberto `DEFINE_{base}*.md` (o que já existia para achar variações do nome) só entra quando nem o nome
exato nem o base existem em pasta nenhuma, de novo a de trabalho primeiro. Revisão externa, rodada 2 (R1@claude): sem
isso, o DEFINE de outra fatia em `sdd/features/` (`DEFINE_{base}_S3.md`) passava na frente do exato arquivado. Efeito
colateral aceito: sem nome exato, o `DEFINE_{base}.md` agora ganha das variações do glob (antes, a ordem do glob decidia).

**Rationale:** É o patch da issue, já medido (aplica limpo, 91 testes verdes, as 3 features saem VERDE). A pasta de
trabalho primeiro mantém o comportamento de hoje quando o arquivo está nos dois lugares.

**Alternatives Rejected:** 1. `glob` em `sdd/archive/*/` — aceitaria a pasta de outra feature (AT-003). · 2. Ler o
caminho do DEFINE que a `trilha.sh` achou — o lint não chama a trilha e ganharia uma dependência.

**Consequences:** Uma fatia arquivada numa pasta com outro nome (nem `F` nem `<base>`) continua não achada: é o que o
item 15 da `sdd-release` não produz.

### Decision 2: A prova de existência continua pelo nome

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** Com o arquivo no caminho, a avaliação arquivada da release anterior passa a provar a release nova da mesma
feature.

**Choice:** Não mudar a regra; registrar como limitação conhecida (DEFINE, `## Regras`). Hoje já acontece o mesmo com
as avaliações que ficam em `sdd/reviews/`.

**Rationale:** Exigir avaliação nova a cada release está fora do escopo (DEFINE). Mudar a regra aqui misturaria o
conserto de um bloqueio com um endurecimento.

**Alternatives Rejected:** 1. Exigir data da avaliação depois do último commit de código — muda a regra do método
(D3), pede decisão do Roberto.

**Consequences:** Nenhum relatório que passa hoje reprova; os 3 que reprovam passam.

### Decision 3: As mensagens continuam dizendo `sdd/reviews/`

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** A mensagem de `[avaliação ausente]` diz onde gravar a avaliação.

**Choice:** Texto igual; a avaliação nova vai para `sdd/reviews/`, nunca para o arquivo.

**Rationale:** Quem lê a mensagem precisa saber onde gravar, não onde o lint também procura.

**Alternatives Rejected:** 1. Listar as 3 pastas na mensagem — convidaria a gravar no arquivo.

**Consequences:** Nenhum teste existente que confere o texto muda.

### Decision 4: Nenhum dos outros 13 scripts muda

| **Status** | Accepted | · | **Date** | 2026-12-19 |

**Context:** O prompt da frente pediu a conferência de cada um (ver `## Raio`).

**Choice:** Nenhum bloqueia a 2ª release de feature arquivada; ficam como estão, com o motivo registrado.

**Rationale:** Os que leem documentos da feature fazem isso para contexto, custo ou aviso, sem exit que pare a release;
os que recebem o caminho do DEFINE ou do ledger como argumento já funcionam no arquivo.

**Alternatives Rejected:** 1. Ensinar o arquivo a todos — mudaria 13 scripts sem defeito medido.

**Consequences:** Ver as observações do `## Raio` (contexto da revisão externa e custo sem o ledger antigo).

---

## Raio

Os 13 scripts de `sdd/bin` que citam `sdd/features` ou `sdd/reviews` e não mencionam `sdd/archive`, conferidos no
código em 19/12/2026 (linha citada no main 661b10b9). "2ª release" = conserto ou fatia de feature já arquivada.

| Script | Veredito | Motivo |
|--------|----------|--------|
| `adversarial-review.sh` | não quebra | `--feature` lê BRAINSTORM/DEFINE/DESIGN/BUILD_REPORT só para dar contexto ao revisor (l. 622); sem eles, um aviso `⚠️ nenhum documento encontrado` e a revisão roda. A lista `PASTAS_SDD` (l. 83) tira documentos do diff revisado; `sdd/archive` fora dela só acrescenta documentos ao diff quando o arquivamento está no intervalo revisado — o teto de tamanho já manda usar `--paths` |
| `avaliador-guard.sh` | não quebra | só conta como documento o arquivo NÃO rastreado nas 4 pastas (l. 85); o arquivamento é `git mv`, sempre rastreado |
| `cartao.sh` | não quebra | cartão de retomada da frente em andamento (só leitura, sem exit de bloqueio); a release não o chama |
| `contexto-lint.sh` | não quebra | a lista de pastas só separa código de documento num aviso de `superficies:` (l. 226); `.md` já sai pelo filtro de extensão |
| `custo-feature.sh` | não quebra | lê `LEDGER_REVISAO_{F}.md` de `sdd/reviews` (l. 280, 898); sem ele, a conta da revisão sai sem as revisões citadas pelo ledger (l. 573: arquivo ausente não é erro). A 2ª release grava ledger novo em `sdd/reviews/` |
| `docs-extract-decisions.sh` | não quebra | índice de ADRs dos DESIGNs de `sdd/features/` (l. 50), regenerável; não roda na release |
| `eval-revisores.sh` | não quebra | métrica dos revisores sobre os ledgers de `sdd/reviews` (l. 312); fora da release |
| `investigacao-lint.sh` | não quebra | recebe o caminho do documento; `sdd/features` só no comentário de cabeçalho (l. 2) |
| `ledger-revisao-lint.sh` | não quebra | recebe o caminho do ledger como argumento; `sdd/reviews` só no comentário (l. 2) |
| `sdd-drive.sh` | não quebra | recebe o caminho do DEFINE; `SO_DOCUMENTOS` (l. 125) decide se um commit é "só documento": mudança em `sdd/archive/` conta como código e faz o gate rodar de novo, o lado conservador |
| `sdd-fluxo.sh` | não quebra | o DESIGN é procurado ao lado do DEFINE recebido (l. 711), o que vale no arquivo; `sdd/reviews/UX_REVIEW_` só na fase ux-review; o resto é fixture do autoteste |
| `docs-varredura.py` | não quebra | classifica documento pelo `export-ignore` do `.gitattributes` (l. 80), que já cobre `sdd/archive/` por `sdd/** export-ignore` |
| `kb-dominios.py` | não quebra | raiz = pasta acima de `sdd/features/` ou o diretório corrente (l. 14); a release e o Define rodam na raiz |

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_report_lint_arquivo.py` | Create | AT-001 a AT-005; nasce vermelho em AT-001, AT-002 e AT-004 | (general) | None |
| 2 | `MANIFEST.txt` | Modify | linha `tests/test_report_lint_arquivo.py` (em ordem, depois de `tests/test_report_lint.py`) | (general) | 1 |
| 3 | `sdd/bin/report-lint.py` | Modify | `ARCHIVE_DIR`, `pastas_da_feature`, `caminho_do_design` e os 4 pontos | (general) | 1 |

**Total Files:** 3

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Arquivo novo sem linha no MANIFEST derruba o publish-gate | LM-037 | ✔ tratado | manifest #2 no mesmo commit do teste; build commitado antes do gate |
| `discover` sem módulo sai 0 | LM-058 | ✔ tratado | `test -f tests/test_report_lint_arquivo.py` no começo do gate |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | teste rodado contra o lint de 661b10b9 antes da correção; sabotagens abaixo |
| Script que só roda em repositório git / suíte na cópia `git archive` não vê o que fica fora do pacote | LM-006, LM-050 | ✔ tratado | o Sandbox monta repositório git; os 3 casos reais dependem de `sdd/archive/` (fora do pacote): o teste pula só quando `sdd/archive/` não existe (cópia do pacote) e falha quando a pasta existe e o relatório falta; o gate roda a suíte no checkout |
| Conferir existência de arquivo criado pelo próprio teste | LM-073 | ✔ tratado | as asserções conferem exit e a classe da violação (`[avaliação ausente]`, `não cita`, `não vale`), nunca só que o arquivo existe |
| Subir versão de skill quebra testes que fixam o número | LM-061 | N.A. | nenhuma skill muda; a versão do pacote vem da tag |
| `export-ignore` só com `/**` | LM-045 | N.A. | nenhuma regra do `.gitattributes` muda |

---

## Contrato de aceite

N.A. (1 camada: um script e o teste dele).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1–3 | conserto pequeno, com o patch da issue como referência |

---

## Code Patterns

### Pattern 1: as pastas da feature (do patch da issue #50)

```python
ARCHIVE_DIR = "sdd/archive"  # feature publicada: a sdd-release move a família para sdd/archive/{F}/ (item 15)


def pastas_da_feature(root, pasta, feature):
    """A pasta de trabalho (sdd/features ou sdd/reviews) e, depois do arquivamento, sdd/archive/{F}/ (também a do
    nome sem o sufixo de slice): sem isso, uma release depois do arquivamento não acha o DEFINE nem as avaliações."""
    base = re.sub(r"_S\d+[A-Za-z]?$", "", feature)
    return [os.path.join(root, pasta)] + [os.path.join(root, ARCHIVE_DIR, n) for n in dict.fromkeys((feature, base))]


def caminho_do_design(root, feature):
    """(nome, caminho) do DESIGN, ou (None, None): pasta por pasta, o nome exato antes do base (Decision 1)."""
    base = re.sub(r"_S\d+[A-Za-z]?$", "", feature)
    for d in pastas_da_feature(root, FEATURES_DIR, feature):
        for n in dict.fromkeys((feature, base)):
            c = os.path.join(d, f"DESIGN_{n}.md")
            if os.path.isfile(c):
                return n, c
    return None, None
```

Os 4 pontos seguem o diff da issue #50, com a ordem de procura da Decision 1: `defines_da_feature` no DEFINE (pasta por
pasta, nome exato e base; o glob aberto por último); `caminho_do_design` em `design_da_feature` e `camadas_do_design`; `[os.path.join(root, p)] + [os.path.join(d, base) for d in
pastas_da_feature(root, REVIEWS_DIR, feature)]` em `evidence_ok` e no veredito de `check`; e, em `prova_avaliacao`, a
lista `(nome, caminho)` de todas as pastas antes do filtro.

### Pattern 2: caso real, que pula só fora do checkout

```python
ARQUIVO = RAIZ / "sdd" / "archive"
@unittest.skipUnless(ARQUIVO.is_dir(), "sem sdd/archive/ (cópia do pacote): os casos reais só existem no checkout")
```

candidato a pattern: nenhum (`Sandbox` já é o padrão dos testes de lint).

---

## Data Flow

N.A. — o lint lê arquivos do repositório e imprime; nada é gravado.

---

## Integration Points

| Sistema | Como | Nota |
|---------|------|------|
| `sdd-release` (FASE 0, item 5) | chama o report-lint; `≠ 0` bloqueia sem dispensa | o conserto destrava a release de feature arquivada |
| sdd-starter | gerado do pacote depois da release | fora desta frente (Roberto) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|-----------|------|
| unidade (repo descartável) | AT-001: avaliação arquivada prova existência; citada na tabela e no veredito; fatia `EXEMPLO_S2` com a família em `sdd/archive/EXEMPLO/` | `tests/test_report_lint_arquivo.py` | vermelho em 661b10b9, verde depois |
| unidade | AT-002: `kind` do DEFINE arquivado (recibo `manual-ux`); ATs do DEFINE arquivado (coluna `Antes` conferida: `não cita`); camadas do DESIGN arquivado (`N.A.` não vale com 2 camadas) | idem | idem |
| unidade | AT-003: avaliação e DEFINE só em `sdd/archive/OUTRA/` não contam; a mensagem diz `sdd/reviews/` | idem | verde antes e depois; o mutante "qualquer pasta" o derruba |
| real | AT-004: os 3 BUILD_REPORTs arquivados | idem, `report-lint.py` na raiz do clone | exit 0 (hoje 1) |
| regressão | AT-005: sem avaliação em pasta nenhuma reprova; `test_*report_lint*.py`, `test_f30_*` e a suíte inteira | `unittest discover` | 100% verde |
| raio | AT-006 | laço `grep` do Verify Gate sobre `## Raio` | 13 linhas |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|----|---------|--------|-----|---------------------------|
| AT-001 | `sdd/bin/report-lint.py` | `return [os.path.join(root, pasta)] + [os.path.join(root, ARCHIVE_DIR, n) for n in dict.fromkeys((feature, base))]` | `return [os.path.join(root, pasta)]` | AT-001, AT-002 e AT-004 vermelhos (o arquivo deixa de ser lido) |
| AT-003 | `sdd/bin/report-lint.py` | `for n in dict.fromkeys((feature, base))]` | `for n in (sorted(os.listdir(os.path.join(root, ARCHIVE_DIR))) if os.path.isdir(os.path.join(root, ARCHIVE_DIR)) else [])]` | AT-003 vermelho (a pasta de outra feature passa a contar) |
| AT-002 | `sdd/bin/report-lint.py` | `c = os.path.join(d, f"DESIGN_{n}.md")` | `c = os.path.join(root, FEATURES_DIR, f"DESIGN_{n}.md")` | o caso das camadas do DESIGN arquivado vermelho (`N.A.` volta a ser aceito) |
| R1 (DEFINE) | `sdd/bin/report-lint.py` | `c = os.path.join(d, f"DEFINE_{n}.md")` | `c = os.path.join(d, f"DEFINE_{feature}.md")` (sem o nível do nome base) | `test_define_da_pasta_de_trabalho_vem_antes_do_arquivado` vermelho |
| R1@claude (fatia irmã) | `sdd/bin/report-lint.py` | `c = os.path.join(d, f"DEFINE_{n}.md")` | o glob aberto da pasta antes do nome exato | `test_define_exato_arquivado_vem_antes_da_fatia_irma` vermelho |
| R1 (DESIGN) | `sdd/bin/report-lint.py` | `if os.path.isfile(c):` (o do DESIGN) | só aceita o base se não houver nome exato em pasta nenhuma | `test_design_da_pasta_de_trabalho_vem_antes_do_arquivado` vermelho |

Rodadas em 2026-12-19 sobre a versão com a precedência de três níveis: as 6 acusadas (cada uma só pelos testes que deve
derrubar; a AT-001 derruba todos os que leem o arquivo).

---

## Error Handling

Pasta arquivada ausente: `os.listdir` e `glob` sem resultado, como hoje com `sdd/reviews/` ausente (`OSError` ⇒ pula a pasta).

---

## Configuration

Nenhum slot novo.

---

## Segurança

1. **Onde mora cada segredo:** N.A. — o lint não lê nem guarda segredo.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem tabela.
3. **Credencial de cada agente ou integração:** N.A. — sem integração; só leitura de arquivos do repositório.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum (linha Segurança N.A.).

---

## Desempenho

N.A. — sem tabela, migration, consulta nem função de banco (linha Desempenho do DEFINE).

---

## Advisor Ledger

| Nota | Origem | Veredito | Evidência |
|------|--------|----------|-----------|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-19 | design-agent | Decisions 1–4, Raio dos 13 scripts, manifest de 3 arquivos |
| 1.1 | 2026-12-19 | design-agent | Decision 1: a pasta manda antes do nome no DEFINE e no DESIGN (revisão externa, R1); sabotagens refeitas |
| 1.2 | 2026-12-19 | design-agent | Decision 1: o glob aberto do DEFINE só sem nome exato nem base em pasta nenhuma (revisão externa, rodada 2, R1@claude) |
| 1.3 | 2026-12-19 | design-agent | Pattern 1 com a forma de `caminho_do_design` que o código usa (raio de impacto da release) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md`
