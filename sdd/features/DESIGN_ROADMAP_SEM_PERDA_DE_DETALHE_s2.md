# DESIGN: ROADMAP_SEM_PERDA_DE_DETALHE_s2 — fatia 2, o verbo decisao

> Como o gravador ganha o verbo `decisao` (uma linha por acréscimo em `sdd/decisoes/<ID>.md`) e o leitor ganha o
> comando `decisoes` e as decisões que valem no Prompt de início. Contrato:
> `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md` (AT-001 a AT-010).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | ROADMAP_SEM_PERDA_DE_DETALHE_s2 (frente F62, fatia 2) |
| **Código** | F62.1/s2 |
| **Date** | 2026-12-13 |
| **Author** | design-agent (pipeline autônomo a pedido do Roberto) |
| **DEFINE** | `sdd/features/DEFINE_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md` (v1.1) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
pessoa + agente (sdd-roadmap)
   │  decisao F62 --texto "…" [--decidida] [--por X] [--substitui DEC-n | --confirma DEC-n --por X] [--data d]
   ▼
roadmap-gravar.sh ──importa──► sdd/bin/decisoes.py  (ler, vale, nova_linha, juntar: o molde num lugar só)
   │  busca origin/main ─► lê sdd/ROADMAP.md (a frente existe?) e sdd/decisoes/F62.md (código, quem vale)
   │  varre a linha nova (docs-varredura; a dispensa "docs-varredura: aceito" é recusada antes)
   │  monta o commit só com sdd/decisoes/F62.md (arquivo antigo + 1 linha) ─► --push
   ▼
origin/main: sdd/decisoes/F62.md
   ▲
roadmap.sh ──importa──► sdd/bin/decisoes.py
   ├─ ficha F62 --prompt   prompt · anexos · "Decisões da frente …" (decididas, depois propostas que valem)
   ├─ decisoes F62         todas as linhas, com "vale" ou "substituída por DEC-m"
   └─ decisoes --checar <arquivo>   0 no molde · 2 com a linha e o motivo
quadro / quadro --json: nunca lê sdd/decisoes/ (D-6)
```

---

## Components

| Componente | Papel |
|---|---|
| `sdd/bin/decisoes.py` | módulo puro (stdlib): o molde da linha, a leitura do arquivo, quem vale, a linha nova e o arquivo novo |
| `sdd/bin/roadmap-gravar.sh` | o verbo `decisao`: opções, regras, varredura, commit e reenvio |
| `sdd/bin/roadmap.sh` | `decisoes <ID>`, `decisoes --checar <arquivo>` e o bloco das decisões no `ficha --prompt` |
| `sdd-roadmap` (skill) | quando usar; proposta por padrão; o OK antes do envio |

---

## Key Decisions

### Decision 1: O verbo `decisao` segue o caminho do `anexo`, por acréscimo

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o `anexo` já grava um documento da frente num commit só, sem mexer na fila, de qualquer pasta.
**Choice:** `decisao <ID>` lê `sdd/decisoes/<ID>.md` da `origin/<padrão>` buscada, acrescenta 1 linha (ou cria o
arquivo com o cabeçalho) e monta o commit só com esse arquivo, mensagem `roadmap: decisao <ID> DEC-<n>`. A fila é lida
só para conferir que a frente existe.
**Rationale:** o mesmo caminho testado: ensaio sem `--push`, índice temporário, push sem força.
**Alternatives Rejected:** 1. escrever na ficha — rejeitada no brainstorm (o verbo `ficha` troca tudo). 2. chave na fila — várias linhas não cabem.
**Consequences:** a linha antiga nunca muda (o arquivo novo = o antigo byte a byte + a linha); ganha-se a garantia de
acréscimo que a ficha não tem.

### Decision 2: Um módulo só para o molde, `sdd/bin/decisoes.py`

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o gravador escreve a linha e o leitor a lê; dois parsers descolam (a I-45 em miniatura).
**Choice:** `decisoes.py`, importado pelos dois com `importlib` a partir da pasta do script (`SDD_ROADMAP_BIN`), como o
`docs-varredura.py`. Funções: `ler(texto) -> (linhas, erros)`, `vale(linhas) -> {código: substituta ou None}`,
`nova_linha(...)`, `juntar(texto_antigo, linha, id)`. Sem o módulo ao lado: o gravador recusa (64, com o conserto);
o `ficha --prompt` imprime `⚠️ não consegui ler as decisões da frente: falta sdd/bin/decisoes.py ao lado do
roadmap.sh` quando a frente tem o arquivo, nunca o omite em silêncio.
**Rationale:** um juiz só; o padrão já existe na casa.
**Alternatives Rejected:** 1. parser duplicado nos dois heredocs — dois donos. 2. o gravador chamar `roadmap.sh decisoes --checar` e reimplementar o resto — metade do parser em cada lado.
**Consequences:** 1 arquivo novo no MANIFEST (LM-037).

### Decision 3: O molde da linha

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** o texto pode ter ` · ` (o repositório usa o sinal em todo lugar).
**Choice:** `^- DEC-(n) · (AAAA-MM-DD) · (decidida por Q|proposta por Q|proposta) · (resto)$`, `Q` sem `·`; do resto,
um ` · substitui DEC-(m)` no fim vira a substituição. O texto não pode terminar em `· substitui DEC-<n>` (recusado no
gravador). Outras linhas aceitas: o título `# …`, comentário `<!-- … -->` numa linha e linha em branco. O `--checar`
reprova: linha fora disso, código repetido, `substitui` de código inexistente ou não anterior, e duas linhas
substituindo o mesmo código.
**Rationale:** os 3 primeiros campos pela posição; o fim pela âncora; o `--por` sem `·` fecha a ambiguidade.
**Alternatives Rejected:** 1. proibir `·` no texto — atrito à toa. 2. JSON por linha — ilegível para quem abre o arquivo.
**Consequences:** um texto que termine de verdade em "substitui DEC-2" precisa ser reescrito.

### Decision 4: Varredura da linha, sem a dispensa

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** G14 aplicado: a dispensa `docs-varredura: aceito` na mesma linha deixaria um CPF válido passar para sempre.
**Choice:** o gravador recusa (2) texto ou `--por` que contenha `docs-varredura:` (sem diferenciar maiúsculas), antes
da varredura; depois passa a linha nova, sozinha, pelo `varrer()` existente (rótulo "a decisão"), com o mesmo
tratamento de NÃO CONFERIDO e `--aceito-nao-conferido`. No `--confirma`, a linha nova (com o texto copiado) também é
varrida.
**Rationale:** reusa a recusa testada da s1 e fecha a brecha que o revisor achou.
**Alternatives Rejected:** 1. aceitar a dispensa — o G14 aberto. 2. varrer o arquivo inteiro — as linhas antigas já foram varridas; uma dispensa antiga reprovaria toda gravação nova.
**Consequences:** um CPF de exemplo não entra em decisão; vai num anexo, com a dispensa.

### Decision 5: Reenvio por acréscimo

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** no `anexo`, mudança de outra sessão no mesmo arquivo para (20), porque regravar apagaria a dela.
Acrescentar não apaga.
**Choice:** na 2ª tentativa, com o arquivo mudado: se ele já tem uma linha igual à pedida (sem contar o código) e
o topo da padrão é o nosso commit ou o conteúdo veio de outra sessão, sai 0 (`ENVIADO: … já tem esta mudança`); senão
refaz a linha sobre o arquivo novo, com o próximo código, avisando `⚠️ o código mudou: DEC-3 → DEC-4 (outra sessão
gravou uma decisão)`; alvo de `--substitui` ou `--confirma` que deixou de valer ⇒ recusa 2.
**Rationale:** acréscimo é seguro de reaplicar; o código é o único que muda, como o código da frente no `incluir`.
**Alternatives Rejected:** 1. parar com 20 — obriga a pessoa a repetir algo que não conflita.
**Consequences:** o código citado no OK pode mudar; a saída diz.

### Decision 6: O que o leitor mostra

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Context:** a sessão nova recebe só o `ficha --prompt`.
**Choice:** depois do prompt e da linha dos anexos: linha em branco, `Decisões da frente (sdd/decisoes/<ID>.md):`, as
decididas que valem (a linha como está, sem ` · substitui …`) e, se houver, `Propostas, a confirmar com a pessoa:` e as
propostas que valem. Nenhuma que vale ⇒ nada. Linha fora do molde ⇒ as boas saem e, no fim,
`⚠️ sdd/decisoes/<ID>.md tem <k> linha(s) fora do molde: rode roadmap.sh decisoes <ID>`. O exit continua o de hoje.
`decisoes <ID>`: cada linha com `  → vale` ou `  → substituída por DEC-m`; sem arquivo: 11 PULADO; com erro: as linhas
e 2. `decisoes --checar <arquivo>`: 0 ou 2.
**Rationale:** decididas primeiro dizem o que vale; propostas por último dizem o que perguntar.
**Alternatives Rejected:** 1. só a contagem — o Roberto escolheu por inteiro.
**Consequences:** o prompt cresce uma linha por decisão que vale.

### Decision 7: Skill, molde, docs e versões

| **Status** | Accepted | · | **Date** | 2026-12-13 |

**Choice:** `sdd-roadmap` 1.7.1 → 1.8.0: o verbo, quando usar (uma escolha feita na conversa; proposta do agente =
`proposta`; `--decidida --por` só com a resposta da pessoa nesta conversa; `--confirma` quando ela aceita uma proposta),
a linha inteira mostrada no pedido de OK antes do `--push`, sem dado pessoal de terceiros, `--por` com o primeiro nome
ou o papel, a diferença da chave `decisao:` da fila. Molde da ficha: o comentário da seção "Decisões" aponta o verbo.
`docs/fronts-queue.md` e `docs/pt-BR/fronts-queue.md`: o verbo, o comando `decisoes`, o pedido de eliminação (G14:
reescrever o histórico é decisão do dono do repositório; o caminho com `git filter-repo` e o aviso de que clones e
forks guardam cópia) e os 2 limites. Open v2.56.0 (a v2.55.0 saiu antes por outra frente; o registro da release em `sdd/releases/`, pela sdd-release). Antes do gate: `grep -rnF '1.7.1' tests` (LM-061).
**Rationale:** o OK da pessoa é a barreira contra o `--por` inventado (limite conhecido).
**Alternatives Rejected:** 1. mexer na `sdd-new-session` — o prompt já chega por ela.
**Consequences:** a sessão que decide sabe usar o verbo.

---

## File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---------|------|-----------|--------------|
| 1 | `sdd/bin/decisoes.py` | Create | o molde da linha, a leitura, quem vale, a linha e o arquivo novos | — |
| 2 | `sdd/bin/roadmap-gravar.sh` | Modify | verbo `decisao`, opções, recusas, varredura, reenvio, uso | 1 |
| 3 | `sdd/bin/roadmap.sh` | Modify | `decisoes`, `decisoes --checar`, o bloco no `ficha --prompt`, uso | 1 |
| 4 | `sdd/templates/FICHA_FRENTE_TEMPLATE.md` | Modify | a seção "Decisões" aponta o verbo | 2 |
| 5 | `.agents/skills/sdd-roadmap/SKILL.md` | Modify | 1.8.0: o verbo e quando usar | 2, 3 |
| 6 | `docs/fronts-queue.md` | Modify | o verbo, o comando, G14 e os limites | 2, 3 |
| 7 | `docs/pt-BR/fronts-queue.md` | Modify | idem, em português | 2, 3 |
| 8 | `tests/test_f62_decisao.py` | Create | AT-001 a AT-010 | 1, 2, 3, 4, 5, 6, 7 |
| 9 | `MANIFEST.txt` | Modify | as linhas de #1 e #8 | 1, 8 |

**Total Files:** 9

---

## Landmines aplicáveis

Varredura rodada em 2026-12-13 com os termos roadmap-gravar, roadmap.sh, fila, docs-varredura, MANIFEST,
check-versions, versão da skill, modo web, UTF-8 e ficha.

| LM | Veredito | Como |
|----|----------|------|
| LM-037 (arquivo novo sem linha no MANIFEST) | ✔ tratado | #9 no mesmo commit de #1 e #8 |
| LM-061 (versão de skill fixada em teste) | ✔ tratado | `grep -rnF '1.7.1' tests` e `manifest.json`, `evals/cases.json`, `web/MODO_WEB.md`, `references/MODO_INICIANTE.md`, `scripts/starter/trocas/` antes do gate |
| LM-012 (11 dígitos seguidos barram o publish-gate) | ✔ tratado | o CPF de teste nasce em tempo de execução, como na s1 |
| LM-022 (gerador que escreve a tag em cada arquivo) | N.A. | nenhum arquivo gerado nesta fatia |

---

## Contrato de aceite

N.A. (1 camada: scripts de linha de comando e o texto da skill que os chama).

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 9 | o repositório não tem agentes especialistas; o Build faz direto |

---

## Code Patterns

### Pattern 1: o molde da linha (`decisoes.py`)

```python
LINHA = re.compile(r"^- DEC-([1-9][0-9]*) · ([0-9]{4}-[0-9]{2}-[0-9]{2}) · "
                   r"(decidida por [^·\n]+?|proposta por [^·\n]+?|proposta) · (.+)$")
SUBST = re.compile(r"^(.*) · substitui DEC-([1-9][0-9]*)$")
FIM_PROIBIDO = re.compile(r"·\s*substitui\s+DEC-[0-9]+\s*$", re.I)
```

### Pattern 2: importar o módulo ao lado

```python
def modulo_decisoes():
    caminho = os.path.join(os.environ.get("SDD_ROADMAP_BIN", ""), "decisoes.py")
    if not os.path.isfile(caminho):
        return None
    spec = importlib.util.spec_from_file_location("sdd_decisoes", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
```

---

## Data Flow

1. A pessoa (com o agente) decide; o agente monta o comando e roda sem `--push`: o diff mostra a linha.
2. Com o OK, roda com `--push`: busca, confere, varre, acrescenta, envia.
3. A sessão que abre a frente roda `ficha <ID> --prompt` (sdd-new-session) e recebe as decisões que valem.

---

## Integration Points

| Ponto | Como |
|---|---|
| `docs-varredura.sh` | o `varrer()` da s1, sem mudança |
| `sdd-new-session` | entrega o `ficha --prompt`, sem mudança |
| quadro publicado | não lê `sdd/decisoes/` |

---

## Testing Strategy

| Tipo | Escopo | Ferramenta | Meta |
|------|--------|------------|------|
| Integração | gravador e leitor sobre um remoto temporário (base de `test_f62_anexo.Base`) | `unittest` | AT-001 a AT-009 |
| Texto | `-h`, skill, molde, docs | `unittest` | AT-010 |
| Regressão | suíte inteira | `unittest discover` | 0 regressões |

`tests/test_f62_decisao.py`, uma classe por AT:
- AT-001: 1ª decisão cria o arquivo com o cabeçalho; 1 commit, a mensagem, só o arquivo no topo, a fila igual, pasta
  `a` limpa; sem `--push`, 0 commit e a linha no diff.
- AT-002: DEC-1, DEC-2, DEC-3 em sequência; as linhas antigas iguais (prefixo do arquivo); `--decidida --por Roberto`;
  `--por agente` sem `--decidida`; `--data 2026-12-13`.
- AT-003: `--substitui DEC-1`; `--confirma DEC-2 --por Roberto` com o texto idêntico (texto com ` · `).
- AT-004: a lista de recusas do DEFINE, 0 commit.
- AT-005: e-mail de pessoa e CPF válido (montados) no texto e no `--por`: 2, sem o valor na saída; a dispensa na
  linha: 2; sem gitleaks (PATH restrito): 2; com `--aceito-nao-conferido`, o limpo grava e o CPF continua recusado.
- AT-006: prompt com anexos e decisões (decidida, proposta, substituída): a ordem e as linhas; sem arquivo, igual.
- AT-007: `decisoes F1` com `vale`/`substituída por`; `--checar` em arquivo bom (0) e ruins (2: código repetido,
  substitui inexistente, linha solta).
- AT-008: gancho `pre-receive` que recusa a 1ª tentativa e injeta uma decisão de outra sessão: o código sobe e a
  saída avisa; o alvo substituído no meio: 2.
- AT-009: `quadro --json` e `estado --json` iguais com e sem `sdd/decisoes/`; `encerrar` ainda grava `decisao:` na fila.
- AT-010: termos no `-h`, na skill, no molde e nas duas docs (`decisao <ID>`, `sdd/decisoes/`, `--confirma`,
  `proposta`, `filter-repo`).

**Sabotagens** (publicação e dado: a decisão vai para um repositório público):

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| AT-005 | `sdd/bin/roadmap-gravar.sh` | `        if _v is not None and "docs-varredura:" in _v.lower():` | `        if _v is not None and "docs-varredura:X" in _v.lower():` | a dispensa passa e o CPF entra |
| AT-002 | `sdd/bin/decisoes.py` | `    return antigo + linha + "\n"` | `    return linha + "\n"` | as linhas antigas somem |
| AT-004 | `sdd/bin/roadmap-gravar.sh` | `    if ("--decidida" in OPC or "--confirma" in OPC) and QUEM is None:` | `    if False:` | `--decidida` sem `--por` grava |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| opção que falta ou junta errada, data fora do molde | `uso` (64) | Não |
| frente fora da fila, alvo inválido, texto ou `--por` inválido, data futura | `recusa` (2) com o conserto | Não |
| varredura VERMELHO, dispensa na linha | `recusa` (2), sem o trecho | Não |
| `decisoes.py` ausente | gravador: 64; leitor: linha ⚠️ | Não |
| push recusado | busca e refaz uma vez com o próximo código | 1 vez |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| — | — | — | nenhuma chave nova |

---

## Segurança

1. **Onde mora cada segredo:** N.A. — o verbo não usa segredo; o acesso ao remoto é o do git da pessoa.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco; a decisão é vista por quem lê o repositório e muda só
   por acréscimo, pelo gravador, com o OK.
3. **Credencial de cada agente ou integração:** N.A. — o agente roda o gravador com o git da pessoa; o `--push` pede o OK.
4. **Cabeçalhos e CORS do host:** N.A. — sem host.
5. **Itens aplicados no Define:** nenhum aplicado; S10 e S17 já atendidos (AT-005: varredura sem o trecho e sem a
   dispensa; AT-004: uma linha, tetos, ID no molde).

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Observability

Uma linha 🛑 e uma → por recusa e `RESULTADO:`; as linhas 🔴 da varredura com o rótulo "a decisão"; ⚠️ quando o código
muda no reenvio ou o gitleaks não rodou.

---

## Advisor Ledger

Sem rodada no DESIGN: a revisão externa roda sobre o código final, antes da release (pedido do Roberto: revisão
externa conferida antes do push).

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1 | 2026-12-13 | build-agent | o projeto não tem CHANGELOG na raiz: a versão vai no registro da release; manifest de 9 arquivos |
| 1.0 | 2026-12-13 | design-agent | Decisions 1 a 7, manifest de 10 arquivos |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_ROADMAP_SEM_PERDA_DE_DETALHE_s2.md`
