# Pesquisa: eval no desenvolvimento com agentes (Anthropic e OpenAI)

> 21/12/2026. Leitura das páginas abaixo para fundamentar o plano de eval do SDD Open (anexo plano-eval-v3).
> Resumo em português; as frases entre aspas são trechos curtos das fontes. A página "develop-tests" da Anthropic foi
> lida em parte (cerca de 40 mil de 170 mil caracteres).

## Fontes

- Anthropic — [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Anthropic — [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- Claude Docs — [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- Claude Docs — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- OpenAI — [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- OpenAI — [Agent evals](https://developers.openai.com/api/docs/guides/agent-evals)
- OpenAI — [Trace grading](https://developers.openai.com/api/docs/guides/trace-grading)
- OpenAI — [Graders (referência arquivada)](https://developers.openai.com/api/docs/guides/graders)
- OpenAI — [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)

## Quando o eval nasce e quando roda

- **Antes do código.** A OpenAI chama de "eval-driven development" ("Evaluate early and often") e lista como
  anti-padrão os "vibe-based evals", inclusive "waiting until you ship before implementing any evals". Para skills, a
  Anthropic manda criar as avaliações antes da documentação: rodar o agente sem a skill, escrever 3 cenários, medir o
  baseline, escrever o mínimo e iterar.
- **Começar pequeno, com falhas reais.** Anthropic: "20-50 simple tasks drawn from real failures is a great start" e
  "Evals get harder to build the longer you wait".
- **A cada mudança e troca de modelo.** Anthropic: pré-lançamento e em CI/CD, "running on each agent change and model
  upgrade". OpenAI: avaliação contínua, "run evals on every change".
- **Depois de publicar.** Falhas de produção viram casos (OpenAI: "Turn those failures into repeatable tests";
  OpenAI eval-skills: "Let real failures drive coverage"). A Anthropic sugere ler amostras de transcrições com
  regularidade.

## Como estruturar

- **Vocabulário (Anthropic):** tarefa (um teste), tentativa (uma execução), avaliador (julga um aspecto), transcrição
  (o registro completo), resultado (o estado final do ambiente), harness (o que roda tudo).
- **Avaliadores, em ordem de preferência:** por código ("Fast, Cheap, Objective, Reproducible", mas frágil); por modelo
  (flexível, "Non-deterministic", "Requires calibration"); humano (referência, caro).
- **Julgar o resultado, não o caminho** (Anthropic: "grade what the agent produced, not the path it took"), com crédito
  parcial quando cabe.
- **Casos dos dois lados:** "One-sided evals create one-sided optimization" (Anthropic). OpenAI eval-skills: pelo menos um
  caso `should_trigger=false` para pegar falso disparo.
- **Ambiente limpo por tentativa:** estado compartilhado entre tentativas infla a nota (Anthropic).
- **Caso quebrado:** 0% em muitas tentativas "is most often a signal of a broken task" (Anthropic): escreva uma solução de
  referência e confira o caso. É sinal para investigar, não motivo para aprovar.
- **Ler as transcrições:** "Read the transcripts!" (Anthropic); a nota só vale depois de ler as falhas.

## Métricas

- **pass@k:** pelo menos um acerto em k tentativas (capacidade). **pass^k:** acerto em todas as k (consistência).
  Exemplo da Anthropic: 75% por tentativa vira cerca de 42% em 3 seguidas.
- **Capacidade × regressão:** o eval de capacidade começa baixo; o de regressão fica perto de 100%. Capacidade que se
  estabiliza "gradua" para regressão. Saturação: "An eval at 100% tracks regressions but provides no signal for improvement".

## Juiz LLM

- Calibrar contra notas humanas antes de escalar (OpenAI: "Use human feedback to calibrate automated scoring").
- Vieses conhecidos: posição e tamanho da resposta. Preferir comparação em pares ou passa/não passa.
- Dar uma saída "não sei" ao juiz e julgar cada dimensão separadamente (Anthropic). Usar outro modelo como juiz é
  recomendação (Claude Docs).

## Agentes, ferramentas e skills

- **Agentes (OpenAI):** comece pelos rastros (trace grading) para achar problemas de fluxo: ferramenta certa, handoff,
  violação de instrução. Teste escolha de ferramenta, precisão dos argumentos e handoff.
- **Ferramentas (Anthropic):** tarefas tiradas de uso real, que pedem várias chamadas; verificadores não rígidos demais;
  conjunto separado para não sobreajustar; medir tempo, número de chamadas, tokens e erros.
- **Skills (OpenAI eval-skills):** defina o sucesso em 4 grupos (resultado, processo, estilo, eficiência); 10 a 20 prompts
  de disparo, explícitos, implícitos e de contexto, com controles negativos; grave a execução em JSONL
  (`codex exec --json`) e confira o rastro com código ("everything is deterministic and debuggable"); o qualitativo vai a
  uma rubrica com saída estruturada (`--output-schema`), que também roda no CI.
- **Skills (Anthropic):** "Evaluations are your source of truth for measuring Skill effectiveness"; não há executor
  embutido; teste em mais de um modelo; pelo menos três avaliações.

## Fornecedor e dependência

- A página de graders da OpenAI está marcada como referência arquivada e informa que os Evals hospedados foram
  desligados em 30/11/2026, com o Promptfoo indicado no lugar. Por isso o plano mantém o eval local e independente de
  fornecedor.

## O que isso mudou no SDD Open (resumo)

O eval nasce no Define; roda mais de uma vez por caso, em ambiente limpo; avaliadores por código primeiro e juiz só
calibrado; a falha real vira caso; a troca de modelo vence o recibo; e nada depende de serviço hospedado. O desenho
completo está no anexo plano-eval-v3.
