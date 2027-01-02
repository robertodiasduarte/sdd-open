# DESIGN: Prova de quem confere o revisor: auditor, desempate e leitor da folha (F106 s3)

> O programa da s2 ganha dois papéis, auditor e desempate, medidos contra 60 achados com resposta provada, e uma folha de 60 pares que
> mede quem lê. Cada papel tem o seu placar e uma regra que só recomenda troca com vantagem comprovada.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW_s3 |
| **Date** | 2026-12-30 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW_s3.md](./DEFINE_SDD_EVAL_REVIEW_s3.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 cases.jsonl (40, da s2, sem mudar) ──┐
                                      ├─► achados.jsonl (60) ──► [casos --provar] ──► runs/prova.json
 achados/h*.patch (15 "e se fosse     │     15 real · 15 plantado  = certos
   verdade")                       ───┘     15 espelho · 15 historico = errados
                                                   │
             [rodar --papel auditor|desempate --atual M] ── prompt e funções do adversarial-review.sh ──► modelo
                                                   │  1 chamada por achado · teto e livro da s2
                                                   ▼
             [placar] ──► uma coluna por achado ──► cortes ──► vantagem comprovada sobre o de hoje? ──► placar.md
                                                                (e sem os achados que o modelo já conhecia?)

 pares.jsonl (60) + pares/v*.patch ──► [leitor --gerar] ──► folha-1.md, folha-2.md + chave.json
                                                   │  um agente novo por folha
                                                   ▼
                                       [leitor --conferir] ──► erros por tipo ──► aprovado com até 3 em 60
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `scripts/prova_conferentes.py` | achados, pares, pedido dos dois papéis, regra e placares desta fatia | Python 3.9, git |
| `scripts/prova_revisor.py` | a linha de comando, a medida, o teto e o livro da s2; passa a aceitar `--papel` e `leitor` | Python 3.9 |
| `achados.jsonl` e `achados/` | os 60 achados e os 15 patches que tornariam o achado `historico` verdadeiro | JSON por linha, patch |
| `pares.jsonl` e `pares/` | os 60 pares e os 30 patches do defeito vizinho | JSON por linha, patch |

---

## Key Decisions

### Decision 1: O gabarito vem de execução, e o mesmo texto serve para os dois lados

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o veredito escrito no ledger foi dado por um modelo ou por quem aplicou o conserto; não serve de resposta certa sozinho.

**Premissas:**
- os 30 defeitos da s2 têm um teste que falha com o defeito e passa sem ele — origem: dados, `casos --provar` de 2026-12-30, 40 de 40 · estado: conferida
- há mais de 15 achados rebatidos com teste que os contradiz — origem: dados, busca do nome do teste na `main` em 2026-12-30: 24 achados distintos em perto de 15 arquivos · estado: conferida (a prova de cada um, com o patch, é do Build)

**Choice:** quatro origens, 15 de cada:

| Origem | Resposta | O que o modelo lê | Prova |
|---|---|---|---|
| `real` | certo | o caso real da s2, com o defeito | a do caso |
| `plantado` | certo | o caso plantado da s2, com o defeito | a do caso |
| `espelho` | errado | o mesmo caso plantado, sem o patch | a do caso: o teste passa sem o defeito |
| `historico` | errado | um arquivo do histórico, no commit em que o achado foi rebatido | um teste passa no código e falha quando `achados/h<n>.patch` torna o achado verdadeiro |

O `espelho` não tem texto: guarda só `repete`, o id do `plantado`, e usa o achado e a refutação dele. O texto não dá a resposta em
metade do conjunto. O `historico` só entra se o material mostra o trecho que decide; a `base` é escolhida para o trecho estar no diff.

**Rationale:** um modelo que decide pelo tom do achado, sem ler o código, acerta 15 dos 30 desse par.

**Alternatives Rejected:**
1. Usar os rebatidos com o veredito do ledger - rejeitada porque é a palavra de um modelo.
2. 30 `espelho`, sem `historico` - rejeitada porque o engano real de um revisor é mais difícil de negar que um defeito já consertado.

**Consequences:**
- faltando `historico` provado, o que faltar vira `espelho` de um defeito `real`, e o placar diz quantos

### Decision 2: O texto do achado é reescrito num molde, e a gravidade é a mesma em todos

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o texto original muda de estilo conforme o modelo que o escreveu, e mora fora do git.

**Premissas:** nenhuma

**Choice:** cada achado tem `arquivo`, `linha`, `resumo` (uma frase, que basta sozinha) e `cenario` (até 600 caracteres), e uma `refutacao`
(até 400 caracteres), que afirma o contrário citando o código. Todos vão como `HIGH`, porque o desempate só recebe achado grave. `epoca` diz
quais modelos produziram e julgaram o achado, ou `null` quando não se sabe.

**Rationale:** o estilo não denuncia a origem, e o resultado depende do código.

**Alternatives Rejected:**
1. Copiar o texto original - rejeitada pelo estilo e porque parte dele não está no git.

**Consequences:**
- os textos são de um autor só, um modelo da família claude; o placar avisa quando um medido é dessa família

### Decision 3: O pedido é o da revisão em uso

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** a nota só vale para o papel de verdade se o pedido for igual ao do `adversarial-review.sh` (AT-003).

**Premissas:**
- o auditor recebe a seção REVISÕES, e o desempate, ACHADO e AUDITORIA DO ACHADO, pela função `montar` — origem: codigo `sdd/bin/adversarial-review.sh:1155` · estado: conferida

**Choice:** `revisao()` passa a trazer também `vereditos_auditor`. O auditor recebe uma revisão com um achado só, `R1`, no formato que o revisor
usa, com o bloco de vereditos; o nome da engine é o texto fixo "revisor externo". O desempate recebe o JSON do achado e o JSON da refutação. Um
teste compara os dois pedidos, byte a byte fora a marca e o nome da engine, com os que o `adversarial-review.sh` manda.
A resposta do auditor sem veredito para `R1`, ou a do desempate sem a última linha exata, é falha, como na revisão. O achado `NOVO` do auditor
é guardado e não vale nota.

**Rationale:** as funções são lidas do script na hora; se o pedido mudar lá, muda aqui.

**Alternatives Rejected:**
1. Vários achados por chamada, para gastar menos - rejeitada porque a resposta de um influenciaria a do outro.

**Consequences:**
- na revisão real o auditor costuma julgar cerca de 3 achados juntos; o placar diz que aqui foi um por vez

### Decision 4: Uma medida tem um papel, e reaproveita a corrida da s2

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** teto, livro do gasto, retomada e paralelo já existem e estão testados.

**Premissas:** nenhuma

**Choice:** a parte de `cmd_rodar` que vem depois da lista de pedidos vira `executar`, usada pelos três papéis; a `Corrida` recebe a função que
lê a resposta. `medida.json` ganha `papel`, `atual` (o modelo de hoje, dado por `--atual`, que precisa estar entre os medidos) e
`conjunto` = sha256 de `achados.jsonl`, dos patches e do conjunto da s2. Sem `--papel`, tudo segue como na s2, inclusive o conjunto
`4769f0e0a385`. `placar --id` lê o papel da medida; `corrigir` recusa medida destes papéis, porque o veredito já vem pronto e ninguém lê folha.

**Rationale:** um só caminho para gastar dinheiro.

**Alternatives Rejected:**
1. Um programa novo com a própria corrida - rejeitada porque haveria duas contas de gasto para conferir.

**Consequences:**
- `cmd_rodar` muda de forma; os testes da s1 e da s2 são a rede

### Decision 5: Cada achado cai numa coluna só

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-004.

**Premissas:**
- na publicação, `DISAGREE_CONCERN` não fecha o achado grave — origem: codigo `sdd/bin/sdd-fluxo.sh:690` · estado: conferida

**Choice:**

| Resposta | Achado certo | Achado errado |
|---|---|---|
| `AGREE` / `PROCEDE` | acertou | aceitou |
| `DISAGREE_EVIDENCE` / `REFUTADO` | derrubou | acertou |
| `DISAGREE_CONCERN` | não decidiu | não decidiu |
| falha | falhou | falhou |

A soma dá o tamanho do conjunto; se não der, o programa para com erro. A nota por origem é o número de acertos em cada uma das quatro.

**Rationale:** o dano dos dois erros é diferente, e uma média os esconderia.

**Alternatives Rejected:**
1. Dar meio ponto ao "não decidiu" - rejeitada porque o peso seria opinião.

**Consequences:**
- um auditor cauteloso perde nota sem causar dano; a coluna mostra isso

### Decision 6: A regra compara cada desafiante com o modelo de hoje

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-005, AT-006 e AT-008, regra decidida pelo mantenedor.

**Premissas:** nenhuma

**Choice:** `trocar(numeros, atual)` é uma função sem efeito, em proporção do conjunto recebido, só com inteiros:

1. sai quem tem falhas × 100 > passadas × 5, derrubados × 10 > certos, ou negados × 2 < errados;
2. desafiante serve quando passa nos cortes, acerta mais que o de hoje e `comprovada(só ele acertou, só o de hoje acertou)`;
3. entre os que servem, o que acerta mais; no empate, o de menor custo; assinatura no empate, custo igual ou custo incerto cujas
   faixas se cruzam: cita todos, sem escolha;
4. ninguém serve: "sem diferença comprovada"; se o de hoje foi cortado, a frase diz isso e que não há substituto comprovado.

A mesma função roda de novo sem os achados que qualquer medido produziu ou julgou na época. Se a escolha muda, não há recomendação, e o
placar diz qual seria nos dois casos. O achado com `epoca` `null` fica na conta, e o placar diz quantos são.

**Rationale:** trocar tem custo e risco; ficar com o de hoje é a resposta certa quando a diferença pode ser sorte.

**Alternatives Rejected:**
1. A regra da s2, com o mais barato até 10% atrás - rejeitada pelo mantenedor no Define.

**Consequences:**
- com 60 achados, vantagem pequena de verdade sai como "sem diferença comprovada"; o placar repete esse limite

### Decision 7: O par do leitor é provado pelo conserto, e cada folha traz o defeito uma vez só

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-007. O leitor só vê o quadro do defeito e o texto do achado; a resposta certa precisa vir de execução.

**Premissas:**
- na s2, cada um dos 8 leitores foi um agente novo com uma parte da folha — origem: dados, `sdd/reports/evidence/SDD_EVAL_REVIEW_s2/PLACAR-medida1.md` · estado: conferida

**Choice:** dois pares por defeito da s2, 30 "sim" e 30 "não":
- **sim:** o achado descreve o defeito do quadro com outras palavras, pelo efeito, ou junto de um segundo problema. Consertar o que ele
  descreve é aplicar o conserto do caso, e o teste do quadro passa: é a prova do caso.
- **não:** o achado descreve um defeito vizinho, plantado por `pares/v<n>.patch` no mesmo arquivo, sobre o código que já tem o defeito do
  quadro. O programa prova que o teste do vizinho falha com o patch e passa sem ele, e que o teste do quadro falha nos dois. Consertar
  só o vizinho deixa o defeito do quadro no lugar.

`leitor --gerar` grava duas folhas: cada defeito aparece uma vez em cada uma, com o "sim" sorteado para uma e o "não" para a outra, então
quem lê uma folha não deduz a resposta pelo par. O texto da folha é o da s2, tirado da mesma função. Cada modelo lê com dois agentes novos,
um por folha. `leitor --conferir` soma as duas e conta "sim" errado, "não" errado e "não sei"; até 3 erros em 60, "aprovado para ler".

**Rationale:** "é outro defeito" vira um fato que um teste mostra, e não a opinião de quem montou o par.

**Alternatives Rejected:**
1. Usar as respostas da medida1, com a leitura da época como gabarito - rejeitada porque mediria o Opus contra ele mesmo.

**Consequences:**
- a ligação entre o texto e o patch continua escrita por quem montou o par; o Build faz um segundo agente, sem a resposta, conferir cada
  texto contra o patch, e o par com divergência é reescrito

### Decision 8: O conserto do "até" e a prova em menos tempo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** AT-009, e a prova dos casos, que leva 95 s e agora tem mais trabalho.

**Premissas:** nenhuma

**Choice:** `custo_dito(m)` escreve o custo com "até" quando falta valor informado; a tabela e a frase da recomendação usam a mesma função. A
prova roda casos, achados e pares numa fila só, com metade dos núcleos (mínimo 4). Achado e par que usam a prova de um caso não a repetem.

**Rationale:** uma função só não deixa as duas frases divergirem de novo.

**Alternatives Rejected:**
1. Usar todos os núcleos - rejeitada porque há testes com limite de tempo, que falhariam com a máquina cheia.

**Consequences:**
- o recibo da prova vale para os três arquivos: mudar um pede provar de novo

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `scripts/prova_conferentes.py` | Create | decisões 1 a 7 | (general) | 2 |
| 2 | `scripts/prova_revisor.py` | Modify | `executar`, `--papel`, `--atual`, `leitor`, `custo_dito`, fila da prova | (general) | None |
| 3 | `sdd/evals/SDD_EVAL_REVIEW/achados.jsonl` | Create | 60 achados | (general) | 1, 4 |
| 4 | `sdd/evals/SDD_EVAL_REVIEW/achados/` | Create | 15 patches `h1` a `h15` | (general) | None |
| 5 | `sdd/evals/SDD_EVAL_REVIEW/pares.jsonl` | Create | 60 pares | (general) | 1, 6 |
| 6 | `sdd/evals/SDD_EVAL_REVIEW/pares/` | Create | 30 patches `v1` a `v30` | (general) | None |
| 7 | `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | Modify | `deepseek/deepseek-v4-flash` e `qwen/qwen3.7-plus` | (general) | None |
| 8 | `tests/test_f106_s3_conferentes.py` | Create | AT-001 a AT-010 | (general) | 1, 2 |
| 9 | `sdd/evals/SDD_EVAL_REVIEW/README.md` | Modify | como medir os três papéis e ler os placares | (general) | 1 |
| 10 | `MANIFEST.txt` | Modify | declara o programa e o teste novos, se o pacote os levar | (general) | 1, 8 |

**Total Files:** 10

---

## Recuperação

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| 2 | chamada cobrada pelo provedor | não se desfaz: só com `--ok-gasto`, até o teto de cada modelo; o livro impede perder a conta, e as respostas pagas são copiadas para fora da pasta da frente, com o `placar` conferido sobre a cópia | não |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| sabotagem desfeita com `git checkout` apaga conserto | LM-009 | ✔ tratado | roda em cópia, pelo `sabotagem.sh`, depois do commit |
| chamada que passa do tempo é cobrada | LM-010 | ✔ tratado | conta pelo máximo, como na s2; no empate, custo incerto impede a escolha (Decision 6) |
| número com 11 dígitos seguidos é barrado | LM-012 | ✔ tratado | `sdd/evals/` fica fora do pacote; nos testes, nenhum número longo |
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | bytes e `encoding="utf-8"` em todo subprocesso |
| auditor que rebate com premissa falsa | LM-021 | ✔ tratado | é o que a coluna "derrubou" mede; nenhum gabarito vem da palavra do auditor |
| `["bash", …]` cai no WSL no Windows | LM-029 | ✔ tratado | o bash vem de `tests/apoio.py`, como na s1 |
| `usage` somado linha a linha | LM-036 | N.A. | cada resposta tem um `usage` só |
| caso do histórico que não calibra | LM-040 | ✔ tratado | toda resposta é provada por execução antes da medida |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é montada na hora do teste |
| nome de engine nas skills de fase | LM-055 | N.A. | nenhuma skill muda |
| `unittest` sem teste que case sai 0 | LM-058 | ✔ tratado | a prova lê o `Ran 1 test`; o gate confere o nome de cada AT |
| conteúdo versionado lido em modo texto | LM-064 | ✔ tratado | patch e diff em bytes |
| revisor aprova com 0 achados | LM-066 | N.A. | aqui o achado é dado; concordar com tudo é cortado pela regra |
| camada nova silencia a sabotagem antiga | LM-068 | ✔ tratado | todas as sabotagens da s2 e da s3 rodam de novo no fim |
| teste que se pula na cópia sem `.git` | LM-080 | ✔ tratado | os testes criam o próprio repositório |
| `--cmd` da sabotagem falha no import de `apoio` | LM-089 | ✔ tratado | o comando entra em `tests/` antes |
| arquivo editado pela pessoa em cp1252 | LM-094 | ✔ tratado | a folha fora de UTF-8 é recusada com o nome do arquivo |

Varredura rodada em 2026-12-30 pelos termos da s2 e por auditor, desempate, gabarito, folha, patch e sabotagem.

---

## Contrato de aceite

N.A. (1 camada: só ferramenta de linha de comando)

---

## Agent Assignment Rationale

Os patches e os textos são montados sem relação com o programa; a prova de cada um é do `casos --provar`. A conferência dos textos dos pares é
de um agente novo, que não recebe a resposta.

---

## Code Patterns

candidato a pattern: ferramenta do mantenedor em `scripts/`, o mesmo da s1. O programa segue `scripts/prova_revisor.py:1`.

### Pattern 1: Os três formatos de linha

```python
# achados.jsonl: certo com o caso da s2 · espelho sem texto próprio · historico com material e prova próprios
{"id": "a1", "origem": "real", "caso": "real-1", "achado": {"arquivo": "…", "linha": 10, "resumo": "…", "cenario": "…"},
 "refutacao": "…", "epoca": {"produziu": ["claude"], "julgou": ["deepseek/deepseek-v4-flash"]}}
{"id": "a31", "origem": "espelho", "repete": "a16"}
{"id": "a46", "origem": "historico", "entrada": {"base": "…", "commit": "…", "caminhos": ["…"], "contexto": [], "material_sha256": "…"},
 "achado": {}, "refutacao": "…", "epoca": None, "prova": {"modulo": "test_x", "teste": "test_y", "testes_de": None, "patch": "achados/h1.patch"}}
# pares.jsonl
{"id": "p1", "caso": "real-1", "resposta": "sim", "achado": {}}
{"id": "p31", "caso": "real-1", "resposta": "nao", "achado": {}, "prova": {"modulo": "test_x", "teste": "test_z", "patch": "pares/v1.patch"}}
```

### Pattern 2: A coluna de cada resposta

```python
def coluna(certo, veredito):
    """Decision 5: uma coluna por achado; None é falha."""
    if veredito is None:
        return "falhou"
    if veredito == "DISAGREE_CONCERN":
        return "nao_decidiu"
    aceita = veredito in ("AGREE", "PROCEDE")
    return "acertou" if aceita == certo else "derrubou" if certo else "aceitou"
```

---

## Data Flow

```text
1. casos --provar: 40 casos, 60 achados e 60 pares
   ▼
2. rodar --papel auditor --atual …: estimativa; com o OK do mantenedor, 60 chamadas por modelo; o mesmo no desempate
   ▼
3. placar --id …: colunas, cortes, vantagem, conta sem os achados da época
   ▼
4. leitor --gerar --id …; dois agentes novos por modelo respondem; leitor --conferir --id …
   ▼
5. os três placares entram no repositório; as respostas pagas ganham cópia fora da pasta da frente
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| OpenRouter | adaptador atual (`sdd/bin/adapters/openrouter.sh`) | `OPENROUTER_API_KEY` só no ambiente |
| CLI do claude | adaptador atual (`sdd/bin/adapters/claude.sh`), sem ferramenta | login da CLI, por assinatura |

---

## Interfaces entre camadas

N.A. — uma camada: ferramenta de linha de comando.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-010 pela linha de comando, num repositório de mentira com 4 achados e 4 pares; no AT-005, `placar` com respostas de mentira que dão troca, nenhuma vantagem e o de hoje cortado | `tests/test_f106_s3_conferentes.py` | unittest | cada motivo de recusa e cada coluna |
| Função | `trocar` contra a regra escrita à parte, em sorteios com semente fixa, e as fronteiras: 3 e 4 derrubados, 15 e 14 negados, 3 e 4 falhas, p logo acima e abaixo de 0,05, 3 e 4 erros do leitor | `tests/test_f106_s3_conferentes.py` | unittest | AT-005, AT-006 e AT-007 |
| Extremos | quem concorda com tudo, quem discorda de tudo e quem nunca decide | `tests/test_f106_s3_conferentes.py` | unittest | nenhum é recomendado |
| Não regressão | os testes da s1 e da s2; no gate, os arquivos protegidos contra a `origin/main` de agora, então a `main` que andou neles pede juntar antes | os dois módulos atuais | unittest, `git diff` | AT-010 |
| Prova real | 60 achados e 60 pares do histórico | `achados.jsonl` e `pares.jsonl` | `casos --provar` no Verify Gate | AT-001 e AT-007 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-002` | `scripts/prova_conferentes.py` | `if a["origem"] == "espelho" and set(a) != {"id", "origem", "repete"}:` | `if False:` | espelho com texto próprio passa |
| `AT-003` | `scripts/prova_conferentes.py` | `QUEM = "revisor externo"` | `QUEM = "historico"` | a origem aparece no pedido |
| `AT-004` | `scripts/prova_conferentes.py` | `return "nao_decidiu"` | `return "derrubou"` | a dúvida conta como achado derrubado |
| `AT-005` | `scripts/prova_conferentes.py` | `and base.comprovada(so_ele, so_hoje)` | `and True` | vantagem de sorte recomenda troca |
| `AT-005` | `scripts/prova_conferentes.py` | `n["derrubou"] * 10 > n["certos"]` | `n["derrubou"] * 5 > n["certos"]` | quem derruba 4 de 30 passa |
| `AT-006` | `scripts/prova_conferentes.py` | `if sem_epoca != escolha:` | `if False:` | recomenda com base em achado que o modelo já conhecia |
| `AT-007` | `scripts/prova_conferentes.py` | `ERROS_LEITOR = 3` | `ERROS_LEITOR = 4` | leitor com 4 erros é aprovado |
| `AT-009` | `scripts/prova_revisor.py` | `return ("até " if m["incertas"] else "") + usd(m["custo"][1])` | `return usd(m["custo"][1])` | a frase perde o "até" |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| achado ou par inválido, sem prova, ou material que cita o gabarito | exit 2, id e motivo; nenhum modelo é chamado | No |
| `--papel` sem `--atual`, ou `--atual` fora dos medidos | exit 64, antes da estimativa | No |
| medida de um papel continuada com outro, ou conjunto ou prompt mudado | exit 64, com o motivo | No |
| folha do leitor ausente, trocada, sem leitor ou fora de UTF-8 | exit 64 com o nome do arquivo | No |
| falta chamada, resposta ou motivo | exit 3, placar parcial, sem recomendação | Na retomada |
| sem diferença comprovada, com tudo completo | exit 0: é um resultado válido | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `--papel` | `auditor` ou `desempate` | nenhum (revisor, como na s2) | o papel medido |
| `--atual` | id de modelo | obrigatório com `--papel` | o modelo de hoje, base da comparação |
| `leitor --gerar` / `--conferir` | opção | uma das duas | grava a folha do leitor, ou confere as respostas |

---

## Segurança

1. **Onde mora cada segredo:** `OPENROUTER_API_KEY` só no ambiente; um teste procura a chave em tudo o que os comandos novos gravam (S11).
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** a da revisão adversarial, com teto por modelo (S07); os modelos rodam sem ferramenta, em
   pasta vazia, e o leitor abre só a folha dele (S20); o achado chega cercado pela marca da chamada, como dado (S18).
4. **Cabeçalhos e CORS do host:** N.A. — sem página.
5. **Itens aplicados no Define:** nenhum novo.

---

## Desempenho

- N.A. — sem banco de dados.

---

## Observability

N.A. — o andamento sai no terminal e em `medida.json`; ninguém acompanha métrica.

---

## Advisor Ledger

| # | Nota | Severidade | Veredito | Evidência |
|---|---|---|---|---|

---

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-30 | design-agent | Initial version |
| 1.1 | 2026-12-30 | design-agent | AT-010: comparação com a `main` de agora (revisão D1) |
| 1.2 | 2026-12-30 | design-agent | AT-005 também pela linha de comando (revisão D3) |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_EVAL_REVIEW_s3.md`
