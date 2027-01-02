---
name: sdd-design
description: Fase 2 do SDD Open — cria a arquitetura e a especificação técnica numa passada só, com decisões registradas (ADRs inline), manifest de arquivos, varredura de landmines do playbook por superfície, padrões de código prontos para copiar e estratégia de testes, gravando sdd/features/DESIGN_{FEATURE}.md. Use quando o DEFINE estiver pronto ou o usuário disser /sdd-design.
compatibility: Requer bash >= 3.2 e git >= 2.20; roda sdd/bin/playbook-lint.sh --grep por superfície do manifest.
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "2.21.0"
  updated: "2027-01"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
  fase: "2"
---

# sdd-design — Fase 2

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-design v2.21.0 · jan/2027`

**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-design --versao 2.21.0` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.

**Projeto sem `sdd/bin/` (sem o `init`) ou sem acesso aos arquivos (claude.ai, ChatGPT)?** Siga `web/MODO_WEB.md`
desta skill; os caminhos que ele cita (`references/`, `assets/`) são os de dentro de `web/`.

Plano + especificação + decisões num documento. O DESIGN diz **como** construir o que o
DEFINE contratou — e é o último ponto em que mudar de abordagem é barato.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Ler | 1 |
| 2 | Decisões | 2 e 3 |
| 3 | Componentes e arquivos | 4 e 4.5 |
| 4 | Fluxo, testes e erros | 5, 5.5, 5.7, 5.8 e 6 |
| 5 | Gravar | 7 |
| 6 | Conferir | 8 |

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `Design: ✅ 1 Ler · ▶️ 2 Decisões · ⬜ 3 Componentes e arquivos · ⬜ 4 Fluxo, testes e erros · ⬜ 5 Gravar · ⬜ 6 Conferir`
   (✅ concluída, não só visitada · ▶️ a de agora · ⬜ por fazer · ⏸️ parada · ➖ pulada). Ao voltar a uma
   etapa, o motivo vai em Agora. Com `bash sdd/bin/roadmap.sh codigo <FEATURE>` saindo 0 (rode uma vez, ao começar a
   fase; `<FEATURE>` é o dos documentos, com `_s<m>` na fatia), a linha termina com o código da linha `CODIGO:`
   (ex.: `· F59.1/s2`); com outra saída, ou sem o script, nada muda.
2. **O que foi feito** — frases curtas, sem saída de comando; registra em 1 linha a escolha do aluno.
3. **Agora: etapa N — nome** — 2 a 4 frases. Antes de algo demorado, diga o que vai rodar e que o aluno
   não precisa responder.
4. **Sua decisão** — autorização: a pergunta em negrito e as opções com o efeito de cada uma, a
   recomendada primeiro e com o porquê, sempre **não sei**, nunca **Outro**. Pergunta aberta: a pergunta
   em negrito e como responder, com a saída "não sei". Várias de uma vez: numeradas.
5. **Próximo passo** — uma linha, até 100 caracteres: o que acontece depois da resposta.

- Uma etapa por resposta: termine na decisão e pare.
- Termo técnico só com a explicação junto, na primeira vez, inclusive os do Status.
- Código de frente, fatia, tarefa ou decisão (F62, s2, AT-005, D-4) sempre com uma frase curta do que é, toda vez que aparece, não só na primeira: "a F62 (a fila que não perde detalhe)", "a s2 (o verbo `decisao`)". Nas opções de uma pergunta, o código vai no fim, entre parênteses (item 5 do `PERGUNTA_DECISAO.md`).
- Saída de comando nunca crua: quantos, quais, o que preocupa; nomes até 10, com "e mais N". Comando só
  quando o aluno precisa rodá-lo, um por passo numerado, com o que esperar na tela.
- Explique o porquê com o motivo do aluno, em vez de mencionar passos da skill ("conforme o passo N").
- Resposta que não casa com nenhuma opção ⇒ responda a dúvida e repita as opções.
- Parada: Status com ⏸️, o motivo em uma frase, onde a ação acontece, passos numerados com o resultado
  esperado, o que **não** foi feito e, se o aluno tem algo a fazer, "Quando terminar, me peça de novo,
  eu continuo daqui."
- No fecho da fase, o resumo de etapa vem depois do Status; a pergunta dele segue o mesmo formato.

## Entrada

`/sdd-design sdd/features/DEFINE_{FEATURE}.md`

## Processo

**Custo da fase.** Ao começar, rode `bash sdd/bin/marca-fase.sh inicio design <FEATURE>`; no encerramento,
antes do resumo de etapa, `bash sdd/bin/marca-fase.sh fim design <FEATURE>`. Sem terminal, ou sem o script no
projeto, siga sem a marca (o porquê está em `sdd/templates/fragments/MARCA_FASE.md`).

### 1. Contexto

**Antes de tudo, o DEFINE pode seguir?** Rode `bash sdd/bin/verify-gate.sh --checar <DEFINE>`, antes de escrever
qualquer documento:
- **0** ⇒ siga; repasse em 1 frase o aviso de revisão sem linha, se vier.
- **5** ⇒ pare e diga o motivo em palavras (dúvida aberta, revisão NBC, RTC ou IRPF sem terminar, achado sem decisão) e o
  comando que o script indicou. Exceção: se o motivo é só `GOVERNANÇA NÃO REVISADA` e o DEFINE **não tem** a linha
  `Governança` (é de versão anterior), avise que o build vai parar nela e siga.
- **64** ⇒ o DEFINE não tem Verify Gate válido: volte ao Define.
- **Sem `sdd/bin/`**, ou com programas antigos nele (`grep -c revisoes-define sdd/bin/verify-gate.sh` **ou**
  `grep -c IRPF sdd/bin/revisoes-define.py` dá 0 ou não acha o arquivo) ⇒ confira lendo a tabela do
  `## Technical Context` (linhas `Revisão NBC`, `Revisão RTC` e `Revisão IRPF`) e, em `sdd/reviews/`, os relatórios
  `NBC_REVIEW_<F>.md`, `RTC_REVIEW_<F>.md` e `IRPF_REVIEW_<F>.md`. É a mesma conferência do script; pare se:
  - a linha diz `pendente`, `falhou` ou outra coisa que não é `N.A. — <motivo>`, `dispensada — <motivo>` ou o nome do
    relatório;
  - a linha é `N.A.` sem motivo, ou dispensa sem motivo, sem nome ou sem data válida na nota;
  - a linha cita um relatório que não é o deste DEFINE (`NBC_REVIEW_<F>.md`, `RTC_REVIEW_<F>.md`,
    `IRPF_REVIEW_<F>.md`) ou que falta em `sdd/reviews/`;
  - um relatório da feature, citado ou não (vale também com a linha `N.A.` ou `dispensada`), não se lê, ou, fora de
    bloco de código: não tem `**Resultado:**` com `REVISADO`, `NAO_SE_APLICA` ou `FORA_DA_JURISDICAO`; não tem a
    seção `## Achados`; em `REVISADO`, não tem a seção `## Vereditos por AT` (relatório cortado); tem título de
    achado fora de `### A<n> · <AT-nnn|novo> · <veredito> · <tipo> · <força>` (sem o tipo, só no relatório NBC
    antigo); ou tem linha `**Decisão:**` fora de um achado, ou duas no mesmo;
  - um achado está sem decisão (`aplicar`, `recusar` ou `adiar`), sem quem decidiu, sem data e hora em UTC que
    existam (`AAAA-MM-DDTHH:MMZ`), recusado sem motivo, adiado sem motivo (exceto no relatório NBC antigo, de
    títulos sem o tipo), ou aplicado num conflito (com `Leitura A`/`Leitura B`) sem a `Leitura escolhida`.
  DEFINE sem as linhas ⇒ só avise.

Leia o DEFINE, o `UX_REVIEW_{FEATURE}.md` se existir, `sdd/templates/DESIGN_TEMPLATE.md`,
`AGENTS.md`, `sdd/config.yaml` (camadas em `layers:`) e `## Sempre` do playbook. Explore o
código: como o projeto já resolve problemas parecidos? Que convenções valem?

**Sem acesso, não finja:** não diga que leu, inspecionou, escreveu, gravou ou rodou o que não leu, inspecionou,
escreveu, gravou ou rodou; sem o código à vista, não invente caminho, comando nem biblioteca, nem agente.
Sem código e sem a stack escrita no projeto (`AGENTS.md`, `sdd/config.yaml`, README), pergunte a stack e a estrutura mínima (pastas, linguagem, como roda) antes do File Manifest; projeto novo só depois de a stack ser
confirmada.

**Contexto de domínio.** A linha `CONTEXTO de domínio` do DEFINE cita `contexto/<slug>.md`? Leia o
arquivo (`sdd/contexto/<slug>.md`): as `## Regras vigentes` são o que o código já impõe, e o DESIGN não
as contraria sem uma decisão registrada. Rode `bash sdd/bin/contexto-lint.sh --validade sdd/contexto/<slug>.md`:
exit 1 (vencido) vira um aviso no DESIGN, nunca uma trava. Os termos da linha `sup:` do CONTEXTO entram
na varredura de landmines do passo 4.5.

**Papel de surface em aberto trava.** Na tabela `| Surface (funcional) | Papel | …` da seção
`## Surface Assignment` do `UX_REVIEW` (não na tabela 60/30/10), uma célula `Papel` que não é exatamente
um de destaque, operacional ou sobreposição — inclusive o texto do template com os 3 juntos —, ou uma
pergunta de surface pendente em `## Open UX Questions`, é papel em aberto: pare antes de escrever e
pergunte — o Design não decide isso sozinho:

**Sua decisão** — [D2 · muda o produto] **Qual o papel da surface "lista de pedidos"?**
- **operacional** (recomendado) — é uma lista longa: fundo sóbrio e itens sem destaque, para ler rápido.
- **destaque** — vira a primeira coisa que a pessoa vê, com a cor de destaque do projeto.
- **sobreposição** — abre por cima da tela (janela ou painel lateral).
- **não sei** — mostro um exemplo de cada papel nesta tela.

Extraia o flag **LLM Prompts** do DEFINE. Ausente ou em branco → ambíguo: pergunte antes de
seguir. Com `false`, rode um re-check silencioso (nomes de provedor, "prompt", paths de
prompt no escopo); hits → pergunte: corrigir o DEFINE, confirmar falso positivo, ou virar o
flag neste DESIGN, anotando no Revision History na forma `LLM Prompts: false → true` (ou `true → false`): é essa forma
que o `design-lint.py` lê para saber o flag que vale. Com o encadeamento ligado
(`bash sdd/bin/sdd-fluxo.sh estado` sai 0), essas perguntas são de rotina: flag ausente vira `true`
(o lado conservador), re-check com hits vira `true`, e os ajustes de verificabilidade que a revisão do
DESIGN propõe (o contrato de aceite, `sdd-build/references/contexto-fresco.md`, modo `contrato`) são aceitos; cada uma vira uma linha `[auto] <decisão> — porque <…> · para
desfazer: <…>` em Revision History e no recibo **Decidi sozinho**. Desligado, essas perguntas são
feitas como hoje, com a marca `[auto · de rotina]`.

### 2. Arquitetura

Diagrama ASCII do sistema, componentes, fluxo de dados, pontos de integração externos.
Diagrama primeiro: desenhar clareia o pensamento.

### 3. Decisões (ADRs inline)

Para cada escolha significativa:

```markdown
### Decision N: {Nome}
| **Status** | Accepted | · | **Date** | YYYY-MM-DD |
**Context:** por que a decisão foi necessária
**Premissas:** - <o que supõe> — origem: codigo `arquivo:linha` · estado: conferida   (ou `nenhuma`)
**Choice:** o que fazemos
**Rationale:** por quê
**Alternatives Rejected:** 1. … — rejeitada porque … · 2. …
**Consequences:** o trade-off que aceitamos · o que ganhamos
```

**Premissas.** Decisão que depende de comportamento externo ou de dado lista, separado do Context, uma premissa por
linha, com a origem e a evidência da `sdd-investigar` (`codigo` → `arquivo:linha`; `dados` → a consulta; `documentado`
→ o link ou `documento §seção`; `informado` → quem e a data) e o estado (`conferida` ou `pendente`); senão, `nenhuma`.
Premissa `pendente` numa decisão de risco (migration, edge, cron, escrita em dado de produção, login, dinheiro, dado
de terceiros) ⇒ antes de gravar, ofereça a **sondagem só leitura** (`[D1 · não se desfaz]`: usa a credencial do
banco), com estas travas: mostre a consulta antes de rodar e peça o OK da pessoa; só leitura (nunca grava, apaga nem
altera esquema); uma consulta por premissa; o resultado só em contagem ou formato, nunca o valor de um registro; a
credencial de conexão nunca vai ao DESIGN, à consulta mostrada nem ao trace. Recusada ou sem acesso, a premissa fica
`pendente`; sem banco ou sem terminal, entregue a consulta pronta para a pessoa rodar.

Decisões são permanentes: documente o **porquê**, não só o quê. O título `### Decision N: <nome>` é
contrato de máquina: o `design-lint.py` o confere e o `bash sdd/bin/docs-extract-decisions.sh` o lê para
montar o índice `docs/adr/index.md` (um título renomeado tira a decisão do índice).

### 4. File Manifest

| # | Arquivo | Ação | Propósito | Dependências |
|---|---|---|---|---|

Todo arquivo a criar ou modificar. Sem dependência circular. Cada arquivo deve funcionar
sozinho. Nenhuma coluna nova: dois scripts leem estas colunas.

**`## Tarefas em palavras simples`** (logo depois do manifest, `| # | O que muda | Pronto quando |`): uma linha por `#` do
manifest. É o que o cartão de retomada mostra antes de cada tarefa do Build. O que muda para a pessoa e o que dá para ver ou
conferir quando a tarefa termina, cada texto com até 160 caracteres, sem nome de arquivo nem termo do método; o exemplo está
no molde. O lint reprova `#` que falta ou sobra, texto vazio e texto longo; se é claro, só uma pessoa diz.

**`## Recuperação`** (logo depois do manifest, `| # | Efeito | Como desfazer | Reversível? |`): exigida por efeito, não
pelo número de camadas. Uma linha com o `#` do manifest para cada arquivo em `supabase/migrations/`, em
`supabase/functions/` ou no glob `layers: sql:` (o lint reprova a falta), e para todo cron e toda escrita em dado de
produção. Reversível? é `sim` ou `não`; a operação irreversível leva a estratégia em Como desfazer (backup antes, com a
restauração conferida; publicação em duas etapas; janela). Sem efeito: `N.A. — <motivo>`.

**`## Interfaces entre camadas`** (logo depois de Integration Points, `| Interface | Assinatura | Formato da resposta |
Quem chama | Criada em (# do manifest) |`): exigida quando o manifest toca 2 ou mais camadas de `layers:`; uma linha
por fronteira, `Criada em` = o `#` que a cria ou `existente`. Com 1 camada: `N.A. — <motivo>`.

### 4.5. Varredura de landmines (obrigatória, read-only)

Para cada superfície do manifest (nome de arquivo, tabela, comando, conceito central):

```bash
sdd/bin/playbook-lint.sh --grep "<termo>" sdd/playbook.md   # exit 1 = 0 hits (normal)
```

O `--grep` mostra só o começo de cada entrada. Para cada `LM-nnn` que ele devolver, **abra a entrada
inteira** (`grep -F '[LM-nnn]' sdd/playbook.md`) e a ficha que ela aponta em `→ ficha:` (se houver), e
leia o **Do instead** inteiro antes de decidir o veredito: o gancho do índice não basta. Inclua na
varredura os termos do `sup:` do CONTEXTO de domínio (passo 1).

Toda landmine que casar entra na seção **`## Landmines aplicáveis`** com veredito
**✔ tratado** (como, ou qual arquivo do manifest trata) ou **N.A.** (por que não se aplica).
Zero achados → `varredura rodada em YYYY-MM-DD, 0 aplicáveis`. **Nunca omita a seção.**
Nunca escreva no playbook a partir daqui.

### 5. Code Patterns

**Cite o padrão que já existe, não cole o código dele.** Se o projeto tem patterns em `sdd/patterns/`
(formato em `sdd/patterns/README.md`), cite-os na forma canônica e declare o que foi adaptado; se o padrão
está no código, cite `arquivo:linha` e o que muda:

`**Pattern:** \`patterns/<x>.md §Esqueleto\` (validado_em AAAA-MM-DD) — adaptações: <o que muda, ou "nenhuma">`

Depois de gravar, rode `bash sdd/bin/patterns-lint.sh --design sdd/features/DESIGN_{FEATURE}.md`: exit 2
⇒ um pattern citado está vencido (mais de 90 dias) ou com âncora morta — revalide-o ou deixe de citá-lo.
Escreva snippet só quando não há padrão para citar: o trecho novo que o Build vai copiar. Sem pattern para a camada,
escreva o snippet e registre `candidato a pattern: <camada>`.

**Seções condicionais.** Agent Assignment, Configuration e Observability são preenchidas quando há quem as leia: a
fase Build, quando o harness tem agentes especialistas; o código que lê chave, variável ou arquivo de configuração
novo; quem acompanha log, métrica ou alerta do que a feature faz. Sem consumidor, escreva `N.A. — <motivo>` e mantenha
a seção. Components e Integration Points são sempre preenchidas.

### 5.5. LLM Prompts (só se `true`)

Copie a seção de `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md` para o DESIGN, entre os padrões de código e o fluxo de
dados, e preencha: 1 linha por prompt de produção previsto (arquivo do manifest, `Tipo` `one-shot` × `loop` — o processo
re-prompta o modelo com base na própria saída anterior? então `loop`) e um bloco de contrato por linha: tom/audiência do
DEFINE, formato de saída derivado do consumidor, fallback aprovado, material de referência concreto, provedor/modelo já
decididos, Autônomo?, Verification interna e Eval mínimo pré-ship. O `design-lint.py` do passo 8 confere as colunas e os
campos. Não escreva o prompt nem chame skill de prompt aqui: a fase Build faz isso, com o contrato em mãos.

Ferramenta que a IA chama também é linha do inventário, de `Tipo` `ferramenta` (liste toda ferramenta do File Manifest que a
IA chama), com o bloco `#### Ferramenta N:` (N = o # da linha) preenchido a partir do molde do fragmento: Efeito,
Reversível?, Alternativa só leitura, Confirmação humana (obrigatória quando Reversível? é não), Argumentos com efeito
externo com a validação em código de cada um, Usada por.

### 5.7. Segurança

Preencha a seção `## Segurança` do template com os 5 itens, nesta ordem (N.A. com o motivo quando não se aplica):
onde mora cada segredo · quem vê e quem muda cada tabela · credencial de cada agente ou integração · cabeçalhos e
CORS do host · itens aplicados no Define. Para o item 5, leia a linha `Segurança` do DEFINE: cada `Snn` aplicado
traz o campo `evitar` da ficha do catálogo da `sdd-seguranca` (`references/CATALOGO_SEGURANCA.md`), escrito como
a decisão **deste** projeto (o nome da tabela, a variável, a origem permitida), não copiado. A seção é aviso, não
trava: o `design-lint.py` do passo 8 avisa quando o DEFINE tem item aplicado e a seção falta.

### 5.8. Desempenho

Preencha a seção `## Desempenho` do template pelo **modo Design** da skill `sdd-desempenho-banco`: leia a linha
`Desempenho` do DEFINE; N.A. ⇒ uma linha com o motivo; senão, cada ficha de "fichas para o Design" vira a decisão
**deste** projeto a partir do `evitar` da ficha (`references/CATALOGO_DESEMPENHO.md`): índice em toda chave
estrangeira e em toda coluna de política, `(select auth.uid())`, `to authenticated`, paginação. A seção é aviso,
não trava.

### 6. Estratégia de testes

| Tipo | Escopo | Ferramenta | Meta |
|---|---|---|---|

Cubra cada AT do DEFINE. O gate composto (se houver) é listado aqui com um bloco por AT.

**Sabotagens:** declare aqui, antes do código, como estragar o trecho que cada AT de superfície de risco protege (dado,
dinheiro, acesso, publicação, disponibilidade: o critério do `sdd/review/CRITERIO_DANO.md`), uma por AT desses e pelo
menos uma por feature. O trecho a trocar aparece exatamente 1 vez no arquivo; a `sdd-build` roda cada linha numa cópia
descartável e espera o teste do AT vermelho (`web/references/disciplina-de-teste.md` da `sdd-build`).

| AT | Arquivo | Trocar | Por | O que o teste deve acusar |
|---|---|---|---|---|

### 7. Gravar

`sdd/features/DESIGN_{FEATURE}.md`, Status `Ready for Build`.

### 8. Conferir

`python3 sdd/bin/design-lint.py sdd/features/DESIGN_{FEATURE}.md` sobre o arquivo gravado: títulos
`### Decision N: <nome>` em sequência; o manifest lido como o `sdd-drive.sh` lê (a 1ª tabela, com `File` ou `Arquivo`
no cabeçalho, `#` inteiro e único, `**Total Files:**` igual às linhas de dados, dependências pela coluna
`Dependencies` e sem ciclo); `## Landmines aplicáveis` com linha de tabela ou `0 aplicáveis`; `## Testing Strategy`
com linha de tabela; o Status começando por `Ready for Build`; `## LLM Prompts` quando o flag que vale é `true`, com o
inventário completo; migration ou edge do manifest com a linha em `## Recuperação` (com `#` que existe, Reversível?
`sim` ou `não` e Como desfazer escrito); 2 ou mais camadas com `## Interfaces entre camadas`; `## Tarefas em palavras
simples`, quando existe, com todo `#` do manifest e cada texto de 1 a 160 caracteres; nenhum placeholder. Bloco
cercado e comentário não contam. Vermelho ⇒ corrija o DESIGN e rode de novo antes de entregar.
Os `⚠️` não reprovam: item de segurança aplicado no Define sem a seção `## Segurança`, AT do DEFINE que o DESIGN não
cita, decisão sem algum campo do ADR, DESIGN sem `## Tarefas em palavras simples`, documento acima de 800 linhas. Trate cada um e rode de novo.

## Review adversarial do DESIGN (recomendado)

É o ponto de **maior retorno** de uma revisão externa: mudar a abordagem custa pouco aqui e
muito depois do código. Uma engine do registry **revisa** o DESIGN e **outra audita** a revisão, em
cadeia — o revisor primeiro, o auditor depois, nunca os dois em paralelo (dois revisores lado a lado
acham menos que revisor e auditor encadeados). Commite o DEFINE e o DESIGN antes e rode:

```bash
bash sdd/bin/adversarial-review.sh --feature {FEATURE} \
  --paths "sdd/features/DEFINE_{FEATURE}.md sdd/features/DESIGN_{FEATURE}.md"
```

As engines vêm de `review.revisor1` e `review.auditor` (`sdd/config.yaml`) ou, com o slot vazio, do `git config`
deste computador (`sdd.revisor1`, `sdd.auditor`). Vazios nos dois (exit 64 "nenhum revisor"), ou exit 65 por
credencial de uma engine, não pergunte "quais engines": ofereça a skill `sdd-configurar-revisores`, que mede o
computador e conduz o aluno:

**Sua decisão** — [D2 · muda o produto] **Configuro agora quem revisa e quem audita?**
- **configurar agora** (recomendado) — a skill `sdd-configurar-revisores` mostra o que este computador já tem e conduz
  passo a passo (uns 10 minutos); depois a revisão roda daqui.
- **uma engine só nesta revisão** — a mesma engine revisa e audita (`--reviewer <engine> --um-engine`: sem a
  engine na flag, o script para em "nenhum revisor"); fica registrado
  "diversidade: nenhuma".
- **seguir sem revisão** — nada roda agora; na publicação, você escreve o motivo.
- **não sei** — explico em 2 frases o que a revisão confere e quanto custa.

 Exit 0 ⇒ passe a pasta ao `bash sdd/bin/sdd-fluxo.sh loop --review <pasta> …`; 65 a 68 ⇒
repasse o `RESULTADO:` e o `→` (credencial, CLI ausente, auditor igual ao revisor, resposta fora do
formato — que nunca é "zero achados"). Na revisão do DESIGN, o revisor recebe também o
guia `sdd/review/prompts/v2/reviewer-design.md` (classes do que procurar, severidade pelo dano, zero achados válido).
Toda nota recebe **APLICADA · REBATIDA_EVIDENCIA (com arquivo:linha) · REBATIDA_ESCOPO** num registro só: o ledger da
revisão (`sdd/reviews/LEDGER_REVISAO_{FEATURE}.md`), com `rodada=D<n>` (D1, D2…) e, na coluna `classe` (a última),
a linha `classe:` do achado no `reviewer.md`, ou `—` sem ela (o achado `N<n>` do auditor). Nunca descartada em
silêncio. Depois,
`bash sdd/bin/sdd-fluxo.sh loop --review <pasta> --ledger sdd/reviews/LEDGER_REVISAO_{FEATURE}.md --rodada D<n>
--design sdd/features/DESIGN_{FEATURE}.md`: CONTINUAR ⇒ corrija e rode a rodada seguinte; PRONTO ⇒ ele grava no ledger a
conclusão com o hash do DESIGN, que o `seguir` e a release leem. Edite o DESIGN depois da conclusão e o `seguir` pede a
rodada seguinte. O `## Advisor Ledger` do DESIGN (`sdd/templates/fragments/ADVISOR_CONSULT.md`) é o registro da revisão
sem os scripts: a sessão nova abaixo e o modo web. Com uma engine só, rode com `--um-engine`: a revisão registra
`diversidade: nenhuma` — mais fraca, mas honesta. Sem engine nenhuma, use uma **sessão nova** do
agente como revisor. Se esta sessão não abre o papel fresco
sozinha, grave o brief em `sdd/reports/briefs/BRIEF_revisor-design_{FEATURE}.md`, rode
`bash sdd/bin/sdd-fluxo.sh despachar revisor-design {FEATURE} sdd/reports/briefs/BRIEF_revisor-design_{FEATURE}.md`
e pare no exit 40, repassando a parada que ele imprime. Se a revisão é exigida:
`bash sdd/bin/sdd-fluxo.sh review-design sdd/features/DESIGN_{FEATURE}.md` (0 exigida · 1 dispensável ·
64 manifest ilegível: rode assim mesmo e registre o motivo).

## Quality Gate

```text
[ ] Diagrama claro · decisões com rationale · manifest completo, sem ciclos
[ ] ## Landmines aplicáveis presente (✔ tratado / N.A. por achado, ou "0 aplicáveis")
[ ] Code patterns prontos para copiar; patterns citados na forma canônica e patterns-lint.sh --design sai 0, ou candidato registrado
[ ] CONTEXTO de domínio lido (se citado) e --validade rodado; nenhum papel de surface em aberto
[ ] Landmines: entrada inteira aberta para cada LM do --grep
[ ] Premissas com origem e estado nas decisões que dependem de fora; sondagem oferecida, com as travas, na pendente de risco
[ ] ## Recuperação para cada efeito persistente; ## Interfaces entre camadas com 2+ camadas (ou N.A. com motivo)
[ ] Estratégia de testes cobre todos os ATs
[ ] LLM Prompts: se true, inventário 100% + contrato por linha; se false, re-check com zero hits
[ ] ## Segurança com os 5 itens; cada item aplicado no Define com o "evitar" da ficha como decisão deste projeto
[ ] ## Desempenho: N.A. com motivo, ou cada ficha listada no DEFINE como decisão deste projeto
[ ] Resposta fechada com o resumo de etapa (fragments/RESUMO_ETAPA.md)
```

## Por que cada regra existe

- **Títulos `### Decision N:` fixos** — outras ferramentas leem as decisões por esse título; renomear
  para "Decisão 1" ou "ADR-1" faz o `design-lint` reprovar e quem lê as decisões deixar de achá-las.
- **Manifest sem ciclo e com `Total Files`** — com dependência circular não existe ordem de build
  possível; o total confere que nenhuma linha se perdeu.
- **Varredura de landmines sempre registrada, mesmo com 0 achados** — "0 aplicáveis" escrito prova que
  a varredura rodou; a seção ausente não distingue "rodou e não achou" de "esqueceu".
- **O DESIGN não escreve o prompt de produção** — escreve o contrato (tom, saída, fallback); o texto
  final sai no Build, pela skill de prompt, em vez de virar rascunho congelado no documento.
- **Revisão por outro vendor aqui, antes do código** — é o último ponto em que mudar de abordagem custa
  uma edição de texto; depois do build, custa reescrever.
- **A entrada inteira da landmine, não o gancho** — o `--grep` corta a linha; o que evita o erro está no
  **Do instead**, que fica no fim da entrada.
- **Papel de surface em aberto é pergunta, não escolha do Design** — destaque ou operacional muda o que a
  pessoa vê primeiro; decidir isso sem ela é decidir o produto.
- **Pattern citado com data e lint** — um esqueleto que ninguém conferiu há meses ensina a copiar o código
  de antes; o limite de 90 dias obriga a olhar de novo.
- **`design-lint` no arquivo gravado** — conferir o rascunho na conversa não prova o arquivo que o Build
  vai ler.

## Encerramento (obrigatório)

Feche com o **resumo de etapa** (`sdd/templates/fragments/RESUMO_ETAPA.md`); o 🏃 é
`/sdd-design`.

**Próximo passo:** `/sdd-build sdd/features/DESIGN_{FEATURE}.md`

### Fluxo encadeado

Ao fechar, rode `bash sdd/bin/sdd-fluxo.sh seguir <fase> <DEFINE> <próxima>` só quando a linha
"Nesta skill" abaixo nomeia o `seguir` (contrato em `sdd/templates/fragments/FLUXO_ENCADEADO.md`).
Exit 0: escreva a linha de transição que o script imprimiu, o recibo **Decidi sozinho** (se houver) e
chame a próxima fase nesta sessão. Exit 1 com `encadeamento desligado`: só o Próximo passo acima, sem
repassar a linha. Exit 1 por outro motivo: diga o motivo em 1 frase e mostre o Próximo passo. Exit 64:
repasse a saída e trate como desligado. A pergunta `[auto · de rotina]` com o encadeamento ligado
vira a opção recomendada e uma linha do recibo; as marcadas D1 a D5 continuam perguntadas. "Pare"
desliga nesta chamada (`--parar`).

Nesta skill: `seguir design sdd/features/DEFINE_{FEATURE}.md build`, depois da revisão do DESIGN
quando `bash sdd/bin/sdd-fluxo.sh review-design sdd/features/DESIGN_{FEATURE}.md` diz que ela é
exigida (exit 0 ou 64); o `seguir` confere a conclusão no ledger da revisão (com o hash do DESIGN atual) ou, sem ela,
o Advisor Ledger.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
