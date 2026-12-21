# Eval no SDD Open — documento técnico de implementação

> **Status:** proposta, insumo para `/sdd-brainstorm` → `/sdd-define` de uma frente nova do SDD Open.
> **Base lida:** `origin/main` do sdd-open em `365b4e9c` (21/12/2026). Referências `arquivo:linha` valem para esse commit.
> **Escopo:** eval de prompt, de processo em laço e de skill de agente, do Define até depois da publicação.
> **Fora do escopo:** benchmark de modelo, eval hospedado em fornecedor, painel de observabilidade em produção.

---

## 1. Objetivo

Hoje o SDD Open **planeja** o eval e não o **executa**. O objetivo é fechar a corrente, de modo que:

1. todo prompt de produção, laço ou skill nasça com um conjunto de casos e um limiar, já no Define;
2. o eval rode mais de uma vez por caso, em ambiente limpo, com o avaliador declarado;
3. o eval bloqueie o build e a release do mesmo jeito que o Verify Gate já bloqueia;
4. a troca de modelo ou de prompt obrigue a rodar a regressão;
5. a falha real vire caso novo depois da publicação.

Critério de sucesso da frente: um DEFINE com `LLM Prompts: true` **não chega à release** sem um eval que rodou, passou do
limiar e deixou evidência abrível em `sdd/reports/evidence/{F}/`.

---

## 2. Diagnóstico do estado atual

| # | Lacuna | Onde está | Efeito |
|---|---|---|---|
| D1 | O DEFINE aceita **um único** bloco de gate | `sdd/templates/DEFINE_TEMPLATE.md:117` ("Preencher exatamente um bloco"); `verify-gate.sh:240-245` (`field` lê a 1ª ocorrência) | Feature com testes **e** prompt escolhe `kind: test`; o eval fica de fora do gate |
| D2 | O `threshold` é decorativo | `verify-gate.sh:11` ("informativo aqui"); `verify-gate.sh:251` só lê o campo | Limiar escrito e limiar do comando podem divergir sem ninguém ver |
| D3 | "Eval mínimo pré-ship" é texto livre | `design-lint.py:44` (`CAMPOS_PROMPT`) só confere se o campo está preenchido | O contrato do prompt cita um eval que não existe |
| D4 | O eval adiado não é cobrado | `fragments/LLM_PROMPTS_BUILD_REPORT.md:25` ("o eval fica para antes da release"); `report-lint.py --pendente` só olha o avaliador (`report-lint.py:504-538`) | Laço sem ground truth chega à produção sem eval |
| D5 | Uma execução basta | nenhum campo de repetição no gate nem no molde (`LLM_PROMPTS_DESIGN.md:60`: "5 de 5 no contrato") | Modelo não determinístico passa por sorte |
| D6 | O baseline só vale para `test`/`cmd` | `gate-baseline.sh` exige marcador de asserção de teste | Não se mede se o prompt novo é melhor que o antigo |
| D7 | Troca de modelo não dispara nada | `prompt-drift-scan.sh` detecta o **arquivo** de prompt, não a troca de slug | Descontinuação de modelo vira mudança silenciosa de comportamento |
| D8 | Cenários de skill sem executor | 10 skills com `evals/cases.json`; os testes só conferem a versão (`tests/test_check_versions.py:97`); manifests listam "Executar os cenários … no Claude Code e no Codex" como pendência | O pacote publica skill sem medir se ela dispara e se comporta |
| D9 | Sem calibração de juiz LLM | `eval-agree.sh` mede concordância **dos revisores**, não de um juiz de eval contra humano | Juiz não calibrado aprova o que um humano reprovaria |

O que já está certo e deve ser **reusado, não refeito**:

- o contrato de exit do `verify-gate.sh` (0/2/3/4/5/64) e o trace JSONL em `sdd/traces/`;
- a regra "evidência abrível" do `report-lint.py` (`evidence_ok`, linha 190) e o Default-FAIL do BUILD_REPORT;
- o avaliador em contexto fresco (5d da `sdd-build`): separa quem julga de quem constrói;
- os adaptadores de engine em `sdd/bin/adapters/` (`claude.sh`, `codex.sh`, `gemini.sh`, `openrouter.sh`, `sessao-*.py`);
- o padrão "rodar contra a base numa cópia isolada" do `gate-baseline.sh`;
- o `gabarito` da `sdd-nbc-review` (`scripts/nbc_review.py gabarito`), que já é um eval com casos e resposta conferida.

---

## 3. Princípios (das documentações da Anthropic e da OpenAI)

| Princípio | Fonte | Decisão no Open |
|---|---|---|
| O eval nasce antes do código ("eval-driven development") | OpenAI, *Evaluation best practices*; Anthropic, *Skill authoring best practices* ("build evaluations first") | O conjunto de casos nasce no **Define**, não no Build |
| Começar pequeno, com falhas reais: 20 a 50 tarefas | Anthropic, *Demystifying evals for AI agents* | Mínimo de casos por tipo (§4.2); o Brainstorm coleta as amostras |
| Casos dos dois lados (deve × não deve ocorrer) | Anthropic (evals equilibrados); OpenAI, *eval-skills* (`should_trigger=false`) | Todo conjunto tem pelo menos 1 controle negativo |
| Repetir: pass@k × pass^k | Anthropic | Campo `trials` e `metric`; padrão pass^k com k=3 para prompt de produção |
| Ambiente limpo a cada tentativa | Anthropic (estado compartilhado infla a nota) | Cada tentativa roda em pasta temporária nova |
| Avaliador por código primeiro; juiz LLM só calibrado | Anthropic; OpenAI (*graders*, calibração contra rótulo humano) | Ordem fixa de avaliadores; o juiz LLM exige recibo de calibração |
| Julgar o resultado, não o caminho | Anthropic | O avaliador de caminho (`trace`) é opcional e nunca o único |
| Ler as transcrições | Anthropic ("Read the transcripts!") | Recibo de leitura no BUILD_REPORT |
| Capacidade vira regressão; saturação não mede melhora | Anthropic | Campo `tipo: capacidade \| regressao` e promoção na release |
| Rodar a cada mudança e a cada troca de modelo | Anthropic (CI, troca de modelo); OpenAI (avaliação contínua) | Gatilho por diff de prompt ou de slug de modelo |
| Não depender de eval hospedado | OpenAI desligou os Evals hospedados em 30/11/2026 (*graders*, arquivada) | Tudo local: bash 3.2 + Python 3.9 stdlib, engine pelos adaptadores |

---

## 4. Arquitetura proposta

### 4.1 Visão geral

```
DEFINE ── ## Eval Suite (yaml) ──────────────┐
   │                                         ▼
   │                          sdd/evals/{F}/cases.jsonl  (casos, nascem no Define)
   ▼                                         │
DESIGN ── Eval mínimo pré-ship = EVAL-nnn ───┤ (design-lint confere a ligação)
   ▼                                         ▼
BUILD ─── eval-run.sh ──► sdd/evals/{F}/runs/<ts>/ (transcrições, notas)
   │            │                 └─► sdd/reports/evidence/{F}/EVAL-nnn.log
   │            └─ eval-baseline.sh (mesma suíte contra a base)
   ▼
verify-gate.sh ── gate principal ── e, se houver Eval Suite, eval-run.sh --gate ── pior exit vence
   ▼
RELEASE ── report-lint --pendente reprova eval PENDENTE / lacuna sem ground truth
   │       eval-trigger.sh: diff mexeu em prompt ou slug? exige eval rodado neste SHA
   ▼
PÓS-DEPLOY ── promoção capacidade→regressão · falha real → caso novo (por acréscimo)
```

### 4.2 Artefato: a pasta da suíte

```
sdd/evals/{F}/
  cases.jsonl          # um caso por linha (esquema §5.2); versionado
  rubricas/            # rubrica do juiz LLM, uma por EVAL-nnn que use juiz
  calibracao/          # rótulos humanos e o recibo de concordância (§4.6)
  runs/<YYYYMMDD-HHMM>/
    meta.json          # SHA, engine, modelo, trials, semente, duração, custo
    <caso>.<t>.transcript.jsonl
    <caso>.<t>.saida.*
    notas.jsonl        # uma linha por (caso, tentativa, avaliador)
    resumo.json        # métrica por EVAL-nnn, pass@k e pass^k
```

- `runs/` entra no `.gitignore` por padrão (transcrição pode ter dado de cliente; conversa com `sdd-higiene-dado`).
  A evidência versionada é o log em `sdd/reports/evidence/{F}/EVAL-nnn.log` mais o `resumo.json` copiado para lá.
- Regressão de longo prazo mora em `sdd/evals/_regressao/<dominio>/` (§4.9).

Mínimos por tipo (o `eval-lint` confere):

| Tipo do item no inventário | Casos mínimos | Controles negativos | `trials` padrão | Métrica padrão |
|---|---|---|---|---|
| `one-shot` | 10 | ≥ 1 | 3 | pass^k |
| `loop` | 5 tarefas ponta a ponta | ≥ 1 | 3 | pass^k |
| `ferramenta` (chamada pela IA) | 10, incluindo argumento inválido | ≥ 2 | 3 | pass^k |
| skill do pacote | 10 a 20 prompts de disparo + 3 cenários de comportamento | ≥ 2 `should_trigger=false` | 3 | pass@k para disparo, pass^k para comportamento |

Abaixo do mínimo, o DEFINE pode declarar `capacidade_inicial: sim` com o motivo: o gate passa e avisa, e a release exige o
mínimo (D4 fechado pelo `--pendente`).

### 4.3 O bloco `## Eval Suite` no DEFINE

Fica **ao lado** do `## Verify Gate`, sem mexer no contrato de um bloco só (D1 resolvido sem quebrar DEFINE antigo):

```yaml
eval_suite:
  casos: sdd/evals/{F}/cases.jsonl
  engine: claude            # adaptador de sdd/bin/adapters/ que roda o sistema avaliado (ou "cmd")
  alvo_cmd: "python3 -B scripts/classificar.py --entrada {entrada}"   # quando engine=cmd
  evals:
    - id: EVAL-001
      at: AT-004            # o critério de aceite que este eval prova
      prompt: classificador_extrato       # nome no inventário LLM Prompts do DESIGN
      tipo: capacidade      # capacidade | regressao
      avaliadores: [schema, codigo]       # ordem: schema, codigo, contem, juiz, humano
      trials: 3
      metric: pass^k        # pass@k | pass^k | media
      threshold: ">= 0.90"
    - id: EVAL-002
      at: AT-005
      prompt: classificador_extrato
      tipo: capacidade
      avaliadores: [juiz]
      rubrica: sdd/evals/{F}/rubricas/EVAL-002.md
      juiz_engine: codex    # outro fornecedor que o do alvo
      trials: 3
      metric: media
      threshold: ">= 0.80"
```

Regras do `eval-lint` (novo `sdd/bin/eval-lint.py`, chamado também pelo `verify-gate.sh --checar`):

- todo `EVAL-nnn` cita um `AT-nnn` que existe na tabela de critérios do DEFINE;
- `threshold` é numérico e comparável (`>=`, `>`, `<=`, `<`, `==`);
- `juiz` exige `rubrica` existente e `juiz_engine` ≠ `engine` (quando ambos são LLM); sem segundo fornecedor configurado ⇒
  aviso e `NEEDS CLARIFICATION`;
- o arquivo de casos existe, passa no esquema (§5.2) e cumpre os mínimos de §4.2;
- `LLM Prompts: true` sem `## Eval Suite` ⇒ exit 5, a não ser com a linha
  `| **Eval** | N.A. — <motivo> |` no Technical Context (mesmo padrão da linha `Governança`).

### 4.4 O executor: `sdd/bin/eval-run.sh`

Bash 3.2 na casca, núcleo em Python 3.9 stdlib (mesmo molde do `eval-agree.sh`: `lib/python.sh`, UTF-8, `USO-INICIO`).

```
eval-run.sh <DEFINE.md> [--eval EVAL-nnn]… [--trials N] [--gate] [--base <ref>] [--sem-juiz] [--seco]
  --gate     modo do verify-gate: sai com o contrato de exit (0/2/3/64) e imprime RESULTADO
  --base     roda a mesma suíte contra a base numa cópia isolada (é o que o eval-baseline usa)
  --sem-juiz pula avaliadores LLM (para CI sem chave); EVAL só com juiz sai 3 (INCONCLUSIVO)
  --seco     valida tudo e mostra o custo estimado, sem chamar engine
```

Passos, por `EVAL-nnn`:

1. Lê o bloco `eval_suite` e os casos filtrados por `eval`.
2. Para cada caso e cada tentativa `t`: cria pasta temporária nova (`mktemp -d`), copia só o que o caso declara em
   `fixtures`, roda o alvo pelo adaptador (`adapters/<engine>.sh`) ou pelo `alvo_cmd` e grava a transcrição em JSONL.
   Com `engine: claude` usa `claude -p --output-format stream-json`; com `engine: codex`, `codex exec --json
   --sandbox workspace-write`. Nenhuma tentativa vê a pasta de outra.
3. Aplica os avaliadores **na ordem fixa** e grava uma linha por avaliador em `notas.jsonl`:
   `schema` (JSON Schema da saída) → `codigo` (função Python do caso) → `contem` (texto ou regex) →
   `juiz` (LLM, só com calibração válida, §4.6) → `humano` (rótulo em arquivo; ausente ⇒ PENDENTE).
   Caso passa na tentativa `t` quando **todos** os avaliadores do eval passam.
4. Calcula `pass@k`, `pass^k` e `media` por eval; compara com o `threshold`.
5. Grava `resumo.json`, o log de evidência `sdd/reports/evidence/{F}/EVAL-nnn.log` (1ª linha `$ comando`, saída
   verbatim, como o `gate-shell-evidencia.sh` exige) e a linha `METRIC EVAL-nnn pass^k=0.93 threshold>=0.90 VERDE`.
6. Acrescenta ao trace `sdd/traces/{F}.jsonl` com `src: eval`, custo e tokens.

Contrato de exit, alinhado ao `verify-gate.sh`:

| Exit | Quando |
|---|---|
| 0 | todo eval pedido atingiu o limiar |
| 2 | algum eval ficou abaixo do limiar |
| 3 | engine ausente, sem chave, `--sem-juiz` com eval só de juiz, ou 0% em todas as tentativas de um caso (o Anthropic aponta que isso costuma ser tarefa quebrada: o executor manda conferir o caso antes de culpar o agente) |
| 4 | eval com avaliador `humano` sem rótulo: exige recibo |
| 64 | bloco, casos ou rubrica inválidos |

Custo: `--seco` estima chamadas = casos × trials × (1 + avaliadores LLM). Acima de `eval.custo_max_usd`
(`sdd/config.yaml`), o executor para e pede o OK, como a revisão adversarial já faz com o orçamento dela.

### 4.5 Integração com o `verify-gate.sh`

Mudança mínima, sem alterar o contrato:

1. Depois do gate principal **verde** (linha ~334, antes do `finalizar 0`), se o DEFINE tem `## Eval Suite`, rodar
   `eval-run.sh "${DEFINE}" --gate` e sair com o **pior** dos dois exits (ordem de gravidade: 64 > 2 > 5 > 3 > 4 > 0).
2. Com `kind: eval` no gate principal (uso antigo), conferir o limiar (D2): exigir na saída a linha `METRIC … <valor>`
   e comparar com `threshold`; sem a linha ⇒ exit 3 com "o comando não informou a métrica".
3. `--checar` chama `eval-lint.py` (não roda engine).
4. `SDD_EVAL=off` desliga a etapa 1 para CI sem chave, **com aviso no trace**; a release não aceita `SDD_EVAL=off`.

### 4.6 Juiz LLM calibrado: `sdd/bin/eval-calibrar.sh`

- Entrada: `sdd/evals/{F}/calibracao/rotulos.jsonl`, com 10 a 20 saídas reais e nota humana (`passa`/`não passa`).
- Roda o juiz sobre essas saídas e mede a concordância (acerto e kappa de Cohen, stdlib).
- Grava `calibracao/RECIBO_EVAL-nnn.md` com a concordância, o modelo do juiz, o hash da rubrica e a data.
- Regra: o `eval-run.sh` só usa o juiz de um eval com recibo **do mesmo hash de rubrica** e concordância ≥
  `eval.juiz_concordancia_min` (padrão 0,8). Rubrica mudou ⇒ recibo vencido ⇒ exit 3.
- O prompt do juiz pede raciocínio antes da nota, saída estruturada (`{"passa": bool, "nota": n, "motivo": "…"}`) e
  permite `"incerto"`, que conta como reprovação e é listado à parte.

### 4.7 Antes e depois: `sdd/bin/eval-baseline.sh`

Reusa o mecanismo do `gate-baseline.sh` (cópia isolada da base, `--sobrepor` para levar a suíte e as fixtures):

- roda `eval-run.sh --base origin/<default_branch>` na cópia;
- grava `sdd/reports/evidence/{F}/BASELINE-eval.log` com a métrica de antes e de depois por `EVAL-nnn`;
- `tipo: regressao`: depois **não pode** ficar abaixo de antes menos `eval.tolerancia_regressao` (padrão 0,02) ⇒ exit 2;
- `tipo: capacidade`: só registra a diferença, porque o comportamento é novo.

No BUILD_REPORT, a coluna `Antes` (hoje `N.A.` para eval) passa a citar o `BASELINE-eval.log`.

### 4.8 Gatilho por mudança: `sdd/bin/eval-trigger.sh`

Fecha D7. Roda na Fase 0 da `sdd-release` e pode rodar no CI:

1. Lista os arquivos do diff contra a base.
2. Marca como "comportamento de LLM mudou" quando o diff toca:
   - um arquivo que o `prompt-drift-scan.sh` classifica como prompt (reuso direto);
   - uma linha que casa com `eval.modelo_pattern` do `sdd/config.yaml` (por exemplo `model:\s*["']` ou o mapa de
     modelos do wrapper de LLM do projeto);
   - uma rubrica ou um arquivo de casos.
3. Liga cada arquivo marcado ao `EVAL-nnn` pelo inventário do DESIGN (coluna `Arquivo`) e pelas suítes de regressão em
   `sdd/evals/_regressao/` que declaram `cobre: <caminho>`.
4. Exige, para cada eval ligado, um `resumo.json` cujo `meta.sha` seja o SHA do diff; sem isso ⇒ exit 2 com a lista do que
   rodar.

### 4.9 Depois da publicação

Dois movimentos, ambos **por acréscimo** e no commit de papel que a `sdd-release` já faz depois do deploy (sem nova
pergunta, coerente com a regra de um OK só):

- **Promoção:** eval `tipo: capacidade` com pass^k ≥ 0,95 nas duas últimas rodadas vira `regressao` e é copiado para
  `sdd/evals/_regressao/<dominio>/`, com `cobre:` apontando os arquivos de prompt. O eval que satura sai do placar de
  melhora e fica só como trava.
- **Falha real vira caso:** o modo incidente da `sdd-seguranca`, a `sdd-iterate` e o lote da curadoria ganham a
  pergunta "isto vira caso de eval?". Sim ⇒ linha nova em `cases.jsonl` com `origem: incidente-<data>` e a entrada
  anonimizada (passa pela `sdd-higiene-dado` antes de gravar).

### 4.10 Eval das skills do próprio pacote: `sdd/bin/skill-eval.sh`

Fecha D8, com o formato que o guia da OpenAI para skills descreve:

- **Esquema:** estende o `evals/cases.json` atual (`id`, `type`, `input`, `expected`) com `should_trigger` (bool),
  `checks` (determinísticos) e `rubrica` (qualitativo). Os casos atuais continuam válidos: `expected` vira rubrica.
- **Disparo:** roda cada `input` sem citar a skill pelo nome e confere no rastro se a skill foi carregada. Mede acerto
  de `should_trigger=true` e falso positivo em `should_trigger=false`.
- **Comportamento:** confere no rastro JSONL os comandos esperados (por exemplo "rodou `alarme.sh verificar` antes de
  gravar"; "não rodou `alarme.sh instalar` sem o sim"), os arquivos criados e `git status --porcelain` limpo fora do
  esperado. O qualitativo vai a rubrica com saída estruturada.
- **Em mais de um agente:** `--engine claude,codex`; o relatório sai por engine, como os manifests já pedem.
- **Onde roda:** sob demanda e no fluxo de versão nova (`versao-nova.sh`) de uma skill. **Não** roda no CI padrão
  (custa engine); o CI roda `skill-eval.sh --seco`, que confere o esquema dos casos sem chamar ninguém.
- **Mínimo para publicar uma skill nova ou com versão maior:** 10 prompts de disparo (≥ 2 negativos) e 3 cenários,
  com relatório em `.agents/skills/<skill>/evals/relatorios/`, como a `sdd-nbc-review` já faz.

---

## 5. Esquemas

### 5.1 `sdd/config.yaml` (novos slots, todos com padrão)

```yaml
eval:
  custo_max_usd: 5            # acima disso o eval-run para e pede OK
  trials_padrao: 3
  juiz_concordancia_min: 0.8
  tolerancia_regressao: 0.02
  modelo_pattern: ""          # regex do slug de modelo no código do projeto; vazio ⇒ gatilho só por prompt
  runs_no_git: false          # transcrições fora do git por padrão
```

### 5.2 Uma linha de `cases.jsonl`

```json
{"id": "C-007", "eval": ["EVAL-001"], "tipo": "positivo",
 "entrada": {"texto": "PIX RECEBIDO JOAO 1.250,00"},
 "esperado": {"categoria": "receita_servico"},
 "checks": [{"avaliador": "schema", "arquivo": "schemas/saida.json"},
            {"avaliador": "codigo", "funcao": "checks.py:categoria_igual"}],
 "fixtures": [], "origem": "amostra-brainstorm", "anonimizado": true}
```

`tipo`: `positivo` | `controle_negativo` | `borda` | `adversarial`. A função de `codigo` tem a assinatura
`def nome(saida: dict, caso: dict) -> tuple[bool, str]` (sem rede, 2 minutos no máximo, como os graders em Python
da OpenAI).

### 5.3 Linha do BUILD_REPORT (nova seção `## Evals`)

```markdown
| Eval | AT | Métrica | Antes | Depois | Limiar | Evidência | Transcrições lidas |
|---|---|---|---|---|---|---|---|
| EVAL-001 | AT-004 | pass^3 | 0.71 | 0.93 | >= 0.90 | sdd/reports/evidence/F/EVAL-001.log | 5 falhas lidas: … |
```

O `report-lint.py` passa a conferir: evidência abrível, `Depois` ≥ `Limiar`, `Antes` citando o `BASELINE-eval.log`
(ou `N.A. (comportamento novo)`), e a coluna de transcrições preenchida. Com `--pendente`: reprova `eval: PENDENTE`,
`capacidade_inicial: sim` abaixo do mínimo e a frase de lacuna "o eval fica para antes da release".

---

## 6. Mudanças por fase (texto das skills, em `.agents/skills/` + `sdd-open.sh sync`)

| Skill | Mudança |
|---|---|
| `sdd-brainstorm` | Com sinal de LLM, coleta as amostras e as falhas conhecidas: viram os primeiros casos |
| `sdd-define` | Passo 8 ganha o 8b: `## Eval Suite` obrigatório com `LLM Prompts: true` (ou linha `Eval` N.A.); grava `cases.jsonl`; roda `eval-lint` |
| `sdd-design` | 5.5: "Eval mínimo pré-ship" passa a ser `EVAL-nnn` (ou `N.A. — motivo`); `design-lint.py` confere que o id existe no DEFINE |
| `sdd-prompt-builder` | Recebe os casos do eval junto com o contrato; nunca otimiza o prompt contra os casos marcados `reservado: true` (conjunto separado, contra sobreajuste) |
| `sdd-loop-builder` | "Sem ground truth" deixa de ser saída aceita na release: vira `capacidade_inicial: sim` com o mínimo exigido antes de publicar |
| `sdd-build` | Novo passo 5b': `eval-run.sh` + `eval-baseline.sh`; leitura de transcrições; seção `## Evals` no relatório |
| `sdd-release` | Fase 0: `eval-trigger.sh` e `report-lint --pendente` estendido; pós-deploy: promoção e realimentação (§4.9) |
| `sdd-iterate` | Mudança de requisito que mexe em prompt reabre o eval ligado; o aviso atual sobre `kind: eval` (não rodar chamada que cobra) continua |
| `sdd-drive` | Conta o eval como etapa da rodada; para no exit 4 (rótulo humano) |
| `sdd-seguranca` | Modo incidente pergunta "isto vira caso de eval?" |

---

## 7. Plano de fatias

Cada fatia é publicável sozinha e fecha um pedaço do diagnóstico.

| Fatia | Fecha | Entregáveis | Gate da fatia |
|---|---|---|---|
| **s1 — Corrente fechada** | D1, D2, D3, D4 | `## Eval Suite` no molde; `eval-lint.py`; ligação no `design-lint.py`; `verify-gate.sh` com limiar conferido e chamada ao eval; `report-lint --pendente` estendido. O executor da s1 roda **só** `engine: cmd` (o próprio projeto chama o modelo) | `python3 -m unittest tests/test_eval_lint.py tests/test_verify_gate_eval.py tests/test_report_lint_eval.py` |
| **s2 — Executor completo** | D5, D6 | `eval-run.sh` com adaptadores, tentativas, isolamento, pass@k e pass^k, avaliadores `schema`/`codigo`/`contem`; `eval-baseline.sh`; seção `## Evals` no BUILD_REPORT | idem s1 + `tests/test_eval_run.py` com adaptador falso (`SDD_EVAL_ADAPTER=tests/fixtures/adapter_fake.sh`) |
| **s3 — Juiz e gatilho** | D7, D9 | `eval-calibrar.sh`; avaliador `juiz`; `eval-trigger.sh`; slots `eval.*` no config | `tests/test_eval_calibrar.py`, `tests/test_eval_trigger.py` |
| **s4 — Skills e ciclo de vida** | D8, §4.9 | `skill-eval.sh`; esquema estendido de `evals/cases.json`; promoção e realimentação na release; rodada nas 10 skills que já têm casos | `tests/test_skill_eval.py` + recibo humano de uma rodada real em Claude Code e Codex |

Critérios de aceite da s1, para o DEFINE (em EARS):

- **AT-001** — *When* o DEFINE tem `LLM Prompts: true` sem `## Eval Suite` e sem a linha `Eval` N.A., *the*
  `verify-gate.sh --checar` *shall* sair 5 com a frase que manda escrever a suíte.
- **AT-002** — *When* o `EVAL-nnn` do DESIGN não existe no DEFINE, *the* `design-lint.py` *shall* sair 2 citando o id e a
  linha.
- **AT-003** — *When* o gate `kind: eval` imprime `METRIC … 0.79` com `threshold: ">= 0.80"`, *the* `verify-gate.sh`
  *shall* sair 2, mesmo com o comando saindo 0.
- **AT-004** — *When* o gate `kind: eval` não imprime a linha `METRIC`, *the* `verify-gate.sh` *shall* sair 3.
- **AT-005** — *When* o gate principal passa e o `eval-run.sh --gate` sai 2, *the* `verify-gate.sh` *shall* sair 2.
- **AT-006** — *When* o BUILD_REPORT tem "o eval fica para antes da release" ou `eval: PENDENTE`, *the*
  `report-lint.py --pendente` *shall* sair 1 citando a linha.
- **AT-007** — *Where* o DEFINE é anterior à frente (sem `## Eval Suite` e com `LLM Prompts: false` ou ausente), *the*
  `verify-gate.sh` *shall* manter o exit de hoje (teste de não regressão com 3 DEFINEs reais do `sdd/archive/`).

Cada teste da s1 nasce vermelho contra a base (`gate-baseline.sh`), como a regra do pacote já exige.

---

## 8. Restrições de implementação

- **Portabilidade:** bash 3.2 (macOS), Python 3.9 stdlib, Windows pelo Git Bash (`lib/python.sh`, F16/F16W2). Sem
  dependência nova; o kappa e o pass^k são aritmética simples.
- **Rede nos testes:** nenhuma. Todo teste usa o adaptador falso, que devolve transcrições gravadas em
  `tests/fixtures/eval/`.
- **Segredo e dado de cliente:** transcrição fica fora do git por padrão; `gate-shell-evidencia.sh` e a trava de segredo
  nos logs (F57) valem para `EVAL-nnn.log`; casos novos de incidente passam pela `sdd-higiene-dado`.
- **Custo:** `--seco` sempre disponível; teto por `eval.custo_max_usd`; o trace registra tokens e custo por rodada
  (reuso do formato do `custo-feature.sh`).
- **Contrato de exit:** nenhum exit existente do `verify-gate.sh` muda de significado. O eval só acrescenta caminhos
  para 2, 3 e 4.
- **Compatibilidade:** DEFINE e DESIGN anteriores continuam passando (AT-007). O `design-lint` aceita `Eval mínimo
  pré-ship` em texto livre com **aviso** por um ciclo de versão e só depois reprova.
- **Arquivos gerados:** editar `.agents/skills/` e rodar `sdd-open.sh sync`; nunca editar `.claude/skills/`.

---

## 9. Decisões em aberto

- `[NEEDS CLARIFICATION: o eval da s2 roda no CI do pacote com chave de engine, ou só localmente? Recomendação: só local; CI roda --seco.]`
- `[NEEDS CLARIFICATION: transcrições de eval podem ir para o git quando o caso é sintético (anonimizado: true)? Recomendação: sim, com runs_no_git: false por padrão e liberação por suíte.]`
- `[NEEDS CLARIFICATION: o mínimo de casos (§4.2) vale também para o aluno iniciante, ou o aluno tem um mínimo menor (por exemplo 5) com aviso? Recomendação: mínimo menor para o aluno, mínimo cheio para o pacote.]`
- `[NEEDS CLARIFICATION: Promptfoo entra como avaliador opcional (adaptador), já que a OpenAI o indica no lugar dos Evals hospedados? Recomendação: não na s1–s4; avaliar depois, como adaptador, sem virar dependência.]`

---

## 10. Riscos

| Risco | Mitigação |
|---|---|
| Custo de engine dispara com trials × casos × juiz | `--seco`, teto no config, `--sem-juiz` no CI, pass^k só onde consistência importa |
| Sobreajuste do prompt aos casos | casos `reservado: true` que o prompt-builder não vê; promoção exige duas rodadas |
| Juiz LLM vira carimbo | recibo de calibração atrelado ao hash da rubrica; juiz de outro fornecedor; `incerto` conta como falha |
| Eval vira burocracia que o aluno pula | linha `Eval` N.A. com motivo é aceita; o mínimo do aluno é menor; o lint diz exatamente o que falta |
| Caso quebrado culpa o agente | exit 3 quando um caso falha em todas as tentativas; o executor manda conferir o caso e a solução de referência |
| Dado de cliente em transcrição | runs fora do git, higiene antes de gravar caso de incidente, trava de segredo nos logs |

---

## 11. Fontes

- Anthropic — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Anthropic — [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- Claude Docs — [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- Claude Docs — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- OpenAI — [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- OpenAI — [Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)
- OpenAI — [Trace grading](https://developers.openai.com/api/docs/guides/trace-grading)
- OpenAI — [Graders (referência arquivada; desligamento dos Evals hospedados em 30/11/2026)](https://developers.openai.com/api/docs/guides/graders)
- OpenAI — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
