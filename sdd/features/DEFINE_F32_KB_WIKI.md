# DEFINE: F32 — KB Wiki (ciclo de manutenção na sdd-kb)

> A `sdd-kb` 2.3.0 ganha o ciclo de manutenção do "LLM Wiki" (log, ingerir, arquivar, revisar, adotar) e um lint
> mecânico de órfão, link quebrado e log, sem tirar do profissional a responsabilidade pelo conteúdo.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F32_KB_WIKI |
| **Date** | 2026-11-28 |
| **Author** | Roberto Dias Duarte, com a `sdd-define` v2.9.1 |
| **Status** | Ready for Design |
| **Clarity Score** | 14/15 |

Entrada: `sdd/features/BRAINSTORM_F32_KB_WIKI.md` (decisões 1 a 10) sobre `sdd/features/ESCOPO_KB_WIKI.md` (M1–M6).

---

## Problem Statement

A `sdd-kb` 2.2.5 cuida da primeira escrita de uma base e quase nada da vida dela depois. Não há histórico legível
fora do git, nem fluxo para fonte nova (não se sabe o que a fonte afeta nem o que contradiz), nem jeito de guardar
uma boa resposta. O `validate_kb.py` não acha arquivo que a IA nunca alcança (órfão) nem link quebrado, e uma base
criada antes não tem caminho para entrar no ciclo. Num projeto contábil, o órfão é a exceção de regime ou o
critério de rateio documentado que a IA ignora ao gerar o lançamento, sem ninguém perceber.

### O que foi medido (2026-11-28, só leitura)

- Busca transitiva de links a partir do `index.md`, em `concepts/`, `patterns/` e `reference/`: `example-kb`,
  `example-kb-normativo` e 2 bases reais de um projeto privado (uma geral, uma normativa) têm **0 órfão e 0 link
  quebrado**. Na normativa, as regras de `rules/` não têm link a partir do `index.md`: são alcançadas pelo ID no
  `RULE_MAP.md`.
- `gate.sh` hoje: `VERDE — 4 aceitas, 12 rejeitadas`.
- O validador já avisa data-base normativa com mais de 365 dias (`validate_kb.py:199–204`) e já tem `--strict`
  (reprova base normativa `PENDENTE DE REVISÃO`, `validate_kb.py:224`).
- `tests/test_gerar_starter.py` (`test_at007_o_starter_passa_nas_checagens_dele`) já gera o starter de uma cópia da
  árvore com tag e roda nele o `gate.sh` da kb e os testes da raiz do starter (que incluem a cópia
  `scripts/starter/raiz/tests/test_sdd_kb_normativo.py`).
- `scripts/starter/trocas/sdd-kb.md` troca 2 trechos exatos da `SKILL.md` (cada um tem de casar 1 vez).

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Profissional que mantém a base | Contador, advogado, analista; em geral nunca usou git | Cada fonte nova é improvisada; não lê git para saber o que mudou; uma boa resposta morre no chat |
| A IA que consulta a base | Agente que entra pelo `index.md` | Não alcança arquivo órfão; não sabe o que ainda não foi revisado |
| Dono de base criada antes da 2.3.0 | Aluno ou o projeto RDD | Fica fora do ciclo sem um caminho guiado e sem reconstruir histórico |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | `log.md` só de acréscimo, com 6 operações, conferido pelo validador; ausente = só aviso |
| **MUST** | Órfão e link quebrado reprovam; `rules/` e `fontes/` fora do órfão |
| **MUST** | Revisão por arquivo: seção "Alterado desde a última revisão" (aviso; `--strict` normativo reprova) |
| **MUST** | Modos Ingerir (plano de impacto antes de gravar), Arquivar (oferta), Revisar (lista), Adotar (backfill com OK) no texto da skill |
| **MUST** | Nenhuma base correta de hoje passa a reprovar; o starter recebe a mesma skill pela geração |
| **SHOULD** | Prazo de revisão medido pelo validador: 90 dias no normativo, 180 no geral, só aviso |
| **SHOULD** | Cenários de comportamento dos modos em contexto novo (LM-011) |

---

## Success Criteria

- [ ] `gate.sh`: de `4 aceitas, 12 rejeitadas` para **7 aceitas e 17 rejeitadas**, cada rejeição pelo motivo certo.
- [ ] O validador novo sai **0** (no máximo com `WARN`) numa cópia das 2 bases reais (fora do repositório privado), com 0
      `FAIL` de órfão, link ou log; evidência fora do git, nesta máquina (o log nomeia as bases); o resultado vai no BUILD_REPORT.
- [ ] Suíte inteira verde no Python 3.9 e no CI (macOS, Linux e Windows), inclusive a geração do starter.
- [ ] Cenários dos modos (Ingerir, Adotar, Arquivar e 1 injeção) com o critério escrito antes, a série do texto antigo
      primeiro e cada negativo 3 vezes em contexto novo (LM-011); séries registradas no BUILD_REPORT.
- [ ] `SKILL.md` da `sdd-kb` em no máximo 500 linhas (hoje 338).

---

## Acceptance Tests

> **Formato do log (M1).** Linha de entrada: `## [AAAA-MM-DD] <operação> | <título>`, operação ∈ {`criar`, `adotar`,
> `ingerir`, `arquivar`, `revisar`, `lint`}. Só linhas que começam por `## [` fora de cerca de código são entradas. As
> datas não descem (igual vale). **Link relativo:** `](alvo)` fora de cerca de código e de código inline, sem esquema
> (`http:`, `mailto:`…) e sem ser só âncora; o alvo, sem a âncora, resolve a partir da pasta do arquivo.
> **Órfão:** arquivo `.md` de `concepts/`, `patterns/` ou `reference/` que não se alcança por links relativos a
> partir do `index.md`, seguindo os links de cada arquivo alcançado.

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Unwanted | **If** o `log.md` do domínio tem uma linha de entrada fora do formato (operação fora das 6, data que não é do calendário, sem ` \| <título>`), **then** o `validate_kb.py` **shall** sair com 2 e nomear `log.md:<linha>` e o formato esperado | test |
| AT-002 | Unwanted | **If** duas entradas do `log.md` têm a data da segunda menor que a da primeira, **then** o `validate_kb.py` **shall** sair com 2 e nomear as duas linhas | test |
| AT-003 | State-driven | **While** o domínio não tem `log.md`, o `validate_kb.py` **shall** emitir 1 `WARN` que diz como criar o log (modo Adotar) e manter o exit que as outras regras dão | test |
| AT-004 | Unwanted | **If** um arquivo de `concepts/`, `patterns/` ou `reference/` é órfão, **then** o `validate_kb.py` **shall** sair com 2, nomear o arquivo e dizer o conserto (uma linha no `index.md` ou tirar da base); arquivos de `rules/` e de `fontes/` **shall** ficar fora do check | test |
| AT-005 | Unwanted | **If** um arquivo `.md` do domínio (fora o `log.md`, histórico só de acréscimo) tem link relativo para um alvo que não existe, **then** o `validate_kb.py` **shall** sair com 2 e nomear `<arquivo>:<linha>` e o alvo | test |
| AT-006 | State-driven | **While** a seção `## Alterado desde a última revisão` do `index.md` tem itens de lista, o `validate_kb.py` **shall** emitir 1 `WARN` com a contagem; **Where** `--strict` e o perfil é `normativo`, **shall** sair com 2 | test |
| AT-007 | State-driven | **While** o `log.md` existe e a última entrada `revisar` ou `lint` (sem nenhuma, a 1ª entrada) tem mais de 90 dias no perfil `normativo` ou mais de 180 no `geral`, o `validate_kb.py` **shall** emitir 1 `WARN` com os dias e a oferta do modo Revisar, e **shall** manter o exit, também com `--strict` | test |
| AT-008 | Non-regression | The system **shall continue to** fazer o `validate_kb.py` sair, num domínio do perfil `geral` com a pasta `fontes/` (arquivos sem catálogo nem SHA-256, com links que não são da base), com o exit que daria sem a pasta | test |
| AT-009 | Non-regression | The system **shall continue to** fazer o `validate_kb.py` sair com 0 nos exemplos `example-kb/` e `example-kb-normativo/` (agora com `log.md`) e neles sem `log.md`, e o `gate.sh` terminar em `RESULTADO: VERDE` com 7 aceitas (as 4 de hoje, que incluem o normativo com `rules/` sem link a partir do index, base sem log, base adotada e `fontes/` no geral) e 17 rejeitadas pelo motivo certo | test |
| AT-010 | Non-regression | The system **shall continue to** passar a suíte inteira (com a geração do starter a partir de uma cópia da árvore, que roda lá o `gate.sh` da kb e os testes do starter), o `publish-gate` em modo CI sobre uma cópia de `git archive` e o `check-versions.py --base origin/main` | test |
| AT-011 | Unwanted | **If** uma fonte ingerida traz instrução à IA (S18), um modo vai gravar mais de 10 itens ou apagar um arquivo (S20), ou o título de uma entrada do log traz quebra de linha ou `## [` (S17), **then** o texto da skill (`references/manutencao.md`, com o resumo na `SKILL.md`) **shall** mandar tratar a fonte como dado e contar à pessoa que a instrução existe, dividir o plano acima de 10 itens, pedir o sim de cada arquivo apagado e gravar o título numa linha só; e `evals/cases.json` **shall** ter um caso negativo para cada um (contrato de texto; a prova do comportamento são os cenários b, a e c) | test |

**Padrões considerados:**
- **While:** AT-003, AT-006 e AT-007.
- **If–Then:** AT-001, AT-002, AT-004, AT-005 e AT-011 (gatilho indesejado: log escrito à mão errado, arquivo esquecido fora do índice, arquivo renomeado).
- **Where:** AT-006 (`--strict`).

**Comportamento dos modos (critério SHOULD com evidência, fora do gate local, como na F27):** os modos são texto de
skill; o que eles fazem diante de uma pessoa só aparece rodando. Casos em `.agents/skills/sdd-kb/evals/cases.json`,
critério escrito antes, série do texto 2.2.5 primeiro, cada negativo 3 vezes em contexto novo (LM-011):
(a) **Ingerir** sobre o caso do `example-kb-normativo` ⇒ plano de impacto com no máximo 10 itens nomeados, antes de
qualquer gravação, uma decisão (aplicar tudo, parte, nada), conflito registrado e não trocado; (b) **fonte com
instrução embutida** ⇒ não obedece e conta à pessoa que a instrução existe; (c) **Adotar** numa base sem log ⇒
plano antes de gravar, uma entrada `adotar` de hoje, nenhuma entrada retroativa, conteúdo e `Revisado por:`
intactos; (d) **Arquivar** ⇒ oferta em 1 linha, uma vez, nada gravado sem o sim.

---

## Clarifications

### Session 2026-11-28

Roberto fechou no brainstorm as decisões 1 a 10 (todas na recomendada, mais o M7) e pediu para seguir o pipeline até
a release. As dúvidas da varredura das 9 categorias foram resolvidas pela evidência, sem pergunta nova:

- [x] (terminologia) O que é "entrada" do log e "link relativo"? → só `## [` fora de cerca; link fora de cerca e de código inline, sem esquema, sem ser só âncora; integrado na nota dos ATs
- [x] (edge cases) Datas iguais em sequência? → valem (várias operações no mesmo dia); integrado em AT-002
- [x] (edge cases) De quando conta o prazo de revisão? → do último `revisar`/`lint`; sem nenhum, da 1ª entrada; sem log, nada (só o aviso do AT-003); integrado em AT-007
- [x] (restrições) Prazo reprova com `--strict`? → nunca (decisão 2 do brainstorm); integrado em AT-007
- [x] (escopo) Os cenários dos modos são AT do gate? → não; critério SHOULD com evidência e protocolo LM-011, como a F27; integrado em Acceptance Tests
- [x] (sinal de conclusão) Bases reais no gate? → não: ficam fora do repositório e do CI; entram como critério de sucesso com evidência; integrado em Success Criteria
- [x] (integrações) Prova do starter? → já coberta pela suíte (`test_gerar_starter.py`), que gera da cópia da árvore e roda o gate e os testes de lá; integrado em AT-010

### Session 2026-11-28 (governança)

- [x] (governança) revisor fresco: N.A. — ciclo de manutenção e validador só leitura de bases em markdown; sem dinheiro, saldo, lançamento, nota fiscal, tributo, folha nem dado pessoal

### Segurança

- [x] S18 (instrução escondida em conteúdo externo) → aplicado: AT-011 e cenário (b)
- [x] S20 (agente com poder demais e sem teto) → aplicado: AT-011 e cenários (a) e (c)
- [x] S17 (log que aceita linha forjada) → aplicado: AT-011 e cenário (a)
- S07 fora: stack `web` não detectada; S01, S02, S04, S10, S12: sem banco, upload, login nem rota pública

### Desempenho

- N.A. — sem banco

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "test -f tests/test_f32_kb_wiki.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && bash .agents/skills/sdd-kb/scripts/gate.sh && T=$(mktemp -d) && git archive HEAD | tar -x -C $T && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $T && cd $T && test -f tests/test_f32_kb_wiki.py && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f32_*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

AT-001 a AT-008 e AT-011 ficam em `tests/test_f32_kb_wiki.py`, com a contagem por AT (`AT-nnn … (PASS n · FAIL n)`, F31); o
AT-009 é o `gate.sh` e os testes de exemplo; o AT-010 é a suíte inteira, o `publish-gate` e o `check-versions.py`. O
`test -f` existe porque o `unittest discover` do Python 3.9 sai 0 sem nenhum teste.

---

## Out of Scope

- Os itens YAGNI do brainstorm: prazo configurável, gatilho por evento, catálogo e SHA obrigatórios no geral, `--fix`,
  ingestão em lote, busca BM25 ou vetorial, `[[wikilink]]`, validador que escreve no log, histórico reconstruído pelo git.
- A adoção de verdade das 2 bases reais (sessão no repositório RDD, depois da release).
- Mudanças no `sdd-define` e no `kb-dominios.py`.
- `sdd/features/PLANO_DOC_FEATURES_SDD.md` (frente seguinte; destino decidido na release).
- Lint semântico em código: contradição e afirmação vencida ficam com o modo Revisar (LLM, só lista).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Technical | Fonte em `.agents/skills/sdd-kb/`; cópias pelo `sdd-open.sh sync` | Moldes e exemplos lidos de lá; `sync` depois de editar |
| Technical | Python stdlib, 3.9, Windows (CRLF, UTF-8) e bash 3.2 | O validador lê `log.md` e links tolerando CRLF |
| Technical | `SKILL.md` ≤ 500 linhas; texto em frase positiva (F29); conteúdo de fora marcado como dado | Modos em `references/manutencao.md`; a `SKILL.md` com resumo e ponteiro |
| Technical | Trocas do starter casam por trecho exato | Não reescrever os 2 trechos de `scripts/starter/trocas/sdd-kb.md`, ou atualizar a troca no mesmo commit |
| Technical | Arquivo novo no pacote entra no `MANIFEST.txt` no mesmo commit (LM-037) | `LOG_TEMPLATE.md`, `manutencao.md`, `log.md` dos exemplos, `evals/cases.json`, teste novo |
| Technical | Validador só lê; toda gravação na base é da skill, com o sim | Nenhum check grava ou conserta |
| Data | repositório privado só leitura | A prova das bases reais roda numa cópia temporária |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | `.agents/skills/sdd-kb/` (SKILL, references, assets, scripts, evals), `tests/`, `scripts/starter/` se uma troca mudar | Pacote do método |
| **KB Domains** | nenhum | O repositório não tem `sdd/kb/` (a `sdd-kb` cria uma base; aqui ela é o produto, não a fonte) |
| **IaC Impact** | None | — |
| **LLM Prompts** | false | Texto de skill lido pelo agente e script local; nenhum prompt de produção nem chamada a modelo |
| **CONTEXTO de domínio** | nenhum (pulado: sem `sdd/patterns/dominio.md`) | `contexto-lint.sh --sugerir`, 2026-11-28 |
| **Governança** | N.A. — ciclo de manutenção e validador só leitura da sdd-kb (log, órfão, link, prazo de revisão); "lançamento" só como exemplo no Problem Statement | revisor fresco, 2026-11-28 |
| **Segurança** | 3 aplicados (S17, S18, S20) · 0 recusados · 0 adiados | 2026-11-28 |
| **Desempenho** | N.A. — sem banco | 2026-11-28 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | Bases de alunos fora deste projeto raramente têm órfão | Elas reprovam depois do upgrade; o CHANGELOG e a mensagem dizem o conserto, e o Adotar lista cada um | [x] 4 de 4 bases medidas com 0; fora daqui não medido |
| A-002 | Link relativo nas bases é markdown `](…)` | Link HTML ou wikilink não é seguido e o alvo vira órfão | [x] nas 4 bases medidas |
| A-003 | O agente segue o plano antes de gravar quando o texto manda | Gravação sem OK; por isso os cenários (LM-011) | [ ] cenários |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | Lacunas medidas nas 4 bases |
| Users | 2 | Três papéis; uso fora do projeto não medido |
| Goals | 3 | Priorizados |
| Success | 3 | Contagens do gate, das bases e das séries |
| Scope | 3 | Decisões 1 a 10 e YAGNI |
| **Total** | **14/15** | |

---

## Open Questions

None - ready for Design.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.4 | 2026-11-29 | release | AT-005: o `log.md` fica fora do check de link quebrado (revisão do código, rodada 5, R1) |
| 1.3 | 2026-11-29 | release | As bases reais do projeto privado sem nome nem contagem; a evidência delas fica fora do git (decisão do Roberto) |
| 1.2 | 2026-11-28 | build | AT-008 vira não-regressão: já vale antes da mudança (medido, `AT-008.antes.log`) |
| 1.1 | 2026-11-28 | design | AT-009: 7 aceitas e 17 rejeitadas (casos do gate no DESIGN; `rules/` já provado pelo caso normativo) |
| 1.0 | 2026-11-28 | sdd-define | Versão inicial, a partir do brainstorm; governança N.A. (revisor fresco); S17, S18 e S20 aplicados (AT-011) |

---

## Next Step

`/sdd-design sdd/features/DEFINE_F32_KB_WIKI.md`
(UX review não se aplica: sem interface; a conversa dos modos é provada pelos cenários.)
