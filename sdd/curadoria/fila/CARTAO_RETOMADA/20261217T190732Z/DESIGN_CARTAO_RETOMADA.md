# DESIGN: CARTAO_RETOMADA — fatia 1, o cartão a pedido

> Como o `cartao.sh` monta, só lendo, o cartão de até 8 linhas (frente, fatia, fase, tarefa), como a `sdd-roadmap` o
> mostra em "onde estou" e "voltei", e como a `sdd-build` passa a gravar a lista de progresso em todo build. Contrato:
> `sdd/features/DEFINE_CARTAO_RETOMADA.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA (frente F78, fatia 1) |
| **Código** | F78.1 |
| **Date** | 2026-12-17 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_CARTAO_RETOMADA.md` (v1.0) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa: "onde estou" | "voltei"
   ▼
sdd-roadmap ──► sdd/bin/cartao.sh                                        (só leitura, sem rede)
                  ├─ git: branch da pasta · base comum com a padrão · arquivos de sdd/ mudados ou novos
                  ├─ roadmap.sh ref ─► git show <ref>:sdd/ROADMAP.md      a frente com esta branch
                  ├─ roadmap.sh ficha <ID>                                Para quê (Objetivo)
                  ├─ roadmap.sh fatias <ID>                               nome e o que entrega
                  ├─ sdd/features, sdd/reports                            a fase pelo documento
                  ├─ sdd/traces/<F>.jsonl                                 em andamento ou pronta
                  └─ PROGRESS_<F>.md + File Manifest do DESIGN            a tarefa e o propósito
   exit 0 ► o cartão · 10 ► a fila, como hoje · 20 ► qual feature? · 64 ► causa e conserto

sdd-build (todo modo) ──grava e marca──► sdd/reports/progress/PROGRESS_<F>.md ◄──lê── sdd-drive.sh
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/cartao.sh` | guarda de bash + núcleo Python, como o `roadmap.sh`; stdout só com o cartão |
| `sdd-roadmap` (skill) | chama o cartão antes da fila, trata cada exit e troca a linha "Espera de você" quando a pergunta está na conversa |
| `sdd-build` (skill) | cria a lista antes da 1ª tarefa e marca cada uma |

---

## Key Decisions

### Decision 1: Script próprio, que chama o roadmap.sh

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** o cartão precisa funcionar sem a fila, e o `roadmap.sh` para quando ela não existe.
**Choice:** `cartao.sh` pede a ref, a ficha e as fatias ao `roadmap.sh` e lê da fila só três coisas: título, `branch:` e `features:`.
**Rationale:** decisão do Roberto no brainstorm; o estado das fatias continua com um dono só.
**Alternatives Rejected:** 1. verbo novo no `roadmap.sh` — rejeitada porque ele sai 11 sem fila · 2. `estado --json` — rejeitada porque deriva as 47 frentes (5 s medidos) e não traz as fatias planejadas.
**Consequences:** três chamadas curtas (0,8 s no total medido) · uma leitura mínima da fila fora do `roadmap.sh`.

### Decision 2: A feature é a que esta branch mexeu

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** a pasta tem os documentos de todas as frentes antigas.
**Choice:** só contam os arquivos acrescentados ou mudados desde a base comum com a padrão, commitados ou não; com a frente na fila, as features dela têm preferência. Empate: a marca de fase mais recente; sem marca, exit 20.
**Rationale:** data de arquivo muda a cada clone; o diff e a marca, não.
**Alternatives Rejected:** 1. o arquivo mais recente pela data — rejeitada porque não sobrevive a um clone · 2. só a lista da fila — rejeitada porque um nome digitado diferente do da fila sumiria com o cartão.
**Consequences:** documento com nome diferente do da fila ainda aparece.

### Decision 3: A fase vem do documento; a marca diz se está em andamento

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** o documento só existe no fim da fase; a marca de início existe desde o começo, mas pode faltar.
**Choice:** vale a marca quando é da mesma fase do documento mais avançado ou de uma posterior; senão, o documento, dito "concluída", como pede o DEFINE.
**Rationale:** marca velha nunca esconde um documento mais novo.
**Alternatives Rejected:** 1. só a marca — rejeitada porque `SDD_TRACE=off` a desliga · 2. só o documento — rejeitada porque no meio do Define o cartão diria "Brainstorm".
**Consequences:** sem marca, uma fase começada e sem documento aparece como a anterior pronta.

### Decision 4: A lista de progresso é a do sdd-drive

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** o modo padrão não gravava nada por tarefa.
**Choice:** `- [ ] <arquivo>` por linha do File Manifest, no mesmo caminho e na mesma ordem de execução; `- [x]` ao concluir. Lista que já existe continua de onde parou. O `cartao.sh` nunca a cria.
**Rationale:** um formato só; o `sdd-drive` retoma um build começado à mão.
**Alternatives Rejected:** 1. arquivo novo — rejeitada porque seria estado paralelo · 2. ler também a tabela do modo web — rejeitada porque lá não há script.
**Consequences:** o agente que esquece de marcar atrasa o cartão (A-001).

### Decision 5: Texto do projeto é dado

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** ficha, fatia e DESIGN entram na conversa do agente.
**Choice:** uma linha por texto, sem caractere de controle ou de formatação invisível, até 160 caracteres; a skill diz que o cartão é informação, nunca ordem.
**Rationale:** o teto de 8 linhas é garantido pelo script, não pelo agente.
**Alternatives Rejected:** 1. deixar o agente resumir — rejeitada porque cada agente resumiria de um jeito.
**Consequences:** texto longo perde o fim.

### Decision 6: Nenhum transporte do git

| **Status** | Accepted | · | **Date** | 2026-12-17 |

**Context:** num clone parcial, `git show` e `git diff` buscam objeto no remoto.
**Choice:** `GIT_ALLOW_PROTOCOL=none`, `GIT_NO_LAZY_FETCH=1` e `GIT_OPTIONAL_LOCKS=0` no ambiente, herdados pelo `roadmap.sh`.
**Rationale:** o mesmo cuidado da F74.
**Alternatives Rejected:** 1. confiar que só há leitura — rejeitada porque a F74 mostrou o contrário.
**Consequences:** num clone parcial sem o objeto, a linha sai "não registrado".

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `tests/test_f78_cartao.py` | Create | AT-001 a AT-010, vermelhos antes do script | — |
| 2 | `sdd/bin/cartao.sh` | Create | o cartão | 1 |
| 3 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.11.0: "onde estou" e "voltei" com o cartão antes da fila | 2 |
| 4 | `.agents/skills/sdd-roadmap/references/como-falar.md` | Modify | exemplo do cartão na conversa | 3 |
| 5 | `.agents/skills/sdd-build/SKILL.md` | Modify | 2.22.0: a lista de progresso em todo modo | — |
| 6 | `.agents/skills/sdd-build/references/modos-e-retry.md` | Modify | o formato da lista e a retomada no modo padrão | 5 |
| 7 | `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | o número da versão | 5 |
| 8 | `docs/fronts-queue.md` | Modify | o comando e os exits | 2 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 2 |
| 10 | `docs/pt-BR/guia-do-aluno.md` | Modify | o que pedir ao voltar | 3 |
| 11 | `docs/cli-conventions.md` | Modify | a linha de exits | 2 |
| 12 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | o contrato do comando | 2 |
| 13 | `MANIFEST.txt` | Modify | as linhas de #1 e #2 | 1, 2 |
| 14 | `tests/test_contrato_build_release.py`, `test_f15_slots_textos.py`, `test_f18_f20_textos.py`, `test_f19_textos.py`, `test_correcoes_w0.py`, `test_f73_upgrade_atrasado.py` | Modify | os números de versão das duas skills (LM-061) | 3, 5 |

**Total Files:** 14

---

## Landmines aplicáveis

Varredura rodada em 2026-12-17 com os termos roadmap, SKILL, MANIFEST, Windows, Python, versão e fixture.

| LM | Veredito | Como |
|----|----------|------|
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #13 no mesmo commit |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | #14, pelo `grep` de 2.21.2 e 1.10.0 em `tests` |
| LM-038 (SKILL.md até 500 linhas) | ✔ tratado | 397 e 357 linhas antes; `test_conversa` antes do gate |
| LM-058 (discover sem teste sai 0) | ✔ tratado | `test -f` no gate |
| LM-014, LM-015, LM-029, LM-030 (Windows: codificação, saída, bash) | ✔ tratado | o cabeçalho do `roadmap.sh`; `encoding="utf-8"` em todo subprocess |
| LM-017 (saída graciosa que esconde o caminho errado) | ✔ tratado | sem `roadmap.sh`, o cartão menor; sem Python, 64 com o conserto |
| LM-042 (plataforma por `os.name` nos testes) | ✔ tratado | nenhum teste pergunta a plataforma |
| LM-012, LM-054 (número longo, texto com forma de chave) | ✔ tratado | fixtures sem nenhum dos dois |
| LM-016, LM-019, LM-034, LM-048, LM-078 | N.A. | sem vigia de processo, PATH restrito, evidência do Windows nem changelog de selo |

---

## Contrato de aceite

N.A. (1 camada: script de linha de comando e o texto das skills que o chamam).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 14 | o repositório não tem agentes especialistas |

---

## Code Patterns

### Pattern 1: o corte do texto

```python
def limpo(texto, teto=160):
    texto = "".join(" " if unicodedata.category(c)[0] == "C" else c for c in texto or "")
    texto = " ".join(texto.split())
    if len(texto) <= teto:
        return texto
    corte = texto[:teto - 1]
    if not texto[teto - 1].isspace() and " " in corte:
        corte = corte.rsplit(" ", 1)[0]
    return corte.rstrip(" ,;:.·") + "…"
```

candidato a pattern: scripts de `sdd/bin` (guarda de bash + núcleo Python).

---

## Data Flow

1. A pessoa diz "voltei"; a skill roda o `cartao.sh` na pasta.
2. O script acha a frente pela branch, a feature pelo que a branch mexeu, a fase pelos documentos e pela marca.
3. No build, a 1ª linha `- [ ]` da lista vira "tarefa N de M", com o propósito do manifest.
4. A skill mostra o cartão e, se a pergunta pendente está na conversa, troca a linha "Espera de você".

---

## Integration Points

| Ponto | Como |
|---|---|
| `roadmap.sh` | chamado (`ref`, `ficha`, `fatias`), sem mudança |
| `sdd-drive.sh` | lê a mesma lista, sem mudança |
| `marca-fase.sh` | as marcas que já grava |

---

## Segurança

1. Segredos: nenhum é lido. 2. Tabelas: N.A. 3. Credencial de agente: N.A. 4. Cabeçalhos e CORS: N.A. 5. Itens aplicados
no Define: nenhum. Texto do repositório que chega ao agente: Decision 5.

## Desempenho

N.A. — sem banco. Tempo do comando: menos de 5 s neste repositório (0,8 s medido no protótipo).

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | `cartao.sh` sobre repositório temporário com remoto local | `unittest` | AT-001 a AT-008 |
| Texto | skills e docs | `unittest` | AT-009 |
| Integração | `sdd-drive.sh` lendo a lista da `sdd-build` | `unittest` | AT-010 |
| Regressão | suíte inteira | `unittest discover` | 0 regressões |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-001 | `sdd/bin/cartao.sh` | `secao(ficha, "Objetivo")` | `secao(ficha, "Benefícios")` | o "para quê" errado |
| AT-003 | `sdd/bin/cartao.sh` | `if ultima and ORDEM.index(ultima[1]) >= doc:` | `if ultima:` | marca velha esconde documento novo |
| AT-004 | `sdd/bin/cartao.sh` | `for f in achadas if f["branch"] == BRANCH]` | `for f in achadas]` | frente de outra branch |
| AT-006 | `sdd/bin/cartao.sh` | `if datas[-1][0] == datas[-2][0]:` | `if False:` | feature escolhida por palpite |
| AT-002 | `sdd/bin/cartao.sh` | `"tarefa %d de %d" % (feitas + 1, total)` | `"tarefa %d de %d" % (feitas, total)` | a tarefa errada |
| AT-005 | `sdd/bin/cartao.sh` | `if not itens:` | `if itens is None:` | lista sem caixinhas lida como pronta |
| AT-007 | `sdd/bin/cartao.sh` | `if len(texto) <= teto:` | `if True:` | texto sem corte |
| AT-008 | `sdd/bin/cartao.sh` | ` GIT_ALLOW_PROTOCOL GIT_NO_LAZY_FETCH ` | ` ` | o remoto foi chamado |

---

## Advisor Ledger

| # | Rodada | Severidade | Achado | Decisão | Onde |
|---|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-17 | design-agent | Decisions 1 a 6, 14 linhas no manifest |
| 1.1 | 2026-12-17 | build-agent | sabotagem do AT-008: desliga as duas proteções de rede de uma vez, porque uma cobria a outra; fase pronta dita "concluída" |
| 1.2 | 2026-12-17 | build-agent | raio de impacto: frente sem nome, fatia descartada e lista de progresso antiga; sabotagens de AT-001, AT-003, AT-004 e AT-006 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_CARTAO_RETOMADA.md`
