# DESIGN: Prova do papel de revisor, piloto de 12 casos (F106 s1)

> Um programa do mantenedor (`scripts/prova_revisor.py`) que deriva 12 casos do histórico público do git, chama os modelos pelo
> mesmo caminho da revisão adversarial, separa os achados e monta a folha de leitura às cegas e o placar.

## Metadata

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_EVAL_REVIEW |
| **Date** | 2026-12-29 |
| **Author** | design-agent |
| **DEFINE** | [DEFINE_SDD_EVAL_REVIEW.md](./DEFINE_SDD_EVAL_REVIEW.md) |
| **Status** | Ready for Build |

---

## Architecture Overview

```text
 cases.jsonl + plantados/*.patch        adversarial-review.sh (só lido)
          │                                   │ funções do pedido e da leitura
          ▼                                   ▼
 [casos] deriva o material do git ──► [rodar] pedido × 3 passadas ──► adapters/*.sh ──► modelo
   │  sha256, vazamento, prova           │  teto, retomada, reserva
   ▼                                     ▼
 runs/prova.json                 runs/<id>/respostas/*.json   (fora do git)
                                         │
                                         ▼
                    [corrigir] provável · conhecido · duvidoso · fora
                         │ folha.md (sem modelo)      │ chave.json
                         ▼                            │
                   a pessoa responde ──► [placar] ◄───┘ ──► placar.md
```

---

## Components

| Component | Purpose | Technology |
|-----------|---------|------------|
| `casos` | confere o conjunto, deriva o material e prova cada defeito | Python 3.9, git |
| `rodar` | mostra a estimativa, pede OK, chama os modelos, para no teto, retoma | Python 3.9, adaptadores atuais |
| `corrigir` | grava a folha às cegas, com todo achado do arquivo do defeito, e a chave | Python 3.9 |
| `placar` | junta a leitura e conta por modelo e origem; ponto só com `sim` | Python 3.9 |

---

## Key Decisions

### Decision 1: O caso é uma referência ao git, com o sha256 do material

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** cada caso precisa de um diff de 7 a 60 KB e de um DEFINE. Copiar tudo poria centenas de KB no repositório.

**Premissas:**
- os commits dos casos são alcançáveis por `origin/main` — origem: codigo `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl:1` (conferido com `git merge-base --is-ancestor` para os 5 reais) · estado: conferida
- os 10 testes falham com o defeito e passam sem ele — origem: codigo `tests/test_f62_fatia.py:1` (10 de 10 provados em cópias, em 2026-12-29) · estado: conferida

**Choice:** a linha do `cases.jsonl` guarda `base`, `commit`, `patch` (só no plantado), `caminhos`, `contexto` e o `material_sha256`.
O diff sai do git com as mesmas opções do `congelar` da revisão, entre a base e a árvore com o defeito. A árvore do plantado é
montada num índice e num depósito de objetos temporários, sem escrever no `.git`.

**Rationale:** o caso fica legível num commit revisado, e qualquer mudança no material aparece como sha256 diferente.

**Alternatives Rejected:**
1. Guardar o diff pronto - rejeitada porque duplica o histórico e permite um diff que não vem de commit nenhum.
2. Branch com os defeitos - rejeitada porque poria código com defeito ao alcance de quem clona.

**Consequences:**
- a prova precisa do histórico inteiro: roda no Verify Gate e no computador do mantenedor, não na suíte do CI
- um rebase da main quebraria os casos, e o sha256 mostraria

### Decision 2: O pedido e a leitura da resposta vêm do próprio `adversarial-review.sh`

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o AT-003 pede o mesmo pedido da revisão real. O Python dela está dentro do script bash, sem como importar.

**Premissas:**
- as funções `prompt_de`, `cercado`, `material`, `montar`, `invocar`, `adapter_cmd`, `bloco` e `vereditos_revisor` não têm efeito ao serem definidas — origem: codigo `sdd/bin/adversarial-review.sh:817` · estado: conferida

**Choice:** o programa lê o trecho Python do script, tira dele só essas funções e a constante `CHAVES_REV` (com `ast`) e as executa
com as variáveis de cada caso. Função que falta para o programa com o nome dela.

**Rationale:** a prova mede sempre o revisor que está em uso. Uma cópia começaria igual e se afastaria na primeira mudança.

**Alternatives Rejected:**
1. Copiar as funções e testar a igualdade - rejeitada porque mantém dois textos iguais à mão.
2. Extrair um módulo comum - rejeitada porque muda a revisão adversarial, o que o AT-010 proíbe.

**Consequences:**
- renomear uma dessas funções quebra a prova, com mensagem clara e teste no CI

### Decision 3: O material não entrega a resposta

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o teste que prova o defeito, o histórico de revisões do DEFINE e o commit de conserto contam qual é o defeito.

**Premissas:**
- o DEFINE da F14 conta o defeito do caso no histórico de revisões — origem: codigo `sdd/features/DEFINE_F14_DRIVE.md:223` · estado: conferida

**Choice:** `caminhos` nunca inclui `tests/`; o contexto é o DEFINE da frente cortado antes de `## Revision History`; `casos` reprova o
material que contém o nome do teste, o id do caso, o título de um defeito do gabarito (pontuado ou conhecido) ou qualquer frase da
explicação do pontuado, sem diferença de maiúsculas, espaços e quebras de linha. O conhecido só tem título, arquivo e regiões: ele não
vale nota, então não precisa de explicação. A procura usa o gabarito de todos os casos do conjunto, não só o do próprio caso.

**Rationale:** o mesmo corte vale para todos os casos, então não depende de olhar cada documento.

**Alternatives Rejected:**
1. Mandar DEFINE e DESIGN inteiros - rejeitada porque os dois trazem o resultado das revisões.
2. Mandar só o diff - rejeitada porque o revisor real recebe a intenção da mudança.

**Consequences:**
- o revisor vê menos documentos do que na revisão real; vale igual para todos os modelos

### Decision 4: Gasto em decimal exato, com reserva pelo pior caso

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o adaptador não limita a resposta, e o preço muda conforme o provedor que o OpenRouter escolhe.

**Premissas:**
- `usage.cost` traz o custo da chamada — origem: codigo `sdd/bin/adapters/openrouter.sh:70` · estado: conferida
- o preço por provedor do glm-5.3-flash vai de US$ 0,125 a 1,30 por milhão de tokens de saída — origem: documentado `https://openrouter.ai/api/v1/models/z-ai/glm-5.3-flash/endpoints` em 2026-12-29 · estado: conferida

**Choice:** `precos.tsv` guarda, por modelo, o preço mais alto entre os provedores (sem as filas prioritárias, que o adaptador não
pede), o máximo de tokens de saída, a fonte e a data. Custo máximo da chamada = bytes do pedido × preço de entrada + máximo de
saída × preço de saída (um token tem pelo menos 1 byte). Antes de chamar, o programa reserva esse valor; só chama se gasto +
reservas + próxima ≤ teto. Terminada a chamada, a reserva vira o custo informado ou, sem custo válido, fica pelo máximo. Tudo em
`Decimal`, gravado como texto. Modelo pago sem linha na tabela não roda. O preço usado vai para `medida.json`.

O gasto sai de um livro, `chamadas.jsonl`, que só cresce: uma linha `inicio`, com o custo máximo, gravada em disco **antes** de cada
envio, e uma linha `fim`, com a situação e o custo, depois de gravada a resposta. Chamada com `inicio` e sem `fim` (o programa caiu)
conta pelo máximo para sempre.

No modelo por assinatura não há dólares: o limite é `--chamadas` (padrão 120) por modelo e medida, contado pelas linhas `inicio` do
livro. Tentativa repetida e retomada também gastam desse limite. O custo aparece como `assinatura` na estimativa, na resposta gravada,
no fim da rodada e no placar.

**Rationale:** com reserva, várias chamadas ao mesmo tempo também não passam do teto: conferir o saldo e gravar a reserva acontecem
dentro da mesma trava.

**Alternatives Rejected:**
1. Somar só depois da resposta - rejeitada porque a última chamada pode passar do teto.
2. Limitar os tokens da resposta - rejeitada porque muda o adaptador e o que se mede.

**Consequences:**
- a medida pode parar com saldo sobrando, menor que uma chamada no pior caso
- se um provedor cobrar acima do preço da tabela, o teto pode ser passado por uma chamada; o custo informado mostra

### Decision 5: O que é falha do modelo e o que se tenta de novo

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** o AT-005 separa a culpa do modelo da culpa da rede e da conta.

**Premissas:**
- o OpenRouter não cobra a resposta que termina em erro — origem: documentado `https://openrouter.ai/docs/guides/features/zero-completion-insurance` em 2026-12-29 · estado: conferida

**Choice:**

| O que veio | Situação | Repete? | Custo contado |
|---|---|---|---|
| resposta com o bloco válido | `ok` | não | o informado, ou o máximo |
| vazia, sem o bloco, linha inválida | `falha` | não | o informado, ou o máximo |
| passou do tempo do registry | `falha` | não | o máximo |
| 408, 429, 500, 502, 503 (erros que o OpenRouter documenta e não cobra), conexão que nem abriu | `pendente` | até 3 vezes na rodada, depois na retomada | zero |
| outro 5xx (como o 504 de um intermediário), conexão que caiu depois do envio | `pendente` | na retomada | o máximo |
| 401, 402, 403, outro 4xx, CLI ausente | para o modelo | na retomada | zero |

A resposta do OpenRouter com o campo `error` é classificada pelo código dele. Os sinais do registry só são lidos quando a chamada
falhou, como na revisão real.

**Rationale:** estourar o tempo faz o revisor real trocar de engine, então conta contra o modelo.

**Alternatives Rejected:**
1. Repetir a resposta vazia - rejeitada porque esconde o defeito que se quer medir.
2. Contar a falta de crédito como falha - rejeitada porque a culpa não é do modelo.

**Consequences:**
- 3 pendências seguidas param o modelo, com a contagem do que falta
- se o programa cair depois do envio e antes de gravar a resposta, a resposta se perdeu: a retomada repete essa chamada, porque o
  provedor não deixa buscá-la de novo, e o livro conta as duas, a perdida pelo máximo. O teto continua valendo
- a resposta é gravada antes da linha `fim`: se cair entre as duas, a chamada não se repete e conta pelo máximo

### Decision 6: A folha é agrupada por defeito e não diz de onde veio o achado

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** quem lê não pode saber qual modelo escreveu. O piloto (2026-12-30) mostrou que a posição do achado não decide: cerca de
um terço dos achados a até 10 linhas do defeito descrevia outro defeito.

**Premissas:** nenhuma

**Choice:** cada grupo mostra o defeito esperado uma vez e, abaixo, os achados a julgar, cada um com `Resposta:` (`sim`, `não` ou
`não sei`) e `Motivo:` (uma linha). No começo da folha há um `Leitor:`, para quem leu se identificar, pessoa ou modelo. Entram todos
os achados que citam o arquivo do defeito pontuado, perto ou longe, e uma amostra de até 10 dos achados de outro arquivo, que são os
únicos que o programa descarta sozinho. A ordem é sorteada com `secrets`. A ligação com modelo, passada e marca fica em `chave.json`;
a marca (provável, conhecido, duvidoso, fora) serve só de estatística. O `placar` recusa a folha que não tem os mesmos itens da chave.

**Rationale:** ler o defeito uma vez por grupo encurta a leitura; amostra só de casos com defeito, porque num caso limpo não há o que
comparar e o item denunciaria a origem; ler tudo o que está no arquivo custa mais leitura, e é o preço de não dar ponto errado.

**Alternatives Rejected:**
1. Dar o ponto ao achado perto do defeito e conferir por amostra - era a escolha da versão 1.3; rejeitada depois do piloto, porque
   deu ponto errado em 2 de 10 casos de um modelo.
2. Ler os achados perto primeiro e os outros só se faltar ponto - rejeitada porque pede duas folhas e duas leituras.
3. Uma página na internet - rejeitada porque o piloto é só o programa.

**Consequences:**
- o estilo de escrita ainda pode sugerir o modelo; a folha não tem como esconder isso
- a folha do piloto passa de 61 para perto de 200 itens: é leitura para um agente, não para 2 horas de uma pessoa
- quando quem lê é um modelo, ninguém técnico o confere nesta fatia; a prova do auditor (s3) é o lugar de medir esse leitor. Leitor
  da mesma família de um modelo medido é um conflito a declarar no relatório

### Decision 7: Ponto só com `sim` na leitura, e o placar não escolhe

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-30 |

**Context:** o programa sabe onde o achado aponta, não o que ele diz.

**Premissas:** nenhuma

**Choice:** a passada acha o defeito quando um item dela tem `sim`. Caso achado = 2 de 3 passadas ou mais. `não sei` conta como não
achado, e o placar diz qual seria o total se valesse como sim. Resposta sem motivo não vale, e a folha sai parcial; folha sem
`Leitor:` é recusada. Na amostra, concordar é responder `não` ao achado de outro arquivo. O placar traz achados por origem e no
total, achados nos casos limpos, falhas sobre as passadas feitas, custo, quem leu, quantos dos achados perto do defeito a leitura
confirmou e a concordância, com a frase de que 10 defeitos não separam dois modelos.

**Rationale:** é o que o mantenedor decidiu depois do piloto; o motivo escrito deixa rastro para quem conferir a leitura depois.

**Alternatives Rejected:**
1. Ordenar os modelos pela nota - rejeitada porque vira recomendação.
2. Descontar os alarmes falsos da nota - rejeitada porque mistura duas medidas.

**Consequences:**
- o placar com item sem resposta sai como parcial

### Decision 8: A medida fica presa ao conjunto e ao prompt

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | 2026-12-29 |

**Context:** retomar com casos ou prompt diferentes misturaria notas.

**Premissas:** nenhuma

**Choice:** `medida.json` guarda o sha256 do conjunto (casos, patches), o do prompt e o preço usado. `rodar`, `corrigir` e `placar` recusam a
medida com conjunto ou prompt diferente. A prova dos casos vale enquanto o sha256 do conjunto não muda (`runs/prova.json`); sem ela,
`rodar` prova antes de chamar.

**Rationale:** o mantenedor pediu versão nova do conjunto a cada mudança.

**Alternatives Rejected:**
1. Número de versão à mão - rejeitada porque se esquece de mudar.

**Consequences:**
- mudar uma vírgula do gabarito obriga a uma medida nova

---

## File Manifest

| # | File | Action | Purpose | Agent | Dependencies |
|---|------|--------|---------|-------|--------------|
| 1 | `.gitignore` | Modify | ignora `sdd/evals/*/runs/` | (general) | None |
| 2 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p1.patch` | Create | posição lida antes de tirar a linha (`fatias.py`) | (general) | None |
| 3 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p2.patch` | Create | linhas deslocadas ao tirar as cercas (`handoff-lint.py`) | (general) | None |
| 4 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p3.patch` | Create | cerca fecha com outro marcador (`apontamentos.py`) | (general) | None |
| 5 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p4.patch` | Create | barra escapada corta a célula (`kb-dominios.py`) | (general) | None |
| 6 | `sdd/evals/SDD_EVAL_REVIEW/plantados/p5.patch` | Create | versão comparada como texto (`versao-nova.sh`) | (general) | None |
| 7 | `sdd/evals/SDD_EVAL_REVIEW/precos.tsv` | Create | preço mais alto, saída máxima, fonte e data | (general) | None |
| 8 | `scripts/prova_revisor.py` | Create | os 4 comandos | (general) | 1, 7 |
| 9 | `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl` | Create | os 12 casos e o gabarito | (general) | 2, 3, 4, 5, 6, 8 |
| 10 | `sdd/evals/SDD_EVAL_REVIEW/README.md` | Create | como rodar, ler e mudar os casos | (general) | 8, 9 |
| 11 | `tests/test_f106_prova_revisor.py` | Create | AT-001 a AT-011, com motores de mentira | (general) | 8 |
| 12 | `MANIFEST.txt` | Modify | declara o programa e o teste | (general) | 8, 11 |

**Total Files:** 12

---

## Recuperação

Sem banco, função publicada, agendamento nem escrita em dado de produção. O efeito que não se desfaz é a chamada paga:

| # | Efeito | Como desfazer | Reversível? |
|---|--------|---------------|-------------|
| 8 | chamada cobrada pelo provedor | não se desfaz: só com `--ok-gasto`, até o teto; o livro gravado antes do envio (Decision 4) impede perder a conta, e a retomada (Decision 5) refaz só o que não tem resposta | não |

---

## Landmines aplicáveis

| Landmine (⛔) | Fonte | Veredito | Como / Por quê |
|---------------|-------|----------|----------------|
| script que só roda em repositório git falha numa cópia sem `.git`; "bloqueou" conferido só pelo exit | LM-006 | ✔ tratado | os testes criam o próprio repositório e conferem o exit e o motivo |
| chamada que passa do tempo é cobrada | LM-010 | ✔ tratado | Decision 5: conta pelo máximo; saldo do provedor conferido antes e depois da medida |
| cenário escrito e nunca executado | LM-011 | ✔ tratado | os 10 defeitos foram provados antes deste DESIGN |
| `text=True` sem `encoding` no Windows | LM-014 | ✔ tratado | todo subprocesso lê com `encoding="utf-8", errors="replace"` |
| `["bash", …]` cai no WSL no Windows | LM-029 | ✔ tratado | o caminho do bash vem de `SDD_PROVA_BASH` ou de `shutil.which`; os testes passam o de `tests/apoio.py` |
| `usage` somado linha a linha | LM-036 | N.A. | cada resposta tem um `usage` só, lido pelo adaptador |
| caso do histórico que não calibra | LM-040 | ✔ tratado | cada defeito tem teste de execução direta; a meta não muda depois dos dados |
| suíte na cópia do `git archive` não vê o que fica fora do pacote | LM-050 | ✔ tratado | `sdd/evals/` fica fora do pacote; o teste que lê os casos reais só roda no checkout |
| texto com forma de chave bloqueia a release | LM-054 | ✔ tratado | a chave de mentira é montada na hora do teste |
| seção de revisão de skill não cita provedor | LM-055 | N.A. | nenhuma skill muda |
| conteúdo versionado lido em modo texto troca o fim de linha | LM-064 | ✔ tratado | diff e patch em bytes |
| revisor barato aprova com 0 achados | LM-066 | ✔ tratado | 0 achados num caso com defeito conta como não achado |

Varredura rodada em 2026-12-29 pelos termos eval, heredoc, OpenRouter, stub, git archive, worktree, custo, Decimal, subprocess e gabarito.

---

## Contrato de aceite

N.A. (1 camada: só ferramenta de linha de comando)

---

## Agent Assignment Rationale

N.A. — uma sessão só escreve os 12 arquivos.

---

## Code Patterns

candidato a pattern: ferramenta do mantenedor em `scripts/`. O programa segue o `scripts/testes-por-modulo.py:1` (docstring com uso e
exit, só stdlib, saída em UTF-8 no Windows).

### Pattern 1: Linha do `cases.jsonl` (campos do §5.2 da F90)

```json
{"id": "real-1", "eval": "EVAL-REVISOR", "tipo": "deve_ocorrer", "origem": "real", "dado_real": false,
 "entrada": {"base": "<commit>", "commit": "<commit com o defeito>", "patch": null, "caminhos": ["scripts/x.py"],
             "contexto": [{"commit": "<commit>", "caminho": "sdd/features/DEFINE_X.md"}], "material_sha256": "<sha256>"},
 "esperado": {"defeitos": [{"titulo": "…", "explicacao": "…", "arquivo": "scripts/x.py", "regioes": [[10, 14]], "gravidade": "HIGH"}],
              "conhecidos": [{"titulo": "…", "arquivo": "scripts/x.py", "regioes": [[40, 41]]}]},
 "prova": {"sem": "<commit sem o defeito>", "modulo": "test_x", "teste": "test_y"}}
```

`tipo` é `nao_deve_ocorrer` no caso limpo, com `defeitos` vazio e `teste` nulo (vale o módulo inteiro).

### Pattern 2: Funções da revisão, sem copiar

```python
fonte = open(ADVERSARIAL, encoding="utf-8").read().split("<<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]
nos = [n for n in ast.parse(fonte).body if isinstance(n, ast.FunctionDef) and n.name in FUNCOES
       or isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") in CONSTANTES]
exec(compile(ast.Module(nos, []), ADVERSARIAL, "exec"), espaco)
```

---

## Data Flow

```text
1. casos: lê os 12, deriva o material, confere sha256 e vazamento; com --provar, roda cada teste com e sem o defeito
   ▼
2. rodar sem --ok-gasto: imprime a estimativa e sai; com ele, chama 3 passadas por caso e grava cada resposta
   ▼
3. corrigir: separa os achados, grava folha.md e chave.json
   ▼
4. quem lê (pessoa ou modelo) se identifica e responde a folha, com o motivo de cada item
   ▼
5. placar: lê a folha e a chave, imprime e grava placar.md
```

---

## Integration Points

| External System | Integration Type | Authentication |
|-----------------|-----------------|----------------|
| OpenRouter | adaptador atual (`sdd/bin/adapters/openrouter.sh`) | `OPENROUTER_API_KEY` só no ambiente |
| codex, claude, gemini | adaptadores atuais | login da própria CLI |

---

## Interfaces entre camadas

N.A. — uma camada: ferramenta de linha de comando.

---

## Testing Strategy

| Test Type | Scope | Files | Tools | Coverage Goal |
|-----------|-------|-------|-------|---------------|
| Integração | AT-001 a AT-011 pela linha de comando, num repositório de mentira com 3 casos (o programa não fixa o tamanho do conjunto; quem confere os 12 é o teste do AT-001) | `tests/test_f106_prova_revisor.py` | unittest, servidor HTTP local | todos os ATs |
| Igualdade | o pedido da prova é o do `adversarial-review.sh`, byte a byte, fora a marca | `tests/test_f106_prova_revisor.py` | stub da revisão atual | AT-003 |
| Prova real | 12 casos do histórico | `cases.jsonl` | `casos --provar` no Verify Gate | AT-001 |

**Sabotagens:**

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|
| `AT-002` | `scripts/prova_revisor.py` | `if vazou:` | `if False:` | o material com o nome do teste passa |
| `AT-003` | `scripts/prova_revisor.py` | `PASSADAS = 3` | `PASSADAS = 2` | faltam chamadas |
| `AT-004` | `scripts/prova_revisor.py` | `if gasto + reservado + maximo > teto:` | `if False:` | chama depois do teto |
| `AT-005` | `scripts/prova_revisor.py` | `if os.path.exists(destino):` | `if False:` | a retomada repete chamada paga |
| `AT-010` | `scripts/prova_revisor.py` | `if not ignorada(` | `if False and not ignorada(` | grava em pasta que o git veria |
| `AT-011` | `scripts/prova_revisor.py` | `parse_float=Decimal` | `parse_float=float` | o custo gravado deixa de ser exato |
| `AT-008` | `scripts/prova_revisor.py` | `+ ("sim" in vistos)` | `+ bool(vistos)` | achado sem `sim` na leitura vale ponto |

---

## Error Handling

| Error Type | Handling Strategy | Retry? |
|------------|-------------------|--------|
| caso inválido ou sem prova | exit 2, id do caso e motivo; nenhum modelo é chamado | No |
| sem OK do gasto | exit 3, estimativa | No |
| teto alcançado, credencial, crédito, 3 pendências seguidas | exit 4, motivo e quantas faltam | Na retomada |
| uso errado, medida de outro conjunto, pasta não ignorada, teto inválido | exit 64 | No |

---

## Configuration

| Config Key | Type | Default | Description |
|------------|------|---------|-------------|
| `--modelo` | string | — | engine do registry, com o modelo (`openrouter:z-ai/glm-5.3-flash`); repetível |
| `--teto` | decimal | `10` | US$ por modelo nesta medida |
| `--chamadas` | int | `120` | chamadas por modelo nesta medida, só no modelo por assinatura (Decision 4) |
| `--paralelo` | int | `1` | chamadas ao mesmo tempo |
| `--id` | string | data e hora | medida nova ou a retomar |
| `SDD_PROVA_BASH` | caminho | o bash do `PATH` | bash que lê os adaptadores |

---

## Segurança

1. **Onde mora cada segredo:** `OPENROUTER_API_KEY` só no ambiente, lida pelo adaptador; o programa nunca a lê nem a grava, e tira a
   variável do ambiente dos testes dos casos. Um teste confere que ela não aparece em saída, arquivo nem argumento.
2. **Quem vê e quem muda cada tabela (RLS):** N.A. — sem banco.
3. **Credencial de cada agente ou integração:** a da revisão adversarial; teto de US$ por modelo e parada (S07); o modelo roda sem
   ferramenta, em pasta vazia (S20).
4. **Cabeçalhos e CORS do host:** N.A. — sem página.
5. **Itens aplicados no Define:** nenhum novo; S18 já atendido pela marca do material.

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
| 1.0 | 2026-12-29 | design-agent | Initial version |
| 1.1 | 2026-12-29 | design-agent | revisão D1: livro de chamadas e queda no meio (R1), limite por chamadas (R2), amostra que completa 10 (R3) |
| 1.2 | 2026-12-29 | design-agent | revisão D2: a explicação do gabarito também não pode estar no material (R1); duvidosos junto do provável que está na amostra (R2); `MANIFEST.txt` no manifest |
| 1.3 | 2026-12-29 | design-agent | revisão D3: a explicação só existe no defeito pontuado (R1); a procura usa o gabarito de todos os casos (N1) |
| 1.4 | 2026-12-29 | design-agent | revisão D4: 5xx fora dos documentados conta pelo máximo (R1); conferir e reservar na mesma trava (N1) |
| 1.5 | 2026-12-30 | build-agent | depois do piloto: decisões 6 e 7 reescritas (todo achado do arquivo é lido; ponto só com `sim`; leitor e motivo); sabotagem do AT-008 |

---

## Next Step

**Ready for:** `/sdd-build sdd/features/DESIGN_SDD_EVAL_REVIEW.md`
