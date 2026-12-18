# DEFINE: Conciliador Contábil Local NBC TG 1002

> Aplicação efêmera executada integralmente em localhost para produzir pré-conciliação bancária assistida por modelos OpenAI, seguindo a skill contábil existente e mantendo a decisão final sob responsabilidade do contador.

## Metadata

| Attribute | Value |
|---|---|
| **Feature** | Conciliador Contábil Local NBC TG 1002 |
| **Date** | 2026-09-03 |
| **Author** | SDD Define by RDD |
| **Status** | Ready for UX Review |
| **Clarity Score** | 14/15 |

---

## Problem Statement

Contadores e auxiliares contábeis gastam esforço elevado para conferir extratos, individualizar movimentos, avaliar documentos, distinguir caixa de competência e documentar pendências. Eles precisam de uma aplicação local que gere uma pré-conciliação estruturada e verificável conforme a skill NBC TG 1002/ITG 1000 do projeto, sem persistir os documentos ou a API Key utilizada e sem apresentar sugestões da IA como escrituração definitiva.

---

## Target Users

| User | Role | Pain Point |
|---|---|---|
| Contador | Responsável pela revisão e decisão profissional | Precisa revisar muitos movimentos e evidências sem perder rastreabilidade, prudência contábil ou consistência aritmética. |
| Auxiliar contábil | Prepara a primeira análise para revisão do contador | Precisa transformar arquivos heterogêneos em uma análise padronizada, com lançamentos sugeridos e pendências explícitas. |

---

## Goals

| Priority | Goal |
|---|---|
| **MUST** | Iniciar e operar a interface e a API exclusivamente no loopback, com a aplicação publicada em `http://127.0.0.1:8000` e aceita também por `http://localhost:8000`, sem serviço de aplicação hospedado. |
| **MUST** | Executar em localhost uma sessão de pré-conciliação a partir de extrato PDF, OFX, CSV, XLSX ou TXT e documentos de suporte fornecidos pelo usuário. |
| **MUST** | Consumir diretamente a skill `conciliacao-contabil-microentidade` e suas referências como fonte de verdade contábil. |
| **MUST** | Permitir que o usuário informe temporariamente a API Key e selecione um modelo OpenAI compatível, sem persistir a chave. |
| **MUST** | Individualizar os movimentos, aplicar o esquema analítico existente, respeitar as stop conditions e usar somente `classificado`, `pendente`, `transitório` ou `revisar`. |
| **MUST** | Separar interpretação por IA da validação determinística de sinais, totais, duplicidades, status e diferença de saldo. |
| **MUST** | Permitir revisão e correção em sessão e gerar o relatório obrigatório com 14 seções, CSV analítico e DOCX paginado para download. |
| **MUST** | Eliminar dados da sessão após 10 minutos de inatividade, comando explícito de limpeza ou encerramento do serviço local. |
| **SHOULD** | Processar extratos extensos em blocos e consolidá-los sem omitir ou duplicar movimentos. |
| **SHOULD** | Exibir progresso por etapa e mensagens específicas para falhas recuperáveis ou impeditivas. |
| **COULD** | Oferecer PDF quando houver conversor local disponível, sem tornar PDF requisito para concluir o MVP. |

---

## Success Criteria

- [ ] Uma sessão aceita até **500 movimentos identificados** e até **50 MB** na soma de todos os arquivos enviados.
- [ ] Com a API da OpenAI respondendo dentro do timeout configurado, uma sessão dentro dos limites termina ou apresenta falha explícita em até **10 minutos** desde o início da análise.
- [ ] Cada movimento extraído aparece exatamente uma vez no mapa normalizado, salvo duplicidades de origem, que devem ser sinalizadas pelo validador.
- [ ] **100%** dos movimentos normalizados contêm os campos do CSV-modelo e usam um dos quatro status permitidos.
- [ ] O validador determinístico é executado em toda análise e apresenta quantidade, totais, saldo calculado, diferença, pendências e problemas encontrados.
- [ ] Nenhuma diferença aritmética não explicada é apresentada como conciliação concluída.
- [ ] Toda entrada ou saída sem evidência suficiente recebe status prudencial e não é convertida silenciosamente em receita ou despesa definitiva.
- [ ] O relatório contém as **14 seções obrigatórias** na ordem da skill; se uma seção não se aplicar, contém “Não aplicável” e uma justificativa.
- [ ] Uma análise concluída permite baixar pelo menos **um CSV analítico e um DOCX paginado** antes da expiração da sessão.
- [ ] A API Key não aparece em arquivo, banco, `localStorage`, `sessionStorage`, logs ou artefatos exportados.
- [ ] Após **10 minutos de inatividade**, limpeza explícita ou encerramento do serviço, arquivos temporários e resultados deixam de ser recuperáveis pela interface.
- [ ] Chave inválida, modelo incompatível, limite excedido, arquivo não suportado ou ilegível, PDF sem texto, extração incompleta, falha da OpenAI, resposta inválida ou diferença de conciliação produzem estado de erro ou ressalva explícita, nunca relatório falsamente concluído.
- [ ] O launcher local inicia o serviço em loopback, serve o build da interface React na mesma origem e o checklist manual do Verify Gate é aprovado integralmente em `http://127.0.0.1:8000` ou `http://localhost:8000`.
- [ ] Precisão de classificação contra ground truth permanece sem threshold nesta fase, pois nenhuma base contábil independentemente verificada foi fornecida.

---

## Acceptance Tests

| ID | Pattern | Criterion (EARS) | Gate (`kind`) |
|---|---|---|---|
| AT-000 | Ubiquitous | O sistema **shall** vincular a API apenas a `127.0.0.1`, servir a interface compilada na mesma origem e rejeitar hosts ou origens que não sejam de loopback. | manual-ux |
| AT-001 | Event-driven | **When** o usuário informar uma API Key válida, o sistema **shall** consultar e exibir os modelos OpenAI compatíveis disponíveis para aquela chave sem persistir a credencial. | manual-ux |
| AT-002 | Unwanted | **If** a API Key for inválida ou não autorizar a operação, **then** o sistema **shall** exibir erro específico e impedir o início da análise. | manual-ux |
| AT-003 | Event-driven | **When** o usuário enviar arquivos dentro dos limites suportados, o sistema **shall** identificar formatos, tamanho total e condições mínimas de legibilidade antes de chamar o modelo. | manual-ux |
| AT-004 | Unwanted | **If** os arquivos somarem mais de 50 MB ou a extração identificar mais de 500 movimentos, **then** o sistema **shall** interromper a análise e informar o limite excedido. | manual-ux |
| AT-005 | Unwanted | **If** um arquivo estiver protegido, corrompido, em formato não suportado ou for PDF sem camada de texto, **then** o sistema **shall** rejeitar o arquivo com orientação específica e sem gerar resultado contábil. | manual-ux |
| AT-006 | State-driven | **While** uma análise estiver em processamento, o sistema **shall** exibir a etapa atual entre validação de entrada, extração, análise por IA, normalização, validação, consolidação e geração dos downloads. | manual-ux |
| AT-007 | Event-driven | **When** a análise for iniciada, o serviço local **shall** carregar a skill `conciliacao-contabil-microentidade` e as referências necessárias diretamente da pasta do projeto. | manual-ux |
| AT-008 | Event-driven | **When** movimentos forem extraídos, o sistema **shall** normalizar cada registro com todos os campos definidos em `modelo-mapa-movimentos.csv`. | manual-ux |
| AT-009 | Unwanted | **If** a evidência não sustentar classificação definitiva, **then** o sistema **shall** atribuir `pendente`, `transitório` ou `revisar`, explicar a limitação e não classificar automaticamente entrada como receita ou saída como despesa. | manual-ux |
| AT-010 | Event-driven | **When** o mapa normalizado estiver disponível, o sistema **shall** executar `validar_conciliacao.py` e exibir integralmente os totais, diferença, pendências e problemas retornados. | manual-ux |
| AT-011 | Unwanted | **If** o validador encontrar diferença aritmética não explicada, **then** o sistema **shall** impedir a situação `concluído` e indicar pendência de conciliação. | manual-ux |
| AT-012 | Unwanted | **If** o modelo devolver estrutura inválida, **then** o sistema **shall** encerrar a análise com erro explícito, sem nova chamada de reparo e sem gerar relatório final. | manual-ux |
| AT-013 | Unwanted | **If** a OpenAI estiver indisponível, limitar a requisição ou exceder o timeout, **then** o sistema **shall** preservar apenas o estado temporário necessário para informar a falha e permitir nova tentativa dentro da sessão. | manual-ux |
| AT-014 | Event-driven | **When** uma análise for consolidada, o sistema **shall** apresentar as 14 seções na ordem definida pela skill, preenchendo seção inaplicável com “Não aplicável” e justificativa. | manual-ux |
| AT-015 | Event-driven | **When** o usuário corrigir uma sugestão durante a revisão, o sistema **shall** atualizar o resultado em memória e recalcular as saídas determinísticas afetadas antes da exportação. | manual-ux |
| AT-016 | Event-driven | **When** o usuário solicitar download durante uma sessão válida, o sistema **shall** fornecer o CSV analítico e o DOCX paginado correspondentes ao estado revisado atual. | manual-ux |
| AT-017 | Optional | **Where** um conversor PDF local estiver disponível, o sistema **shall** oferecer PDF adicional sem substituir os downloads obrigatórios de CSV e DOCX. | manual-ux |
| AT-018 | State-driven | **While** houver atividade do usuário e a sessão não tiver expirado, o sistema **shall** manter em memória o estado necessário para revisão e download. | manual-ux |
| AT-019 | Event-driven | **When** ocorrerem 10 minutos de inatividade, limpeza explícita ou encerramento do serviço local, o sistema **shall** apagar chave, temporários e resultados e tornar os downloads anteriores indisponíveis pela interface. | manual-ux |
| AT-020 | Ubiquitous | O sistema **shall** manter API Key, conteúdo documental, nomes, valores e dados bancários fora de logs técnicos. | manual-ux |
| AT-021 | Event-driven | **When** a API da OpenAI responder dentro do timeout configurado e a sessão respeitar 500 movimentos e 50 MB, o sistema **shall** concluir ou apresentar falha explícita em até 10 minutos. | manual-ux |
| AT-022 | Unwanted | **If** qualquer etapa impedir resultado íntegro, **then** o sistema **shall** evitar relatório apresentado como concluído e identificar a etapa, a causa conhecida e a ação possível. | manual-ux |

---

## Clarifications

### Session 2026-09-03

- [x] (NFRs) Qual envelope mensurável deve ser suportado pelo MVP? → Até 500 movimentos, até 50 MB somados e até 10 minutos, desconsiderada demora externa além do timeout da OpenAI; integrado em Goals, Success Criteria e Acceptance Tests.
- [x] (Data model / UX flow) Por quanto tempo os resultados permanecem e como o usuário os conserva? → Resultados expiram após 10 minutos de inatividade e o usuário pode baixá-los antes da expiração; integrado em Goals, Success Criteria e Acceptance Tests.
- [x] (Done signal) Qual Verify Gate será usado antes de existir um comando real do projeto? → `manual-ux`, executado na aplicação local com checklist objetivo; integrado em Verify Gate.
- [x] (LLM runtime) Como resolver a ausência de uma skill de prompt engineering no Build? → Reutilizar as instruções contábeis fornecidas como único prompt de análise, consolidar deterministicamente em Python e falhar fechado em schema inválido; integrado em AT-012 e no Design revisado.
- [x] (Runtime local) Onde a aplicação deve ser criada e executada? → No próprio workspace, com React compilado e servido pelo FastAPI na mesma origem de loopback; Lovable e qualquer backend hospedado deixam de ser dependências do MVP.

---

## Verify Gate

```yaml
verify_gate:
  kind: manual-ux
  cmd: "N/A (manual-ux)"
  pass_when: "checklist signed"
  threshold: "—"
  manual_fallback: "Confirmar bind exclusivo em 127.0.0.1; interface e API na mesma origem localhost; rejeição de Host/Origin não local; chave não persistida; seleção de modelo; processamento de arquivos; limites de 500 movimentos e 50 MB; quatro status válidos; execução e exibição do validador; relatório com 14 seções; revisão em sessão; downloads CSV e DOCX; expiração após 10 minutos; limpeza explícita; e erros sem conclusão falsa."
```

---

## Out of Scope

- Login, banco de dados, histórico persistente e SaaS multiusuário.
- Cobrança, quotas e gestão centralizada de consumo.
- Integração direta com bancos, ERPs ou sistemas de escrituração.
- Lançamentos definitivos, assinatura profissional ou encerramento contábil autônomo.
- Geração automática de balancete, BP, DRE ou DLPA como conclusão definitiva.
- Edição colaborativa ou revisão em tempo real por várias pessoas.
- OCR avançado para PDFs digitalizados sem camada de texto.
- Processamento simultâneo de grandes lotes ou mais de uma sessão de análise por vez.
- Provedores de IA diferentes da OpenAI no MVP.
- PDF como formato obrigatório de exportação.

---

## Constraints

| Type | Constraint | Impact |
|---|---|---|
| Technical | Interface React criada no workspace, compilada localmente e servida pelo FastAPI em `127.0.0.1:8000`; `localhost:8000` é alias aceito. | A aplicação não pode depender do Lovable nem de backend hospedado para servir, processar ou persistir a sessão. |
| Technical | A skill `conciliacao-contabil-microentidade` e suas referências são a fonte de verdade contábil. | Alterações de regra devem ocorrer no bundle, evitando prompts concorrentes ou divergentes. |
| Technical | `validar_conciliacao.py` deve conferir o mapa normalizado. | A resposta da IA não pode substituir validação aritmética e estrutural. |
| Technical | API Key apenas em memória; proibido gravá-la em `.env`, arquivo, banco, storage do navegador, log ou exportação. | A credencial precisa ser transmitida somente entre interface local e serviço local durante a sessão. |
| Technical | Sem persistência; expiração após 10 minutos de inatividade, limpeza ou encerramento. | Temporários e resultados precisam de ciclo de vida explícito e download antes da expiração. |
| Technical | Formatos de extrato: PDF com texto, OFX, CSV, XLSX e TXT. | Arquivos corrompidos, protegidos, incompatíveis ou PDFs apenas digitalizados devem ser rejeitados de forma orientada. |
| Resource | Uma análise por vez, com até 500 movimentos e 50 MB por sessão. | Não é necessário projetar concorrência ou fila de lotes no MVP. |
| Other | O extrato é evidência financeira, não substituto da documentação econômica. | Ausência de suporte exige status prudencial e impede classificação definitiva. |
| Other | A decisão contábil permanece sob responsabilidade profissional. | Toda classificação e lançamento devem ser rotulados como sugeridos até revisão. |
| Other | O conteúdo necessário será enviado à OpenAI. | A interface deve informar esse envio antes do processamento. |
| Other | A data-base normativa é a contida no bundle local. | A aplicação não pode afirmar atualização normativa posterior sem nova fonte verificada. |
| Timeline | N/A — nenhum prazo de entrega foi fornecido. | Planejamento não deve fabricar cronograma. |

---

## Technical Context

| Aspect | Value | Notes |
|---|---|---|
| **Deployment Location** | Workspace local; frontend em `web/`; serviço em `service/`; bundle em `conciliacao-contabil-microentidade/`; URL canônica `http://127.0.0.1:8000` | O serviço precisa ler o bundle do filesystem, executar Python localmente e servir o build React na mesma origem. |
| **KB Domains** | NBC TG 1002, ITG 1000, conciliação bancária, competência, plano de contas, documentos de suporte e demonstrações de microentidades | Consultar as referências apontadas por `SKILL.md` conforme o tipo de movimento e saída. |
| **IaC Impact** | None | Não há nuvem, banco, autenticação ou recurso hospedado no escopo do MVP. |
| **LLM Prompts** | true | O runtime monta contexto a partir da skill, envia movimentos e documentos ao modelo OpenAI escolhido e exige saída estruturada para relatório assistido por LLM. |

---

## Assumptions

| ID | Assumption | If Wrong, Impact | Validated? |
|---|---|---|---|
| A-001 | O computador de execução terá versões compatíveis de Node.js e Python. | A aplicação local ou o validador não iniciará; o Design deverá definir pré-requisitos e diagnóstico. | no |
| A-002 | A API da OpenAI permitirá listar os modelos acessíveis pela chave informada. | A caixa de seleção precisará usar uma lista compatível definida localmente ou entrada manual controlada. | no |
| A-003 | Os extratos PDF do MVP possuirão camada de texto extraível. | PDFs digitalizados serão rejeitados, pois OCR avançado está fora do escopo. | yes — constraint confirmed |
| A-004 | O ambiente local permitirá criar temporários e apagá-los ao expirar a sessão. | A garantia de não persistência ficará comprometida e a aplicação deverá bloquear o processamento. | no |
| A-005 | O DOCX de referência é autoridade visual e estrutural, mas não ground truth contábil. | Se for tratado como ground truth, avaliações de precisão poderão validar classificações não verificadas. | yes — observed and recorded |

---

## Clarity Score Breakdown

| Element | Score (0-3) | Notes |
|---|---:|---|
| Problem | 3 | Dor, usuários afetados e impacto estão específicos. |
| Users | 3 | Contador e auxiliar têm papéis e necessidades definidos. |
| Goals | 3 | Prioridades e limites do MVP estão acionáveis. |
| Success | 2 | Comportamentos, limites, prazo e privacidade são observáveis; precisão contábil contra ground truth não possui threshold por ausência de base verificada. |
| Scope | 3 | Entradas, saídas, responsabilidade, retenção e itens excluídos estão explícitos. |
| **Total** | **14/15** | |

Minimum to proceed: **12/15**.

---

## Open Questions

None - ready for UX Review.

---


## Next Step

Execute o **SDD UX Review by RDD**.
