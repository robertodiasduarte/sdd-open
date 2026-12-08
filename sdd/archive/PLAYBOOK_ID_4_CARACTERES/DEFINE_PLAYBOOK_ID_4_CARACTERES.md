# DEFINE: PLAYBOOK_ID_4_CARACTERES

> Depois do LM-999, a lição nova entra com um ID de 4 caracteres alfanuméricos (LM-A000, LM-A001, …), válido e sem
> colisão; os IDs LM-001 a LM-999 continuam valendo e nunca são renumerados.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | PLAYBOOK_ID_4_CARACTERES |
| **Date** | 2026-12-08 |
| **Author** | Roberto Dias Duarte (com Claude) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

O playbook de um projeto que usa o Open chegou ao LM-999 no lote de curadoria de 2026-12-08 (I-17). O curador numera a
lição nova com `LM-%03d` (I-02), e depois do 999 sai `LM-1000`: o lint recusa o cabeçalho (I-04), o próprio curador não
lê o bullet que gravou e a aplicação seguinte grava outro `LM-1000` (I-03), e o `contexto-lint.sh` e o
`patterns-lint.sh` leem `LM-1000` como `LM-100` (I-07, I-08). Hoje nenhum lote acrescenta lição nova a um playbook
cheio; as 2 entradas da fila que propunham lição nova foram recusadas.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do playbook de um projeto grande | Roda o lote da `sdd-playbook` | A lição nova não entra depois do LM-999; a fila fica parada |
| Agente que cita lição (Design, Build, CONTEXTO) | Cita `LM-nnn` e roda o `--grep` | Um `LM-1000` citado é conferido como `LM-100`: a lição errada vale como prova |
| Projeto com playbook pequeno (o próprio Open, LM-076) | Usa os mesmos scripts | Não pode mudar nada para ele: mesma saída, mesma numeração |

---

## Formato do ID (decisão fechada)

- **Antigo, continua valendo:** `LM-` + 3 dígitos, `LM-000` a `LM-999`. Nunca renumerado.
- **Novo:** `LM-` + 1 letra maiúscula `A-Z` + 3 caracteres de `0-9A-Z` (só maiúsculas). Exemplos: `LM-A000`, `LM-A00Z`,
  `LM-B7K2`, `LM-ZZZZ`. Capacidade: 26 × 36³ = 1.213.056 IDs depois do LM-999.
- **Por que a 1ª é letra** (base: I-27): o ID novo nunca tem prefixo comum com um antigo; `LM-1000`, `LM-0019` e
  qualquer ID de 4 dígitos são **inválidos**, nunca lidos como `LM-100`.
- **Ordem determinística:** todo ID de 3 dígitos vem antes de todo ID de 4 caracteres; entre os de 4, a ordem é a da
  base 36 com os dígitos antes das letras (`0` < `9` < `A` < `Z`), que é também a ordem ASCII. Sequência:
  `… LM-998, LM-999, LM-A000, LM-A001, … LM-A009, LM-A00A, … LM-A00Z, LM-A010, … LM-AZZZ, LM-B000, … LM-ZZZZ`.
- **Próximo ID:** o sucessor do maior ID entre ativos e tombstones (tombstone nunca é reusado), como hoje.
- **Fronteira de palavra:** um ID só vale como token inteiro: o caractere seguinte não pode ser `0-9`, `A-Z`, `a-z`.
  `LM-1000` não casa como `LM-100`; `LM-A00` (3 caracteres começando por letra) e `LM-A0000` (5) não casam como nada e
  são recusados onde a gramática exige um ID.
- **Invariantes não mudam de formato** (base: I-13): `INV-nnn` já aceita 3 dígitos ou mais e numera `INV-1000` depois do
  INV-999. Mudam só os lugares onde a invariante cita a lição: `origem=`, o descarte `- [LM-…] descartado` e o
  `REMOVER LM-…` (base: I-12, I-14).

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O `--aplicar` e a colheita numeram depois do LM-999 no formato novo, sem colisão com nenhum ID existente |
| **MUST** | Lint, `--grep`, `--grep-all`, `--anti-collapse`, `--check-fichas`, `--stats`, curador (`--aplicar`, `--conferir-entrada`, `--conferir-bloco`, `--cruzar`, `--validar-inv`, `--aplicar-inv`, `--colher`), `contexto-lint.sh`, `patterns-lint.sh` e `papel-medir.sh` aceitam a mistura de IDs |
| **MUST** | ID fora do formato é recusado com a mensagem que cita o ID inteiro, nunca truncado |
| **MUST** | Playbook só com IDs de 3 dígitos: comportamento idêntico ao de hoje |
| **SHOULD** | Uma definição só do formato, da ordem e do sucessor no curador (D-3 da investigação) |
| **COULD** | — |

---

## Success Criteria

- [ ] Playbook com LM-999 + 1 ADD ⇒ `LM-A000`, e o lint sai 0 no resultado
- [ ] Fronteiras exatas: 998→999→A000, A009→A00A, A00Z→A010, AZZZ→B000; ZZZZ ⇒ recusa
- [ ] 5 formas inválidas (`LM-1000`, `LM-0019`, `LM-A00`, `LM-A0000`, `LM-a000`) recusadas em cabeçalho e em delta
- [ ] 7 suítes existentes e 4 self-tests verdes sem mudar nenhuma asserção que já existia
- [ ] Saída do lint e do curador byte a byte igual à de `580027f` sobre as fixtures só com 3 dígitos

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** o `--aplicar` recebe um `ADD` num playbook cujo maior ID (ativo ou tombstone) é `LM-999`, the curador **shall** gravar a lição como `LM-A000`, e o `playbook-lint.sh` **shall** sair 0 sobre o playbook resultante; uma 2ª aplicação com outro `ADD` **shall** gravar `LM-A001` (sem colisão) | test |
| AT-002 | Event-driven | **When** o curador numera lições novas (`--aplicar` com N `ADD` ou `--colher` com N candidatos), the curador **shall** seguir a sequência exata nas fronteiras: a partir de `LM-998`, 2 ADDs ⇒ `LM-999` e `LM-A000`; `LM-A009` ⇒ `LM-A00A`; `LM-A00Z` ⇒ `LM-A010`; `LM-AZZZ` ⇒ `LM-B000`; com o maior ID num tombstone, o sucessor dele | test |
| AT-003 | Ubiquitous | The `playbook-lint.sh` **shall** aceitar um playbook com IDs antigos e novos misturados no lint, no `--grep`, no `--grep-all`, no `--check-fichas` e no `--stats`, e o `--anti-collapse` **shall** bloquear quando um `LM-A000` de HEAD some do staged (exit 1, citando `LM-A000`) e acusar `ID duplicado: LM-A000` | test |
| AT-004 | Ubiquitous | The curador **shall** aceitar o ID novo em todas as formas de delta (contador, `promovido_para=`, `TOMBSTONE`, `REFINE`), no `--conferir-entrada`, no `--conferir-bloco` (coluna LM e linhas da colheita), no `--cruzar`, no `--validar-inv` e no `--aplicar-inv` (`origem=LM-999,LM-A000`, `- [LM-A000] descartado`, `REMOVER LM-A000`), e o `papel-medir.sh` **shall** contar `LM-A000 ajudou+1` | test |
| AT-005 | Unwanted | **If** um cabeçalho do playbook ou uma linha de delta traz um ID fora do formato (`LM-1000`, `LM-0019`, `LM-A00`, `LM-A0000`, `LM-a000`), **then** o lint e o curador **shall** recusar (lint exit 2; curador exit diferente de 0, sem gravar playbook) com uma mensagem que contém `ID fora do formato` e o ID inteiro, e nenhuma saída **shall** citar o ID truncado (`LM-100`, `LM-001`) | test |
| AT-006 | Unwanted | **If** um CONTEXTO ou um padrão cita `LM-1000`, **then** o `contexto-lint.sh` e o `patterns-lint.sh` **shall** recusar com a classe `lm-morto` e a mensagem `ID fora do formato: LM-1000`, sem citar `LM-100`; **while** o documento cita `LM-A000` ativo no playbook, eles **shall** passar, e com `LM-A000` ausente ou aposentado **shall** acusar `lm-morto` como hoje | test |
| AT-007 | Unwanted | **If** o sucessor do maior ID passaria de `LM-ZZZZ`, **then** o `--aplicar` com `ADD` e a colheita com candidato **shall** sair com erro (`IDs de lição esgotados`), sem gravar nenhum ID | test |
| AT-008 | Non-regression | **While** o playbook só tem IDs de 3 dígitos, the scripts **shall continue to** se comportar exatamente como em `580027f`: `ADD` sobre `LM-022` ⇒ `LM-023` (e sobre `LM-998` ⇒ `LM-999`); saída do lint, do `--grep`, do `--anti-collapse`, do `--stats` e do `--aplicar` byte a byte igual à da versão anterior sobre as fixtures; suítes `test_playbook_lint`, `test_playbook_curator`, `test_curadoria_bloco`, `test_playbook_invariantes`, `test_contexto_lint`, `test_patterns_lint`, `test_f23b2_papeis` e os `--self-test` do lint, do curador, do contexto-lint e do patterns-lint verdes | test |

N.A. considerados: **Where** — não há flag de configuração nova: o formato é um só, sem opção de desligar.

---

## Clarifications

### Session 2026-12-08

- [x] (dados) Alfabeto e ordem → `LM-` + `[A-Z]` + `[0-9A-Z]{3}` depois do LM-999, base 36 com dígitos antes das letras
  (ordem ASCII). Decidido pelo agente, com a delegação do Roberto ("avalie e decida sozinho"); seguiu a sugestão dele
  (`[0-9A-Z]{4}`, ex. `LM-A000`) fixando a 1ª posição como letra para não haver ID de 4 dígitos (I-27). Integrado em
  "Formato do ID".
- [x] (terminologia) Invariantes mudam junto? → Não: `INV-nnn` já aceita 4 dígitos (I-13). Só a citação da lição dentro
  delas. Integrado em "Formato do ID" e AT-004.
- [x] (edge cases) O que fazer depois do `LM-ZZZZ` → recusar com mensagem; não há volta ao começo (AT-007).
- [x] (edge cases) Minúscula (`LM-a000`) → inválida: o ID é só maiúsculo, como o de 3 dígitos é só número (AT-005).

### Session 2026-12-08 (governança)

- [x] (governança) revisor fresco rodou: N.A. — só formato de ID em arquivo de texto local, sem dinheiro, tributo, folha nem dado pessoal

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_playbook_id_4_caracteres.py && python3 -B -m unittest discover -s tests -p 'test_playbook_id_4_caracteres.py' && python3 -B -m unittest discover -s tests -p 'test_playbook_lint.py' && python3 -B -m unittest discover -s tests -p 'test_playbook_curator.py' && python3 -B -m unittest discover -s tests -p 'test_curadoria_bloco.py' && python3 -B -m unittest discover -s tests -p 'test_playbook_invariantes.py' && python3 -B -m unittest discover -s tests -p 'test_contexto_lint.py' && python3 -B -m unittest discover -s tests -p 'test_patterns_lint.py' && python3 -B -m unittest discover -s tests -p 'test_f23b2_papeis.py' && bash sdd/bin/playbook-lint.sh --self-test && bash sdd/bin/playbook-curator.sh --self-test && bash sdd/bin/contexto-lint.sh --self-test && bash sdd/bin/patterns-lint.sh --self-test"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura:
- AT-001 a AT-007: `tests/test_playbook_id_4_caracteres.py` (novo), uma classe por AT; nasce vermelho contra `580027f`.
- AT-008: o mesmo arquivo compara a saída da versão nova com a de `580027f` (extraída por `git show`, rodada numa pasta
  temporária) sobre as fixtures de 3 dígitos; mais as 7 suítes e os 4 self-tests existentes, sem asserção alterada.

---

## Out of Scope

- Renumerar, reescrever ou reordenar qualquer playbook, invariante ou documento.
- Mudar o formato `INV-nnn` das invariantes.
- Trocar o marcador `LM-nnn` das skills, templates e docs (é marcador, não ID); a gramática documentada ganha só a
  menção ao ID de 4 caracteres.
- Consertar o playbook do projeto que usa o Open: ele recebe o conserto pelo upgrade do `sdd/bin`.

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | bash 3.2 e awk POSIX no lint (macOS, mawk no Linux) | No awk, a regex do ID sem `{n}` novo: classes explícitas, como o parser já faz |
| Technical | Mudança cirúrgica: só as regex, o sucessor e as mensagens | Nenhuma outra regra do lint ou do curador muda |
| Technical | O Windows roda os mesmos scripts (job do caminho do aluno) | Testes com `encoding="utf-8"` (LM-014) |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/bin/` · `tests/` · `docs/` | Scripts do pacote; o projeto recebe pelo upgrade |
| **KB Domains** | nenhum | Ferramenta do próprio framework |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Só scripts e regex; nenhum prompt de runtime |
| **CONTEXTO de domínio** | nenhum (pulado: a investigação já mapeou cada leitura e escrita do ID com arquivo:linha) | — |
| **Investigação** | INVESTIGACAO_PLAYBOOK_ID_4_CARACTERES.md · conferida em 2026-12-08 | I-01 a I-27 |
| **Governança** | N.A. — só formato do ID de lição em scripts e arquivos de texto locais | revisor fresco, 2026-12-08 |
| **Segurança** | N.A. — sem rota, login, banco, upload ou dado de terceiros; só formato de ID em arquivo de texto local | 2026-12-08 |
| **Desempenho** | N.A. — sem tabela, migration nem consulta | 2026-12-08 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Nenhum playbook em uso já tem `LM-1000` gravado | O lint novo o recusa com a mensagem certa; o mantenedor troca à mão pelo `LM-A000` | [ ] (I-26) |
| A-002 | O awk do Linux (mawk) e o do macOS aceitam a classe `[A-Z]` com `LC_ALL` do sistema | Teste no CI acusa; fixar `LC_ALL=C` no awk | [ ] |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Reproduzido com a fixture (I-03) |
| Users | 3 | Mantenedor, agente que cita, projeto pequeno |
| Goals | 3 | MUST claros |
| Success | 3 | Fronteiras e formas inválidas enumeradas |
| Scope | 3 | Fora de escopo explícito |
| **Total** | **15/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-08 | define-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_PLAYBOOK_ID_4_CARACTERES.md` (UX review pulado: sem interface).
