# DESIGN: F41 — Custo da frente (s4: fase com nome reservado e marcas no commit do custo)

> Desenho da s4 sobre o `DEFINE_F41_CUSTO_DA_FRENTE.md` (AT-024 a AT-028). Os DESIGNs da s1 a s3 estão em
> `sdd/archive/F41_CUSTO_DA_FRENTE/`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s4) |
| **Date** | 2026-12-06 |
| **Author** | design-agent |
| **DEFINE** | `sdd/features/DEFINE_F41_CUSTO_DA_FRENTE.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
marca-fase.sh inicio|fim <fase> <F>
   └─ fase ∈ {total, arredondamento} ⇒ exit 64, nada gravado          (AT-024, Decision 1)
sdd/traces/<F>.jsonl (pode ter sido escrito à mão)
   └─ custo-feature.sh <F> · ler_trace()
        └─ marca com nome reservado ⇒ ignorada + FORA("trace:<n>")   (AT-025, Decision 2)
sdd/reports/CUSTO_<F>.md
   └─ custo-feature.sh --frente <ID> · ler_fases()
        └─ linha de topo `total`/`arredondamento` ⇒ None ⇒ feature inteira em `fora das fases`
           (caminho que já existe e já fecha a soma; o --quadro já marca parcial)   (AT-026, Decision 2)
.agents/skills/sdd-release/SKILL.md · Encerramento
   └─ a frase do custo da feature diz: `sdd/traces/{F}.jsonl` vai no commit do `CUSTO_{F}.md`   (AT-027, Decision 3)
```

## Components

| Componente | Muda | Por quê |
|---|---|---|
| `sdd/bin/marca-fase.sh` | recusa 2 nomes | AT-024 |
| `sdd/bin/custo-feature.sh` | `FASES_RESERVADAS`; `ler_trace()` e `ler_fases()` | AT-025, AT-026 |
| `.agents/skills/sdd-release/SKILL.md` | 1 frase sobe do bloco da frente para o Encerramento; versão 2.28.1 | AT-027 |
| `sdd/templates/fragments/MARCA_FASE.md` | diz os 2 nomes reservados | o dono do porquê da marca |

## Key Decisions

### Decision 1: Reservar os nomes na entrada, não renomear os rótulos

**Context:** dois rótulos fixos do relatório (`total` no estado do leitor, `arredondamento` na linha de resíduo da frente)
são também nomes válidos de fase.

**Choice:** `marca-fase.sh` recusa `total` e `arredondamento` com exit 64 e a frase "nome reservado"; o `--help` lista
os dois.

**Rationale:** o rótulo `arredondamento` já está nos `CUSTO_FRENTE_` gravados e no JSON do quadro (contrato da
plataforma); renomear mudaria a saída (MUST NOT do DEFINE). Recusar na entrada não muda nada que já foi gravado.

**Alternatives Rejected:** renomear os rótulos (quebra o contrato); prefixar a fase do usuário no relatório (muda todos
os relatórios).

**Consequences:** quem usava esses nomes à mão (ninguém no repositório, conferido com `grep`) recebe a recusa e escolhe
outro nome.

### Decision 2: O contador ignora a marca reservada e o leitor trata a linha reservada como fora do molde

**Context:** um trace escrito sem o `marca-fase.sh`, ou um relatório antigo editado, ainda pode trazer o nome.

**Choice:** uma constante só, `FASES_RESERVADAS = ("total", "arredondamento")`, no `custo-feature.sh`.
- `ler_trace()`: marca no padrão mas com nome reservado ⇒ não entra em `marcas`; `FORA.append(("trace:<n>", "marca de
  fase com nome reservado: <nome> (ignorada)"))`. O que cairia na janela dela conta onde contaria sem ela.
- `ler_fases()`: linha de topo cujo rótulo está em `FASES_RESERVADAS` ⇒ `return None` (a feature inteira vai para
  `fora das fases`, com a linha em "Fora da conta" que o `por_fase()` já escreve). O estado "depois do `**total**`" passa
  a ser um objeto sentinela (`DEPOIS_DO_TOTAL = object()`), não a string `"total"`, para que nenhum nome volte a se
  confundir com ele.

**Rationale:** o caminho `fora das fases` já existe desde a s3, leva o `**total**` da feature inteiro (sub-linha
`↳ modelo — · sem modelo`, com o `n/d` dela), fecha a soma do `## Por fase` e o `--quadro` já o marca `parcial`. A G09
(aplicada) pede só que um teste prove isso no caso novo.

**Alternatives Rejected:** recusar o trace inteiro (apagaria a divisão das outras fases); aceitar a fase com outro
rótulo no relatório (muda a saída).

**Consequences:** um teste confere que a lista do `marca-fase.sh` e a `FASES_RESERVADAS` são iguais (LM-062: uma lista
só, sem caso solto).

### Decision 3: A ordem de commitar as marcas fica na frase do custo da feature

**Context:** a ordem está só dentro do bloco **Custo da frente (F41)**, que só vale com a fila.

**Choice:** a frase do Encerramento que já manda rodar `custo-feature.sh {F}` ganha: "o `CUSTO_{F}.md` vai no commit de
papel junto com `sdd/traces/{F}.jsonl`, por nome: é nas marcas que um relatório se refaz por fase, e fora do git elas
somem com a pasta da frente; nunca entram no pacote". O bloco da frente passa a dizer só que o `CUSTO_FRENTE_<ID>.md`
vai nesse mesmo commit. Versão da `sdd-release` 2.28.0 → 2.28.1 (e a linha do `MODO_INICIANTE.md`).

**Rationale:** o texto que todo projeto lê é o que diz a ordem; o fragmento continua o dono do porquê.

**Alternatives Rejected:** repetir a frase nos dois lugares (dois textos para manter iguais).

**Consequences:** os testes de texto que fixam o bloco da frente (s3) são conferidos no Build.

### Decision 4: O fragmento diz os nomes reservados

**Choice:** `MARCA_FASE.md`, depois da lista de fases: "`total` e `arredondamento` são reservados (são linhas do
relatório): o `marca-fase.sh` os recusa."

**Rationale:** o fragmento é o dono do porquê da marca.

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f41_s4_fase_reservada.py` | Create | AT-024 a AT-027, escritos antes do código | (general) | None |
| 2 | `sdd/bin/marca-fase.sh` | Modify | Decision 1 | (general) | 1 |
| 3 | `sdd/bin/custo-feature.sh` | Modify | Decision 2 | (general) | 1 |
| 4 | `.agents/skills/sdd-release/SKILL.md` | Modify | Decision 3 | (general) | 1 |
| 5 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | linha de versão (LM-061) | (general) | 4 |
| 6 | `sdd/templates/fragments/MARCA_FASE.md` | Modify | Decision 4 | (general) | 2 |
| 7 | `MANIFEST.txt` | Modify | o teste novo (LM-037) | (general) | 1 |
| 8 | `sdd/precos/precos.tsv` | Modify | `codex · gpt-6.1-sol` pelo pior caso (AT-029) | (general) | 1 |
| 9 | `sdd/precos/precos-cache.tsv` | Modify | idem, cache | (general) | 1 |
| 10 | `tests/test_f41_custo_da_frente.py` | Modify | a tabela real aceita a linha `codex` | (general) | 8 |

**Total Files:** 10

---

## Landmines aplicáveis

Varredura rodada em 2026-12-06 (termos: marca-fase, custo-feature, versão, MANIFEST, regex, Markdown).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---|---|---|---|
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | manifest #7 |
| Versão de skill subida quebra teste que fixa o número | LM-061 | ✔ tratado | manifest #5, e `grep -rn '2.28.0' tests/ scripts/starter/` no Build |
| Leitor de Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | uma lista só de nomes reservados, conferida contra a do `marca-fase.sh`; fora dela, o molde de hoje |

---

## Contrato de aceite

| # | Alvo | Classe | Proposta (resumo) | Decisão | Aplicado em |
|---|------|--------|-------------------|---------|-------------|
| — | — | — | — | — | — |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 10 | scripts e texto do próprio pacote |

---

## Code Patterns

candidato a pattern: nenhum.

---

## Segurança

N.A. (DEFINE: nenhuma entrada nova). O `marca-fase.sh` só passa a recusar mais nomes; o padrão que barra aspas e
caracteres de controle (S17 da s3) não muda.

## Desempenho

N.A.: sem banco.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Aceite | AT-024 a AT-027 | `tests/test_f41_s4_fase_reservada.py` | `unittest`, `subprocess` com `SDD_TRACE_DIR` e sessões fixture | cada AT com o caso negativo e o controle (nome comum) |
| Continuidade | AT-028 | `test_f23_*`, `test_f33_*`, `test_f41_*` | `unittest` | suítes verdes |
| Sabotagem | Decision 2 | `sdd/bin/sabotagem.sh` | trocar `FASES_RESERVADAS` por `()`; voltar o sentinela para `"total"`; tirar a recusa do `marca-fase.sh`; pular a feature reservada no `por_fase()` (mutante da G09) | cada mutante derruba um teste pelo nome |

---

## Advisor Ledger

| # | Nota | Decisão |
|---|------|---------|
| — | revisão adversarial do DESIGN pulada nesta fatia: o desenho foi revisto pela governança (G09 aplicada); a revisão do código roda na release | — |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-06 | design-agent | s4: Decisions 1 a 4 |
| 1.1 | 2026-12-06 | release-agent | itens 8 a 10: preço do `gpt-6.1-sol` pelo pior caso (AT-029) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F41_CUSTO_DA_FRENTE.md` (s4).
