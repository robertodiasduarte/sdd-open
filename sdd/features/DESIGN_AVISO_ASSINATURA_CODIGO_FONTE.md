# DESIGN: AVISO_ASSINATURA_CODIGO_FONTE (F74)

> Uma biblioteca pequena responde "esta pasta é o código-fonte do SDD Open?"; a frase da assinatura e o `verificar`
> perguntam a ela só quando não há registro.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | AVISO_ASSINATURA_CODIGO_FONTE |
| **Date** | 2026-12-16 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md](./DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 skill ─▶ abertura.sh ─▶ assinatura-frase.sh ─┐ (só no caminho do ⚠️ "neste projeto", sem registro)
                                              ├─▶ lib/codigo-fonte.sh: eh_codigo_fonte <pasta>
 pessoa ─▶ sdd-open.sh verificar ─────────────┘        1. sinal de instalação? ⇒ não
                                                       2. arquivos da origem + VERSION com $Format
                                                       3. raiz de uma árvore do git
                                                       4. 1º commit do SDD Open é ancestral do HEAD
   sim ⇒ ℹ️ linha neutra · NÃO SE APLICA (20)           qualquer erro ⇒ não ⇒ ⚠️ de hoje
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/lib/codigo-fonte.sh` | a regra, num lugar só | bash 3.2 + git |
| `assinatura-frase.sh` | troca o ⚠️ pela linha neutra | bash |
| `sdd-open.sh verificar` | "não se aplica" | bash |

---

## Key Decisions

### Decision 1: O histórico do git decide, os arquivos só acompanham

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** todo arquivo da origem pode ser copiado para um projeto, inclusive o `VERSION` com `$Format` (I-11).

**Choice:** exigir que o 1º commit do SDD Open seja ancestral do `HEAD`, além dos arquivos na raiz.

**Rationale:** o identificador do commit é a impressão digital do conteúdo; copiar arquivos ou buscar objetos não o põe
no histórico do projeto. Os arquivos na raiz separam o código-fonte de um projeto que o juntou numa subpasta
(`git subtree`).

**Alternatives Rejected:**
1. Só arquivos - rejeitada porque a cópia da pasta cala o aviso
2. Endereço do remoto - rejeitada porque falha em fork e clone sem remoto, e um `git remote add` a engana

**Consequences:**
- clone raso continua com o ⚠️
- reescrever o histórico público pede trocar o identificador; o AT-001 acusa no CI

### Decision 2: Sinal de instalação vence

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** o `init` e o `upgrade --de` rodam num clone (I-05, I-07).

**Choice:** `sdd/open-instalado.txt` ou `sdd/config.yaml`, mesmo inválido ou atalho quebrado, faz a pasta ser projeto.

**Rationale:** é o lado seguro: na dúvida, o ⚠️.

**Alternatives Rejected:**
1. Ignorar o `config.yaml` - rejeitada porque um projeto começado em cima de um clone perderia o aviso

**Consequences:**
- quem rodar o `init` no código-fonte volta a ver o ⚠️ até apagar o que ele criou

### Decision 3: Linha neutra, e o `verificar` continua saindo 20

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-16 |

**Context:** o silêncio não se distingue de um script que falhou; e o código 0 do `verificar` quer dizer "conferido".

**Choice:** `ℹ️` na abertura; `RESULTADO: NÃO SE APLICA` com exit 20.

**Rationale:** nada foi conferido, então nada pode parecer conferido.

**Alternatives Rejected:**
1. Silêncio - rejeitada porque esconde falha
2. Exit novo - rejeitada porque muda o contrato sem ganho

**Consequences:**
- quem lê só o código não separa os dois casos; a palavra do resultado separa

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f74_codigo_fonte.py` | Create | AT-001 a AT-009, vermelho antes do código | (general) | None |
| 2 | `sdd/bin/lib/codigo-fonte.sh` | Create | `eh_codigo_fonte` | (general) | 1 |
| 3 | `sdd/bin/assinatura-frase.sh` | Modify | a linha neutra | (general) | 2 |
| 4 | `sdd/bin/abertura.sh` | Modify | só o comentário do cabeçalho: o caso novo | (general) | 3 |
| 5 | `bin/sdd-open.sh` | Modify | `verificar` no código-fonte | (general) | 2 |
| 6 | `docs/upgrade.md` | Modify | o caso do código-fonte | (general) | 3, 5 |
| 7 | `docs/pt-BR/upgrade.md` | Modify | o mesmo, em português | (general) | 3, 5 |
| 8 | `docs/cli-conventions.md` | Modify | `NÃO SE APLICA` e o exit 20 | (general) | 5 |
| 9 | `MANIFEST.txt` | Modify | a biblioteca e o teste | (general) | 1, 2 |

**Total Files:** 9

---

## Landmines aplicáveis

Varredura em 2026-12-16: git, bash, GIT_DIR, worktree, assinatura, MANIFEST, abertura, git archive, CRLF, Git Bash, clone.

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| Gate que só confere fiação | LM-001 | ✔ tratado | os testes executam a abertura nos dois lados e há sabotagem |
| Asserção sem baseline vermelho | LM-002 | ✔ tratado | AT-001, 002, 007, 008 e 009 vermelhos antes; AT-003 a 006 provados por sabotagem |
| Teste que só passa dentro de um git | LM-006 | ✔ tratado | sem o histórico, pula fora do CI e falha no CI |
| Número longo num SHA | LM-012 | ✔ tratado | o SHA não tem 11 dígitos seguidos; o publish-gate confere |
| Arquivo novo fora do MANIFEST | LM-037 | ✔ tratado | linha 9 do manifest |
| Suíte numa cópia do `git archive` | LM-050 | ✔ tratado | mesma saída da LM-006 |
| Emoji no grep do Git Bash | LM-059 | ✔ tratado | os scripts só imprimem o emoji |
| Sabotagem que desfaz com `git checkout` | LM-009 | N.A. | o `sabotagem.sh` usa cópia descartável |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando; documentação não é camada).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | todos | o repositório não tem agentes especializados |

---

## Code Patterns

candidato a pattern: nenhum (função única).

### Pattern 1: a regra

```bash
SDD_COMMIT_ORIGEM=4669ca4290890ca1a21ccfde1659179b9ffedab2

eh_codigo_fonte() (   # subshell: o cd e o unset não vazam para quem chama
  cd "${1:-.}" 2>/dev/null || exit 1
  for f in sdd/open-instalado.txt sdd/config.yaml; do
    if [ -e "${f}" ] || [ -L "${f}" ]; then exit 1; fi
  done
  for f in MANIFEST.txt VERSION bin/sdd-open.sh scripts/publish-gate.sh; do [ -f "${f}" ] || exit 1; done
  v=""; IFS= read -r v < VERSION || :
  case "${v}" in '$Format:'*) ;; *) exit 1 ;; esac
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES \
        GIT_INDEX_FILE GIT_NAMESPACE GIT_SHALLOW_FILE GIT_REPLACE_REF_BASE
  export GIT_NO_REPLACE_OBJECTS=1
  export GIT_GRAFT_FILE=/dev/null
  [ "$(git rev-parse --is-inside-work-tree --show-cdup 2>/dev/null)" = true ] || exit 1
  git merge-base --is-ancestor "${SDD_COMMIT_ORIGEM}" HEAD >/dev/null 2>&1
)
```

### Pattern 2: quem chama

```bash
if [ ! -e "${reg}" ] && [ -f "${LIB}" ] && . "${LIB}" 2>/dev/null && eh_codigo_fonte "${RAIZ}"; then …neutra…; fi
```

---

## Data Flow

```text
1. A skill roda a abertura
2. A frase lê o registro: existe e foi conferido ⇒ como hoje
3. Sem registro ⇒ pergunta a eh_codigo_fonte
4. Sim ⇒ linha neutra; não, ou biblioteca ausente ⇒ o ⚠️ de hoje
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| git local | linha de comando, só leitura | nenhuma |

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-009, num clone real e num projeto real do `init` | `tests/test_f74_codigo_fonte.py` | unittest | todos |
| Regressão | AT-010 | `test_f55*`, `test_f66*`, `test_f22_versao.py` | unittest | sem mudança |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-004` | `sdd/bin/lib/codigo-fonte.sh` | `git merge-base --is-ancestor "${SDD_COMMIT_ORIGEM}" HEAD >/dev/null 2>&1` | `true` | a cópia da pasta noutro repositório perde o ⚠️ |
| `AT-005` | `sdd/bin/lib/codigo-fonte.sh` | `for f in sdd/open-instalado.txt sdd/config.yaml; do` | `for f in nada; do` | o clone com `init` perde o ⚠️ |
| `AT-004` | `sdd/bin/lib/codigo-fonte.sh` | `export GIT_NO_LAZY_FETCH=1 GIT_ALLOW_PROTOCOL=nenhum` | `:` | a regra vai à rede em clone raso e parcial |
| `AT-006` | `sdd/bin/lib/codigo-fonte.sh` | `export GIT_GRAFT_FILE=/dev/null` | `:` | o histórico fingido pelo `.git/info/grafts` cala o ⚠️ |
| `AT-006` | `sdd/bin/lib/codigo-fonte.sh` | `export GIT_NO_REPLACE_OBJECTS=1` | `:` | o histórico fingido por `git replace` cala o ⚠️ |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| git ausente, pasta sem permissão, repositório de outro dono | não é código-fonte ⇒ ⚠️ | No |
| biblioteca ausente (projeto instalado antes) | o comportamento de hoje | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| nenhuma | — | — | não há opção para calar o aviso |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — nenhum segredo
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco
3. **Credencial de cada agente ou integração:** N.A. — só o git local
4. **Cabeçalhos e CORS do host:** N.A. — sem servidor
5. **Itens aplicados no Define:** nenhum. Limite aceito: quem edita os scripts ou junta os dois históricos de propósito
   consegue a linha neutra; ela não afirma conferência, e a prova continua sendo o `verificar` do pacote publicado

---

## Desempenho

- N.A. — sem banco. A pergunta ao git levou 16 ms, só no caminho sem registro

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | nenhum: a linha impressa é o resultado |

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.2 | 2026-12-16 | design-agent | a regra não busca objeto no remoto (achado C2-A1 do avaliador) |
| 1.1 | 2026-12-16 | design-agent | ignora o `.git/info/grafts` (achado A1 do avaliador) |
| 1.0 | 2026-12-16 | design-agent | Initial version |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_AVISO_ASSINATURA_CODIGO_FONTE.md`
