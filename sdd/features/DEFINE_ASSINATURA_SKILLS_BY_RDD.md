# DEFINE: Assinatura das skills by RDD (F54)

> Cada Release do `skills-by-rdd` sai com o atestado de origem, e o aluno confere a skill com o mesmo comando e o mesmo texto da F51.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS_BY_RDD |
| **Date** | 2026-12-09 |
| **Author** | Roberto Dias Duarte (define-agent) |
| **Status** | Ready for Design |
| **Clarity Score** | 15/15 |

---

## Problem Statement

A Release do `skills-by-rdd` publica só o `SHA256SUMS.txt`, que detecta download corrompido e não prova quem publicou: quem troca um zip troca a lista junto. O aluno que recebe uma skill by RDD por um colega ou por um grupo não tem como saber se ela é a publicada.

---

## Target Users

| User | Role | Pain Point |
|------|------|------------|
| Aluno que baixa uma skill by RDD | sobe o zip no Claude ou no ChatGPT, em geral sem terminal | não tem como confirmar que o zip é o publicado |
| Roberto (quem publica) | empurra a tag `v*` no `skills-by-rdd` | uma Release trocada depois de publicada não seria notada |

---

## Goals

| Priority | Goal |
|----------|------|
| **MUST** | O `release.yml` do `skills-by-rdd` cria o atestado sobre o `dist/SHA256SUMS.txt` antes da Release e publica o `atestado.sigstore.json` junto. |
| **MUST** | O README traz o texto completo da F51, e as notas de cada Release trazem a versão curta, gerada, com um comando por arquivo. |
| **MUST** | A Release imutável fica ligada no `skills-by-rdd`, depois do OK do Roberto. |
| **SHOULD** | Os testes desta frente rodam no CI do `skills-by-rdd` e antes de cada Release. |

---

## Success Criteria

- [ ] Na 1ª Release depois desta frente, 100% dos zips do `SHA256SUMS.txt` passam no `gh attestation verify` com `--bundle`, sem login.
- [ ] Um zip dessa Release alterado em 1 byte reprova (saída diferente de 0).
- [ ] 0 Releases sem atestado: com o passo do atestado falhando, o job termina sem criar a Release.

---

## Acceptance Tests

| ID | Padrão | Critério (EARS) | Gate (`kind`) |
|----|--------|-----------------|---------------|
| AT-001 | Event-driven | **When** uma tag `v*` dispara o `release.yml`, the workflow **shall** criar o atestado sobre `dist/SHA256SUMS.txt` num passo anterior ao da `softprops/action-gh-release`, no job com `contents: write`, `id-token: write` e `attestations: write`, e publicar `atestado.sigstore.json` junto com os zips e o `SHA256SUMS.txt`. | test |
| AT-002 | Unwanted | **If** o passo do atestado falhar, **then** the workflow **shall** terminar sem criar a Release: nem o atestado nem os passos seguintes têm `continue-on-error`, `always()` ou `failure()`. | test (negativo, com mutantes) |
| AT-003 | Event-driven | **When** a Release é criada, the workflow **shall** publicar notas com 1 comando de conferência por linha do `SHA256SUMS.txt`, a resposta esperada, os 3 falsos alarmes e o link para a seção do README, antes das notas automáticas do GitHub. | test |
| AT-004 | Ubiquitous | The README **shall** trazer, nesta ordem, o que é a assinatura, por que importa e como conferir, com o comando de uma skill que existe no repositório, a resposta esperada, os falsos alarmes, o limite do hash e a frase de que a assinatura não prova que a skill é segura, sem prometer segurança. | test |
| AT-005 | Non-regression | The `skills-by-rdd` **shall continue to** passar nas checagens do CI de hoje (conteúdo, validadores, herança) e gerar um zip por pasta de `skills/`. | test |

**Padrões considerados:** While — N.A., nenhum passo depende de estado. If/Then — AT-002. Where — N.A., não há chave de configuração: todo `release.yml` assina.

---

## Clarifications

### Session 2026-12-09

- [x] (1-escopo) Receita, texto e limites → os da F51, por decisão da ficha F54; não foram reabertos
- [x] (3-UX) `/sdd-ux-review` → pulada: o texto é o aprovado em `sdd/archive/ASSINATURA_SKILLS/UX_REVIEW_ASSINATURA_SKILLS.md`, com o nome da skill e do repositório trocados
- [x] (3-UX) A frase final do Starter ("Cada skill também declara a autoria no próprio `SKILL.md`, campo `metadata.author`") → fica fora: 2 das 12 skills by RDD não têm o campo, e a frase seria falsa aqui
- [x] (9-conclusão) A Release imutável → ligada só com o OK do Roberto; os testes não dependem dela

### Governança

- [x] (governança) N.A. — só acrescenta o atestado de origem, as notas e o texto de conferência à Release de um repositório público

---

## Verify Gate

```yaml
verify_gate:
  kind: test
  cmd: "cd ${SKILLS_BY_RDD:-$HOME/rdd-worktrees/skills-by-rdd-f54-assinatura} && test -f tests/test_assinatura.py && python3 -B -m unittest discover -s tests && bash scripts/publish-check.sh && python3 scripts/heranca-check.py && bash scripts/package.sh"
  pass_when: "exit 0"
  threshold: "—"
  manual_fallback: "—"
```

Cobertura: AT-001 a AT-004 em `tests/test_assinatura.py` do `skills-by-rdd`, uma classe por AT (vermelhos contra `b774eeb`: `sdd/reports/evidence/ASSINATURA_SKILLS_BY_RDD/AT-00n.antes.log`); AT-005 nos 3 scripts seguintes. `SKILLS_BY_RDD` aponta para outro clone do repositório.

---

## Out of Scope

- Reassinar as Releases já publicadas (até a v1.11.0).
- Trocar a versão da `softprops/action-gh-release`.
- O `npx skills add`, que lê a branch e não passa pela Release.
- Acrescentar `metadata.author` às 2 skills que não o têm.
- Ligar a Release imutável no `sdd-starter` (pendência da F51, com OK próprio).

---

## Constraints

| Type | Constraint | Impact |
|------|------------|--------|
| Process | Os workflows do `skills-by-rdd` são próprios dele | a mudança é feita lá, num PR; este repositório guarda só os documentos da frente |
| Process | Publicar e ligar a Release imutável pedem OK do Roberto | o Build para antes dos dois |
| Technical | Actions fixadas por commit | o atestado usa o pino provado na F51 (v4.2.2) |

---

## Technical Context

| Aspect | Value | Notes |
|--------|-------|-------|
| **Deployment Location** | no `skills-by-rdd`: `.github/workflows/release.yml`, `.github/workflows/ci.yml`, `scripts/notas-assinatura.py`, `README.md`, `tests/test_assinatura.py` | o `notas-assinatura.py` é cópia do que o Starter usa |
| **KB Domains** | nenhum | o projeto não tem `sdd/kb/` |
| **IaC Impact** | Modify existing | 1 workflow de release e a configuração de Release imutável |
| **LLM Prompts** | false | nenhum prompt em produção; "skill" aqui é o arquivo publicado |
| **CONTEXTO de domínio** | nenhum (pulado: o projeto não tem `sdd/patterns/dominio.md`) | — |
| **Investigação** | N.A. — a investigação é a da F51 (`sdd/investigacoes/F51.md`, seção 10) | conferida em 2026-12-09 |
| **Governança** | N.A. — só acrescenta o atestado de origem, as notas e o texto de conferência à Release de um repositório público | revisor fresco, 2026-12-09 |
| **Segurança** | N.A. — sem login, rota, banco, envio de arquivo por terceiros nem chave guardada; a frente só acrescenta uma assinatura à publicação | 2026-12-09 |
| **Desempenho** | N.A. — sem banco: nenhuma tabela, migration ou consulta | 2026-12-09 |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|----|------------|------------------|------------|
| A-001 | A receita da F51 funciona igual no `skills-by-rdd` (repositório público, mesma action de Release) | a 1ª Release falharia no atestado, sem publicar nada | [ ] prova-se na 1ª Release real |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---------|-------------|-------|
| Problem | 3 | o mesmo da F51, em outro repositório |
| Users | 3 | 2 públicos |
| Goals | 3 | as 3 funções da ficha |
| Success | 3 | números em cada critério |
| Scope | 3 | receita provada, um repositório |
| **Total** | **15/15** | |

---

## Open Questions

Nenhuma.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | define-agent | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-design sdd/features/DEFINE_ASSINATURA_SKILLS_BY_RDD.md`
