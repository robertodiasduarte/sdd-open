# DESIGN: Assinatura e versão à vista em toda skill (F66)

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_EM_TODA_SKILL |
| **Date** | 2026-12-13 |
| **Author** | design-agent (sessão autônoma) |
| **DEFINE** | `sdd/features/DEFINE_ASSINATURA_EM_TODA_SKILL.md` |
| **UX Review** | `sdd/reviews/UX_REVIEW_ASSINATURA_EM_TODA_SKILL.md` |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
skill (27)  ──"**Abertura.** rode bash sdd/bin/abertura.sh --skill <nome> --versao <X.Y.Z> [--inicio]"──┐
                                                                                                        ▼
                                                        sdd/bin/abertura.sh  (sempre exit 0, nunca pergunta)
                 ┌──────────────────────────────────────────────┼───────────────────────────────────────┐
                 ▼                                              ▼                                       ▼
   assinatura-frase.sh [--inicio | --curto]        última versão publicada                  cópia da skill
   (F55, lê sdd/open-instalado.txt)                cache do dia ──miss──► versao-nova.sh     .agents/skills/<nome>/SKILL.md
   linha 1: 🔏 curta / 🔏 F55 / ⚠️ F55             (fora do projeto)      --atual v0.0.0      × --versao → ⚠️ cópia
                                                    --curto (F22, sem mudança)
                                                   compara com versao: do registro → ⚠️ atraso
```

Plano B dentro da instrução da skill: sem `sdd/bin/abertura.sh`, com `sdd/bin/versao-nova.sh` → exit 10 vira linha.

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/abertura.sh` | monta as linhas da abertura | bash 3.2 |
| `sdd/bin/assinatura-frase.sh` | ganha `--curto` (forma curta do estado conferida) | bash 3.2 |
| `.agents/skills/*/SKILL.md` | a instrução `**Abertura.**` | Markdown |
| `scripts/gerar-starter.py` | tira a linha `**Abertura.**` do starter (o starter não tem `sdd/bin/`) | Python 3.9 |
| `tests/test_f66_abertura.py` | AT-001 a AT-010 | unittest |

---

## Key Decisions

### Decision 1: Compor os scripts que já existem, sem mudar o versao-nova.sh

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a consulta anônima e o desligamento são proteções da F22; a frase é da F55.
**Choice:** `abertura.sh` chama `assinatura-frase.sh` e `versao-nova.sh --atual v0.0.0 --curto` (a resposta é a maior
versão publicada, independente do projeto, o que torna o cache válido para qualquer projeto do computador).
**Rationale:** nenhuma linha de proteção é reescrita; o `versao-nova.sh` continua sendo quem decide se pode ir à rede.
**Alternatives Rejected:** 1. reescrever a consulta dentro do `abertura.sh` — rejeitada porque duplicaria a parte que
protege o anonimato · 2. mudar o `versao-nova.sh` para ter cache — rejeitada porque o doctor e a release dependem do
comportamento de hoje.
**Consequences:** o `abertura.sh` repete só a leitura do desligamento (variável e `open.check_updates`) para decidir
se lê o cache; a rede continua barrada pelo próprio `versao-nova.sh`.

### Decision 2: Cache do dia fora do projeto

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** 27 skills × 5 s de rede seria inaceitável.
**Choice:** arquivo `${SDD_OPEN_CACHE:-${XDG_CACHE_HOME:-$HOME/.cache}/sdd-open}/ultima-versao-<cksum do endereço>`
com uma linha `AAAA-MM-DD <epoch> <vX.Y.Z|falhou>`. Vale: versão na mesma data local; `falhou` por 3600 s, contados de um epoch que não está no futuro (relógio que volta ⇒ consulta de novo). Lido só se
casar `^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]+ (v[0-9]+\.[0-9]+\.[0-9]+|falhou)$`. Gravado com arquivo temporário e `mv`;
erro de escrita é ignorado.
**Rationale:** 1 consulta por dia; sem internet, 5 s por hora no máximo.
**Alternatives Rejected:** 1. cache no projeto — rejeitada porque sujaria o git do aluno · 2. sem cache de falha —
rejeitada porque sem internet cada skill pagaria 5 s.
**Consequences:** uma versão publicada no meio do dia aparece no dia seguinte (o doctor e a release consultam sempre).

### Decision 3: Uma linha no normal, uma por aviso

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** UX review, MUST de eficiência.
**Choice:** linha 1 sempre (🔏 curta, 🔏 da F55 com `--inicio`, ou ⚠️ da F55); linha de atraso só com versão maior
publicada; linha de cópia só com versão diferente. O sufixo da linha curta diz o estado da versão (`em dia`,
`versão nova: não deu para conferir agora`, `aviso de versão desligado`, ou nada quando há a linha de atraso).
**Rationale:** a falta da linha mostra que o agente pulou o script; o normal não vira ruído.
**Alternatives Rejected:** 1. 🔏 só no começo da frente (F55) — rejeitada porque o pedido da frente é a linha em toda skill.
**Consequences:** a SHOULD da F55 ("🔏 só no começo") muda: agora a forma curta aparece sempre.

### Decision 4: Cópia diferente: comparar com a skill do projeto

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o caso de origem rodou a sdd-roadmap 1.3.0.
**Choice:** com `--skill` em `^(sdd-[a-z0-9-]+|ux-review-builder)$` e `--versao` em `^[0-9]+\.[0-9]+\.[0-9]+$`, lê o
`version:` do frontmatter de `.agents/skills/<nome>/SKILL.md`; diferente ⇒ aviso. Conserto: `sync` se `.claude/skills`
ou `.cursor/skills` do projeto tem a skill com a versão carregada; senão, a `/sdd-checar-ambiente` (F25).
**Rationale:** a skill sabe a própria versão; o projeto sabe a dele; a F25 já cuida de cópias fora do projeto.
**Alternatives Rejected:** 1. varrer pastas pessoais — rejeitada porque a F25 faz e com autorização.
**Consequences:** projeto sem a skill em `.agents/skills/` não recebe aviso de cópia. O `sync` só gera `.claude/skills` e `.cursor/skills` (`bin/sdd-open.sh:771-772`); o Codex e o Gemini leem `.agents/skills/` direto.

### Decision 5: O starter não leva a linha

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** LM-035: texto que cita `sdd/bin/` derruba o lint do gerador do starter.
**Choice:** `gerar-starter.py` ganha `sem_abertura()`, que tira a linha que começa com `**Abertura.** ` (0 ou 1 vez) e
a linha vazia seguinte, como `sem_fluxo_encadeado()`. A troca da `sdd-brainstorm` que tirava o "Assinatura." sai.
**Rationale:** uma regra em vez de 16 trocas, e não quebra a cada subida de versão.
**Alternatives Rejected:** 1. uma troca por skill — rejeitada porque cada troca embute a versão.
**Consequences:** o starter global continua sem a linha (como hoje, sem a frase da F55).

### Decision 6: Todas as skills sobem de patch numa release

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** `check-versions --base` exige versão maior em skill mudada; LM-061 e LM-053.
**Choice:** 27 patches; o `manifest.json`/`evals/cases.json` de quem tem e os arquivos de modo de `modos.tsv` sobem junto;
`grep -rnF` de cada versão antiga em `tests/` antes do gate.
**Rationale:** o teste confere todas desde o primeiro dia.
**Alternatives Rejected:** 1. lotes — rejeitada porque o teste ficaria vermelho ou com exceção.
**Consequences:** diff largo, mas mecânico.

### Decision 7: Sem repetir o aviso de atraso na mesma resposta

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** UX SHOULD: a `sdd-new-session` (passo 6) e a `sdd-release` (pré-voo) também chamam o `versao-nova.sh`.
**Choice:** uma oração nos dois lugares: "se a abertura desta resposta já mostrou o aviso, não repita". A troca do
starter da `sdd-new-session` que cita o passo 6 é ajustada para o texto novo.
**Rationale:** o mesmo aviso duas vezes ensina a ignorar.
**Alternatives Rejected:** 1. tirar a chamada de lá — rejeitada porque projetos com skill nova e sem `abertura.sh` perderiam.
**Consequences:** nenhuma.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `sdd/bin/assinatura-frase.sh` | Modify | `--curto` | — |
| 2 | `sdd/bin/abertura.sh` | Create | a abertura | 1 |
| 3 | `.agents/skills/*/SKILL.md` (27) | Modify | instrução `**Abertura.**` e versão patch | 2 |
| 4 | `.agents/skills/*/manifest.json`, `evals/cases.json` (5 skills) | Modify | versão igual ao SKILL.md | 3 |
| 5 | `.agents/skills/sdd-{define,design,build}/web/MODO_WEB.md`, `sdd-release/references/MODO_INICIANTE.md` | Modify | linha de identificação com a versão nova (LM-053) | 3 |
| 6 | `.agents/skills/sdd-release/references/como-falar.md` | Modify | não repetir o aviso de atraso | 3 |
| 7 | `scripts/gerar-starter.py` | Modify | `sem_abertura()` | 3 |
| 8 | `scripts/starter/trocas/sdd-brainstorm.md`, `scripts/starter/trocas/sdd-new-session.md` | Modify | tirar a troca do "Assinatura."; passo 6 com o texto novo | 3, 7 |
| 9 | `tests/test_f66_abertura.py` | Create | AT-001 a AT-010 | 2, 3 |
| 10 | `MANIFEST.txt` | Modify | `sdd/bin/abertura.sh` e o teste novo (LM-037) | 2, 9 |
| 11 | `docs/pt-BR/guia-do-aluno.md`, `docs/upgrade.md`, `docs/pt-BR/upgrade.md`, `README.md`, `README.pt-BR.md` | Modify | descrever a linha e cada aviso | 2 |
| 12 | `tests/*` que fixam versões antigas | Modify | versões novas (LM-061) | 3 |

**Total Files:** 12

---

## Landmines aplicáveis

Varredura rodada em 2026-12-13 (`SKILL.md`, `version`, `cache`, `ls-remote`, `bash 3.2`, `date`, `starter`, `MANIFEST`, `sync`, `timeout`, `Git Bash`, `mktemp`).

| LM | Veredito | Como |
|---|---|---|
| LM-035 (texto com `sdd/bin/` no starter) | ✔ tratado | Decision 5, arquivos 7 e 8; `test_gerar_starter` antes do gate |
| LM-037 (arquivo novo sem MANIFEST) | ✔ tratado | arquivo 10, no mesmo commit |
| LM-038 (teto de 500 linhas) | ✔ tratado | a instrução troca a linha "Assinatura." onde existe; `test_conversa` antes do gate |
| LM-052 (`mktemp -d` sem molde no macOS) | ✔ tratado | `mktemp "${dir}/.ultima-versao.XXXXXX"` dentro da pasta do cache |
| LM-053 (versão de skill de modo) | ✔ tratado | arquivo 5 |
| LM-059 (emoji com `grep -E` no Git Bash) | ✔ tratado | o `abertura.sh` testa o 🔏 pela saída vazia ou não do `assinatura-frase.sh`, nunca casando emoji |
| LM-061 (testes fixam versão) | ✔ tratado | arquivo 12 |
| LM-001 / LM-002 (gate de fiação, baseline vermelho) | ✔ tratado | os testes rodam o script com fixtures dos dois lados; baseline em 57f54ae; sabotagens abaixo |
| LM-010, LM-012, LM-015, LM-022, LM-036, LM-039, LM-062, LM-077 | N.A. | OpenRouter, números longos, Python no pipe, gerador com tag, custo, papéis, links Markdown, `git add -f`: nada disso no diff |

---

## Contrato de aceite

Pulado: uma camada só (scripts de shell e texto de skill), revisada pela revisão adversarial do DESIGN.

---

## Agent Assignment Rationale

Build nesta sessão (pipeline autônomo).

---

## Code Patterns

### Pattern 1: A instrução nas skills

```text
**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-roadmap --versao 1.7.2` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.
```

A `sdd-brainstorm` acrescenta ` --inicio` ao comando; a `sdd-define`, "(com `--inicio` quando a frente não tem
`sdd/features/BRAINSTORM_{FEATURE}.md`)". candidato a pattern: skill.

### Pattern 2: Leitura do cache

```bash
linha="$(head -1 "${arq}" 2>/dev/null | tr -d '\r')"
case "${linha}" in *[!0-9a-z.\ -]*) linha="" ;; esac
d="${linha%% *}"; resto="${linha#* }"; ep="${resto%% *}"; val="${resto#* }"
# valida cada campo por padrão fixo antes de usar
```

### Pattern 3: Configuration Structure

`SDD_OPEN_CACHE` (pasta do cache; os testes usam), `SDD_OPEN_CHECK_UPDATES=0` e `open.check_updates: false` (F22),
`SDD_OPEN_REMOTO` (F22, testes).

---

## Data Flow

1. A skill roda o script com o próprio nome e versão.
2. O script lê o registro (pelo `assinatura-frase.sh`) e escreve a linha 1.
3. Desligado ⇒ sufixo "aviso de versão desligado"; senão, cache válido ⇒ usa; senão, `versao-nova.sh` e grava o cache.
4. Maior publicada > versão do registro ⇒ linha de atraso.
5. Versão da skill ≠ a do projeto ⇒ linha de cópia.

---

## Integration Points

| Sistema | Como | Falha |
|---|---|---|
| repositório público (GitHub) | `versao-nova.sh` (git ls-remote anônimo, 5 s) | "não deu para conferir agora" e cache de falha por 1 h |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| unit/integração | `abertura.sh` em projeto de mentira, com `HOME`, `SDD_OPEN_CACHE` e `SDD_OPEN_REMOTO` trocados | unittest | AT-002 a AT-008 |
| estrutura | as 27 skills × instrução, nome, versão, `--inicio` | unittest | AT-001 |
| docs | guia, README e upgrade (pt-BR e en) citam a linha; nada de "segur*", "garante" ou "prova" no texto novo | unittest | AT-009 |
| regressão | suítes da F55, F22, conversa, versões, docs, auditor; nota do auditor por skill contra a linha de base | unittest | AT-010 |
| contagem de rede | `git` de mentira no `PATH` que anota cada `ls-remote` e repassa ao git real | unittest | AT-007 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-007 | `sdd/bin/abertura.sh` | `if [ "${d}" = "${hoje}" ]` | `if false` | 2 consultas no mesmo dia |
| AT-006 | `sdd/bin/abertura.sh` | `DESLIGADA=1; fi` | `DESLIGADA=""; fi` | consulta com a checagem desligada |
| AT-004 | `sdd/bin/abertura.sh` | `[[ "$(chave "${proj}")" < "$(chave "${maior}")" ]]` | `false` | falta a linha de atraso |

---

## Error Handling

| Erro | Resposta |
|---|---|
| argumento desconhecido ou fora do formato | ignorado; segue sem o aviso de cópia |
| sem registro / registro corrompido | ⚠️ da F55; sem linha de atraso |
| cache ilegível ou fora do formato | ignorado; consulta de novo |
| cache não grava | ignorado |
| `assinatura-frase.sh` ou `versao-nova.sh` ausentes | a parte deles fica de fora |

---

## Configuration

Nenhum slot novo.

---

## Segurança

1. Segredos: nenhum.
2. Quem vê e quem muda: o cache é do usuário, fora do projeto; guarda só data, epoch e versão.
3. Credencial: nenhuma; a consulta é a anônima da F22.
4. Cabeçalhos e CORS: N.A., sem servidor.
5. Itens aplicados no Define: nenhum (Segurança N.A.); o script só repete valores em formato fixo.

---

## Desempenho

N.A. — sem banco.

---

## Observability

Nenhuma; a linha é a própria saída.

---

## Advisor Ledger

| Rodada | Nota | Status | Evidência |
|---|---|---|---|
| D1 | R1@claude: Decision 7 fora do escopo escrito | APLICADA | DEFINE 1.4 (Out of Scope e AT-010) · `sdd/reviews/LEDGER_REVISAO_ASSINATURA_EM_TODA_SKILL.md` |
| D1 | R2@claude: validar o `version:` lido | REBATIDA_EVIDENCIA | `sdd/bin/abertura.sh` (`versao_de`, só X.Y.Z) |
| D1 | N1 (auditor): skill ausente no projeto | REBATIDA_EVIDENCIA | `versao_de` devolve vazio; teste `test_skill_fora_do_projeto_nao_avisa` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-13 | design-agent | Versão inicial |
| 1.1 | 2026-12-13 | design-agent | 1ª tentativa da revisão do DESIGN (sem auditor): 2 aplicadas no DEFINE, 2 rebatidas com evidência, 1 aplicada no Status |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ASSINATURA_EM_TODA_SKILL.md`
