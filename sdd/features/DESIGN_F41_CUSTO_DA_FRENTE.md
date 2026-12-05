# DESIGN: F41 — Custo da frente

> Um modo novo no `custo-feature.sh` soma os relatórios da frente; o modo feature ganha as sub-linhas por modelo, o
> aviso de sessão fora da pasta e a opção de apontar a pasta das sessões; o preço do projeto mora em `sdd/precos/`.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE |
| **Date** | 2026-12-04 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](./DEFINE_F41_CUSTO_DA_FRENTE.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 sessões (~/.claude/projects/<pasta>, ~/.codex/sessions)      META.txt da revisão      sdd/traces/<F>.jsonl
          │  leitores sessao-*.py (só números)                       │                      │ marcas de fase
          │  --dir ← --dir-sessoes <agente>=<pasta> (novo)           │                      │
          ▼                                                          ▼                      ▼
 ┌──────────────────────────── custo-feature.sh <F> (modo feature) ─────────────────────────────────────┐
 │ preços: sdd/precos/ do projeto (novo, por cima) → tabela da pasta do registry → tabela do pacote      │
 │ linha por fase · ↳ modelo <agente> · <modelo> (novo) · ↳ arredondamento (novo, só se ≠ 0)            │
 │ ↳ papel … · sem fase · revisão · **total**  (iguais)                                                 │
 │ "Modelos sem preço: …" (novo) · "⚠️ Sessão fora da pasta: …" (novo, só quando fase sem mensagem)      │
 └───────────────────────────────────────┬─────────────────────────────────────────────────────────────┘
                                         ▼ sdd/reports/CUSTO_<F>.md (um por feature, gravado na release)
 roadmap.sh estado --json ──features──▶ custo-feature.sh --frente <ID> [--ficha <cópia da ficha>]  (novo)
                                         │ lê só os CUSTO_<F>.md (markdown, molde exato)
                                         ├──▶ sdd/reports/CUSTO_FRENTE_<ID>.md  (por feature, por modelo, total)
                                         └──▶ linha "- Custo da frente …" no Diagnóstico da cópia da ficha
                                                  └──▶ roadmap-gravar.sh ficha <ID> --de <cópia>  (sdd-release)
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `custo-feature.sh` modo feature | sub-linhas por modelo, arredondamento, modelos sem preço, aviso de sessão fora da pasta, `--dir-sessoes` | bash 3.2 + Python 3.9 stdlib (o núcleo que já existe) |
| `custo-feature.sh --frente` | soma os `CUSTO_<F>.md` da frente e escreve a linha da ficha | Python 3.9 stdlib, no mesmo script |
| `sdd/precos/` | preços do projeto, fora do pacote | TSV de 6 colunas, o molde da `sdd/review/precos.tsv` |
| `sdd-release`, `sdd-new-session` | a regra da pasta, o `--frente`, a linha da ficha e o aviso de modelo sem preço | texto de skill |

---

## Key Decisions

### Decision 1: O modelo sai em sub-linhas, não numa coluna nova

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** o DEFINE pede o modelo em cada linha de custo, sem mudar o formato que outros leem. As suítes da F23
leem a tabela pelas linhas de 9 colunas com o nome da fase na 1ª (`tests/test_f23_custo.py` l.75-82,
`tests/test_f23b2_papeis.py` l.140-142).

**Choice:** logo abaixo de cada linha de fase, de `sem fase` e de `revisão`, uma sub-linha de 9 colunas por modelo,
`| ↳ modelo <agente> · <modelo> | — | <tokens> | <pago> | <nominal> | — |`, em ordem de agente e modelo. As
sub-linhas ficam fora do total, como as `↳ papel …` da F23B2. Na revisão, o agente é a engine sem o sufixo
(`openrouter:x` → `openrouter`) e o modelo é o `<papel>_modelo` do META sem o ` via <provedor>`; fora do molde
`MODELO_RE`, vira `?` (S17).

**Rationale:** nenhuma linha atual muda (AT-005) e o leitor da frente acha os modelos por um prefixo fixo.

**Alternatives Rejected:**
1. Coluna `Modelos` — rejeitada porque muda as 9 colunas que os testes e quem lê o relatório esperam.
2. Uma tabela "Por modelo" separada — rejeitada porque o modelo não sairia na linha da fase, que é o pedido.

**Consequences:** o relatório fica mais comprido (até um modelo por fase); em troca, cada fase diz quem gastou.

### Decision 2: Arredondar uma vez, na escrita, e mostrar o resíduo (G09)

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** a governança (G09, aplicada pelo Roberto) mostrou que `numero()` (l.310-315) arredonda cada célula sozinha:
duas parcelas de 0,10005 viram 0,1000 + 0,1000 numa linha de 0,2001.

**Choice:** as contas seguem em `Decimal` exato; cada célula é escrita pelo `numero()` que já existe (4 casas; 6 abaixo
de 0,0001; `<0.000001` abaixo disso), sem mudar as linhas atuais. O **valor escrito** de uma célula é o número que
ela mostra, e `<0.000001` vale 0.000001 (o teto: nunca zero). Para o pago e para o nominal de cada linha com sub-linhas,
`resíduo = escrito(linha) − Σ escrito(sub-linhas)`; resíduo ≠ 0 em qualquer dos dois ⇒ uma sub-linha
`| ↳ arredondamento | — | 0 | 0 | 0 | 0 | <pago> | <nominal> | — |`, com o resíduo exato e sinal (`-0.0001`). `n/d`
não entra na conta (a parte `+ n/d` continua na linha), e a linha que é `n/d` inteira não ganha resíduo (as
sub-linhas são parte dela e também são `n/d`; revisão D1, N2). Os tokens são inteiros e fecham sempre.

**Rationale:** quem soma as sub-linhas escritas, à mão ou pelo `--frente`, chega exatamente ao valor da linha.

**Alternatives Rejected:**
1. Mais casas nas sub-linhas — rejeitada porque ainda sobra resíduo e as linhas ficam ilegíveis.
2. Dar a diferença à maior parcela (maior resto) — rejeitada porque muda o custo de um modelo sem dizer.

**Consequences:** às vezes aparece uma linha a mais; nenhuma diferença some.

### Decision 3: O total da frente soma os relatórios gravados

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** as sessões e os traces de features antigas não ficam no repositório (`sdd/traces/` está no
`.gitignore`); os `CUSTO_<F>.md` ficam.

**Choice:** `custo-feature.sh --frente <ID> [--ficha <arquivo>] [--saida <arquivo>|-]`. As features vêm do
`roadmap.sh estado --json --raiz <raiz>` (exit ≠ 0, ou frente ausente ⇒ 64 com a causa), sem repetição (G10) e só as
que casam com `FEATURE_RE`. De cada `sdd/reports/CUSTO_<F>.md`, o leitor aceita só linha de tabela com exatamente 9
células e o molde exato de cada célula (S17): rótulo `**total**`, `↳ modelo <agente> · <modelo>` ou
`↳ arredondamento`; tokens `^\d{1,15}$`; dinheiro `n/d` ou `^(-)?(≈)?(<)?\d{1,12}(\.\d{1,12})?( \+ n/d)?$`. As
`↳ papel …` são ignoradas (estão dentro das fases). Linha que não casa é ignorada e contada em "Fora da conta".
Saída: tabela por feature (do `**total**`; sem relatório ⇒ `n/d`), tabela por modelo (soma das sub-linhas;
`↳ arredondamento` vai para a linha `arredondamento`; a diferença entre o total e a soma das sub-linhas de um
relatório, inteira no relatório anterior à F41, vai para `— · sem modelo`) e o total. Assim a tabela por modelo
fecha exatamente com o total. Nenhum relatório ⇒ exit 2 sem gravar.

**Rationale:** o número da época fica preservado e o leitor não depende de dado fora do git.

**Alternatives Rejected:**
1. Recalcular das sessões — rejeitada porque as sessões antigas não estão mais nesta pasta e os traces não estão no git.
2. Ler a `ROADMAP.md` direto — rejeitada porque o `roadmap.sh` já é o leitor da fila (branch padrão, molde).

**Consequences:** relatório anterior à F41 entra só pelo total, sem modelo; os próximos entram por modelo.

### Decision 4: O preço do projeto mora em `sdd/precos/`, fora do pacote

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** `sdd/review/` entra no pacote (lista de permissão do `.gitattributes`; `SDD_ENTRADAS_PACOTE` em
`bin/lib/versao.sh` l.8, que o `init` copia e o `upgrade` regrava), e o cabeçalho da `precos-cache.tsv` diz que o pacote
não traz preço de modelo nenhum. O `sdd/config.yaml` deste repositório não é versionado, então um slot nele não
serviria às pastas das frentes.

**Choice:** sem `--precos`, o `custo-feature.sh` carrega a tabela da pasta do registry (ou a do pacote, como hoje) e,
**por cima**, `<raiz>/sdd/precos/precos.tsv` e `precos-cache.tsv`, par `agente · modelo` por par. Com `--precos`, só a
pasta dada (como hoje). `sdd/precos/` não está em `SDD_ENTRADAS_PACOTE` nem na lista de permissão do `.gitattributes`:
o `git archive` a deixa de fora (o gate confere com `test ! -e $P/sdd/precos`) e o `init` não a copia. Cada projeto
cria a sua; o cabeçalho das tabelas do pacote passa a dizer isso.

**Rationale:** o preço de vendor fica no projeto que o usa, versionado com ele, e nunca chega a quem instala o pacote.

**Alternatives Rejected:**
1. Preencher `sdd/review/precos.tsv` — rejeitada porque o preço iria no pacote para todo projeto, contra o cabeçalho.
2. Slot `custo.precos` no `sdd/config.yaml` — rejeitada porque aqui o config é local de cada pasta de frente.
3. Pasta do usuário (`~/.config/sdd/precos`) — rejeitada porque o preço não ficaria no histórico do projeto.

**Consequences:** os scripts da revisão (`adversarial-review.sh`, `eval-revisores.sh`) continuam lendo só a tabela do
pacote (fora do escopo); a revisão do Claude e da OpenRouter informa o custo, então não depende dela.

### Decision 5: Tabela de preços do projeto

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** modelos achados nos registros deste projeto em 04/12/2026 (só nomes e contagem): sessões
`claude-opus-5-5`, `claude-sonnet-5-5`, `claude-fable-5-2`, `claude-fable-5-1`, `claude-haiku-5-5`, `claude-opus-4-8`;
revisão `claude · claude-opus-5-5` e `claude-sonnet-5-5` (custo informado), `codex · gpt-6.1-sol` (assinatura) e os
da OpenRouter (custo informado). O cache criado das sessões é quase todo de validade 1 h.

**Choice:** `sdd/precos/precos.tsv` e `precos-cache.tsv` com `claude-opus-5-5`, `claude-sonnet-5-5`,
`claude-fable-5-2`, `claude-fable-5-1`, `claude-opus-5` (pedido do Roberto) e `claude-opus-4-8`, copiados de
https://platform.claude.com/docs/en/about-claude/pricing em 2026-12-04 (entrada, saída, "Cache hits and refreshes" e
"1h cache writes"). `claude-haiku-5-5` e `gpt-6.1-sol` ficam fora, com comentário: preço por faixa de tamanho do
prompt (decisão do Roberto, 04/12).

**Rationale:** nenhum preço de memória; a URL e a data ficam em cada linha.

**Alternatives Rejected:**
1. A faixa mais barata para os dois de preço por faixa — rejeitada pelo Roberto: subestimaria sem aviso.

**Consequences:** sessão ou revisão com esses dois sai `n/d` e vira aviso CONCERNS na release.

### Decision 6: Modelo sem preço numa linha própria; a release a transforma em CONCERNS

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** hoje o modelo sem preço só aparece misturado em "Fora da conta", e o papel de revisão por assinatura sem
preço sai `n/d` sem nome nenhum (`nominal_estimado` devolve `None` em silêncio).

**Choice:** um conjunto `MODELOS_SEM_PRECO` de `agente · modelo` (sessões e papel por assinatura sem preço) e a linha
`Modelos sem preço: nenhum.` ou `Modelos sem preço: <n> (<a · m>; …) — copie o preço da página oficial do fornecedor
para sdd/precos/, com a URL e a data.`, depois de "Fora da conta" (que não muda). O `--frente` junta as linhas dos
relatórios. A `sdd-release`, no pré-voo, roda `bash sdd/bin/custo-feature.sh {F} --saida -` e, com a linha ≠
`nenhum.`, registra o aviso (veredito 🟡 CONCERNS, nunca bloqueia; quem faz a release atualiza a tabela).

**Rationale:** um aviso com nome e conserto em vez de um `n/d` que ninguém lê.

**Alternatives Rejected:**
1. Exit novo para "sem preço" — rejeitada porque muda o exit que a release e o `papel-serie.sh` leem.

**Consequences:** toda release com o `codex · gpt-6.1-sol` na revisão sai CONCERNS até ele ter preço.

### Decision 7: Sessão fora da pasta — aviso claro e `--dir-sessoes`, nunca horário

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** a F42 saiu zerada porque a sessão foi aberta em outra pasta, e o relatório só disse `claude SEM REGISTRO`.
Há outras sessões rodando ao mesmo tempo em outras pastas: procurar por horário atribuiria trabalho de outra frente.

**Choice:**
- Fase marcada sem nenhuma mensagem de sessão lida ⇒ a linha, no relatório e na saída:
  `⚠️ Sessão fora da pasta: nenhuma sessão de agente aberta nesta pasta tem mensagem em <fases>. A frente se conduz
  numa sessão aberta na pasta dela, que é onde o custo procura as conversas. Se o trabalho foi feito numa sessão
  aberta em outra pasta, rode de novo apontando a pasta das sessões: custo-feature.sh <F> --dir-sessoes
  claude=<pasta> (no Claude Code, ~/.claude/projects/ seguido do caminho da pasta da sessão com cada caractere fora
  de A-Z, a-z e 0-9 trocado por -).` O exit não muda.
- `--dir-sessoes <agente>=<pasta>` (repetível, só no modo feature): o leitor `sessao-<agente>.py` roda com
  `--dir <pasta>`; o resto (marcas, janelas das fases) não muda. Agente sem leitor, pasta inexistente, valor sem `=`
  ou agente repetido ⇒ 64. O relatório diz só `Leitores de sessão: claude LIDO (pasta apontada à mão) · …`, nunca o
  caminho.
- A regra "conduza a frente numa sessão aberta na pasta dela" entra na `sdd-new-session` ("Por que cada regra existe"; a última linha do Passo 3 fica igual, porque já
  manda continuar na janela aberta na pasta da frente e os testes da F16 e F17 a fixam como texto curto), na
  `sdd-release` (pré-voo), no `MARCA_FASE.md` e na doc do custo.

**Rationale:** quem conduz sabe qual sessão fez o trabalho; o script nunca adivinha.

**Alternatives Rejected:**
1. Procurar a sessão em todas as pastas pelo horário das marcas — rejeitada: o Roberto proibiu (sessões simultâneas).
2. `--sessoes <pasta do projeto>` convertida pelo leitor — rejeitada porque o pedido é levar o `--dir` do leitor até o
   custo, que também serve a uma pasta de sessões copiada ou movida.

**Consequences:** a pasta apontada conta inteira nas janelas das fases; se nela houver outra frente no mesmo horário,
o custo a inclui. A ajuda do `--dir-sessoes` diz isso.

### Decision 8: A linha da ficha é substituída, sempre uma (G10)

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-04 |

**Context:** a release grava a ficha no fim de cada fatia; só Objetivo, Benefícios e Principais funções vão ao quadro
publicado (`roadmap.sh`, molde da ficha).

**Choice:** `--ficha <arquivo>` (só com `--frente`): na seção `## Diagnóstico` (do título até o próximo `## `), toda
linha que começa por `- Custo da frente` sai, e uma entra no fim da seção:
`- Custo da frente (AAAA-MM-DD): US$ <nominal> nominal · US$ <pago> pago · <k> de <n> features com relatório; por
modelo em sdd/reports/CUSTO_FRENTE_<ID>.md.` Sem `## Diagnóstico`, ou arquivo ilegível ⇒ 64, nada gravado. Grava por
arquivo temporário e troca. A `sdd-release` grava a ficha com `roadmap-gravar.sh ficha <ID> --de <arquivo> --push`
(coberto pelo OK da publicação: só muda a linha de custo).

**Rationale:** nunca duas linhas; o total fica onde o quadro não lê.

**Alternatives Rejected:**
1. Uma seção nova na ficha — rejeitada porque o molde tem 7 seções fixas (`roadmap.sh ficha --checar`).

**Consequences:** a linha é de máquina: editada à mão, é trocada na próxima release.

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f41_custo_da_frente.py` | Create | um `test_at0NN_*` por AT, escrito antes do conserto | (general) | None |
| 2 | `sdd/bin/custo-feature.sh` | Modify | Decisions 1 a 4 e 6 a 8 | (general) | 1 |
| 3 | `sdd/precos/precos.tsv` | Create | preço de entrada e saída do projeto (Decision 5) | (general) | 2 |
| 4 | `sdd/precos/precos-cache.tsv` | Create | preço do cache do projeto (Decision 5) | (general) | 2 |
| 5 | `sdd/review/precos.tsv` | Modify | cabeçalho: o projeto põe os seus em `sdd/precos/` | (general) | 3 |
| 6 | `sdd/review/precos-cache.tsv` | Modify | idem | (general) | 4 |
| 7 | `.agents/skills/sdd-release/SKILL.md` | Modify | regra da pasta no pré-voo, aviso de modelo sem preço, `--frente` e linha da ficha no encerramento; versão 2.27.0 | (general) | 2 |
| 8 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | regra da pasta em "Por que cada regra existe"; versão 1.14.0 | (general) | None |
| 9 | `sdd/templates/fragments/MARCA_FASE.md` | Modify | regra da pasta e o `--dir-sessoes` | (general) | 2 |
| 10 | `docs/adversarial-review.md` | Modify | seção custo-feature: `--frente`, `--ficha`, `--dir-sessoes`, `sdd/precos/`, sub-linhas, regra | (general) | 2 |
| 11 | `docs/pt-BR/adversarial-review.md` | Modify | idem, em português | (general) | 2 |
| 12 | `MANIFEST.txt` | Modify | o teste novo | (general) | 1 |

**Total Files:** 12

---

## Landmines aplicáveis

> Varredura rodada em 2026-12-04 (`playbook-lint.sh --grep`: custo-feature, precos, n/d, sessao, roadmap.sh, ficha,
> git archive, MANIFEST, check-versions, Decimal, markdown, sub-linha, --dir, trace).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---|---|---|---|
| Script que só roda num repositório git falha na cópia do gate | LM-006 | ✔ tratado | o `--frente` depende do `roadmap.sh` (git); o teste monta um repositório git temporário com a fila na `main`, e o caso sem fila confere o exit 64 **e** a causa na saída |
| Pasta liberada no `export-ignore` sem a linha da própria pasta | LM-045 | N.A. | `sdd/precos/` é para ficar **fora**; o gate prova com `test ! -e $P/sdd/precos` |
| Gate na cópia do `git archive` não vê arquivo fora do pacote | LM-050 | ✔ tratado | o teste da tabela real lê `sdd/precos/` no checkout (o CI roda a suíte no checkout); a suíte roda também no clone antes do gate verde |
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | item 12; commit antes do gate; `publish-gate` sobre o pacote montado |
| Versão de skill subida quebra teste que fixa o número | LM-061 | ✔ tratado | `grep -rnF '2.26.0' tests` e `'1.13.0'` antes do gate; trocar cada achado |
| Leitor de Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | o leitor do `--frente` aceita só o molde exato que o próprio script escreve (9 células, rótulos fixos, números com regex ancorada); um teste por forma de célula (`n/d`, `x + n/d`, `≈x`, `<0.000001`, `-x`, legado sem sub-linha, linha forjada com `|` a mais) |
| Número com 11 dígitos no pacote | LM-012 | N.A. | nenhum número longo nos arquivos do pacote; tokens das fixtures são pequenos |

---

## Contrato de aceite

Sem revisão do DESIGN em contexto fresco nesta frente (ver Advisor Ledger): nenhuma proposta de verificabilidade a
registrar.

| # | Alvo | Classe | Proposta (resumo) | Decisão | Aplicado em |
|---|------|--------|-------------------|---------|-------------|
| — | — | — | — | — | — |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 12 | script e texto do próprio pacote; sem especialista no repositório |

---

## Code Patterns

candidato a pattern: nenhum (o repositório não tem `sdd/patterns/` de camada para scripts).

### Pattern 1: valor escrito e resíduo (Decision 2)

```python
def escrito(texto):
    """Decimal que a célula mostra: n/d e a parte '+ n/d' não contam; '<0.000001' vale o teto, nunca zero."""
    m = DINHEIRO_RE.match(texto)          # ^(-)?(≈)?(<)?(\d{1,12}(?:\.\d{1,12})?)( \+ n/d)?$
    if not m:
        return Decimal(0)                  # 'n/d' inteiro
    v = Decimal(m.group(4))
    return -v if m.group(1) else v

def residuo(linha, partes, chave):
    return escrito(dinheiro(linha, chave)) - sum((escrito(dinheiro(p, chave)) for p in partes), Decimal(0))
```

### Pattern 2: preço do projeto por cima (Decision 4)

```python
def tabela_precos(nome):
    if op["--precos"]:
        return ler_tabela(os.path.join(dir_precos, nome))      # como hoje
    base = os.path.join(dir_precos, nome)
    t = ler_tabela(base if os.path.isfile(base) else os.path.join(PACOTE_REVIEW, nome))
    t.update(ler_tabela(os.path.join(raiz, "sdd", "precos", nome)))   # o projeto vence, par por par
    return t
```

### Pattern 3: linha da ficha substituída (Decision 8)

```python
ls, ini = texto.splitlines(), linhas.index("## Diagnóstico")
fim = next((k for k in range(ini + 1, len(ls)) if ls[k].startswith("## ")), len(ls))
corpo = [x for x in ls[ini + 1:fim] if not x.startswith("- Custo da frente")]
while corpo and not corpo[-1].strip():
    corpo.pop()
novo = ls[:ini + 1] + corpo + [LINHA, ""] + ls[fim:]
```

---

## Data Flow

```text
1. release da feature F → custo-feature.sh F → CUSTO_F.md (fases + ↳ modelo + ↳ arredondamento + Modelos sem preço)
2. custo-feature.sh --frente ID → roadmap.sh estado --json → features [F1..Fn] (sem repetição)
3. para cada Fi: CUSTO_Fi.md → **total** → tabela por feature; ↳ modelo / ↳ arredondamento → tabela por modelo
4. CUSTO_FRENTE_ID.md gravado; com --ficha, a linha do Diagnóstico trocada
5. sdd-release: roadmap-gravar.sh ficha ID --de <cópia> --push
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|------------------|----------------|
| `roadmap.sh estado --json` | subprocesso local | — |
| leitores `sessao-*.py` | subprocesso local (`--dir`) | — |
| `roadmap-gravar.sh ficha` | chamado pela sdd-release, não pelo script | git do usuário |

---

## Segurança

1. **Segredo:** N.A. — a feature não guarda nem lê segredo; as tabelas de preço são públicas.
2. **Quem vê e quem muda cada tabela:** N.A. — sem banco; os relatórios e a tabela de preços ficam no git do projeto.
3. **Credencial de agente ou integração:** N.A. — o script não chama modelo nem rede.
4. **Cabeçalhos e CORS:** N.A. — sem host.
5. **Itens aplicados no Define:** S17 (linha forjada) — o leitor do `--frente` aceita só linhas de 9 células com o
   molde exato de cada célula (rótulo fixo, `MODELO_RE`, agente `^[a-z][a-z0-9_-]{0,39}$`, números com regex
   ancorada em `\Z`); nome de feature fora do `FEATURE_RE` não vira caminho de arquivo; a pasta do `--dir-sessoes` e o
   texto das sessões nunca saem no relatório.

---

## Desempenho

N.A. — sem banco (linha `Desempenho` do DEFINE).

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-010, contra o script de verdade, sessões e META.txt de fixture | `tests/test_f41_custo_da_frente.py` | `python3 -B -m unittest` | um `test_at0NN_*` (ou mais) por AT, vermelho antes do conserto |
| Regressão | AT-005 | `tests/test_f23_custo.py`, `tests/test_f23b2_papeis.py`, `tests/test_f23b3_revisao.py` | idem | verdes; só o `test_f23_custo.py` muda, para ignorar as sub-linhas `↳` na lista fixa de linhas |
| Tabela real | AT-006 | `tests/test_f41_custo_da_frente.py` | idem | todo modelo da tabela com URL `https://` e data; Haiku 5.5 e gpt-6.1-sol fora, com comentário |

Casos-chave: duas parcelas de 0,10005 (G09); `--ficha` duas vezes e fila com ID repetido (G10); relatório legado; linha
forjada; fila sem a frente; `--dir-sessoes` com pasta válida, inexistente, sem `=` e agente sem leitor.

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-001` | `sdd/bin/custo-feature.sh` | `acc_soma(total, *tot)` | `pass` | o total da frente deixa de somar as features e não fecha com as linhas por modelo |
| `AT-002` | `sdd/bin/custo-feature.sh` | `falta.append(feat)` | `pass` | feature sem relatório some da lista e o total perde o `+ n/d` |
| `AT-004` | `sdd/bin/custo-feature.sh` | `if residuo["pago"] or residuo["nominal"]:` | `if False:` | a sub-linha `↳ arredondamento` some e as parcelas não fecham com a linha |
| `AT-006` | `sdd/bin/custo-feature.sh` | `t.update(ler_tabela(os.path.join(raiz, "sdd", "precos", nome)))` | `pass` | o preço do projeto não é usado e o custo sai `n/d` |
| `AT-008` | `sdd/bin/custo-feature.sh` | `if vazias:` | `if False:` | o aviso de sessão fora da pasta some |
| `AT-009` | `sdd/bin/custo-feature.sh` | `cmd += ["--dir", DIRS_SESSOES[agente]]` | `pass` | a pasta apontada não é lida e a fase continua vazia |
| `AT-010` | `sdd/bin/custo-feature.sh` | `if not x.startswith(FICHA_LINHA)` | `if True` | a 2ª rodada deixa duas linhas de custo na ficha |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| fila ilegível, sem fila ou frente ausente | exit 64 com a causa (`roadmap.sh` saiu N / frente não está na fila) | No |
| nenhuma feature da frente com relatório | exit 2 `SEM DADOS`, nada gravado | No |
| relatório ilegível ou linha fora do molde | linha ignorada, contada em "Fora da conta"; a feature fica `n/d` se o `**total**` não se lê | No |
| `--ficha` sem `## Diagnóstico` | exit 64, ficha e relatório não gravados | No |
| `--dir-sessoes` inválido | exit 64 antes de ler qualquer coisa | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `sdd/precos/precos.tsv` | arquivo TSV | ausente | preços de entrada e saída do projeto, por cima dos do registry |
| `sdd/precos/precos-cache.tsv` | arquivo TSV | ausente | preços do cache do projeto |

---

## Advisor Ledger

`sdd-fluxo.sh review-design` = EXIGIDO (3 arquivos novos). Rodada D1 (`EXTERNAL_REVIEW_20261204-092913`, revisor codex,
auditor openrouter:deepseek/deepseek-v4-flash, desempate claude; US$ 0,3865; a tentativa anterior parou por credencial,
sem custo de OpenRouter). Também em `sdd/reviews/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`.

| Nota | Severidade | Veredito | Evidência |
|------|------------|---------|-----------|
| R1@codex — falta o teste do gate | HIGH | REBATIDA_EVIDENCIA | o teste nasce no Build (DEFINE, Baseline vermelho; manifest item 1); auditor e desempate concordam |
| N1 — `sdd/precos/` ausente quebraria o script | HIGH | REBATIDA_EVIDENCIA | `sdd/bin/custo-feature.sh` l.98-103 e l.148-150: arquivo ausente vira tabela vazia |
| N2 — linha `n/d` inteira ganharia resíduo espúrio | HIGH | APLICADA | Decision 2: linha `n/d` inteira sem resíduo |

A fila já recusa feature repetida (`roadmap.sh`: "a feature … aparece duas vezes na frente"): a parte "conta uma vez"
da G10 é garantida pelo leitor da fila, e o `--frente` sai 64 com a causa (AT-003); a deduplicação no script fica como
defesa.

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.3 | 2026-12-05 | build-agent | a regra da pasta na `sdd-new-session` fica no "Por que"; a última linha do Passo 3 volta ao texto fixado pela F16/F17 |
| 1.2 | 2026-12-04 | build-agent | sabotagens com os trechos do código como foi escrito |
| 1.1 | 2026-12-04 | design-agent | revisão D1: N2 aplicada na Decision 2; sabotagem do AT-001 trocada (a fila recusa a repetida) |
| 1.0 | 2026-12-04 | design-agent | Decisions 1 a 8 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F41_CUSTO_DA_FRENTE.md`
