# DESIGN: F41 — Custo da frente (s3: custo no quadro)

> Fatia s3 da F41. Os DESIGNs da s1 (Decisions 1 a 8) e da s2 (Decisions 1 e 2) estão em
> `sdd/archive/F41_CUSTO_DA_FRENTE/`. Esta fatia reusa o molde das células (Decision 2 da s1, G09), o leitor
> `ler_relatorio()` do `--frente` e o slot de dois níveis do publicador (Decision 3 da F42).

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | F41_CUSTO_DA_FRENTE (slice s3) |
| **Date** | 2026-12-05 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_F41_CUSTO_DA_FRENTE.md](./DEFINE_F41_CUSTO_DA_FRENTE.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
B  custo-feature.sh <F> --regenerar --dir-sessoes claude=<pasta da frente>
     trace com marca de fase ──► fases como hoje (preços de sdd/precos/)
     trace sem marca         ──► 1 linha "sem divisão por fase" = todas as mensagens da pasta (+ ↳ modelo)
     nenhuma mensagem        ──► exit 2, CUSTO_<F>.md intacto
     sem META da revisão     ──► linha "revisão" + sub-linhas copiadas do CUSTO_<F>.md anterior (entram no total)
     trace sem volta do gate ──► linha "Voltas do Verify Gate:" copiada do anterior

C  sdd/traces/<F>.jsonl no git (.gitignore) ──► a sdd-release o commita junto com o CUSTO_<F>.md
   (fora do pacote: sdd/** export-ignore já cobre)

   custo-feature.sh --frente <ID> ──► CUSTO_FRENTE_<ID>.md: Por feature · Por fase (nova, com ↳ modelo) · Por modelo

   roadmap-publicar.sh
     roadmap.sh quadro --json (bytes) ─┬─ publicar_custo ausente/vazio ──► mesmos bytes + 1 linha "ℹ️ custo: …"
                                       ├─ nao                          ──► mesmos bytes, sem linha
                                       ├─ sim ──► para cada frente: git show <fila.commit>:sdd/reports/CUSTO_FRENTE_<ID>.md
                                       │          ──► custo-feature.sh --quadro <arquivo> (JSON do custo, ou exit 2)
                                       │          ──► frente["custo"] = objeto | null ──► json.dumps igual ao roadmap.sh
                                       └─ outro valor ──► tratado como desligado + linha com o conserto
```

---

## Components

| Componente | Mudança |
|---|---|
| `custo-feature.sh` · argumentos | `--regenerar` (sem valor); recusa sem `--dir-sessoes`, com `--saida`, sem `CUSTO_<F>.md`, ou com `--frente`/`--execucao`/`--linha-de-base`; `--quadro <arquivo>` (modo novo, sozinho) |
| `custo-feature.sh` · `modo_feature()` | com `REGENERAR`: lê só os agentes de `--dir-sessoes`; sem marca de fase, tudo em `sem divisão por fase`; sem mensagem, sai 2 sem gravar; revisão e voltas do gate do relatório anterior quando faltam |
| `custo-feature.sh` · `anterior()` (nova) | do `CUSTO_<F>.md` anterior: as linhas `revisão` + sub-linhas (texto e conta) e a linha `Voltas do Verify Gate:`, só no molde exato (S17) |
| `custo-feature.sh` · `ler_relatorio()` | também devolve as linhas de topo (fase) com as sub-linhas `↳ modelo`/`↳ arredondamento` debaixo de cada uma |
| `custo-feature.sh` · `modo_frente()` | seção `## Por fase` |
| `custo-feature.sh` · `modo_quadro()` (novo) | lê um `CUSTO_FRENTE_<ID>.md`, imprime o objeto `custo` em JSON; fora do molde, sai 2 sem imprimir nada |
| `roadmap-publicar.sh` | slot `roadmap.publicar_custo` (ou `git config --local sdd.quadro-publicar-custo`); com `sim`, acrescenta `custo` a cada frente |
| `.gitignore` | tira `sdd/traces/` |
| `sdd-release`, `sdd-handoff`, `sdd-new-session` | release: a marca vai no commit do custo; as três repetem a linha `ℹ️ custo:` do publicador |

---

## Key Decisions

### Decision 1: `--regenerar` explícito, só com a pasta apontada

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** regenerar um relatório antigo lê sessões de uma pasta que não é a desta sessão; sem marca, toda a pasta
vira custo da feature. Feito por engano (pasta padrão, outra frente), o relatório ganharia custo que não é dele.

**Choice:** flag `--regenerar`, que exige `--dir-sessoes`, exige o `CUSTO_<F>.md` existente e recusa `--saida`; lê
só os agentes apontados (o padrão da sessão atual nunca entra). Sem nenhuma marca de fase, a linha `sem divisão por
fase` (execuções 0, tempo ativo das sessões) substitui fases e `sem fase`, e o relatório diz numa linha
`Sem marca de fase: a pasta inteira das sessões, sem divisão por fase.` Sem a flag, nada muda (AT-022): fase sem marca
continua `n/d` em `sem fase` (R6 do DESIGN da F23).

**Rationale:** quem decide que a pasta é da frente é quem roda, de propósito; a regra "nunca pelo horário" fica
intacta, porque a linha não divide nada.

**Alternatives Rejected:**
1. Sem marca ⇒ pasta inteira sempre — rejeitada: um aluno sem marcas teria a pasta da sessão atual atribuída à
   feature sem saber.
2. Reconstituir as fases pela hora da skill — recusada pelo Roberto (opção A).

**Consequences:** o relatório regenerado sem marca perde a divisão por fase que o antigo tinha (com custo `n/d`);
ganha o valor em US$ e o modelo. Decisão B do Roberto.

### Decision 2: O que não se mede de novo fica como estava

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** os `META.txt` da revisão e as voltas do gate sumiram com as pastas; regenerar sem eles zeraria uma
linha que tem valor medido.

**Choice:** sem META da feature (`rev["execucoes"] == 0`) e com linha `revisão` no relatório anterior, a linha e as
sub-linhas dela são copiadas **como texto**, e a conta delas (tokens e dinheiro lidos pelo `escrito()`, execuções,
tempo) entra no `**total**`, que continua arredondado uma vez com o resíduo da s2. Sem volta no trace, a linha
`Voltas do Verify Gate:` vem do anterior. Uma linha `Mantido do relatório anterior: revisão, voltas do Verify Gate.`
diz o que veio de lá. Nenhuma mensagem de sessão lida ⇒ sai 2 antes de gravar: o anterior fica byte a byte.

**Rationale:** "n/d nunca é zero" vale também para o que já foi medido e não pode ser medido de novo.

**Alternatives Rejected:**
1. Buscar os META nos arquivos `.tar.gz` — rejeitada como regra do script (o pacote não conhece o arquivo do
   Roberto); fica possível pelo `--reviews <pasta>` que já existe.
2. Zerar a revisão — rejeitada: apaga custo medido.

**Consequences:** a linha copiada tem o preço da época (pode ter `+ n/d` de modelo hoje com preço). Dito na linha
"Mantido…".

### Decision 3: A marca vai no commit do custo

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** a marca `fim release` e o `CUSTO_<F>.md` são gravados no encerramento da release, depois do commit de
papel; é o commit seguinte (`docs({F}): … custo`) que os leva.

**Choice:** o repositório do SDD Open deixa de ignorar `sdd/traces/`; a `sdd-release` diz, no encerramento, que
`sdd/traces/{F}.jsonl` vai no mesmo commit do `CUSTO_{F}.md` e do `CUSTO_FRENTE_<ID>.md`, por nome. O pacote não
muda: `sdd/** export-ignore` já tira `sdd/traces/` do `git archive` (o gate confere com `test ! -e $P/sdd/traces`).
Nesta s3, entram no git as marcas recuperadas (F23B2, F25, F32, F33) e as da F41 e da F41S2.

**Rationale:** o arquivo só tem horário, fase, feature e exit do gate (nada da conversa, S17 do `marca-fase.sh`);
commitado junto do custo, quem regenera depois acha a marca.

**Alternatives Rejected:**
1. Só as linhas `src: fase` num arquivo à parte — rejeitada: o custo também lê as voltas do gate do mesmo arquivo, e
   dois arquivos para o mesmo trace seriam dois lugares para perder.

**Consequences:** o histórico do git ganha um JSONL por feature (centenas de bytes).

### Decision 4: `## Por fase` no custo da frente

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** o quadro quer o custo por fase com o modelo dentro; o `CUSTO_FRENTE` só tem por feature e por modelo.

**Choice:** o `ler_relatorio()` passa a devolver as linhas de topo (`define`, `design`, …, `sem fase`, `sem divisão
por fase`, `revisão`) com as `↳ modelo`/`↳ arredondamento` debaixo de cada uma (`↳ papel` fica fora, como fica do
total). A seção `## Por fase` soma por nome de fase entre as features: ordem `define`, `design`, `build`, `release`,
as outras fases em ordem alfabética, `sem fase`, `sem divisão por fase`, `revisão`; uma última linha `arredondamento`
com o que as linhas de topo não somam até o `**total**` de cada feature (a `↳ arredondamento` do total, da s2).
Fase de relatório anterior à F41 (sem `↳ modelo`) ganha a sub-linha `↳ modelo — · sem modelo`. Feature sem
relatório entra só no total, como `n/d`. G09 (governança, aplicada): cada fase
soma os valores escritos das linhas de topo das features; as `↳ modelo` dela somam as sub-linhas e a `↳ arredondamento`
de cada fase entra como sub-linha `↳ arredondamento` da fase somada, então modelos + arredondamento = fase exatamente;
a linha `arredondamento` (topo) recebe, por feature, `total escrito − Σ linhas de topo escritas` (a `↳ arredondamento`
do total da s2 cai aí). Fases + `arredondamento` = `**total**`, que tem as mesmas células do `**total**` do `## Por
modelo` (as duas seções somam os mesmos valores escritos de cada feature).

**Rationale:** reusa o leitor (LM-062) e a soma de escritos sem novo arredondamento.

**Alternatives Rejected:**
1. Ler as sessões de novo por fase — rejeitada: o `--frente` só soma relatórios (Decision 3 da s1).

**Consequences:** o `CUSTO_FRENTE` fica mais longo (uma linha por fase e modelo).

### Decision 5: O custo é acrescentado pelo publicador, por um parser do próprio custo

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** o `roadmap.sh quadro --json` é contrato (`formato: 1`, "chave só entra", o mesmo documento no `estado`),
e promete só leitura sem rede; o dado só sai do computador pelo publicador, onde mora o slot.

**Choice:** `roadmap-publicar.sh` lê `roadmap.publicar_custo` (YAML, depois `git config --local
sdd.quadro-publicar-custo`, como o comando e o token). `sim` ⇒ para cada frente, `git show
<fila.commit>:sdd/reports/CUSTO_FRENTE_<ID>.md` (o mesmo commit de onde veio a fila; sem commit, o arquivo da pasta)
para um arquivo temporário e `custo-feature.sh --quadro <arquivo>`, que imprime o objeto ou sai 2; o publicador põe
`custo` em cada frente (objeto ou `null`) e serializa com `json.dumps(..., ensure_ascii=False, indent=2) + "\n"`, o
mesmo do `roadmap.sh`. Ausente/vazio ⇒ os bytes do `roadmap.sh` intactos e a linha
`ℹ️  custo: o quadro foi sem o custo das frentes. Quem vê o quadro veria quanto o projeto gastou; para mandar, ponha
publicar_custo: sim em roadmap no sdd/config.yaml; para não ver este aviso, publicar_custo: nao.` `nao` ⇒ intactos,
sem linha. Outro valor ⇒ desligado e a linha `⚠️  AVISO · roadmap.publicar_custo: valor não reconhecido (use sim ou
nao); o quadro foi sem custo.` (o valor não é mostrado). A linha sai antes de rodar o comando e não muda o exit.

O objeto (todo valor de dinheiro como `{"texto", "valor", "nd"}`: `texto` a célula exata, `valor` o número sem `≈`,
`<` e `+ n/d` ou `null` quando a célula é só `n/d`, `nd` booleano):

```json
{"gerado": "2026-12-05", "features": {"com_relatorio": 1, "total": 1}, "parcial": true,
 "total": {"entrada": 0, "saida": 0, "cache_lido": 0, "cache_criado": 0, "pago": {…}, "nominal": {…}},
 "fases": [{"fase": "define", "entrada": 0, …, "modelos": [{"agente": "claude", "modelo": "…", "entrada": 0, …}]}],
 "modelos": [{"agente": "claude", "modelo": "…", "entrada": 0, …}]}
```

`parcial` = feature sem relatório, fase `sem divisão por fase`, modelo `sem modelo`, ou `nd` no total.

**Rationale:** o molde das células fica num lugar só (o `custo-feature.sh`, S17 e LM-062); o contrato do
`roadmap.sh` não muda; desligado, o envio é o de hoje byte a byte.

**Alternatives Rejected:**
1. `roadmap.sh quadro --json --custo` — rejeitada: o `quadro` e o `estado` deixariam de ser o mesmo documento, e o
   `roadmap.sh` passaria a ler relatório de custo.
2. Ler o `CUSTO_FRENTE` da pasta de trabalho sempre — rejeitada: a fila vem do commit da branch padrão; o custo de
   outra versão desencontraria das frentes.

**Consequences:** uma chamada do `custo-feature.sh` por frente com relatório (dezenas de ms cada).

### Decision 6: As skills repetem a linha do custo

| **Status** | Accepted | · | **Date** | 2026-12-05 |

**Context:** com exit 0 as skills não mostram nada do publicador; o aviso precisa chegar ao aluno (Clarifications).

**Choice:** na `sdd-release` (relatório final), `sdd-handoff` e `sdd-new-session`: "exit 0 com a linha `ℹ️  custo:` ⇒
repita-a (uma vez)".

**Rationale:** a decisão de ligar é do aluno; ele só decide se sabe.

**Alternatives Rejected:**
1. Perguntar ao aluno na skill — rejeitada: pergunta a cada publicação cansaria; a linha some com `nao`.

**Consequences:** sobe a versão das 3 skills (LM-061: pinos de versão nos testes).

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `tests/test_f41_s3_custo_no_quadro.py` | Create | AT-013 a AT-021 e AT-023, escritos antes do código | (general) | None |
| 2 | `sdd/bin/custo-feature.sh` | Modify | Decisions 1, 2, 4 e o `--quadro` da 5 | (general) | 1 |
| 3 | `sdd/bin/roadmap-publicar.sh` | Modify | Decision 5 | (general) | 2 |
| 4 | `.gitignore` | Modify | Decision 3 | (general) | None |
| 5 | `sdd/config.example.yaml` | Modify | slot `publicar_custo` comentado | (general) | 3 |
| 6 | `.agents/skills/sdd-release/SKILL.md` | Modify | Decisions 3 e 6 | (general) | 3 |
| 7 | `.agents/skills/sdd-handoff/SKILL.md` | Modify | Decision 6 | (general) | 3 |
| 8 | `.agents/skills/sdd-new-session/SKILL.md` | Modify | Decision 6 | (general) | 3 |
| 9 | `sdd/templates/fragments/MARCA_FASE.md` | Modify | a marca vai para o git; `--regenerar` | (general) | 2 |
| 10 | `docs/fronts-queue.md` | Modify | `publicar_custo` e o objeto `custo` | (general) | 3 |
| 11 | `docs/pt-BR/fronts-queue.md` | Modify | idem em português | (general) | 3 |
| 12 | `docs/adversarial-review.md` | Modify | `--regenerar`, `## Por fase`, `--quadro` | (general) | 2 |
| 13 | `docs/pt-BR/adversarial-review.md` | Modify | idem em português | (general) | 2 |
| 14 | `MANIFEST.txt` | Modify | o teste novo | (general) | 1 |
| 15 | `tests/` (pinos de versão das 3 skills) | Modify | LM-061 | (general) | 6, 7, 8 |
| 16 | `sdd/traces/*.jsonl` | Create | marcas recuperadas (F23B2, F25, F32, F33) e as da F41/F41S2 | (general) | 4 |
| 17 | `sdd/reports/CUSTO_*.md` | Modify | regenerados (B) | (general) | 2, 16 |
| 18 | `sdd/reports/CUSTO_FRENTE_*.md` | Create | um por frente com relatório | (general) | 17 |

**Total Files:** 18

---

## Landmines aplicáveis

Varredura rodada em 2026-12-05 (termos: custo-feature, roadmap-publicar, gitignore, MANIFEST, versão, JSON, regex,
Markdown, slot, traces, git show, json.dumps).

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---|---|---|---|
| Arquivo novo sem linha no `MANIFEST.txt` | LM-037 | ✔ tratado | manifest #14: o teste novo entra no `MANIFEST.txt`; `sdd/traces/` e `sdd/reports/` são `export-ignore`, fora do pacote |
| Versão de skill subida quebra teste que fixa o número | LM-061 | ✔ tratado | manifest #15: os pinos das 3 skills nos testes sobem juntos (`grep -rn 'version: "'` em `tests/`) |
| Leitor de Markdown por regex cresce um caso por vez | LM-062 | ✔ tratado | o `--quadro` e o `## Por fase` reusam `celula_ok()`/`escrito()` e o molde exato que o próprio script escreve; fora do molde é `null`/FORA, nunca um caso novo tolerado |
| Número de 11 dígitos no pacote | LM-012 | N.A. | nenhum número longo em arquivo do pacote; tokens dos relatórios ficam em `sdd/reports/` (fora do pacote) |
| Fixture com forma de chave | LM-054 | N.A. | fixtures só com números e nomes de modelo inventados |
| Trocar a fonte de um valor comparado com a mesma fonte | LM-024 | N.A. | o `publicar_custo` é slot novo; ninguém o compara com outra fonte |
| `git show` em modo texto troca o fim de linha | LM-064 | ✔ tratado | o publicador lê o `CUSTO_FRENTE` com `git show` em bytes e grava o temporário em bytes; o `--quadro` decodifica UTF-8; nada é regravado no repositório |

---

## Contrato de aceite

| # | Alvo | Classe | Proposta (resumo) | Decisão | Aplicado em |
|---|------|--------|-------------------|---------|-------------|
| — | — | — | — | — | — |

---

## Agent Assignment Rationale

| Agent | Files Assigned | Why This Agent |
|-------|----------------|----------------|
| (general) | 1 a 18 | scripts, texto e dados do próprio pacote |

---

## Code Patterns

candidato a pattern: nenhum.

---

## Segurança

1. Segredos: nenhum novo; o token do quadro segue o caminho da F42 (o `custo` não passa perto dele).
2. Quem vê: quem recebe o quadro vê o custo **só** com `publicar_custo: sim`; o padrão é não enviar.
3. Credenciais: N.A.
4. Cabeçalhos/CORS: N.A. (o comando é do projeto).
5. S17 aplicado: o `--quadro` aceita só as células no molde (`DINHEIRO_RE`, `TOKEN_RE`, `AGENTE_RE`, `MODELO_RE`) e
   fase no padrão do `marca-fase.sh`; uma linha fora do molde ⇒ exit 2 ⇒ `custo: null`. Nenhum caminho, nome de
   pasta ou texto de sessão vai no objeto; o `--regenerar` não escreve a pasta apontada no relatório.

## Desempenho

N.A.: sem banco.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-013 a AT-021 e AT-023 contra os scripts de verdade, sessões e fila de fixture | `tests/test_f41_s3_custo_no_quadro.py` | `python3 -B -m unittest` | vermelhos na v2.43.1 |
| Regressão | AT-022: suítes da F23, F33, F41 | `tests/test_f23*.py`, `tests/test_f33*.py`, `tests/test_f41_custo_da_frente.py` | idem | verdes sem mudança |

Casos-chave (conta à mão, preços de fixture 100,05/M): 1000 tokens = 0,10005 ⇒ 0.1000 escrito; duas mensagens
(modelo-a e modelo-b) ⇒ linha 0.2001, sub-linhas 0.1000 + 0.1000 + `↳ arredondamento` 0.0001.

| AT | Caso |
|---|---|
| AT-013 | com marca: só a pasta apontada conta (mensagem na pasta padrão fica fora); sem marca: `sem divisão por fase` 0.2001, sem `define` nem `sem fase` |
| AT-014 | pasta apontada vazia ⇒ 2, arquivo byte a byte igual |
| AT-015 | revisão e voltas copiadas como texto; total = sessões + revisão; `--frente` desse relatório com `Fora da conta: 0.` |
| AT-016 | sem `--dir-sessoes`, sem relatório, com `--saida` ⇒ 64, nada gravado |
| AT-017 | `git check-ignore` sai 1; texto da `sdd-release`; `.gitattributes` com `sdd/** export-ignore` |
| AT-018 | duas features (uma nova com fases e arredondamentos, uma anterior à F41) + uma sem relatório: somas G09 por fase, por total e igualdade com o `## Por modelo` |
| AT-019 | `sim`: objeto com textos iguais às células, `nd`, `parcial`; frente sem arquivo ⇒ `null`; arquivo mudado na pasta e não commitado não entra |
| AT-020 | ausente ⇒ bytes iguais + linha `ℹ️  custo:`; `nao` ⇒ bytes iguais, sem linha; `git config` também liga |
| AT-021 | célula forjada ⇒ `null`, exit 0; valor `talvez` ⇒ sem custo + AVISO; `n/d` ⇒ `valor: null`, nunca `0` |
| AT-023 | `--regenerar` 2× ⇒ mesmo texto, salvo a linha `> Gerado …` |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-013` | `sdd/bin/custo-feature.sh` | `    rotulo_sem = "sem divisão por fase"` | `    rotulo_sem = "sem fase"` | a linha `sem divisão por fase` some |
| `AT-014` | `sdd/bin/custo-feature.sh` | `    if REGENERAR and not lidas:` | `    if False:` | o relatório anterior é sobrescrito |
| `AT-015` | `sdd/bin/custo-feature.sh` | `    if REGENERAR and rev["execucoes"] == 0 and ANT["revisao"]:` | `    if False:` | a linha `revisão` sai zerada |
| `AT-018` | `sdd/bin/custo-feature.sh` | `            acc, _ = em("arredondamento")` | `            continue` | as fases deixam de fechar com o total |
| `AT-019` | `sdd/bin/roadmap-publicar.sh` | `            DOC["frentes"][k]["custo"] = custo_da(f, commit)` | `            DOC["frentes"][k]["custo"] = None` | o custo não chega no JSON |
| `AT-020` | `sdd/bin/roadmap-publicar.sh` | `if custo_estado != "sim":` | `if False:` | o envio deixa de ser byte a byte igual com o slot ausente |
| `AT-021` | `sdd/bin/custo-feature.sh` | `                numeros(c[1:])` (na tabela `Por feature`) | `                pass` | célula forjada na tabela por feature vira custo |
| `AT-023` | `sdd/bin/custo-feature.sh` | `        ANT = anterior(arq_anterior)` | `        ANT = anterior(arq_anterior); ANT["voltas"] = (ANT["voltas"] or "") + " "` | a 2ª rodada muda o relatório |

As 8 rodaram no Build: todas pegas (`AT-nnn.sabotagem.log`).


---

## Advisor Ledger

| # | Nota | Decisão |
|---|------|---------|
| — | revisão adversarial do DESIGN pulada nesta fatia: o desenho foi revisto pela governança (G09, G10 aplicadas); a revisão do código roda na release | — |

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-05 | design-agent | s3: Decisions 1 a 6 |
| 1.1 | 2026-12-05 | build-agent | sabotagens com os trechos reais do código; o `--quadro` também confere a tabela `## Por feature` (achado do próprio Build: célula forjada ali passava) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_F41_CUSTO_DA_FRENTE.md` (s3).
