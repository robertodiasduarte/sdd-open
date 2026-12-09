# DESIGN: Assinatura das skills by RDD (F54)

> A receita da F51 aplicada ao `release.yml` do `skills-by-rdd`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_SKILLS_BY_RDD |
| **Date** | 2026-12-09 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_ASSINATURA_SKILLS_BY_RDD.md](./DEFINE_ASSINATURA_SKILLS_BY_RDD.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 tag v* → release.yml (job release: contents, id-token e attestations: write)
 checagens → zips → SHA256SUMS.txt → atestado → atestado.sigstore.json + NOTAS.md → Release
                                        └─ falhou ⇒ o job para, nenhuma Release
 aluno: README ou notas → gh attestation verify <skill>.zip --repo … --bundle atestado.sigstore.json
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `release.yml` | assina o `SHA256SUMS.txt` antes da Release | GitHub Actions, `actions/attest-build-provenance` v4.2.2 |
| `notas-assinatura.py` | escreve a versão curta, 1 comando por arquivo | Python stdlib |
| Seção do README | o texto completo da F51 | Markdown |

---

## Key Decisions

### Decision 1: A mesma receita da F51, sem mudança

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** a F51 provou a receita com a mesma `softprops/action-gh-release` v2.6.2 que o `skills-by-rdd` usa.
**Choice:** os passos do `release.yml` do Starter, com o nome do repositório trocado; permissão de escrita só no job.
**Rationale:** está no ar no Starter v1.6.0, e a conferência sem login passou.
**Alternatives Rejected:** 1. workflow reutilizável comum aos repositórios — rejeitada: o assinante passaria a ser outro workflow, para poupar 20 linhas.
**Consequences:** 2 cópias dos passos para manter · ganhamos uma receita já provada.

### Decision 2: O gerador de notas é cópia do arquivo do Starter

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o `skills-by-rdd` não é gerado pelo `sdd-open`.
**Choice:** copiar o `scripts/notas-assinatura.py` byte a byte; repositório e link vão por argumento.
**Rationale:** o workflow não depende de outro repositório na hora de publicar.
**Alternatives Rejected:** 1. baixar o script do `sdd-open` na publicação — rejeitada: código de fora rodando no job que assina.
**Consequences:** uma mudança no texto curto precisa ser copiada à mão · ganhamos uma publicação autossuficiente.

### Decision 3: O README chega à main junto com a 1ª Release assinada

| **Status** | Accepted | · | **Date** | 2026-12-09 |

**Context:** o texto diz que toda versão publicada sai assinada, e a v1.11.0 não tem atestado.
**Choice:** empurrar a tag `v1.12.0` logo depois do merge; se a Release falhar, consertar ou reverter o README.
**Rationale:** entre o merge e a Release, o aluno não acharia o `atestado.sigstore.json`.
**Alternatives Rejected:** 1. anexar um atestado à v1.11.0 — rejeitada: o atestado prova o que o workflow construiu, e aquela versão não foi construída com ele.
**Consequences:** poucos minutos com o texto à frente da Release · ganhamos texto e Release coerentes.

---

## File Manifest

Todos no repositório `skills-by-rdd`.

| # | File | Action | Purpose | Dependencies |
|---|------|--------|---------|--------------|
| 1 | `tests/test_assinatura.py` | Create | AT-001 a AT-004 | None |
| 2 | `scripts/notas-assinatura.py` | Create | notas curtas | None |
| 3 | `.github/workflows/release.yml` | Modify | atestado antes da Release, notas, testes | 1, 2 |
| 4 | `.github/workflows/ci.yml` | Modify | roda os testes | 1 |
| 5 | `README.md` | Modify | texto do aluno no lugar de "Verificar o download" | None |

**Total Files:** 5

---

## Landmines aplicáveis

Varredura rodada em 2026-12-09 (release.yml, workflow, README, attest, Release, unittest, softprops, GITHUB_TOKEN, tag).

| LM | Veredito | Como |
|----|----------|------|
| LM-001, LM-002 | ✔ tratado | o AT-002 planta 7 defeitos no workflow; os 9 testes nasceram vermelhos |
| LM-003 | ✔ tratado | tudo commitado antes da revisão externa |
| LM-058 | ✔ tratado | o Verify Gate exige o arquivo de teste (`test -f`) antes do `discover` |
| LM-009, LM-022, LM-038, LM-055, LM-068 | N.A. | sabotagem por `git checkout`, gerador e textos de skill: nada disso muda aqui |

---

## Code Patterns

### Pattern 1: O passo do atestado

```yaml
- name: Attest (antes da Release)
  id: attest
  uses: actions/attest-build-provenance@4d101475d8b20a2381f78447822ac1eab6504dd8 # v4.2.2
  with:
    subject-checksums: dist/SHA256SUMS.txt
```

Candidato a pattern: nenhum (o projeto não tem `layers:`).

---

## Segurança

1. **Segredos:** nenhum; o atestado usa o token OIDC do job.
2. **Tabelas:** N.A., sem banco.
3. **Credencial de integração:** o `GITHUB_TOKEN`, com escrita só no job `release`; o topo do workflow fica em `contents: read`.
4. **Cabeçalhos e CORS:** N.A., sem servidor.
5. **Itens aplicados no Define:** nenhum.

---

## Desempenho

N.A. — sem banco.

---

## Testing Strategy

| Test Type | Scope | Tools | Coverage Goal |
|-----------|-------|-------|---------------|
| Unit | AT-001 a AT-004 | `unittest`, com 7 mutantes do workflow | 1 classe por AT |
| Regressão | AT-005 | `publish-check.sh`, `heranca-check.py`, `package.sh` | os 3 saem 0 |
| Real | critérios de sucesso | `gh attestation verify` sem login nos 12 zips da Release, e 1 alterado | 12 passam, o alterado reprova |

**Sabotagens:** os mutantes do AT-002 estragam o workflow dentro do próprio teste. O `sabotagem.sh` não se aplica: ele copia este repositório, e o código está em outro.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-09 | design-agent | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ASSINATURA_SKILLS_BY_RDD.md`
