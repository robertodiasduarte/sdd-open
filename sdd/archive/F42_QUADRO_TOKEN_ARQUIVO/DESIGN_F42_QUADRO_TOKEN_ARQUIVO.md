# DESIGN: F42 — Quadro publicado sem falha silenciosa

> O token do quadro passa a morar num arquivo do usuário, gravado por um comando que só roda num terminal da pessoa.
> O `roadmap-publicar.sh` o entrega ao comando de envio por `SDD_QUADRO_TOKEN`, procura o slot também no `git config`
> local, e cada falha diz a causa e o conserto. As 3 skills que chamam o publicador repetem o aviso no resumo final.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F42_QUADRO_TOKEN_ARQUIVO |
| **Date** | 2026-12-03 |
| **Author** | design-agent (pipeline autônomo) |
| **DEFINE** | [DEFINE_F42_QUADRO_TOKEN_ARQUIVO.md](./DEFINE_F42_QUADRO_TOKEN_ARQUIVO.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa, num terminal dela                      sessão do agente (release, handoff, abrir frente)
        │                                                     │
  quadro-token.sh guardar <nome>                     roadmap-publicar.sh
   (read -s, tty obrigatório)                          │ 1. slot publicar_cmd: sdd/config.yaml → git config --local
        │                                              │ 2. slot publicar_token: idem (opcional)
        ▼                                              │ 3. token: ~/.config/sdd/quadro/<nome>, 600, sem link
  ~/.config/sdd/quadro/<nome>  (pasta 700, 600) ──────►│ 4. roadmap.sh quadro --json
                                                       │ 5. bash -c <cmd>, env += SDD_QUADRO_TOKEN, stdin = JSON
                                                       ▼
                                             0 publicado · 11 pulado · 20 aviso com causa e conserto · 64 uso
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `sdd/bin/quadro-token.sh` | grava e confere o arquivo do token, sem eco | bash 3.2 |
| `sdd/bin/roadmap-publicar.sh` | lê slots (arquivo e git config), lê o token, entrega ao comando, mensagens por causa | bash + Python 3.9 stdlib |
| Skills `sdd-release`, `sdd-handoff`, `sdd-new-session` | repetem a linha de aviso no resumo final | texto |
| Docs e `config.example.yaml` | o jeito novo, passo a passo | texto |

---

## Key Decisions

### Decision 1: Um comando só da pessoa para gravar o token

**Context:** o token não pode passar pela conversa (AT-001, AT-002); o `guardar-chave.sh` da `sdd-configurar-revisores`
já resolve o mesmo problema para a chave do OpenRouter, mas grava no perfil do terminal.

**Choice:** `sdd/bin/quadro-token.sh` com 2 verbos. `guardar <nome>`: exige tty (`[ -t 0 ]`, senão 64), valida o nome
(`^[a-z0-9][a-z0-9-]{0,39}$`, senão 64), recusa link simbólico no arquivo ou nas pastas `sdd` e `quadro` (64), lê com
`IFS= read -rs`, recusa valor vazio ou com caractere fora de `[A-Za-z0-9._~+/=-]` (1), cria a pasta com `umask 077` e
`chmod 700`, grava num temporário da mesma pasta com `printf '%s\n'` (embutido, sem processo novo) e `mv` por cima.
`conferir <nome>`: 0 guardado · 1 ausente · 2 permissão aberta, sem nunca ler o valor para a saída. A pasta é
`${XDG_CONFIG_HOME:-$HOME/.config}/sdd/quadro`.

**Rationale:** o arquivo vale para toda sessão, em qualquer sistema, sem depender do perfil do terminal; o `read -s`
não deixa o valor no histórico; o tty impede o agente de rodá-lo com o valor num argumento ou num pipe.

**Alternatives Rejected:**
1. Gravar no perfil do terminal (como o `guardar-chave.sh`) — é a falha 1 do DEFINE.
2. Receber o token por argumento — fica no histórico e na conversa.

**Consequences:** a pessoa roda 1 comando, uma vez por computador. No Windows a permissão não se confere (A-002).

### Decision 2: O token chega ao comando por `SDD_QUADRO_TOKEN`, e só a ele

**Context:** o SDD Open não conhece plataforma (F33S3, Decision 4); o comando do slot é do projeto.

**Choice:** slot novo `roadmap.publicar_token: "<nome>"`. Com ele, o publicador resolve o caminho como na Decision 1
(`XDG_CONFIG_HOME`, senão `HOME`, senão `expanduser`), recusa link simbólico, recusa permissão com bit de grupo ou outros
fora do Windows (`os.name == "nt"` não confere), lê o arquivo, tira `\r\n`/`\n` do fim, e roda o comando com
`env = dict(os.environ, SDD_QUADRO_TOKEN=<valor>)`. Sem o slot, o ambiente não muda (AT-009). O valor nunca é impresso:
o comando já roda com stdout e stderr em `DEVNULL`.

**Rationale:** o contrato do slot não muda; quem usava `$RDD_QUADRO_X` continua; quem migra troca a variável no comando.

**Alternatives Rejected:**
1. O publicador montar o `curl` — amarraria o SDD Open a uma plataforma.
2. Passar o caminho do arquivo ao comando — cada comando leria do seu jeito e a permissão não seria conferida.

**Consequences:** o token existe no ambiente do processo filho enquanto ele roda, como hoje com a variável do perfil.

### Decision 3: O slot também vem do `git config --local`

**Context:** o SDD Open não versiona `sdd/config.yaml`, então as pastas de frente nascem sem o slot; um aluno pode não
querer commitar o comando.

**Choice:** para cada um dos 2 slots, o valor do `sdd/config.yaml` vence; vazio ou ausente ⇒
`git config --local --get sdd.quadro-publicar-cmd` (e `sdd.quadro-token`). `--local` porque a configuração do repositório
é a mesma em todas as worktrees e não lê a global da máquina (os testes ficam isolados).

**Rationale:** é o mesmo caminho do `sdd.editor` da `sdd-new-session`: preferência do computador, nunca commitada.

**Alternatives Rejected:** copiar o `sdd/config.yaml` na abertura de cada frente — continua dependendo de alguém lembrar.

**Consequences:** um valor com aspas no `git config` é entregue como está (não é YAML).

### Decision 4: Uma causa, uma mensagem

**Context:** hoje o aviso é genérico e a seta manda sempre "confira o comando em sdd/config.yaml".

**Choice:** `nao_publicou(motivo, seta)` com seta por causa; continua 1 linha `AVISO` + `RESULTADO: NAO PUBLICADO`:

| Causa | Motivo | Seta |
|---|---|---|
| token não guardado ou vazio | `o token do quadro (<nome>) não está guardado neste computador` | `rode num terminal seu: bash sdd/bin/quadro-token.sh guardar <nome>` |
| permissão aberta | `o arquivo do token pode ser lido por outros usuários` | `rode: chmod 600 <caminho>` |
| link simbólico | `o arquivo do token é um atalho para outro arquivo` | `apague o atalho e guarde de novo com quadro-token.sh guardar <nome>` |
| `roadmap.sh` saiu 2 | `a fila não pôde ser lida (roadmap.sh saiu 2): ela tem erro, ou o SDD Open desta pasta é mais velho que ela` | `rode bash sdd/bin/roadmap.sh lint; se ele acusar chave desconhecida, atualize o SDD Open desta pasta (bin/sdd-open.sh upgrade)` |
| comando saiu 22 | `o comando saiu 22 (com curl -f, a plataforma recusou o envio: token errado, vencido ou de outro projeto)` | `guarde o token de novo (quadro-token.sh guardar <nome>) ou confira o comando` |

As causas antigas (aspas, bloco, teto, 127, sinal, outro exit) mantêm o motivo; a seta passa a dizer onde o slot está
(arquivo ou `git config`).

**Consequences:** o `test_f33s3` continua valendo: 1 linha `AVISO`, sem o comando nem a saída dele.

### Decision 5: As skills repetem o aviso no resumo final

**Choice:** nas 3 skills (e nas 2 trocas do starter que têm o trecho), "20 ou outro ⇒ a linha de aviso dele, sem parar"
vira "20 ou outro ⇒ a linha de aviso dele, sem parar, **repetida no resumo final** (o quadro publicado ficou velho até o
conserto)". Versões: `sdd-release` 2.26.0, `sdd-handoff` 2.6.0, `sdd-new-session` 1.13.0.

**Rationale:** a linha no meio da saída some; o resumo é o que a pessoa lê.

### Decision 6: Docs

`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: a seção "Publicar o quadro" ganha "Guardar o token" (3 passos:
`quadro-token.sh guardar`, o slot `publicar_token`, o comando com `$SDD_QUADRO_TOKEN`), o `git config` e a tabela de
causas. `sdd/config.example.yaml`: o slot `publicar_token: ""` com comentário. `docs/cli-conventions.md`: a linha do
`quadro-token.sh` e a do publicador atualizada.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|
| 1 | `sdd/bin/quadro-token.sh` | Create | guardar e conferir o token | — |
| 2 | `sdd/bin/roadmap-publicar.sh` | Modify | slots, git config, token, mensagens | 1 |
| 3 | `.agents/skills/sdd-release/SKILL.md` | Modify | aviso no resumo final, 2.26.0 | 2 |
| 4 | `.agents/skills/sdd-handoff/SKILL.md` | Modify | aviso no resumo final, 2.6.0 | 2 |
| 5 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | aviso no resumo final, 1.13.0 | 2 |
| 6 | `scripts/starter/trocas/sdd-new-session.md` | Modify | o "antes" segue o texto novo | 5 |
| 7 | `scripts/starter/trocas/sdd-handoff.md` | Modify | o "antes" segue o texto novo | 4 |
| 8 | `docs/fronts-queue.md` | Modify | guardar o token, git config, causas | 1, 2 |
| 9 | `docs/pt-BR/fronts-queue.md` | Modify | o mesmo em português | 1, 2 |
| 10 | `docs/cli-conventions.md` | Modify | saídas do `quadro-token.sh` e do publicador | 1, 2 |
| 11 | `sdd/config.example.yaml` | Modify | slot `publicar_token` | 2 |
| 12 | `MANIFEST.txt` | Modify | 2 arquivos novos | 1, 13 |
| 13 | `tests/test_f42_quadro_token_arquivo.py` | Create | AT-001 a AT-010 | 1–11 |
| 14 | testes antigos que fixam versão (`grep` pelas 3 versões atuais) | Modify | versões novas | 3, 4, 5 |
| 15 | `VERSION`, `CHANGELOG.md` | Modify (na Release) | a versão nova do Open | 1–14 |

**Total Files:** 15

---

## Landmines aplicáveis

Varredura rodada em 2026-12-03 (`playbook-lint.sh --grep`: token, segredo, slot, tty, permiss, config.yaml, Windows,
chmod, curl, publicar); entradas abertas inteiras.

| LM | Veredito | Como |
|---|---|---|
| LM-014 / LM-015 | ✔ tratado | o publicador já troca stdout para UTF-8; os testes rodam com `encoding="utf-8"` |
| LM-016 | ✔ tratado | o teto continua pelo grupo de processos onde existe; nada muda nele |
| LM-017 | ✔ tratado | o caminho do script continua pelo `_sdd_0` normalizado; o `quadro-token.sh` usa o mesmo cabeçalho |
| LM-020 / LM-054 | ✔ tratado | o token de teste é montado em pedaços e não tem forma de chave conhecida; a evidência nunca grava o valor |
| LM-024 | N.A. | nenhuma comparação entre o slot e ele mesmo |
| LM-030 | ✔ tratado | os testes não põem `PYTHONIOENCODING` além do que a suíte já põe |
| LM-034 | N.A. | os testes não montam PATH de links |
| LM-042 | ✔ tratado | plataforma pelas constantes de `tests/apoio.py` (`WINDOWS`) |
| LM-036 / LM-048 | N.A. | sem custo nem log copiado entre branches |

---

## Code Patterns

### Pattern 1: ler o token sem imprimi-lo

```python
def ler_token(nome):
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.environ.get("HOME") or os.path.expanduser("~"), ".config")
    pasta = os.path.join(base, "sdd", "quadro")
    caminho = os.path.join(pasta, nome)
    for d in (os.path.join(base, "sdd"), pasta):     # revisão N1 (rodada 1): atalho na pasta também
        if os.path.islink(d):
            nao_publicou("a pasta do token é um atalho para outra pasta", "apague o atalho e …")
    for d in (os.path.join(base, "sdd"), pasta):     # revisão N3 (rodada 1) e R1@codex (rodada 4): as duas pastas
        if os.name != "nt" and os.path.isdir(d) and os.stat(d).st_mode & 0o077:
            nao_publicou("a pasta do token pode ser lida ou alterada por outros usuários", "rode: chmod 700 %s" % d)
    if os.path.islink(caminho):
        nao_publicou("o arquivo do token é um atalho para outro arquivo", "apague o atalho e guarde de novo …")
    # revisão R2@codex (rodada 4): O_NOFOLLOW e O_NONBLOCK (um FIFO travaria), e fstat do que abriu
    fd = os.open(caminho, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))  # OSError: AUSENTE
    st = os.fstat(fd)
    if not stat.S_ISREG(st.st_mode):
        nao_publicou("o caminho do token não é um arquivo comum", GUARDAR % nome)
    if os.name != "nt" and st.st_mode & 0o077:
        nao_publicou("o arquivo do token pode ser lido por outros usuários", "rode: chmod 600 %s" % caminho)
    valor = os.fdopen(fd, "rb").read(4096).decode("utf-8", "replace").rstrip("\r\n")
    if not valor:
        nao_publicou(AUSENTE % nome, GUARDAR % nome)
    if not re.fullmatch(r"[A-Za-z0-9._~+/=-]+", valor):   # revisão R3@codex (rodada 4): NUL quebraria o Popen
        nao_publicou("o token tem … caractere que um token não tem", GUARDAR % nome)
    return valor
# revisão R1@claude (rodada 4): o nome inválido não é ecoado; pode ser o próprio token posto no lugar do nome.
# revisão N2 (rodada 5): nenhum aviso do publicador ecoa o nome; a seta diz `guardar <apelido>`.
# revisão R1@codex (rodada 5): lê até 4097 bytes e recusa mais de 4096 (nunca corta); o guardar e o conferir seguem a
# mesma regra de tamanho e de caracteres.
```

### Pattern 2: slot com fallback

```python
def slot(chave, git_chave):
    estado, valor = ler_slot(chave)          # o leitor de hoje, parametrizado
    if estado in ("ASPAS", "BLOCO"):
        return estado, valor, "sdd/config.yaml"
    if valor:
        return "VALOR", valor, "sdd/config.yaml"
    g = git("config", "--local", "--get", git_chave)
    return ("VALOR", g, "git config %s" % git_chave) if g else ("AUSENTE", "", "")
```

---

## Data Flow

1. A pessoa copia o token da plataforma e roda `quadro-token.sh guardar <nome>` num terminal dela.
2. Uma skill roda `roadmap-publicar.sh`; ele acha o comando e o nome, lê o token, gera o JSON e roda o comando.
3. Saída 0 ⇒ "publicado"; 20 ⇒ 1 linha com causa e conserto, que a skill repete no resumo final.

---

## Integration Points

| Sistema | Contrato |
|---|---|
| Comando do slot | recebe o JSON no stdin e, com `publicar_token`, `SDD_QUADRO_TOKEN` no ambiente |
| `roadmap.sh quadro --json` | inalterado |
| Skills chamadoras | exits 0 · 11 · 20 · 64 inalterados |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|
| Unit/CLI | AT-001 a AT-009 | `unittest` + `pty` (AT-001), repositório git temporário (base `test_f33_roadmap.Base`) | 1 método `test_at0NN_*` por AT |
| Texto | AT-010 | leitura das skills, trocas e docs | as frases e os nomes presentes |
| Regressão | F33S3 e suíte inteira | `unittest discover` | 0 falhas |

O comando falso do AT-003 compara `$SDD_QUADRO_TOKEN` com um valor esperado vindo de outro arquivo e grava só `igual` ou
`diferente`. O AT-001 com `pty` pula no Windows (sem `pty`), com o motivo.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-002 | `sdd/bin/quadro-token.sh` | `if [ ! -t 0 ]; then` | `if false; then` | o guardar sem tty grava o arquivo |
| AT-003 | `sdd/bin/roadmap-publicar.sh` | `env["SDD_QUADRO_TOKEN"] = token` | `env["SDD_QUADRO_TOKEN"] = ""` | o comando recebe `diferente` |
| AT-005 | `sdd/bin/roadmap-publicar.sh` | `st.st_mode & 0o077` | `st.st_mode & 0` | arquivo 644 publica |
| AT-001 | `sdd/bin/quadro-token.sh` | `chmod 600 "${novo}" 2>/dev/null` | `chmod 644 "${novo}" 2>/dev/null` | o arquivo nasce 644 (a troca do `umask 077` não é pega: o `chmod` explícito é a 2ª camada) |

---

## Error Handling

| Error Type | Handling | User Message |
|---|---|---|
| sem tty no guardar | 64, nada gravado | "Rode este comando numa janela de terminal sua, não pelo agente" |
| token ausente, aberto, link | 20, comando não roda | tabela da Decision 4 |
| comando falha | 20 | motivo com o exit; 22 com a dica do `curl -f` |

---

## Configuration

| Config Key | Type | Default | Description |
|---|---|---|---|
| `roadmap.publicar_token` | string | `""` | nome do token guardado por `quadro-token.sh` |
| `git config sdd.quadro-publicar-cmd` | string | — | o comando, quando o `sdd/config.yaml` não o tem |
| `git config sdd.quadro-token` | string | — | o nome, quando o `sdd/config.yaml` não o tem |

---

## Segurança

1. **Onde mora o segredo:** `~/.config/sdd/quadro/<nome>`, pasta 700 e arquivo 600, fora do projeto; nunca no
   `sdd/config.yaml`, no `git config` nem no perfil do terminal.
2. **Quem vê e quem muda tabela:** N.A. — sem banco.
3. **Credencial de cada agente:** o agente nunca lê o token; o publicador o entrega só ao processo do comando.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **S11 aplicado:** gravação só com tty e `read -s`; leitura recusa link e permissão aberta; nenhuma saída leva o valor
   (AT-001 a AT-005, AT-009).

## Desempenho

N.A. — sem banco.

---

## Observability

Uma linha por envio: `publicado: …` ou `AVISO · … não publicou: <causa>` + `→ <conserto>`.

---

## Advisor Ledger

Sem revisão do DESIGN nesta frente: as decisões seguem padrões já revisados no repositório (`guardar-chave.sh`,
`sdd.editor`, F33S3); a revisão adversarial do código roda na Release.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-03 | release-agent | Pattern 1 sem eco do nome e com o teto de 4096 bytes (revisão, rodada 5) |
| 1.2 | 2026-12-03 | release-agent | Pattern 1 com a pasta sdd, o arquivo comum, o valor conferido e o nome sem eco (revisão, rodada 4) |
| 1.1 | 2026-12-03 | release-agent | Pattern 1 com a recusa de atalho e de pasta aberta (revisão, rodadas 1 a 3) |
| 1.0 | 2026-12-03 | design-agent | Decisions 1 a 6 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F42_QUADRO_TOKEN_ARQUIVO.md`
