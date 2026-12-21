# Revisão externa do plano de eval (v1) — kimi

> 21/12/2026. Revisor: kimi-k3.1-pro (Moonshot), via OpenRouter; a resposta parou no limite de tokens durante a Parte C. Entrada: o plano v1 (anexo plano-eval-v1) e trechos do origin/main 365b4e9c com número de linha; sem acesso ao repositório. Os achados foram consolidados e conferidos no §12 do anexo plano-eval-v3. Texto do revisor, sem edição.

### Parte A — Achados

| # | Severidade (crítico/alto/médio/baixo) | Seção do plano | Achado | Evidência (arquivo:linha em origin/main ou fonte) | Correção proposta |
|---|---|---|---|---|---|
| 1 | crítico | §7, AT-002 | O exit esperado está errado. O `design-lint.py` documenta exit **1** para violações, não 2. | `sdd/bin/design-lint.py:4-5` | Trocar o AT para exit 1 e testar também que a mensagem contém o `EVAL-nnn` e a linha. |
| 2 | crítico | §4.5, D2, AT-003/004 | Exigir `METRIC` em todo `kind: eval` quebra gates existentes. Hoje o limiar é embutido no comando e `threshold` é apenas informativo. Um gate antigo verde sem `METRIC` passaria a sair 3. | `verify-gate.sh:11,251,329-345`; `DEFINE_TEMPLATE.md:122`; `sdd-define/SKILL.md:225` | Não mudar o `kind: eval` legado. Conferir limiar somente na nova `Eval Suite`. Adicionar AT de não regressão para `kind: eval` sem `METRIC`. |
| 3 | alto | §4.3, §7 AT-001/007, §8 | A compatibilidade está mal resolvida. AT-001 reprova qualquer DEFINE antigo com `LLM Prompts: true` sem suíte, enquanto §8 promete que DEFINEs anteriores continuam passando. AT-007 cobre apenas `false` ou flag ausente. | Hoje não há exigência de Eval Suite em `verify-gate.sh:167-281`; AT-007 do plano | Criar migração explícita: DEFINEs do molde novo trazem marcador de versão; antigos com `LLM Prompts: true` recebem aviso por um ciclo. Testar os dois casos. |
| 4 | crítico | §7, s1 | A s1 não é uma fatia vertical executável. Ela chama `eval-run.sh --gate`, mas não lista claramente esse executor entre os entregáveis; os avaliadores necessários para calcular a nota só chegam na s2. | Plano §7, s1/s2; AT-005 | Entregar na s1 um executor mínimo real: `engine: cmd`, uma tentativa, `media`, avaliadores `codigo` e `contem`, evidência e exits. Recusar com 64 os recursos ainda não suportados. |
| 5 | alto | §4.5 | Rodar a suíte somente depois do gate principal verde deixa de fora features com `manual-ux`. Esse gate sempre termina em 4; nunca chega ao caminho verde. | `verify-gate.sh:283-288` | Com `Eval Suite`, rodar o eval também quando o gate principal for `manual-ux`. Eval verde preserva exit 4; eval vermelho ou inconclusivo prevalece. Sem suíte, manter o comportamento atual. |
| 6 | alto | §4.4 | Usar exit 4 para rótulo humano ausente muda o significado do contrato. Hoje 4 é específico de assinatura de `manual-ux`, inclusive na mensagem final. | `verify-gate.sh:31,98,283-288` | Rótulo humano pendente deve sair 3, com mensagem própria. Não acrescentar novos caminhos para exit 4. |
| 7 | alto | §4.4 e §10 | Transformar automaticamente 0% de acerto em exit 3 esconde regressão real. Um modelo pode simplesmente ter piorado. A documentação recomenda inspecionar tarefa e harness, não reclassificar todo zero como infraestrutura. | Contrato 2 × 3 em `verify-gate.sh:28-31`; Anthropic, *Demystifying evals for AI agents* | Execução válida abaixo do limiar, inclusive 0%, sai 2. Acrescentar aviso para inspecionar caso, solução de referência e harness. Exit 3 fica para falha comprovada de execução. |
| 8 | alto | §4.5 | `SDD_EVAL=off` permite que o gate principal termine verde sem eval, apenas com aviso no trace. Isso contraria o objetivo fail-closed e depende de a release lembrar de bloquear a exceção. | Objetivo §1; Default-FAIL em `report-lint.py:1-10` | Com suíte obrigatória, `SDD_EVAL=off` deve produzir exit 3 e mensagem visível. CI sem engine usa `--checar` ou `--seco`, não um falso verde. |
| 9 | crítico | §4.3, `alvo_cmd` | Interpolar `{entrada}` diretamente em comando de shell permite quebra de aspas e injeção por um caso adversarial. | Plano §4.3 e §5.2 | Usar `alvo_argv` com argumentos separados. Gravar a entrada em arquivo temporário e substituir apenas `{entrada_arquivo}`. Fixtures devem ficar confinadas à pasta da suíte. |
| 10 | crítico | §4.4 e §8 | “JSON Schema da saída” completo não é viável com Python 3.9 stdlib sem implementar um validador próprio. | Python 3.9 stdlib; restrição de nenhuma dependência nova no plano §8 | Definir e testar um subconjunto pequeno: `type`, `required`, `properties`, `items`, `enum`, `const` e `additionalProperties`. Recusar recursos fora dele com 64. |
| 11 | alto | §4.3 e §8 | O bloco YAML aninhado também exige parser. O `field` atual só lê escalares da primeira ocorrência e não serve para `eval_suite`. | `verify-gate.sh:240-251`; Python stdlib não inclui YAML | Usar fence `json` para a `Eval Suite` e `json` da stdlib, ou especificar um subconjunto YAML muito restrito. JSON reduz bastante o risco da s1. |
| 12 | alto | §4.4, §5.3 | Não está demonstrado que `EVAL-nnn.log`, `BASELINE-eval.log` e `resumo.json` sejam aceitos pela evidência atual. A documentação destaca `AT-nnn.log`, e o extrator de caminhos só reconhece `.log`, `.txt` e `.md`. | `report-lint.py:4-10,65,190-230`; `problema_do_log` não fornecido, portanto seu detalhe é **não verificado** | Estender explicitamente o parser e os testes para os novos nomes. A célula principal deve citar o `.log`; o JSON é evidência auxiliar. |
| 13 | alto | §4.4 e §5.1 | Número de chamadas não permite estimar USD de forma confiável. Faltam tokens, preços e eventual custo de assinatura. Também não está verificado que os adaptadores devolvam uso e custo. | Plano §4.4; apenas os nomes dos adaptadores foram fornecidos | Fazer o orçamento determinístico por `max_chamadas`. Registrar tokens e custo quando a engine os informar; caso contrário, gravar `desconhecido`. |
| 14 | médio | §2, D1 | O diagnóstico omite a saída já existente: gate composto por script, com um bloco por AT. O problema real é falta de eval estruturado, não impossibilidade de combinar teste e eval. | `.agents/skills/sdd-define/SKILL.md:243-247` | Reconhecer o gate composto e posicionar a `Eval Suite` como contrato próprio, com lint, métricas e evidência. |
| 15 | médio | §2, D6 | “Só vale para `test`/`cmd`” é impreciso. O baseline aceita vermelho declarado pelo runner ou marcador de asserção. A lacuna correta é que ele não compara métricas antes/depois e exige vermelho na base. | `gate-baseline.sh:2-3,16-24` | Reusar somente a cópia isolada e o `--sobrepor`. Criar contrato de exit próprio para o `eval-baseline.sh`. |
| 16 | baixo | §2, D4 | A exclusividade “`--pendente` só olha o avaliador” não fica provada pelos trechos. As linhas citadas tratam do avaliador, mas a implementação do modo CLI não foi fornecida. | `report-lint.py:504-538`; restante do modo **não verificado** | Escrever que não há conferência de eval nos trechos lidos e marcar o comportamento completo de `--pendente` como não verificado. |
| 17 | médio | §2, D8 | “Os testes só conferem a versão” e a pendência dos manifests extrapolam a evidência. O trecho mostra um teste de versão; não mostra toda a suíte nem os manifests. | `tests/test_check_versions.py:96-99`; lista de skills com `evals/` | Confirmar apenas: há dez skills com `evals/`, não há `skill-eval.sh` na lista de `sdd/bin/`, e o teste mostrado confere versão. Restante: **não verificado**. |
| 18 | baixo | §4.5 | A referência “linha ~334” não aponta para o `finalizar 0`. Ele está no ramo verde em 343-345. | `verify-gate.sh:343-345` | Corrigir a referência e incluir o ramo `manual-ux` no desenho. |
| 19 | médio | §4.8 | A coluna de ligação se chama `Arquivo de destino`, não `Arquivo`. O inventário também já tem `Provedor/Modelo`, útil para o gatilho de troca de modelo. | `LLM_PROMPTS_DESIGN.md:34-36` | Usar `Nome`, `Arquivo de destino` e `Provedor/Modelo` na ligação. |
| 20 | alto | §4.8 | Exigir apenas `meta.sha == SHA do diff` causa rerodagens desnecessárias após commits não relacionados e não prova que casos, rubrica e prompt são os mesmos. | Desenho interno do plano §4.8 | Guardar SHA para auditoria, mas aceitar evidência por hashes de conteúdo: suíte, casos, rubrica, alvo e arquivos declarados em `cobre`. |
| 21 | alto | §4.6 | O recibo fica válido apenas pelo hash da rubrica. Troca do modelo ou do prompt do juiz também pode invalidá-lo. Kappa e concordância, sozinhos, escondem falso positivo em amostra desequilibrada. | OpenAI, *Evaluation best practices*; Anthropic, *Demystifying evals for AI agents* | Vincular o recibo a rubrica, prompt do juiz, modelo e conjunto rotulado. Registrar concordância, falsos positivos, falsos negativos e kappa quando aplicável. |
| 22 | médio | §4.6 | Exigir outro fornecedor aumenta custo e configuração sem garantir independência ou qualidade. Calibração e inspeção dos erros são mais importantes. | Boas práticas OpenAI/Anthropic; público-alvo informado no plano | Tornar fornecedor diferente uma recomendação, não pré-requisito. Exigir recibo válido em todos os casos. |
| 23 | médio | §4.6 | O esquema do juiz é contraditório: `passa` é booleano, mas também receberia `"incerto"`. | Plano §4.6 | Usar `veredito: passa \| nao_passa \| incerto`, com nota e motivo separados. |
| 24 | médio | §4.7 e §6 | A tolerância de regressão de 0,02 não tem significado prático em suítes de 5 ou 10 casos com `pass^k`, cujos valores são discretos. Pequenas diferenças também não provam melhora. | Anthropic, *Demystifying evals for AI agents*; aritmética das métricas do plano | Comparação pareada nos mesmos casos, contagens brutas, tolerância padrão zero e aviso sobre resolução da amostra. |
| 25 | médio | §4.10 e §6 | `reservado: true` é usado antes de ser definido no esquema. Se ficar no mesmo arquivo entregue ao prompt-builder, a separação pode ser apenas nominal. | Plano §4.10, §5.2 e §6 | Definir o campo e garantir que o builder receba somente casos não reservados. O executor continua vendo todos. |
| 26 | alto | §4.10 | Converter automaticamente `expected` em rubrica e tratar os atuais `negative_control` como casos de não disparo é incorreto. Os exemplos mostrados são controles de comportamento depois que a skill já foi chamada. | `sdd-higiene-dado/evals/cases.json:15-35,56-60` | Separar `mode: trigger` de `mode: behavior`. Manter casos antigos válidos como comportamento; criar casos explícitos de `should_trigger`. |
| 27 | alto | §4.4 e §4.10 | Os comandos exatos de Claude/Codex e a capacidade dos adaptadores de fornecer eventos de carregamento de skill, ferramentas e arquivos são **não verificados**. Só foram fornecidos os nomes dos arquivos. | Lista de `sdd/bin/adapters/` | Não fixar essas CLIs no plano. Definir uma interface de capacidades; sem rastro suficiente, o executor sai 3. |
| 28 | médio | §5.3 | Reprovar a frase “o eval fica para antes da release” em qualquer lugar gera falso positivo em texto histórico ou citado. Além disso, o próprio fragmento atual precisa ser alterado na mesma fatia. | `LLM_PROMPTS_BUILD_REPORT.md:25-26` | Usar status estruturado `eval: PENDENTE (<motivo>)`. Atualizar o fragmento na s1 e dar um ciclo de aviso para relatórios antigos. |
| 29 | alto | §7 | Faltam ATs de não regressão para os pontos mais frágeis: `kind: eval` legado, `manual-ux`, `--strict`, `--print`, ausência de engine em `--checar`, evidência ignorada e relatórios sem `## Evals`. | `verify-gate.sh:27-38,253-281,283-288`; `report-lint.py:175-187,226-227` | Acrescentar ATs explícitos para esses casos antes de aceitar a s1. |
| 30 | médio | §4.2 e §8 | Ignorar `runs/` não basta: evidência versionada que também ficar ignorada será negada pelo `report-lint`. | `report-lint.py:175-187,217-227` | Ignorar somente `sdd/evals/**/runs/`; manter log e resumo copiados para `evidence/{F}/` rastreáveis e testar `git check-ignore`. |
| 31 | médio | §4.10 | `pass@k` para disparo pode aprovar uma skill que disparou apenas uma vez em três. Isso mede possibilidade, não consistência de produção. | Anthropic, *Demystifying evals for AI agents* | Usar taxa por tentativa para disparo e falso positivo, com limites separados. `pass@k` fica como diagnóstico. |
| 32 | baixo | §2, reuso; §3 | O `gabarito` da `sdd-nbc-review` e a data de desligamento dos Evals hospedados não foram verificados nos artefatos fornecidos. | Código do gabarito e páginas externas: **não verificado** | Não fazer o desenho depender do gabarito. Remover a data de desligamento; a decisão local já se justifica por custo, sigilo e reprodutibilidade. |

### Parte B — Veredito

O plano ainda **não está pronto para virar DEFINE**. A direção é boa, mas a s1 precisa virar uma fatia realmente executável e os contratos antigos de exit precisam ser preservados.  
Antes do Define, é necessário corrigir o `kind: eval` legado, `manual-ux`, o falso verde de `SDD_EVAL=off` e a classificação automática de 0% como inconclusivo.  
Também faltam fechar as decisões de implementação sem dependências: JSON em vez de YAML genérico, subconjunto de JSON Schema, entrada sem interpolação em shell e orçamento por chamadas.  
Com os ATs adicionais de não regressão e a migração dos DEFINEs antigos, a frente fica pronta para especificação.

### Parte C — Plano aprimorado

# Eval no SDD Open — documento técnico de implementação

> **Status:** proposta revisada, insumo para `/sdd-brainstorm` → `/sdd-define` de uma frente nova do SDD Open.
> **Base lida:** `origin/main` do sdd-open em `365b4e9c` (21/12/2026). Referências `arquivo:linha` valem para esse commit.
> **Escopo:** eval de prompt, de processo em laço e de skill de agente, do Define até depois da publicação.
> **Fora do escopo:** benchmark de modelo, eval hospedado em fornecedor, painel de observabilidade em produção.

<!-- codex: deixa explícito o limite da evidência disponível e evita transformar hipóteses sobre adaptadores em requisito. -->
> **Limite da leitura:** os trechos fornecidos não mostram o contrato interno dos adaptadores nem o `gabarito` da `sdd-nbc-review`. Esses pontos ficam como **não verificados** e precisam ser lidos antes das fatias que os usam.

---

<!-- codex: restringe o critério de sucesso aos DEFINEs novos e elimina a contradição com a migração dos antigos. -->
## 1. Objetivo

Hoje o SDD Open **planeja** o eval e não o **executa**. O objetivo é fechar a corrente, de modo que:

1. todo prompt de produção, laço ou skill novo nasça com casos e limiar, já no Define;
2. o eval rode mais de uma vez por caso quando a consistência importar, em ambiente limpo e com avaliador declarado;
3. o eval bloqueie build e release sem criar um falso verde;
4. troca de modelo, prompt, casos ou rubrica obrigue evidência compatível com o conteúdo atual;
5. falha real possa virar caso novo depois da publicação.

Critério de sucesso da frente: um DEFINE **novo**, com `LLM Prompts: true`, não chega à release sem um eval que:

- rodou contra o conteúdo atual;
- atingiu o limiar;
- deixou log e resumo abríveis em `sdd/reports/evidence/{F}/`;
- registrou a leitura de transcrições e saídas relevantes.

DEFINEs antigos seguem a migração de §8. `N.A.` não é atalho para manter um prompt de produção sem eval: nesse caso, o flag `LLM Prompts` precisa ser corrigido e justificado.

---

<!-- codex: corrige D1, D6 e D8 e marca como não verificado o que os trechos não provam. -->
## 2. Diagnóstico do estado atual

| # | Lacuna | Onde está | Efeito |
|---|---|---|---|
| D1 | O gate estruturado tem um único bloco. Já existe gate composto por script, mas não existe contrato próprio de suíte de eval. | `DEFINE_TEMPLATE.md:117`; `verify-gate.sh:240-245`; gate composto em `sdd-define/SKILL.md:243-247` | Teste e eval podem ser combinados à mão, mas ficam sem casos, métricas e evidência padronizados |
| D2 | O `threshold` do `kind: eval` atual é informativo | `verify-gate.sh:11,251,258`; `DEFINE_TEMPLATE.md:122` | O limiar escrito pode divergir do limiar embutido no comando |
| D3 | “Eval mínimo pré-ship” só precisa estar preenchido | `design-lint.py:44` e as conferências em `267-273` | O contrato pode citar um eval inexistente |
| D4 | O fragmento permite adiar o eval para antes da release | `LLM_PROMPTS_BUILD_REPORT.md:25-26`; pendência do avaliador em `report-lint.py:504-538` | A lacuna pode chegar à release sem status estruturado de eval. O comportamento completo de `--pendente` fora dessas linhas é **não verificado** |
| D5 | Não há repetição estruturada no gate nem no contrato | `verify-gate.sh`; exemplo “5 de 5” em `LLM_PROMPTS_DESIGN.md:60` | Modelo não determinístico pode passar por sorte |
| D6 | O baseline prova que uma asserção fica vermelha na base; não compara antes e depois numericamente | `gate-baseline.sh:2-3,16-24` | Não há regressão pareada de métrica de prompt |
| D7 | A varredura reconhece conteúdo que parece prompt, não troca de slug de modelo | `prompt-drift-scan.sh:12-21` | Mudança de modelo pode passar sem regressão de comportamento |
| D8 | Há dez skills com `evals/`, mas não há `skill-eval.sh` na lista de `sdd/bin/` | Lista de skills com `evals/`; `tests/test_check_versions.py:96-99` | Os casos não têm, nos trechos lidos, um executor comum. Afirmar que todos os testes só medem versão ou citar manifests é **não verificado** |
| D9 | `eval-agree.sh` mede concordância de auditores de revisão, não juiz de eval contra rótulo humano | `eval-agree.sh:1-7` | Não há, nos trechos lidos, recibo de calibração para juiz de eval |

O que deve ser **reusado, não refeito**:

- o contrato de exit do `verify-gate.sh` (0/2/3/4/5/64), inclusive o remapeamento de `--strict`;
- o trace JSONL em `sdd/traces/`;
- a regra “evidência abrível e não ignorada” do `report-lint.py`;
- o Default-FAIL do BUILD_REPORT;
- o avaliador em contexto fresco do passo 5d da `sdd-build`;
- a cópia isolada e o `--sobrepor` do `gate-baseline.sh`, sem reutilizar seu significado de exit;
- os adaptadores de `sdd/bin/adapters/`, **depois** de conferir sua interface real;
- o padrão de launcher bash com núcleo Python do `eval-agree.sh`.

O `gabarito` da `sdd-nbc-review` pode ser estudado como referência, mas não é dependência deste plano enquanto seu código não for lido.

---

<!-- codex: acrescenta limites estatísticos, distingue disparo de comportamento e remove a afirmação externa não verificada. -->
## 3. Princípios

| Princípio | Fonte | Decisão no Open |
|---|---|---|
| O eval nasce antes do código | OpenAI, *Evaluation best practices*; Anthropic, *Skill authoring best practices* | Os primeiros casos nascem no Define |
| Começar pequeno, com falhas reais | Anthropic, *Demystifying evals for AI agents* | O mínimo é piso de utilidade, não prova estatística. A suíte cresce com falhas reais |
| Casos dos dois lados | Anthropic; OpenAI, *eval-skills* | Todo conjunto tem controle negativo. “Não deve disparar” é diferente de “disparou e deve recusar” |
| Repetir e medir consistência | Anthropic | `trials`, `media`, `pass@k` e `pass^k`. `pass@k` não prova consistência de produção |
| Ambiente limpo a cada tentativa | Anthropic | Cada tentativa usa pasta temporária nova |
| Avaliador por código primeiro; juiz calibrado | Anthropic; OpenAI | Ordem fixa de avaliadores e recibo de calibração |
| Julgar resultado, não estilo de transcrição | Anthropic | Caminho e ferramentas entram quando provam efeito ou regra de segurança, não como prosa esperada |
| Ler transcrições e saídas | Anthropic | O BUILD_REPORT registra quais casos foram lidos e o que se observou |
| Capacidade vira regressão | Anthropic | Comparação pareada nos mesmos casos, sem tratar ruído de amostra pequena como melhora |
| Rodar quando comportamento muda | Anthropic; OpenAI | Gatilho por conteúdo de prompt, modelo, casos e rubrica |
| Não depender de eval hospedado | Decisão de arquitetura | Bash 3.2, Python 3.9 stdlib e engine local pelos adaptadores. Nenhuma data de desligamento de serviço é necessária para justificar isto |

---

## 4. Arquitetura proposta

<!-- codex: torna explícita a ordem da release e evita execução concorrente ou dupla do mesmo eval. -->
### 4.1 Visão geral

```text
DEFINE ── ## Eval Suite (json) ── eval-lint.py
   │              │
   │              └─► sdd/evals/{F}/cases.jsonl
   ▼
DESIGN ── Eval mínimo pré-ship = EVAL-nnn ── design-lint.py
   ▼
BUILD ── eval-run.sh ──► transcrições e notas em runs/<id>/
   │          ├────────► evidence/{F}/EVAL-nnn.log + resumo.json
   │          └─ eval-baseline.sh, a partir da s2
   ▼
verify-gate.sh ── gate principal + Eval Suite ── trace e exit combinados
   ▼
RELEASE ── verify-gate primeiro; eval-trigger depois, sem paralelo entre os dois
   │       report-lint --pendente reprova eval pendente
   ▼
PÓS-DEPLOY ── sugere promoção a regressão · falha real pode virar caso novo
```

O `eval-trigger.sh` não chama engine. Na release, ele aproveita a evidência produzida pelo gate da mesma feature e verifica também as suítes de regressão adicionais atingidas pelo diff.

<!-- codex: reduz mínimos para o público iniciante, melhora a evidência e separa transcrição bruta de prova versionada. -->
### 4.2 Artefato: a pasta da suíte

```text
sdd/evals/{F}/
  cases.jsonl
  rubricas/
  calibracao/
  runs/<AAAAMMDD-HHMMSS>-<id>/
    meta.json
    <caso>.<t>.transcript.jsonl
    <caso>.<t>.saida.*
    notas.jsonl
    resumo.json
```

`meta.json` registra:

- SHA do commit, quando houver;
- hash da suíte, dos casos, da rubrica e dos arquivos de alvo;
- engine, modelo e versão do adaptador;
- `trials` e semente, somente quando a engine realmente aceitar semente;
- duração, chamadas, tokens e custo informado pela engine, ou `desconhecido`.

`sdd/evals/**/runs/` fica fora do git por padrão. A evidência versionada é:

- `sdd/reports/evidence/{F}/EVAL-nnn.log`;
- `sdd/reports/evidence/{F}/EVAL-nnn.resumo.json`.

Esses dois arquivos não podem ser ignorados pelo git. O log traz resumo e saídas necessárias à conferência, sem copiar transcrições inteiras por padrão.

Mínimos por tipo:

| Tipo | Mínimo bloqueante | Meta recomendada | Controles negativos | `trials` padrão | Métrica inicial |
|---|---:|---:|---:|---:|---|
| `one-shot` | 5 | 10 a 20 | ≥ 1 | 3 | `media`; `pass^k` quando consistência for requisito |
| `loop` | 3 tarefas ponta a ponta | 5 ou mais | ≥ 1 | 3 | `media` ou `pass^k`, declarado |
| `ferramenta` | 5, incluindo argumento inválido | 10 ou mais | ≥ 2 | 3 | `media` ou `pass^k` |
| skill do pacote | 10 prompts de disparo + 3 cenários | 20 disparos e mais cenários de borda | ≥ 2 `should_trigger=false` | 3 | taxa por tentativa para disparo; `pass^k` para comportamento |

Com poucos casos, `pass^k` tem poucos valores possíveis. Por exemplo, cinco casos produzem passos de 0,20. O lint deve mostrar essa resolução e deixar o autor escolher `media` ou aumentar a amostra. Não se arredonda a nota para atravessar o limiar.

`capacidade_inicial: sim` indica apenas que a suíte está abaixo da **meta recomendada**. Nunca dispensa o mínimo bloqueante nem a evidência na release.

Sem ground truth real, o laço usa casos sintéticos e verificações de contrato, com a limitação registrada. Se não houver nenhum oráculo objetivo, a avaliação humana precisa ser concluída antes da release; o texto “sem ground truth” deixa de ser uma dispensa automática.

<!-- codex: troca YAML por JSON para cumprir a restrição stdlib e elimina interpolação insegura da entrada. -->
### 4.3 O bloco `## Eval Suite` no DEFINE

Fica ao lado do `## Verify Gate`, sem alterar o contrato de um bloco principal:

````markdown
## Eval Suite

```json
{
  "eval_suite": {
    "versao": 1,
    "casos": "sdd/evals/{F}/cases.jsonl",
    "engine": "cmd",
    "alvo_argv": [
      "python3", "-B", "scripts/classificar.py",
      "--entrada", "{entrada_arquivo}"
    ],
    "evals": [
      {
        "id": "EVAL-001",
        "at": "AT-004",
        "prompt": "classificador_extrato",
        "tipo": "capacidade",
        "avaliadores": ["codigo"],
        "trials": 3,
        "metric": "pass^k",
        "threshold": ">= 0.90"
      }
    ]
  }
}
```
````

Para engine de agente, `engine` nomeia um adaptador. Para `engine: cmd`, usa-se `alvo_argv`, uma lista de argumentos. O executor grava `entrada` em JSON num arquivo temporário e substitui `{entrada_arquivo}` somente como argumento inteiro. Não há interpolação do texto do caso em comando de shell.

Regras do novo `sdd/bin/eval-lint.py`:

- ids de eval são únicos e cada um cita um `AT-nnn` existente;
- `prompt` corresponde ao nome de uma linha `one-shot` ou `loop` do inventário;
- `threshold` usa decimal e um de `>=`, `>`, `<=`, `<`, `==`;
- `metric` e `trials` são compatíveis com a fatia implementada;
- o arquivo de casos existe, segue §5.2 e cumpre os mínimos;
- fixtures e caminhos de checks não escapam da pasta permitida;
- `juiz` exige rubrica e recibo válido, a partir da s3;
- fornecedor diferente para o juiz é recomendado, não obrigatório;
- recursos ainda não implementados na fatia são recusados com exit 64 e mensagem específica, nunca ignorados.

No molde novo, o Technical Context recebe `| **Eval** | v1 | … |` quando `LLM Prompts: true`. Esse marcador distingue o contrato novo dos DEFINEs antigos:

- molde novo, `LLM Prompts: true`, sem `## Eval Suite` ⇒ exit 5;
- molde novo, `Eval: N.A.` com `LLM Prompts: true` ⇒ exit 5 por contrato inconsistente;
- DEFINE antigo sem a linha `Eval` ⇒ aviso de migração durante um ciclo, sem mudar o exit antigo.

`--checar` faz todas essas leituras sem chamar engine e sem executar `alvo_argv`.

<!-- codex: define um executor implementável, corrige exits e substitui teto em dólar por orçamento verificável. -->
### 4.4 O executor: `sdd/bin/eval-run.sh`

Bash 3.2 na casca e núcleo em Python 3.9 stdlib. Temporários, subprocessos, timeouts e JSON ficam no Python para reduzir diferenças do Git Bash.

```text
eval-run.sh <DEFINE.md> [--eval EVAL-nnn]… [--trials N]
            [--gate] [--base <ref>] [--sem-juiz] [--seco]
            [--max-chamadas N]
```

- `--gate`: usado pelo `verify-gate.sh`; nunca faz pergunta interativa;
- `--base`: usado pelo baseline em cópia isolada;
- `--sem-juiz`: não chama juiz LLM; eval que depende dele sai 3;
- `--seco`: valida tudo, mostra chamadas previstas e não chama engine;
- `--max-chamadas`: substitui o teto do config naquela execução.

Passos por `EVAL-nnn`:

1. Lê suíte e casos e faz preflight de comando, adaptador, schema e fixtures.
2. Para cada caso e tentativa, cria pasta nova, copia somente fixtures declaradas e grava a entrada em arquivo.
3. Executa o alvo com `subprocess` por lista de argumentos ou pelo adaptador. Não afirma sandbox de segurança: o isolamento aqui separa estado entre tentativas.
4. Aplica avaliadores na ordem fixa:
   `schema` → `codigo` → `contem` → `juiz` → `humano`.
5. Um caso passa numa tentativa somente quando todos os avaliadores declarados passam.
6. Calcula por eval:
   - `media`: tentativas verdes ÷ tentativas totais;
   - `pass@k`: média dos casos com pelo menos uma tentativa verde;
   - `pass^k`: média dos casos com todas as tentativas verdes.
7. Grava contagens brutas por caso, notas por avaliador, resumo, log de evidência e trace.
8. Compara com `decimal.Decimal`, sem arredondamento.

O avaliador `schema` implementa somente este subconjunto: `type`, `required`, `properties`, `items`, `enum`, `const` e `additionalProperties`. Palavras-chave fora dele são erro 64.

A função de `codigo` é código confiável do próprio projeto. Tem timeout, pasta temporária e ambiente reduzido, mas o plano não promete impedir rede ou código malicioso sem um sandbox externo.

O avaliador `humano`, quando chegar na s3, trabalha em duas etapas: primeiro o executor gera um arquivo de saídas para rotular; se faltar rótulo, sai 3 sem repetir chamadas de engine; depois lê os rótulos e conclui a nota.

Contrato de exit do `eval-run.sh`:

| Exit | Quando |
|---|---|
| 0 | Todos os evals pedidos atingiram o limiar |
| 2 | A execução foi válida, mas algum eval ficou abaixo do limiar, inclusive com 0% |
| 3 | Engine ou chave ausente, adaptador sem capacidade necessária, juiz sem recibo, rótulo humano pendente ou orçamento que exige decisão |
| 64 | Suíte, casos, rubrica, check ou uso inválidos |

Um caso com 0% recebe aviso: “confira caso, referência e harness antes de corrigir o agente”. Isso não muda o exit 2 de uma execução válida.

`--seco` estima chamadas como casos × trials × chamadas do alvo e dos juizes. Não promete valor em dólares. Acima de `eval.max_chamadas`, uma execução local pode pedir OK; com `--gate`, sai 3 e informa o comando para rever o orçamento.

<!-- codex: preserva kind eval e manual-ux antigos e torna o desligamento fail-closed. -->
### 4.5 Integração com o `verify-gate.sh`

1. `--checar` chama `eval-lint.py` antes da mensagem verde, sem engine e sem trace novo.
2. Gate principal em 2, 3, 5 ou 64: preserva o exit e não roda a suíte.
3. Gate principal em 0: roda `eval-run.sh --gate`. Eval em 0 preserva 0; eval diferente de 0 fornece o exit final.
4. Gate principal `manual-ux`: com `Eval Suite`, roda o eval. Eval verde preserva exit 4; eval 2, 3 ou 64 prevalece. Sem suíte, mantém exatamente o comportamento atual.
5. `--strict` continua remapeando somente 3/4/5 para 1.
6. O ponto de integração do ramo verde é `verify-gate.sh:343-345`; o ramo humano está em `283-288`.

O `kind: eval` atual permanece compatível:

- `threshold` continua informativo nele;
- não passa a exigir linha `METRIC`;
- a documentação recomenda migrar para `Eval Suite`, sem mudar o exit durante a migração.

A conferência efetiva de D2 acontece na `Eval Suite`, onde o executor é dono da métrica e do limiar.

`SDD_EVAL=off`, numa execução com suíte obrigatória, produz exit 3 e mensagem visível, além do trace. Nunca produz verde. CI sem credencial roda `--checar`, `--seco` e testes com adaptador falso.

<!-- codex: amplia invalidação do recibo, mede erros de calibração e corrige o esquema do veredito. -->
### 4.6 Juiz LLM calibrado: `sdd/bin/eval-calibrar.sh`

Entrada: `sdd/evals/{F}/calibracao/rotulos.jsonl`, com saídas reais ou representativas e rótulo humano. A amostra inicial tem 10 a 20 saídas, incluindo aprovadas, reprovadas, bordas e falhas conhecidas. Esse tamanho é ponto de partida, não garantia de qualidade.

O script:

- roda o juiz sobre as mesmas saídas;
- grava concordância, falsos positivos, falsos negativos e casos incertos;
- calcula kappa de Cohen quando houver variedade suficiente de rótulos;
- lista todos os casos em que juiz e humano divergiram;
- grava `RECIBO_EVAL-nnn.md`.

O recibo contém hashes de:

- rubrica;
- prompt do juiz;
- conjunto de rótulos;
- identidade do modelo e parâmetros relevantes do juiz.

Mudança em qualquer um desses itens vence o recibo. O eval só usa juiz com concordância mínima configurada e revisão das divergências registrada.

Saída estruturada do juiz:

```json
{
  "veredito": "passa",
  "nota": 1.0,
  "motivo": "..."
}
```

`veredito` é `passa`, `nao_passa` ou `incerto`. O motivo vem antes da conclusão no prompt solicitado ao juiz. `incerto` não conta como aprovação e aparece em contagem separada para revisão humana.

Usar outro fornecedor entre alvo e juiz é recomendado quando já estiver configurado. Não é pré-requisito; calibração válida é.

<!-- codex: separa o contrato do baseline de teste e evita tolerância sem significado em amostra pequena. -->
### 4.7 Antes e depois: `sdd/bin/eval-baseline.sh`

O script reutiliza a cópia isolada e o mecanismo de sobreposição do `gate-baseline.sh`, mas tem contrato próprio:

- leva suíte, casos e fixtures para a cópia da base;
- roda os mesmos casos antes e depois;
- grava métricas e contagens pareadas em `BASELINE-eval.log`;
- não exige vermelho na base.

Regras:

- `tipo: regressao`: o depois não pode ficar abaixo do antes além da tolerância declarada;
- tolerância padrão: zero;
- `tipo: capacidade`: a diferença é apenas registrada;
- alvo inexistente na base: `N.A. (comportamento novo)` para capacidade; inconclusivo para regressão que prometia preservar comportamento;
- falha de harness na base não vira prova de melhora.

O relatório mostra casos e tentativas junto das porcentagens. Uma diferença pequena numa amostra pequena não deve ser descrita como melhora comprovada.

<!-- codex: usa as colunas reais do DESIGN e liga a evidência ao conteúdo, não apenas ao SHA. -->
### 4.8 Gatilho por mudança: `sdd/bin/eval-trigger.sh`

Roda depois do Verify Gate na Fase 0 da release e pode rodar no CI. Não chama engine.

Marca mudança de comportamento quando o diff toca:

- arquivo classificado como prompt pelo `prompt-drift-scan.sh`;
- linha de modelo que casa com `eval.modelo_pattern`;
- coluna `Provedor/Modelo` ou `Arquivo de destino` do inventário;
- casos, rubrica ou prompt do juiz;
- arquivo declarado em `cobre` por uma suíte de regressão;
- descrição ou instruções de skill, para os evals de skill da s4.

A ligação usa `Nome` e `Arquivo de destino` do inventário do DESIGN, além dos `cobre` declarados.

Para cada eval atingido, exige evidência cujos hashes de suíte e de alvo correspondam ao conteúdo atual. `meta.sha` fica como auditoria, mas um commit novo não obriga rerodar se todo o conteúdo relevante continuar igual.

Evidência ausente ou vencida ⇒ exit 2 com a lista de comandos a rodar. Na release, essa verificação é sequencial ao gate para não ler um resumo enquanto ele ainda está sendo gravado.

<!-- codex: evita promoção automática e duplicação silenciosa de suítes. -->
### 4.9 Depois da publicação

Dois movimentos, ambos por acréscimo:

- **Sugestão de promoção:** eval de capacidade estável em duas rodadas gera uma sugestão de regressão. A suíte de longo prazo referencia os casos existentes, em vez de copiá-los. A mudança entra no commit de papel somente se for aceita no fluxo já existente; não é uma alteração silenciosa.
- **Falha real vira caso:** `sdd-seguranca`, `sdd-iterate` e a curadoria podem perguntar “isto vira caso de eval?”. O sim acrescenta uma linha com `origem: incidente-<data>`, depois de anonimização e higiene.

Casos reservados continuam fora do material entregue ao prompt-builder.

<!-- codex: separa trigger de behavior, preserva os casos atuais e não pressupõe capacidades não verificadas dos adaptadores. -->
### 4.10 Eval das skills do pacote: `sdd/bin/skill-eval.sh`

O esquema ganha `schema_version`, separado de `version`. O campo `version` continua sujeito à conferência de versão já existente.

Cada caso declara:

- `mode: trigger` ou `mode: behavior`;
- `should_trigger`, obrigatório no modo `trigger`;
- `checks` determinísticos;
- `rubrica`, quando houver julgamento qualitativo.

Casos atuais com `id`, `type`, `input` e `expected` continuam válidos como casos de comportamento. `expected` não vira automaticamente check determinístico. Os atuais `negative_control` não viram `should_trigger=false`: muitos testam recusa depois do disparo.

**Disparo:**

- roda o prompt sem citar a skill pelo nome;
- inclui outras skills no ambiente para medir escolha errada;
- confere no rastro se a skill foi carregada;
- mede taxa de acerto por tentativa e falso positivo, com limites separados;
- usa casos reservados ao ajustar a descrição da skill;
- `pass@k` é apenas diagnóstico.

**Comportamento:**

- confere arquivos e efeitos finais;
- confere regras de segurança, como não instalar sem o sim;
- usa ordem de comandos somente quando ela é requisito;
- não exige prosa exata nem um caminho estilisticamente idêntico;
- compara com e sem skill quando se quer medir ganho, não apenas regressão.

**Mais de um agente:**

Cada engine roda separadamente e gera relatório próprio. O adaptador precisa declarar se fornece eventos de skill, ferramentas e arquivos. Sem rastro suficiente, o resultado é 3, nunca “passou”. As CLIs exatas de Claude e Codex não são fixadas antes da leitura dos adaptadores.

**Onde roda:**

- localmente e no fluxo de versão nova;
- no CI padrão somente `--seco`;
- mínimo para publicar: 10 prompts de disparo, com pelo menos 2 negativos, e 3 cenários de comportamento;
- relatórios em `.agents/skills/<skill>/evals/relatorios/`.

---

<!-- codex: troca o orçamento em dólar por chamadas e deixa a política de transcrições explícita. -->
