# DESIGN: F38 — Ficha da frente, prioridade e esforço na fila

> Spec técnica do `DEFINE_F38_FICHA_DA_FRENTE.md`. Leitor (`roadmap.sh`) e gravador (`roadmap-gravar.sh`) ganham as
> chaves `prioridade` e `esforco` e a ficha `sdd/frentes/<ID>.md`; o JSON ganha 3 campos opcionais; as skills
> `sdd-roadmap` e `sdd-new-session` usam a ficha.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F38_FICHA_DA_FRENTE |
| **Date** | 2026-12-02 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F38_FICHA_DA_FRENTE.md](./DEFINE_F38_FICHA_DA_FRENTE.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sdd-roadmap (Incluir) ──► ficha em arquivo temporário ──► roadmap-gravar.sh incluir … --ficha <arq> [--push]
                                                                 │  valida a fila: roadmap.sh lint --so-fila --fila
                                                                 │  valida a ficha: roadmap.sh ficha --checar <arq>
                                                                 ▼
                                    1 commit (índice temporário) em origin/<padrão>:
                                    sdd/ROADMAP.md  +  sdd/frentes/<ID>.md
                                                                 │
 roadmap.sh estado|quadro [--json] ◄─────────────────────────────┘ lê fila e fichas da padrão (git show / ls-tree)
     └─ JSON por frente: prioridade · esforco · ficha{objetivo, beneficios, funcoes} (≤600 cada)
 sdd-new-session (Abrir frente) ──► roadmap.sh ficha <ID> --prompt ──► Prompt de início na resposta final
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| Leitor da ficha | parse das 7 seções por título exato; erro por seção ausente, repetida, fora de ordem ou desconhecida | Python 3.9 dentro do `roadmap.sh` |
| Chaves novas | `prioridade`, `esforco` (alias `esforço`) no leitor estrito, no `ORDEM` do gravador | Python |
| Comando `ficha` | `ficha <ID> [--prompt]` e `ficha --checar <arq>` | `roadmap.sh` |
| Gravador | opções novas e verbo `ficha`; commit com 1 ou 2 arquivos | `roadmap-gravar.sh` |
| Skills | Incluir monta a ficha; Abrir frente entrega o prompt | Markdown |

---

## Key Decisions

### Decision 1: ficha em `sdd/frentes/<ID>.md`, lida da branch padrão

**Context:** a fila é lida da padrão; a ficha precisa da mesma fonte, para todas as worktrees verem a mesma.

**Choice:** `git ls-tree -r --name-only <REF> sdd/frentes/` uma vez e `git show <REF>:sdd/frentes/<ID>.md` por ficha
de frente da fila. Arquivo fora do molde de nome (`<ID>.md` com o `ID` da fila) é ignorado na leitura e vira aviso no
`lint`.

**Rationale:** mesmo lugar de verdade da fila; nenhuma escrita em pasta de trabalho.

**Alternatives Rejected:** ficha dentro da fila (multilinha quebra o leitor estrito); ficha no ESCOPO (conta como fase).

**Consequences:** `RE_DOC`, `RE_ARQ` e `PASTAS` não mudam; a ficha nunca entra na derivação do estado (AT-005).

### Decision 2: chaves `prioridade` e `esforco`

**Choice:** `CHAVES` e `ORDEM` ganham `prioridade` e `esforco` depois de `apetite` e antes de `decisao`. Valores:
`alta | média | baixa` (aceita `media`, gravado `média`) e `formiga | girafa | elefante`. A chave `esforço` (com
cedilha) é lida como `esforco`; o gravador sempre escreve `esforco`. Valor fora da lista ⇒ erro do leitor estrito com
o conserto.

**Consequences:** fila com as chaves novas lida por versão antiga cai em "chave desconhecida" com a frase de atualizar
o pacote (`NOVA`), que já existe — é o mesmo caminho do `apetite` na v2.33.

### Decision 3: JSON com 3 campos novos, `formato` continua 1

**Choice:** cada frente ganha `"prioridade"` (`alta|media|baixa|null`, código sem acento), `"esforco"`
(`formiga|girafa|elefante|null`) e `"ficha"` (`null` sem ficha; senão `{"objetivo", "beneficios", "funcoes"}`, cada um
texto aparado ou `null` quando a seção está vazia, cortado em 600 caracteres com "…" no fim).

**Rationale:** os consumidores conhecidos aceitam chave nova (a edge da plataforma só exige `formato: 1` e descarta o
que não conhece); o teto de 600 mantém o corpo publicado sob o limite de 64 KB do consumidor.

**Consequences:** as 4 seções privadas nunca são lidas para o JSON: o leitor monta o dicionário só com as 3 chaves.

### Decision 4: gravador grava a ficha no mesmo commit

**Choice:** `montar_commit` recebe um dicionário `{caminho: texto}`. `incluir … --ficha <arq>` ⇒ fila + ficha;
`ficha <ID> --de <arq>` ⇒ só a ficha (frente precisa existir; ficha igual ⇒ 10); a mensagem é `roadmap: ficha <ID>`.
A ficha passa por `roadmap.sh ficha --checar` antes do commit. `incluir --ficha` com ficha já existente na padrão
para o mesmo ID ⇒ 2 (use o verbo `ficha`). Na 2ª tentativa, ficha da frente diferente da lida na 1ª ⇒ 20.

### Decision 5: aviso de prioridade invertida no `lint`

**Choice:** entre frentes não encerradas e não descartadas, para cada "alta" com alguma "baixa" acima dela na fila:
`⚠️ AVISO · <ID alta> (prioridade alta) está abaixo de <ID baixa> (prioridade baixa)`, conserto "mova a frente com o
`roadmap-gravar.sh mover`, ou mude a prioridade: a prioridade é etiqueta, não reordena". O `proximo` não muda.

### Decision 6: comando `ficha` no leitor

**Choice:** `roadmap.sh ficha <ID>` imprime a ficha da padrão; `--prompt` só o corpo do Prompt de início (vazio ⇒ 10
NADA A FAZER); sem ficha ⇒ 11 PULADO; `ficha --checar <arq>` valida um arquivo (0 / 2 com as linhas). O `--checar` não
precisa da fila.

### Decision 7: rótulo "NÃO INICIADO" no quadro em texto

**Choice:** a seção `DEPOIS (n)` do `quadro` em texto passa a `NÃO INICIADO (n)`; o JSON continua `"coluna": "depois"`.
Testes da F33 S3 que conferem o rótulo são ajustados.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | Create | molde das 7 seções | (general) | None |
| 2 | `sdd/bin/roadmap.sh` | Modify | chaves, ficha, JSON, lint, comando `ficha`, rótulo | (general) | 1 |
| 3 | `sdd/bin/roadmap-gravar.sh` | Modify | opções novas, verbo `ficha`, commit com 2 arquivos | (general) | 2 |
| 4 | `sdd/templates/ROADMAP_TEMPLATE.md` | Modify | chaves novas no molde | (general) | 2 |
| 5 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | Incluir monta a ficha; verbos novos; versão | (general) | 3 |
| 6 | `.agents/skills/sdd-roadmap/references/como-falar.md` | Modify | perguntas curtas da ficha | (general) | 5 |
| 7 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | Abrir frente entrega o Prompt de início; versão | (general) | 2 |
| 8 | `docs/fronts-queue.md` | Modify | ficha, prioridade, esforço | (general) | 2, 3 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | idem em português | (general) | 2, 3 |
| 10 | `MANIFEST.txt` | Modify | molde novo no pacote | (general) | 1 |
| 11 | `tests/test_f38_ficha_da_frente.py` | Create | AT-001 a AT-010 | (general) | 2, 3, 5, 7 |
| 12 | `tests/test_f33s3_roadmap_quadro.py` | Modify | chaves novas do JSON e rótulo NÃO INICIADO | (general) | 2 |

**Total Files:** 12

---

## Code Patterns

### Leitor da ficha (dentro do `roadmap.sh`)

```python
SECOES = ("Objetivo", "Benefícios", "Principais funções", "Diagnóstico", "Decisões", "Perguntas abertas",
          "Prompt de início")
PUBLICAS = {"Objetivo": "objetivo", "Benefícios": "beneficios", "Principais funções": "funcoes"}
TETO_RESUMO = 600

def ler_ficha(texto):
    """(secoes, erros): secoes = {titulo: corpo aparado}; erros = [(linha, motivo, conserto)]."""
```

### Commit com mais de um arquivo (gravador)

```python
def montar_commit(base, arquivos, msg):   # arquivos: {"sdd/ROADMAP.md": texto, "sdd/frentes/F9.md": texto}
    ...
    for caminho, texto in sorted(arquivos.items()):
        git_ok("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob(texto), caminho), env=env)
```

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Unit/integração | leitor e gravador com repo e remoto temporários | `tests/test_f38_ficha_da_frente.py` | unittest | AT-001 a AT-009 |
| Texto | skills, molde e pacote | idem | unittest | AT-010 |
| Regressão | F33 S1, S2, S3 e a suíte inteira | `tests/test_*.py` | unittest, bash 3.2 | 100% verde |

**Sabotagens previstas:** (1) o leitor exporta `Diagnóstico` no JSON ⇒ AT-004 vermelho; (2) a ficha entra em `RE_DOC`
⇒ AT-005 vermelho; (3) o gravador faz 2 commits ⇒ AT-006 vermelho.

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Ficha malformada no gravador | exit 2, linhas do `--checar`, nada enviado | No |
| Ficha malformada na padrão (leitura) | `ficha: null` no JSON e aviso no `lint` | No |
| Ficha mudou entre tentativas | exit 20 | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhum slot novo |

---

## Security Considerations

- Só 3 seções saem no JSON, montadas por lista fechada (`PUBLICAS`); as outras nunca são copiadas.
- O texto sai como valor JSON; o Open não monta HTML.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | mensagens com símbolo, causa e conserto (`docs/cli-conventions.md`) |
| Metrics | — |
| Tracing | — |

---

## Landmines (varredura do playbook)

| Superfície | LM-nnn | Como entra no código |
|------------|--------|----------------------|
| `roadmap.sh` / bash 3.2 | LM-029 | o gravador chama o leitor com o mesmo bash (`SDD_ROADMAP_BASH`) |
| saída UTF-8 no Windows | LM-015 | o cabeçalho de `reconfigure` já existe; a ficha é lida em bytes e decodificada em UTF-8 |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-02 | design-agent | Decisions 1 a 7, manifest de 12 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F38_FICHA_DA_FRENTE.md`

## Segurança

| Item | Como evitar | Onde |
|---|---|---|
| Privacidade das 4 seções (DEFINE, Segurança) | o JSON monta `ficha` só com as chaves de `PUBLICAS`; Diagnóstico, Decisões, Perguntas abertas e Prompt de início nunca são copiados; teste com marcador único em cada seção privada | `roadmap.sh` (`ficha_publica`), AT-004 |
| S12 (texto do aluno renderizado) | o Open entrega texto como valor JSON, sem HTML; quem renderiza escapa | `roadmap.sh` |
