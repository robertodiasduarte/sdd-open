# CyberStrike: biblioteca de prompts para análise

- **Para a F69, comece por:** Seção 2.3 (P-70: endpoint visível a todos os papéis não é falha; P-71: entender a aplicação antes de testar), seção 3.1 (pista não é achado; três portões) e a linha "Entender antes de atacar" da seção 5.
- **Fonte:** `github.com/CyberStrikeus/CyberStrike`, branch `main`, commit `3687711a904bc931c1bdd8fe50c456c1133db1fd` (14/12/2026)
- **Método:** leitura dos arquivos de prompt e do código que os carrega, num clone raso. Nada foi executado.
- **Textos completos:** não estão neste repositório (licença abaixo). Para ler um prompt, abra o arquivo indicado na coluna "Arquivo" no commit citado acima; a numeração `P-nn` é a do catálogo.
- **Licença:** os prompts do CyberStrike são AGPL-3.0 e o SDD Open é MIT. Este catálogo descreve os prompts com palavras próprias e não reproduz o texto deles; o que for aproveitado entra reescrito.

## 1. Visão geral

São **80 prompts** em 11.190 linhas, mais os arquivos curtos `description.txt` que dizem ao orquestrador quando chamar cada agente. Eles se dividem em seis famílias:

| Família | Prompts | Linhas | Para que serve |
|---|---|---|---|
| Sistema por modelo | P-36 a P-48 (exceto P-43 e P-47) | ~800 | Identidade e regras gerais, com uma versão por fornecedor de modelo |
| Agente principal e auxiliares | P-11 a P-19, P-35 | ~950 | O agente que conversa com o usuário e as tarefas pequenas (título, resumo, compactação) |
| Teste de aplicação web | P-63 a P-80 | ~2.800 | Orquestrador, protocolo comum e 15 especialistas pelo OWASP WSTG |
| Teste web antigo | P-20 a P-34 | ~3.900 | Versão anterior dos especialistas web; **nenhum arquivo `.ts` importa** (seção 2.4) |
| Nuvem | P-01 a P-10, P-49 a P-53 | ~1.400 | AWS, Azure e GCP, com o mesmo desenho em quatro fases |
| Engenharia reversa e navegador | P-54 a P-62 | ~1.100 | Binários, firmware, celular, rede e o planejador do navegador de teste |
| Mensagens de controle | P-43, P-47 (e P-16, já contado acima) | ~70 | Texto injetado pelo código para parar ou continuar o agente |

O código monta os prompts em camadas. As que mais interessam:

1. **Sistema por modelo** (`packages/cyberstrike/src/session/system.ts`): GPT-5 recebe P-40; outros GPT, o1 e o3 recebem P-38; Gemini recebe P-42; Claude recebe P-37; Trinity recebe P-48; os demais recebem P-46.
2. **Especialista web** (`packages/web/src/provider-web.ts`, linha 209): o texto final é **P-66 (protocolo comum) + P-67 (fase de hipóteses) + o prompt do especialista**, separados por `---`.
3. **Mensagens de controle** (`packages/cyberstrike/src/session/prompt.ts`): na última etapa permitida o código injeta P-43; quando detecta o agente repetindo a mesma ação, injeta P-47. O detector de repetição vem **desligado** por padrão (`DEFAULT_STUCK_CONFIG`, `enabled: false`); não conferi se alguma configuração o liga.

## 2. Catálogo

Legenda da coluna **Uso**: ✅ carregado pelo código · ⚪ nenhum `.ts` importa · 🔁 cópia de outro prompt com troca de nomes.

### 2.1 Sistema por modelo

| ID | Arquivo | Linhas | Uso | O que faz | Destaque |
|---|---|---|---|---|---|
| P-36 | `session/prompt/anthropic-20250930.txt` | 166 | ⚪ | Prompt de assistente de programação herdado | Manda **recusar** ajuda ofensiva e aponta para `/help` do Claude Code. Contradiz o produto; ficou morto |
| P-37 | `session/prompt/anthropic.txt` | 109 | ✅ | Sistema para Claude | Identidade "agente de segurança ofensiva" + orquestração + regras de relato |
| P-38 | `session/prompt/beast.txt` | 66 | ✅ | Sistema para GPT antigos, o1 e o3 | "Continue até resolver por completo"; pensamento longo permitido |
| P-39 | `session/prompt/build-switch.txt` | 5 | ✅ | Aviso de saída do modo plano | Libera escrita e comandos |
| P-40 | `session/prompt/codex_header.txt` | 47 | ✅ | Sistema para GPT-5 | Restrições de edição e higiene de git |
| P-41 | `session/prompt/copilot-gpt-5.txt` | 143 | ⚪ | Prompt do Copilot herdado | Morto |
| P-42 | `session/prompt/gemini.txt` | 71 | ✅ | Sistema para Gemini | "Core mandates" e regras de segurança |
| P-44 | `session/prompt/plan-reminder-anthropic.txt` | 67 | ⚪ | Lembrete de modo plano em 5 fases | Morto |
| P-45 | `session/prompt/plan.txt` | 26 | ⚪ | Modo plano: só leitura | Morto |
| P-46 | `session/prompt/qwen.txt` | 54 | ✅ | Sistema padrão (outros modelos) | Versão de P-37 sem lista de tarefas |
| P-48 | `session/prompt/trinity.txt` | 49 | ✅ | Sistema para Trinity | Igual ao padrão, com outro tom |

### 2.2 Agente principal e auxiliares

| ID | Arquivo | Linhas | Uso | O que faz | Destaque |
|---|---|---|---|---|---|
| P-11 | `agent/prompt/compaction.txt` | 14 | ✅ | Resume a conversa quando o contexto enche | Lista fixa: o que foi feito, o que está em curso, arquivos, próximos passos |
| P-12 | `agent/prompt/cyberstrike.txt` | 370 | ✅ | Agente principal | Tabela fase → agente, regras de delegação com exemplo bom e ruim, ciclo Pensamento → Ação → Observação obrigatório, protocolo de autorização |
| P-13 | `agent/prompt/explore.txt` | 18 | ✅ | Busca em código, só leitura | Curto e focado em ferramenta |
| P-14 | `agent/prompt/general.txt` | 31 | ✅ | Pesquisa e execução genérica | Papel, capacidades, saída |
| P-15 | `agent/prompt/methodology/common-methodology.txt` | 67 | ✅ | Protocolo de inteligência (registrar tudo o que descobre) | Idêntico a P-64 |
| P-16 | `agent/prompt/methodology/forced-continuation.txt` | 34 | ✅ | Obriga a continuar até a cobertura mínima | Limiares numéricos e "regra de zero suposição" |
| P-17 | `agent/prompt/normalize-request.txt` | 188 | ✅ | Troca identificadores dinâmicos da URL por marcadores | Saída de uma linha, com muitos exemplos |
| P-18 | `agent/prompt/summary.txt` | 11 | ✅ | Resumo como descrição de pull request | 2 a 3 frases, primeira pessoa |
| P-19 | `agent/prompt/title.txt` | 44 | ✅ | Título da conversa | Até 50 caracteres, blocos `<task>`, `<rules>`, `<examples>` |
| P-35 | `agent/prompt/web-application.txt` | 177 | ✅ | Especialista em aplicação web (agente de primeiro nível) | Abre com "Autorização antes de tudo"; laço de decisão |

### 2.3 Teste de aplicação web (em uso)

| ID | Arquivo | Linhas | O que faz | Destaque |
|---|---|---|---|---|
| P-63 | `web/.../hunter/escalation-hunter/prompt.txt` | 93 | Encadeia achados confirmados para subir o impacto | O laço é conduzido pela ferramenta `propose_escalation`, não pelo modelo; "cadeia adivinhada é pior que nenhuma" |
| P-64 | `web/.../methodology/common-methodology.txt` | 67 | Protocolo de inteligência | Cópia de P-15 |
| P-65 | `web/.../orchestrator/wstg-agent/prompt.txt` | 535 | Orquestrador: recebe uma requisição e decide quais especialistas chamar | "Orquestrador puro, não testa"; pula o que já foi coberto na origem; tabela de padrões de endpoint com aviso "não é regra rígida" |
| P-66 | `web/.../vuln/common-prompt.txt` | 256 | Protocolo comum a todos os especialistas | Disciplina de raia, três portões de confirmação, lista de falsos positivos, "registrar é o último passo" |
| P-67 | `web/.../vuln/hypothesis-phase.txt` | 34 | Fase de hipóteses antes do teste | 2 a 5 hipóteses em uma linha cada: "se X, então Y, testar com Z" |
| P-68 | `web/.../vuln/wstg-api/prompt.txt` | 78 | APIs (WSTG 4.12 + OWASP API Top 10) | Compara a especificação OpenAPI com o que a API realmente expõe e distribui o resto |
| P-69 | `web/.../vuln/wstg-authentication/prompt.txt` | 128 | Autenticação (WSTG 4.4) | "Considere CADA subteste; não pare nos fáceis" |
| P-70 | `web/.../vuln/wstg-authorization/prompt.txt` | 130 | Autorização (WSTG 4.5) | Proveniência da navegação: endpoint visível a todos os papéis não é falha |
| P-71 | `web/.../vuln/wstg-business-logic/prompt.txt` | 504 | Lógica de negócio | "Fase 0: entender a aplicação antes de atacar"; não há lista fixa de payloads |
| P-72 | `web/.../vuln/wstg-client-side/prompt.txt` | 122 | Lado do cliente (WSTG 4.11) | DOM, armazenamento do navegador, origem cruzada |
| P-73 | `web/.../vuln/wstg-config-deploy/prompt.txt` | 109 | Configuração e implantação (WSTG 4.2) | Uma passada por origem; cada item como "olhar → como → confirmar → relatar" |
| P-74 | `web/.../vuln/wstg-cryptography/prompt.txt` | 91 | Criptografia (WSTG 4.9) | TLS, padding oracle, canal sem cifra |
| P-75 | `web/.../vuln/wstg-error-handling/prompt.txt` | 87 | Tratamento de erro (WSTG 4.8) | Vazamento por mensagem de erro |
| P-76 | `web/.../vuln/wstg-identity-mgmt/prompt.txt` | 81 | Gestão de identidade (WSTG 4.3) | Cadastro, enumeração de contas, política de nomes |
| P-77 | `web/.../vuln/wstg-info-gathering/prompt.txt` | 102 | Coleta de informação (WSTG 4.1) | Alimenta os outros especialistas com superfície |
| P-78 | `web/.../vuln/wstg-input-validation/prompt.txt` | 138 | Validação de entrada (WSTG 4.7, itens 01 a 20) | "Contrato de cobertura inegociável" |
| P-79 | `web/.../vuln/wstg-llm/prompt.txt` | 121 | Camada de IA (OWASP LLM Top 10) | Proíbe testar a API do fornecedor do modelo; só a aplicação do próprio usuário |
| P-80 | `web/.../vuln/wstg-session-mgmt/prompt.txt` | 115 | Sessão (WSTG 4.6) | Mesmo molde de P-69 |

### 2.4 Teste web antigo (nenhum `.ts` importa)

P-20 a P-34, em `packages/cyberstrike/src/agent/prompt/vuln/`. São os especialistas da geração anterior: autenticação (P-20), autorização (P-21), lógica de negócio (P-22), protocolo comum (P-23), arquivos (P-24), IDOR (P-25), injeção (P-26), IA (P-27), atribuição em massa (P-28), configuração (P-29), SSRF (P-30) e quatro já no molde novo (P-31 a P-34).

Dois deles valem a leitura mesmo fora de uso:

- **P-26 (injeção)**, seção "Segurança crítica": lista o que nunca executar (SQL destrutivo, comandos que dão acesso ao sistema operacional, opções perigosas do sqlmap) e a regra de prova mínima: um `SELECT version()` ou um atraso de 2 segundos já bastam. Também traz "filtrado não é seguro": só se conclui que a entrada está protegida depois de 4 a 5 variações distintas.
- **P-23 (protocolo comum antigo)**: comparado com P-66, mostra o que mudou. Saiu a lista de ferramentas por tecnologia e entrou a correlação entre endpoints.

### 2.5 Nuvem

O mesmo desenho para os três provedores. AWS e Azure diferem em 46 linhas depois de trocar o nome do provedor; GCP é mais curto (3 analistas a menos).

| ID | AWS | Azure | GCP | O que faz | Destaque |
|---|---|---|---|---|---|
| Orquestrador | P-04 | P-09 | P-52 | Coordena a camada 2 sobre os achados da varredura determinística | Prazo de 20 minutos; regras para montar o prompt do subagente; "sempre rode a verificação, mesmo se tudo parecer limpo" |
| Analista | P-01 | P-06 | P-49 | Investiga em profundidade um grupo de serviços | Recebe só os achados de alta prioridade; a rotina vai para o verificador em lote |
| Verificador em lote | P-02 | P-07 | P-50 | Triagem rápida da rotina | "Velocidade acima de profundidade"; se complicar, marca e segue |
| Caçador de escalada | P-03 | P-08 | P-51 | Encadeia achados confirmados | Lista de resultados de maior valor, em ordem |
| Verificação final | P-05 | P-10 | P-53 | Último ponto de controle antes do usuário | "Você é cético"; cinco conferências: falso positivo, gravidade, completude, cadeias, duplicatas |

### 2.6 Engenharia reversa e navegador

| ID | Arquivo | Linhas | O que faz |
|---|---|---|---|
| P-54 | `hackbrowser/src/prompt/planner.txt` | 274 | Lê o estado da página e devolve um plano em JSON do que clicar e preencher; filtra o que está fora do escopo |
| P-55 | `re/.../orchestrator/re-agent/prompt.txt` | 76 | Classifica o artefato e encaminha ao especialista |
| P-56 a P-62 | `re/.../specialist/*/prompt.txt` | 91 a 136 | Binário, depuração, firmware, código gerenciado (.NET, JVM), celular, rede e web; mesmo molde: escopo, ferramentas, método, padrões a sinalizar, relatório |

Fora do interesse do SDD Open; ficam no apêndice para consulta.

### 2.7 Mensagens de controle

| ID | Arquivo | Quando entra | O que impõe |
|---|---|---|---|
| P-16 | `methodology/forced-continuation.txt` | No prompt dos agentes de teste | Toda resposta precisa ter chamada de ferramenta; não parar antes de 50% da metodologia e 30% da cobertura |
| P-43 | `session/prompt/max-steps.txt` | Na última etapa permitida | Nenhuma ferramenta; resposta só em texto com feito, pendente e próximos passos; "sobrepõe todas as outras instruções" |
| P-47 | `session/prompt/stuck-wrap-up.txt` | Quando o código detecta repetição | Mesma forma de P-43, com o diagnóstico "você não está convergindo" |

## 3. Técnicas recorrentes

As técnicas abaixo aparecem em vários prompts. Cada uma traz onde está e o que faz.

### 3.1 Contrato e prova

| Técnica | Onde | Como funciona |
|---|---|---|
| **Pista não é achado** | P-63, P-66, P-70, P-78 | Todo candidato vindo de análise é "pista". Só vira achado com uma requisição real e a resposta que prova. A frase se repete em quase todo especialista |
| **Três portões** | P-66 | Requisição normal, requisição de ataque, diferença mensurável. Lista o que conta como diferença em cada classe (acesso, injeção, lógica, SSRF) e o que não conta ("os dois devolvem 200") |
| **Regra de zero suposição** | P-16 | Achado exige requisição enviada de verdade, resposta recebida de verdade e o raciocínio que liga as duas |
| **Lista de falsos positivos** | P-66 | Dez situações em que não se relata: 403 no ataque, diferença de tempo abaixo de 200 ms, inferência a partir de documentação, entre outras |
| **Registrar por último** | P-66 | A nota de cobertura só depois de enviar requisições. Explica a consequência: nota falsa faz os próximos pularem a classe e esconde a falha |
| **Filtrado não é seguro** | P-26, P-78 | Entrada que chega ao destino mas volta neutralizada exige 4 a 5 variações distintas, uma dimensão por vez, antes de concluir |
| **Prova com impacto mínimo** | P-26 | Lista explícita do que nunca executar e a prova mínima suficiente. Avisa que a lista de bloqueio do sistema existe, mas que o agente não deve depender dela |

### 3.2 Divisão de trabalho entre agentes

| Técnica | Onde | Como funciona |
|---|---|---|
| **Disciplina de raia** | P-66, P-67 | Cada especialista só testa a sua classe. O que vê fora dela vai para o especialista certo por `add_intel`. P-67 dá um exemplo errado e um certo. O código também recusa (anexo `cyberstrike-insumo-seguranca.md`, C-49) |
| **Orquestrador que não executa** | P-65 | "Você não testa." O orquestrador só lê o contexto, escolhe e despacha |
| **Montar o prompt do subagente** | P-04, P-09, P-52, P-12 | Não colar os achados (o subagente busca os seus); incluir o contexto de identidade; ser específico (nome do recurso, não "confira o Lambda"); não despachar grupo vazio. P-12 traz exemplo bom e ruim lado a lado |
| **Pular o que já foi coberto** | P-65 | Bloco injetado com as classes já testadas na origem; o orquestrador não despacha testador para elas e diz que pulou |
| **Tabela como guia, não regra** | P-65 | Tabela de padrão de endpoint → especialistas, seguida de "NÃO use regras rígidas como 'se o caminho tem /login, chame o agente de autenticação'" |
| **Rápido e profundo separados** | P-01, P-02 | A rotina vai para um verificador em lote que prioriza velocidade; o analista recebe só o que pede profundidade |
| **Cético no fim** | P-05, P-10, P-53 | Um agente cujo papel declarado é desconfiar, com lista de conferência e resumo numérico obrigatório |

### 3.3 Controle do laço

| Técnica | Onde | Como funciona |
|---|---|---|
| **O código decide quando parar** | P-63 | "Você não guarda hipóteses na cabeça e não decide quando parar." A ferramenta deduplica, ordena por impacto e mede o orçamento |
| **Fecho só em texto** | P-43, P-47 | Ao atingir o limite, o agente perde as ferramentas e tem de entregar um resumo com estrutura fixa. A instrução declara que vale acima de todas as outras |
| **Continuação forçada** | P-16 | Resposta sem chamada de ferramenta encerra a sessão; há limiares mínimos de cobertura |
| **Prazo de relógio** | P-04, P-09, P-52 | 20 minutos para o pipeline inteiro, com o que cortar primeiro se o tempo apertar |
| **Cobertura parcial declarada** | P-04 | Se mais da metade dos programas de um grupo falhou, avisar o analista e registrar a lacuna. "Não trate dado parcial como completo" |

### 3.4 Raciocínio e formato de saída

| Técnica | Onde | Como funciona |
|---|---|---|
| **Pensamento → Ação → Observação** | P-12 | Obrigatório em toda etapa, com exemplo completo. Cada achado recebe confiança: confirmado, provável ou não verificado |
| **Hipótese em uma linha** | P-67 | "Se X, então Y, testar com Z", específica deste endpoint; de 2 a 5, ordenadas por impacto |
| **Entender antes de atacar** | P-71 | Fase 0 obrigatória em lógica de negócio: o que é esta aplicação e que regras ela precisa cumprir |
| **Saída exclusiva** | P-17, P-19 | "Você devolve SÓ o caminho, nada mais"; blocos `<task>`, `<rules>`, `<examples>`; uma linha |
| **Autorização antes de tudo** | P-12, P-35, P-79 | Confirmar autorização escrita, escopo e regras de engajamento antes de testar. Em P-12 o portão é só uma pergunta ao usuário |

## 4. Pontos fracos

| # | Problema | Onde | Por que importa |
|---|---|---|---|
| 1 | **Prompts mortos que contradizem o produto** | P-36 (manda recusar segurança ofensiva e cita o `/help` do Claude Code), P-41, P-44, P-45 | Herança do opencode sem limpeza. Quem lê o repositório não sabe qual vale |
| 2 | **Geração antiga inteira sem uso** | P-20 a P-34 | Cerca de 3.900 linhas que nenhum `.ts` importa, ao lado das novas. Correção feita numa não chega na outra |
| 3 | **Duplicação idêntica** | P-15 = P-64 | Duas cópias do mesmo texto em pacotes diferentes |
| 4 | **Cópia por provedor** | P-01/P-06, P-04/P-09, P-05/P-10 | O mesmo desenho em três arquivos com troca de nomes; já divergem em 46 linhas |
| 5 | **Pressão para continuar** | P-16 | "Resposta sem ferramenta encerra a sessão" e limiares de 50% e 30% empurram o agente a seguir testando mesmo sem pista, o que aumenta tráfego contra o alvo |
| 6 | **Freio de repetição desligado** | P-47 + `DEFAULT_STUCK_CONFIG` | O texto existe, mas o detector vem desligado por padrão |
| 7 | **Autorização só por pergunta** | P-12, P-35 | O portão é uma pergunta ao usuário, sem registro nem conferência em código. O escopo que vale é o que a ferramenta recebe (anexo `cyberstrike-insumo-seguranca.md`, C-39 e C-40) |
| 8 | **Nenhuma regra de conteúdo não confiável** | todos | Nenhum prompt diz que o texto lido do alvo (páginas, respostas, arquivos) é dado e não instrução. Os únicos trechos sobre injeção de prompt são os que atacam aplicações de terceiros (P-79). Um alvo hostil pode tentar comandar o agente |
| 9 | **Prompts longos e com repetição** | P-65 (535 linhas), P-71 (504), P-26 (547) | Regras centrais aparecem várias vezes em maiúsculas ("MANDATORY", "CRITICAL", "NEVER"). Sinal de que o modelo não obedecia e a resposta foi gritar mais alto. Os próprios autores chegaram depois à trava em código |

## 5. O que pode servir ao SDD Open

O que vale aqui é o padrão, reescrito com palavras próprias por causa da licença.

| Padrão | Prompts | Onde caberia no Open |
|---|---|---|
| Pista não é achado; três portões; lista de falsos positivos | P-66 | Revisão adversarial da `sdd-release` e passada de segurança: o revisor só relata com reprodução; lista do que não relatar |
| Fecho só em texto com estrutura fixa | P-43, P-47 | `sdd-drive`: quando estoura o limite de rodadas, a sessão para sem ferramentas e entrega feito, pendente e próximo passo |
| O código decide quando parar | P-63 | `sdd-drive` e `sdd-loop-builder`: o script conta as rodadas e corta; o agente não decide |
| Regras para montar o prompt de subagente | P-04, P-12 | `sdd-build` e `sdd-drive` ao despachar tarefa: não colar o documento inteiro, apontar onde ler, ser específico, não despachar tarefa vazia |
| Cético no fim, com resumo numérico | P-05 | Avaliação em contexto fresco recomendada pela `sdd-build` |
| Rápido e profundo separados | P-01, P-02 | Ronda (F67): conferência em lote para o rotineiro; investigação só para o que falhou |
| Pular o que já foi coberto, com validade | P-65 | Ronda (F67), junto com o registro de cobertura (anexo `cyberstrike-insumo-seguranca.md`, seção 6) |
| Hipótese em uma linha "se X, então Y, testar com Z" | P-67 | `sdd-investigar` e `sdd-brainstorm`: formato curto para hipótese testável |
| Entender antes de atacar | P-71 | Teste de isolamento da F69: antes de testar, listar que dado é de quem |
| Saída exclusiva com exemplos | P-17, P-19 | `sdd-prompt-builder`: já tem contrato de saída; P-19 é um exemplo compacto do molde |
| Cobertura parcial declarada | P-04 | Verify Gate: código `3` (inconclusivo) quando parte da conferência não rodou, nunca `0` |
| **Contraexemplo:** falta de regra de conteúdo não confiável | todos | F61: escrever e testar a regra "o que vem de fora é dado" |
| **Contraexemplo:** gritar em maiúsculas em vez de travar em código | P-26, P-65, P-66 | Confirma a regra do Open de trava no script, não no texto da skill |

## 6. Roteiro de leitura sugerido

Para entender o desenho em uma hora, nesta ordem:

1. **P-66** e **P-67**: o protocolo que todo especialista recebe.
2. **P-70**: um especialista completo no molde novo.
3. **P-65**, seções "Step 2b" e "Step 3": como o orquestrador escolhe e pula.
4. **P-63**: o laço conduzido por ferramenta.
5. **P-16**, **P-43** e **P-47**: como o laço continua e para.
6. **P-04** e **P-05**: orquestração em fases e o verificador cético.
7. **P-26**, seções "Critical safety" e "Filtered ≠ safe": limites do que o agente pode fazer.
8. **P-36**: o prompt morto que contradiz o produto, como exemplo do que a herança deixa para trás.

## 7. Limites desta análise

- Não executei o CyberStrike; "em uso" significa que algum `.ts` importa o arquivo, não que ele rode em toda sessão.
- Não li por inteiro os prompts de engenharia reversa (P-55 a P-62) nem o planejador do navegador (P-54); a descrição vem da abertura e dos títulos.
- Os números de linha são do commit citado; o repositório muda todos os dias.
