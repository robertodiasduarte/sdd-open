# DESIGN: ROADMAP_SEM_PERDA_DE_DETALHE — fatia 1, o verbo anexo

> Como o gravador ganha o verbo `anexo`, a varredura antes de enviar (no anexo e na investigação) e o leitor ganha a
> lista dos anexos no Prompt de início. Contrato: `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` (AT-001 a
> AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE (frente F62, fatia 1) |
| **Código** | F62.1 |
| **Date** | 2026-12-13 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE.md` (v1.1) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 pessoa + agente (qualquer pasta, inclusive o checkout principal)
        │
        │  roadmap-gravar.sh anexo F62 --de desenho.md [--nome desenho-s3] [--aceito-nao-conferido] [--push]
        ▼
 ┌───────────────────────── roadmap-gravar.sh (bash 3.2 → Python 3.9 stdlib) ─────────────────────────┐
 │ 1. argumentos: <ID> no molde de ID, --de obrigatório                                                 │
 │ 2. nome_anexo(): --nome ou nome do arquivo → [a-z0-9-]{1,60} + extensão da lista                     │
 │ 3. validar_texto(): UTF-8, não vazio, sem byte nulo, ≤ 100 KB   (o mesmo juiz da investigação)        │
 │ 4. varrer(): docs-varredura.sh --pasta <tmp com só o arquivo>                                        │
 │      0 segue · 1 recusa (🔴 regra e linha, sem trecho) · 2/ausente: recusa, ou com --aceito-…:       │
 │      regras próprias do docs-varredura.py (importadas) → achado recusa; limpo segue com ⚠️           │
 │ 5. buscar origin/<padrão> → a frente está na fila? → anexo_atual = doc_em(base, caminho)             │
 │ 6. montar_commit({sdd/anexos/F62/desenho-s3.md: texto})  (a fila não muda)                            │
 │ 7. sem --push: diff e "não enviado" · com --push: push; recusa ⇒ busca e refaz uma vez               │
 └──────────────────────────────────────────────────────────────────────────────────────────────────────┘
        │
        ▼
 origin/<padrão>: sdd/anexos/F62/desenho-s3.md
        │
        │  roadmap.sh ficha F62 --prompt   (a sdd-new-session já chama)
        ▼
 <Prompt de início>

 Anexos da frente (sdd/anexos/F62/): desenho-s3.md, pesquisa-web.md
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `roadmap-gravar.sh` · verbo `anexo` | grava um documento de apoio da frente na padrão | Python 3.9 stdlib dentro do bash |
| `roadmap-gravar.sh` · `varrer()` | a varredura antes de enviar, no anexo e na investigação | `docs-varredura.sh` (subprocesso) e `docs-varredura.py` (importado no não conferido) |
| `roadmap.sh` · `ficha --prompt` | acrescenta a linha dos anexos ao Prompt de início | `git ls-tree` na mesma ref da ficha |
| `sdd-roadmap` 1.7.0 | diz ao agente quando usar o verbo e onde pedir o OK | texto da skill |

---

## Key Decisions

### Decision 1: O verbo `anexo` segue o caminho do `investigacao`

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o gravador já tem um verbo de documento por frente (`investigacao`) com fetch, índice temporário,
commit sobre a padrão, ensaio sem `--push`, refazer uma vez no push recusado e parada quando outra sessão mexeu no
mesmo documento (`roadmap-gravar.sh:806-946`).

**Choice:** `anexo` entra em `VERBOS` e `PERMITIDAS` (`--de`, `--nome`, `--aceito-nao-conferido`), exige 1 posicional
no molde `ID` e `--de`. `aplicar()` trata `anexo` como `ficha`/`investigacao` (`f.bloco(fid)` confere que a frente
existe e devolve o texto sem mudança). O caminho é `sdd/anexos/<ID>/<nome>.<ext>` (`CAMINHO_ANEXO`, em
`preparar()`); a mensagem do commit é `roadmap: anexo <ID> <nome>.<ext>`. No laço: `anexo_atual = doc_em(base,
CAMINHO_ANEXO)`, o mesmo teste de "o 1º envio tinha entrado" e de "mudou na padrão" que a investigação usa (a tupla
`primeiro` ganha o 9º elemento), `fim(10)` com o mesmo conteúdo, `del arquivos[FILA]` e o diff no ensaio. O texto é
normalizado como a investigação (CRLF → LF, `\n` no fim) e nunca tem o `{{CODIGO}}` trocado: é gravado como veio.

**Rationale:** cada garantia do D-6 já está provada para a investigação; copiar o caminho é herdar os testes.

**Alternatives Rejected:** 1. um script novo só para anexos — rejeitado porque duplicaria fetch, commit e retentativa,
o que a F33 S2 juntou num lugar só · 2. guardar o anexo na ficha — rejeitado no brainstorm (abordagem C).

**Consequences:** o gravador cresce (~60 linhas) · o anexo herda o comportamento conhecido em concorrência.

### Decision 2: O nome do anexo

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o nome vira caminho no repositório (S17) e é a única descrição que a sessão nova vê.

**Choice:** `nome_anexo(nome, caminho)`: base = `--nome` ou o nome do arquivo sem a última extensão; `unicodedata`
NFKD sem as marcas de acento; minúsculas; todo caractere fora de `[a-z0-9]` vira `-`; hífens repetidos viram um;
sem hífen nas pontas; corte em 60 (e de novo sem hífen no fim). Vazio ⇒ recusa 2. Extensão = a do arquivo do `--de`,
em minúsculas; sem extensão ⇒ `md`; fora de `md txt csv json yaml yml` ⇒ recusa 2. O `--nome` do anexo não passa
pela regra de "R$" das chaves públicas (ele não sai no quadro, e a redução tira o `$`).

**Rationale:** um molde fechado elimina `..`, barra, espaço e acento do caminho e dá um nome legível na lista.

**Alternatives Rejected:** 1. aceitar o nome como veio e só recusar o perigoso — rejeitado porque deixa nomes que
quebram no Windows (`:`), e cada caso vira uma regra · 2. gravar tudo como `.md` — rejeitado no Define.

**Consequences:** `Pesquisa Web (13-12).MD` vira `pesquisa-web-13-12.md` · nomes que só diferem em acento colidem
(e o 2º troca o 1º, como regravar o mesmo nome).

### Decision 3: A varredura no gravador, e o não conferido com as regras próprias

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o gravador escreve no índice e envia: o pre-commit não roda. O `docs-varredura.sh --pasta` já é o juiz
dos documentos (segredo pelo gitleaks; e-mail, CPF/CNPJ, certificado, chave privada e compactado por regras
próprias), mas sem o gitleaks sai 2 antes de aplicar as regras próprias (`docs-varredura.py:339-343`), o que a
governança (G16) apontou.

**Choice:** `varrer(texto, rel, rotulo)`, chamado uma vez antes do laço para `INVEST_NOVA` (rel = `<ID>.md`, rótulo "a
investigação") e para o anexo (rel = `<nome>.<ext>`, rótulo "o anexo"): grava os bytes num `tempfile.mkdtemp` com o
nome `rel` e roda `<bash> <SDD_ROADMAP_BIN>/docs-varredura.sh --pasta <tmp>`, com `stdout+stderr` juntos,
`encoding="utf-8"`.
- **0** ⇒ segue.
- **1** ⇒ repassa as linhas que começam por `🔴` e `   …` com `rel` trocado pelo rótulo, e `recusa(...)` (exit 2):
  "a varredura achou dado que não pode ficar público em <rótulo>; nada foi enviado", conserto "tire o dado (o trecho
  não é mostrado de propósito) e rode de novo; um CPF/CNPJ de exemplo pode ser dispensado com
  `docs-varredura: aceito — <motivo>` na linha".
- **`.sh` ausente** (projeto que copiou só o gravador) ⇒ `recusa` (2) com e sem a opção: a varredura não está
  instalada, e nada pode ser conferido. Conserto: "copie sdd/bin/docs-varredura.sh e docs-varredura.py do SDD Open
  para o lado do gravador".
- **2** ⇒ sem `--aceito-nao-conferido`: `recusa` com o conserto "instale o gitleaks (brew install
  gitleaks) e rode de novo; ou, com o OK da pessoa, passe --aceito-nao-conferido". Com a opção: importa
  `docs-varredura.py` (`importlib.util.spec_from_file_location`, como `scripts/docs-migracao.py:51-53`) e roda
  `regras_do_arquivo(rel, dados, False)`; achado ⇒ a mesma recusa do 1; limpo ⇒ imprime
  `⚠️  a busca de segredo (gitleaks) não rodou em <rótulo>; as outras regras da varredura passaram.` e segue. Sem o
  `.py` ao lado (ou a importação falhando) ⇒ recusa mesmo com a opção, pelo mesmo motivo.
- Outro exit ⇒ `uso` (64) com a 1ª linha da saída.

**Rationale:** o juiz é um só (a varredura dos documentos); o gravador não ganha regra própria. Importar a função dá
as regras próprias sem mudar a interface do `docs-varredura`.

**Alternatives Rejected:** 1. opção nova `--sem-gitleaks` no `docs-varredura` — rejeitada porque muda o contrato de
um script que o publish-gate e a migração usam · 2. reimplementar as regras no gravador — rejeitada: dois juízes
divergem (landmine da F53).

**Consequences:** cada gravação de anexo ou investigação custa uma chamada do gitleaks (~0,1 s) · a investigação
antiga que tinha um e-mail de pessoa passa a ser recusada ao regravar, o que é o objetivo.

### Decision 4: A lista no Prompt de início

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a sessão nova recebe só o Prompt de início (`roadmap.sh ficha <ID> --prompt`, I-40).

**Choice:** depois de `print(prompt)`, `git ls-tree --name-only REF -- sdd/anexos/<ID>/`; os nomes (só os arquivos
diretos, `os.path.basename`) em ordem alfabética. Com algum: uma linha em branco e
`Anexos da frente (sdd/anexos/<ID>/): a.md, b.md`. Sem nenhum, ou `ls-tree` falhando: a saída de hoje. O `FICHA_ID` já
passa pelo molde `ID` (`roadmap.sh:280`). O `ficha` sem `--prompt`, o `estado` e o `quadro` não mudam.

**Rationale:** uma fonte (a pasta), e a sdd-new-session não muda.

**Alternatives Rejected:** 1. lista também no `estado` — rejeitada por YAGNI; o prompt é onde a sessão nova lê ·
2. chave na fila — rejeitada no brainstorm (B).

**Consequences:** o Prompt de início ganha uma linha quando há anexos; quem compara o prompt letra a letra (nenhum
teste hoje) veria a diferença.

### Decision 5: Skill, docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o verbo só é usado se a `sdd-roadmap` disser quando; LM-038 (teto de 500 linhas) e LM-061 (versão
fixada em teste).

**Choice:** `sdd-roadmap` 1.6.0 → 1.7.0 (`version:` e a linha de versão da 1ª resposta): o verbo na lista dos
verbos e um parágrafo **Documento de apoio (anexo)**: quando a conversa levantou um documento que a frente vai
precisar (insumo, pesquisa com as fontes, avaliação, desenho de uma fatia), grave-o com `anexo <ID> --de <arquivo>`
antes de encerrar a sessão; o OK antes do `--push`; `--aceito-nao-conferido` só com o OK explícito da pessoa, dizendo
o que não foi conferido. Uso (`-h`) do gravador com o verbo e a opção. `docs/fronts-queue.md` e
`docs/pt-BR/fronts-queue.md`: a linha do verbo na tabela e um item **Anexos** na convenção dos documentos. O Open sai
na próxima versão livre (v2.53.0 hoje), conferida na release.

**Rationale:** o mesmo raio das fatias da F40 e da F53.

**Alternatives Rejected:** 1. mudar a `sdd-new-session` — desnecessário (Decision 4).

**Consequences:** `grep -rnF '"1.6.0"' tests` antes do gate (LM-061).

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `sdd/bin/roadmap-gravar.sh` | Modify | verbo `anexo`, `nome_anexo`, `varrer`, `--aceito-nao-conferido` (anexo, investigacao, incluir), uso | `sdd/bin/docs-varredura.sh` (existe) |
| 2 | `sdd/bin/roadmap.sh` | Modify | a linha dos anexos no `ficha --prompt`; uso | — |
| 3 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.7.0: o verbo e quando usar | 1 |
| 4 | `docs/fronts-queue.md` | Modify | o verbo e a convenção dos anexos | 1, 2 |
| 5 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 1, 2 |
| 6 | `tests/test_f62_anexo.py` | Create | AT-001 a AT-010 | 1, 2, 3, 4, 5 |
| 7 | `MANIFEST.txt` | Modify | a linha do teste novo | 6 |

**Total Files:** 7

---

## Landmines aplicáveis

Varredura rodada em 2026-12-13 com os termos roadmap-gravar, roadmap.sh, gitleaks, varredura, MANIFEST,
check-versions, fixture, PATH, Windows, UTF-8, ls-tree, SKILL.md e docs/.

| LM | Veredito | Como |
|----|----------|------|
| LM-020 (sonda que escreve a chave por extenso no log) | ✔ tratado | o teste monta o cabeçalho de chave privada e o segredo em tempo de execução; nenhum arquivo de evidência traz o valor |
| LM-054 (fixture com forma de chave) | ✔ tratado | o segredo de teste do AT-005 é montado por concatenação no teste (`"sk-" + "live_" + …`, descrito em palavras no texto); o CPF de teste é calculado pelo dígito verificador em tempo de execução |
| LM-012 (11 dígitos seguidos barram o publish-gate) | ✔ tratado | o CPF válido do teste nasce em tempo de execução, nunca escrito no arquivo |
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #7 no mesmo commit do teste |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | `grep -rnF '1.6.0' tests` antes do gate |
| LM-038 (teto de 500 linhas da SKILL.md) | ✔ tratado | `sdd-roadmap` tem 304 linhas; o parágrafo novo cabe |
| LM-034 (PATH de links no Windows) | ✔ tratado | "sem gitleaks" pelo `path_restrito(..., ausentes=("gitleaks",))` de `tests/apoio.py`, com pulo por constante quando a pasta traz o gitleaks |
| LM-014 (subprocess sem encoding) | ✔ tratado | `varrer()` e os testes passam `encoding="utf-8", errors="replace"` |
| LM-042 (plataforma por `os.name`) | ✔ tratado | só as constantes de `tests/apoio.py` |
| LM-072 (ler de volta arquivo gravado pelo próprio script) | N.A. | o gravador lê o `--de` que a pessoa passa e a pasta temporária que ele mesmo criou com `mkdtemp`; nada fora disso é lido de volta |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando e o texto da skill que os chama).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 7 | o repositório não tem agentes especialistas; o Build faz direto |

---

## Code Patterns

### Pattern 1: o nome do anexo

```python
import unicodedata
EXT_ANEXO = ("md", "txt", "csv", "json", "yaml", "yml")

def nome_anexo(nome, caminho):
    arq = os.path.basename(caminho)
    raiz_nome, ext = os.path.splitext(arq)
    ext = ext[1:].lower() or "md"
    if ext not in EXT_ANEXO:
        recusa("a extensão .%s não é de texto que o anexo aceite; nada foi enviado" % ext,
               "salve o documento como %s e rode de novo." % ", ".join("." + e for e in EXT_ANEXO))
    base = nome if nome is not None else raiz_nome
    base = "".join(c for c in unicodedata.normalize("NFKD", base) if not unicodedata.combining(c)).lower()
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:60].strip("-")
    if not base:
        recusa("o nome do anexo ficou vazio (só letras sem acento, números e hífen valem); nada foi enviado",
               "passe um nome em --nome, ex.: --nome pesquisa-web.")
    return base, ext
```

### Pattern 2: a varredura

```python
def varrer(texto, rel, rotulo):
    d = tempfile.mkdtemp(prefix="sdd-roadmap-varredura-")
    try:
        with open(os.path.join(d, rel), "wb") as h:
            h.write(texto.encode("utf-8"))
        sh = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "docs-varredura.sh")
        if not os.path.isfile(sh):
            recusa("o docs-varredura não está ao lado do gravador: nada pode ser conferido; nada foi enviado", "…")
        p = subprocess.run([os.environ.get("SDD_ROADMAP_BASH") or "bash", sh, "--pasta", d], stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        rc, saida = p.returncode, p.stdout
        if rc == 0:
            return
        if rc == 1:
            achados(saida, rel, rotulo)                  # repassa 🔴 com o rótulo e recusa
        if rc != 2:
            uso("a varredura saiu %d: %s" % (rc, (saida.strip().splitlines() or ["?"])[0]), "…")
        if "--aceito-nao-conferido" not in OPC:
            recusa("a varredura não conferiu %s (sem o gitleaks); nada foi enviado" % rotulo, "…")
        regras = regras_proprias()                       # importlib do docs-varredura.py; None sem ele
        if regras is None:
            recusa("sem o docs-varredura ao lado do gravador, nada pode ser conferido; nada foi enviado", "…")
        lista = regras(rel, texto.encode("utf-8"), False)
        if lista:
            achados("\n".join("🔴 %s · %s" % ("%s:%d" % (r, n) if n else r, regra) for r, n, regra in lista), rel, rotulo)
        print("⚠️  a busca de segredo (gitleaks) não rodou em %s; as outras regras da varredura passaram." % rotulo)
    finally:
        shutil.rmtree(d, ignore_errors=True)
```

### Pattern 3: a linha do prompt

```python
print(prompt)
rc, nomes, _ = git("ls-tree", "--name-only", REF, "--", "sdd/anexos/%s/" % FICHA_ID)
anexos = sorted(os.path.basename(n) for n in nomes.splitlines() if n.strip()) if rc == 0 else []
if anexos:
    print("")
    print("Anexos da frente (sdd/anexos/%s/): %s" % (FICHA_ID, ", ".join(anexos)))
sys.exit(0)
```

candidato a pattern: gravador de documento da frente (investigação, conta, anexo seguem o mesmo esqueleto).

---

## Data Flow

```text
1. --de <arquivo>  ──▶ bytes ──▶ UTF-8? não vazio? sem \0? ≤ 100 KB? ──▶ texto normalizado
2. texto ──▶ pasta temporária/<nome>.<ext> ──▶ docs-varredura.sh --pasta ──▶ 0 | 1 | 2
3. fetch origin/<padrão> ──▶ fila tem <ID>? ──▶ anexo_atual
4. índice temporário = árvore da padrão + sdd/anexos/<ID>/<nome>.<ext> ──▶ commit-tree ──▶ push (só com --push)
5. roadmap.sh ficha <ID> --prompt ──▶ ficha da ref ──▶ prompt + ls-tree sdd/anexos/<ID>/ ──▶ linha dos anexos
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| remoto `origin` | `git fetch`/`git push` (o caminho de hoje) | a do git da pessoa, `GIT_TERMINAL_PROMPT=0` |
| `gitleaks` | via `docs-varredura.sh` | nenhuma |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | gravador e leitor sobre um remoto temporário (base `test_f38_ficha_da_frente.Base`) | `unittest` | AT-001 a AT-009 |
| Texto | `-h`, skill, docs | `unittest` | AT-010 |
| Regressão | suíte inteira | `unittest discover` | 0 regressões |

`tests/test_f62_anexo.py`, uma classe por AT (`AT001_…` a `AT010_…`):
- AT-001: grava com `--push` (1 commit novo, a mensagem, só o caminho do anexo no topo, a fila igual, `git status`
  da pasta `a` limpo); sem `--push`, 0 commit e o diff na saída. Com as amostras `PESQUISA_F33_ROADMAP.md` e
  `ESCOPO_F33_ROADMAP.md` (lidas do repositório, copiadas para a pasta temporária).
- AT-002: `Pesquisa Web (13-12).MD` → `pesquisa-web-13-12.md`; `--nome "Desenho da Fatia 3"` → `desenho-da-fatia-3.md`;
  `catalogo.CSV` → `catalogo.csv`; sem extensão → `.md`; nome de 80 letras → 60.
- AT-003: dois anexos, regrava um: o outro tem o mesmo blob; mesmo conteúdo → 10 e 0 commit.
- AT-004: frente inexistente, vazio, Latin-1, byte nulo, 100 KB + 1, `.pdf`, `--nome "!!!"`, ID `../x` → recusa e
  0 commit.
- AT-005: e-mail de pessoa, CPF válido (calculado), cabeçalho de chave privada (montado), segredo do gitleaks
  (montado): recusa 2, a regra na saída, o valor fora da saída e fora do caminho temporário; o mesmo para
  `investigacao` e `incluir --investigacao`; a dispensa `docs-varredura: aceito — exemplo` deixa o CPF passar.
- AT-006: PATH sem o gitleaks: recusa 2; com `--aceito-nao-conferido`, o limpo grava com a linha ⚠️, e o CPF e a
  chave privada continuam recusados; cópia do gravador e do `roadmap.sh` numa pasta sem o `docs-varredura.*`:
  recusa 2 com e sem a opção.
- AT-007: com 2 anexos, a última linha do prompt; sem anexo, a saída igual à de antes (o mesmo texto do prompt).
- AT-008: o molde da F40 (`git push` de outra sessão entre a 1ª tentativa e a 2ª por um gancho `pre-receive` que
  recusa a 1ª): anexo mudado ⇒ 20; anexo igual ao pedido ⇒ 0 "já tem esta mudança".
- AT-009: `quadro --json` e `estado --json` iguais com e sem `sdd/anexos/` na padrão; nenhum nome de anexo nem
  conteúdo na saída.
- AT-010: termos no `-h`, na skill (`anexo <ID> --de`, `sdd/anexos/<ID>/`, `--aceito-nao-conferido`, "OK") e nas duas
  docs.

**Sabotagens** (publicação e dado: o anexo vai para um repositório público):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `sdd/bin/roadmap-gravar.sh` | `        if p.returncode == 1:` | `        if p.returncode == 99:` | o e-mail e o CPF passam e o commit entra |
| AT-006 | `sdd/bin/roadmap-gravar.sh` | `        lista = regras(rel, dados, False)` | `        lista = []` | o CPF passa com `--aceito-nao-conferido` |
| AT-002 | `sdd/bin/roadmap-gravar.sh` | `re.sub(r"[^a-z0-9]+", "-", base)` | `re.sub(r"[ ]+", "-", base)` | o nome com `..` e barra vira caminho fora da pasta da frente |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| frente fora da fila, texto inválido, nome vazio, extensão fora da lista | `recusa` (2) com o conserto | Não |
| varredura VERMELHO | `recusa` (2), sem o trecho | Não |
| varredura NÃO CONFERIDO | `recusa` (2) salvo a opção; regras próprias com a opção | Não |
| `docs-varredura.sh` ou `.py` ausente | `recusa` (2), com e sem a opção | Não |
| push recusado | busca e refaz uma vez; anexo mudado por outra sessão ⇒ 20 | 1 vez |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova; o `project.default_branch` de sempre |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — o verbo não usa segredo; o acesso ao remoto é o do git da pessoa.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco; o anexo é visto por quem lê o repositório e muda por
   quem envia à padrão, pelo gravador, com o OK.
3. **Credencial de cada agente ou integração:** N.A. — o agente roda o gravador com o git da pessoa; o `--push` e o
   `--aceito-nao-conferido` pedem o OK dela (skill).
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum aplicado; S10 e S17 já atendidos pelos AT-005/006 (varredura antes do envio,
   sem mostrar o trecho) e AT-002/004 (nome reduzido a `[a-z0-9-]`, ID no molde, extensão de lista fechada).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

O gravador imprime, como sempre, uma linha 🛑 e uma → por recusa e `RESULTADO:`; as linhas 🔴 da varredura com o
rótulo; a linha ⚠️ quando o gitleaks não rodou.

---

## Advisor Ledger

Rodada D1 (2026-12-13, `sdd/reports/reviews/EXTERNAL_REVIEW_20261213-125539`): revisor `codex` (gpt-6.1-sol); o
auditor `openrouter:deepseek/deepseek-v4-flash` não rodou (exit 65, `OPENROUTER_API_KEY` fora do ambiente desta
sessão). Diversidade: nenhuma (só o revisor). O `review-design` disse dispensável; rodada assim mesmo, porque o verbo
grava num repositório que pode ser público.

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|
| R1 | O DESIGN deixava seguir sem o `docs-varredura.sh` com a opção e o `.py` presente, contra o AT-006 | HIGH | APLICADA | Decision 3 e Pattern 2: `.sh` ausente recusa com e sem a opção |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | design-agent | R1 da revisão externa aplicada (`.sh` ausente recusa sempre) |
| 1.0 | 2026-12-13 | design-agent | Decisions 1 a 5, manifest de 7 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE.md`
