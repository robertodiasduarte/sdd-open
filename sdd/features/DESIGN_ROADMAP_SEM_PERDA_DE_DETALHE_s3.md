# DESIGN: ROADMAP_SEM_PERDA_DE_DETALHE_s3 — fatia 3, a fatia planejada na fila

> Como o gravador ganha o verbo `fatia` (incluir, editar, descartar em `sdd/fatias/<ID>.md`) e a conferência da própria
> versão, e o leitor ganha o comando `fatias`, as fatias na linha `fatias:` do estado, a próxima ação pela primeira
> planejada e as fatias no Prompt de início. Contrato: `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`
> (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s3 (frente F62, fatia 3) |
| **Código** | F62.1/s3 |
| **Date** | 2026-12-14 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md` (v1.2) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa + agente (sdd-roadmap)
   │  fatia F62 --nome N --entrega E [--depois-de sj] [--antes-de sj]          (incluir)
   │  fatia F62 sm [--nome|--entrega|--depois-de|--antes-de sj|--fim]          (editar)
   │  fatia F62 sm --descartar --motivo M [--data d]                           (descartar)
   ▼
roadmap-gravar.sh ──importa──► sdd/bin/fatias.py  (ler, checar, linha, aplicar: o molde num lugar só)
   │  busca origin/main ─► conferir_versao(base): gravador e vizinhos × sdd/bin/<nome> da padrão
   │      igual: segue · igual a versão antiga do histórico: recusa (2) · fora do histórico: ⚠️ e segue · ausente: segue
   │  lê sdd/ROADMAP.md (a frente e a última feature) · sdd/fatias/F62.md · ledgers e documentos da feature na padrão
   │  varre nome, o que entrega e motivo (docs-varredura; a dispensa é recusada antes)
   │  monta o commit só com sdd/fatias/F62.md ─► --push
   ▼
origin/main: sdd/fatias/F62.md
   ▲
roadmap.sh ──importa──► sdd/bin/fatias.py
   ├─ estado               "fatias:" = publicadas (como hoje) + "s<m> em construção (nome)" / "s<m> planejada (nome)"
   ├─ próxima ação         sem proxima:, "decidir a próxima fatia" vira "s<m> <nome>" da 1ª planejada
   ├─ fatias F62           publicadas fora do arquivo, depois as linhas do arquivo, com o estado derivado
   ├─ fatias --checar <a>  0 no molde · 2 com a linha e o motivo
   └─ ficha F62 --prompt   prompt · anexos · decisões · "Fatias da frente …" (as não descartadas)
quadro / quadro --json: nunca lê sdd/fatias/ (Decision 7)
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/fatias.py` | módulo puro (stdlib): o molde da linha, a leitura e a conferência do arquivo, a linha nova e o arquivo depois de incluir, editar ou descartar |
| `sdd/bin/roadmap-gravar.sh` | o verbo `fatia` (3 operações, recusas, varredura, commit, reenvio) e `conferir_versao` em todo verbo |
| `sdd/bin/roadmap.sh` | `fatias <ID>`, `fatias --checar`, o estado derivado de cada fatia, a linha `fatias:`, a próxima ação e o bloco no `ficha --prompt` |
| `sdd-roadmap` (skill) | quando usar; o OK antes do envio; descartar em vez de apagar; migração à mão; recusa por versão |
| `sdd-release` (skill) | o handoff cita `roadmap.sh fatias <ID>` em vez de reescrever a ordem |

---

## Key Decisions

### Decision 1: Um módulo só para o molde, `sdd/bin/fatias.py`

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** o gravador escreve e o leitor lê o mesmo arquivo; dois leitores do mesmo molde descolam (a lição da s2).
**Choice:** `sdd/bin/fatias.py`, importado pelos dois do mesmo jeito que o `decisoes.py` (`spec_from_file_location` a
partir de `SDD_ROADMAP_BIN`). Funções: `ler(texto) -> (fatias, erros)`, `nova_linha(...)`, `incluir(...)`,
`editar(...)`, `descartar(...)`, `juntar(antigo, linhas, fid)`. O módulo não sabe de ledger nem de git: recebe o
conjunto de códigos "de fora" (publicados) quando precisa.
**Rationale:** o mesmo molde da s2, já revisado em 7 rodadas.
**Alternatives Rejected:** 1. o molde dentro de cada script — rejeitada porque descola · 2. estender o `decisoes.py` —
rejeitada porque mistura dois arquivos com regras diferentes (acréscimo puro × lista editável).
**Consequences:** um arquivo a mais em `sdd/bin/` e no MANIFEST · um juiz só do molde.

### Decision 2: O molde da linha e do arquivo

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** a linha guarda só o que uma pessoa decide; o texto do repositório usa ` · ` em toda parte.
**Choice:** cabeçalho `# Fatias da frente <ID>`, linha em branco, o comentário do DEFINE, linha em branco; depois
`- s<m> · <nome> · <entrega>[ · depois de s<j>][ · descartada AAAA-MM-DD: <motivo>]`. A leitura tira os sufixos do fim
para o começo (primeiro o de descarte, depois a dependência); o nome é o 2º campo (sem `·`); o que entrega é o resto,
que pode ter ` · `. O `--entrega` que terminaria como sufixo é recusado (regex `FIM_PROIBIDO`). Título, comentário de uma
linha e linha em branco passam; outra linha fora do molde é erro.
**Rationale:** o leitor separa pela posição e pelos sufixos fixos, como o `substitui` da s2.
**Alternatives Rejected:** 1. proibir ` · ` no que entrega — rejeitada porque o repositório usa em todo texto · 2. o
código inteiro `F<n>.<k>/s<m>` na linha — rejeitada porque a frente com ID em texto não tem `k` e a linha fica longa.
**Consequences:** a fatia é da última feature da frente (DEFINE) · a linha cabe numa leitura.

### Decision 3: O código, o estado e a feature

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** a fila não escreve estado; a s1 de uma feature é a dos documentos sem sufixo (padrão da F41 e da F59).
**Choice:** features = todas as da linha `features:` da frente (até a versão 1.0, só a última: o raio de impacto da
release mostrou que uma frente que ganha a 2ª feature mostrava como planejado o que já tinha saído). Ocupados na padrão (gravador): os `s<m>` do arquivo, os
`slice_id` `s<m>` dos ledgers `sdd/releases/<FEATURE>/*.yaml` de cada uma, e os documentos de fase (`sdd/features`, `sdd/archive`,
`sdd/reports`) de `<FEATURE>` (s1) e `<FEATURE>_s<m>`. Código novo = 1 + o maior ocupado. Estado (leitor), por fatia
`s<m>`: `descartada` (sufixo) > `publicada` (há ledger `s<m>` da feature; o rótulo e o estado do mais recente) > `em
construção` (há documento de fase de `<FEATURE>_s<m>` — ou de `<FEATURE>` para s1 — na padrão ou na branch aberta da
frente, que o leitor já lê em `feats_da_frente`/`ARV_BRANCH`) > `planejada`.
**Rationale:** o estado nunca descola do disco; o código nunca colide com uma fatia que já tem documento.
**Alternatives Rejected:** 1. escrever o estado — rejeitada (regra da fila) · 2. só o arquivo no código — rejeitada
porque a s3 da F62 publicada e fora do arquivo receberia de novo o código s3.
**Consequences:** documento de uma fatia só na branch (não na padrão) não ocupa código no gravador; a fatia em
construção normalmente já tem linha no arquivo (é o caso a que o gravador responde) ou será publicada antes.

### Decision 4: As 3 operações e as recusas

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** decisão do Roberto: um comando por mudança, nada se apaga.
**Choice:** `POS` com 1 argumento é incluir (`--nome` e `--entrega` obrigatórios; `--depois-de`, `--antes-de`); com 2
(`s<m>`) é editar ou, com `--descartar`, descartar (`--motivo` obrigatório, `--data` opcional). Opções que não valem para
a operação ⇒ 64. Recusas (2): frente fora da fila ou sem feature; `s<m>` fora do arquivo; descartar publicada ou
descartada; editar descartada; `s<j>` que não existe (arquivo ∪ publicadas), a própria ou que fecha ciclo no arquivo;
`--antes-de` de código fora do arquivo; tetos e campos do DEFINE; data futura. Nada muda ⇒ 10. O `--nome` e o
`--motivo` do verbo `fatia` não passam pela recusa de "R$ e número" (`PUBLICAS`): a fatia não sai no quadro, como o
anexo.
**Rationale:** o padrão de opções e de saídas do gravador; a recusa diz o conserto.
**Alternatives Rejected:** 1. um verbo por operação (`fatia-incluir`…) — rejeitada porque multiplica o uso · 2. mover
separado — rejeitada pelo Roberto.
**Consequences:** o `-h` ganha 3 linhas de uso.

### Decision 5: Reenvio

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** outra sessão pode mudar o mesmo arquivo entre a busca e o push (o laço de 2 tentativas do gravador).
**Choice:** na 2ª tentativa: se a ponta da padrão é o nosso commit da 1ª, saída 0 "o 1º envio tinha entrado". Incluir:
refaz sobre o arquivo novo (código recalculado; ⚠️ "o código mudou" se mudou). Editar e descartar: se a linha `s<m>`
mudou entre as tentativas ⇒ 20 sem enviar; se o arquivo novo já é o pedido ⇒ 0; senão, reaplica (outra linha mudou, a
nossa não). Varredura de novo só se o texto a gravar mudou (o mesmo conjunto `*_VARRIDAS` da s2).
**Rationale:** acrescentar e editar uma linha não apagam o trabalho da outra sessão; mudar a mesma linha sim, e para.
**Alternatives Rejected:** 1. parar em qualquer mudança do arquivo — rejeitada porque duas sessões planejando fatias
diferentes se bloqueariam.
**Consequences:** mais um ramo no laço de envio, coberto pelo AT-007.

### Decision 6: A conferência de versão do gravador

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** I-46: um clone atrasado grava com regras velhas; decisão do Roberto: recusar só o comprovadamente velho.
**Choice:** `conferir_versao(base)`, na 1ª tentativa, logo depois de `buscar()`, em todo verbo, com e sem `--push`.
Para cada `n` em `roadmap-gravar.sh`, `roadmap.sh`, `decisoes.py`, `fatias.py`, `carteira.sh`, `docs-varredura.sh`,
`docs-varredura.py` que existe em
`SDD_ROADMAP_BIN`: `atual = git rev-parse <base>:sdd/bin/<n>` (falha ⇒ pula o arquivo); `local = git hash-object
--path=sdd/bin/<n> <arquivo>` (com os filtros do projeto: CRLF do Windows vira o blob do repositório); igual ⇒ ok;
senão, o histórico: `git log --format=%x00%cs --raw --no-abbrev --no-renames <base> -- sdd/bin/<n>` dá, por commit, os
blobs antigo e novo; `local` entre eles ⇒ velho: recusa 2 com `🛑 roadmap-gravar: o sdd/bin/<n> desta pasta é uma
versão antiga da da origin/<padrão> (trocada em <data>); nada foi enviado.` e `→ atualize esta pasta com a branch
padrão (git pull na <padrão>; numa frente, git merge origin/<padrão>) e rode de novo.`; fora do histórico ⇒
`⚠️  o sdd/bin/<n> desta pasta difere do da origin/<padrão> e não é uma versão dela: gravando com o desta pasta.` e
segue. Sem opção de dispensa.
**Rationale:** o histórico separa a cópia velha (já esteve na padrão) da cópia em desenvolvimento (nunca esteve);
`--path` aplica o `.gitattributes`/`autocrlf` do projeto (LM-064); I/O só por blob, sem texto.
**Alternatives Rejected:** 1. número de versão no gravador — rejeitada porque alguém esquece de subir, e o histórico já
é a verdade · 2. só avisar — rejeitada pelo Roberto · 3. conferir só o gravador — rejeitada porque o `roadmap.sh`
valida a fila nova (lint) e as regras dele também mudam.
**Consequences:** 5 a 10 chamadas de git a mais por gravação (medido no Build) · uma frente aberta antes de uma mudança
no gravador precisa trazer a padrão antes de gravar (é o que se quer).

### Decision 7: O que o leitor mostra, e onde

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** o `ficha --prompt` sai hoje antes de ler a fila; o estado da fatia precisa da derivação (ledgers, branch).
**Choice:** (a) `estado`: na linha `fatias:`, depois das publicadas de hoje (inalteradas), as do arquivo que não são
publicadas nem descartadas; a linha aparece também quando a frente não tem ledger e tem fatia no arquivo. (b) Próxima
ação: só onde hoje sai "decidir a próxima fatia", e só sem `proxima:`. (c) `fatias <ID>`: roda depois da derivação;
0 com a lista, 10 sem nenhuma fatia, 2 com o arquivo fora do molde (lista o que leu e as linhas 🔴), 2 com a frente fora
da fila; linhas: `s<m> · publicada <rótulo>[ (estado)] · <nome> · <entrega>[ · depois de s<j>]` (sem nome e entrega
quando só há ledger), `… · em construção · …`, `… · planejada · …`, `… · descartada <data>: <motivo> · …`; dependência que
não existe ⇒ ` ⚠️ depende de s<j>, que não existe`. (d) `ficha --prompt`: com `sdd/fatias/<ID>.md` na ref, o leitor não
sai depois das decisões: marca o pedido, segue para a fila e a derivação (só da frente pedida) e imprime o bloco antes
de sair 0; sem a fila ou sem a frente na fila, o bloco sai sem estado derivado (o que o arquivo diz: planejada ou
descartada). (e) `quadro`, `--json` e o lint da fila não leem `sdd/fatias/`.
**Rationale:** a saída sem o arquivo fica byte a byte a de hoje (AT-009); o leitor antigo nunca vê o arquivo.
**Alternatives Rejected:** 1. o `--prompt` sem estado, sempre — rejeitada porque a sessão nova precisa saber o que já
saiu · 2. derivar todas as frentes no `--prompt` — rejeitada pelo custo.
**Consequences:** o `ficha --prompt` com fatias fica mais lento (uma derivação).

### Decision 8: Skills, docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-14 |

**Context:** AT-010; LM-038 (SKILL.md até 500 linhas; a `sdd-release` está em 493); LM-061.
**Choice:** `sdd-roadmap` 1.8.0 → 1.9.0: uma seção "Fatia planejada" (quando usar; o código do gravador; o OK antes do
`--push`; descartar em vez de apagar; a migração à mão; sem dado pessoal de terceiros) e uma linha sobre a recusa por
versão antiga. `sdd-release` 2.31.2 → 2.32.0: uma frase condensada numa linha existente do handoff (cite `roadmap.sh
fatias <ID>`; não reescreva a ordem), sem passar de 500 linhas; o número trocado em `references/MODO_INICIANTE.md` e nos
9 testes que o fixam (`grep -rnF '2.31.2' tests`). `docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: o verbo, o
comando, a conferência de versão e o G14 valendo para `sdd/fatias/`. A versão do Open é a próxima livre na hora da
release (v2.57.0 no Design).
**Rationale:** a skill é quem conduz o agente; o handoff deixa de ser o 2º dono da ordem (I-45).
**Alternatives Rejected:** 1. mudar a `sdd-new-session` — rejeitada: as fatias chegam pelo `ficha --prompt` que ela já
entrega.
**Consequences:** 9 testes com o número da `sdd-release` mudam junto.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `sdd/bin/fatias.py` | Create | o molde, a leitura, a conferência e as 3 operações sobre o texto | — |
| 2 | `sdd/bin/roadmap-gravar.sh` | Modify | verbo `fatia`, `conferir_versao`, uso | 1 |
| 3 | `sdd/bin/roadmap.sh` | Modify | `fatias`, `fatias --checar`, estado da fatia, linha `fatias:`, próxima ação, bloco no `ficha --prompt`, uso | 1 |
| 4 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.9.0: a fatia planejada e a recusa por versão | 2, 3 |
| 5 | `.agents/skills/sdd-release/SKILL.md` | Modify | 2.32.0: o handoff cita a lista | 3 |
| 6 | `.agents/skills/sdd-release/references/MODO_INICIANTE.md` | Modify | o número da versão | 5 |
| 7 | `docs/fronts-queue.md` | Modify | o verbo, o comando, a conferência, G14 | 2, 3 |
| 8 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 2, 3 |
| 9 | `tests/test_f62_fatia.py` | Create | AT-001 a AT-010 | 1, 2, 3, 4, 5, 7, 8 |
| 10 | `tests/test_contrato_build_release.py`, `test_f14_drive_textos.py`, `test_f14_textos.py`, `test_f15_slots_textos.py`, `test_f18_f20_textos.py`, `test_f19_textos.py`, `test_f27_textos.py`, `test_f36s5_didatico.py`, `test_f36s6_continuo.py` | Modify | o número da `sdd-release` (LM-061) | 5 |
| 11 | `MANIFEST.txt` | Modify | as linhas de #1 e #9 | 1, 9 |
| 12 | `sdd/WORKFLOW_CONTRACTS.yaml` | Modify | os comandos, os verbos e a conferência de versão (raio de impacto da release) | 2, 3 |
| 13 | `docs/cli-conventions.md` | Modify | os exits do `fatias` e do gravador velho (idem) | 2, 3 |

**Total Files:** 13

---

## Landmines aplicáveis

Varredura rodada em 2026-12-14 com os termos roadmap, gravador, fatia, CRLF, hash-object, MANIFEST, versão, varredura,
SKILL, unittest, e-mail, teste, push, git show e Windows.

| LM | Veredito | Como |
|----|----------|------|
| LM-064 (I/O de conteúdo em modo texto troca CRLF) | ✔ tratado | `conferir_versao` só compara blobs (`hash-object --path` sobre o arquivo, `rev-parse`, `log --raw`), nenhum conteúdo passa por texto; o arquivo das fatias é escrito pelo `montar_commit` em bytes, como o das decisões |
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #11 no mesmo commit de #1 e #9 |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | `grep -rnF '2.31.2' tests` e `grep -rnF '1.8.0'` nas skills, `references/` e `web/` antes do gate (#6, #10) |
| LM-038 (SKILL.md até 500 linhas; `sdd-release` em 493) | ✔ tratado | a frase da `sdd-release` entra condensada numa linha existente; `wc -l` e `test_conversa` antes do gate |
| LM-058 (discover sem teste sai 0) | ✔ tratado | `test -f tests/test_f62_fatia.py` no gate |
| LM-012 (11 dígitos seguidos barram o publish-gate) | ✔ tratado | o CPF de teste nasce em tempo de execução, como na s1 e na s2 |
| LM-014, LM-015, LM-029 (Windows: encoding, saída, bash) | ✔ tratado | o módulo novo é importado pelos scripts que já reconfiguram a saída; os testes usam `tests/apoio.py` (BASH, `encoding="utf-8"`) |
| LM-042 (plataforma por `os.name` nos testes) | ✔ tratado | constantes de `tests/apoio.py` |
| LM-020 (segredo de teste por extenso em evidência) | ✔ tratado | o e-mail e o CPF de teste são montados no teste; os logs mostram só o comando |
| LM-046 (regex de e-mail quadrático) | N.A. | nenhuma regex de e-mail nova; a varredura é a de hoje |
| LM-048 (evidência do Windows com CRLF) | N.A. | as evidências desta fatia nascem no macOS e o `.gitattributes` já tem `-text` |
| LM-004, LM-013, LM-026, LM-027, LM-031, LM-070, LM-073, LM-078 | N.A. | migração de banco, outros tipos de teste e changelog de selo: nada disso nesta fatia |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando e o texto das skills que os chamam).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 11 | o repositório não tem agentes especialistas; o Build faz direto |

---

## Code Patterns

### Pattern 1: o molde da linha (`fatias.py`)

```python
LINHA = re.compile(r"^- s([1-9][0-9]*) · ([^·\n]*\S) · (.+)$")
DESCARTE = re.compile(r"^(.*\S) · descartada ([0-9]{4}-[0-9]{2}-[0-9]{2}): (\S.*)$")
DEPENDE = re.compile(r"^(.*\S) · depois de s([1-9][0-9]*)$")
FIM_PROIBIDO = re.compile(r"·\s*(depois\s+de\s+s[0-9]+|descartada\b.*)$", re.I)
```

A leitura: `LINHA` separa código, nome e resto; do resto, `DESCARTE` primeiro, depois `DEPENDE`.

### Pattern 2: a conferência de versão (gravador)

```python
def conferir_versao(base):
    for n in VIZINHOS:
        local = os.path.join(BIN, n)
        if not os.path.isfile(local):
            continue
        rc, atual, _ = git("rev-parse", "--verify", "-q", "%s:sdd/bin/%s" % (base, n))
        if rc != 0:
            continue
        rc, meu, _ = git("hash-object", "--path=sdd/bin/" + n, local)
        if rc != 0 or meu.strip() == atual.strip():
            continue
        quando = historico(base, n).get(meu.strip())   # {blob: data do commit que o trocou}
        if quando:
            recusa(...)          # 2, com o arquivo, a data e o conserto
        print("⚠️  …")           # fora do histórico: segue
```

`historico` lê `git log --format=%x00%cs --raw --no-abbrev --no-renames <base> -- sdd/bin/<n>`: cada blob antigo
(`:<modo> <modo> <antigo> <novo> M`) recebe a data do commit que o trocou; o blob atual nunca é "antigo".

---

## Data Flow

1. Na sessão que planeja, o agente monta o comando e roda sem `--push`: a conferência de versão roda e o diff mostra a
   linha.
2. Com o OK, roda com `--push`: busca, confere a versão, confere a fila, varre, aplica, envia.
3. A sessão que abre a frente recebe as fatias no `ficha --prompt`; o `estado` e a próxima ação mostram a ordem; a
   `sdd-release` cita `roadmap.sh fatias <ID>` no handoff.

---

## Integration Points

| Ponto | Como |
|---|---|
| `docs-varredura.sh` | o `varrer()` da s1, sem mudança |
| ledgers e documentos | lidos como hoje (`arvore`, `ler_ledgers`, `feats_da_frente`) |
| `sdd-new-session` | entrega o `ficha --prompt`, sem mudança |
| quadro publicado | não lê `sdd/fatias/` |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | gravador e leitor sobre um remoto temporário (base de `test_f62_decisao.Base`) | `unittest` | AT-001 a AT-009 |
| Texto | `-h`, skills, docs | `unittest` | AT-010 |
| Regressão | suíte inteira | `unittest discover` | 0 regressões |

`tests/test_f62_fatia.py`, uma classe por AT; ledgers e documentos semeados direto no repositório de teste
(`no_semente`), nunca pelo verbo novo:
- AT-001: 1ª fatia cria o arquivo com o cabeçalho (código s1 sem nada; s3 com ledgers s1 e s2 semeados; s4 com o
  documento `X_s3` semeado); 1 commit, a mensagem, só o arquivo no topo, a fila igual, pasta `a` limpa; `--antes-de`;
  `--depois-de`; sem `--push`, 0 commit e a linha no diff.
- AT-002: editar nome, o que entrega, tirar e pôr a dependência, `--antes-de` e `--fim`: só a linha muda; descartar
  acrescenta o sufixo e a linha fica.
- AT-003: a lista de recusas do DEFINE, 0 commit; nada muda ⇒ 10.
- AT-004: e-mail de pessoa e CPF válido (montados) no nome, no que entrega e no motivo: 2, sem o valor na saída; a
  dispensa: 2; sem gitleaks (PATH restrito): 2; com `--aceito-nao-conferido`, o limpo grava e o CPF continua recusado.
- AT-005: `fatias F1` com publicada (só ledger), publicada no arquivo, em construção (documento na padrão e, noutro
  caso, só na branch aberta), planejada, descartada e dependência que não existe (⚠️); `--checar` bom (0) e ruins (2:
  código repetido, dependência da própria linha, ciclo, linha solta).
- AT-006: estado com a linha `fatias:`; próxima ação pela 1ª planejada sem `proxima:` e pela `proxima:` com ela;
  `ficha --prompt` com o bloco depois das decisões; frente sem ledger e com fatia no arquivo.
- AT-007: gancho `pre-receive` que recusa a 1ª tentativa e injeta a mudança de outra sessão: incluir sobe o código e
  avisa; editar com a mesma linha mudada: 20; editar com outra linha mudada: grava as duas.
- AT-008: o repositório de teste ganha `sdd/bin/roadmap-gravar.sh` em 2 commits (uma versão "antiga" e a atual = a
  cópia de teste do gravador): o gravador rodado de uma pasta com a antiga ⇒ 2 e 0 commit, com e sem `--push`, também
  num verbo que não é `fatia`; uma cópia alterada fora do histórico ⇒ ⚠️ e grava; sem `sdd/bin` na padrão ⇒ sem aviso;
  arquivo com CRLF na pasta e LF na padrão (com `core.autocrlf=true`) ⇒ igual, sem aviso.
- AT-009: `quadro --json`, `estado --json`, `estado` e `ficha --prompt` iguais com e sem `sdd/fatias/` (frente sem
  fatia); `sdd/ROADMAP.md` igual depois de incluir, editar e descartar.
- AT-010: termos no `-h` dos dois scripts, nas duas skills e nas duas docs (`fatia <ID>`, `sdd/fatias/`, `--descartar`,
  `roadmap.sh fatias`, `versão antiga`, `filter-repo`).

**Sabotagens** (publicação e dado: a fatia vai para um repositório público; e o gravador velho é publicação errada):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-008 | `sdd/bin/roadmap-gravar.sh` | `        if quando:` | `        if False:` | o gravador velho grava |
| AT-004 | `sdd/bin/roadmap-gravar.sh` | o 1º `varrer(` do verbo `fatia` | um `pass` | o CPF entra no arquivo |
| AT-002 | `sdd/bin/fatias.py` | a linha que mantém as outras linhas no editar | uma que as descarta | as outras linhas somem |
| AT-001 | `sdd/bin/roadmap-gravar.sh` | a soma dos ledgers no código novo | nada | o código repete o da publicada |

O trecho exato de cada sabotagem é fixado no Build, depois de o código existir (o trecho a trocar aparece 1 vez).

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| opção que falta ou não vale para a operação, data fora do molde, código fora do molde | `uso` (64) | Não |
| frente fora da fila, fatia fora do arquivo, regra do DEFINE, data futura | `recusa` (2) com o conserto | Não |
| varredura VERMELHO, dispensa no texto | `recusa` (2), sem o trecho | Não |
| gravador (ou vizinho) igual a versão antiga da padrão | `recusa` (2) com o arquivo, a data e o conserto | Não |
| `fatias.py` ausente | gravador (verbo `fatia`): 64; leitor: linha ⚠️ no `--prompt`, 64 no `fatias` | Não |
| push recusado | busca e refaz uma vez (Decision 5) | 1 vez |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — o verbo não usa segredo; o acesso ao remoto é o do git da pessoa.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco; a fatia é vista por quem lê o repositório e muda só
   pelo gravador, uma linha por envio, com o OK.
3. **Credencial de cada agente ou integração:** N.A. — o agente roda o gravador com o git da pessoa; o `--push` pede o OK.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum aplicado; S10 e S17 já atendidos (AT-004: varredura sem o trecho e sem a
   dispensa; AT-003: uma linha, tetos, ID e código no molde).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

Uma linha 🛑 e uma → por recusa e `RESULTADO:`; as linhas 🔴 da varredura com o rótulo "a fatia"; ⚠️ quando o código
muda no reenvio, quando o gravador difere da padrão fora do histórico, ou quando o gitleaks não rodou.

---

## Advisor Ledger

Sem rodada no DESIGN: a revisão externa roda sobre o código final, antes da release (como na s2; pedido do Roberto:
revisão externa conferida antes do push).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-14 | release-agent | Decisions 3 e 6: todas as features da frente; `carteira.sh` e `docs-varredura.py` na conferência de versão |
| 1.0 | 2026-12-14 | design-agent | Decisions 1 a 8, manifest de 11 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s3.md`
