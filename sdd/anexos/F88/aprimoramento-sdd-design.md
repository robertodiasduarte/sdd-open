# Aprimoramento da `sdd-design`: diagnóstico e plano de frentes

| Atributo | Valor |
|---|---|
| Versão | 1.1 (incorpora a revisão externa da seção 9) |
| Data | 2026-12-20 |
| Objeto | skill `sdd-design` v2.15.2 (pacote SDD Open v2.62.1), `sdd/templates/DESIGN_TEMPLATE.md`, `sdd/bin/design-lint.py`, revisão do DESIGN no `sdd/bin/sdd-fluxo.sh`, parser do manifest no `sdd/bin/sdd-drive.sh` |
| Base empírica | os 67 `DESIGN_*.md` (612 decisões) de `sdd/features/` do repositório RDD (Wordpress), medidos em 20/12/2026 |
| Destino das mudanças | repositório `sdd-open` (fonte em `.agents/skills/`); o RDD recebe por upgrade |
| Estado | proposta; nada foi alterado |

---

## 1. Resumo

A `sdd-design` está bem posicionada em relação ao que a Anthropic, a OpenAI e a pesquisa de 2026 recomendam para
a fase de planejamento de agentes de código: avaliador separado de quem constrói, critério de pronto executável,
sessão nova para construir, decisões com motivo, plano legível por iniciante. O que falta é **imposição
mecânica** e **contratos coerentes entre quem escreve e quem lê**:

- o `design-lint.py` aprova um DESIGN sem a varredura de landmines, sem estratégia de testes e sem o inventário
  de prompts que o DEFINE exige; e o lint e o `sdd-drive.sh` leem o manifest de jeitos diferentes;
- a revisão adversarial do DESIGN é registrada em dois lugares, com formatos que não batem: o fragmento de
  consulta manda escrever `### Advisor Ledger`, e o `seguir design` só reconhece `## Advisor Ledger`
  (11 de 61 DESIGNs com revisão exigida têm o registro que ele lê);
- a variante web da skill gera nomes de seção e coluna que os scripts não reconhecem.

O plano propõe **6 frentes** em **3 ondas**. A onda 1 conserta os contratos (lint, registro da revisão,
produtores incompatíveis) e o prompt do revisor; só depois entram mudanças de formato.

---

## 2. Diagnóstico

### 2.1 Medições no acervo (67 DESIGNs)

| Medida | Resultado | Leitura |
|---|---|---|
| `design-lint.py` verde | 63 de 67 | os 4 vermelhos estão no `main`: `AUDITORIA_SKILL_BIBLIOTECA_S3` (manifest com ciclo e sem Total), `BACKSTAGE_CADASTRO_BRAVO_ALPHA` (decisões fora de ordem), `DETERMINISTICO_X_PROBABILISTICO` (título `### Decision 9 (S2):`), `KANBAN_ALUNO` (placeholder) |
| Seção `## Landmines aplicáveis` | 67 de 67 | a regra pegou, mas não é o lint que garante |
| Decisões sem cada campo de ADR | de 612: Context 46, Rationale 46, Alternatives Rejected 50, Consequences 38, Choice 6 | exigir os campos reprovaria parte do acervo: entra como aviso |
| Revisão do DESIGN exigida (`sdd-fluxo.sh review-design` sai 0 ou 64) | 61 | quase toda frente exige |
| ... com linha no Advisor Ledger do DESIGN | 11 | o que o `seguir` lê |
| ... com rodada `D<n>` no `LEDGER_REVISAO_{F}.md` | 28 | onde a revisão costuma ser registrada |
| ... sem registro em nenhum dos dois | 26 (3 desde 26/11: `RDD10_NEXT_V1_S3B1`, `KANBAN_ALUNO`, `BACKSTAGE_CADASTRO_BRAVO_ALPHA`) | revisão feita fora do contrato, ou não feita |
| Todos os ATs do DEFINE citados no DESIGN | 38 de 67 (13 de 21 desde 26/11); 15 abaixo de 80% | medida aproximada: faixa "AT-001 a AT-010" conta como 2 |
| Tamanho | mediana 461 linhas, mínimo 141, máximo 2.003 (`AUDITORIA_SEGURANCA_SAAS`, 177 KB) | a Build lê o documento inteiro |
| Linhas "Modificar" do manifest com caminho inexistente na data do DESIGN | 41 de 881, em 2 DESIGNs, quase todas falso positivo | caminho errado não é problema medido aqui |

### 2.2 Pontos cegos do lint (teste por mutação)

Cópias de um DESIGN verde (`FAXINA_DE_EDGES_S3`), cada uma com um defeito, continuaram verdes:

| Defeito injetado | Lint | Observação |
|---|---|---|
| sem `## Landmines aplicáveis` | verde | |
| sem `## Testing Strategy` | verde | |
| sem `## Architecture Overview` | verde | |
| sem `## Code Patterns` | verde | |
| sem `## Segurança` | verde | aviso deliberado, e depende do DEFINE ao lado |
| sem `## Desempenho` | verde | aviso deliberado (skill, passo 5.8) |
| Status `Draft` | verde | o `seguir` já confere o Status antes de chamar o lint (`sdd-fluxo.sh:714`) |
| ADRs sem Rationale, Alternatives e Consequences | verde | |

E dois que a revisão externa reproduziu:

| Defeito | Lint | `sdd-drive.sh` |
|---|---|---|
| sem `## LLM Prompts` com o flag `true` no DEFINE | verde (`design-lint.py:193`) | n/a |
| duas linhas com o mesmo `#` e `Total Files: 1` | verde (o dicionário sobrescreve, `design-lint.py:316`) | vira 2 tarefas |
| cabeçalho `Caminho` em vez de `File`/`Arquivo` | verde | 0 tarefas (`sdd-drive.sh:607`) |

### 2.3 Contratos divergentes entre quem escreve e quem lê

| Produtor | Escreve | Consumidor | Espera |
|---|---|---|---|
| `templates/fragments/ADVISOR_CONSULT.md:51` | `### Advisor Ledger` | `sdd-fluxo.sh` (`seguir`, `:650`) | `## Advisor Ledger` |
| `web/references/advisor-review.md:25` | coluna `Decision` | `sdd-fluxo.sh:666` | coluna de veredito reconhecida |
| `web/references/llm-prompts.md:38` | `Inventory`, `Type`, `tool` | `design-lint.py:203`, `:259` | `Inventário`, `Tipo`, `ferramenta` |
| `sdd-drive.sh:116` | instrui "registre no Advisor Ledger" | — | mantém o registro duplo |
| `sdd-fluxo.sh loop` | **lê** o ledger em `--ledger` (`:415`), por posição (`:538`, rodada na 4ª célula); HIGH `APLICADA` exige nova revisão (`:595`) | `seguir design` | não lê esse resultado |

### 2.4 Divergências entre skill e template

- A tabela de etapas da skill não inclui os passos 5.7 (Segurança) e 5.8 (Desempenho); a etapa 4 promete
  "erros" sem passo correspondente.
- Agent Assignment, Configuration e Observability não têm passo na skill principal, mas a variante web tem
  instruções para Configuration e Observability (`web/MODO_WEB.md:338`, `:367`) e o template declara a Build como
  consumidora da atribuição de agentes. Components e Integration Points são tratados no passo 2.
- A nota da seção de Landmines no template ainda fala em "Step 4.5 do `/design`" e "índices de memória".
- O fragmento de consulta exige "1 a 3" riscos (`ADVISOR_CONSULT.md:32`), o que proíbe uma revisão sem achados.

---

## 3. O que a literatura e a documentação dizem

| Fonte | Achado | Onde a `sdd-design` está |
|---|---|---|
| Anthropic, *Harness design for long-running apps* | O planner fica em "contexto de produto e desenho técnico de alto nível", porque o erro da spec "cascateia"; avaliador separado e cético; "sprint contracts" combinam o que é pronto antes do código | avaliador separado e contrato de aceite: **tem** |
| Anthropic, *Managed Agents* e *Harness design* | Todo andaime codifica uma suposição sobre o que o modelo não faz sozinho e deve ser revisto quando o modelo melhora | seções sem consumidor claro: **revisar** |
| Anthropic, *Effective harnesses for long-running agents* | Lista de features em JSON, porque o modelo sobrescreve menos JSON; progresso em arquivo e git | manifest em Markdown; sem problema medido |
| Claude Code, *Best practices* | "Só escreva o que o Claude não acha lendo o repo"; regra sem exceção vira hook; revisor pedido para achar problema sempre acha | lint fraco; revisão obrigada a achar "1 a 3" riscos |
| OpenAI, *Using PLANS.md* (ExecPlan) | Plano autossuficiente, para iniciante; Decision Log; "Interfaces and Dependencies" prescritivas; "Idempotence and Recovery"; protótipo para reduzir risco | Decision Log: **tem**. Interfaces entre camadas e recuperação: **não tem** |
| Abdo e Brom, *A Gated Spec-Driven Workflow* (arXiv 2611.05094) | Quase todo controle era "imposição por persuasão"; o orquestrador anotou desvio em 11 de 247 checagens e parou em 4; 15 de 20 artefatos com defeito bloqueante na 1ª revisão; mais comuns: afirmação técnica sem prova (15), critério subjetivo (11), verificação que não roda (9) | lint fraco; premissas sem origem |
| *Spec-Driven Development as Prescribed and as Practiced* (arXiv 2608.25202) | Detalhe de implementação na spec ajuda o agente, mas envelhece | DESIGNs longos |
| *Spec Kit Agents* (arXiv 2604.05278) | Aterramento mecânico no repositório; ganho pequeno (+0,15 numa nota 1–5 por juiz LLM) | fora do escopo (seção 7) |
| *Assistance to Autonomy* (arXiv 2605.15245) | Verificabilidade é o principal facilitador; Planner-Executor-Reviewer é a arquitetura dominante | alinhado |

---

## 4. Frentes

Escalas:

- **Benefício** (1 a 5): 5 = fecha uma falha medida no acervo ou deixa defeito chegar ao Build; 1 = estética.
- **Esforço**: **P** = um script ou um fragmento, com testes; **M** = vários scripts ou skill + template + variante
  web, com testes de compatibilidade; **G** = muda um formato lido por mais de um script e exige transição do acervo.

Toda frente atualiza também a variante web (`web/MODO_WEB.md`, `web/assets/DESIGN_TEMPLATE.md`, `web/references/`).

### D1 · Lint que confere o obrigatório e concorda com o `sdd-drive`

| Benefício | Esforço | Onda |
|---|---|---|
| 5 | M | 1 |

**Cobre** 4 dos 8 defeitos da seção 2.2 (Landmines, Testing Strategy, ADR incompleto como aviso, Status) e os 3 da
segunda tabela. Não cobre Architecture, Code Patterns, Segurança e Desempenho: os dois primeiros ficam para a
revisão; os dois últimos são aviso por decisão.

**Proposta.** No `design-lint.py`:

1. Reprovar (exit 1):
   - falta de `## Landmines aplicáveis` sem linha de tabela nem "0 aplicáveis";
   - falta de `## Testing Strategy` com ao menos uma linha de tabela;
   - falta de `## LLM Prompts` quando o flag efetivo é `true`: o do DEFINE ao lado, ou o virado no DESIGN e
     registrado em Revision History (o passo 1 da skill permite virar o flag);
   - manifest com `#` repetido, ou sem cabeçalho de arquivo que o `sdd-drive.sh` reconheça (`File`/`Arquivo`);
   - Dependencies localizada pelo cabeçalho, não pela última coluna (pré-requisito da D5).
2. Avisar (⚠️, exit inalterado):
   - decisão sem `**Context:**`, `**Choice:**`, `**Rationale:**` ou `**Alternatives Rejected:**` com conteúdo
     (reprovar quebraria entre 38 e 50 das 612 decisões do acervo);
   - AT do DEFINE ao lado não citado no DESIGN, expandindo faixas "AT-001 a AT-010";
   - DESIGN acima de 800 linhas, com a sugestão de citar `sdd/patterns/` ou `arquivo:linha` em vez de colar código.
3. Status diferente de `Ready for Build`: reprovar só no uso isolado do lint; o `seguir` já confere.
4. Título de decisão de fatia: documentar a forma canônica `### Decision 9: (S2) <nome>`; não ampliar a regex do
   título, que é lida pelo extrator de decisões.

**Aceite.**

```bash
python3 sdd/bin/design-lint.py <DESIGN sem Landmines>                       # exit 1
python3 sdd/bin/design-lint.py <DESIGN com # repetido no manifest>          # exit 1
python3 sdd/bin/design-lint.py <DESIGN sem LLM Prompts, DEFINE com true>    # exit 1
python3 sdd/bin/design-lint.py <DESIGN com AT não citado>                   # exit 0 e ⚠️ citando o AT
python3 sdd/bin/design-lint.py <DESIGN com coluna extra após Dependencies>  # ciclo continua reprovando
for f in <acervo de referência>/DESIGN_*.md; do python3 sdd/bin/design-lint.py "$f"; done   # sem regressão além das exceções listadas
```

Teste de concordância: para cada DESIGN de fixture, o número de tarefas do `sdd-drive.sh` é igual ao
`**Total Files:**` aprovado pelo lint.

### D2 · Registro da revisão do DESIGN com um dono e um formato

| Benefício | Esforço | Onda |
|---|---|---|
| 5 | M | 1 |

**Problema.** Seção 2.3. O `loop` não grava ledger: lê o que recebe. Uma revisão sem achados deixa o ledger
vazio, e "linha `D<n>` sem HIGH aberto" não prova conclusão, porque HIGH `APLICADA` exige nova rodada. A primeira
versão deste plano propunha que o `seguir` aceitasse a rodada `D<n>` do `LEDGER_REVISAO`; isso não basta.

**Proposta.**

1. Quem conclui grava: quando o `loop --rodada D<n>` sai `PRONTO`, ele (ou o `adversarial-review.sh`) acrescenta ao
   `LEDGER_REVISAO_{F}.md` uma linha de conclusão no formato posicional atual, com a rodada na 4ª célula e o hash
   do DESIGN revisado na 5ª, inclusive com zero achados.
2. O `seguir design` aceita essa conclusão quando o hash bate com o DESIGN atual; DESIGN alterado depois da
   revisão volta a exigir rodada. A regra "HIGH aplicada exige nova revisão" continua.
3. Transição: DESIGN antigo com `## Advisor Ledger` preenchido continua valendo.
4. Produtores: `ADVISOR_CONSULT.md` passa a escrever `## Advisor Ledger` (ou deixa de mandar escrevê-lo);
   `web/references/advisor-review.md` usa a coluna que o parser reconhece; `sdd-drive.sh:116` deixa de instruir o
   registro duplo.

**Alternativa rejeitada.** Exigir os dois registros com mais ênfase: é a "imposição por persuasão" que o paper
2611.05094 mostrou falhar.

**Aceite** (cenários na suíte do próprio `sdd-fluxo.sh`):

```bash
bash sdd/bin/sdd-fluxo.sh seguir design <DEFINE> build   # conclusão D1 com hash atual e zero achados: exit 0
bash sdd/bin/sdd-fluxo.sh seguir design <DEFINE> build   # conclusão D1 com hash de versão anterior: exit 1
bash sdd/bin/sdd-fluxo.sh seguir design <DEFINE> build   # HIGH APLICADA na D1 sem rodada D2: exit 1
bash sdd/bin/sdd-fluxo.sh seguir design <DEFINE> build   # DESIGN antigo com ## Advisor Ledger preenchido: exit 0
```

### D3 · Prompt do revisor do DESIGN guiado por classes

| Benefício | Esforço | Onda |
|---|---|---|
| 4 | P | 1 |

**Problema.** A consulta `plan-review` exige "1 a 3" riscos, então nunca aceita "sem achados", e não diz o que
procurar. O paper 2611.05094 mostra que os defeitos que mais chegam ao Build são poucos e repetidos.

**Proposta.** Só o prompt e o fragmento, sem mudar o ledger:

1. Trocar "1 a 3" por "0 a 3", com "sem achado bloqueante" como resposta válida.
2. Lista de classes como **guia** do que procurar, com uma classe residual `outro`:
   `premissa-sem-prova`, `at-sem-cobertura`, `verificacao-nao-roda`, `decisao-sem-alternativa`,
   `sem-recuperacao`, `contradiz-contexto`, `outro`.
3. Severidade pelo dano (`sdd/review/CRITERIO_DANO.md`), nunca pela classe; sem rebaixamento automático; ignorar
   estilo de texto.
4. Severidades no vocabulário de máquina que já existe: `HIGH`, `MED`, `LOW`.

**Aceite.** Rodar a revisão em 3 DESIGNs e conferir que (a) uma revisão sem achado é aceita pelo `loop` e
(b) todo achado traz uma classe da lista.

### D4 · Classe do achado no ledger (métrica)

| Benefício | Esforço | Onda |
|---|---|---|
| 2 | M | 2 |

**Proposta.** Depois da D2 e da D3: a classe entra como **última** coluna do ledger da revisão, sem deslocar as
posições que o `loop` lê. Permite contar, frente a frente, quais defeitos o Design mais deixa passar.

**Aceite.** O `loop` dá o mesmo resultado sobre um ledger antigo e sobre o mesmo ledger com a coluna nova.

### D5 · Interfaces entre camadas e recuperação

| Benefício | Esforço | Onda |
|---|---|---|
| 4 | G | 3 |

**Problema.** A maioria das frentes cruza camadas (`layers:` do `sdd/config.yaml`), e o template só descreve
integração com sistema externo. Nenhum DESIGN diz como desfazer uma migration, uma edge ou um cron, e o playbook
registra landmines de migration e de deploy fora de ordem. O ExecPlan da OpenAI exige as duas coisas.

**Proposta.**

1. `## Interfaces entre camadas`, quando há fronteira entre camadas: `| Interface | Assinatura | Formato da resposta | Quem chama | Criada em (# do manifest) |`.
2. `## Recuperação`, tabela **separada** do manifest e ligada pelo `#`: `| # | Efeito | Como desfazer | Reversível? |`.
   Exigida por efeito, não por número de camadas: toda linha de `supabase/migrations/**`, `supabase/functions/**`,
   cron ou escrita em dado de produção. Operação irreversível é admitida, com a estratégia escrita (backup,
   publicação em duas etapas, janela).
3. Sem coluna nova no manifest: o lint lia a última coluna como Dependencies, e uma coluna a mais escondia um ciclo
   (a D1 corrige a leitura; mesmo assim, a tabela separada evita mexer no formato que dois scripts leem).

**Aceite.** Lint reprova um DESIGN com migration no manifest e sem a linha correspondente em `## Recuperação`,
qualquer que seja o número de camadas; reprova 2 camadas sem `## Interfaces entre camadas`; passa um DESIGN de
uma camada sem efeito persistente sem nenhuma das duas.

### D6 · Premissas com origem e estado

| Benefício | Esforço | Onda |
|---|---|---|
| 3 | M | 3 |

**Problema.** "Afirmação técnica sem prova" foi o defeito mais frequente no paper 2611.05094. No DESIGN, a
premissa ("a RPC já devolve X") fica misturada no Context.

**Proposta.**

1. Começar pelo texto, sem lint: nas decisões que dependem de comportamento externo ou de dado, o Context lista as
   premissas com **origem** (`codigo` com `arquivo:linha`, `dados` com a consulta, `documentado` com o link,
   `informado`) e **estado** (`conferida` ou `pendente`), separados. Reaproveitar o vocabulário da
   `sdd-investigar` e o campo `Source` que o template web já tem (`web/assets/DESIGN_TEMPLATE.md:44`).
2. Premissa `pendente` numa decisão de superfície de risco: a skill oferece uma sondagem só leitura antes de gravar.
3. Aviso no lint só depois de definir o vínculo decisão → arquivos (por exemplo, uma linha `**Arquivos:** #3, #5`
   na decisão); sem esse vínculo, "decisão que toca superfície de risco" não é verificável.

**Aceite.** Na revisão (D3), a classe `premissa-sem-prova` cai nos DESIGNs que usam o formato, comparada com os
anteriores.

### Alinhamento da skill e do template (embutido na onda 1 e na onda 2)

Não é frente própria:

- **onda 1, junto da D2:** corrigir os produtores da seção 2.3 e a tabela de etapas da skill (5.7 e 5.8 na
  etapa 4; tirar "erros" ou criar o passo); atualizar a nota de Landmines do template;
- **onda 2, junto da D4:** tornar Agent Assignment, Configuration e Observability **condicionais** (preenche
  quando há consumidor), não removê-las; manter Components e Integration Points, que o passo 2 trata. Remover a
  coluna `Agent` não exige mudar o `sdd-drive.sh` (ele acha o manifest pelo cabeçalho) nem o lint (depois da D1);
- regra na skill, passo 5: padrão que já existe no repositório é citado (`patterns/<x>.md §Esqueleto` ou
  `arquivo:linha`), não colado. O aviso de tamanho vem da D1. Sem meta de mediana: tamanho não é qualidade.

---

## 5. Matriz benefício × esforço

| | Esforço P | Esforço M | Esforço G |
|---|---|---|---|
| **Benefício 5** | | D1 lint e concordância · D2 registro da revisão | |
| **Benefício 4** | D3 prompt do revisor | | D5 interfaces e recuperação |
| **Benefício 3** | | D6 premissas | |
| **Benefício 2** | | D4 classe no ledger | |

---

## 6. Sequência proposta

| Onda | Frentes | Como entra no Open | Por que nesta ordem |
|---|---|---|---|
| 1 | D1 + D2 + D3 + alinhamento dos produtores | uma frente, um DEFINE, uma release | conserta os contratos que já existem sem criar formato novo; D3 é só prompt e não depende de D2 |
| 2 | D4 + seções condicionais do template | uma frente de faxina | só mexe no ledger depois que ele tem dono (D2) e no template depois que o lint concorda com o drive (D1) |
| 3 | D5 + D6 | uma frente com DEFINE próprio e revisão do DESIGN | criam seções novas; entram num template já estabilizado |

No RDD, depois de cada release do Open, o upgrade traz as mudanças. Corrigir os 4 DESIGNs vermelhos do acervo é
opcional (as frentes estão encerradas).

---

## 7. Fora do escopo, com motivo

| Ideia | Fonte | Por que não agora |
|---|---|---|
| Conferir no lint se os caminhos do manifest existem | Spec Kit Agents (2604.05278) | 41 de 881 linhas "Modificar" com caminho ausente, quase todas falso positivo; ganho medido no paper é pequeno |
| Manifest em JSON | Anthropic, *Effective harnesses* | migra 67 documentos e 2 parsers para um problema que não apareceu aqui |
| Avaliador por fatia dentro do Design | Anthropic, *Harness design* | a própria Anthropic removeu os sprints quando o modelo melhorou |
| Plano vivo com Progress e timestamps (ExecPlan) | OpenAI | o papel já é do BUILD_REPORT e da ficha da feature (`sdd-handoff`) |
| Meta de tamanho do DESIGN | (primeira versão deste plano) | tamanho não mede qualidade; fica só o aviso da D1 |
| Lista fechada de classes que rebaixa o que não se encaixa | (primeira versão deste plano) | esconderia defeito real; a D3 usa classes como guia e a severidade pelo dano |

---

## 8. Riscos

| Risco | Mitigação |
|---|---|
| Lint mais rígido reprova DESIGNs em projetos de alunos | o que quebraria o acervo entra como aviso (campos de ADR); o resto foi medido nos 67 antes de virar reprovação; CHANGELOG com o "o que fazer" |
| Mudança no ledger quebra o `loop` | D2 mantém o formato posicional; D4 só acrescenta coluna no fim, com teste sobre ledger antigo e novo |
| Conclusão de revisão presa a um DESIGN que mudou | o hash do DESIGN revisado vai na linha de conclusão (D2) |
| Variante web diverge de novo | toda frente tem caso de teste com documento gerado pela variante web |

---

## 9. Revisão externa

Revisão adversarial deste plano (v1.0) pelo Codex, modelo `gpt-6-astra`, raciocínio alto, sandbox só leitura,
em 2026-12-20, sobre cópias do plano, da skill, do template, de três fragmentos e de `design-lint.py`,
`sdd-fluxo.sh` e `sdd-drive.sh`. O `gpt-6.2-astra` foi tentado antes e recusado pela conta ("not supported when
using Codex with a ChatGPT account"). Os achados HIGH e os de diagnóstico foram conferidos no código antes do
veredito.

| # | Sev. | Achado | Veredito | Onde entrou |
|---|---|---|---|---|
| 1 | HIGH | D2: o `loop` não grava ledger; zero achados deixa ledger vazio; HIGH aplicada exige nova rodada | APLICADA (conferido: `sdd-fluxo.sh:415`, `:538`, `:595`) | D2 reescrita |
| 2 | HIGH | D3: rebaixar o que não cabe nas classes esconde defeito; "1 a 3" proíbe revisão sem achado | APLICADA (conferido: `ADVISOR_CONSULT.md:32`) | D3 reescrita; seção 7 |
| 3 | HIGH | D7: coluna nova no fim do manifest vira Dependencies e esconde ciclo | APLICADA (conferido: `design-lint.py:320`) | D5 com tabela separada; D1 lê Dependencies pelo cabeçalho |
| 4 | HIGH | D1 não exige o inventário de prompts quando o flag é `true`, nem diz quais defeitos cobre | APLICADA | D1 itens 1 e "Cobre" |
| 5 | MED | Coluna `Classe` no meio do ledger quebra a leitura posicional; `MEDIUM` ≠ `MED` | APLICADA | D3 item 4; D4 |
| 6 | MED | D4: "nenhum passo trata" é falso para Components e Integration Points; a variante web trata Configuration e Observability | APLICADA | seção 2.4; seções condicionais em vez de remoção |
| 7 | MED | Lint e drive divergem no manifest (`#` repetido, cabeçalho não reconhecido) | APLICADA | seção 2.2; D1 |
| 8 | MED | Produtores incompatíveis: `### Advisor Ledger`, coluna `Decision`, inventário em inglês, `sdd-drive.sh:116` | APLICADA (conferido: `ADVISOR_CONSULT.md:51`, `sdd-drive.sh:116`) | seção 2.3; D2 item 4 |
| 9 | MED | Recuperação decidida por número de camadas deixa migration de uma camada sem plano | APLICADA | D5 item 2 |
| 10 | MED | D6 mistura origem e verificação; vínculo decisão → arquivos indefinido | APLICADA | D6 reescrita |
| 11 | MED | Esforço subestimado; alinhamento mínimo deveria vir na onda 1 | APLICADA | escalas, matriz e seção 6 |
| 12 | LOW | D5 (dieta) transforma tamanho em qualidade | APLICADA | frente removida; aviso na D1 |
| i1 | — | Remover `Agent` não exige mudar o `sdd-drive` | APLICADA (conferido: `sdd-drive.sh:607`) | alinhamento |
| i2 | — | `Draft` verde no lint não libera o Build: o `seguir` confere o Status | APLICADA | seção 2.2; D1 item 3 |
| i3 | — | Não ampliar a regex do título de decisão | APLICADA | D1 item 4 |
| i4 | — | As contagens do acervo não foram conferidas pelo revisor | REBATIDA_ESCOPO: o recorte não incluía os 67 DESIGNs; as medições estão na seção 2.1 e podem ser refeitas no RDD | — |

---

## 10. Fontes

- Anthropic — [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
- Anthropic — [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic — [Scaling Managed Agents with stable interfaces](https://www.anthropic.com/engineering/managed-agents)
- Claude Code — [Best practices](https://code.claude.com/docs/en/best-practices) (parte final lida por resumo)
- OpenAI — [Using PLANS.md for multi-hour problem solving](https://developers.openai.com/cookbook/articles/codex_exec_plans) (receita arquivada)
- OpenAI — [Codex best practices](https://developers.openai.com/codex/learn/best-practices) (trechos de planejamento lidos por resumo)
- Abdo e Brom — [A Gated Spec-Driven Workflow: An Audit-Trail Study of Coding-Agent Work](https://arxiv.org/html/2611.05094) (lido até cerca da metade; o resto por resumo)
- [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202) (só o resumo)
- Taghavi e Bhavani — [Spec Kit Agents: Context-Grounded Agentic Workflows](https://arxiv.org/abs/2604.05278) (só o resumo)
- [Assistance to Autonomy: A Systematic Literature Review of Agentic AI across the SDLC](https://arxiv.org/abs/2605.15245) (só o resumo)
