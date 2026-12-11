---
name: sdd-roadmap
description: Conduz a fila de frentes do projeto (sdd/ROADMAP.md, a ordem das frentes, features e fatias acima de uma feature) - "onde estou?", o que vem agora, incluir uma frente ou uma feature, reordenar, encerrar, descartar (lembrando quem depende), adotar a fila num projeto que ainda não tem, revisão semanal e onde entra uma ideia nova. Lê pelo roadmap.sh e grava só pelo roadmap-gravar.sh, que muda a fila num commit sobre a branch padrão do remoto, com um OK antes de enviar. Use quando o usuário disser /sdd-roadmap, "onde estou", "o que eu faço agora", "qual a próxima frente", "põe isso na fila", "muda a ordem", "encerra a frente", "descarta a frente", "quero começar a usar a fila", e quando a sdd-new-session abrir uma frente num projeto com a fila.
compatibility: Requer bash >= 3.2, git >= 2.20 e python3 >= 3.9, com o sdd/bin/ do SDD Open no projeto.
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "1.4.0"
  updated: "2026-12"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
  fase: "cross"
---

# sdd-roadmap — a fila de frentes

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-roadmap v1.4.0 · dez/2026`

A fila (`sdd/ROADMAP.md`, na branch padrão) guarda só o que uma pessoa decide: a ordem das frentes, as features de
cada uma, a dependência, a branch, a próxima fatia, o porquê e a decisão de encerrar ou descartar. O estado (fase,
fatias publicadas, aberta ou não) **nunca** se escreve: `bash sdd/bin/roadmap.sh estado` o deriva do repositório a
cada chamada. Doc: `docs/pt-BR/fronts-queue.md`.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | O que acontece |
|---|---|---|
| 1 | Ler | `roadmap.sh estado`, `proximo` e `lint`: a fila como está |
| 2 | Decidir | a mudança, em palavras, com quem ela afeta |
| 3 | Mostrar | o gravador sem `--push`: a mudança linha a linha, nada enviado |
| 4 | Gravar | o OK e o gravador com `--push` |

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `Roadmap: ✅ 1 Ler · ▶️ 2 Decidir · ⬜ 3 Mostrar · ⬜ 4 Gravar`
   (✅ concluída, não só visitada · ▶️ a de agora · ⬜ por fazer · ⏸️ parada · ➖ pulada). Ao voltar a uma
   etapa, o motivo vai em Agora.
2. **O que foi feito** — frases curtas, sem saída de comando; registra em 1 linha a escolha do aluno.
3. **Agora: etapa N — nome** — 2 a 4 frases. Antes de algo demorado, diga o que vai rodar e que o aluno
   não precisa responder.
4. **Sua decisão** — autorização: a pergunta em negrito e as opções com o efeito de cada uma, a
   recomendada primeiro e com o porquê, sempre **não sei**, nunca **Outro**. Pergunta aberta: a pergunta
   em negrito e como responder, com a saída "não sei". Várias de uma vez: numeradas.
5. **Próximo passo** — uma linha, até 100 caracteres: o que acontece depois da resposta.

- Uma etapa por resposta: termine na decisão e pare.
- Termo técnico só com a explicação junto, na primeira vez, inclusive os do Status.
- Saída de comando nunca crua: quantos, quais, o que preocupa; nomes até 10, com "e mais N". Comando só
  quando o aluno precisa rodá-lo, um por passo numerado, com o que esperar na tela.
- Explique o porquê com o motivo do aluno, em vez de mencionar passos da skill ("conforme o passo N").
- Resposta que não casa com nenhuma opção ⇒ responda a dúvida e repita as opções.
- Parada: Status com ⏸️, o motivo em uma frase, onde a ação acontece, passos numerados com o resultado
  esperado, o que **não** foi feito e, se o aluno tem algo a fazer, "Quando terminar, me peça de novo,
  eu continuo daqui."
- No fecho da fase, o resumo de etapa vem depois do Status; a pergunta dele segue o mesmo formato.

## Os dois comandos

| Comando | Faz | Exit codes |
|---|---|---|
| `bash sdd/bin/roadmap.sh estado\|quadro\|proximo\|lint` | lê a fila da branch padrão; nunca grava, nunca vai à rede | `0` · `2` fila malformada · `10` nada a fazer · `11` sem fila · `20` bloqueado · `64` uso |
| `bash sdd/bin/roadmap-gravar.sh <verbo> … [--push]` | muda a fila num commit sobre `origin/<padrão>`; sem `--push`, só mostra | `0` · `2` mudança inválida · `10` nada muda · `11` sem fila · `20` push recusado duas vezes ou sem rede · `64` uso |

Verbos do gravador: `criar --de <arquivo>` · `incluir --nome <nome> --features <A,B> [--depois-de <IDs>]
[--branch <b>] [--proxima <texto>] [--por-que <texto>] [--apetite <valor>] [--antes-de <ID>]
[--prioridade alta|média|baixa] [--esforco formiga|girafa|elefante] [--ficha <arquivo>] [--investigacao <arquivo>]`
(sem ID: o gravador dá o código `F<n>`, o próximo número, e o mostra na linha `CODIGO: F<n>`; sem `--push`,
`CODIGO PROVISÓRIO`, que pode mudar no envio) ·
`ficha <ID> --de <arquivo>` (grava ou troca a ficha da frente) · `investigacao <ID> --de <arquivo>` (grava ou troca a
investigação inicial) ·
`feature <ID> <FEATURE>` · `mover <ID> (--antes-de <ID> | --topo | --fim)` · `editar <ID>
[--nome|--branch|--depois-de|--proxima|--por-que|--apetite|--prioridade|--esforco <valor>]` (valor `""` apaga; apetite: `20 h`,
`até 2026-12-15` ou os dois) · `encerrar|descartar <ID> --motivo <texto> [--data AAAA-MM-DD]`.

**Antes do `git fetch`**, as três leituras mostram a cópia que este computador tem da padrão; o `estado` diz de
quando é. Para a fila fresca: `GIT_TERMINAL_PROMPT=0 git fetch origin` antes.

## A regra de toda gravação (vale para todos os modos)

1. Rode o gravador **sem** `--push`. Exit `0` ⇒ mostre a mudança em palavras (qual frente, que linha entra ou sai,
   a posição nova); `2` ⇒ diga o motivo que ele imprimiu e volte à decisão; `10` ⇒ "já está assim", nada a gravar;
   `11` ⇒ o projeto não tem fila (ofereça a **Adoção**); `20` ⇒ sem rede ou sem acesso ao remoto: pare; `64` ⇒ repasse
   a causa.
2. Uma pergunta só, com o resumo da mudança na própria pergunta:

   **Sua decisão** — [D1 · não se desfaz] **Gravo na fila a mudança acima?**
   - **gravar** (recomendado) — envio 1 commit à branch padrão do remoto, e todas as frentes passam a ver a fila nova;
     se outra sessão gravou antes, busco, refaço a mudança sobre a fila nova e tento uma vez mais, nunca à força.
   - **ajustar** — mudo o pedido (outra posição, outro nome) e mostro de novo, sem enviar nada.
   - **não gravar** — nada é enviado; a fila fica como está.
   - **não sei** — explico com a fila de agora o que muda para quem abre a próxima frente.

3. **gravar** ⇒ o mesmo comando com `--push`. `0` ⇒ "gravado" e o `proximo` de novo, numa linha; `20` ⇒ pare com a
   mensagem dele e o `estado` de agora; nunca tente forçar o envio nem editar a fila à mão.

Nunca escreva no `sdd/ROADMAP.md` com editor nem por um envio feito da pasta: a fila só muda pelo gravador.

## Modos

### Onde estou

`roadmap.sh estado` (ou `quadro`, as mesmas frentes nas colunas Não iniciado · Próximo · Em andamento · Publicado) e
`proximo`, traduzidos: a próxima frente e a ação dela (com o comando que a começa), quantas
frentes estão abertas e quais, e o que espera o quê. Uma nota "há frente aberta abaixo de …" vira a frase: "Há
trabalho começado mais abaixo na fila; o roadmap sugere terminar esse antes de abrir outro." Rode também o `lint`:
cada aviso vira uma linha com o conserto (o modo que resolve). Sem gravação.

### Abrir frente (chamado pela sdd-new-session)

A `sdd-new-session` acabou de criar a worktree da frente (branch `<b>`). De dentro dela, `roadmap.sh estado`:
`11` ⇒ nada, nenhuma frase (o projeto não usa a fila); `2` ou `64` ⇒ uma frase ("a fila de frentes tem erro: peça a
sdd-roadmap depois") e nenhuma pergunta. Com `0`, **uma** pergunta só, que já é o OK do envio, com as opções montadas
da fila: cada frente sem `branch:` que ainda não começou, **nova, no fim da fila** (pede só o nome da frente; o código é o gravador
que dá e a feature é a da branch), **nova, antes de <frente>**, **não gravar agora** e **não sei**
(explico o que cada opção muda e repito as opções). A recomendada: a frente que o `proximo` indica, se ela não tem
`branch:`; senão, **nova, no fim** (a posição mais conservadora; o `lint` deixa de acusar a worktree). Frente
existente ⇒ `editar <ID> --branch <b> --push` e, se a feature da branch não está na linha `features` dela (fatia com
id próprio), também `feature <ID> <FEATURE> --push`, com o mesmo OK (a pergunta diz "2 commits"); nova ⇒
`incluir --nome … --branch <b> --push`, e o Status mostra o código lido da linha `CODIGO:` ("frente F60"). Saída `20` ⇒ uma frase ("a
fila não foi gravada: <motivo>; peça a sdd-roadmap depois") e a frente segue aberta.

### Incluir

Frente nova: nome, features (uma ao menos; a feature é o nome em CAIXA_ALTA dos documentos dela), dependência só se
for real, por quê em uma linha, e a posição (sem posição: no fim). Feature nova numa frente que existe: `feature`.

**A ficha da frente** (`sdd/frentes/<ID>.md`, molde `sdd/templates/FICHA_FRENTE_TEMPLATE.md`) é montada com o aluno,
**uma pergunta curta por vez**, nesta ordem; a resposta **não sei** deixa a seção (ou a etiqueta) vazia e segue:

1. **Objetivo** — "Em uma ou duas frases: o que esta frente entrega quando estiver pronta?"
2. **Benefícios** — "Para quem é, e o que melhora para essa pessoa?"
3. **Principais funções** — "O que ela faz? Uma linha por função."
4. **Prioridade** — alta, média ou baixa. Diga que é etiqueta: não muda a ordem da fila.
5. **Esforço** — formiga (até 1 dia), girafa (2 a 5 dias) ou elefante (mais de 1 semana).

Diagnóstico, Decisões e Perguntas abertas entram quando o aluno já os trouxe na conversa (não pergunte de novo); o
Prompt de início você escreve a partir do objetivo e das funções, para a sessão que vai abrir a frente. Antes de
gravar, avise numa linha: **só Objetivo, Benefícios e Principais funções aparecem no quadro publicado**; o resto fica no
repositório. E não ponha **dado pessoal** de terceiros (nome, CPF, e-mail, telefone de cliente) na ficha: ela fica no
histórico do git, e regravá-la não apaga o que já foi gravado.

**A investigação inicial** (`sdd/investigacoes/<ID>.md`) é o que se pesquisou **antes** de começar a frente: como o
sistema funciona hoje, quantos casos, o que já existe. Pergunte uma vez: "Já existe uma investigação feita antes de
começar esta frente (um documento ou notas)?" Sim ⇒ grave-a como está, em markdown; não ou **não sei** ⇒ siga sem.
Ela é permanente (não sai na release, ao contrário do `INVESTIGACAO_<F>.md` da `sdd-investigar`), o quadro publicado
mostra só a data em que ela entrou, e o resto fica no repositório. Avise antes de gravar: sem **dado pessoal** de
terceiros (nome, CPF, e-mail, telefone de cliente; só contagens), porque ela fica no histórico do git; e, num
repositório público, o texto fica visível para qualquer pessoa.

No título da ficha e onde citaria o número (o Prompt de início), escreva `{{CODIGO}}`: o gravador põe ali o código que
der à frente. Grave num arquivo temporário e rode `incluir --nome … [--prioridade <p>] [--esforco <e>] --ficha <arquivo>
[--investigacao <arquivo>]` (a fila, a ficha e a investigação no mesmo commit, com o mesmo OK da regra de toda
gravação). Investigação de uma frente que já existe: `investigacao <ID> --de <arquivo>`. Frente que já existe: `ficha <ID> --de <arquivo>`
para criar ou trocar a ficha, `editar <ID> --prioridade <p> --esforco <e>` para as etiquetas. O `lint` avisa quando uma
frente de prioridade alta está abaixo de uma baixa: a saída é `mover` ou mudar a etiqueta, nunca reordenar sozinho.

### Reordenar

`mover`. Antes, mostre o efeito: qual passa a ser a próxima. Frentes abertas ficam no topo; uma frente que não começou
acima de uma aberta faz o `proximo` sugerir a aberta.

### Encerrar

`encerrar <ID> --motivo …`, para a frente que acabou sem que todo ledger diga `shipado` (o que acabou com ledger já
aparece encerrado sozinho). Worktree ou branch dela ainda aberta ⇒ diga que ela continua aberta até a worktree ser
fechada.

### Descartar

Antes, liste quem depende dela (`depois de: <ID>` na fila): descartar **não libera** essas frentes; o `proximo`
deixa de indicá-las até alguém tirar a dependência ou descartá-las também. A pergunta de OK traz essa lista.
`descartar <ID> --motivo …`.

### Adoção (o projeto ainda não tem fila)

1. `roadmap.sh lint --fila <rascunho vazio>` não serve: comece pelo disco. Liste as worktrees e branches abertas
   (`git worktree list`, `git branch --no-merged origin/<padrão>`) e as features com documento.
2. Monte o rascunho num arquivo temporário fora do projeto: `formato: 1`, `corte:` com a última tag publicada (o que
   veio antes é passado), uma frente por trabalho aberto, com `branch:`; pergunte a ordem (uma decisão por vez).
3. Ensaie: `roadmap.sh estado --fila <rascunho>` e `lint --fila <rascunho>`, até o `lint` sair `0`.
4. `roadmap-gravar.sh criar --de <rascunho>` pela regra de toda gravação.

### Revisão semanal

`lint` (consertar os erros e os avisos) → `estado` (alguma frente parada há tempo? passou do apetite, a linha
`- apetite: 20 h até 2026-12-15` que `editar <ID> --apetite` grava? decida:
continuar, reordenar, encerrar ou descartar) → reordenar se preciso → `proximo`. Uma decisão por vez.

### Ideia nova

Onde ela entra: urgente e pequena ⇒ conserto pequeno (trilha curta, sem linha na fila); urgente e grande ou arriscada
⇒ frente nova no topo, com Define e Verify Gate; incidente de segurança ⇒ a skill `sdd-seguranca`, modo incidente; o
resto ⇒ frente nova no fim da fila. Perguntas de ordem, uma por vez: valor, urgência, risco, dependência, apetite.

## Por que cada regra existe

- **A fila só muda pelo gravador** — editada à mão numa worktree, ela some no merge ou briga com a de outra frente; o
  gravador muda a cópia da branch padrão do remoto e valida o texto com o mesmo leitor do `roadmap.sh`.
- **Um OK antes do envio** — o commit vai para a branch que todas as frentes leem; quem decide a ordem é a pessoa.
- **Descartar não libera quem depende** — descartar não é entregar: a frente que dependia dela ficaria sem base.
- **Nenhum status escrito** — "quase pronto" escrito à mão descola do repositório; o `estado` deriva tudo na hora.

## Encerramento (obrigatório)

Feche com o **resumo de etapa** (`sdd/templates/fragments/RESUMO_ETAPA.md`); o 🏃 é `/sdd-roadmap`. Termine com a
linha do `proximo` de agora.

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
