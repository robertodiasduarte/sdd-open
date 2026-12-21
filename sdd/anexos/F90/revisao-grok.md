# Revisão externa do plano de eval (v1) — grok

> 21/12/2026. Revisor: grok-4.7 (xAI), via OpenRouter. Entrada: o plano v1 (anexo plano-eval-v1) e trechos do origin/main 365b4e9c com número de linha; sem acesso ao repositório. Os achados foram consolidados e conferidos no §12 do anexo plano-eval-v3. Texto do revisor, sem edição.

### Parte A — Achados

| # | Severidade (crítico/alto/médio/baixo) | Seção do plano | Achado | Evidência (arquivo:linha em origin/main ou fonte) | Correção proposta |
|---|---|---|---|---|---|
| 1 | crítico | §4.4, §4.5, §8 | Propagar o exit do eval pelo `verify-gate.sh` quebra o contrato. Exit 3 é dispensável na release; exit 4 imprime o checklist de `manual-ux`; exit 5 fala de marcador de ambiguidade; exit 64 fala do bloco Verify Gate; `--strict` remapeia 3/4/5 para 1, e a tabela da release não tem linha para 1. Tratar “0% em todas as tentativas” como exit 3 faz falha estável virar dispensa. | `verify-gate.sh:27-35`, `verify-gate.sh:91-109`, `verify-gate.sh:318-327`; `sdd-release/SKILL.md:120-130` | A engine não entra no `verify-gate.sh`. `eval-run` tem contrato próprio (0/2/3/64). Caso que falha em todas as tentativas sai 2, com aviso para conferir o caso. Release não dispensa exit 3 do eval. |
| 2 | crítico | §4.5 passo 2, §7 AT-004, §8 | Exigir `METRIC` e sair 3 quando a linha falta muda `kind: eval` antigo: hoje `threshold` é informativo e o limiar mora no `cmd`. Sem a linha, um comando que já passou vira inconclusivo; se a checagem rodar também quando `pass_when` falhou, vermelho vira dispensável. | `verify-gate.sh:11`, `verify-gate.sh:251`, `verify-gate.sh:343-348`; `DEFINE_TEMPLATE.md:122`; `sdd-release/SKILL.md:126` | Comparar só se a linha começa com `METRIC` e o `pass_when` já passou. Abaixo do limiar ⇒ exit 2. Sem a linha ⇒ aviso e o exit de hoje. Aceitar `>= 0.80` e `recall >= 0.80`; `—` não compara. |
| 3 | alto | §2 D6, §4.7 | D6 está errado. `gate-baseline.sh` não é exclusivo de `test`/`cmd` e não exige só marcador de teste: exit 0 se a base sai 2 e a saída tem o 🔴 do runner **ou** marcador de asserção. O que vale só para `test`/`cmd` é a coluna `Antes` do `report-lint.py`. O script prova que a asserção morde; não mede se o prompt melhorou. | `gate-baseline.sh:16-21`; `report-lint.py:30-33` | Corrigir o diagnóstico. Reusar só a cópia isolada e o `--sobrepor`. Comparação de métrica é script novo. |
| 4 | alto | §4.5, §7 AT-001 | O ponto de inserção “linha ~334, antes do `finalizar 0`” está no meio do `case` do `pass_when`. O `finalizar 0` é a linha 345. AT-001 trava em `--checar`, e esse modo não é o caminho que bloqueia: o Define usa `--print`, o Build chama sem flag, a release usa `--strict`. | `verify-gate.sh:329-345`; `sdd-define/SKILL.md:237`; `sdd-build/SKILL.md:248`; `sdd-release/SKILL.md:120` | Não inserir chamada no `verify-gate.sh`. `eval-lint` roda no Define; `eval-run` roda uma vez no Build; a release confere evidência e o gatilho. |
| 5 | alto | §7 AT-002, §8 | AT-002 manda o `design-lint.py` sair 2. O contrato dele é 0 válido, 1 violação, 64 uso. Isso quebra quem já testa exit 1, e briga com o aviso de um ciclo para texto livre. | `design-lint.py:5`; `design-lint.py:44`, `design-lint.py:267-273` | Exit 1, citando id e linha, só quando o campo é `EVAL-nnn` e o id não existe. Texto livre: aviso, exit não muda, por um ciclo. |
| 6 | alto | §4.3, §4.4, §4.9 | `alvo_cmd` com `{entrada}` interpolado no shell. Caso de incidente é texto de fora. `bash -c` hoje só recebe o `cmd` do DEFINE, escrito por quem especifica. | plano §4.3; `verify-gate.sh:297` | Gravar a entrada num arquivo e passar o caminho por variável. Não concatenar texto do caso no comando. |
| 7 | alto | §4.2, §4.4 | O log versionado pede “saída verbatim”, e a release varre todo `sdd/reports/evidence/` do diff. Transcrição com dado de cliente entraria no git — o contrário do motivo de ignorar `runs/`. O formato que a release já cobra termina em `[exit=N]`; o plano não cita isso. | plano §4.2 e §4.4 passo 5; `sdd-release/SKILL.md:137-140`; `sdd-build/SKILL.md:223`; `report-lint.py:6` | Log versionado = 1ª linha `$ comando`, linhas `METRIC`, `[exit=N]`. Sem corpo de transcrição. Transcrição fica em `runs/`. |
| 8 | alto | §4.4, §5.2, §8 | Avaliador `schema` como JSON Schema completo, com “sem dependência nova” e Python 3.9 stdlib, não fecha. Não há validador de JSON Schema na stdlib. | plano §8; `design-lint.py:1-5` (o padrão do pacote é stdlib) | Avaliador `formato`: chaves obrigatórias, tipos, enum, const. JSON Schema completo fica fora. |
| 9 | alto | §4.4 passo 2, §4.10 | O plano fixa `claude -p …` e `codex exec --sandbox workspace-write` e o eval de skill não isola o worktree. Skill pode gravar no repo de quem roda. O miolo dos adaptadores não está nos trechos. | plano §4.4 e §4.10; lista `sdd/bin/adapters/` (flags: não verificado) | Cópia temporária. Chamar o adaptador; não reimplementar a CLI. |
| 10 | alto | §4.8 | Exigir `meta.sha` igual ao SHA do diff falha no commit que grava a evidência: o SHA muda e o gatilho pede outra rodada. | plano §4.8 passo 4; `sdd-release/SKILL.md:113` | Guardar hash dos arquivos cobertos (prompt, rubrica, casos, linha de modelo). O gatilho compara esse hash. |
| 11 | alto | §4.2, §5.1, §9, §10 | `runs_no_git: false` contradiz o comentário, o §4.2 e o risco. Quem seguir o YAML versiona transcrição. | plano §4.2, §5.1, §9, §10 | Renomear para `versionar_runs: false`. Padrão fora do git. |
| 12 | alto | §7 | “Cada teste da s1 nasce vermelho no `gate-baseline.sh`” não vale para não-regressão: esse script exige a base vermelha. AT-007 ainda depende de 3 DEFINEs em `sdd/archive/`, pasta que não está nos trechos. | `gate-baseline.sh:16-21`; plano §7 | Vermelho na base só nas asserções novas. Compatibilidade usa `tests/fixtures/eval/`. Archive, se existir, é extra. |
| 13 | médio | §2 D4 | A frase “o eval fica para antes da release” está na linha 26, não na 25. O efeito (lacuna não cobrada) se sustenta: o handler de `--pendente` não está nos trechos; o que está só trata o avaliador. | `LLM_PROMPTS_BUILD_REPORT.md:25-26`; `report-lint.py:45`, `report-lint.py:504-538` (handler: não verificado) | Citar a linha 26. Não afirmar que `--pendente` “só olha o avaliador” até ler o `main`. |
| 14 | médio | §2 D1 | O limite de um bloco é real, mas o efeito está forte demais. O Define já junta vários ATs num script composto. O estrago real do kind único é a coluna `Antes`, que só exige log anterior em `test`/`cmd`. | `DEFINE_TEMPLATE.md:117`; `verify-gate.sh:240-245`; `sdd-define/SKILL.md:243-247`; `report-lint.py:30-33` | Manter a suíte ao lado do gate. Dizer que um kind só não carrega o limiar do prompt, não que o script composto não existe. |
| 15 | médio | §4.8 | A coluna do inventário é `Arquivo de destino`, não `Arquivo`. | `LLM_PROMPTS_DESIGN.md:34` | Ligar o gatilho por essa coluna e pelo nome. |
| 16 | médio | §4.3 | `define_gate_kind` lê o primeiro `kind:` do arquivo inteiro, sem limitar à seção do gate. Uma suíte com `kind:` pode trocar o tipo do gate no `report-lint`. | `report-lint.py:163-172` | `## Eval Suite` depois de `## Verify Gate`, sem a chave `kind`. |
| 17 | médio | §3, §4.2, §4.7 | `pass^k` com k=3 e limiar 0,90 como padrão de todo prompt, e regressão com tolerância 0,02, é mais fino que o ruído de 3 tentativas. Na fonte citada, `pass^k` mede consistência; `pass@k` mede capacidade. | plano §3 e §4.7; Anthropic, *Demystifying evals for AI agents* | `pass^k` padrão só em `regressao`. Capacidade usa `pass@k`. Tolerância padrão 0,15, ou só aviso, até haver mais tentativas. |
| 18 | médio | §4.6, §5.1 | “Concordância ≥ 0,8” não diz se é acerto ou kappa. Kappa com 10 rótulos é instável e não se paga para o público. | plano §4.6; Anthropic e OpenAI pedem calibração contra humano, não kappa como trava | Trava = acerto simples (por exemplo 16 de 20). Kappa só no recibo. |
| 19 | médio | §4.10 | O `cases.json` atual tem `type` (`positive` / `negative_control`) e `expected` como lista. “`expected` vira rubrica” perde checagem. `should_trigger` obrigatório quebra caso antigo. A versão do arquivo já é conferida. | `.agents/skills/sdd-higiene-dado/evals/cases.json:1-24`; `tests/test_check_versions.py:96-99` | Campos novos opcionais. `expected` continua lista. Versão da skill e do `cases.json` sobem juntas. |
| 20 | médio | §3, §4.10 | O eval de skill trava pelo rastro (“rodou `alarme.sh`”), e o próprio plano diz para julgar o resultado, não o caminho. O caso real mistura os dois. | plano §3; `cases.json:8-14`; Anthropic, *Demystifying evals* | O que trava é efeito (não instalou, `git status` limpo). Caminho é aviso e nunca o único avaliador. |
| 21 | médio | §6, §10 | `reservado: true` no mesmo `cases.jsonl` que o prompt-builder lê não evita sobreajuste: a skill lê o repositório. | plano §6 | Arquivo separado, fora do brief. O eval roda os dois. |
| 22 | médio | §4.9 | Promoção olha “duas últimas rodadas” em `runs/`, que fica fora do git. Clone novo não tem essas pastas. | plano §4.2 e §4.9 | Promover a partir dos resumos em `evidence/`. Registrar no relatório. Falha da cópia não bloqueia a release. |
| 23 | médio | §4.4 | “Copiar só fixtures” impede `engine: cmd` de importar o projeto. Ambiente limpo é estado fresco, não repo ausente. `mktemp` e `SIGALRM` são frágeis no Windows. | plano §4.4 e §8; `eval-agree.sh:17-20` (F16; F16W2 não verificado) | Saída nova por tentativa; código só leitura. Núcleo em `tempfile` e timeout por `subprocess`. |
| 24 | médio | §4.3, §7 | A s1 chama `eval-run` e a s2 lista o mesmo script como entregável novo. O exemplo da suíte usa `engine: claude`, que a s1 não implementa. | plano §4.3 e §7 | A s1 cria `eval-run` para `engine: cmd`. A s2 estende. Molde da s1 usa `cmd`. Outra engine na s1 sai 64 com frase clara. |
| 25 | médio | §4.5, §6 | Build, `verify-gate` e release rodariam a engine. `SDD_EVAL=off` “a release não aceita” não tem como morar no `verify-gate.sh`: `TRACE_SRC` só vira `release` em `--sem-define`. | plano §4.5 e §6; `verify-gate.sh:71`, `verify-gate.sh:121` | Uma execução no Build. Release confere evidência. A regra do `off` fica na skill de release. |
| 26 | baixo | §1, §4.3 | O critério de sucesso não admite a linha `Eval` N.A. que o §4.3 aceita. | plano §1 e §4.3 | Uma frase: eval que passou e deixou evidência, ou linha N.A. com motivo. |
| 27 | baixo | §8 | “O eval só acrescenta caminhos para 2, 3 e 4” contradiz exit 5 e 64 no resto do plano. | plano §4.3, §4.4, §8 | Apagar a frase. O contrato do `verify-gate.sh` não ganha caminho novo. |
| 28 | não verificado | §2 D8, §2 reuso, §4.4 | Não está nos trechos: pendência dos manifests (“Claude Code e no Codex”); se as 10 pastas usam o mesmo `cases.json` (a lista marca 32 em `sdd-nbc-review` e 1 nas outras); `scripts/nbc_review.py gabarito`; flags dentro de `adapters/`; handler de `--pendente`; pausa de orçamento do `adversarial-review.sh`; texto atual da `sdd-iterate` sobre `kind: eval`. | lista “Skills com evals/”; `sdd/bin/` sem o miolo desses scripts | Não depender disso no DEFINE. Confirmar antes da fatia que for usar. |

### Parte B — Veredito

O plano não está pronto para virar DEFINE. O diagnóstico acerta D1–D5, D7 e D9 no essencial, mas D6 descreve mal o `gate-baseline.sh`, a frase do D4 está na linha 26, e a integração fere o contrato do `verify-gate.sh`: exit 3 dispensável, exit 4 com a mensagem errada, `--strict` virando 1, e `kind: eval` antigo sem `METRIC`.

Também não dá para implementar como está o log verbatim no git, a interpolação de `{entrada}`, o SHA do commit como prova e o JSON Schema sem dependência. As quatro fatias servem, se a s1 não mudar exit antigo e a s2 não recriar o `eval-run`.

Antes do DEFINE: engine fora do `verify-gate.sh`, ATs de não-regressão que passam na base, e as quatro decisões do §9 fechadas como no plano abaixo.

### Parte C — Plano aprimorado

# Eval no SDD Open — documento técnico de implementação

> **Status:** proposta revisada, insumo para `/sdd-brainstorm` → `/sdd-define` de uma frente nova do SDD Open.
> **Base lida:** `origin/main` do sdd-open em `365b4e9c` (21/12/2026). Referências `arquivo:linha` valem para esse commit. O que não está nesses trechos fica marcado como não verificado.
> **Escopo:** eval de prompt, de processo em laço e de skill de agente, do Define até depois da publicação.
> **Fora do escopo:** benchmark de modelo, eval hospedado em fornecedor, painel de observabilidade em produção, Promptfoo, JSON Schema completo.

---

## 1. Objetivo

Hoje o SDD Open **planeja** o eval e não o **executa**. O objetivo é fechar a corrente, de modo que:

1. todo prompt de produção, laço ou skill nasça com um conjunto de casos e um limiar, já no Define;
2. o eval rode mais de uma vez por caso, em estado limpo, com o avaliador declarado;
3. o eval bloqueie o build e a release com a mesma gravidade do Verify Gate (vermelho aborta), sem reusar o processo nem as mensagens do `verify-gate.sh`;
4. a troca de modelo ou de prompt obrigue a rodar a regressão;
5. a falha real vire caso novo depois da publicação.

<!-- codex: o critério antigo excluía a linha N.A. que o próprio plano aceitava -->
Critério de sucesso da frente: um DEFINE **novo** com `LLM Prompts: true` **não chega à release** sem uma das duas saídas: um eval que rodou, passou do limiar e deixou evidência abrível em `sdd/reports/evidence/{F}/`, ou a linha `| **Eval** | N.A. — <motivo> |` no Technical Context. DEFINE antigo ganha aviso por um ciclo de versão, não um exit novo no `verify-gate.sh`.

---

## 2. Diagnóstico do estado atual

<!-- codex: D1 afrouxado pelo gate composto; D4 cita a linha 26; D6 não descreve o gate-baseline; D8 sem o que os trechos não mostram -->

| # | Lacuna | Onde está | Efeito |
|---|---|---|---|
| D1 | O DEFINE tem **um** bloco de gate e **um** `kind` | `sdd/templates/DEFINE_TEMPLATE.md:117`; `verify-gate.sh:240-245` (`field` lê a 1ª ocorrência) | O `kind` não carrega teste e limiar de prompt ao mesmo tempo. O script composto (`sdd-define`, passo 8) já junta vários ATs num `cmd`, mas o `report-lint.py:30-33` só exige log `Antes` em gate `test`/`cmd` |
| D2 | O `threshold` é decorativo | `verify-gate.sh:11` (“informativo aqui”); `verify-gate.sh:251` lê o campo e o resto do script não usa | Limiar escrito e limiar do comando podem divergir. O molde diz que o limiar vai embutido no `cmd` (`DEFINE_TEMPLATE.md:122`) |
| D3 | “Eval mínimo pré-ship” é texto livre | `design-lint.py:44` (`CAMPOS_PROMPT`); `design-lint.py:267-273` só vê campo vazio ou molde | O contrato cita um eval que não existe. Exit de violação desse script é **1**, não 2 (`design-lint.py:5`) |
| D4 | O eval adiado não é cobrado | `fragments/LLM_PROMPTS_BUILD_REPORT.md:26` (“o eval fica para antes da release”); `sdd-loop-builder` entrega a lacuna quando não há ground truth | Laço sem ground truth pode chegar à produção. O `--pendente` visível nos trechos trata o avaliador (`report-lint.py:504-538`); o handler da flag não está nos trechos (não verificado) |
| D5 | Uma execução basta | nenhum campo de repetição no gate nem no molde (`LLM_PROMPTS_DESIGN.md:60`: “5 de 5 no contrato”) | Modelo não determinístico passa por sorte |
| D6 | Ninguém compara a métrica do prompt com a da base | `gate-baseline.sh:16-18` prova que a asserção **morde** (base sai 2, com 🔴 do runner **ou** marcador de teste). Não é exclusivo de `test`/`cmd` e não mede melhora | Não se sabe se o prompt novo é melhor que o antigo. A coluna `Antes` é que só obriga log em `test`/`cmd` (`report-lint.py:30-33`) |
| D7 | Troca de modelo não dispara nada | `prompt-drift-scan.sh` classifica o **arquivo** de prompt (caminho, nome, SDK, system, wrapper). Não lê slug de modelo | Descontinuação de modelo vira mudança silenciosa de comportamento |
| D8 | Cenários de skill sem executor | 10 pastas em `.agents/skills/*/evals/`. Os testes só conferem a versão (`tests/test_check_versions.py:96-99`). O `cases.json` da `sdd-higiene-dado` tem `id`, `type`, `input`, `expected` (lista) | O pacote publica skill sem medir se ela dispara e se comporta. Manifests e o gabarito da `sdd-nbc-review`: não verificado. A lista marca 32 em `sdd-nbc-review` e 1 nas outras: não tratar as 10 como o mesmo esquema |
| D9 | Sem calibração de juiz LLM | `eval-agree.sh:1-7` mede concordância **dos revisores** e não chama engine | Juiz não calibrado aprovaria o que um humano reprovaria. Não reescrever o `eval-agree.sh` para isso |

O que já está certo e deve ser **reusado, não refeito**:

- o contrato de exit do `verify-gate.sh` (0/2/3/4/5/64) e o trace JSONL em `sdd/traces/` (`verify-gate.sh:21-35`, `66-89`);
- a regra “evidência abrível” do `report-lint.py` (`evidence_ok`, linha 190) e o Default-FAIL do BUILD_REPORT;
- o avaliador em contexto fresco (5d da `sdd-build`): separa quem julga de quem constrói;
- os adaptadores de engine em `sdd/bin/adapters/` (`claude.sh`, `codex.sh`, `gemini.sh`, `openrouter.sh`, `sessao-*.py`) — o miolo não está nos trechos; chamar o adaptador, não copiar flag;
- a cópia isolada e o `--sobrepor` do `gate-baseline.sh` (não o critério de vermelho dele);
- a linha `$ comando` e o `[exit=N]` que a release já cobra nos logs de `sdd/reports/evidence/` (`sdd-release`, item 7; `sdd-build`, passo 4).

<!-- codex: gabarito da sdd-nbc-review não está nos trechos; não pode ser premissa -->
Reuso condicional, não verificado: o `gabarito` de `scripts/nbc_review.py`. A s4 não depende dele até alguém ler o script.

---

## 3. Princípios (das documentações da Anthropic e da OpenAI)

| Princípio | Fonte | Decisão no Open |
|---|---|---|
| O eval nasce antes do código | OpenAI, *Evaluation best practices*; Anthropic, *Skill authoring best practices* | O conjunto de casos nasce no **Define**, não no Build |
| Começar pequeno, com falhas reais | Anthropic, *Demystifying evals for AI agents* (fala em 20 a 50 tarefas de agente) | O pacote não copia essa faixa. Mínimo menor, de propósito, para contador e iniciante (§4.2). Sobe quando o caso vira regressão |
| Casos dos dois lados (deve × não deve ocorrer) | Anthropic; OpenAI, *eval-skills* (`should_trigger=false`) | Todo conjunto tem pelo menos 1 controle negativo |
| Repetir: pass@k × pass^k | Anthropic | `pass@k` para capacidade (basta uma boa). `pass^k` para regressão (todas têm de passar). Não usar `pass^k` como padrão de tudo |
| Estado limpo a cada tentativa | Anthropic (estado compartilhado infla a nota) | Pasta de **saída** nova por tentativa. O código do projeto continua visível, só leitura. Isolar arquivo não isola a sessão do modelo |
| Avaliador por código primeiro; juiz LLM só calibrado | Anthropic; OpenAI (*graders*) | Ordem fixa. Juiz só com recibo. Sem segundo fornecedor: aviso no recibo, não trava o Define |
| Julgar o resultado, não o caminho | Anthropic | Caminho (`trace`) é aviso. Nunca é o único avaliador, inclusive em skill |
| Ler as transcrições | Anthropic | Uma frase no BUILD_REPORT com os ids das falhas lidas. Sem fluxo novo |
| Capacidade vira regressão; saturação não mede melhora | Anthropic | Campo `tipo` e promoção na release, a partir do resumo versionado |
| Rodar a cada mudança de prompt ou de modelo | Anthropic; OpenAI | Gatilho por hash dos arquivos cobertos, não pelo SHA do commit |
| Não depender de eval hospedado | OpenAI indica graders locais no lugar dos Evals hospedados | Tudo local: bash 3.2 + Python 3.9 stdlib, engine pelos adaptadores. Promptfoo não entra nesta frente |

---

## 4. Arquitetura proposta

### 4.1 Visão geral

<!-- codex: a engine saiu de dentro do verify-gate; a release confere evidência em vez de rodar de novo -->

```
DEFINE ── ## Eval Suite (yaml) ──► eval-lint.py (a skill chama; não é o verify-gate)
   │
   │                 sdd/evals/{F}/cases.jsonl
   ▼
DESIGN ── Eval mínimo pré-ship = EVAL-nnn ──► design-lint confere o id (exit 1)
   ▼
BUILD ─── eval-run.sh (uma vez) ──► sdd/evals/{F}/runs/<ts>/   (fora do git)
   │            │                   └─► evidence/{F}/EVAL-nnn.log  (métrica, sem transcrição)
   │            └─ eval-baseline.sh (cópia isolada; não mexe no worktree)
   ▼
verify-gate.sh ── só o gate principal. Se a saída tem linha METRIC e o pass_when passou, compara o limiar
   ▼
RELEASE ── report-lint --pendente
   │       eval-trigger.sh: hash dos arquivos cobertos mudou? exige resumo deste conteúdo
   ▼
PÓS-DEPLOY ── promoção a partir do resumo versionado · falha real → caso novo (pergunta na hora do incidente)
```

O `verify-gate.sh` não chama engine, não lê a suíte para mudar o exit e não ganha mensagem nova. Quem bloqueia o eval é a skill, com o exit do `eval-run.sh` e do `eval-trigger.sh`.

### 4.2 Artefato: a pasta da suíte

```
sdd/evals/{F}/
  cases.jsonl          # um caso por linha (esquema §5.2); versionado
  reservado.jsonl      # casos que o prompt-builder não recebe; o eval roda
  rubricas/            # uma por EVAL-nnn que use juiz
  calibracao/          # rótulos humanos e o recibo (§4.6)
  runs/<YYYYMMDD-HHMM>/
    meta.json          # hash dos arquivos cobertos, engine, modelo, trials, duração, custo
    <caso>.<t>.transcript.jsonl
    <caso>.<t>.saida.*
    notas.jsonl
    resumo.json
```

<!-- codex: log versionado não pode carregar transcrição; versionar_runs fecha a contradição do YAML -->
- `runs/` fica fora do git (`versionar_runs: false`). Transcrição pode ter dado de cliente.
- A evidência versionada é `sdd/reports/evidence/{F}/EVAL-nnn.log`: 1ª linha `$ comando`, linhas `METRIC`, última linha `[exit=N]`. Sem corpo de transcrição. O `resumo.json` é copiado para a mesma pasta.
- Regressão de longo prazo mora em `sdd/evals/_regressao/<dominio>/` (§4.9).

Mínimos do **pacote** (skill publicada aqui, ou `tipo: regressao`). O `eval-lint` confere:

| Tipo do item no inventário | Casos mínimos | Controles negativos | `trials` padrão | Métrica padrão |
|---|---|---|---|---|
| `one-shot` | 10 | ≥ 1 | 3 | pass@k na capacidade; pass^k na regressão |
| `loop` | 5 tarefas ponta a ponta | ≥ 1 | 3 | igual |
| `ferramenta` (chamada pela IA) | 10, incluindo argumento inválido | ≥ 2 | 3 | igual |
| skill do pacote | 10 a 20 prompts de disparo + 3 cenários de comportamento | ≥ 2 `should_trigger=false` | 3 | pass@k no disparo, pass^k no comportamento |

<!-- codex: mínimo do aluno decidido; a faixa 20–50 da Anthropic não cabe neste público -->
Mínimo do **aluno** (projeto de fora, não skill do pacote): 5 casos no one-shot, 3 no loop, 5 na ferramenta (1 argumento inválido), 5 disparos + 1 cenário na skill. Sempre ≥ 1 controle negativo. `trials` padrão 1, com aviso. `tipo: regressao` usa o mínimo do pacote.

Abaixo do mínimo, o DEFINE pode declarar `capacidade_inicial: sim` com o motivo. O lint avisa o que falta. Na primeira versão desta frente, a release avisa e não aborta por isso. A frase “o eval fica para antes da release” e `eval: PENDENTE` abortam já na s1.

### 4.3 O bloco `## Eval Suite` no DEFINE

Fica **depois** do `## Verify Gate`, sem mexer no contrato de um bloco só. Não usar a chave `kind` (o `report-lint.py:167` lê o primeiro `kind:` do arquivo).

<!-- codex: exemplo da s1 é engine cmd; entrada não vai no shell; juiz não bloqueia por falta de segundo fornecedor -->

```yaml
eval_suite:
  casos: sdd/evals/{F}/cases.jsonl
  reservado: sdd/evals/{F}/reservado.jsonl
  engine: cmd
  alvo_cmd: "python3 -B scripts/classificar.py --entrada-arquivo \"$SDD_EVAL_ENTRADA\""
  evals:
    - id: EVAL-001
      at: AT-004
      prompt: classificador_extrato
      tipo: capacidade
      avaliadores: [formato, codigo]
      trials: 3
      metric: pass@k
      threshold: ">= 0.90"
```

O texto do caso nunca entra na string do comando. O executor grava a entrada num arquivo e exporta `SDD_EVAL_ENTRADA` com o caminho.

Juiz (só a partir da s3), no mesmo bloco:

```yaml
    - id: EVAL-002
      at: AT-005
      prompt: classificador_extrato
      tipo: capacidade
      avaliadores: [juiz]
      rubrica: sdd/evals/{F}/rubricas/EVAL-002.md
      juiz_engine: codex
      trials: 3
      metric: media
      threshold: ">= 0.80"
```

Regras do `eval-lint` (novo `sdd/bin/eval-lint.py`). A skill chama. O `verify-gate.sh` não chama.

- todo `EVAL-nnn` cita um `AT-nnn` que existe na tabela de critérios do DEFINE;
- `threshold` tem operador (`>=`, `>`, `<=`, `<`, `==`) e número. Nome de métrica na frente (`recall >= 0.80`) é aceito. `—` só no gate antigo, não aqui;
- `juiz` exige `rubrica` existente. `juiz_engine` igual a `engine` gera aviso no recibo, não `NEEDS CLARIFICATION`;
- o arquivo de casos existe, passa no esquema (§5.2) e cumpre o mínimo de quem escreve (aluno ou pacote);
- `LLM Prompts: true` sem `## Eval Suite` e sem a linha `| **Eval** | N.A. — <motivo> |` ⇒ exit 5, com a frase que manda escrever a suíte ou a linha. A linha mora no Technical Context, no mesmo desenho da linha `Governança`. O formato exato da flag `LLM Prompts` não está nos trechos: casar a célula da tabela, não prosa solta;
- suíte malformada ⇒ exit 64, com frase da suíte, não a frase do Verify Gate.

Contrato do `eval-lint`: 0 ok · 5 suíte obrigatória ausente · 64 inválido. Aviso vai para stderr e não muda o exit.

### 4.4 O executor: `sdd/bin/eval-run.sh`

Bash 3.2 na casca, núcleo em Python 3.9 stdlib (mesmo molde do `eval-agree.sh`: UTF-8, `USO-INICIO`, Python resolvido como na F16). Sem array associativo no bash.

```
eval-run.sh <DEFINE.md> [--eval EVAL-nnn]… [--trials N] [--gate] [--base <ref>] [--sem-juiz] [--seco]
  --gate     imprime RESULTADO e sai com o contrato abaixo
  --base     mesma suíte contra a base, numa cópia isolada
  --sem-juiz pula avaliador LLM; eval só de juiz sai 3
  --seco     valida e estima custo, sem chamar engine
```

Passos, por `EVAL-nnn`:

1. Lê o bloco `eval_suite` e os casos do eval, inclusive `reservado.jsonl`.
2. Para cada caso e cada tentativa: cria diretório de saída com `tempfile` (não `mktemp` do bash). Copia só estado mutável. O código do projeto entra só leitura. Roda o alvo pelo adaptador `sdd/bin/adapters/<engine>.sh`, ou pelo `alvo_cmd` com `SDD_EVAL_ENTRADA` apontando um arquivo. Não reimplementar flag de `claude` nem de `codex` (miolo não verificado). Nenhuma tentativa vê a saída de outra. Isso não apaga memória de sessão do modelo: cada tentativa é uma sessão nova do adaptador.
3. Aplica os avaliadores na ordem e grava uma linha por avaliador em `notas.jsonl`:
   `formato` → `codigo` → `contem` → `juiz` → `humano`.
   Falha determinística não chama juiz nessa tentativa (grava `juiz: pulado`).
   Caso passa na tentativa quando todos os avaliadores pedidos passam.
4. Calcula a métrica pedida. Com `trials` igual a k, o número que importa é a fração dos casos, não um estimador que só dá 0 ou 1.
5. Grava `resumo.json` (com o hash dos arquivos cobertos), o log de evidência sem transcrição, e a linha `METRIC EVAL-nnn pass@k=0.90 threshold>=0.90 VERDE`.
6. Acrescenta ao trace `sdd/traces/{F}.jsonl` uma linha com `src: eval`. Não altera a linha que o `verify-gate.sh` grava sozinho.

`formato` não é JSON Schema. Confere chaves obrigatórias, tipo (texto, número, bool, lista, objeto), enum e const. Um arquivo curto descreve isso. JSON Schema completo está fora.

`codigo`: `def nome(saida, caso):` devolve `(passa, motivo)`. Sem rede. Timeout por subprocesso, 2 minutos. Não usar `SIGALRM` (não existe no Windows).

Contrato de exit do `eval-run.sh` (não é o do `verify-gate.sh`):

| Exit | Quando | RESULTADO |
|---|---|---|
| 0 | todo eval pedido atingiu o limiar | VERDE |
| 2 | abaixo do limiar; rótulo humano ausente; um caso falhou em todas as tentativas | VERMELHO. A frase diz qual dos três. No terceiro, manda conferir o caso antes de culpar o agente |
| 3 | binário ausente, sem chave, ou `--sem-juiz` num eval que só tem juiz | INCONCLUSIVO |
| 64 | bloco, casos, rubrica ou engine que esta fatia não implementa | SPEC INVÁLIDA, citando a suíte |

Não há exit 4 nem exit 5 neste script. Na s1, `engine` diferente de `cmd` sai 64 com a frase “nesta fatia só engine: cmd”.

Custo: `--seco` estima chamadas = casos × trials × (1 + avaliadores LLM que de fato rodariam). Preço em `sdd/precos/`, se existir. Sem preço, imprime “custo desconhecido” e não trava. Acima de `eval.custo_max_usd`, para e pede OK. Esse OK é deste script; o orçamento da revisão adversarial não está nos trechos (não verificado) e não é dependência.

### 4.5 Integração com o `verify-gate.sh`

<!-- codex: mudança mínima de verdade; o contrato e as mensagens do finalizar permanecem -->

Uma mudança, aditiva:

1. Depois que `pass_when` passou (hoje a linha 343, `finalizar 0` na 345 — não inserir na 334, que está no meio do `case`), se `kind` é `eval` e alguma linha da saída **começa** por `METRIC`, comparar o número com `threshold`. Abaixo ⇒ imprimir o limiar e `finalizar 2`. Sem linha `METRIC` ⇒ aviso e seguir o exit de hoje. `threshold` vazio ou `—` ⇒ aviso, sem comparar. Aceitar `>= 0.80` e `recall >= 0.80`.
2. Se `pass_when` não passou, o exit continua 2, com ou sem `METRIC`.
3. `--checar`, `--print` e `--strict` não mudam de significado. `--checar` não chama `eval-lint`.
4. `SDD_EVAL=off` não é lido aqui. O script não sabe se quem chamou foi a release (`TRACE_SRC` só vira `release` em `--sem-define`, linhas 71 e 121). A skill de release é que recusa `off`.

### 4.6 Juiz LLM calibrado: `sdd/bin/eval-calibrar.sh`

Chega na s3. Não bloqueia o Define de quem tem uma chave só.

- Entrada: `sdd/evals/{F}/calibracao/rotulos.jsonl`, 10 a 20 saídas e nota humana (`passa` / `não passa`).
- Roda o juiz sobre essas saídas. Mede acerto simples. Kappa de Cohen vai no recibo, só como número extra.
- Grava `calibracao/RECIBO_EVAL-nnn.md` com o acerto, o modelo, o hash da rubrica, a data e se o fornecedor é o mesmo do alvo.
- O `eval-run.sh` só usa o juiz com recibo do mesmo hash e acerto ≥ `eval.juiz_concordancia_min` (padrão 0,8, isto é 16 de 20). Rubrica mudou ⇒ recibo vencido ⇒ exit 2, frase “calibre o juiz”. Não é exit 3: a release não pode dispensar.
- O prompt do juiz pede o motivo antes da nota, saída `{"passa": bool, "nota": n, "motivo": "…"}` e aceita `"incerto"`, que conta como reprovação.

### 4.7 Antes e depois: `sdd/bin/eval-baseline.sh`

Reusa a cópia isolada e o `--sobrepor` do `gate-baseline.sh`. Não reusa o critério “a base tem de sair 2”.

- roda `eval-run.sh --base` na cópia; não toca o worktree do build;
- grava `sdd/reports/evidence/{F}/BASELINE-eval.log` com a métrica de antes e de depois (mesmo formato de log: `$ comando`, `METRIC`, `[exit=N]`);
- `tipo: regressao`: queda maior que `eval.tolerancia_regressao` (padrão **0,15**) ⇒ exit 2. Com `trials` 3 e poucos casos, 0,02 é ruído. Quem quiser banda mais fina sobe `trials` e baixa o slot;
- `tipo: capacidade`: só registra. Comportamento novo não tem “antes” para perder.

No BUILD_REPORT, a coluna `Antes` da seção `## Evals` cita esse log, ou `N.A. (comportamento novo)`. Isso não substitui o `AT-nnn.antes.log` dos ATs de gate `test`/`cmd`.

### 4.8 Gatilho por mudança: `sdd/bin/eval-trigger.sh`

Fecha D7. Roda na Fase 0 da `sdd-release`. Núcleo em Python.

1. Lista os arquivos do diff contra a base.
2. Marca “comportamento de LLM mudou” quando o diff toca:
   - um arquivo que o `prompt-drift-scan.sh`, chamado **um caminho por vez**, classifica como prompt (exit 2);
   - uma linha que casa com `eval.modelo_pattern` (vazio ⇒ não há gatilho por slug);
   - uma rubrica ou um arquivo de casos.
3. Liga o arquivo ao `EVAL-nnn` pelo nome no inventário e pela coluna **`Arquivo de destino`** do DESIGN, e por `cobre:` nas suítes em `sdd/evals/_regressao/`.
4. Exige um `resumo.json` cujo `meta.cobre_sha256` seja o hash **desses arquivos**, não o SHA do commit. Sem isso ⇒ exit 2, com a lista do que rodar.

Commit que só grava o log de evidência não muda o hash e não pede outra rodada.

### 4.9 Depois da publicação

Os dois movimentos são por acréscimo. A pergunta acontece na hora do incidente ou da iteração, não numa segunda pergunta de release.

- **Promoção:** `tipo: capacidade` com a métrica ≥ 0,95 em dois resumos **versionados** em `evidence/` vira `regressao` e é copiado para `sdd/evals/_regressao/<dominio>/`, com `cobre:` nos arquivos de prompt. O relatório de release lista o que foi promovido. Se a cópia falhar, a release segue e o relatório diz a falha. Não ler `runs/` para decidir isso.
- **Falha real vira caso:** o modo incidente da `sdd-seguranca`, a `sdd-iterate` e o lote da curadoria perguntam “isto vira caso de eval?”. Sim ⇒ linha nova em `cases.jsonl`, com `origem: incidente-<data>`, depois da `sdd-higiene-dado`. O commit de papel da release só grava o que já foi decidido.

O comportamento atual desses modos não está nos trechos (não verificado). A frente acrescenta a pergunta; não afirma que ela já existe.

### 4.10 Eval das skills do próprio pacote: `sdd/bin/skill-eval.sh`

Fecha D8. Formato alinhado ao guia da OpenAI para skills, sem quebrar o `cases.json` atual.

- **Esquema:** mantém `id`, `type`, `input`, `expected` (lista). Acrescenta, opcionais, `should_trigger`, `checks` e `rubrica`. Caso antigo continua válido. `type: negative_control` não é o mesmo que `should_trigger=false`: o primeiro é comportamento, o segundo é disparo. Os dois podem coexistir.
- **Onde roda:** cópia temporária do repo. Nunca `workspace-write` na árvore de quem chama. Engine pelo adaptador. `--engine` repete por engine; o relatório sai separado.
- **Disparo:** roda o `input` sem citar a skill pelo nome e olha se ela foi carregada. Mede acerto e falso positivo. Sem `should_trigger`, o caso não entra nessa conta.
- **Comportamento:** o que trava é efeito: arquivo que deveria existir, arquivo que não deveria mudar, `git status --porcelain` limpo fora do esperado. “Rodou tal comando” é aviso. Sozinho, não reprova.
- **CI do pacote:** só `skill-eval.sh --seco` (esquema, sem engine). Rodada real é sob demanda e no `versao-nova.sh` (o gancho desse script não está nos trechos: não verificado; a skill chama o eval por nome, sem depender de um gancho que ninguém leu).
- **Publicar skill do pacote:** mínimo da tabela do pacote e relatório em `.agents/skills/<skill>/evals/relatorios/`. A versão em `cases.json` sobe junto com a versão da skill (`test_check_versions.py` já reprova divergência).
- Antes da s4, ler o `evals/` das 10 pastas. `sdd-nbc-review` (marca 32 na lista) pode não ser este esquema.

---

## 5. Esquemas

### 5.1 `sdd/config.yaml` (novos slots, todos com padrão)

<!-- codex: versionar_runs substitui o booleano invertido; tolerância cabe no ruído -->

```yaml
eval:
  custo_max_usd: 5
  trials_padrao: 3          # skill do aluno usa 1, com aviso
  juiz_concordancia_min: 0.8   # acerto simples, não kappa
  tolerancia_regressao: 0.15
  modelo_pattern: ""        # vazio ⇒ gatilho só por arquivo de prompt, rubrica e casos
  versionar_runs: false     # true só se a suíte declarar e todo caso tiver anônimo: true
```

Opt-in de versionar `runs/`: a suíte pede, todo caso tem `anonimizado: true`, e a higiene passou. O padrão continua fora do git. O log de evidência nunca leva transcrição, mesmo com o opt-in.

### 5.2 Uma linha de `cases.jsonl`

```json
{"id": "C-007", "eval": ["EVAL-001"], "tipo": "positivo",
 "entrada": {"texto": "PIX RECEBIDO JOAO 1.250,00"},
 "esperado": {"categoria": "receita_servico"},
 "formato": {"obrigatorios": ["categoria"], "tipos": {"categoria": "texto"}},
 "checks": [{"avaliador": "codigo", "funcao": "checks.py:categoria_igual"}],
 "fixtures": [], "origem": "amostra-brainstorm", "anonimizado": true}
```

`tipo`: `positivo` | `controle_negativo` | `borda` | `adversarial`. A função de `codigo` não anota tipo de Python 3.10: em 3.9 isso quebra sem `from __future__ import annotations`.

### 5.3 Linha do BUILD_REPORT (nova seção `## Evals`)

A seção só é obrigatória quando o DEFINE tem `## Eval Suite`. Sem a suíte, o `report-lint.py` não exige a seção (DEFINE antigo segue).

```markdown
| Eval | AT | Métrica | Antes | Depois | Limiar | Evidência | Transcrições lidas |
|---|---|---|---|---|---|---|---|
| EVAL-001 | AT-004 | pass@3 | 0.70 | 0.90 | >= 0.90 | sdd/reports/evidence/F/EVAL-001.log | falhas lidas: C-003, C-008 |
```

O `report-lint.py` confere, nesta seção: evidência abrível, log no formato `$` / `METRIC` / `[exit=N]`, `Depois` ≥ `Limiar`, `Antes` citando o `BASELINE-eval.log` ou `N.A. (comportamento novo)`, coluna de transcrições preenchida. `EVAL-nnn.log` não substitui `AT-nnn.log` na tabela de critérios.

Com `--pendente`: reprova a frase “o eval fica para antes da release” e `eval: PENDENTE`, citando a linha. `capacidade_inicial: sim` abaixo do mínimo avisa nesta versão e só reprova na seguinte.

---

## 6. Mudanças por fase (texto das skills, em `.agents/skills/` + `sdd-open.sh sync`)

| Skill | Mudança |
|---|---|
| `sdd-brainstorm` | Com sinal de LLM, coleta as amostras e as falhas conhecidas: viram os primeiros casos |
| `sdd-define` | Passo 8 ganha o 8b: `## Eval Suite` depois do Verify Gate, ou a linha `Eval` N.A. O gate composto continua sendo o `cmd` do único bloco. Grava `cases.jsonl`. Roda `eval-lint`. Não usa `--checar` para isso |
| `sdd-design` | 5.5: “Eval mínimo pré-ship” passa a ser `EVAL-nnn` (ou `N.A. — motivo`). Texto livre: aviso por um ciclo. Id inexistente: `design-lint.py` sai 1 |
| `sdd-prompt-builder` | Recebe os casos do eval, menos `reservado.jsonl`. O brief não cita esse arquivo |
| `sdd-loop-builder` | “Sem ground truth” deixa de ser frase de adiar. Vira `capacidade_inicial: sim` com o mínimo, ou a linha `Eval` N.A. |
| `sdd-build` | Novo passo 5b', **uma vez**, depois do 5a: `eval-run.sh` e `eval-baseline.sh`. O 5a continua só `verify-gate.sh`. Lê as transcrições das falhas. Seção `## Evals` no relatório. Exit 2 do eval aborta, como o exit 2 do gate |
| `sdd-release` | Fase 0: `eval-trigger.sh` e `report-lint --pendente`. Não roda a engine de novo. Não dispensa exit 2 nem exit 3 destes scripts. `SDD_EVAL=off` aqui é abortar. Pós-deploy: promoção registrada e casos já aceitos no incidente |
| `sdd-iterate` | Mudança de requisito que mexe em prompt reabre o eval ligado. O aviso de não rodar chamada que cobra, se existir, continua (texto atual: não verificado) |
| `sdd-drive` | Conta o eval como etapa. Para em `RESULTADO: VERMELHO` quando a frase é rótulo humano ausente. Não usa o exit 4 do `verify-gate.sh` |
| `sdd-seguranca` | Modo incidente pergunta “isto vira caso de eval?” |

Editar `.agents/skills/` e rodar `sdd-open.sh sync`. Nunca editar `.claude/skills/`.

---

## 7. Plano de fatias

Cada fatia é publicável sozinha. A ordem de implementação dentro da fatia é: primeiro o teste que já passa na base, depois o teste que nasce vermelho.

| Fatia | Fecha | Entregáveis | Gate da fatia |
|---|---|---|---|
| **s1 — Corrente fechada, sem quebrar o gate** | D1, D2 (aditivo), D3, D4 | `## Eval Suite` no molde, exemplo com `engine: cmd`; `eval-lint.py`; `design-lint.py` confere id (exit 1); `verify-gate.sh` compara `METRIC` só quando a linha existe; `eval-run.sh` só `engine: cmd`; `report-lint --pendente` reprova a frase de adiar e `eval: PENDENTE` | `python3 -m unittest tests/test_eval_lint.py tests/test_verify_gate_eval.py tests/test_eval_run_cmd.py tests/test_report_lint_eval.py` |
| **s2 — Executor completo** | D5, D6 | Estende o `eval-run.sh` da s1: adaptadores, tentativas, isolamento, pass@k e pass^k, avaliadores `formato` / `codigo` / `contem`; `eval-baseline.sh`; seção `## Evals` | os testes da s1 + `tests/test_eval_run.py` com `SDD_EVAL_ADAPTER=tests/fixtures/adapter_fake.sh` |
| **s3 — Juiz e gatilho** | D7, D9 | `eval-calibrar.sh`; avaliador `juiz`; `eval-trigger.sh` por hash de conteúdo; slots `eval.*` | `tests/test_eval_calibrar.py`, `tests/test_eval_trigger.py` |
| **s4 — Skills e ciclo de vida** | D8, §4.9 | `skill-eval.sh` em cópia isolada; campos opcionais no `cases.json`; promoção e caso de incidente; rodada real só como recibo humano, fora do CI | `tests/test_skill_eval.py` + recibo de uma rodada em Claude Code e Codex |

Critérios de aceite da s1 (EARS). Os de compatibilidade têm de passar na base. Os novos têm de falhar na base. Não rodar `gate-baseline.sh` em cima do arquivo de teste inteiro.

- **AT-001** — *When* o DEFINE tem `LLM Prompts: true`, sem `## Eval Suite` e sem a linha `Eval` N.A., *the* `eval-lint.py` *shall* sair 5 com a frase que manda escrever a suíte ou a linha N.A. O `verify-gate.sh` nesse mesmo arquivo *shall* manter o exit de hoje.
- **AT-002** — *When* o DESIGN cita `EVAL-nnn` que não existe no DEFINE, *the* `design-lint.py` *shall* sair 1 citando o id e a linha.
- **AT-002b** — *When* “Eval mínimo pré-ship” é texto livre, *the* `design-lint.py` *shall* manter o exit de hoje e imprimir aviso.
- **AT-003** — *When* o gate `kind: eval` satisfaz o `pass_when` e imprime uma linha que começa com `METRIC` e valor 0.79, com `threshold` `>= 0.80` ou `recall >= 0.80`, *the* `verify-gate.sh` *shall* sair 2.
- **AT-004** — *When* o gate `kind: eval` satisfaz o `pass_when` e não imprime linha `METRIC`, *the* `verify-gate.sh` *shall* sair 0 e imprimir aviso.
- **AT-004b** — *When* o `pass_when` não é satisfeito, *the* `verify-gate.sh` *shall* sair 2, com ou sem `METRIC`.
- **AT-005** — *When* `eval-run.sh --gate` com `engine: cmd` fica abaixo do limiar, *the* script *shall* sair 2 e imprimir `RESULTADO: VERMELHO`. O `verify-gate.sh` de um DEFINE cujo gate de teste passa *shall* continuar saindo 0.
- **AT-006** — *When* o BUILD_REPORT tem “o eval fica para antes da release” ou `eval: PENDENTE`, *the* `report-lint.py --pendente` *shall* sair 1 citando a linha.
- **AT-006b** — *When* o BUILD_REPORT não tem essa frase nem `eval: PENDENTE`, *the* `--pendente` *shall* manter o exit de hoje.
- **AT-007** — *Where* o DEFINE não tem `## Eval Suite` e `LLM Prompts` é `false` ou ausente, *the* `verify-gate.sh` (`--print`, normal e `--checar`) *shall* manter o exit de hoje. Fixtures em `tests/fixtures/eval/`. Se `sdd/archive/` tiver DEFINE real, incluir até 3; o teste não depende disso (pasta não verificada).
- **AT-008** — *When* a entrada do caso contém aspas e metacaractere de shell, *the* `eval-run.sh` *shall* passar um caminho de arquivo, e a linha de comando não contém o texto da entrada.
- **AT-009** — *When* a suíte está malformada, *the* `eval-lint.py` *shall* sair 64 com frase da suíte. O `verify-gate.sh` *shall* manter o exit do gate principal.
- **AT-010** — *When* a s1 recebe `engine` diferente de `cmd`, *the* `eval-run.sh` *shall* sair 64 com a frase da fatia, sem chamar binário.

ATs da s2, para não deixar a fatia só com o nome do arquivo de teste:

- tentativa B não vê arquivo criado pela tentativa A;
- pass@k e pass^k batem com um fixture pequeno (fração de casos, não 0/1 solto);
- a cópia da base não altera o worktree;
- `EVAL-nnn.log` não contém o corpo da transcrição e termina com `[exit=N]`.

---

## 8. Restrições de implementação

- **Portabilidade:** bash 3.2 (macOS), Python 3.9 stdlib, Windows pelo Git Bash, no arranjo da F16 (`eval-agree.sh:20`). Sem dependência nova. F16W2 não está nos trechos. Kappa, pass@k e pass^k são aritmética simples, no Python.
- **Rede nos testes:** nenhuma. Adaptador falso e transcrições em `tests/fixtures/eval/`.
- **Segredo e dado de cliente:** transcrição fora do git; log versionado sem transcrição; trava de segredo dos logs vale para `EVAL-nnn.log` (F57 não verificado: aplicar a mesma trava dos outros logs de evidence, sem inventar regra). Caso de incidente passa pela `sdd-higiene-dado` antes de gravar.
- **Custo:** `--seco` sempre; teto no config; sem preço conhecido, não trava; trace com tokens e custo no formato do `custo-feature.sh`, se o formato bater (miolo não verificado: gravar número e moeda, sem copiar campo que ninguém leu).
- **Contrato de exit:** nenhum exit do `verify-gate.sh` muda de significado. O eval não acrescenta caminho 2, 3 ou 4 nesse script. Scripts novos têm contrato próprio, escrito no cabeçalho.
- **Compatibilidade:** DEFINE sem suíte continua passando no `verify-gate.sh` (AT-007). `kind: eval` sem linha `METRIC` continua no `pass_when` (AT-004). `design-lint` aceita texto livre com aviso por um ciclo e só depois reprova.
- **Arquivos gerados:** editar `.agents/skills/` e rodar `sdd-open.sh sync`; nunca editar `.claude/skills/`.

---

## 9. Decisões

<!-- codex: as quatro perguntas fechadas; a recomendação de versionar runs por padrão foi recusada porque contradiz o risco de dado -->

- **CI do pacote não usa chave de engine.** Roda `--seco` e os testes com adaptador falso. Eval com modelo é local ou sob demanda. A release do projeto do aluno confere o resumo e o hash dos arquivos cobertos; não relança a engine.
- **Transcrição não vai para o git por padrão.** `versionar_runs: false`. Opt-in por suíte só com todo caso `anonimizado: true` e higiene feita. O log em `evidence/` nunca leva o corpo da transcrição.
- **Dois mínimos.** Aluno: os números do §4.2 (5 / 3 / 5 / 5+1), `trials` 1 com aviso. Pacote e `tipo: regressao`: mínimo cheio, `trials` 3. `capacidade_inicial: sim` com motivo avisa e, nesta versão, não aborta a release.
- **Promptfoo não entra na s1–s4.** Se um dia entrar, é adaptador opcional, instalado por quem quiser, atrás do mesmo avaliador. Não vira dependência do pacote.

---

## 10. Riscos

| Risco | Mitigação |
|---|---|
| Custo de engine dispara | `--seco`, teto, juiz não roda se o determinístico já falhou, release não relança a engine, `pass^k` só em regressão |
| Sobreajuste do prompt aos casos | `reservado.jsonl` fora do brief; promoção exige dois resumos versionados |
| Juiz LLM vira carimbo | recibo atrelado ao hash da rubrica; acerto mínimo; `incerto` conta como falha; mesmo fornecedor fica escrito no recibo |
| Eval vira burocracia que o aluno pula | linha `Eval` N.A. com motivo; mínimo menor; o lint diz o que falta |
| Caso quebrado culpa o agente | exit 2 com a frase que manda conferir o caso. Não é exit 3, para a release não dispensar |
| Dado de cliente em transcrição | `runs/` fora do git, log sem transcrição, higiene antes do caso de incidente |
| Gate antigo muda de exit | AT-004, AT-004b e AT-007; `METRIC` só aperta quando a linha existe |
| Skill eval grava no repo de quem roda | cópia temporária; adaptador; sem `workspace-write` na árvore real |

---

## 11. Fontes

- Anthropic — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Anthropic — [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- Claude Docs — [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- Claude Docs — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- OpenAI — [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- OpenAI — [Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)
- OpenAI — [Trace grading](https://developers.openai.com/api/docs/guides/trace-grading)
- OpenAI — [Graders](https://developers.openai.com/api/docs/guides/graders)
- OpenAI — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

A data de desligamento dos Evals hospedados citada na proposta anterior não foi conferida nestes trechos. A decisão de ficar local não depende dessa data.
