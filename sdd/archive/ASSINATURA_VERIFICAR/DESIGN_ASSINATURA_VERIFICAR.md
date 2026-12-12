# DESIGN: Frase da assinatura e comando verificar (F55, 2ª etapa)

> Technical design for implementing ASSINATURA_VERIFICAR

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ASSINATURA_VERIFICAR |
| **Date** | 2026-12-12 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_ASSINATURA_VERIFICAR.md](./DEFINE_ASSINATURA_VERIFICAR.md) |
| **UX Review** | [UX_REVIEW_ASSINATURA_VERIFICAR.md](../reviews/UX_REVIEW_ASSINATURA_VERIFICAR.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 PACOTE (~/sdd-open)                                   PROJETO DO ALUNO
 init / upgrade ── registro_escrever(…, tipo) ───────► sdd/open-instalado.txt
                                                         versao: vX.Y.Z
                                                         assinatura: conferida | não conferida (<motivo>)
                                                         gravado: instalação|atualização|verificação AAAA-MM-DD   ← NOVA
                                                         <sha256>  <caminho>  (impressões, como hoje)
                                                                 │ lê (só lê, sem rede)
 skill de fase ── bash sdd/bin/assinatura-frase.sh [--inicio] ───┘──► 🔏 … | ⚠️ … | nada
                                                                       (a skill repete a linha como está)

 sdd-open.sh verificar  (roda da pasta do pacote, dentro do projeto)
   registro ─► vX ─► assinatura_conferir vX tmp verificar
                       baixa .tar.gz + atestado da Release vX ─► gh attestation verify ─► extrai em tmp
                       (modo verificar: NÃO compara a pasta do pacote; devolve ASSINATURA_PUB)
                 ─► instalaveis(PUB) ─► impressões PUB × impressões do projeto (2ª impressão sem \r)
                 igual ⇒ registro_marcar: só assinatura: e gravado:  ─► CONFERIDO 0
                 diferente ⇒ lista (10, "e mais N")                    ─► DIFERENTE 1
                 não deu ⇒ motivo + conserto                           ─► NÃO CONFERIDO 20
                 reprovou ⇒ 🛑                                          ─► REPROVOU 2
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `registro_escrever` (4º argumento) | grava a linha `gravado:` no `init` e no `upgrade` | bash 3.2 |
| `registro_marcar` (novo, `bin/lib/versao.sh`) | troca só `assinatura:` e `gravado:` de um registro existente, mantendo o resto byte a byte | bash 3.2, awk |
| `assinatura_conferir` modo `verificar` | baixa, confere e extrai o pacote da versão do registro, sem comparar a pasta do pacote | bash 3.2 |
| `verificar()` (novo, `bin/sdd-open.sh`) | compara o projeto com o publicado e decide o resultado | bash 3.2, awk |
| `sdd/bin/assinatura-frase.sh` (novo) | lê o registro e imprime a frase | bash 3.2 |
| 6 `SKILL.md` de fase | uma linha que chama o script | Markdown |

---

## Key Decisions

### Decision 1: A linha nova se chama `gravado:` e fica logo abaixo de `assinatura:`

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** o registro precisa guardar o tipo e a data da última gravação, sem quebrar nenhum leitor (A-001 do DEFINE).

**Choice:** `gravado: <instalação|atualização|verificação> <AAAA-MM-DD>`, logo abaixo de `assinatura:` (ou de `versao:` quando não há `assinatura:`). A data vem de `date +%Y-%m-%d`, com a costura de teste `SDD_OPEN_HOJE`.

**Rationale:** começa com uma palavra que nenhum leitor procura (`versao:` ou 64 hex). Fica depois de `assinatura:`, então os testes da F55 que conferem `versao: …\nassinatura: conferida\n` continuam valendo. ISO no registro é fácil de validar; a frase converte para `DD/MM/AAAA`.

**Alternatives Rejected:**
1. `registrado:` ou `evento:`: palavras mais vagas para o aluno que abre o arquivo.
2. Data e hora: a frase só mostra o dia, e a hora traria o fuso para o git do aluno.

**Consequences:** projetos anteriores só ganham a linha no próximo `init`, `upgrade` ou `verificar`; até lá, a frase sai sem lugar e sem data.

### Decision 2: O `verificar` reaproveita `assinatura_conferir` com um terceiro verbo

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** a conferência (pré-requisitos, download, `gh attestation verify`, extração) já existe e foi revisada na F51 e na F55. O passo final dela compara a **pasta do pacote**, que no `verificar` não interessa: a prova é o projeto contra o publicado.

**Choice:** `assinatura_conferir VK TMP verificar`. No verbo `verificar`: `ASSINATURA_SEGUE="nada foi escrito no projeto"`; o conserto do clone fora de versão publicada vira "atualize pelos comandos de atualizar do README"; o conserto da reprovação vira "tente de novo em alguns minutos; se repetir, avise em github.com/…/issues"; depois de extrair, a função **não** compara a pasta do pacote: põe em `ASSINATURA_PUB` a pasta extraída e sai 0 com `ASSINATURA_LINHA=conferida`. A pasta extraída fica dentro do `TMP` de quem chama, que a apaga.

**Rationale:** uma regra de conferência só para os três comandos; o que muda por verbo são as palavras e o último passo.

**Alternatives Rejected:**
1. Função nova copiando o download e o `gh`: duas cópias da parte mais sensível.
2. Comparar também a pasta do pacote: um pacote local de outra versão (o aluno atualizou o clone e não o projeto) reprovaria o `verificar` por um motivo que não é do projeto.

**Consequences:** o `verificar` confia no `sdd-open.sh` que roda, como o `init` e o `upgrade` já confiam (limite aceito na F51).

### Decision 3: A lista comparada vem do pacote publicado, não do registro

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** "tudo o que o registro cobre" (decisão do Roberto) é a lista de instaláveis da versão. O registro é um arquivo do projeto e pode ter sido mexido.

**Choice:** `instalaveis "${ASSINATURA_PUB}"`: os instaláveis do pacote conferido, da mesma versão do registro. Para cada um: falta no projeto ⇒ `falta:`; impressão diferente e diferente também sem `\r` ⇒ `mudou:`.

**Rationale:** um registro com linhas apagadas não esconde arquivo; a 2ª impressão sem `\r` é a regra do `upgrade` para o checkout CRLF do Windows.

**Alternatives Rejected:**
1. Ler a lista do registro: confia no arquivo que está em prova.
2. Comparar com as impressões gravadas no registro: provaria só que o projeto bate com o registro, não com o publicado.

**Consequences:** arquivo a mais no projeto (fora dos instaláveis) não aparece: é território do aluno.

### Decision 4: `registro_marcar` troca duas linhas e preserva o resto byte a byte

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** o `verificar` só pode mudar `assinatura:` e `gravado:` (AT-005), e as impressões precisam ficar idênticas. `registro_escrever` normaliza as impressões.

**Choice:** `registro_marcar ARQ ASSINATURA TIPO`: um `awk` copia o arquivo, apaga as linhas `assinatura:` e `gravado:` que houver e insere as duas novas logo depois da 1ª linha `versao:`; grava em `ARQ.sddtmp` e troca com `mv`.

**Rationale:** o mesmo "nunca pela metade" do `registro_escrever`; nenhuma linha de impressão passa por normalização.

**Alternatives Rejected:**
1. `registro_escrever` com `registro_impressoes`: troca o marcador `*` do `sha256sum` do Git Bash e muda bytes.

**Consequences:** um registro sem `versao:` não chega aqui (o `verificar` para antes, AT-007).

### Decision 5: A frase vem de um script do projeto que só aceita valores no formato

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** a frase não pode ser texto fixo na skill (mentiria) e é lida pelo agente; o registro é um arquivo do projeto.

**Choice:** `sdd/bin/assinatura-frase.sh [--inicio] [--raiz <pasta>]`. Lê o registro com `tr -d '\r'`. Versão só `vX.Y.Z` exata; lugar só de `instalação|atualização|verificação`; data só `AAAA-MM-DD`; `assinatura:` só vale "conferida" quando a linha é exatamente `assinatura: conferida`. Valor fora do formato é tratado como ausente. Sempre sai 0; não usa a rede; não escreve.

**Rationale:** o agente nunca lê texto livre vindo do registro; a frase é a mesma em qualquer agente.

**Alternatives Rejected:**
1. A skill ler o registro e montar a frase: cada agente montaria de um jeito.
2. Pôr a frase no `doctor`: a skill não sabe onde está o pacote.

**Consequences:** projeto instalado antes desta versão não tem o script; a skill segue sem a frase ("se existir").

### Decision 6: "Uma vez por frente" decidido pela skill, com `--inicio`

| **Status** | Accepted | · | **Date** | 2026-12-12 |

**Context:** a 🔏 aparece uma vez por frente, quando ela começa (brainstorm ou define).

**Choice:** o `sdd-brainstorm` sempre passa `--inicio`; o `sdd-define` passa `--inicio` só quando não existe `sdd/features/BRAINSTORM_<FEATURE>.md`; as outras 4 nunca passam. Sem `--inicio`, o script só imprime a ⚠️.

**Rationale:** o script não precisa saber de frentes, e a regra fica escrita onde o agente a lê.

**Alternatives Rejected:**
1. O script guardar que já mostrou: precisaria escrever no projeto.

**Consequences:** um brainstorm repetido mostra a 🔏 de novo, o que é aceitável.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `bin/lib/versao.sh` | Modify | `registro_escrever` com o 4º argumento (tipo) e a linha `gravado:`; `registro_marcar` novo | — |
| 2 | `bin/lib/assinatura.sh` | Modify | verbo `verificar` em `assinatura_conferir` e `ASSINATURA_PUB` | — |
| 3 | `bin/sdd-open.sh` | Modify | `init` e `upgrade` passam o tipo; subcomando `verificar`; ajuda | 1, 2 |
| 4 | `sdd/bin/assinatura-frase.sh` | Create | a frase | — |
| 5 | `.agents/skills/sdd-brainstorm/SKILL.md` | Modify | chama o script com `--inicio` | 4 |
| 6 | `.agents/skills/sdd-define/SKILL.md` | Modify | chama com `--inicio` sem BRAINSTORM | 4 |
| 7 | `.agents/skills/sdd-ux-review/SKILL.md` | Modify | chama sem `--inicio` | 4 |
| 8 | `.agents/skills/sdd-design/SKILL.md` | Modify | chama sem `--inicio` | 4 |
| 9 | `.agents/skills/sdd-build/SKILL.md` | Modify | chama sem `--inicio` | 4 |
| 10 | `.agents/skills/sdd-release/SKILL.md` | Modify | chama sem `--inicio` (perto do teto de 500 linhas: LM-038) | 4 |
| 11 | `README.pt-BR.md` | Modify | parágrafo "Conferir quando quiser" | 3 |
| 12 | `README.md` | Modify | "Check whenever you want" | 3 |
| 13 | `docs/pt-BR/guia-do-aluno.md` | Modify | uma linha depois do passo que instala | 4 |
| 14 | `tests/test_f55_assinatura_verificar.py` | Create | AT-001 a AT-009 | 1–13 |

**Total Files:** 14

---

## Landmines aplicáveis

Varredura rodada em 2026-12-12 com `registro`, `open-instalado`, `assinatura`, `verificar`, `sdd-open.sh`, `SKILL.md`, `README`, `Git Bash`, `CRLF`, `date`, `HOME`, `awk`.

| LM | Veredito | Como |
|---|---|---|
| LM-038 (teto de 500 linhas por `SKILL.md`) | ✔ tratado | a instrução é 1 linha; a `sdd-release` tem 490; rodar `test_conversa.py` antes do gate |
| LM-061 (subir versão de skill quebra testes que fixam o número) | ✔ tratado | a versão das 6 skills não sobe nesta frente; se a release pedir, `grep -rnF` nos testes antes |
| LM-015 (Python do Windows num pipe) | N.A. | os scripts novos são bash; o teste roda o bash |
| LM-059 (`grep -E` com emoji no Git Bash) | ✔ tratado | o script da frase não procura emoji; os testes comparam em Python |
| LM-048 e LM-064 (CRLF em arquivos de evidência e `git show`) | ✔ tratado | o script lê o registro com `tr -d '\r'`; o `verificar` usa a 2ª impressão sem `\r` |
| LM-043 (`HOME` com `env -i`) | ✔ tratado | os testes passam `HOME` no ambiente do processo (o `Sandbox` já faz) |
| LM-062 | N.A. | sem leitor de links |
| LM-001 e LM-002 (gate que só confere fiação; asserção sem baseline vermelho) | ✔ tratado | os testes executam os scripts nos dois lados; o arquivo de teste nasce vermelho contra `413d0d6`; sabotagens abaixo |

---

## Contrato de aceite

N.A. (1 camada): linha de comando e texto de skill, sem tela, API nem banco.

---

## Agent Assignment Rationale

Uma sessão só (o pipeline autônomo); revisões externas pelo `adversarial-review.sh`.

---

## Code Patterns

### Pattern 1: A frase

```bash
reg="${RAIZ}/sdd/open-instalado.txt"
[ -f "${reg}" ] && conteudo="$(tr -d '\r' < "${reg}")" || conteudo=""
v="$(printf '%s\n' "${conteudo}" | sed -n 's/^versao: \(v[0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)$/\1/p' | head -1)"
printf '%s\n' "${conteudo}" | grep -qx 'assinatura: conferida' && conf=1
g="$(printf '%s\n' "${conteudo}" | sed -n 's/^gravado: \(instalação\|atualização\|verificação\) \([0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}\)$/\1 \2/p' | head -1)"
if [ -f "${HOME}/sdd-open/bin/sdd-open.sh" ]; then cmd='bash ~/sdd-open/bin/sdd-open.sh verificar'
else cmd='bash <a pasta onde você baixou o SDD Open>/bin/sdd-open.sh verificar'; fi
```

(`\|` no `sed` não é POSIX: o Build usa `-E` ou três `sed`, o que passar no bash 3.2 do Mac e no Git Bash.)

### Pattern 2: `registro_marcar`

```bash
registro_marcar() { # ARQ ASSINATURA TIPO
  local a="${1}" hoje; hoje="${SDD_OPEN_HOJE:-$(date +%Y-%m-%d)}"
  awk -v A="assinatura: ${2}" -v G="gravado: ${3} ${hoje}" '
    /^assinatura:/ || /^gravado:/ { next }
    { print } /^versao:/ && !f { print A; print G; f = 1 }' "${a}" > "${a}.sddtmp" && mv "${a}.sddtmp" "${a}"
}
```

---

## Data Flow

```text
1. init/upgrade ─► registro: versao, assinatura, gravado (novo), impressões
2. skill ─► assinatura-frase.sh ─► lê o registro ─► 1 linha (ou nada) ─► a skill repete
3. verificar ─► registro (versão) ─► Release vX ─► gh ─► extrai ─► compara ─► registro_marcar (só se igual)
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| GitHub Releases | `curl` do `.tar.gz` e do atestado (como na F51) | nenhuma |
| `gh attestation verify --bundle` | processo local | nenhuma (sem login) |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Unit/CLI | `assinatura-frase.sh`: 4 estados do registro × com e sem `--inicio` × com e sem `~/sdd-open`; valores fora do formato | unittest + subprocess | AT-002 a AT-004 |
| Integração | `init` e `upgrade` gravam `gravado:`; o registro novo lido pelo `versao.sh` e pelo `versao-nova.sh` da v2.50.0 (`git show v2.50.0:…`) | unittest, `Publicado` da suíte F55 | AT-001 |
| Integração | `verificar` com a Release e o `gh` de mentira: igual, mudou, falta, CRLF, reprovou, sem `gh`, `gh` antigo, sem rede, versão sem Release, sem registro | unittest | AT-005 a AT-008 |
| Texto | as 6 skills chamam o script; nenhum texto novo com "segur" | unittest | AT-009 |
| Regressão | as 6 suítes do gate | unittest | AT-010 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `bin/sdd-open.sh` | `registro_marcar "${reg}" conferida verificação` | `registro_escrever "${reg}" "${vp}" conferida verificação < <(registro_impressoes "${reg}")` | impressões fora do byte a byte, ou o teste de "só duas linhas mudam" |
| AT-006 | `bin/sdd-open.sh` | `if [ -n "${dif}" ]; then` (no `verificar`) | `if false; then` | `DIFERENTE` não aparece e o registro muda |
| AT-008 | `bin/lib/assinatura.sh` | `--signer-workflow "${SDD_SIGNER}" >/dev/null 2>&1; then` | `--signer-workflow "${SDD_SIGNER}" >/dev/null 2>&1 || true; then` | `REPROVOU` não aparece com o `gh` que reprova |
| AT-003 | `sdd/bin/assinatura-frase.sh` | `grep -qx 'assinatura: conferida'` | `grep -q 'assinatura: '` | ⚠️ some com `não conferida` |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| Sem registro, ou sem `versao:` | `NÃO CONFERIDO` 20, conserto do `doctor` | No |
| Sem `gh`, `gh` antigo, sem rede, versão sem Release | mensagem da F51 com "nada foi escrito no projeto", 20 | o aluno repete |
| Assinatura reprova, ou o pacote não abre | 🛑, `REPROVOU` 2 | o aluno repete |
| Falha ao regravar o registro | `die` com exit 1, o `.sddtmp` não substitui o original | o aluno repete |
| Script da frase com qualquer erro | sai 0 sem linha | — |

---

## Configuration

Nenhuma chave nova. `SDD_OPEN_DL_BASE` (já existe) e `SDD_OPEN_HOJE` (costura de teste) mudam o endereço e a data.

---

## Segurança

1. Segredos: N.A. — nenhum.
2. Quem vê e quem muda: o registro vai para o git do aluno; a linha nova só tem o tipo e o dia; só o pacote escreve nele.
3. Credencial de agente ou integração: N.A. — `gh` sem login, como na F51.
4. Cabeçalhos e CORS: N.A. — sem host.
5. Itens aplicados no Define: nenhum (Segurança N.A.); o script da frase só repete valores no formato (Decision 5).

---

## Desempenho

N.A. — sem banco.

---

## Observability

| Aspect | Implementation |
|--------|----------------|
| Logging | nenhuma; o resultado é a saída do comando (`RESULTADO:` e `→`) |
| Sinal depois da entrega | chamados "fui hackeado?" depois de um `DIFERENTE` (UX review, meta 0 em 30 dias) |

---

## Advisor Ledger

| Rodada | Nota | Decisão | Evidência |
|---|---|---|---|
| D1 | sem achados (codex revisou, deepseek auditou; "aprovado com ressalvas": o código ainda não existia) | — | `sdd/reports/reviews/EXTERNAL_REVIEW_20261212-075446/` · `sdd/reviews/LEDGER_REVISAO_ASSINATURA_VERIFICAR.md` |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-12 | design-agent | Versão inicial |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DEFINE_ASSINATURA_VERIFICAR.md`
