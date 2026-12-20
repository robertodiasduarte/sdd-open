# DEFINE: Bases RTC no SDD Open (F87 s1)

> As duas bases da reforma tributária do consumo (lei e documentos fiscais) passam a morar em `sdd/kb/rtc-*` do SDD
> Open, que vira a base mãe, com uma tabela de alcance por base que a `sdd-rtc-review` (s2) usará para o funil.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_RTC |
| **Código** | F87.1 |
| **Date** | 2026-12-20 |
| **Author** | define-agent (execução autorizada por Roberto Dias Duarte) |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

---

## Problem Statement

A `sdd-rtc-review` (F87 s2) precisa de uma base RTC que o SDD Open publique, teste e atualize num lugar só; hoje as
duas bases (96 regras, data-base 2026-12-19) moram no repositório privado da plataforma, que o CI público não lê, e
nenhuma regra diz a que regime ou documento fiscal se aplica, então não há como montar o funil do escopo.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Mantenedor do SDD Open (Roberto) | dono da base mãe | base em repositório privado, sem teste no CI público, sem lugar para a atualização mensal |
| Aluno contador (via s2) | quem recebe a base no projeto | precisa de funil por regime e documento; regra de outro regime citada é erro que ele assina |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | as duas bases em `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais`, válidas pelo `validate_kb.py` e registradas no `_index.yaml` |
| **MUST** | tabela de alcance dentro de cada base, cobrindo toda regra, testada |
| **MUST** | nenhum rastro do repositório privado nas bases copiadas |
| **MUST** | a NBC continua exatamente como está (o funil NBC não enxerga `rtc-*`) |
| **SHOULD** | links internos consertados para os nomes novos |
| **COULD** | — |

---

## Success Criteria

- [ ] 2 bases, 53 + 43 = 96 regras, `validate_kb.py` exit 0 em cada uma
- [ ] 96 de 96 regras cobertas por exatamente 1 linha de alcance; 0 valores fora das listas fechadas
- [ ] 0 links relativos quebrados; 0 menções ao nome antigo da pasta como caminho
- [ ] 0 rastros do repositório privado (caminho absoluto de máquina, nome do repositório, CPF ou CNPJ válido)
- [ ] testes da F79 e a suíte inteira passando sem mudança

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** a suíte lê `sdd/kb/`, the system **shall** achar `rtc-legislacao` com 53 regras e `rtc-documentos-fiscais` com 43, cada uma registrada no `sdd/kb/_index.yaml` com `perfil: normativo`, e o `validate_kb.py` **shall** sair 0 em cada uma | test |
| AT-002 | Ubiquitous | Todo link relativo dentro das duas bases **shall** apontar para um arquivo que existe, e nenhum arquivo **shall** citar o nome antigo `reforma-tributaria-consumo`, salvo os `fontes/registro-captura-*.txt`, que ficam idênticos ao original porque o catálogo confere o SHA-256 deles | test |
| AT-003 | Ubiquitous | Cada base **shall** trazer `alcance.json` em que toda regra casa com exatamente 1 família (prefixo do id), com `regimes` em {regular, simples, simples-por-fora, mei} e `documentos` em {nfe, nfce, nfse, cte, bpe, nenhum}, ou a palavra `todos` | test |
| AT-004 | Unwanted | **If** uma regra não casa com nenhuma família, casa com duas, ou uma família traz valor fora das listas, **then** a conferência do alcance **shall** reprovar citando a regra ou a família (fixture negativa) | test |
| AT-005 | Unwanted | **If** um arquivo das duas bases contém caminho absoluto de máquina (`/Users/`, `/home/`, `C:\`), o nome do repositório privado da plataforma ou CPF/CNPJ válido, **then** a conferência **shall** reprovar citando o arquivo (fixture negativa) | test |
| AT-006 | Ubiquitous | O `index.md` de cada base **shall** manter `Data-base: 2026-12-19` e `Revisado por: PENDENTE DE REVISÃO`, e o `alcance.json` **shall** trazer a mesma data-base e `revisado_por: PENDENTE DE REVISÃO` | test |
| AT-007 | Non-regression | The system **shall continue to** listar no funil da `sdd-nbc-review` só regras de `sdd/kb/nbc-*` (0 regras de `rtc-*` com qualquer escopo NBC) e a passar os testes `test_f79*` sem mudança | test |
| AT-008 | Unwanted | **If** uma família do `alcance.json` traz `regimes` ou `documentos` diferente de `todos` sem um `motivo` não vazio com o trecho do título da regra que limita o alcance, **then** a conferência do alcance **shall** reprovar citando a base e a família (fixture negativa; governança G04) | test |

**Padrões considerados:** While — N.A.: nada depende de estado (as bases são dados estáticos). Where — N.A.: não há
opção ligável nesta fatia. If/Then — AT-004, AT-005 e AT-008.

---

## Clarifications

### Session 2026-12-20

- [x] (escopo) A s1 inclui o molde do escopo RTC e os casos de teste? → Não: vão para a s2, onde nasce a pasta da
  skill (criar `.agents/skills/sdd-rtc-review/` sem `SKILL.md` quebraria o lint das skills, e o gabarito depende do
  formato de achado da s2). Fila atualizada (`roadmap.sh fatias F87`); integrado em Out of Scope.
- [x] (dados) O nome antigo some também do registro de captura? → Não: `fontes/registro-captura-*.txt` fica idêntico ao original, porque o `CATALOGO.md` confere o SHA-256 dele (o `validate_kb.py` reprova a mudança); integrado no AT-002.
- [x] (dados) Onde mora a tabela de alcance? → `alcance.json` na raiz de cada base (JSON, lido pela biblioteca padrão
  do Python), não em `tabelas/` (que o `validate_kb.py` reserva para tabela normativa datada com fonte catalogada).
- [x] (dados) Como preencher o alcance sem decidir interpretação tributária no lugar do contador? → Regra
  conservadora: `todos` por padrão; só se restringe quando o próprio texto da família limita (ex.: SIMPLES só para
  os regimes do Simples; NFSE só para quem emite NFS-e; CTE só CT-e). Erro de inclusão custa uma regra a mais no funil;
  erro de exclusão esconde a regra. A tabela nasce `PENDENTE DE REVISÃO`, como as bases.
- [x] (terminologia) Origem → plataforma RDD, `sdd/kb/reforma-tributaria-consumo/` e `sdd/kb/rtc-documentos-fiscais/`
  no commit b98450404; o nome do repositório privado não entra nas bases (AT-005), só o commit no `log.md`.

### Governança

- [x] (governança) revisor fresco, 2ª tentativa (a 1ª foi descartada: o rastro do verify-gate desta sessão caiu depois da foto de antes) → REVISADO, 1 lacuna: G04 aplicada como AT-008 por Claude, sob a autorização do Roberto de 2026-12-20 para seguir as recomendações; integrado em Acceptance Tests

### Segurança

- [x] (segurança) sem gatilho: sem login, rota pública, upload, IA nem banco; o dado de terceiro possível (CPF/CNPJ) já é recusado pelo AT-005

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f87_rtc_bases.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f87*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f79*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Rastreabilidade: AT-001 a AT-006 e AT-008 em `tests/test_f87_rtc_bases.py`; AT-007 em `tests/test_f87_rtc_bases.py` (funil NBC
sobre a árvore com `rtc-*`) e em `test_f79*`.

---

## Out of Scope

- a skill `sdd-rtc-review`, o molde `RTC_ESCOPO.md`, a `rtc-proprio`, os 4 casos sintéticos e o gabarito (s2)
- o motor comum e qualquer mudança em `.agents/skills/sdd-nbc-review/` ou na `sdd-define` (s2 e s3, depois da F79 s2)
- a semente `rtc-kb.json` (s2: o gerador da semente faz parte do motor)
- revisar o conteúdo tributário das 96 regras (é do contador; as bases seguem `PENDENTE DE REVISÃO`)
- atualizar as bases depois de 2026-12-19 (s4)

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Python 3 da biblioteca padrão, sem rede | `alcance.json` em JSON; testes com `unittest` |
| Technical | não editar `.agents/skills/sdd-nbc-review/` (F79 s2 em andamento) | AT-007 prova pelo lado de fora |
| Legal/Privacidade | dado do repositório privado não vai para o Open | AT-005 |
| Conteúdo | base que envelhece rápido | data-base no índice e no alcance (AT-006) |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `sdd/kb/rtc-legislacao/`, `sdd/kb/rtc-documentos-fiscais/`, `sdd/kb/_index.yaml`, `tests/test_f87_rtc_bases.py` | base mãe do Open, ao lado das `nbc-*` |
| **KB Domains** | nbc-quadro-geral | o formato de base normativa e o registro no índice seguem as `nbc-*`; as `rtc-*` nascem nesta fatia |
| **IaC Impact** | None | só arquivos de texto |
| **LLM Prompts** | false | nenhum prompt de produção; nenhuma chamada de modelo |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir` → PULAR |
| **Investigação** | N.A. — fatia só acrescenta arquivos novos; nada que já funciona muda | a s3 (disparo automático) terá `/sdd-investigar` |
| **Governança** | GOVERNANCA_REVIEW_SDD_RTC.md · 1 aplicadas · 0 recusadas · 0 adiadas | 2026-12-20 |
| **Segurança** | N.A. — fatia só copia base de lei e grava testes: sem login, rota pública, upload, IA nem banco; CPF/CNPJ já recusado pelo AT-005 | 2026-12-20 |
| **Desempenho** | N.A. — sem banco de dados: só arquivos de texto | 2026-12-20 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | o `validate_kb.py` do Open aceita as bases da plataforma (escritas no formato do Open v2.62.1) | ajuste de formato na cópia | [ ] (Build) |
| A-002 | `alcance.json` na raiz da base não é reprovado pelo `validate_kb.py` | mudar o lugar do arquivo | [ ] (Build) |
| A-003 | nenhuma ferramenta do Open conta os domínios de `sdd/kb/` como 9 fixos | ajuste do teste ou da ferramenta | [ ] (Build, suíte inteira) |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | origem, destino e lacuna (alcance) explícitos |
| Users | 2 | o aluno só recebe na s2 |
| Goals | 3 | MUST medíveis |
| Success | 3 | contagens fechadas |
| Scope | 3 | fora de escopo por fatia |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-20 | define-agent | Initial version (fatia s1 da F87) |
| 1.1 | 2026-12-20 | define-agent | governança: G04 aplicada (AT-008); AT-002 com a exceção do registro de captura; segurança e desempenho N.A. |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_SDD_RTC.md` (sem interface: UX review pulado — a fatia só grava base e
teste, nada que alguém veja numa tela)
