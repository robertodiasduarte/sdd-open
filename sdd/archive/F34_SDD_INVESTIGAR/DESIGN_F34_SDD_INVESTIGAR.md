# DESIGN: F34 Investigação da frente (`sdd-investigar`)

> Skill nova com modelo e lint próprios (python3 padrão, dentro da skill, para valer também no starter), um invólucro
> em `sdd/bin`, e ligações de uma linha nas skills, no gate, na trilha, na cópia e no arquivamento.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Date** | 2026-11-30 |
| **Author** | design-agent (sessão com o Roberto) |
| **DEFINE** | [DEFINE_F34_SDD_INVESTIGAR.md](./DEFINE_F34_SDD_INVESTIGAR.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
aluno: "hoje isso faz X, certo?"  ou  /sdd-investigar
        │   (oferta: descrição da skill · linha no AGENTS.md · passo 1 do Brainstorm e do Define)
        ▼
.agents/skills/sdd-investigar/SKILL.md ──── assets/INVESTIGACAO_TEMPLATE.md
        │  só leitura: código (grep, leitura) · dados (consulta do aluno ou do agente com usuário de leitura)
        ▼
sdd/features/INVESTIGACAO_{F}.md ──► scripts/investigacao_lint.py  (lint · --validade)
        │                                ▲
        │                                └── sdd/bin/investigacao-lint.sh (invólucro no Open)
        │
        ├─ checkout principal ──copiar-docs.sh (MOVIDO)──► frente (1º commit)
        ├─ Brainstorm / Define leem; DEFINE ganha | **Investigação** | … | ──► verify-gate.sh: ⚠️ se faltar (exit igual)
        ├─ sdd-build pré-voo: --validade (aviso, não trava)
        ├─ trilha.sh (curta + .sql/migrations/schema sem INVESTIGACAO) ──► AVISO ──► ledger aviso_investigacao
        └─ sdd-release item 15 / sdd-archive.py ──► sdd/archive/{F}/
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd-investigar` (skill) | Conduz a investigação: 7 perguntas, 6 classes, só leitura, onde nasce, oferta de apagar | Markdown (SKILL.md, references, assets, evals) |
| `investigacao_lint.py` | Lint (estrutura, classes, só leitura, dado pessoal, segredos, aviso de `informado`) e `--validade` | python3 padrão, ≥ 3.9 |
| `sdd/bin/investigacao-lint.sh` | Invólucro no Open: acha o python e o script da skill | bash 3.2 |
| `copiar-docs.sh` | Move `INVESTIGACAO_`, copia `ENGENHARIA_REVERSA_` | bash 3.2 |
| `sdd-archive.py` | Prefixos novos; grupo só de `ENGENHARIA_REVERSA_` não arquiva | python3 |
| `verify-gate.sh` | Aviso da linha `Investigação` | bash 3.2 |
| `trilha.sh` | Aviso na trilha curta que toca o banco | bash 3.2 + awk |
| Ligações | `sdd-brainstorm`, `sdd-define` (SKILL e `web/MODO_WEB.md`), `sdd-build`, `sdd-release`, `sdd-new-session`, `AGENTS.md.tmpl`, `RESUMO_ETAPA.md`, `DEFINE_TEMPLATE.md` | Markdown |

---

## Key Decisions

### Decision 1: Lint em python dentro da skill, com invólucro em sdd/bin

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** o starter não tem `sdd/bin` (LM-035) e é para o aluno do starter que a skill mais serve. O DEFINE cita
`sdd/bin/investigacao-lint.sh`.
**Choice:** o núcleo é `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` (como o `validate_reverse.py` da
engenharia reversa); `sdd/bin/investigacao-lint.sh` só acha o python3 e o script (raiz do projeto
`.agents/skills/…`, senão `.claude/skills/…`) e repassa os argumentos e o exit.
**Rationale:** um código só; o starter recebe a skill inteira sem troca; o Open mantém o comando do DEFINE.
**Alternatives Rejected:** 1. Lint só em `sdd/bin` — o starter ficaria sem lint. · 2. Lint em bash — CPF com dígito,
SQL sem comentário e datas ficam frágeis em bash 3.2.
**Consequences:** a skill tem `scripts/`; o MANIFEST e o check-versions a acompanham.

### Decision 2: Formato do documento legível por máquina sem deixar de ser texto

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** o lint precisa achar seções, afirmações, classes, evidências e consultas sem adivinhar.
**Choice:**
- Cabeçalho: as linhas `Conferido em: AAAA-MM-DD`, `Commit: <sha 7-40 hex>`, `Pergunta de partida: <texto>`
  (cada uma começando a linha, antes da 1ª seção `##`).
- `## O que descobrimos` (até 5 linhas de texto), depois as 7 seções `## 1. Como funciona hoje` … `## 7. Decisões,
  perguntas abertas e fora do escopo` (o lint casa pelo número e pela palavra-chave do título, sem acento obrigatório).
- Afirmações: **toda** linha de dados de tabela nas seções 1 a 7 (fora o cabeçalho e o separador) com 4 ou mais
  células e a 2ª não vazia é uma afirmação `| I-nn | <classe> | <afirmação> | <evidência> |`. 1ª célula fora de
  `I-\d+` ⇒ falha `sem-id`; 2ª fora das 6 classes ⇒ falha `classe-invalida`; IDs repetidos ⇒ `id-repetido` (revisão
  D2, achado 8).
- Evidência por classe: `codigo` ⇒ ≥ 1 `caminho:linha` (só a forma: o lint sem `--validade` não usa git; a existência
  do caminho é conferida pela validade, Decision 5); `dados` ⇒ `Q-nn · AAAA-MM-DD · rodada
  por <quem>`, com `### Q-nn` e um bloco ```` ```sql ```` em `## Consultas`; `documentado` ⇒ `<documento> §<seção>`;
  `informado` ⇒ `<quem>, AAAA-MM-DD`; `inferido` ⇒ `de I-nn[, I-nn]` (IDs existentes); `nao_verificado` ⇒ `falta:
  <texto>`.
- O molde mora em `.agents/skills/sdd-investigar/assets/`; a skill manda copiar de lá (a cópia do `sync` em
  `.claude/skills/` leva um comentário de cabeçalho). O lint ignora comentários HTML `<!-- … -->` antes do cabeçalho
  (revisão D2, achado 12).
- Conferência de `informado` (AT-004): uma afirmação de `codigo`, `dados` ou `documentado` com `confere I-nn` na
  evidência. Na seção 7, citar `I-nn` como base de decisão.
**Rationale:** tudo é texto normal de Markdown; o aluno lê sem saber do lint; o lint acha cada peça por âncora fixa.
**Alternatives Rejected:** 1. YAML na frente do documento — ilegível para o aluno. · 2. Afirmações em lista livre —
o lint teria de adivinhar a classe.
**Consequences:** o modelo (`assets/INVESTIGACAO_TEMPLATE.md`) é o contrato e mora na skill, não em `sdd/templates`
(ajuste ao Technical Context do DEFINE, registrado em Revision History).

### Decision 3: Só leitura por palavra inteira, depois de tirar comentários e textos

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-002 pede pegar escrita em qualquer caixa e com comentário no meio, sem reprovar prosa.
**Choice:** todo bloco cercado (```` ``` ```` ou `~~~`, com qualquer marca e em qualquer caixa, ou sem marca) dentro de
`## Consultas` é consulta, e também os blocos com marca `sql`, `postgres` ou `psql` (qualquer caixa) em qualquer
seção. Em cada um, **numa passada só, da esquerda para a direita**, a alternativa `'(?:[^']|'')*'|--[^\n]*|/\*.*?\*/`:
literal vira `''`, comentário some **sem deixar espaço** (assim `DEL/**/ETE` vira `DELETE`, e um `--` dentro de string
não apaga o resto). Depois, maiúsculas e as palavras de escrita como palavra inteira (`\bDELETE\b`) (revisão D2,
achado 7). `EXPLAIN ANALYZE` sem escrita ⇒
aviso (executa a consulta). Funções que gravam chamadas por `SELECT f()` não são vistas: a skill as proíbe (C3).
**Rationale:** regra simples e provável; o texto corrido nunca é analisado como SQL.
**Alternatives Rejected:** 1. Parser de SQL — fora da biblioteca padrão. · 2. Varrer o documento inteiro — "a
renovação faz UPDATE do início" em prosa reprovaria.
**Consequences:** consulta fora de bloco sql não é vista; a skill manda toda consulta num bloco sql de `## Consultas`.

### Decision 4: Dado pessoal com dígito verificador; segredos por forma

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** o lint tem de recusar CPF, e-mail, telefone e segredo (AT-002) sem reprovar `arquivo:linha`, datas,
SHAs e contagens (A-003).
**Choice:** CPF e CNPJ só com dígito verificador válido (11 ou 14 dígitos, com ou sem pontuação, mesmo critério do
`pre-commit.sh` da `sdd-higiene-dado`); e-mail com quantificadores com teto, só em linha com `@` (LM-046); telefone
BR com DDD, fixo ou celular, em formato de telefone (`(?<!\d)\(?\d{2}\)?\s?9?\d{4}-\d{4}(?!\d)`, e `+55` seguido
disso), nunca número solto; segredos, com limite à esquerda e tamanho mínimo (revisão D2, achado 9):
`[a-z][a-z0-9+.-]{1,20}://[^:\s/@]{1,64}:[^@\s]{1,128}@`, `Bearer\s+[A-Za-z0-9._~+/=-]{16,}`,
`(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}`, `ghp_[A-Za-z0-9]{36}`, `github_pat_\w{20,}`, `AKIA[0-9A-Z]{16}`,
`xox[abprs]-[A-Za-z0-9-]{10,}`, JWT `eyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]{8,}`. Fixtures de falso positivo: `risk-`,
`task-based`, `disk-1`, datas, `arquivo:123`, SHAs. A mensagem mostra só a linha e o tipo, nunca o valor.
**Rationale:** dígito verificador derruba quase todo falso positivo numérico; segredo por prefixo é o que os
varredores de segredo usam.
**Alternatives Rejected:** 1. Nome e endereço por lista — falso positivo demais (G14 virou regra de texto, AT-011).
**Consequences:** um telefone escrito sem DDD passa; a regra de texto "só contagens" cobre.

### Decision 5: Validade por git diff do commit do cabeçalho e por idade da consulta

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-003; o cartógrafo já faz validade por `git diff <sha>..<ref> -- <superfícies>`.
**Choice:** `--validade [--ref HEAD] [--hoje AAAA-MM-DD]`: para cada `codigo`, os caminhos da evidência; vencida se
`git diff --name-only --no-renames <Commit> <ref> -- <caminho>` não for vazio (LM-007). Para cada `dados`, vencida se
`hoje - data > N`, com `N` de `investigacao.validade_dados_dias` do `sdd/config.yaml` (parser de 1 nível, como o do
`trilha.sh`), padrão 7. `Commit` que não existe ⇒ `2` ("commit desconhecido"); caminho citado que não existe no `Commit`
(`git cat-file -e <Commit>:<caminho>` falha) ⇒ `2` ("caminho desconhecido: <caminho>", como o `path-morto` do
cartógrafo), nunca `0` (revisão D2, achado 10). Saída: uma linha por
vencida (`VENCIDA I-nn (codigo: <arquivo> mudou)` / `(dados: <n> dias)`), depois `RESULTADO:` e `→`.
**Rationale:** a mesma lógica que o aluno já vê no cartógrafo; data injetável para teste.
**Alternatives Rejected:** 1. Vencer o documento inteiro — refaria tudo (D6).
**Consequences:** `inferido` não vence sozinho, mesmo vindo de vencida; a skill manda revisar os `inferido` que citam
uma vencida (texto, não lint).

### Decision 6: copiar-docs move só INVESTIGACAO, e só o que não está no git

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-005, D4, C2.
**Choice:** dois `case` novos (`INVESTIGACAO_*`, `ENGENHARIA_REVERSA_*`) no mesmo laço; depois da cópia bem-sucedida e
conferida (`cmp`) de um `INVESTIGACAO_`, o original é removido **só se não está no índice** (`git ls-files
--error-unmatch` falha), linha `MOVIDO`. A lista do laço inclui o que levou `git add` sem commit (`diff --cached
--diff-filter=A`): esse é copiado e fica (`COPIADO`), porque apagá-lo deixaria o índice apontando para um arquivo
sumido (revisão D2, achado 4). `JA_EXISTE` não remove nada. A seta final e o "não apaga" da `sdd-new-session` passam a
dizer "os originais continuam no checkout principal, menos os `MOVIDO`".
**Rationale:** nunca apagar antes de provar a cópia; nunca apagar o que o git guarda.
**Alternatives Rejected:** 1. `mv` direto — entre pastas de volumes diferentes vira cópia sem conferência.
**Consequences:** a `sdd-new-session` cita `MOVIDO` na lista de linhas.

### Decision 7: Arquivamento com prefixos novos; grupo só de engenharia reversa fica

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-006, D11. O arquivo da engenharia reversa leva o nome do SaaS e pode servir a mais de uma frente.
**Choice:** `INVESTIGACAO` e `ENGENHARIA_REVERSA` no `PREFIXOS`; um grupo cujos documentos são **todos**
`ENGENHARIA_REVERSA_` não entra em nenhum lote e continua listado em "Sem classificação", como hoje, para a saída de
projeto sem `INVESTIGACAO_*` não mudar (revisão D2, achado 11; teste antes/depois com `ENGENHARIA_REVERSA_X.md`). O item 15 da `sdd-release` cita os dois na lista "da família".
**Rationale:** arquiva junto quando o nome bate; não aposenta estudo avulso.
**Alternatives Rejected:** 1. Arquivar estudo avulso pelo `sem-ledger` — some um estudo que ainda serve.
**Consequences:** estudo avulso fica em `sdd/features/` até alguém movê-lo.

### Decision 8: Aviso no gate sem tocar no exit

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-007, D2.
**Choice:** em `verify-gate.sh`, depois da checagem da `Governança` (só sem `--print`), o mesmo `awk` lê a linha
`Investigação`; sem valor final (regex `^(INVESTIGACAO_[^ <{]+|(N\.A\.|pulada)[[:space:]]+(—|-)[[:space:]]+[^[:space:]<{])`),
imprime as 2 linhas do Pattern 3 (a 1ª começa com `⚠️  investigação:`, 2 espaços como os outros avisos do gate; o teste
procura o trecho `investigação: linha ausente`, fixado também no `WORKFLOW_CONTRACTS.yaml`) e segue (revisão D2,
achado 12). Nenhum `finalizar`.
**Rationale:** mesmo leitor da `Governança`, comportamento oposto (avisa).
**Alternatives Rejected:** 1. Aviso no `--print` — o `--print` é de autoria e já é isento.
**Consequences:** DEFINEs antigos passam a mostrar uma linha de aviso; nada mais muda.

### Decision 9: Aviso da trilha curta pelo mesmo numstat

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** AT-008, D9, C5.
**Choice:** no `trilha.sh`, só no ramo `curta`, um `awk` sobre o `numstat` já montado procura caminho que termina em
`.sql` ou `.prisma`, contém `migrations/` ou tem nome `schema.*`; achou e não existe
`sdd/features/INVESTIGACAO_${feature}.md` nem `sdd/archive/${feature}/INVESTIGACAO_${feature}.md` ⇒ imprime
`AVISO: investigação: o diff toca o banco (<1º caminho>) e a feature não tem INVESTIGACAO_<F>.md — você conferiu o
comportamento atual? /sdd-investigar` entre a linha `TRILHA:` e o `RESULTADO:`; exit `0`. A `sdd-release` (item 0)
leva a linha ao bloco do OK e grava `aviso_investigacao: "<linha>"` no ledger.
**Rationale:** reaproveita o diff já medido; sem custo novo; a decisão continua por comando.
**Alternatives Rejected:** 1. Avisar em toda trilha curta — ruído (D9).
**Consequences:** o ledger ganha um campo opcional; o `ficha-publicado.py` ignora campo que não conhece (conferido).

### Decision 10: Oferta em três lugares, por texto

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** D5, AT-009, C6.
**Choice:** (1) `description` da skill cita "hoje isso faz X, certo?", "como funciona hoje", "quero mudar a regra";
(2) `AGENTS.md.tmpl`: linha `Inv` na tabela de fases e a regra "antes de alterar um comportamento que já existe,
ofereça `/sdd-investigar`"; (3) no passo 1 (Contexto) — o "passo 0" do escopo — da `sdd-brainstorm` e da `sdd-define` (e no `web/MODO_WEB.md`
da `sdd-define`): pista clara ⇒ recomenda; dúvida ⇒ uma pergunta "Isso muda algo que já funciona hoje?"; sem pista ⇒
nada; com `INVESTIGACAO_{F}.md`, lê e cita os `I-nn`. A `sdd-define` também preenche a linha `Investigação`.
**Rationale:** o mesmo texto curto em cada lugar; nada de script novo.
**Alternatives Rejected:** 1. Script de detecção de pistas — juiz por regex de comportamento erra nos dois sentidos
(LM-028).
**Consequences:** o comportamento do agente é provado por 4 casos em `evals/cases.json`, não por teste.

### Decision 11: Uma release, a v2.34.0

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** C1; a F33 já terminou, o que tirou o motivo de separar a ligação.
**Choice:** uma fatia só (S1 + S2 do escopo), minor `v2.34.0`. Versões: `sdd-investigar` 1.0.0, `sdd-brainstorm`
2.6.0, `sdd-define` 2.10.0, `sdd-build` 2.18.0, `sdd-release` 2.22.0, `sdd-new-session` 1.11.0.
**Rationale:** os ATs são de uma feature; duas releases dobrariam o papel sem dar valor no meio (o artefato sem a
ligação não é oferecido a ninguém).
**Alternatives Rejected:** 1. Duas fatias — o escopo as previa por causa da F33 aberta.
**Consequences:** um BUILD_REPORT e um ledger.

### Decision 12: A skill vai para o starter sem troca

| **Status** | Accepted | · | **Date** | 2026-11-30 |

**Context:** F17; LM-035.
**Choice:** `sdd-investigar` entra em `scripts/starter/lista.txt` e `openai.tsv`; o SKILL.md cita só o script da
própria skill (`scripts/investigacao_lint.py`) e diz "no Open, o mesmo por `bash sdd/bin/investigacao-lint.sh`"
dentro de uma frase condicional que o gerador aceita; se o gerador recusar, uma troca em
`scripts/starter/trocas/sdd-investigar.md`. As trocas existentes da `sdd-brainstorm` são conferidas pelo
`test_gerar_starter` antes do gate.
**Rationale:** o starter é onde estão os alunos que mais precisam.
**Alternatives Rejected:** 1. Fora do starter — contra R2 (facilitar a vida do aluno).
**Consequences:** o README e os quickstarts do starter são texto fixo em `scripts/starter/raiz/` ("19 skills", tabela):
passam a 20, com a linha da skill em cada idioma, e os testes que exigem 19 (`test_gerar_starter`,
`test_f26_marca_starter`) acompanham (revisão D2, achado 5). O `RESUMO_ETAPA.md` tem trocas por casamento exato em
`scripts/starter/trocas/_moldes/RESUMO_ETAPA.md`: o Build **não mexe** nas linhas do kanban nem no par "review
adversarial"/"/sdd-build" da tabela; a casa nova entra como linha própria logo depois de `setup` na tabela de
inferência e como parágrafo (revisão D2, achado 6).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f34_sdd_investigar.py` | Create | AT-001 a AT-009 e AT-011, fixtures nos dois lados, vermelho antes | (general) | None |
| 2 | `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` | Create | Lint e validade (Decisions 2 a 5) | (general) | 1 |
| 3 | `sdd/bin/investigacao-lint.sh` | Create | Invólucro (Decision 1) | (general) | 2 |
| 4 | `.agents/skills/sdd-investigar/assets/INVESTIGACAO_TEMPLATE.md` | Create | Modelo do documento (Decision 2) | (general) | 2 |
| 5 | `.agents/skills/sdd-investigar/SKILL.md` | Create | A skill (AT-009, AT-011, Decisions 10, 12) | (general) | 3, 4 |
| 6 | `.agents/skills/sdd-investigar/references/como-falar.md` | Create | Glossário, Status e exemplo | (general) | 5 |
| 7 | `.agents/skills/sdd-investigar/evals/cases.json` | Create | 4 casos de oferta (C6) | (general) | 5 |
| 8 | `.agents/skills/sdd-new-session/scripts/copiar-docs.sh` | Modify | Decision 6 | (general) | 1 |
| 9 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | Linha `MOVIDO`, versão 1.11.0 | (general) | 8 |
| 10 | `sdd/bin/sdd-archive.py` | Modify | Decision 7 | (general) | 1 |
| 11 | `sdd/bin/verify-gate.sh` | Modify | Decision 8 | (general) | 1 |
| 12 | `sdd/bin/trilha.sh` | Modify | Decision 9 | (general) | 1 |
| 13 | `.agents/skills/sdd-release/SKILL.md` | Modify | Item 0 (aviso ao OK e ao ledger), item 15 (prefixos), versão 2.22.0 | (general) | 7, 12 |
| 14 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | Linha de identificação (LM-053) e aviso | (general) | 13 |
| 15 | `.agents/skills/sdd-brainstorm/SKILL.md` | Modify | Oferta no passo 1, versão 2.6.0 | (general) | 5 |
| 16 | `.agents/skills/sdd-define/SKILL.md` | Modify | Oferta no passo 1 e linha `Investigação`, versão 2.10.0 | (general) | 5 |
| 17 | `.agents/skills/sdd-define/web/MODO_WEB.md` | Modify | Oferta e linha de identificação (LM-053) | (general) | 16 |
| 18 | `.agents/skills/sdd-build/SKILL.md` | Modify | Pré-voo com `--validade`, versão 2.18.0 | (general) | 3 |
| 19 | `.agents/skills/sdd-build/web/MODO_WEB.md` | Modify | Linha de identificação (LM-053) | (general) | 18 |
| 20 | `sdd/templates/DEFINE_TEMPLATE.md` | Modify | Linha `Investigação` no Technical Context | (general) | 11 |
| 21 | `sdd/templates/fragments/RESUMO_ETAPA.md` | Modify | Casa `/investigar` e inferência | (general) | 5 |
| 22 | `AGENTS.md.tmpl` | Modify | Linha `Inv` e a regra de oferta | (general) | 5 |
| 23 | `sdd/config.example.yaml` | Modify | `investigacao.validade_dados_dias: 7` | (general) | 2 |
| 24 | `scripts/starter/lista.txt` | Modify | Skill no starter (Decision 12) | (general) | 5 |
| 25 | `scripts/starter/openai.tsv` | Modify | Nome e prompt da skill no starter | (general) | 24 |
| 26 | `MANIFEST.txt` | Modify | Arquivos novos (LM-037) | (general) | 2-7 |
| 27 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | Contrato do lint (exits, linhas `VENCIDA`, `AVISO: investigação:`) | (general) | 2, 12 |
| 28 | `README.md` | Modify | Cita a skill e a contagem | (general) | 5 |
| 29 | `README.pt-BR.md` | Modify | idem | (general) | 5 |
| 30 | `docs/pt-BR/guia-do-aluno.md` | Modify | Ficha `#### sdd-investigar` | (general) | 5 |
| 31 | `docs/cli-conventions.md` | Modify | Linha do `investigacao-lint.sh` e do aviso do `trilha.sh` | (general) | 3, 12 |
| 32 | `CHANGELOG.md` | Modify | Entrada da v2.34.0 | (general) | all |
| 33 | `tests/` de contagem e versão (os que o build achar: `test_conversa`, `test_docs`, `test_skill_lint`, `test_decisoes_lint`, `test_f14_textos`, `test_f21_textos`, `test_f27_textos`, `test_gerar_starter`, `test_f26_marca_starter`, e os que citam versões das skills mexidas) | Modify | Contagem de skills, versões, perguntas | (general) | 5, 9, 13, 15, 16, 18 |
| 34 | `scripts/starter/raiz/README.md` | Modify | 20 skills e a linha da skill na tabela (EN e pt-BR) | (general) | 24 |
| 35 | `scripts/starter/raiz/docs/quickstart.md` | Modify | 20 skills | (general) | 24 |
| 36 | `scripts/starter/raiz/docs/quickstart.pt-BR.md` | Modify | 20 skills | (general) | 24 |

**Total Files:** 36

`.gitattributes` não muda: `.agents/skills`, `sdd/bin`, `sdd/templates` e `tests` já estão no pacote; os documentos da
frente (`sdd/features`, `reviews`, `reports`) ficam fora pelo `sdd/** export-ignore` (o gate prova com
`test ! -e $P/sdd/features/BRAINSTORM_F34_SDD_INVESTIGAR.md`). A linha 33 é uma família: o Build lista no BUILD_REPORT
cada arquivo que mudou nela.

---

## Landmines aplicáveis

Varredura em 2026-11-30 (`--grep` por `copiar-docs`, `archive`, `verify-gate`, `trilha`, `starter`, `MANIFEST`,
`SKILL.md`, `Windows`, `print`, `subprocess`, `regex`, `sql`, `git diff`, `rm`, `config.yaml`, `export-ignore`,
`versão`, `pergunta`, `encoding`; entrada inteira lida).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | cada AT de script roda o script com fixture dos dois lados; sabotagens abaixo |
| Asserção sem baseline | LM-002 | ✔ tratado | `AT-nnn.antes.log` com o teste rodado antes do código |
| Review sobre diff vazio | LM-003 | ✔ tratado | commit antes de cada revisão; `git diff --stat` confere |
| Script que só roda com `.git` | LM-006 | ✔ tratado | a validade usa git de propósito, num repositório de fixture criado pelo teste; o lint sem `--validade` não usa git |
| `--name-only` sem `--no-renames` | LM-007 | ✔ tratado | Decision 5 |
| Número de 11 dígitos no pacote | LM-012 | ✔ tratado | fixtures de CPF ficam em `tests/` montadas por código (dígitos calculados), nunca literais de 11 dígitos; SHAs curtos |
| `subprocess` sem encoding | LM-014 | ✔ tratado | `encoding="utf-8"` em todo `subprocess` do lint e do teste |
| Saída do Python no Windows | LM-015 | ✔ tratado | `reconfigure` da saída no lint |
| Vigia por sinal | LM-016 | N.A. | sem teto de tempo |
| Fallback calado | LM-017 | ✔ tratado | o invólucro sai 64 com a mensagem quando não acha o script, nunca 0 |
| Desacordo sobre ferramenta | LM-021 | ✔ tratado | medir num repositório temporário |
| Regex de prosa | LM-026 | ✔ tratado | os testes de texto conferem também a obrigação ausente (não trava: nenhuma frase "o gate para por investigação") |
| Juiz de LLM por regex | LM-028 | ✔ tratado | o comportamento de oferta vai para `evals/cases.json`, não para teste |
| bash do WSL | LM-029 | ✔ tratado | o invólucro usa o python3 achado como os outros scripts |
| `PYTHONIOENCODING` | LM-030 | ✔ tratado | o lint reconfigura a saída sozinho |
| PATH de links | LM-034 | N.A. | nenhum teste tira ferramenta do PATH |
| Starter cita `sdd/bin` | LM-035 | ✔ tratado | Decision 12; `test_gerar_starter` antes do gate |
| Arquivo fora do MANIFEST | LM-037 | ✔ tratado | item 26 no mesmo commit; publish-gate antes do gate |
| Teto de 500 linhas | LM-038 | ✔ tratado | `sdd-define` (447) e `sdd-release` (464) ganham ≤ 8 linhas cada; `wc -l` antes do gate |
| `os.name` em teste | LM-042 | ✔ tratado | só constantes de `tests/apoio.py` |
| Contagem de perguntas | LM-044 | ✔ tratado | `test_decisoes_lint` atualizado no mesmo commit |
| Liberação de pasta | LM-045 | N.A. | nenhuma pasta nova liberada |
| Regex de e-mail quadrática | LM-046 | ✔ tratado | Decision 4; teste com linha de 600 KB em < 2 s |
| CRLF em evidência | LM-048 | ✔ tratado | `sdd/reports/evidence/** -text` já existe |
| Suíte só no `git archive` | LM-050 | ✔ tratado | a suíte roda também no checkout inteiro antes do gate |
| Linha de identificação do modo | LM-053 | ✔ tratado | itens 14, 17 e 19 |
| `discover` sem teste | LM-058 | ✔ tratado | `test -f tests/test_f34_sdd_investigar.py` no gate |
| `print` fora do cp1252 | lição da v2.31.0 | ✔ tratado | prints de teste só ASCII e acentos do cp1252 |

---

## Contrato de aceite

N.A. (1 camada): só skills, scripts do método, testes e textos; o repositório não tem `layers:`.

---

## Agent Assignment Rationale

Um agente (general): o trabalho é de um repositório só, em python, bash e Markdown, com testes no mesmo commit.

---

## Code Patterns

### Pattern 1: SQL sem comentário, por palavra inteira

```python
ESCRITA = ("INSERT", "UPDATE", "DELETE", "MERGE", "CREATE", "ALTER", "DROP", "TRUNCATE",
           "GRANT", "REVOKE", "BEGIN", "COMMIT", "CALL", "COPY")

TOKEN = re.compile(r"'(?:[^']|'')*'|--[^\n]*|/\*.*?\*/", re.S)

def limpa_sql(sql: str) -> str:
    # uma passada, da esquerda para a direita: literal vira '', comentário some sem espaço (DEL/**/ETE -> DELETE)
    return TOKEN.sub(lambda m: "''" if m.group(0).startswith("'") else "", sql).upper()

def escrita_em(sql: str) -> list[str]:
    limpo = limpa_sql(sql)
    return [p for p in ESCRITA if re.search(r"\b" + p + r"\b", limpo)]
```

### Pattern 2: CPF com dígito verificador (sem literal de 11 dígitos no pacote)

```python
def cpf_valido(d: str) -> bool:
    if len(d) != 11 or d == d[0] * 11:
        return False
    for n in (9, 10):
        s = sum(int(d[i]) * (n + 1 - i) for i in range(n))
        if (s * 10 % 11) % 10 != int(d[n]):
            return False
    return True
```

### Pattern 3: Aviso que não toca no exit (verify-gate.sh)

```bash
INV="$(awk '
  /^[[:space:]]*(```|~~~)/            { f=!f; next }
  f                                   { next }
  /^##[[:space:]]+Technical Context/  { sec=1; next }
  sec && /^##[[:space:]]/             { sec=0 }
  sec && /^[[:space:]]*\|[[:space:]]*(\*\*)?Investigação(\*\*)?[[:space:]]*\|/ {
    n=split($0, c, "|"); v=c[3]; sub(/^[[:space:]]+/, "", v); sub(/[[:space:]]+$/, "", v)
    if (v == "") v="(vazio)"; print v; exit }
' "${DEFINE_ABS}")"
if ! printf '%s' "${INV}" | grep -qE '^(INVESTIGACAO_[^[:space:]<{]|(N\.A\.|pulada)[[:space:]]+(—|-)[[:space:]]+[^[:space:]<{])'; then
  echo "⚠️  investigação: linha ausente ou sem valor final (encontrado: ${INV:-ausente}); o gate segue."
  echo "   Cole no ## Technical Context: | **Investigação** | pulada — <motivo> | <data> | (ou rode /sdd-investigar)."
fi
```

---

## Data Flow

1. A skill grava `INVESTIGACAO_{F}.md` onde o aluno está e roda o lint até sair `0`.
2. No checkout principal, a `sdd-new-session` → `copiar-docs.sh` copia, confere e remove o original (`MOVIDO`).
3. O Brainstorm e o Define leem o documento; o DEFINE registra `| **Investigação** | INVESTIGACAO_{F}.md · conferida
   em … |`.
4. O pré-voo do Build roda `--validade`; vencidas ⇒ a skill refaz só essas e o lint roda de novo.
5. A release arquiva o documento com a família (item 15); na trilha curta sem documento e com banco, o aviso vai ao
   ledger.

---

## Integration Points

| System | Integration | Notes |
|--------|-------------|-------|
| git | `diff --name-only --no-renames`, `rev-parse --verify`, `ls-files` | só leitura |
| Banco do aluno | consulta só de leitura pelo aluno ou pelo agente com usuário de leitura | fora do Open; nunca no teste |
| Starter | geração a partir da tag (F17) | Decision 12 |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Unidade + CLI | AT-001, AT-002, AT-003, AT-004 sobre `investigacao_lint.py` com fixtures geradas no teste (válida e uma por defeito; repositório git de fixture para a validade; `--hoje` fixo) | unittest | todas verdes; vermelhas antes |
| CLI | AT-005 (`copiar-docs.sh` em dois repositórios de fixture), AT-006 (`sdd-archive.py` simulação em fixture), AT-007 (`verify-gate.sh` com DEFINE de fixture e `cmd: "true"`: com e sem a linha, mesmo exit), AT-008 (`trilha.sh` com diff de `.sql`, com e sem INVESTIGACAO, e diff sem banco) | unittest + bash | idem |
| Texto | AT-009 e AT-011 (SKILL.md, AGENTS.md.tmpl, RESUMO_ETAPA, ligações; frases obrigatórias **e** ausência de "trava"/"exit 5" ligada à investigação) | unittest | idem |
| Regressão | AT-010: suíte inteira, `test_gerar_starter`, `check-versions`, publish-gate sobre o pacote | gate | verde no checkout e no pacote |
| Desempenho | lint e validade < 2 s em 200 linhas; regex de e-mail em linha de 600 KB < 2 s | unittest | dentro do teto |
| Eval | 4 casos de oferta em `evals/cases.json` | revisão humana/modelo | registrado, não gate |

**Sabotagens** (o trecho aparece exatamente 1 vez no arquivo; a `sdd-build` roda cada uma numa cópia):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-002 | `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` | `if comando and not comando.startswith(INICIO_LEITURA):` | `if False:` | `VACUUM`, `LOCK`, `SET` e outros comandos fora da lista do que pode passam (cmd com `-k AT002 -k RevisaoCodigo`) |
| AT-002 | `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` | `if (s * 10 % 11) % 10 != int(d[n]):` | `if False:` | CPF inválido passa a reprovar (falso positivo em número qualquer de 11 dígitos) |
| AT-003 | `.agents/skills/sdd-investigar/scripts/investigacao_lint.py` | `vencida = bool(saida.strip())` | `vencida = False` | arquivo citado que mudou deixa de vencer |
| AT-005 | `.agents/skills/sdd-new-session/scripts/copiar-docs.sh` | `if ! git -C "${PRINCIPAL}" ls-files --error-unmatch -- "${rel}" >/dev/null 2>&1; then` | `if true; then` | o `INVESTIGACAO_` que levou `git add` sem commit não pode ser removido |
| AT-007 | `sdd/bin/verify-gate.sh` | `echo "⚠️  investigação: linha ausente` | `finalizar 5; echo "⚠️  investigação: linha ausente` | o exit muda: o teste "mesmo exit" fica vermelho |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Documento malformado | lint `2`, uma linha por falha | Não |
| Commit do cabeçalho desconhecido | validade `2`, "commit desconhecido" | Não |
| Python ausente | invólucro `64` com a mensagem | Não |
| Cópia falhou | `copiar-docs.sh` exit `2`, original intacto | Não |
| `sdd/config.yaml` sem o slot ou ilegível | 7 dias | — |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `investigacao.validade_dados_dias` | int | `7` | Idade máxima de uma afirmação `dados` antes de vencer |

---

## Segurança

1. **Onde mora cada segredo:** nenhum segredo no Open. O documento nunca leva credencial: o lint recusa string de
   conexão com senha, `Bearer` e prefixos de chave (G16, AT-002).
2. **Quem vê e quem muda cada tabela:** o Open não tem tabela. O banco do aluno só é lido; a skill manda usar usuário
   só de leitura ou entregar a consulta ao aluno (S20, AT-011).
3. **Credencial de cada agente ou integração:** o agente que investiga nunca recebe chave que grava; sem usuário de
   leitura, a consulta vai pronta para o aluno rodar (D8). Decisão deste projeto a partir do `evitar` da S20: a lista
   de ações que exigem pessoa = qualquer consulta fora de `## Consultas` e qualquer escrita (sempre proibida).
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** S18 — a skill separa dado de ordem: texto lido do código ou do banco que se dirige
   ao agente é registrado como achado (`informado` não; vira uma linha em `## 7` com "texto dirigido ao agente em
   <onde>") e contado ao aluno, nunca obedecido; ação irreversível nunca. S20 — acima. G14 — resultado de `dados` é
   contagem ou formato, nunca valor de registro.

---

## Desempenho

N.A. — o Open não tem banco; a skill conta, só de leitura, no banco do aluno e avisa antes de consulta pesada.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logs | saídas `RESULTADO:` / `→` no padrão dos scripts; o aviso da trilha vai ao ledger |
| Evidência | `sdd/reports/evidence/F34_SDD_INVESTIGAR/` (antes, sabotagem, gate, A11) |

---

## Advisor Ledger

| # | Fonte | Nota | Veredito |
|---|---|---|---|
| D1 | `openrouter:deepseek/deepseek-v4-pro` | não rodou: `OPENROUTER_API_KEY` ausente no terminal (exit 65; `EXTERNAL_REVIEW_20261130-064004`) | — |
| D2-1 | revisor fresco (subagente sem a conversa; diversidade nenhuma) | sabotagem AT-002 (`or " "`) não muda nada | APLICADA — sabotagem `else "", sql)` → `else " ", sql)` |
| D2-2 | idem | sabotagem AT-003 (`--no-renames`) não muda a saída com pathspec no nome antigo (medido) | APLICADA — sabotagem `vencida = False` |
| D2-3 | idem | sabotagem AT-005 (`cmp &&`) não é provocável | APLICADA — sabotagem da guarda de índice |
| D2-4 | idem | copiar-docs apagaria `INVESTIGACAO_` que levou `git add` sem commit (`copiar-docs.sh:79-80`) | APLICADA — Decision 6 |
| D2-5 | idem | README e quickstarts do starter são fixos e contam 19 | APLICADA — itens 34 a 36 e testes |
| D2-6 | idem | trocas por casamento exato do `RESUMO_ETAPA.md` no starter | APLICADA — Decision 12 (não mexer nessas linhas) |
| D2-7 | idem | `--`/`/*` dentro de string escondem escrita; bloco sem marca escapa (medido) | APLICADA — Decision 3, uma passada |
| D2-8 | idem | linha sem ID não é vista como afirmação | APLICADA — Decision 2 |
| D2-9 | idem | `sk-` casa `risk-`; telefone fixo passa | APLICADA — Decision 4 |
| D2-10 | idem | caminho inexistente nunca vence | APLICADA — Decision 5 |
| D2-11 | idem | grupo só de engenharia reversa sumiria da saída | APLICADA — Decision 7 |
| D2-12 | idem | texto do aviso e "passo 0" divergem; cabeçalho do `sync` | APLICADA — Decisions 2, 8, 10; DEFINE 1.1 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-11-30 | build-agent | A11, 1ª execução às cegas num caso do privado: a pergunta 4 achou 1 de 3 caminhos de escrita e nenhum contorno de gatilho. Decisão do Roberto: a pergunta 4 vira procedimento (buscar cada coluna em todo o repositório, separar grava/lê, perguntar o contorno de cada gatilho) e o lint exige a linha `Varredura:` na seção 4 (Decision 2) |
| 1.2 | 2026-11-30 | build-agent | Revisão do código (rodada 1): o só leitura passa a ser lista do que pode **e** lista de proibidas (Decision 3); a sabotagem do comentário sem espaço deixou de derrubar o teste, porque a lista do que pode também recusa `DEL ETE`, e foi trocada pela que tira a lista do que pode |
| 1.1 | 2026-11-30 | design-agent | Os 12 achados da revisão D2 aplicados (Advisor Ledger); manifest 33 → 36 |
| 1.0 | 2026-11-30 | design-agent | Versão inicial. Ajuste ao DEFINE: o modelo mora em `.agents/skills/sdd-investigar/assets/` (Decision 2), não em `sdd/templates/`; o lint tem núcleo python na skill (Decision 1) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F34_SDD_INVESTIGAR.md`
