# Revisão externa do plano de eval (v1) — qwen

> 21/12/2026. Revisor: qwen4-max (Alibaba), via OpenRouter. Entrada: o plano v1 (anexo plano-eval-v1) e trechos do origin/main 365b4e9c com número de linha; sem acesso ao repositório. Os achados foram consolidados e conferidos no §12 do anexo plano-eval-v3. Texto do revisor, sem edição.

### Parte A — Achados

| # | Severidade | Seção do plano | Achado | Evidência (origin/main ou fonte) | Correção proposta |
|---|---|---|---|---|---|
| 1 | crítico | §4.5.2, AT-003/AT-004 | Conferir `threshold` e exigir linha `METRIC` em **todo** `kind: eval` quebra DEFINEs antigos: hoje o limiar é informativo e o gate passa por `pass_when`. Um gate antigo sem `METRIC` viraria exit 3 → com `--strict` vira 1 e a release aborta | `verify-gate.sh:11,251,330-345`; `DEFINE_TEMPLATE.md:122` ("limiar embutido no `cmd`"); `sdd-release/SKILL.md:120-126` | Conferência **opt-in**: só quando o DEFINE tem `## Eval Suite` ou o campo novo `conferir_threshold: true`. Sem isso, aviso e exit de hoje. Criar AT de não regressão específico para `kind: eval` antigo |
| 2 | crítico | §4.4 (tabela de exit), §10 | "0% em todas as tentativas ⇒ exit 3" transforma regressão real em INCONCLUSIVO. No contrato do pacote, 3 = "tool ausente ou ruído de infra", não é vermelho | `verify-gate.sh:30,97`; `sdd-build/SKILL.md:254` | 0% ⇒ exit 2 (VERMELHO) **+ aviso** "confira o caso e a solução de referência". Verificação de caso quebrado só em `--seco`/`--smoke-caso`, antes da rodada valer |
| 3 | crítico | §4.5.1 | Ponto de inserção errado: a linha ~334 está dentro do `case "${PASS_WHEN}"` (`exit\ *)`). O `finalizar 0` do verde é a **345**. Além disso `--checar` (280), `manual-ux` (287) e vermelho (348) saem antes: DEFINE `manual-ux` com prompts nunca rodaria eval | `verify-gate.sh:280,287,332-345,348` | Inserir entre 344 e 345. Decidir e escrever o que acontece com `manual-ux` + `LLM Prompts: true` (proposta: eval roda antes do `finalizar 4`, e 4 continua exigindo recibo) |
| 4 | alto | §7 (AT-002) | `design-lint.py` sai **1** em violações, não 2 | `design-lint.py:5` ("exit 0 = válido · 1 = violações · 64 = uso") | AT-002 passa a exigir exit 1; manter o padrão 0/1/64 também no `eval-lint.py` |
| 5 | alto | §4.3, §4.4 | O bloco `eval_suite` é YAML aninhado (lista de dicts) e não há PyYAML (stdlib only). O `field()` do verify-gate só lê chaves planas com grep/sed | `verify-gate.sh:240-245`; restrição §8; `eval-agree.sh:17` | Definir subconjunto YAML restrito (2 níveis, escalares, sem âncoras) e **um** parser em `sdd/bin/lib/`, com testes; ou usar fence ```json. Escrever isso no plano antes do DEFINE |
| 6 | alto | §2 D1 | O diagnóstico ignora que o pacote **já tem** saída para vários ATs: o "Gate composto" (`sdd/bin/gates/gate-{feature}.sh`, um bloco por AT). O eval podia entrar por aí hoje | `sdd-define/SKILL.md:243-247` | Reescrever D1: o que falta não é "poder rodar eval", e sim **casos, trials, limiar conferido e evidência**. A Eval Suite complementa o gate composto, não o substitui |
| 7 | alto | §2 D6, §4.7 | "O baseline só vale para test/cmd" é exagerado: `gate-baseline.sh` aceita o 🔴 do runner quando **o comando declara VERMELHO**. Um eval que imprime `RESULTADO: VERMELHO` já serve | `gate-baseline.sh:16-21`; `verify-gate.sh:318-321` | Não criar `eval-baseline.sh`. Reusar `gate-baseline.sh --sobrepor` para provar dentes; o `eval-run.sh --base` só compara **métrica** antes/depois |
| 8 | alto | §4.3, §7 | `eval-lint` chamado pelo `--checar` não pode devolver 2: o contrato do `--checar` é 0/5/64 | `verify-gate.sh:18,274-281` | Tabela explícita: `eval-lint.py` 0/1/64; o verify-gate mapeia 1 → 5 (falta/ambiguidade) e 64 → 64 (bloco inválido) |
| 9 | alto | §4.8.4 | Exigir `meta.sha` igual ao SHA do diff obriga rerodar eval a cada commit, inclusive no commit de papel pós-deploy e em mudança só de documentação | `sdd-release/SKILL.md:113` (diff `origin/base...HEAD`); §4.9 do plano | Guardar `meta.eval_sha256` = hash do conteúdo dos arquivos ligados (prompt + casos + rubrica + modelo). Aceitar rodada cujo `eval_sha256` bate, mesmo em SHA anterior |
| 10 | alto | §4.10 | "Conferir no rastro se a skill foi carregada" depende de evento interno do agente; não há garantia disso nos dois engines. Conteúdo dos adaptadores **não verificado** | `sdd/bin/adapters/*` (só existência verificada); `sdd-higiene-dado/evals/cases.json:9` já espera "Começar pela linha de identificação da skill" | Medir disparo por **proxy observável**: a linha de identificação da skill na saída (já prevista nos casos) + efeitos em arquivo. Evento de carga vira sinal opcional, nunca o único |
| 11 | alto | §4.10 | Rodar cenários de skill no projeto de quem usa é perigoso: os casos atuais pedem instalação de hook e `--no-verify` | `sdd-higiene-dado/evals/cases.json:12-13,52` | Cópia isolada obrigatória (padrão `gate-baseline.sh:2-3,25`), sem credenciais, nunca no worktree do aluno |
| 12 | alto | §4.10, §7 s4 | Acrescentar campos em `evals/cases.json` sem subir `version` reprova o checador de versões | `tests/test_check_versions.py:96-99`; `cases.json:2` (`"version": "1.3.0"`) | Subir `version` junto com a skill; AT que roda `check_versions` depois da migração do esquema |
| 13 | alto | §7 s1 | A s1 promete "verify-gate chama o eval", mas o `eval-run.sh` só aparece como entregável da s2. AT-005 fica sem executor | §7 do plano; `verify-gate.sh:344-345` | s1 entrega `eval-run.sh` **v0** explícito: só `engine: cmd`, 1 tentativa, avaliadores `codigo`/`contem`, `--gate` e `--seco` |
| 14 | alto | §4.3, §8 | `LLM Prompts: true` sem suíte ⇒ exit 5 imediato quebra DEFINEs em andamento com o flag already `true`. O AT-007 só cobre `false`/ausente | `verify-gate.sh:32-33`; `sdd-define/SKILL.md:204-214` | Um ciclo de versão em **aviso**, depois trava; slot `eval.exigir_suite` antecipa a trava. AT para os dois estados |
| 15 | médio | §2 D4, §5.3 | "`--pendente` só olha o avaliador (`report-lint.py:504-538`)" — o trecho mostrado é `existencia_avaliacao`; o tratamento de `--pendente` não está nos excertos. Há ainda o token `PASS_PENDENTE_RECIBO` | `report-lint.py:75,504-538`; implementação de `--pendente`: **não verificado** | Marcar como não verificado e ler o código antes de fixar o AT-006 |
| 16 | médio | §5.3 | O caminho de evidência na tabela exemplo está **sem crases**; o lint só reconhece caminho entre crases e só `.log/.txt/.md` | `report-lint.py:65` (`PATH_RE`), `190-230` | Escrever `` `sdd/reports/evidence/{F}/EVAL-001.log` ``; `resumo.json` é anexo, nunca a evidência |
| 17 | médio | §4.4 passo 5 | Log de evidência sem `[exit=N]` no fim reprova na release | `sdd-release/SKILL.md:138-140`; `report-lint.py:27` | `EVAL-nnn.log` termina com `[exit=<rc>]`; AT conferindo o formato |
| 18 | médio | §5.1 vs §4.2/§8 | Contradição: §4.2 diz "runs/ entra no `.gitignore` por padrão", o slot é `runs_no_git: false` com comentário "fora do git por padrão" | plano §4.2, §5.1, §8 | `runs_no_git: true` por padrão, com liberação por suíte |
| 19 | médio | §4.2, §4.3 | Limiar `>= 0.90` com 5 casos de laço é inatingível: a métrica anda de 0,2 em 0,2. E pass@k/pass^k nunca são definidos no documento | plano §4.2/§4.3; Anthropic, *Demystifying evals* | Definir as fórmulas; `eval-lint` avisa quando o limiar não é atingível com o nº de casos (arredondar para o degrau possível) |
| 20 | médio | §4.4 passos 2 | Flags de CLI (`claude -p --output-format stream-json`, `codex exec --json …`) escritas fora dos adaptadores duplicam o que o adaptador já encapsula. Interface dos adaptadores: **não verificado** | lista `sdd/bin/adapters/`; plano §2 (reuso) | Chamar só o adaptador. Se faltar modo "prompt avulso em pasta X", estender o adaptador com flag documentada |
| 21 | médio | §4.4 passo 2 | "Copia só o que o caso declara em `fixtures`" não funciona com `engine: cmd`: o alvo precisa do código do projeto | plano §4.3 (`alvo_cmd`), §4.4 | Separar **pasta de trabalho** (temporária, com fixtures) de **código** (repo lido ou cópia isolada, como no gate-baseline) |
| 22 | médio | §4.5.1 | "Pior exit vence" é machinery à toa (o gate principal já é 0 nesse ponto) e a ordem `64>2>5>3>4>0` rebaixa a assinatura humana abaixo de ruído de infra | `verify-gate.sh:27-35,92-110` | Saída = exit do eval. Se precisar ordenar: `64>2>5>4>3>0`, documentado |
| 23 | médio | §4.4 (exit 4) | Reusar o exit 4 faz o `finalizar` imprimir a frase do `manual_fallback`, que não é o caso do rótulo humano de eval | `verify-gate.sh:98` | Variável de motivo (padrão de `CLARIFICAR_MOTIVO`, linhas 75/99-103) para a frase certa |
| 24 | médio | §4.3 | Não está definido **como** ler o flag `LLM Prompts`; a célula pode trazer justificativa ("true … conservador") | `sdd-define/SKILL.md:208-214`; padrão de leitura em `verify-gate.sh:195-208` | awk igual ao da Governança; aceitar `true` com texto depois; ausente = `false` |
| 25 | médio | §2 (reuso), §4.4 passo 6 | O trace conta "voltas vermelhas" por `grep -c '"exit":2'`. Linhas `src: eval` passam a inflar essa conta | `verify-gate.sh:21-25` | Documentar o filtro por `src`; manter **1 linha por execução** do verify-gate com o exit final |
| 26 | médio | §4.6 | Kappa de Cohen com 10 rótulos e classes desbalanceadas é instável; "concordância ≥ 0,8" não diz se é acerto ou kappa | Anthropic/OpenAI (calibração contra rótulo humano); plano §4.6 | ≥ 20 rótulos, ≥ 5 por classe; **acerto ≥ 0,8** como trava; kappa e matriz de confusão no recibo, como aviso |
| 27 | médio | §4.9 | Promoção automática capacidade→regressão cria trava blocking para frentes futuras sem ninguém decidir; muda a regra do método | convenção de OK único e decisões `[D3]` em `sdd-release/SKILL.md:146-151` | Propor a promoção **dentro do bloco do OK** que já existe; gravar a decisão; sem cópia silenciosa |
| 28 | médio | §3 vs §4.3 | O princípio "avaliador de caminho (`trace`) é opcional" não tem correspondência na lista de avaliadores | plano §3, §4.3; OpenAI, *Trace grading* | Ou incluir `trace` como opcional explícito, ou tirar do §3. Proposta: fora da s1–s4 |
| 29 | médio | §4 (todo) | Excesso para o público (contadores e iniciantes): 6 scripts novos, 3 métricas, kappa, pasta `_regressao` automática, casos reservados, gatilho por regex de modelo | público do pacote; Anthropic ("começar pequeno") | 3 scripts (`eval-lint.py`, `eval-run.sh` com `--base/--calibrar/--gatilho`, `skill-eval.sh`); pass^k padrão + `media` no juiz; pass@k só no disparo de skill; promoção e `modelo_pattern` ficam para depois |
| 30 | médio | §4.4 passo 3, §7 | Falta o eval **dos avaliadores**: um check `codigo` que sempre passa é o mesmo defeito que o `gate-baseline.sh` combate no gate | `gate-baseline.sh:2-6`; `sabotagem.sh` (existência) e `sdd-build/SKILL.md:264-267` | Cada check `codigo` nasce com 2 testes (saída boa passa, saída ruim falha). Reusar o padrão do `sabotagem.sh` |
| 31 | médio | §4.4, §5.1 | Sem timeout por tentativa nem controle de parâmetros do modelo; `meta.json` fala em "semente" mas nada a fixa | Anthropic (ambiente limpo e comparável); plano §4.4 | Timeout por tentativa e total; registrar modelo/parâmetros; fixar temperatura quando o adaptador permitir |
| 32 | médio | §7 | Faltam ATs de não regressão de `--print`, `--checar` sem engine, `--strict`, trace, `SDD_EVAL=off`, linha `Eval` N.A. e formato do log | `verify-gate.sh:16-18,21-25,106-108,253-261` | Ver lista AT-001…AT-014 na Parte C |
| 33 | baixo | §2 D4 | Linha errada: a frase "o eval fica para antes da release" está na **26**, não na 25 | `LLM_PROMPTS_BUILD_REPORT.md:25-26` | Corrigir a citação |
| 34 | baixo | §4.8.3 | A coluna do inventário do DESIGN chama-se **"Arquivo de destino"**; "Arquivo" é coluna do BUILD_REPORT | `LLM_PROMPTS_DESIGN.md:34`; `LLM_PROMPTS_BUILD_REPORT.md:19` | Ligar pelo nome certo em cada arquivo |
| 35 | baixo | §2 D8, §7 s4 | "10 skills com `evals/cases.json`": a lista conta **arquivos** por pasta `evals/` (a `sdd-nbc-review` tem 32). Que todas tenham `cases.json` e que os manifests listem a execução como pendência: **não verificado** | lista "Skills com evals/"; `tests/test_check_versions.py:96-99`; manifests: não verificado | Dizer "10 skills com pasta `evals/`"; conferir o formato da `sdd-nbc-review` antes de estender o esquema |
| 36 | baixo | §3, §11 | A data "desligamento dos Evals hospedados em 30/11/2026" e o `gabarito` da `sdd-nbc-review` não são verificáveis com o material dado | fonte externa; `scripts/nbc_review.py`: não verificado | Marcar como não verificado; a decisão "tudo local" se sustenta sozinha (custo, segredo, portabilidade) |
| 37 | baixo | §4.3 | `juiz_engine ≠ engine` não garante fornecedor diferente: `openrouter` pode rotear para o mesmo modelo do alvo | lista `sdd/bin/adapters/openrouter.sh` | Comparar **provedor/modelo declarado**, não o nome do adaptador |
| 38 | baixo | §5.1, §4.10 | Reuso não citado: `slot.sh` para ler config, `skill-lint.py` para o esquema dos casos de skill, `sdd-archive.py` para achar DEFINEs reais do AT de não regressão | lista `sdd/bin/` (existência verificada; conteúdo não verificado) | Citar como reuso preferido antes de escrever parser/validador novo |

---

### Parte B — Veredito

O plano está bem orientado (eval no Define, tentativas, ambiente limpo, juiz calibrado, evidência abrível), mas **ainda não vira DEFINE**. Há três erros que quebrariam o pacote: a conferência de limiar imposta a gates `kind: eval` antigos, o exit 3 para caso que falha 100% (mascara regressão) e o ponto de inserção errado no `verify-gate.sh` — mais o exit errado do `design-lint.py` no AT-002. Também falta dizer como ler YAML aninhado sem PyYAML e o executor da s1 não existe no fatiamento. Antes do DEFINE: fechar compatibilidade com transição por aviso, corrigir exits e linhas, enxugar para 3 scripts e 1 métrica padrão, e completar os ATs de não regressão. Com isso, a s1 fica pequena, testável e publicável sozinha.

---

### Parte C — Plano aprimorado

<!-- codex: título e cabeçalho mantidos; data do commit e escopo inalterados, acrescentada nota de verificação -->
# Eval no SDD Open — documento técnico de implementação

> **Status:** proposta revisada, insumo para `/sdd-brainstorm` → `/sdd-define` de uma frente nova do SDD Open.
> **Base lida:** `origin/main` do sdd-open em `365b4e9c`. Referências `arquivo:linha` valem para esse commit.
> **Escopo:** eval de prompt, de processo em laço e de skill de agente, do Define até depois da publicação.
> **Fora do escopo:** benchmark de modelo, eval hospedado em fornecedor, painel de observabilidade em produção.
> O que não foi conferido no código está marcado "não verificado" no corpo do texto.

---

## 1. Objetivo

Hoje o SDD Open **planeja** o eval e não o **executa**. O objetivo é fechar a corrente, de modo que:

1. todo prompt de produção, laço ou skill nasça com um conjunto de casos e um limiar, já no Define;
2. o eval rode mais de uma vez por caso, em ambiente limpo, com o avaliador declarado;
3. o eval bloqueie o build e a release do mesmo jeito que o Verify Gate já bloqueia;
4. a troca de modelo ou de prompt obrigue a rodar a regressão;
5. a falha real vire caso novo depois da publicação.

Critério de sucesso da frente: um DEFINE com `LLM Prompts: true` **não chega à release** sem um eval que rodou, passou do limiar e deixou evidência abrível em `sdd/reports/evidence/{F}/`.

<!-- codex: o critério ganha exceção explícita (linha Eval N.A.) para não contradizer o §4.3 e o público iniciante -->
Exceção única e registrada: a linha `| **Eval** | N.A. — <motivo> |` no Technical Context. Ela vale para feature sem prompt de produção; com `LLM Prompts: true`, o motivo precisa dizer por que o eval não se aplica e a release registra isso como aviso.

---

## 2. Diagnóstico do estado atual

<!-- codex: D1 reescrito — o "Gate composto" do sdd-define já permite vários ATs num comando; a lacuna real é casos/trials/limiar/evidência -->
<!-- codex: D4 com a linha certa (26) e a ressalva de que o corpo do --pendente não foi lido -->
<!-- codex: D6 reescrito — gate-baseline já aceita o 🔴 do runner quando o comando declara VERMELHO -->
<!-- codex: D8 corrigido — a lista conta arquivos por pasta evals/, e o texto dos manifests não foi verificado -->
| # | Lacuna | Onde está | Efeito |
|---|---|---|---|
| D1 | O bloco de gate é **um só**, e o `field` lê a 1ª ocorrência de cada chave. Já existe saída para vários ATs (o "Gate composto": `sdd/bin/gates/gate-{feature}.sh`, um bloco por AT), mas nada nela exige **casos, tentativas, limiar conferido e evidência de eval** | `sdd/templates/DEFINE_TEMPLATE.md:117`; `verify-gate.sh:240-245`; `.agents/skills/sdd-define/SKILL.md:243-247` | Quem tem testes **e** prompt escreve um gate de teste; o eval entra como prosa, sem contrato |
| D2 | O `threshold` é decorativo | `verify-gate.sh:11` ("informativo aqui"), `:251` (só lê) e `:258` (só imprime no `--print`); `DEFINE_TEMPLATE.md:122` ("limiar embutido no `cmd`") | Limiar escrito e limiar do comando podem divergir sem ninguém ver |
| D3 | "Eval mínimo pré-ship" é texto livre | `design-lint.py:44` (`CAMPOS_PROMPT`) e `:267-273` (só confere preenchimento) | O contrato do prompt cita um eval que não existe |
| D4 | O eval adiado não é cobrado | `fragments/LLM_PROMPTS_BUILD_REPORT.md:25-26` ("o eval fica para antes da release"); o `--pendente` cuida da avaliação (`report-lint.py:504-538`; o corpo do `--pendente` em si: **não verificado**) | Laço sem ground truth chega à produção sem eval |
| D5 | Uma execução basta | nenhum campo de repetição no gate (`DEFINE_TEMPLATE.md:108-115`) nem no molde (`LLM_PROMPTS_DESIGN.md:60`: "5 de 5 no contrato" são 5 **casos**, não 5 tentativas) | Modelo não determinístico passa por sorte |
| D6 | O baseline mede **dentes**, não **melhora**. Ele já aceita eval que declare VERMELHO (o 🔴 do runner), mas não compara métrica de antes e depois | `gate-baseline.sh:16-21`; `verify-gate.sh:318-321` | Não se mede se o prompt novo é melhor que o antigo |
| D7 | Troca de modelo não dispara nada | `prompt-drift-scan.sh:12-21` (sinais de prompt, nenhum de slug de modelo) | Descontinuação de modelo vira mudança silenciosa de comportamento |
| D8 | Cenários de skill sem executor | 10 skills com pasta `evals/` (a `sdd-nbc-review` tem 32 arquivos lá; formato **não verificado**); o teste só confere a versão (`tests/test_check_versions.py:96-99`); texto dos manifests sobre executar cenários: **não verificado** | O pacote publica skill sem medir se ela dispara e se comporta |
| D9 | Sem calibração de juiz LLM | `eval-agree.sh:2-7` mede concordância **dos revisores**, não de um juiz de eval contra humano | Juiz não calibrado aprova o que um humano reprovaria |

O que já está certo e deve ser **reusado, não refeito**:

- o contrato de exit do `verify-gate.sh` (0/2/3/4/5/64), o `finalizar` e o trace JSONL (`verify-gate.sh:21-25,92-110`);
- a regra "evidência abrível" (`report-lint.py:190`, `evidence_ok`) e o Default-FAIL do BUILD_REPORT (`sdd-build/SKILL.md:317-320`);
- o avaliador em contexto fresco (5d da `sdd-build`, linhas 299-313);
- os adaptadores de engine em `sdd/bin/adapters/` (interface: **não verificado**);
- o padrão "rodar contra a base numa cópia isolada" do `gate-baseline.sh`, com `--sobrepor`;
<!-- codex: reusos acrescidos: gate composto, sabotagem (dentes do avaliador), slot.sh e skill-lint.py -->
- o **gate composto** da `sdd-define` (`:243-247`): a Eval Suite roda junto dele, não no lugar dele;
- o padrão do `sabotagem.sh` (`sdd-build/SKILL.md:264-267`): serve para provar que o **avaliador** do eval tem dentes;
- `slot.sh` para ler `sdd/config.yaml` e `skill-lint.py` para conferir esquema de skill (existência verificada; conteúdo **não verificado**);
- o `gabarito` da `sdd-nbc-review`, que já seria um eval com casos e resposta conferida (**não verificado**).

---

## 3. Princípios (das documentações da Anthropic e da OpenAI)

| Princípio | Fonte | Decisão no Open |
|---|---|---|
| O eval nasce antes do código | OpenAI, *Evaluation best practices*; Anthropic, *Skill authoring best practices* | O conjunto de casos nasce no **Define** |
| Começar pequeno, com falhas reais | Anthropic, *Demystifying evals for AI agents* | Mínimos por tipo (§4.2), com perfil menor para quem está aprendendo |
| Casos dos dois lados (deve × não deve ocorrer) | Anthropic; OpenAI, *eval-skills* | Todo conjunto tem ≥ 1 controle negativo; nas skills, ≥ 2 negativos **quase iguais** ao positivo |
| Repetir para medir consistência | Anthropic | Campo `trials`; padrão pass^k com k=3 em prompt de produção |
| Ambiente limpo a cada tentativa | Anthropic | Pasta de trabalho nova por tentativa |
| Avaliador por código primeiro; juiz LLM só calibrado | Anthropic; OpenAI (*graders*) | Ordem fixa; juiz exige recibo de calibração |
| Julgar o resultado, não o caminho | Anthropic | Avaliador de caminho fica **fora** da s1–s4 |
| Ler as transcrições | Anthropic | Coluna de leitura no BUILD_REPORT |
| Capacidade vira regressão | Anthropic | Campo `tipo`, com promoção **proposta** na release (§4.9) |
| Rodar a cada mudança de prompt ou de modelo | Anthropic; OpenAI | Gatilho por hash de conteúdo (§4.8) |
| Não depender de eval hospedado | decisão do pacote: custo, segredo e portabilidade | Tudo local: bash 3.2 + Python 3.9 stdlib, engine pelos adaptadores |

<!-- codex: removida a data de desligamento dos Evals hospedados (não verificada) e o avaliador trace, que não existia no desenho -->
> A data de desligamento dos Evals hospedados citada na versão anterior deste plano não foi verificada. A decisão "tudo local" não depende dela.

---

## 4. Arquitetura proposta

### 4.1 Visão geral

<!-- codex: diagrama ajustado — 3 scripts, gate-baseline reusado, gatilho por hash de conteúdo -->
```
DEFINE ── ## Eval Suite ─────────────────────┐
   │                                         ▼
   │                          sdd/evals/{F}/cases.jsonl  (casos, nascem no Define)
   ▼                                         │
DESIGN ── Eval mínimo pré-ship = EVAL-nnn ───┤ (design-lint confere a ligação; exit 1)
   ▼                                         ▼
BUILD ─── eval-run.sh ──► sdd/evals/{F}/runs/<ts>/ (transcrições, notas)
   │            │                 └─► sdd/reports/evidence/{F}/EVAL-nnn.log  ($ cmd … [exit=N])
   │            ├─ gate-baseline.sh --sobrepor …  (dentes: a base fica VERMELHA)
   │            └─ eval-run.sh --base <ref>       (métrica de antes × depois)
   ▼
verify-gate.sh ── gate principal VERDE ──► eval-run.sh --gate ── exit do eval
   ▼
RELEASE ── report-lint --pendente reprova eval PENDENTE
   │       eval-run.sh --gatilho: mudou prompt/casos/modelo? exige rodada com o mesmo eval_sha256
   ▼
PÓS-DEPLOY ── promoção proposta no OK · falha real → caso novo (por acréscimo)
```

### 4.2 Artefato: a pasta da suíte

```
sdd/evals/{F}/
  cases.jsonl          # um caso por linha (esquema §5.2); versionado
  rubricas/            # rubrica do juiz LLM, uma por EVAL-nnn que use juiz
  calibracao/          # rótulos humanos e o recibo (§4.6)
  runs/<YYYYMMDD-HHMM>/
    meta.json          # SHA, eval_sha256, cases_sha256, engine, modelo e parâmetros, trials, duração, custo
    <caso>.<t>.transcript.jsonl
    <caso>.<t>.saida.*
    notas.jsonl        # uma linha por (caso, tentativa, avaliador)
    resumo.json        # métrica por EVAL-nnn
```

<!-- codex: runs_no_git corrigido para true; transcrições de falha vão para a evidência em .txt, porque o lint só abre .log/.txt/.md entre crases -->
- `runs/` fica fora do git por padrão (`eval.runs_no_git: true`). A evidência versionada é `sdd/reports/evidence/{F}/EVAL-nnn.log` **mais** as transcrições das falhas lidas, copiadas para lá como `.txt` (anonimizadas). O `resumo.json` é anexo: o `report-lint.py` só reconhece `.log`, `.txt` e `.md` entre crases (`report-lint.py:65`).

<!-- codex: mínimos com perfil aluno, e aviso de limiar inatingível; pass@k restrito ao disparo de skill -->
Mínimos por tipo (o `eval-lint` confere). Perfil `pacote` é o padrão do repositório do SDD Open; perfil `aluno` é o padrão dos projetos de quem está aprendendo (`eval.perfil` no config):

| Tipo do item | Casos mínimos (pacote / aluno) | Controles negativos | `trials` (pacote / aluno) | Métrica |
|---|---|---|---|---|
| `one-shot` | 10 / 5 | ≥ 1 | 3 / 2 | pass^k |
| `loop` | 5 tarefas ponta a ponta / 3 | ≥ 1 | 3 / 2 | pass^k |
| `ferramenta` | 10 / 5, incluindo argumento inválido | ≥ 2 | 3 / 2 | pass^k |
| skill do pacote | 10 prompts de disparo + 3 cenários | ≥ 2 `should_trigger=false` | 3 | pass@k no disparo, pass^k no comportamento |

Abaixo do mínimo, o DEFINE pode declarar `capacidade_inicial: sim` com o motivo: o gate passa e avisa; a release exige o mínimo do perfil.

<!-- codex: definições de métrica ausentes no plano original; e o degrau da métrica depende do nº de casos -->
**Definições.** Por caso, com `k = trials`:
- `pass^k` = fração de casos em que **todas** as k tentativas passaram;
- `pass@k` = fração de casos em que **pelo menos uma** passou;
- `media` = média das notas do avaliador (0 a 1), usada só com juiz.

A métrica anda em degraus de `1/nº de casos`. Com 5 casos, `>= 0.90` só se cumpre com 1,00: o `eval-lint` **avisa** e sugere o degrau possível. Não é erro, é conversa sobre o tamanho da suíte.

### 4.3 O bloco `## Eval Suite` no DEFINE

Fica **ao lado** do `## Verify Gate`, sem mexer na regra de um bloco só. O gate principal continua sendo um só; a suíte é outra seção, lida por outro parser.

<!-- codex: formato do bloco fixado num subconjunto YAML restrito, com parser único em lib — não há PyYAML e o field() do verify-gate só lê chaves planas -->
**Formato.** Subconjunto YAML restrito: dois níveis, listas de dicts, valores escalares, sem âncoras, sem multiline. Um parser único em `sdd/bin/lib/` (Python 3.9 stdlib) lê esse bloco para o `eval-lint.py`, o `eval-run.sh` e o `verify-gate.sh`. O `field()` do verify-gate (`:240-245`) **não** serve: ele só lê chave plana. Alternativa aceita na revisão: fence ```json com o mesmo conteúdo. A escolha entra no DEFINE.

```yaml
eval_suite:
  casos: sdd/evals/{F}/cases.jsonl
  engine: cmd               # cmd | claude | codex | gemini | openrouter
  alvo_cmd: "python3 -B scripts/classificar.py --entrada {entrada}"
  evals:
    - id: EVAL-001
      at: AT-004
      prompt: classificador_extrato
      tipo: capacidade      # capacidade | regressao
      avaliadores: [schema, codigo]
      trials: 3
      metric: pass^k
      threshold: ">= 0.90"
    - id: EVAL-002
      at: AT-005
      prompt: classificador_extrato
      tipo: capacidade
      avaliadores: [juiz]
      rubrica: sdd/evals/{F}/rubricas/EVAL-002.md
      juiz_engine: codex
      juiz_modelo: <modelo do juiz>
      trials: 3
      metric: media
      threshold: ">= 0.80"
```

<!-- codex: regras do eval-lint com exits compatíveis com o --checar (0/5/64), leitura do flag no padrão da Governança e transição por aviso -->
Regras do `eval-lint.py` (novo; exit **0 válido · 1 violação · 64 uso**, como o `design-lint.py:5`):

- todo `EVAL-nnn` cita um `AT-nnn` que existe na tabela de critérios do DEFINE;
- `threshold` é numérico e comparável (`>=`, `>`, `<=`, `<`, `==`) e atingível com o nº de casos (senão, aviso);
- `juiz` exige `rubrica` existente e **provedor/modelo do juiz diferente do alvo** (nome de adaptador diferente não basta: `openrouter` pode rotear para o mesmo modelo). Sem segundo fornecedor configurado ⇒ aviso e dúvida aberta;
- o arquivo de casos existe, passa no esquema (§5.2) e cumpre os mínimos do perfil;
- `LLM Prompts: true` sem `## Eval Suite`: **aviso** nesta versão; vira trava na versão seguinte, ou já com `eval.exigir_suite: true`. A linha `| **Eval** | N.A. — <motivo> |` dispensa, no mesmo padrão da linha `Governança`.

**Como o flag é lido:** awk sobre `## Technical Context`, fora de cercas, igual ao da Governança (`verify-gate.sh:195-208`). A célula aceita `true` seguido de justificativa ("true — conservador", `sdd-define/SKILL.md:214`). Flag ausente = `false`.

**Como o verify-gate usa o lint:** no `--checar`, violação de suíte (exit 1 do lint) vira **5**; bloco/casos inválidos (64) viram **64**. O contrato do `--checar` (0/5/64, linha 18) não muda.

### 4.4 O executor: `sdd/bin/eval-run.sh`

Bash 3.2 na casca, núcleo em Python 3.9 stdlib (molde do `eval-agree.sh`: `lib/python.sh`, UTF-8, `USO-INICIO`).

<!-- codex: um script só, com modos; baseline de dentes reusa gate-baseline; sai o eval-baseline.sh e o eval-calibrar.sh -->
```
eval-run.sh <DEFINE.md> [--eval EVAL-nnn]… [--trials N] [--gate] [--base <ref>]
                        [--calibrar] [--gatilho] [--sem-juiz] [--seco] [--smoke-caso]
  --gate       modo do verify-gate: contrato de exit e linha RESULTADO
  --base       mesma suíte contra a base, em cópia isolada (só compara métrica)
  --calibrar   roda o juiz sobre os rótulos humanos e grava o recibo (§4.6)
  --gatilho    não chama engine: confere se há rodada válida para o que mudou (§4.8)
  --sem-juiz   pula avaliadores LLM; EVAL só de juiz sai 3 (INCONCLUSIVO)
  --seco       valida tudo e mostra o custo estimado, sem chamar engine
  --smoke-caso roda 1 tentativa de cada caso contra a solução de referência, para achar caso quebrado
```

Passos, por `EVAL-nnn`:

1. Lê o bloco `eval_suite` e os casos filtrados por `eval`.
<!-- codex: isolamento corrigido (pasta de trabalho × código), adaptador como único caminho de chamada, timeout e parâmetros registrados -->
2. Para cada caso e cada tentativa `t`: cria **pasta de trabalho** nova (`mktemp -d`) com as `fixtures` do caso. O código do projeto não é copiado: com `engine: cmd` o alvo roda do repositório, com a pasta de trabalho como `cwd`; com engine de IA, o adaptador roda na pasta de trabalho. A chamada passa **só** pelo adaptador (`adapters/<engine>.sh`) ou pelo `alvo_cmd` — o executor não escreve flags de CLI de fornecedor. Se o adaptador não tiver modo "prompt avulso nesta pasta", o adaptador ganha uma flag documentada (interface atual: **não verificado**). Cada tentativa tem timeout (`eval.timeout_caso_s`, padrão 120) e a rodada tem teto de tempo. Modelo e parâmetros vão para o `meta.json`; temperatura fixada quando o adaptador permitir.
3. Aplica os avaliadores **na ordem fixa** e grava uma linha por avaliador em `notas.jsonl`:
   `schema` → `codigo` → `contem` → `juiz` (só com calibração válida) → `humano` (rótulo em arquivo; ausente ⇒ PENDENTE).
   O caso passa na tentativa `t` quando **todos** os avaliadores do eval passam.
4. Calcula a métrica do eval e compara com o `threshold`.
<!-- codex: log no formato que a release exige ($ comando … [exit=N]) e evidência entre crases -->
5. Grava `resumo.json` e a evidência `sdd/reports/evidence/{F}/EVAL-nnn.log`: 1ª linha `$ comando`, saída verbatim, última linha `[exit=<rc>]` — o formato que o `gate-shell-evidencia.sh` cobra na release (`sdd-release/SKILL.md:138-140`). Imprime a linha `METRIC EVAL-nnn pass^k=0.93 threshold>=0.90 VERDE` e o veredito (`RESULTADO: VERDE|VERMELHO`), que também é o que dá dentes ao `gate-baseline.sh` (`:16-18`).
<!-- codex: nota sobre o trace — a conta de voltas vermelhas passa a precisar de filtro por src -->
6. Acrescenta ao trace `sdd/traces/{F}.jsonl` uma linha com `src: eval`, custo e tokens. O verify-gate continua gravando **uma** linha por execução, com o exit final. A conta de "voltas vermelhas" (`verify-gate.sh:25`) passa a filtrar por `src`.

<!-- codex: exit 3 deixa de mascarar regressão; exit 4 ganha frase própria; tabela de exits alinhada ao contrato -->
Contrato de exit:

| Exit | Quando |
|---|---|
| 0 | todo eval pedido atingiu o limiar |
| 2 | algum eval ficou abaixo do limiar — **inclusive quando um caso falha em todas as tentativas**, com o aviso "confira o caso e a solução de referência antes de culpar o agente" |
| 3 | engine ausente, sem chave, `--sem-juiz` com eval só de juiz, rubrica sem recibo válido, ou timeout de infra |
| 4 | eval com avaliador `humano` sem rótulo: exige recibo |
| 64 | bloco, casos ou rubrica inválidos |

Caso que falha 100% é **vermelho**, não inconclusivo: no contrato do pacote, 3 é ruído de ferramenta (`verify-gate.sh:30`). A suspeita de caso quebrado se resolve antes, com `--smoke-caso` e a solução de referência do caso.

Custo: `--seco` estima chamadas = casos × trials × (1 + avaliadores LLM). Acima de `eval.custo_max_usd`, o executor para e pede OK, como a revisão adversarial faz com o orçamento dela.

### 4.5 Integração com o `verify-gate.sh`

<!-- codex: ponto de inserção corrigido (345, não 334), conferência de limiar opt-in, ordem de exits simplificada, manual-ux tratado -->
Mudança mínima, sem alterar o contrato:

1. **Onde:** entre a linha 344 (`✅ GATE VERDE …`) e a 345 (`finalizar 0`). Se o DEFINE tem `## Eval Suite`, rodar `eval-run.sh "${DEFINE}" --gate` e sair com o exit do eval (o gate principal já é 0 nesse ponto; não há "pior dos dois" a calcular).
2. **`manual-ux`:** hoje sai em 287, antes de qualquer comando. Com `## Eval Suite`, o eval roda antes do `finalizar 4`; o 4 continua exigindo assinatura humana. Se o eval der 2, sai 2.
3. **Limiar do gate principal (D2), com compatibilidade:** a conferência só acontece quando o DEFINE tem `## Eval Suite` **ou** o bloco traz `conferir_threshold: true`. Nesses casos, com `kind: eval`, exigir a linha `METRIC … <valor>` e comparar com `threshold`; sem a linha ⇒ exit 3 ("o comando não informou a métrica"). **Sem esse sinal, o comportamento é o de hoje**, com um aviso de uma linha sugerindo conferir o limiar. DEFINE antigo não muda de exit.
4. `--checar` chama `eval-lint.py` (não roda engine) e mapeia 1 → 5, 64 → 64.
5. `--print` não toca em nada da suíte além de mostrar que ela existe.
6. `SDD_EVAL=off` desliga a etapa 1, **com aviso no trace e linha `eval: off` no BUILD_REPORT**; o `report-lint --pendente` reprova essa linha, então a release não passa com o eval desligado.
7. Se algum dia dois exits precisarem ser combinados, a ordem é `64 > 2 > 5 > 4 > 3 > 0`: assinatura humana não fica abaixo de ruído de infra.
8. A frase do exit 4 usa uma variável de motivo (padrão do `CLARIFICAR_MOTIVO`, `verify-gate.sh:75,99-103`) para dizer "rótulo humano do eval", não "checklist do manual_fallback".

### 4.6 Juiz LLM calibrado: `eval-run.sh --calibrar`

<!-- codex: kappa vira aviso, acerto vira trava, mínimo de rótulos sobe e exige balanceamento -->
- Entrada: `sdd/evals/{F}/calibracao/rotulos.jsonl`, com **≥ 20** saídas reais e nota humana (`passa` / `não passa`), **≥ 5 de cada classe**.
- Roda o juiz sobre essas saídas e mede **acerto** (fração de concordância) e a matriz de confusão. O kappa de Cohen sai no recibo como **aviso**: com poucos rótulos ele é instável e não deve travar ninguém.
- Grava `calibracao/RECIBO_EVAL-nnn.md` com acerto, matriz, modelo do juiz, hash da rubrica e data.
- Regra: o eval só usa o juiz com recibo do **mesmo hash de rubrica** e acerto ≥ `eval.juiz_acerto_min` (padrão 0,8). Rubrica mudou ⇒ recibo vencido ⇒ exit 3.
- O prompt do juiz pede raciocínio antes da nota, saída estruturada (`{"passa": bool, "nota": n, "motivo": "…"}`) e aceita `"incerto"`, que conta como reprovação e é listado à parte.

### 4.7 Antes e depois

<!-- codex: separa dentes (gate-baseline reusado) de melhora (eval-run --base); sai o script eval-baseline.sh -->
Dois movimentos, com ferramentas diferentes:

- **Dentes:** `gate-baseline.sh <DEFINE> --sobrepor sdd/evals/{F}` prova que a suíte fica VERMELHA na base. Funciona sem código novo: o `eval-run.sh --gate` imprime o veredito, e o `gate-baseline.sh:16-18` aceita o 🔴 do runner quando o comando declara VERMELHO.
- **Melhora:** `eval-run.sh --base origin/<default_branch>` roda a mesma suíte na cópia isolada e grava `sdd/reports/evidence/{F}/BASELINE-eval.log` com a métrica de antes e de depois por `EVAL-nnn`.
  - `tipo: regressao`: depois não pode ficar abaixo de antes menos `eval.tolerancia_regressao` (padrão 0,02) ⇒ exit 2;
  - `tipo: capacidade`: só registra a diferença.

No BUILD_REPORT, a coluna `Antes` da seção `## Evals` cita o `BASELINE-eval.log` entre crases, ou `N.A. (comportamento novo)`.

### 4.8 Gatilho por mudança: `eval-run.sh --gatilho`

<!-- codex: gatilho por hash de conteúdo em vez de SHA do commit; nome certo da coluna do DESIGN -->
Fecha D7. Roda na Fase 0 da `sdd-release` e pode rodar no CI. Não chama engine.

1. Lista os arquivos do diff contra a base.
2. Marca "comportamento de LLM mudou" quando o diff toca:
   - um arquivo que o `prompt-drift-scan.sh` classifica como prompt (reuso direto);
   - uma linha que casa com `eval.modelo_pattern` do config (opcional; vazio ⇒ gatilho só por prompt e casos);
   - uma rubrica ou um arquivo de casos.
3. Liga cada arquivo ao `EVAL-nnn` pela coluna **`Arquivo de destino`** do inventário do DESIGN (`LLM_PROMPTS_DESIGN.md:34`) — no BUILD_REPORT a coluna chama `Arquivo` (`LLM_PROMPTS_BUILD_REPORT.md:19`).
4. Calcula `eval_sha256` = hash do conteúdo de (arquivos de prompt ligados + casos + rubrica + modelo declarado). Exige um `resumo.json` com o mesmo `eval_sha256`. Assim, commit de papel ou mudança só de documentação **não** obriga rerodar eval; mudança de prompt obriga. Sem rodada válida ⇒ exit 2 com a lista do que rodar.

### 4.9 Depois da publicação

<!-- codex: promoção deixa de ser automática e entra no bloco do OK que já existe; _regressao sai da s1–s4 -->
Dois movimentos, por acréscimo, no commit de papel que a `sdd-release` já faz depois do deploy:

- **Promoção (proposta, não automática):** eval `tipo: capacidade` com pass^k ≥ 0,95 nas duas últimas rodadas aparece no bloco do OK como sugestão: "virar trava de regressão?". A pessoa decide no mesmo OK; a decisão fica registrada no relatório. Sem pasta `_regressao` automática nesta frente: eval promovido continua na suíte da feature, com `tipo: regressao`.
- **Falha real vira caso:** o modo incidente da `sdd-seguranca`, a `sdd-iterate` e o lote da curadoria ganham a pergunta "isto vira caso de eval?". Sim ⇒ linha nova em `cases.jsonl` com `origem: incidente-<data>`, anonimizada pela `sdd-higiene-dado` antes de gravar.

### 4.10 Eval das skills do próprio pacote: `sdd/bin/skill-eval.sh`

<!-- codex: disparo por proxy observável, cópia isolada obrigatória, version bump, negativos quase iguais, esquema conferido no CI por lint -->
Fecha D8, no formato do guia da OpenAI para skills:

- **Esquema:** estende `evals/cases.json` (`id`, `type`, `input`, `expected`) com `checks` (determinísticos) e `rubrica` (qualitativo). **`should_trigger` não é campo novo**: deriva de `type` (`negative_control` ⇒ não deve disparar), para não ter duas fontes de verdade. Os casos atuais continuam válidos; `expected` vira rubrica. Toda mudança no arquivo **sobe `version`** junto com a skill, senão o `check_versions` reprova (`tests/test_check_versions.py:96-99`).
- **Disparo:** roda cada `input` sem citar a skill pelo nome. O sinal de disparo é **observável**: a linha de identificação da skill na saída, que os casos já esperam (`sdd-higiene-dado/evals/cases.json:9`), mais os efeitos em arquivo. Evento interno de "skill carregada" é sinal opcional e nunca o único — não há garantia de que os dois engines o exponham (**não verificado**). Mede acerto dos positivos e falso positivo dos negativos.
- **Negativos quase iguais:** além dos controles já existentes, cada skill tem ≥ 2 pedidos parecidos com o positivo mas que **não** devem disparar (ex.: "como funciona esse alarme?" × "instala o alarme").
- **Comportamento:** confere os comandos esperados, os arquivos criados e `git status --porcelain` limpo fora do esperado. O qualitativo vai a rubrica com saída estruturada.
- **Isolamento obrigatório:** cada cenário roda em **cópia isolada** do projeto, sem credenciais, nunca no worktree de quem usa. Os cenários atuais pedem instalação de hook e `--no-verify` (`cases.json:12-13,52`): rodar isso na pasta real seria dano.
- **Em mais de um agente:** `--engine claude,codex`; relatório por engine.
- **Onde roda:** sob demanda e no fluxo de versão nova de uma skill. **Não** roda no CI padrão (custa engine). O CI confere o esquema dos casos pelo lint (`skill-lint.py` ou `skill-eval.sh --seco`), sem chamar ninguém.
- **Mínimo para publicar skill nova ou com versão maior:** 10 prompts de disparo (≥ 2 negativos) e 3 cenários, com relatório em `.agents/skills/<skill>/evals/relatorios/`.

<!-- codex: seção nova com os cortes de complexidade pedidos pelo público do pacote -->
### 4.11 O que fica de fora desta frente

- `pass@k` fora do disparo de skill; três métricas ao mesmo tempo confundem quem está começando.
- Kappa como trava, `trace` como avaliador, pasta `_regressao` automática, casos `reservado` e `modelo_pattern` ligado por padrão.
- Promptfoo e qualquer eval hospedado.
- Rodadas em paralelo: custo e ruído não se pagam agora.

Cada item desses pode voltar em frente própria, com um caso real que o peça.

---

## 5. Esquemas

### 5.1 `sdd/config.yaml` (novos slots, todos com padrão; leitura por `slot.sh`)

<!-- codex: runs_no_git corrigido, acerto no lugar de concordância, perfil e timeouts novos -->
```yaml
eval:
  perfil: aluno               # aluno | pacote (mínimos e trials do §4.2)
  custo_max_usd: 5
  trials_padrao: 3
  timeout_caso_s: 120
  juiz_acerto_min: 0.8
  tolerancia_regressao: 0.02
  exigir_suite: false         # true antecipa a trava de "LLM Prompts: true sem suíte"
  modelo_pattern: ""          # regex do slug de modelo; vazio ⇒ gatilho só por prompt e casos
  runs_no_git: true           # transcrições fora do git por padrão; liberação por suíte
```

### 5.2 Uma linha de `cases.jsonl`

<!-- codex: campo referencia (solução de referência) e reserva saem do núcleo; referência entra para o --smoke-caso -->
```json
{"id": "C-007", "eval": ["EVAL-001"], "tipo": "positivo",
 "entrada": {"texto": "PIX RECEBIDO JOAO 1.250,00"},
 "esperado": {"categoria": "receita_servico"},
 "referencia": {"categoria": "receita_servico"},
 "checks": [{"avaliador": "schema", "arquivo": "schemas/saida.json"},
            {"avaliador": "codigo", "funcao": "checks.py:categoria_igual"}],
 "fixtures": [], "origem": "amostra-brainstorm", "anonimizado": true}
```

`tipo`: `positivo` | `controle_negativo` | `borda` | `adversarial`. A função de `codigo` tem a assinatura `def nome(saida: dict, caso: dict) -> tuple[bool, str]`, sem rede e com timeout de 2 minutos.

<!-- codex: meta-eval — o avaliador também precisa de dentes, no espírito do gate-baseline e do sabotagem.sh -->
**Dentes do avaliador.** Cada função de `checks.py` nasce com 2 testes: uma saída boa passa, uma saída ruim falha. Check que sempre passa é o mesmo defeito que o `gate-baseline.sh` combate no gate. Onde couber, usar o padrão do `sabotagem.sh` (`sdd-build/SKILL.md:264-267`) para provar que o check pega o defeito.

### 5.3 Linha do BUILD_REPORT (nova seção `## Evals`)

<!-- codex: caminho entre crases (PATH_RE do report-lint) e nota de que a tabela não é a de critérios -->
```markdown
| Eval | AT | Métrica | Antes | Depois | Limiar | Evidência | Transcrições lidas |
|---|---|---|---|---|---|---|---|
| EVAL-001 | AT-004 | pass^3 | 0.71 | 0.93 | >= 0.90 | `sdd/reports/evidence/F/EVAL-001.log` | 5 falhas lidas: … |
```

O caminho vai **entre crases**: o `report-lint.py` só reconhece assim (`:65`). Essa tabela não tem coluna Resultado/Status/Passou, então não é lida como tabela de critérios (`tabela_reconhecida`, `:542-553`) — a conferência dela é código novo, específico.

O `report-lint.py` passa a conferir: evidência abrível e não ignorada pelo git, `Depois` ≥ `Limiar`, `Antes` citando `BASELINE-eval.log` (ou `N.A. (comportamento novo)`) e a coluna de transcrições preenchida. Com `--pendente`: reprova `eval: PENDENTE`, `eval: off`, `capacidade_inicial: sim` abaixo do mínimo do perfil e a frase "o eval fica para antes da release".

---

## 6. Mudanças por fase (texto das skills, em `.agents/skills/` + `sdd-open.sh sync`)

| Skill | Mudança |
|---|---|
| `sdd-brainstorm` | Com sinal de LLM, coleta amostras e falhas conhecidas: viram os primeiros casos |
| `sdd-define` | Passo 8 ganha o 8b: `## Eval Suite` (ou linha `Eval` N.A.); grava `cases.jsonl`; roda `eval-lint`. O **gate composto** continua válido e passa a poder citar o eval |
| `sdd-design` | 5.5: "Eval mínimo pré-ship" passa a ser `EVAL-nnn` (ou `N.A. — motivo`); `design-lint.py` confere que o id existe no DEFINE (**exit 1**) |
| `sdd-prompt-builder` | Recebe os casos junto com o contrato |
| `sdd-loop-builder` | "Sem ground truth" deixa de ser saída aceita na release: vira `capacidade_inicial: sim` com o mínimo exigido antes de publicar |
| `sdd-build` | Novo passo 5b': `eval-run.sh`, `gate-baseline.sh --sobrepor`, `eval-run.sh --base`; leitura de transcrições; seção `## Evals` |
| `sdd-release` | Fase 0: `eval-run.sh --gatilho` e `report-lint --pendente` estendido; pós-deploy: promoção **proposta no OK** e realimentação |
| `sdd-iterate` | Mudança de requisito que mexe em prompt reabre o eval ligado |
| `sdd-drive` | Conta o eval como etapa; para no exit 4 (rótulo humano). Comportamento atual do script: **não verificado** |
| `sdd-seguranca` | Modo incidente pergunta "isto vira caso de eval?" |

---

## 7. Plano de fatias

<!-- codex: s1 passa a conter o executor v0; baseline de dentes reusa gate-baseline; scripts enxugados -->
| Fatia | Fecha | Entregáveis | Gate da fatia |
|---|---|---|---|
| **s1 — Corrente fechada** | D1, D2, D3, D4 | `## Eval Suite` no molde; parser do bloco em `lib/`; `eval-lint.py`; ligação no `design-lint.py`; `verify-gate.sh` com conferência **opt-in** do limiar e chamada do eval; `report-lint --pendente` estendido; **`eval-run.sh` v0** (só `engine: cmd`, 1 tentativa, avaliadores `codigo`/`contem`, `--gate` e `--seco`) | `python3 -m unittest tests/test_eval_lint.py tests/test_verify_gate_eval.py tests/test_report_lint_eval.py tests/test_eval_run_cmd.py` |
| **s2 — Executor completo** | D5, D6 | adaptadores, trials, isolamento, pass^k, avaliador `schema`; `--base`; `--smoke-caso`; dentes dos checks; seção `## Evals` | idem s1 + `tests/test_eval_run.py` com adaptador falso (`SDD_EVAL_ADAPTER=tests/fixtures/adapter_fake.sh`) |
| **s3 — Juiz e gatilho** | D7, D9 | `--calibrar`; avaliador `juiz`; `--gatilho`; slots `eval.*` | `tests/test_eval_calibrar.py`, `tests/test_eval_gatilho.py` |
| **s4 — Skills e ciclo de vida** | D8, §4.9 | `skill-eval.sh`; esquema estendido com `version` subido; promoção proposta e realimentação; rodada nas skills com casos | `tests/test_skill_eval.py` + `check_versions` verde + recibo humano de uma rodada real em Claude Code e Codex |

<!-- codex: ATs reescritos — exit certo do design-lint, opt-in do limiar, e os ATs de não regressão que faltavam -->
Critérios de aceite da s1 (em EARS), na ordem de execução:

- **AT-001** — *Where* o DEFINE é anterior à frente (sem `## Eval Suite`), *the* `verify-gate.sh` *shall* manter o exit de hoje — incluindo o DEFINE com `kind: eval` **sem** linha `METRIC` (teste com 3 DEFINEs reais do arquivo do pacote e 1 DEFINE sintético de `kind: eval`).
- **AT-002** — *When* o `EVAL-nnn` do DESIGN não existe no DEFINE, *the* `design-lint.py` *shall* sair **1** citando o id e a linha.
- **AT-003** — *When* o gate `kind: eval` tem `conferir_threshold: true` e imprime `METRIC … 0.79` com `threshold: ">= 0.80"`, *the* `verify-gate.sh` *shall* sair 2, mesmo com o comando saindo 0.
- **AT-004** — *When* esse mesmo gate não imprime `METRIC`, *the* `verify-gate.sh` *shall* sair 3; *and* sem `conferir_threshold` e sem `## Eval Suite`, *shall* sair como hoje, com aviso.
- **AT-005** — *When* o gate principal passa e o `eval-run.sh --gate` sai 2, *the* `verify-gate.sh` *shall* sair 2 e gravar **uma** linha de trace com o exit final, mais a linha `src: eval`.
- **AT-006** — *When* o BUILD_REPORT tem `eval: PENDENTE`, `eval: off` ou "o eval fica para antes da release", *the* `report-lint.py --pendente` *shall* sair 1 citando a linha.
- **AT-007** — *When* o DEFINE tem `LLM Prompts: true` sem `## Eval Suite`, *the* `verify-gate.sh --checar` *shall* avisar com `eval.exigir_suite: false` e sair 5 com `eval.exigir_suite: true`.
- **AT-008** — *When* o Technical Context tem `| **Eval** | N.A. — <motivo> |`, *the* `verify-gate.sh --checar` *shall* sair 0.
- **AT-009** — *When* o comando é `--print` ou `--checar`, *the* sistema *shall* **não** chamar engine nem o eval (teste com adaptador falso que registra chamadas: zero).
- **AT-010** — *When* `SDD_EVAL=off`, *the* `verify-gate.sh` *shall* pular o eval, avisar no trace e o relatório *shall* ficar reprovado no `--pendente`.
- **AT-011** — *Where* o `--strict` está ligado, *the* `verify-gate.sh` *shall* remapear só 3, 4 e 5 para 1 (2 e 64 intactos), inclusive nos exits vindos do eval.
- **AT-012** — *When* o bloco da suíte é inválido ou os casos estão fora do esquema, *the* `eval-lint.py` *shall* sair 64 e o `verify-gate.sh --checar` *shall* sair 64; violação de conteúdo sai 1 no lint e 5 no `--checar`.
- **AT-013** — *When* o eval passa, *the* `EVAL-nnn.log` *shall* começar com `$ <comando>`, terminar com `[exit=0]` e ser aceito pelo `report-lint.py` quando citado entre crases.
- **AT-014** — *Where* a suíte roda em teste do pacote, *the* sistema *shall* **não** abrir rede (adaptador falso com transcrições gravadas).

Cada teste da s1 nasce vermelho contra a base (`gate-baseline.sh`), como a regra do pacote já exige.

---

## 8. Restrições de implementação

- **Portabilidade:** bash 3.2 (macOS), Python 3.9 stdlib, Windows pelo Git Bash (`lib/python.sh`, F16/F16W2). Sem dependência nova. Sem array associativo e sem `${var,,}` na casca; limpeza das pastas temporárias com `trap`.
- **YAML:** subconjunto restrito, parser único em `lib/`, com testes próprios. Nada de PyYAML.
- **Rede nos testes:** nenhuma. Todo teste usa adaptador falso com transcrições em `tests/fixtures/eval/`.
- **Segredo e dado de cliente:** transcrições fora do git por padrão; `gate-shell-evidencia.sh` e a trava de segredo (F57) valem para `EVAL-nnn.log`; casos de incidente passam pela `sdd-higiene-dado`.
- **Custo:** `--seco` sempre disponível; teto por `eval.custo_max_usd`; trace registra tokens e custo (reuso do formato do `custo-feature.sh`).
- **Contrato de exit:** nenhum exit existente do `verify-gate.sh` muda de significado. A conferência de limiar é opt-in; o eval só acrescenta caminhos para 2, 3 e 4.
- **Compatibilidade:** DEFINE e DESIGN anteriores continuam passando (AT-001, AT-004, AT-007). O `design-lint` aceita `Eval mínimo pré-ship` em texto livre com **aviso** por um ciclo de versão; depois reprova.
- **Skills do pacote:** mexer em `evals/cases.json` sobe `version` junto com a skill; `check_versions` faz parte do gate da s4.
- **Arquivos gerados:** editar `.agents/skills/` e rodar `sdd-open.sh sync`; nunca editar `.claude/skills/`.

---

## 9. Decisões fechadas nesta revisão

<!-- codex: as quatro dúvidas respondidas; entram no corpo do DEFINE, sem marcador ativo (protocolo CLARIFY) -->
Estas respostas entram **no corpo** do DEFINE, com registro em `## Clarifications`. Nenhum marcador ativo fica no documento.

1. **O eval roda no CI do pacote?** Não. O CI roda `--seco` e os testes com adaptador falso; a rodada com engine é local, com a chave de quem roda. Motivo: custo por PR, segredo em runner de terceiro e instabilidade de rede. A release exige a evidência da rodada local.
2. **Transcrições podem ir para o git?** Só as de caso sintético, e por escolha da suíte. Padrão `runs_no_git: true`. As falhas lidas vão para a evidência como `.txt` anonimizado, porque são elas que provam a leitura. Dado de cliente nunca entra.
3. **O mínimo vale para o aluno?** Não com o mesmo número. Perfil `aluno`: 5 casos e 2 tentativas (3 e 2 no laço), com aviso dizendo o que se perde. Perfil `pacote`: o mínimo cheio. O perfil fica no config e aparece no relatório — quem lê sabe qual régua foi usada.
4. **Promptfoo entra?** Não nesta frente. Ele traria dependência fora do bash 3.2 + stdlib e um segundo formato de caso. Se um dia entrar, entra como adaptador opcional, sem virar requisito.

---

## 10. Riscos

| Risco | Mitigação |
|---|---|
| Custo de engine dispara com trials × casos × juiz | `--seco`, teto no config, `--sem-juiz` no CI, perfil aluno, pass^k só onde consistência importa |
| Sobreajuste do prompt aos casos | leitura das falhas, casos novos vindos de incidente, promoção só depois de duas rodadas |
| Juiz LLM vira carimbo | recibo atrelado ao hash da rubrica, ≥ 20 rótulos balanceados, provedor diferente, `incerto` conta como falha |
| Eval vira burocracia que o aluno pula | linha `Eval` N.A. com motivo, perfil aluno, lint que diz exatamente o que falta |
| **Caso quebrado culpa o agente** | `--smoke-caso` com solução de referência **antes** da rodada; caso que falha 100% é vermelho com aviso, nunca inconclusivo |
| **Avaliador que sempre passa** | 2 testes por check (bom passa, ruim falha); padrão do `sabotagem.sh` |
| **Frente antiga quebra no upgrade** | conferência de limiar opt-in, trava da suíte com um ciclo de aviso, AT-001/004/007 |
| **Skill eval estraga o projeto de quem usa** | cópia isolada, sem credenciais, nunca no worktree real |
| Dado de cliente em transcrição | runs fora do git, higiene antes de gravar caso de incidente, trava de segredo nos logs |
| Reexecução infinita no gatilho | `eval_sha256` por conteúdo: commit de papel não dispara eval |

---

## 11. Fontes

- Anthropic — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Anthropic — [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- Claude Docs — [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- Claude Docs — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- OpenAI — [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- OpenAI — [Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)
- OpenAI — [Trace grading](https://developers.openai.com/api/docs/guides/trace-grading) (fora desta frente)
- OpenAI — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

<!-- codex: referência aos Evals hospedados marcada como não verificada; a decisão local não depende dela -->
- OpenAI — *Graders* (referência citada na versão anterior deste plano; o desligamento dos Evals hospedados numa data específica **não foi verificado** e não sustenta nenhuma decisão aqui).

**Código do pacote consultado:** `verify-gate.sh`, `design-lint.py`, `report-lint.py`, `gate-baseline.sh`, `prompt-drift-scan.sh`, `eval-agree.sh`, `DEFINE_TEMPLATE.md`, `LLM_PROMPTS_DESIGN.md`, `LLM_PROMPTS_BUILD_REPORT.md`, `tests/test_check_versions.py`, `sdd-higiene-dado/evals/cases.json` e as skills `sdd-define`, `sdd-design`, `sdd-build`, `sdd-release`, `sdd-loop-builder`, em `origin/main` `365b4e9c`.
