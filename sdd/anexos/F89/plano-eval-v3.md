# Eval no SDD Open — documento técnico de implementação (v3)

> **Status:** proposta revisada, insumo para `/sdd-brainstorm` → `/sdd-define` de uma frente nova do SDD Open.
> **v3:** o hotfix da release (H1–H3) entra no plano como **fatia s0**, detalhada no §7.1.
> **Base lida:** `origin/main` do sdd-open em `365b4e9c` (21/12/2026). Referências `arquivo:linha` valem para esse commit.
> **Revisão externa da v1:** gpt-6.3-astra (OpenAI), grok-4.7 (xAI), qwen4-max (Alibaba), kimi-k3.1-pro (Moonshot).
> Os quatro deram o mesmo veredito: a direção é boa, mas a v1 não estava pronta para virar DEFINE. O §12 lista o que mudou.
> **Escopo:** eval de prompt, de processo em laço e de skill de agente, do Define até depois da publicação.
> **Fora do escopo:** benchmark de modelo, eval hospedado em fornecedor, painel de produção.

---

## 1. Objetivo

Hoje o SDD Open **planeja** o eval e não o **executa**. A frente fecha essa corrente:

1. todo prompt de produção, laço ou skill nasce com casos e um limiar já no Define;
2. o eval roda mais de uma vez por caso, em ambiente limpo, com avaliadores declarados;
3. o resultado vira um **recibo** amarrado ao que foi avaliado, e a release só sai com recibo válido;
4. mudar prompt, modelo, casos ou rubrica invalida o recibo;
5. a falha real vira caso novo depois da publicação.

**Critério de sucesso:** um DEFINE com `LLM Prompts: true` só chega à release com um recibo de eval válido para os
insumos atuais, ou com uma dispensa assinada por humano que aparece no bloco do OK. Nenhuma chave, variável de ambiente
ou opção de linha de comando produz um "aprovado" sem eval.

---

## 2. Diagnóstico do estado atual

| # | Lacuna | Onde está | Efeito |
|---|---|---|---|
| D1 | O eval não tem lugar **declarado** no DEFINE | `DEFINE_TEMPLATE.md:117` (um bloco de gate); o Define já ensina o **gate composto** (`sdd-define/SKILL.md:243-247`), mas nada obriga o eval a entrar nele | Feature com testes e prompt pode publicar só com os testes |
| D2 | O `threshold` não decide nada | `verify-gate.sh:11` ("informativo aqui"); o campo é lido (`:251`) e só impresso | Limiar escrito e limiar do comando podem divergir |
| D3 | "Eval mínimo pré-ship" é texto livre | `design-lint.py:44` confere só o preenchimento | O contrato do prompt cita um eval que não existe |
| D4 | O eval adiado não é cobrado | `fragments/LLM_PROMPTS_BUILD_REPORT.md:26` ("o eval fica para antes da release"); o tratamento de `--pendente` visível (`report-lint.py:504-539`) cobre o avaliador | Laço sem ground truth pode chegar à produção sem eval |
| D5 | Não há repetição padronizada e auditável | nenhum campo de tentativas no gate nem no molde (`LLM_PROMPTS_DESIGN.md:60`) | Modelo não determinístico passa por sorte, e ninguém vê quantas vezes rodou |
| D6 | Não há comparação de **medida** entre antes e depois | `gate-baseline.sh` prova que a asserção tem dentes (a base precisa ficar vermelha); não compara notas | Não se sabe se o prompt novo é melhor ou pior que o antigo |
| D7 | Troca de modelo não dispara nada | `prompt-drift-scan.sh` é heurística de arquivo e conteúdo, não de slug; o inventário já tem a coluna `Provedor/Modelo` (`LLM_PROMPTS_DESIGN.md:34`) e ninguém a confere | Descontinuação de modelo vira mudança silenciosa |
| D8 | Cenários de skill sem executor | 10 skills com pasta `evals/`; o teste visto confere versão (`tests/test_check_versions.py:96-99`) | O pacote publica skill sem medir se ela dispara e se comporta |
| D9 | Sem calibração de juiz LLM | `eval-agree.sh` mede concordância de **revisores**, não de juiz contra humano | Juiz não calibrado aprova o que um humano reprovaria |

**Defeitos que já existem hoje no gate da release.** Valem para toda feature, com ou sem LLM, e o eval depende deles
(o recibo do eval é conferido pela release). Entram nesta frente como **fatia s0**, publicável sozinha e antes da s1
(desenho, arquivos e critérios de aceite no §7.1):

- **H1 — a release não enxerga 3, 4 e 5.** A Fase 0a roda `verify-gate.sh --strict` (`sdd-release/SKILL.md:120`), que
  transforma 3, 4 e 5 em 1 (`verify-gate.sh:36-38`). A tabela logo abaixo (`:124-130`) decide por 3, 4 e 5, que nunca
  chegam, e não tem linha para 1. Correção: a release roda **sem** `--strict` e trata cada exit; o `--strict` fica para CI.
- **H2 — 64 é sempre "DEFINE antigo".** A tabela da release trata 64 como aviso (`:129`). Um bloco presente e malformado
  também sai 64 e passa como aviso. Correção: 64 só é aviso quando o DEFINE **não tem** bloco; bloco presente e inválido aborta.
- **H3 — `define_gate_kind` lê o primeiro `kind:` do arquivo inteiro** (`report-lint.py:163-172`), não o da seção do gate.
  Correção: limitar a busca à seção `## Verify Gate`.

O que já está certo e deve ser **reusado**:

- o contrato de exit do `verify-gate.sh` (0/2/3/4/5/64) e o trace JSONL;
- a evidência abrível do `report-lint.py` (`PATH_RE`: caminho entre crases, `.log`/`.txt`/`.md`, linha 65) e o Default-FAIL;
- a regra do `gate-shell-evidencia.sh`: log com `$ comando` e `[exit=N]` do próprio comando;
- o avaliador em contexto fresco (5d da `sdd-build`);
- o gate composto do Define, para quem já tem script de gate;
- o lote de curadoria com OK humano, para decisões de método (promoção de eval, §4.9).

---

## 3. Princípios (das documentações da Anthropic e da OpenAI)

| Princípio | Decisão no Open |
|---|---|
| O eval nasce antes do código ("eval-driven development") | Casos e limiar nascem no **Define** |
| Começar pequeno, com falhas reais | Mínimos baixos e explícitos (§4.2); o Brainstorm coleta as amostras |
| Casos dos dois lados | Todo conjunto tem casos em que o comportamento **não** deve ocorrer |
| Repetir; consistência ≠ capacidade | Métrica padrão é consistência: o caso só conta se passou em **todas** as k tentativas |
| Ambiente limpo a cada tentativa | Estado novo por tentativa; o projeto fica disponível, o estado de tentativas anteriores não |
| Avaliador por código primeiro; juiz LLM só calibrado | Avaliadores fechados na s1; juiz só na s3, com recibo de calibração |
| Julgar o resultado, não o caminho | Avaliadores olham a saída e o estado final; o rastro é diagnóstico, não critério único |
| Ler as transcrições | Recibo de leitura no BUILD_REPORT |
| Falha observada é falha | 0% de acerto é **vermelho**, com o aviso de conferir o caso; só falta de ferramenta é inconclusivo |
| Rodar a cada mudança e troca de modelo | O recibo é amarrado aos insumos; mudou insumo, recibo vence |
| Não depender de eval hospedado | Tudo local: bash 3.2 + Python 3.9 stdlib; engines pelos adaptadores existentes |

As recomendações dos fornecedores são **orientação**; números como mínimos de casos e limiares são **decisões do SDD
Open**, ajustáveis no `sdd/config.yaml`.

---

## 4. Arquitetura

### 4.1 Visão geral

Um script com subcomandos, `sdd/bin/eval.sh` (casca bash 3.2, núcleo Python 3.9 stdlib), com **um dono por etapa**:

| Subcomando | Quem chama | Chama engine? | O que faz |
|---|---|---|---|
| `eval.sh lint <DEFINE>` | Define, Design | não | confere a suíte, os casos e a ligação com ATs e inventário |
| `eval.sh run <DEFINE>` | Build (uma vez por versão dos insumos) | **sim** | roda os casos, grava o recibo e o log de evidência |
| `eval.sh check <DEFINE>` | `verify-gate.sh`, release, CI | não | confere se há recibo **válido para os insumos atuais** e se ele atinge o limiar |
| `eval.sh base <DEFINE>` | Build (s2) | sim | roda a mesma suíte contra a base e compara caso a caso |
| `eval.sh skill <skill>` | versão nova de skill (s4) | sim | eval de seleção e de comportamento de skill |

```
DEFINE ── ## Eval Suite (```json) ── casos em sdd/evals/{F}/cases.jsonl
   ▼                       eval.sh lint
DESIGN ── Eval mínimo pré-ship = EVAL-nnn       (design-lint confere a ligação)
   ▼
BUILD ─── eval.sh run ──► sdd/evals/{F}/runs/<id>/        (bruto, fora do git)
                     └──► sdd/reports/evidence/{F}/EVAL.log  (recibo, no git, sem dado do caso)
   ▼
verify-gate.sh ── gate de hoje ── e, com ## Eval Suite, eval.sh check (sem engine, sem custo)
   ▼
RELEASE ── eval.sh check · report-lint --pendente · gatilho de mudança (s3)
   ▼
PÓS-DEPLOY ── proposta de promoção e caso novo de incidente → lote de curadoria (OK humano)
```

A engine roda **só no Build**. O gate e a release conferem o recibo: não pagam de novo nem produzem um segundo resultado
diferente para a mesma versão.

### 4.2 A pasta da suíte

```
sdd/evals/{F}/
  cases.jsonl            # casos (esquema §5.2), versionado
  ruins/                 # saídas ruins de referência: cada avaliador TEM de reprovar estas (§4.4, passo 4)
  rubricas/              # só a partir da s3
  calibracao/            # só a partir da s3
  runs/<id>/             # bruto de cada rodada, fora do git (sdd/evals/*/runs/ no .gitignore)
```

- `<id>` = `AAAAMMDD-HHMMSS-<6 hex>`, único; `eval.sh run` trava a feature (arquivo de trava) para não haver duas rodadas
  simultâneas. Rodada interrompida grava `estado: incompleta` e **invalida** o recibo anterior.
- Mínimos por eval (configuráveis; valem casos **distintos** por eval):

| Tipo do alvo | Casos mínimos (pacote / aluno) | Casos "não deve ocorrer" | Tentativas padrão |
|---|---|---|---|
| `one-shot` | 10 / 5 | ≥ 1 | 3 |
| `loop` (tarefa ponta a ponta) | 5 / 3 | ≥ 1 | 3 |
| `ferramenta` chamada pela IA | 10 / 5, incluindo argumento inválido | ≥ 2 | 3 |
| skill do pacote | 10 de seleção (≥ 2 sem disparo) + 3 de comportamento | — | 3 |

O mínimo do aluno vale quando `sdd/config.yaml` não tem `eval.perfil: pacote`.

### 4.3 O bloco `## Eval Suite` no DEFINE

Fica ao lado do `## Verify Gate`, sem mudar o contrato dele. É **JSON estrito** em cerca ```` ```json ````, porque a stdlib
do Python 3.9 não lê YAML aninhado e o `field()` do `verify-gate.sh` só lê chaves planas. O bloco não usa a chave `kind`,
para não confundir o `define_gate_kind` (H3).

```json
{
  "eval_suite": {
    "versao_contrato": 1,
    "casos": "sdd/evals/{F}/cases.jsonl",
    "evals": [
      {
        "id": "EVAL-001",
        "at": "AT-004",
        "alvo": {"id": "ALVO-1", "tipo": "one-shot", "nome": "classificador_extrato",
                 "executor": "cmd", "argv": ["python3", "-B", "scripts/classificar.py"],
                 "entrada": "stdin-json", "timeout_s": 120},
        "avaliadores": ["campos_json", "igual"],
        "tentativas": 3,
        "limiar": {"casos_consistentes_min": 9}
      }
    ]
  }
}
```

- **Alvo:** o ponto de entrada do produto (o script, a função ou a rota que o produto usa), não uma chamada genérica ao
  fornecedor. O `alvo.id` nasce no Define com tipo provisório; o Design liga o `alvo.id` à linha do inventário.
- **Entrada:** `argv` como lista, caso entregue por `stdin` em JSON. **Nunca** interpolação de texto do caso em shell.
- **Ambiente:** o executor roda com variáveis de ambiente em lista permitida (`eval.env_permitidas` no config, por padrão
  vazia além de `PATH`, `HOME` temporário e as chaves que o alvo declarar). Isso **não** é sandbox: alvo com efeito
  externo (grava em banco, envia, cobra) exige ferramentas simuladas ou ambiente descartável, declarado no caso.
- **Limiar:** em **contagem**, que é o que a granularidade permite: `casos_consistentes_min: 9` de 10. Só `>=` na v1.
- **Executores:** `cmd` na s1. `claude`/`codex`/`gemini`/`openrouter` pelos adaptadores na s2, depois de um levantamento
  das capacidades de cada adaptador (flags, rastro, uso de tokens), com teste de contrato.

Regras do `eval.sh lint` (exit 0 válido · 1 violações · 64 uso, igual ao `design-lint.py`):

- todo `EVAL-nnn` cita um `AT-nnn` que existe; todo `AT` de qualidade de LLM tem um eval;
- casos existem, passam no esquema (§5.2) e cumprem os mínimos; há casos "não deve ocorrer";
- cada avaliador tem pelo menos uma saída em `ruins/` declarada para ele;
- `LLM Prompts: true` sem `## Eval Suite`: violação, a não ser com a linha
  `| **Eval** | dispensado — <motivo> · recibo: <nome> AAAA-MM-DD |` no Technical Context.

Onde roda no Define: **isolado**, no passo de autoria da suíte, e não pelo `verify-gate.sh --checar`, que exige a
Governança já fechada (`verify-gate.sh:194-208`).

### 4.4 `eval.sh run`

1. Lê o bloco, calcula o **digest dos insumos** (§4.6) e abre a rodada `<id>`.
2. Para cada caso e tentativa `t`: estado novo (pasta temporária para escrita, `HOME` temporário, nenhuma saída de
   tentativa anterior visível), roda o alvo com `argv` e `stdin`, respeita `timeout_s`. Grava a saída bruta em `runs/<id>/`.
3. Aplica os avaliadores na ordem declarada. Avaliadores fechados da s1:
   `igual` (valor esperado), `contem` (texto), `regex`, `campos_json` (subconjunto conferível na stdlib: chaves
   obrigatórias, tipos, valores permitidos), `codigo` (função do projeto, tratada como **código confiável**, chamada com
   `argv`, saída e caso por `stdin`, timeout). JSON Schema completo fica fora: a stdlib não o valida.
4. **Eval dos avaliadores:** antes de contar, roda cada avaliador sobre as saídas de `ruins/`. Avaliador que aprova uma
   saída ruim invalida a rodada (exit 2, "o avaliador X aprovou a saída ruim Y"). É o mesmo princípio do `gate-baseline.sh`:
   uma checagem que não reprova nada não prova nada.
5. Conta por eval: `casos_consistentes` (passou nas k tentativas), `casos_com_acerto` (passou em ao menos uma) e as
   contagens brutas. A decisão usa só contagens inteiras.
6. Grava o recibo em `sdd/reports/evidence/{F}/EVAL.log`: 1ª linha `$ comando`, depois uma linha por eval
   (`EVAL-001 consistentes=9/10 com_acerto=10/10 tentativas=3 limiar>=9 VERDE`), o digest, o `<id>` e, no fim,
   `[exit=N]`. O log tem **só a saída do executor**, que nunca imprime entrada nem saída de caso, só ids e contagens.
7. Grava o trace em `sdd/traces/{F}.eval.jsonl`, arquivo próprio, para não inflar a contagem de voltas vermelhas do gate
   (`grep -c '"exit":2' sdd/traces/{F}.jsonl`).

Contrato de exit:

| Exit | Quando |
|---|---|
| 0 | todos os evals atingiram o limiar |
| 2 | algum eval abaixo do limiar, avaliador que aprovou saída ruim, ou caso com 0% em todas as tentativas (a mensagem manda conferir o caso e a solução de referência, mas o resultado é vermelho) |
| 3 | não deu para avaliar: executor ausente, chave ausente, timeout de infraestrutura em todas as tentativas |
| 64 | bloco, casos ou configuração inválidos |

Não há exit 4 no eval: rótulo humano faltando (s3) é 64, "falta rótulo".

**Custo:** antes de rodar, mostra o número de chamadas (casos × tentativas × alvos; com juiz, mais as do juiz) e o teto
`eval.chamadas_max`. Acima do teto, para e pede o OK. Valor em dinheiro só aparece quando o adaptador informa uso e o
preço do modelo é conhecido; preço desconhecido aparece como **desconhecido**, nunca como zero.

### 4.5 Integração com o `verify-gate.sh` e a release

`verify-gate.sh`, mudança mínima:

1. **Limiar do `kind: eval` antigo:** se a saída tem a linha `METRIC <nome>=<valor>` e o `pass_when` passou, compara com o
   `threshold` (formato `<nome> >= <número>`); abaixo ⇒ 2. **Sem** a linha `METRIC`, comportamento de hoje mais um aviso.
   Gate antigo verde continua verde.
2. **Com `## Eval Suite`:** depois que o gate de hoje decidir verde (entre a avaliação do `pass_when` e o
   `echo "✅ GATE VERDE"`, `verify-gate.sh:343-345`), roda `eval.sh check`. Recibo ausente, vencido ou abaixo do limiar ⇒
   2, com a mensagem "rode `eval.sh run`". O verde só é impresso depois do check.
3. **`manual-ux` com `## Eval Suite`:** o `eval.sh check` roda **antes** do `finalizar 4`; se ele falhar, sai 2.
4. `--print`, `--checar`, `--strict` e o trace de hoje não mudam.

Release (depende da s0, §7.1):

- o gate entra pelo `release-gate.sh` da s0, que já roda o `verify-gate.sh` sem `--strict` e, com `## Eval Suite`, recebe
  o `eval.sh check` dentro dele; a s1 acrescenta na tabela de decisão a linha "recibo de eval ausente ou vencido ⇒
  `ABORTAR`, rode `eval.sh run`";
- `report-lint.py --pendente` reprova: recibo ausente para eval declarado, dispensa sem recibo humano, e a lacuna do
  molde (ver §5.3; o fragmento `LLM_PROMPTS_BUILD_REPORT.md` muda na mesma fatia para não ensinar mais "o eval fica para
  antes da release").

### 4.6 O recibo vale para os insumos, não para o commit

Amarrar ao SHA é circular: o commit que grava o recibo muda o SHA. O recibo guarda o **digest dos insumos**:

- o bloco `## Eval Suite` e o `cases.jsonl`;
- os arquivos do alvo: o `Arquivo de destino` da linha do inventário e, em `loop`, a `LOOP_SPEC.md` e os estágios
  derivados; mais os arquivos que o eval declarar em `alvo.depende_de`;
- o `Provedor/Modelo` da linha do inventário e o slug efetivo que o alvo reportar;
- as saídas `ruins/`, as rubricas e a versão do `eval.sh`.

O `eval.sh check` recalcula o digest: diferente do recibo ⇒ recibo vencido ⇒ 2. O SHA entra no recibo só como
informação. Commit só de documentação não vence o recibo; mudança de prompt, modelo, casos ou rubrica vence.

### 4.7 Antes e depois: `eval.sh base` (s2)

- Cria uma cópia isolada da base e roda **o executor atual** (`eval.sh` da frente) com a suíte atual contra **o produto
  anterior**. Não reusa a sobreposição automática de `sdd/bin/` do `gate-baseline.sh`, que levaria o executor novo junto
  com o código que deveria ficar antigo.
- Compara **caso a caso**: lista os casos que passavam na base e falham agora (regressão) e os que passaram a passar.
- Eval com `"regressao": true`: qualquer caso que passava e passou a falhar ⇒ 2. Sem tolerância decimal: com 10 casos e
  3 tentativas, a medida anda de 0,1 em 0,1 e uma tolerância de 0,02 não teria significado.
- Comportamento novo: só registra. O BUILD_REPORT cita `BASELINE-eval.log` na coluna `Antes`.

### 4.8 Gatilho de mudança (s3)

Roda na release, com ou sem DEFINE:

1. Fonte primária: o inventário `LLM Prompts` dos DESIGNs ativos e arquivados (colunas `Arquivo de destino` e
   `Provedor/Modelo`) e as suítes de regressão. Fonte complementar: `prompt-drift-scan.sh` nos arquivos do diff.
2. Arquivo do diff que é alvo de algum eval ⇒ exige recibo válido (§4.6) desse eval.
3. Arquivo marcado pelo scanner **sem** eval associado ⇒ 2, "prompt sem eval": cria-se o eval ou se classifica o achado como
   falso positivo numa lista versionada (`sdd/evals/falsos-positivos.txt`, com motivo).
4. Troca de slug de modelo: detectada pelo `Provedor/Modelo` do inventário e por `eval.modelo_pattern`. Com o slot
   vazio e diff no wrapper de LLM do projeto, aviso explícito: "o gatilho de modelo está desligado".

### 4.9 Depois da publicação

Por acréscimo, no commit de papel que a `sdd-release` já faz, **sem decidir nada sozinho**:

- **Promoção para regressão:** eval com `casos_consistentes` no máximo em duas rodadas registradas (os recibos ficam no
  git, então o histórico existe em clone novo) vira **proposta** na fila do lote de curadoria. Com o OK humano, o eval
  ganha `"regressao": true` **no mesmo lugar**, por referência, sem copiar a suíte para outra pasta.
- **Falha real vira caso:** o modo incidente da `sdd-seguranca`, a `sdd-iterate` e o lote da curadoria perguntam "isto
  vira caso de eval?". Sim ⇒ o caso passa pela `sdd-higiene-dado` e entra em `cases.jsonl` com `origem: incidente-<data>`.

### 4.10 Juiz LLM (s3)

- Rubrica em `rubricas/EVAL-nnn.md`. Saída estruturada: `{"decisao": "passa" | "nao_passa" | "incerto", "motivo": "…"}`,
  com o motivo curto e ligado a um item da rubrica. `incerto` conta como não passa e é listado à parte.
- **Calibração** (`eval.sh calibrar`): 10 a 20 saídas reais com rótulo humano, **das duas classes**. O recibo traz a matriz
  de confusão, o acerto e o kappa (só como diagnóstico, marcado "indefinido" quando a amostra não permite). Regra de uso:
  acerto ≥ `eval.juiz_acerto_min` (0,8) **e** nenhum falso "passa" nos casos marcados como críticos.
- O recibo de calibração vence quando muda a rubrica, o **modelo do juiz** ou o **prompt do juiz**.
- Juiz de outro fornecedor é **recomendação**, não regra: o `openrouter` pode rotear para o mesmo modelo do alvo, e a
  independência real vem da calibração.

### 4.11 Eval das skills do pacote (s4)

- **Dois tipos de caso, separados:** `selecao` (a skill deve ou não ser escolhida para este pedido; campo
  `deve_disparar`) e `comportamento` (a skill já foi chamada; o que ela deve e não deve fazer). Os casos atuais
  `negative_control` são de **comportamento** (a skill age e recusa uma ação indevida) e não viram "não disparar".
- **Migração:** o esquema novo sobe o `version` de cada `evals/cases.json` (o `test_check_versions.py` confere). `expected`
  continua válido como checklist; o que puder virar avaliador fechado vira, o resto vai para rubrica na s3.
- **Ambiente:** cada tentativa roda num **repositório descartável** (cópia temporária com estado inicial conhecido),
  nunca no projeto de quem roda, porque os casos instalam hook e mexem em configuração do git. Conferências: arquivos
  criados, conteúdo, `.git/hooks` e `.git/config` comparados ao estado inicial, e ferramentas externas simuladas.
- **Medida por engine:** taxa de disparo correto e taxa de falso disparo por tentativa, e consistência nos casos de
  comportamento. Limiar de publicação por engine no manifest da skill.
- **Onde roda:** sob demanda e na versão nova de skill. O CI roda só `eval.sh skill --seco` (confere esquema, sem engine).
- **Pré-requisito:** o levantamento dos adaptadores da s2 diz se cada engine mostra no rastro que a skill foi carregada.
  Engine que não mostra fica só com casos de comportamento.

---

## 5. Esquemas

### 5.1 `sdd/config.yaml` (slots novos, todos com padrão)

```yaml
eval:
  perfil: aluno              # aluno | pacote (mínimos do §4.2)
  tentativas_padrao: 3
  chamadas_max: 200          # acima disso, eval.sh run para e pede o OK
  env_permitidas: ""         # variáveis de ambiente extras que o alvo recebe
  juiz_acerto_min: 0.8       # s3
  modelo_pattern: ""         # s3; vazio = gatilho de modelo desligado, com aviso
```

`runs/` fica fora do git sempre (linha no `.gitignore` criada pela s1); o que vai para o git é o recibo.

### 5.2 Uma linha de `cases.jsonl`

```json
{"id": "C-007", "eval": ["EVAL-001"], "tipo": "positivo",
 "entrada": {"texto": "PIX RECEBIDO JOAO 1.250,00"},
 "esperado": {"categoria": "receita_servico"},
 "origem": "amostra-brainstorm", "dado_real": false}
```

- `tipo`: `positivo` | `nao_deve_ocorrer` | `borda` | `adversarial`.
- `dado_real: true` exige ter passado pela `sdd-higiene-dado`; o `eval.sh lint` recusa `dado_real: true` sem o registro
  dela. `anonimizado` saiu: a marca não provava nada.
- Conjunto separado contra sobreajuste (`cases.validacao.jsonl`), quando usado, **não** é entregue ao `sdd-prompt-builder`;
  o brief do builder lista só `cases.jsonl`.

### 5.3 BUILD_REPORT: seção `## Evals`

```markdown
| Eval | AT | Consistentes | Com acerto | Limiar | Antes | Evidência | Transcrições lidas |
|---|---|---|---|---|---|---|---|
| EVAL-001 | AT-004 | 9/10 | 10/10 | >= 9 | 7/10 · `sdd/reports/evidence/F/BASELINE-eval.log` | `sdd/reports/evidence/F/EVAL.log` | 3 falhas lidas: C-002, C-007, C-009 |
```

O `report-lint.py` ganha uma checagem própria desta seção, sem mudar a semântica da tabela de ATs: a evidência entre
crases e em `.log`; o log com `[exit=0]`; o valor da coluna igual ao do recibo; e a coluna de transcrições preenchida.
A tabela de ATs continua citando o `EVAL.log` como evidência dos ATs ligados.

---

## 6. Mudanças por fase (texto em `.agents/skills/` + `sdd-open.sh sync`)

| Skill | Mudança |
|---|---|
| `sdd-brainstorm` | Com sinal de LLM, coleta amostras e falhas conhecidas: viram os primeiros casos |
| `sdd-define` | Novo passo de autoria da suíte (depois do Verify Gate e antes da Governança): bloco `## Eval Suite`, `cases.jsonl`, `ruins/`, `eval.sh lint` isolado |
| `sdd-design` | 5.5: "Eval mínimo pré-ship" passa a ser `EVAL-nnn` ou `dispensado — motivo`; o `design-lint.py` confere que o id existe e cobre os três tipos do inventário, incluindo `ferramenta` |
| `sdd-prompt-builder` | Recebe `cases.jsonl` junto com o contrato; nunca recebe o conjunto de validação |
| `sdd-loop-builder` | "Sem ground truth" vira suíte com o mínimo do perfil ou dispensa com recibo humano; deixa de ser saída aceita na release |
| `sdd-build` | `eval.sh run` (uma vez por versão dos insumos) e, na s2, `eval.sh base`; leitura de transcrições; seção `## Evals` |
| `sdd-release` | s0: passo 4 pelo `release-gate.sh`; s1: linha do recibo de eval na tabela de decisão; `--pendente` estendido; na s3, gatilho de mudança; pós-deploy, propostas para o lote |
| `sdd-iterate` | Mudar prompt, modelo ou casos vence o recibo; a skill avisa e manda rodar `eval.sh run` |
| `sdd-drive` | Conta o `eval.sh run` como etapa da rodada; respeita o teto de chamadas |
| `sdd-seguranca` | Modo incidente pergunta "isto vira caso de eval?" |

Antes de cada fatia, levantar o contrato atual das skills e scripts que ela toca e que não entraram nesta revisão:
`sdd-drive`, `sdd-iterate`, `sdd-brainstorm`, `sdd-prompt-builder`, `sdd-seguranca`, `versao-nova.sh`,
`gate-shell-evidencia.sh`, `lib/python.sh`, `sdd-open.sh sync` e `sdd/config.yaml`.

---

## 7. Plano de fatias

| Fatia | Fecha | Entregáveis | Gate da fatia |
|---|---|---|---|
| **s0 — Hotfix do gate da release** (antes da s1; publicável sozinha, versão de correção) | H1, H2, H3 | `release-gate.sh`; passo 4 da Fase 0a da `sdd-release` reescrito; `define_gate_kind` restrito à seção do gate; origem `release` no trace | §7.1 |
| **s1 — Corrente fechada de ponta a ponta** | D1–D5 | `eval.sh lint`, `run` (executor `cmd`, avaliadores fechados, tentativas, `ruins/`, recibo, trava), `check`; bloco `## Eval Suite` no molde; ligação no `design-lint.py`; `verify-gate.sh` (limiar com `METRIC`, `check`, `manual-ux`); `--pendente` estendido; fragmento do BUILD_REPORT corrigido; `.gitignore` | ATs abaixo |
| **s2 — Engines e antes/depois** | D6 | levantamento e teste de contrato dos adaptadores; executores `claude`/`codex`/`gemini`/`openrouter`; `eval.sh base` | `tests/test_eval_adaptadores.py`, `tests/test_eval_base.py` (adaptador falso) |
| **s3 — Juiz e gatilho** | D7, D9 | `eval.sh calibrar`, avaliador `juiz`; gatilho de mudança; slots `juiz_*` e `modelo_pattern` | `tests/test_eval_calibrar.py`, `tests/test_eval_gatilho.py` |
| **s4 — Skills e ciclo de vida** | D8, §4.9 | `eval.sh skill`; esquema novo com `version` subida; propostas pós-deploy; rodada real nas 10 skills | `tests/test_eval_skill.py` + recibo humano de uma rodada em Claude Code e em Codex |

### 7.1 Fatia s0 — Hotfix do gate da release

**Por que vem primeiro.** Toda feature passa pelo passo 4 da Fase 0a da `sdd-release`, com ou sem LLM. Hoje esse passo
tem três defeitos que deixam passar o que deveria parar. A s1 acrescenta mais um motivo de parada (recibo de eval), e não
adianta acrescentá-lo num passo que já não distingue os motivos que tem.

**O defeito em detalhe**

| # | O que acontece hoje | Onde | Consequência |
|---|---|---|---|
| H1 | O passo 4 roda `verify-gate.sh --strict`, que troca 3, 4 e 5 por 1 antes de sair | `sdd-release/SKILL.md:120`; `verify-gate.sh:106-108` | A tabela da skill (`:124-130`) decide por 3 (resolver ou dispensar), 4 (exigir recibo) e 5 (voltar ao Define), mas recebe 1 e não tem linha para ele. O agente improvisa: um 5 (spec ambígua, que "não se dispensa") pode ser tratado como inconclusivo |
| H2 | Todo 64 é lido como "DEFINE anterior ao gate" e vira só aviso | `sdd-release/SKILL.md:129` | O `verify-gate.sh` sai 64 em dez situações (`:116`, `:118-119`, `:136`, `:139`, `:148`, `:237`, `:265`, `:270`, `:277`, `:292`), entre elas `kind` inválido e `cmd` vazio num bloco **presente**. Um gate quebrado publica com aviso |
| H3 | `define_gate_kind` pega o primeiro `kind:` do arquivo inteiro | `report-lint.py:163-172`, usado em `:656` e `:815` | Um `kind:` que apareça antes do gate (exemplo de código, bloco de outra seção, a suíte de eval da s1 se usasse YAML) troca o tipo do gate, e o `report-lint` exige ou dispensa a coluna `Antes` errado |

**O desenho**

1. **`sdd/bin/release-gate.sh`** (novo, bash 3.2, sem Python): é a única porta da release para o Verify Gate.
   ```
   release-gate.sh <DEFINE.md>          # roda o gate uma vez, sem --strict, e traduz para a decisão da release
   release-gate.sh --sem-define <F>     # repassa para verify-gate.sh --sem-define (registro no trace)
   ```
   Roda `verify-gate.sh` **uma vez**, sem `--strict`, com `SDD_TRACE_SRC=release`, guarda o exit original e decide:

   | Exit do `verify-gate.sh` | Condição extra | `release-gate.sh` sai | `RESULTADO:` | O que a release faz |
   |---|---|---|---|---|
   | 0 | — | 0 | `VERDE` | segue |
   | 2 | — | 2 | `ABORTAR` | volta ao build |
   | 3 | — | 3 | `DECIDIR` | resolve (roda onde a ferramenta existe) ou dispensa com evidência equivalente, que vai para o bloco do OK (0d) |
   | 4 | — | 4 | `RECIBO` | exige o recibo humano no BUILD_REPORT (o passo 5, `report-lint`, confere) |
   | 5 | — | 2 | `ABORTAR` | volta ao Define: spec ambígua não se dispensa |
   | 64 | o DEFINE existe e **não** tem título `## Verify Gate` | 0 | `AVISO` | segue com o aviso "DEFINE anterior ao gate" no bloco do OK |
   | 64 | qualquer outro caso (bloco presente e inválido, arquivo inexistente, fora de repositório git) | 2 | `ABORTAR` | corrige o DEFINE; um gate quebrado não publica |
   | outro | — | 2 | `ABORTAR` | exit inesperado é tratado como vermelho, com o número na mensagem |

   Contrato próprio: `0` segue (o `RESULTADO:` diz se é `VERDE` ou `AVISO`) · `2` aborta · `3` decisão humana ·
   `4` recibo · `64` uso errado do próprio `release-gate.sh`. A presença do bloco é decidida pela mesma regra de título que
   o `verify-gate.sh` usa (`^##[[:space:]]+Verify Gate`), para os dois nunca discordarem.

2. **`verify-gate.sh`**, mudança mínima: aceita `SDD_TRACE_SRC=release` (só esse valor; qualquer outro é ignorado) para
   que a linha do trace diga `src: release`, que o `custo-feature.sh:660` já conta. Nada mais muda: exits, `--strict`,
   `--print`, `--checar` e `--sem-define` ficam iguais. O `--strict` continua servindo ao CI (`publish-gate.yml:109`).

3. **`sdd-release/SKILL.md`**, passo 4 da Fase 0a: troca o bloco `verify-gate.sh --strict …` por
   `bash sdd/bin/release-gate.sh sdd/features/DEFINE_{F}.md` e a tabela de 7 linhas pela tabela de decisão acima, com a
   frase de que o `RESULTADO: AVISO` vai para o bloco do OK. A linha "sem DEFINE" passa a usar
   `release-gate.sh --sem-define <F>`. Editar em `.agents/skills/` e rodar `sdd-open.sh sync`.

4. **`report-lint.py`, `define_gate_kind`**: lê o `kind:` só dentro do primeiro bloco cercado da seção
   `## Verify Gate` (mesma extração do `verify-gate.sh`: do título até o próximo `## `, primeira cerca). Sem seção ou sem
   `kind:` nela, devolve `None`, como hoje faz quando não acha. Os dois usos (`:656` e `:815`) passam a receber o tipo certo.

5. **Documentação:** o fragmento `VERIFY_GATE.md` e o `docs/` do gate ganham uma linha: "a release chama o gate pelo
   `release-gate.sh`; `--strict` é para CI".

**Critérios de aceite da s0 (EARS)**

Comportamento novo (cada um nasce vermelho contra a base):

- **AT-H01** — *When* o `verify-gate.sh` sai 3, *the* `release-gate.sh` *shall* sair 3 com `RESULTADO: DECIDIR`.
- **AT-H02** — *When* o gate é `manual-ux` (exit 4), *the* `release-gate.sh` *shall* sair 4 com `RESULTADO: RECIBO`.
- **AT-H03** — *When* o DEFINE tem marcador de ambiguidade (exit 5; fixture `sdd/fixtures/DEFINE_FIXTURE_NEEDS_CLARIFICATION.md`),
  *the* `release-gate.sh` *shall* sair 2 com "volte ao Define".
- **AT-H04** — *When* o DEFINE tem `## Verify Gate` com `kind` inválido, *the* `release-gate.sh` *shall* sair 2 com
  "bloco do gate inválido", e não aviso.
- **AT-H05** — *When* o DEFINE tem `## Verify Gate` com `cmd` vazio num `kind: test`, *the* `release-gate.sh` *shall* sair 2.
- **AT-H06** — *When* o DEFINE existe e não tem `## Verify Gate`, *the* `release-gate.sh` *shall* sair 0 com
  `RESULTADO: AVISO` e a frase "DEFINE anterior ao gate".
- **AT-H07** — *When* o caminho do DEFINE não existe, *the* `release-gate.sh` *shall* sair 2.
- **AT-H08** — *When* o `release-gate.sh` roda um gate, *the* trace *shall* ganhar uma linha com `"src":"release"` e o exit
  **original** do `verify-gate.sh`.
- **AT-H09** — *When* o DEFINE tem `kind: smoke` num bloco antes da seção `## Verify Gate` e `kind: test` dentro dela, *the*
  `define_gate_kind` *shall* devolver `test`.
- **AT-H10** — *When* se lê `.agents/skills/sdd-release/SKILL.md`, *the* texto *shall* citar `release-gate.sh` no passo 4 e
  não conter `verify-gate.sh --strict` (teste de texto, no padrão dos `tests/test_f*_textos.py`).

Não regressão (passam na base e depois):

- **AT-H11** — `verify-gate.sh --strict` continua trocando 3, 4 e 5 por 1 (a checagem do `publish-gate.yml:109` segue verde).
- **AT-H12** — `verify-gate.sh` sem opção mantém os exits de hoje nas fixtures de 0, 2, 3, 4, 5 e 64.
- **AT-H13** — com `SDD_TRACE_SRC` ausente ou com valor diferente de `release`, a linha do trace continua `"src":"verify-gate"`.
- **AT-H14** — `define_gate_kind` devolve o mesmo valor de hoje para DEFINE cujo único `kind:` está no gate, e `None` para
  DEFINE sem gate.
- **AT-H15** — `release-gate.sh --sem-define <F>` sai 0 e grava a mesma linha de trace que `verify-gate.sh --sem-define`
  grava hoje (`kind: no-define`).

**Gate da s0:** `python3 -B -m unittest tests/test_release_gate.py tests/test_report_lint_gate_kind.py`, com um bloco
por AT no script de gate composto, mais a suíte inteira do pacote verde. Bash 3.2 e Git Bash no Windows, como o resto
de `sdd/bin/`.

**Fora da s0:** mexer no contrato do `verify-gate.sh`, no `--strict` ou nos usos dele no CI e nos DEFINEs do acervo.

### 7.2 Critérios de aceite da s1 (para o DEFINE, em EARS)

**Comportamento novo** (cada um nasce **vermelho** contra a base, provado pelo `gate-baseline.sh`):

- **AT-001** — *When* o DEFINE tem `LLM Prompts: true` sem `## Eval Suite` e sem a linha de dispensa, *the* `eval.sh lint`
  *shall* sair 1 com a frase que manda escrever a suíte.
- **AT-002** — *When* o `EVAL-nnn` citado no DESIGN não existe no DEFINE, *the* `design-lint.py` *shall* sair **1** citando o
  id e a linha.
- **AT-003** — *When* um gate `kind: eval` imprime `METRIC recall=0.79` com `threshold: "recall >= 0.80"` e o comando sai 0,
  *the* `verify-gate.sh` *shall* sair 2.
- **AT-004** — *When* o alvo acerta 8 de 10 casos em todas as tentativas com limiar `casos_consistentes_min: 9`, *the*
  `eval.sh run` *shall* sair 2 e gravar `EVAL-001 consistentes=8/10 … VERMELHO` no `EVAL.log`.
- **AT-005** — *When* um avaliador aprova uma saída de `ruins/`, *the* `eval.sh run` *shall* sair 2 nomeando o avaliador e a saída.
- **AT-006** — *When* um caso falha em todas as tentativas por decisão dos avaliadores, *the* `eval.sh run` *shall* sair 2,
  não 3.
- **AT-007** — *When* o arquivo do alvo muda depois do recibo, *the* `eval.sh check` *shall* sair 2 com "recibo vencido".
- **AT-008** — *When* o gate principal fica verde e o `eval.sh check` sai 2, *the* `verify-gate.sh` *shall* sair 2 sem imprimir
  `GATE VERDE`.
- **AT-009** — *When* o gate é `manual-ux` e o DEFINE tem `## Eval Suite` sem recibo válido, *the* `verify-gate.sh` *shall*
  sair 2 antes do exit 4.
- **AT-010** — *When* o BUILD_REPORT declara um eval sem recibo, ou uma dispensa sem recibo humano, *the*
  `report-lint.py --pendente` *shall* sair 1 citando a linha.
- **AT-011** — *When* um caso traz texto com aspas, `;` e `$(…)`, *the* `eval.sh run` *shall* entregá-lo ao alvo por `stdin`
  sem executá-lo (teste com alvo que grava a entrada recebida e um arquivo-sentinela que não pode ser criado).
- **AT-012** — *When* o `EVAL.log` é gravado, *the* arquivo *shall* não conter nenhum texto de `entrada` nem de `esperado`
  dos casos (teste com marcadores únicos nos casos).

**Não regressão** (cada um passa **na base e depois**):

- **AT-013** — gate `kind: eval` antigo, verde e **sem** linha `METRIC`: mesmo exit de hoje (0), com aviso.
- **AT-014** — `--print`, `--checar` e `--strict` em DEFINE sem `## Eval Suite`: mesma saída e exit de hoje.
- **AT-015** — `manual-ux` sem `## Eval Suite`: exit 4, como hoje.
- **AT-016** — DEFINE sem bloco de gate: 64, como hoje; o trace continua com uma linha por execução e
  `SDD_TRACE=off` continua desligando.
- **AT-017** — BUILD_REPORT sem seção `## Evals` e DEFINE sem `LLM Prompts: true`: `report-lint.py` com o exit de hoje.
- **AT-018** — três DEFINEs reais do acervo (achados por `sdd-archive.py`), um com `LLM Prompts: true` anterior à frente:
  `verify-gate.sh` com o exit de hoje; o caso com `LLM Prompts: true` recebe **aviso** (a exigência vale só para DEFINE
  com `versao_contrato` ou criado depois da versão que publica a s1).

---

## 8. Restrições de implementação

- **Portabilidade:** bash 3.2, Python 3.9 stdlib, Windows pelo Git Bash (`lib/python.sh`). Timeout por `subprocess`
  com `timeout=`, nunca `SIGALRM`. Pastas temporárias por `tempfile`, não `mktemp`.
- **Sem dependência nova:** JSON no lugar de YAML aninhado; subconjunto de esquema conferível na stdlib.
- **Testes sem rede:** executor `cmd` com alvos de teste e adaptador falso que devolve transcrições gravadas.
- **Segredo e dado de cliente:** o recibo nunca contém dado de caso (AT-012); `runs/` fora do git; a trava de segredo nos
  logs (F57) e o `gate-shell-evidencia.sh` valem para o `EVAL.log`.
- **Contrato de exit:** nenhum exit existente do `verify-gate.sh` muda de significado (AT-013 a AT-016). O eval só
  acrescenta caminhos para 2.
- **Isolamento:** o executor dá estado limpo, não sandbox de segurança. Alvo com efeito externo exige simulação declarada.
- **Arquivos gerados:** editar `.agents/skills/` e rodar `sdd-open.sh sync`; nunca `.claude/skills/`.

---

## 9. Decisões (respostas propostas às dúvidas da v1)

| Dúvida | Proposta |
|---|---|
| O eval roda no CI do pacote com chave de engine? | Não. O CI roda `eval.sh lint`, `eval.sh check` e o `--seco` das skills; engine só local, no Build |
| Transcrições de caso sintético podem ir para o git? | Não por padrão. O recibo basta como evidência; quem quiser versionar um `runs/` sintético faz à mão |
| O aluno tem mínimo menor? | Sim: `eval.perfil: aluno` (5/3/5) por padrão no projeto do aluno; `pacote` no repositório do Open |
| Promptfoo entra como avaliador? | Não nas s1–s4. Reavaliar depois como adaptador opcional, nunca como dependência |

---

## 10. Riscos

| Risco | Mitigação |
|---|---|
| Custo de engine | Engine só no Build e uma vez por versão dos insumos; teto de chamadas; CI sem engine |
| Burocracia para o aluno | Um script com cinco subcomandos; perfil `aluno`; o lint diz exatamente o que falta; dispensa com recibo humano |
| Avaliador que aprova tudo | Saídas `ruins/` obrigatórias por avaliador (AT-005) |
| Regressão escondida como "infra" | 0% por decisão dos avaliadores é vermelho (AT-006) |
| Recibo velho aprovando código novo | Digest dos insumos (AT-007) |
| Injeção pelo caso | `argv` + `stdin`, sem shell (AT-011) |
| Dado de cliente no git | Recibo sem dado de caso (AT-012); `runs/` fora do git; higiene antes de caso real |
| Juiz LLM vira carimbo | Calibração com as duas classes, vencimento por rubrica, modelo e prompt do juiz |
| Sobreajuste aos casos | Conjunto de validação fora do brief do builder; promoção só com OK humano |
| Promoção automática que trava frentes futuras | Promoção é proposta no lote de curadoria, nunca automática |

---

## 11. Fontes

- Anthropic — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Anthropic — [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- Claude Docs — [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- Claude Docs — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- OpenAI — [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- OpenAI — [Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)
- OpenAI — [Trace grading](https://developers.openai.com/api/docs/guides/trace-grading)
- OpenAI — [Graders (referência arquivada; aviso de desligamento dos Evals hospedados em 30/11/2026)](https://developers.openai.com/api/docs/guides/graders)
- OpenAI — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

---

## 12. O que mudou da v1 para a v3

Achados que mais de um revisor apontou, todos conferidos no código em `origin/main` (365b4e9c):

| Mudança | Apontado por | Conferido em |
|---|---|---|
| D1 reescrita: o gate composto já existe; a lacuna é o eval não ter lugar declarado | Astra, Grok, Qwen, Kimi | `sdd-define/SKILL.md:243-247` |
| D6 reescrita: o baseline prova dentes, não compara medida; não é restrito a `test`/`cmd` | Astra, Grok, Qwen, Kimi | `gate-baseline.sh:17-22` |
| AT-002 com exit 1 | Astra, Grok, Qwen, Kimi | `design-lint.py:5` |
| `kind: eval` antigo sem `METRIC` mantém o exit de hoje | Grok, Qwen, Kimi | `verify-gate.sh:11,343-348` |
| 0% de acerto é vermelho, não inconclusivo | Astra, Grok, Qwen, Kimi | contrato do 3 em `verify-gate.sh:30-31` |
| Ponto de inserção corrigido para 343-345; `manual-ux` tratado | Astra, Grok, Qwen, Kimi | `verify-gate.sh:283-288,343-345` |
| Recibo amarrado ao digest dos insumos, não ao SHA | Astra, Grok, Qwen, Kimi | — (lógica do commit) |
| Engine só no Build; gate e release conferem recibo | Astra, Grok | `sdd-release/SKILL.md:113-130` |
| JSON no lugar de YAML aninhado; sem JSON Schema completo | Astra, Grok, Qwen, Kimi | `verify-gate.sh:240-245` (`field`) |
| `argv` + `stdin`, sem interpolação em shell | Astra, Grok, Kimi | `verify-gate.sh:296` (`bash -c`) |
| Recibo sem dado de caso; `runs_no_git` sem contradição | Astra, Grok, Qwen | `report-lint.py:65` (`PATH_RE`) |
| s1 vira fatia vertical com executor; `eval-run` não reaparece na s2 | Astra, Grok, Qwen, Kimi | — (plano) |
| Matriz de não regressão (AT-013 a AT-018) passando na base | Astra, Grok, Qwen, Kimi | `verify-gate.sh:13-45` |
| Limiar em contagem; sem tolerância decimal | Astra, Grok, Qwen, Kimi | — (aritmética) |
| Calibração com as duas classes; vencimento por modelo e prompt do juiz | Astra, Grok, Qwen, Kimi | — |
| `negative_control` de skill é comportamento, não "não disparar"; `version` sobe | Astra, Grok, Qwen, Kimi | `sdd-higiene-dado/evals/cases.json`, `tests/test_check_versions.py:97` |
| Coluna `Arquivo de destino`; uso da coluna `Provedor/Modelo` no gatilho | Astra, Grok, Qwen, Kimi | `LLM_PROMPTS_DESIGN.md:34` |
| Frase do D4 na linha 26 | Grok, Qwen | `LLM_PROMPTS_BUILD_REPORT.md:26` |
| Trace do eval em arquivo próprio | Qwen | `verify-gate.sh:22-25` |
| Eval dos avaliadores (`ruins/`) | Qwen | — (princípio do `gate-baseline.sh`) |
| Promoção vira proposta com OK humano, por referência | Astra, Grok, Qwen | — |
| Hotfix H1/H2/H3 entra como fatia s0 (v3), com `release-gate.sh` e ATs próprios | Astra, Grok (H1/H2); Grok (H3) | `sdd-release/SKILL.md:120-130`; `verify-gate.sh:106-108`; `report-lint.py:163-172,656,815` |
| Um script com subcomandos, menos peças para o público | Qwen | — |

Achados **não verificados** pelos revisores, que viram levantamento antes da fatia correspondente: conteúdo dos
adaptadores, manifests das skills, `gabarito` da `sdd-nbc-review`, `gate-shell-evidencia.sh` completo, `lib/python.sh` e
a data de desligamento dos Evals hospedados da OpenAI.

Custo da revisão: gpt-6.3-astra ≈ US$ 1,60 (API OpenAI); grok-4.7 US$ 0,44, qwen4-max US$ 0,19 e kimi-k3.1-pro US$ 0,28
(OpenRouter). A resposta do kimi parou no limite de tokens durante a reescrita do plano; os achados e o veredito dele
vieram completos.
