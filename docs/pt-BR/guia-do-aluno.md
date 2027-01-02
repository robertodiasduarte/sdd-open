# Guia do aluno — SDD Open passo a passo

> Para quem nunca usou git, terminal ou programou. Se você já conhece essas coisas, o
> [Quickstart](quickstart.md) é mais direto.

O SDD Open é um conjunto de 20 **skills** — roteiros que a IA segue para trabalhar com método — mais
alguns conferidores que rodam no seu computador. Cada skill faz uma coisa só, conversa com você em
etapas e **não faz nada que não se desfaz sem você escolher**. Este guia mostra o caminho inteiro:
preparar o computador, criar o primeiro projeto e publicá-lo.

---

## Sumário

1. [O que você precisa](#1-o-que-você-precisa)
2. [Instalar e chamar uma skill](#2-instalar-e-chamar-uma-skill)
3. [Como as skills falam com você](#3-como-as-skills-falam-com-você)
4. [O mapa do caminho](#4-o-mapa-do-caminho)
5. [Catálogo das skills](#5-catálogo-das-skills)
6. [Seu primeiro projeto, do zero à publicação](#6-seu-primeiro-projeto-do-zero-à-publicação)
7. [O dia a dia depois do primeiro projeto](#7-o-dia-a-dia-depois-do-primeiro-projeto)
8. [Quando algo dá errado](#8-quando-algo-dá-errado)
9. [Glossário](#9-glossário)
10. [Perguntas frequentes](#10-perguntas-frequentes)

---

## 1. O que você precisa

**Ter:**
- um computador (Mac, Windows ou Linux);
- uma conta no [GitHub](https://github.com) — gratuita; é onde a cópia de segurança do seu projeto
  vai morar;
- um **agente de código**: o programa em que você conversa com a IA e que mexe nos arquivos. Qualquer
  um destes sete serve, e as skills são as mesmas em todos: Claude Code, Codex CLI, Gemini CLI,
  Cursor, Kimi Code, Grok Build ou GLM via Claude Code;
- três programas que os conferidores usam:
  - **git** — guarda o histórico de versões;
  - **bash 3.2 ou mais novo** — já vem no Mac e no Linux; no Windows, use o Git Bash (vem com o git)
    ou o WSL;
  - **python3 3.9 ou mais novo** — as fases rodam pequenos conferidores escritos nele (o do Define,
    o do design, o do relatório).

Não sabe se tem os três? A skill `sdd-checar-ambiente` olha por você e diz o comando que resolve cada
falta.

**Não precisa saber:**
- git, terminal, programação ou qualquer palavra deste guia que você ainda não conheça. Toda vez que
  um termo aparece pela primeira vez, a skill explica — e o [Glossário](#9-glossário) no fim reúne
  todos.

**A promessa das skills:** uma etapa por vez, sempre dizendo o que já foi feito, o que vem agora e
quais são as suas opções. Quando precisar de algo que você ainda não tem instalado, a skill **para**,
diz o que fazer e espera você voltar. Nada é publicado, apagado ou enviado para fora sem o seu OK.

---

## 2. Instalar e chamar uma skill

### Instalar

O SDD Open é instalado **dentro do projeto**: as skills ficam na pasta `.agents/skills/` e as regras
do método no arquivo `AGENTS.md`, que todo agente lê. Abra o agente na pasta do projeto e peça para
ele rodar, um por vez (troque `codex` pelo seu agente: `claude`, `codex`, `gemini`, `cursor` ou
`kimi`; Grok Build e GLM usam `claude`):

```bash
git clone -b publicada https://github.com/robertodiasduarte/sdd-open.git ~/sdd-open
bash ~/sdd-open/bin/sdd-open.sh init --vendors codex --dry-run
bash ~/sdd-open/bin/sdd-open.sh init --vendors codex --yes
```

1. O `git clone` baixa o pacote para a pasta `sdd-open` da sua pasta pessoal. É lá que ele fica para
   as próximas atualizações. O `-b publicada` baixa a última versão publicada. Já tem a pasta `~/sdd-open`, de outro
   projeto? Pule o `git clone` e rode os 3 comandos `git` de "Quando sair versão nova".
2. O `--dry-run` mostra o plano — o que vai ser criado (`+`) e o que muda (`~`), mais a contagem do
   que já está certo — **sem escrever nada**. Leia.
3. O `--yes` aplica o plano. Ele é necessário porque o agente roda o comando sem um terminal onde
   você possa digitar "y": sem o `--yes`, o `init` responde `CANCELADO` e não escreve nada.

No fim, o `init` roda o `doctor` (o diagnóstico) e diz, por agente, o que foi preparado. Nada seu é
sobrescrito: se você já tem um `AGENTS.md`, o SDD Open só cuida do trecho entre os marcadores
`<sdd-open-instructions>`.

O `init` confere a assinatura do pacote antes de instalar, se o programa `gh` estiver no computador
([como instalar](../../README.pt-BR.md#-conferir-a-assinatura)). Sem ele, o `init` avisa e instala do mesmo jeito.
Toda skill abre com uma linha de abertura, logo depois da versão dela:
🔏 quando a assinatura foi conferida, com a versão do projeto e se ela está em dia; ⚠️ quando não foi. No começo de cada frente, a linha traz também o comando para
conferir quando quiser: peça ao agente para rodá-lo. A linha é um lembrete; quem confere é esse comando.

Ao abrir uma fase (Brainstorm, Define, Revisão de UX, Design, Build ou Release) de um trabalho já começado, o **cartão de
retomada** aparece sozinho, logo depois dessa linha: qual é a frente, para quê, em que fatia e fase você está e o que vem
agora. No Build, 2 linhas saem antes de cada tarefa: o que ela muda e quando está pronta. Voltou no meio do trabalho? Diga
*"voltei"* e o cartão completo aparece. Num documento antigo, o texto pode sair técnico; os novos pedem uma frase em palavras
simples.

Às vezes vem mais uma linha com ⚠️, sempre com o que fazer:

- **SDD Open desatualizado:** saiu uma versão mais nova que a do projeto. A linha diz as duas versões e o comando para
  atualizar, que mostra o que muda e pergunta antes de gravar. Não precisa parar o que está fazendo.
- **A skill que o agente carregou é outra versão:** o agente está usando uma cópia da skill diferente da que está no
  projeto. A linha diz as duas versões e o conserto: regenerar as cópias e abrir uma conversa nova com o agente, ou
  pedir a `/sdd-checar-ambiente`, que mostra onde está a outra cópia.

A consulta de versão é a mesma do `doctor`: anônima, uma vez por dia, e desligável (`open: check_updates: false` no
`sdd/config.yaml`).

**Projeto que ainda não usa git?** O `init` para e diz "rode `git init` aqui". Antes, confira que a
pasta **não** está dentro do iCloud, OneDrive, Dropbox ou Google Drive (eles corrompem o histórico do
git); depois rode `git init -b main`, que só cria o git vazio — nada é salvo ainda — e repita o
`init`. A `sdd-iniciar-repo` cuida do resto (seção 6).

**Quando sair versão nova:** o `doctor`, a `sdd-new-session` (ao abrir uma frente) e a `sdd-release` avisam numa
frase, sem parar nada: "Saiu a versão v2.18.0 do SDD Open (este projeto está na v2.17.0)". Para atualizar, quando quiser,
rode na pasta do projeto, um por vez:

```bash
git -C ~/sdd-open fetch
git -C ~/sdd-open checkout publicada
git -C ~/sdd-open pull
bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run
bash ~/sdd-open/bin/sdd-open.sh upgrade
```

1. Os 3 comandos `git` levam a pasta `~/sdd-open` à última versão publicada, inclusive se você instalou antes pela `main`.
   Não tem a pasta `~/sdd-open`? Rode antes o `git clone` de "Instalar", acima;
2. o `upgrade --dry-run` mostra o plano sem escrever nada: o que é igual, o que é novo, o que é do pacote sem edição sua
   (será atualizado) e o que você editou (não será tocado);
3. o `upgrade` mostra o plano de novo e pergunta `[y/N]` (se quem roda é o agente, ele usa `upgrade --yes`). Ele copia o que é do pacote,
   deixa a versão nova de cada arquivo que você editou em `sdd/upgrade/<versão>/` para você mesclar quando quiser,
   roda o `sync` e o `doctor`, e **não commita nada**. Antes de perguntar, ele confere a assinatura do pacote e para se
   ela não confere ([o que é a assinatura](../../README.pt-BR.md#-conferir-a-assinatura));
4. confira com `git status` e commite numa frente.

Projeto instalado antes da v2.17.0 não tem o registro de versão (`sdd/open-instalado.txt`): na 1ª vez, o `upgrade`
pede `--de <a versão que o projeto tem>`, e a mensagem dele traz os comandos. Se um arquivo que você editou deve voltar
a ser o do pacote, apague-o e rode o `upgrade` de novo. Passo a passo: [Atualizar o SDD Open](upgrade.md).

O `sync` sozinho não traz versão nova: ele só copia o que já está em `.agents/skills/`.

### Chamar uma skill

Você chama uma skill pelo nome, dentro da conversa com o agente. Em qualquer um dos sete, uma frase
basta:

> use a skill **sdd-checar-ambiente** para ver se meu computador está pronto

> use a skill **sdd-brainstorm** — quero um app para controlar as notas fiscais do escritório

Cada agente também tem um atalho:

| Agente | Atalho | O que o `init` prepara |
|---|---|---|
| Claude Code | `/sdd-define …` | `CLAUDE.md` e cópias em `.claude/skills/` |
| Codex CLI | `$sdd-define …`, ou peça pela descrição | nada: lê `AGENTS.md` e `.agents/skills/` direto |
| Gemini CLI | `/sdd-define …` | `GEMINI.md` e `.gemini/settings.json` |
| Cursor | `/sdd-define …` | cópias em `.cursor/skills/` |
| Kimi Code | `/skill:sdd-define …` | nada: lê `AGENTS.md` e `.agents/skills/` direto |
| Grok Build · GLM via Claude Code | `/sdd-define …` | o mesmo do Claude Code |

As cópias de cada agente são **geradas**: quem manda é `.agents/skills/`.

### Como saber que a skill certa carregou

A primeira resposta de toda skill começa com uma **linha de identificação**, assim:

```text
sdd-release v2.3.1 · out/2026
```

Se essa linha não aparecer, a skill não foi carregada: confira a instalação e repita o pedido com o
nome exato. A versão da linha é a da skill no seu projeto; a mais nova publicada está na
[página de releases do SDD Open](https://github.com/robertodiasduarte/sdd-open/releases/latest).

---

## 3. Como as skills falam com você

Toda resposta de uma skill tem **cinco partes**, sempre na mesma ordem. Depois de duas ou três
respostas você lê de olho fechado.

| Parte | O que traz |
|---|---|
| **Status** | A linha do andamento, com o nome da fase na frente: `Define: ✅ 1 Ler o brainstorm · ▶️ 2 Requisitos · ⬜ 3 Testes` |
| **O que foi feito** | O resultado da etapa anterior, em palavras — nunca a saída crua de um comando |
| **Agora: etapa N — nome** | Em que ponto estamos e o que esta etapa faz |
| **Sua decisão** | A pergunta, com as opções escritas e o efeito de cada uma |
| **Próximo passo** | O que acontece depois da sua resposta |

### Os ícones do Status

| Ícone | Significa |
|---|---|
| ✅ | etapa concluída |
| ▶️ | etapa em andamento (onde estamos) |
| ⬜ | etapa ainda por fazer |
| ⏸️ | parada: falta algo que só você pode resolver |
| ➖ | etapa que não se aplica desta vez (com o motivo registrado) |

No fim de cada fase, a skill fecha com um **resumo de etapa**: um quadro de todas as fases (✅ feita,
🏃 a atual, ⬜ por fazer, ➖ pulada), onde estamos, o que precisa de você e o que vem depois.

### Dois tipos de pergunta

- **Autorização** — a skill quer fazer algo e pede permissão. Vem com as opções e o efeito de cada
  uma; a **recomendada vem primeiro**, marcada como "(recomendado)", com o motivo.
- **Pergunta aberta** — a skill precisa de uma informação sua (o nome do projeto, um tempo máximo).
  Vem com orientação de como responder.

**"Não sei" é resposta válida em qualquer pergunta** — a skill explica com um exemplo e pergunta de
novo. Nunca chute. E não há opção "Outro": se você quer algo diferente das opções, diga com as suas
palavras, e a skill trata como dúvida — responde e repete as opções.

### A parada ⏸️

Quando falta algo que a skill não pode fazer por você (instalar um programa, entrar na sua conta do
GitHub, abrir uma sessão nova do agente), ela:

1. marca ⏸️ no Status;
2. diz **por que parou**, em uma frase;
3. diz **onde** você vai resolver (qual programa, qual site, qual janela);
4. lista os **passos** numerados e o que você deve ver na tela;
5. garante o que **não foi feito** ("Nada foi publicado");
6. quando a parada é por uma conferência que precisa de alguém sem esta conversa, traz duas linhas a
   mais: **Brief** (o arquivo com o pedido já escrito) e **Sessão nova** (como abrir o agente de novo
   e colar o pedido);
7. fecha com: **"Quando terminar, me peça de novo, eu continuo daqui."**

Resolva, volte à conversa e repita o pedido original. A skill retoma de onde parou.

### O Verify Gate e os números que ele devolve

O **Verify Gate** é o teste que decide se uma feature ficou pronta: um comando escrito no Define, que
o Build e a Release rodam. Ele devolve um número, e a skill traduz:

| Número | Quer dizer | O que acontece |
|---|---|---|
| `0` | pronto | a fase segue |
| `2` | o teste falhou | a skill corrige o que construiu e roda de novo; não termina com teste falhando |
| `3` | não deu para conferir | falta uma ferramenta no computador; a skill diz qual |
| `4` | precisa da sua assinatura | o aceite é visual: você confere a lista e responde com nome e data |
| `5` | a spec tem uma dúvida marcada, a revisão de governança ainda não rodou, ou a revisão NBC, RTC ou IRPF não terminou ou tem achado sem a sua decisão | volte ao Define e responda a dúvida; ou peça para rodar só os passos 11 (Governança) e 12 (Segurança), ou só o passo 14 (revisões NBC, RTC e IRPF), do `sdd-define`; achado pendente se decide com `/sdd-nbc-review`, `/sdd-rtc-review` ou `/sdd-irpf-review` |
| `64` | o Define não tem um Verify Gate válido | volte ao Define |

---

## 4. O mapa do caminho

As 31 skills se dividem em quatro blocos, na ordem em que você vai usá-las.

```text
PREPARAR (uma vez por computador e por projeto; a new-session, a cada frente)
   sdd-checar-ambiente ──► sdd-iniciar-repo ──► sdd-higiene-dado ──► sdd-new-session
   "está tudo pronto?"      "pôr no git"         "alarme contra      "abrir uma frente
                                                  dado de cliente"    de trabalho"

CRIAR (uma vez por feature — o fluxo SDD)
   sdd-kb ──► sdd-brainstorm ──► sdd-define ──────────► sdd-ux-review ──► sdd-design ──► sdd-build
 (opcional)  "lapidar a ideia"  "o que precisa      (se tem tela,     "como será      "a IA
 "ensinar                        fazer"; já roda a  arquivo ou        feito"          constrói"
  o contexto"                    governança dentro) mensagem)
   No fim do sdd-define, se o texto fala do assunto, ele chama sozinho: sdd-nbc-review (normas contábeis), depois
   sdd-rtc-review (reforma tributária) e depois sdd-irpf-review (imposto de renda da pessoa física).
   Você decide cada achado antes do Design.
   Antes do brainstorm, também opcional: sdd-engenharia-reversa-saas ("estudar um sistema que já existe")

FECHAR (no fim de cada sessão e de cada frente)
   sdd-handoff ──► sdd-release
   "passar o bastão"  "publicar"

TRANSVERSAIS (quando o caso pedir)
   sdd-iterate · sdd-playbook · sdd-prompt-builder · sdd-loop-builder · sdd-drive · sdd-auditoria-harness
```

**A regra de ouro do método:** cada fase lê o documento que a anterior gravou. Não pule fases e
**nunca siga para a próxima com um documento que você não leu**. Corrigir uma frase no Define custa
minutos; corrigir depois que a IA construiu o app custa horas.

**Onde ficam os documentos**, todos dentro da pasta `sdd/` do projeto:

| Pasta | O que guarda |
|---|---|
| `sdd/features/` | `BRAINSTORM_NOME.md`, `DEFINE_NOME.md`, `DESIGN_NOME.md` |
| `sdd/reviews/` | as revisões de governança, de UX e do avaliador |
| `sdd/reports/` | `BUILD_REPORT_NOME.md` e, em `evidence/`, a prova de cada verificação |
| `sdd/handoffs/` | `HANDOFF_NOME.md`, a ficha da feature |
| `sdd/releases/` | o registro de cada publicação (ledger) |
| `sdd/kb/` | as bases de conhecimento |
| `sdd/config.yaml` · `sdd/playbook.md` | os comandos do projeto e as armadilhas já conhecidas |

A pasta `sdd/` **entra no git** junto com o código: é o histórico das decisões do projeto, e é ela que
deixa uma sessão nova continuar de onde a outra parou. O que não pode ir para o git é dado de
cliente, senha e certificado — e para isso existe o alarme da `sdd-higiene-dado`.

---

## 5. Catálogo das skills

Cada ficha tem o mesmo molde: para que serve, quando usar, quando não usar, como pedir (frase pronta
para copiar), o que produz e o que ela vai te perguntar. A ordem é a do mapa, não a alfabética — quem
está começando não sabe o nome da skill, sabe em que momento está.

### Bloco 1 — Preparar

#### sdd-checar-ambiente

| | |
|---|---|
| **Para que serve** | Olha o computador e o projeto e diz se está tudo pronto para trabalhar — sem mudar nada. Também avisa quando a mesma skill do SDD está instalada em dois lugares que o seu agente lê, e qual delas ele roda. |
| **Quando usar** | Depois de instalar; antes da primeira frente num projeto; quando algo estranho acontecer (um comando que não existe, um commit que falha); quando outra skill mandar. |
| **Quando não usar** | Para consertar: ela só diagnostica. O conserto é com o comando ou a skill que ela indicar. A única exceção é tirar uma skill duplicada, que ela faz só quando você pede e diz sim ao plano que ela mostrou. |
| **Como pedir** | *"use a skill sdd-checar-ambiente"* |
| **O que produz** | Uma linha ("tudo certo") ou uma lista do que impede, a mais grave primeiro, cada item com o comando que resolve. Nenhum arquivo — salvo na limpeza das skills duplicadas, que guarda cada cópia tirada em `~/.sdd-lixeira`, com um comando que desfaz. |
| **O que vai perguntar** | Nada no diagnóstico, que é só leitura. Na limpeza das skills duplicadas, uma pergunta antes de tirar: se pode tirar as cópias mais velhas do plano mostrado. |

#### sdd-iniciar-repo

| | |
|---|---|
| **Para que serve** | Põe no git e numa cópia privada no GitHub um projeto que ainda não tem nenhuma versão salva — sem levar junto senha, certificado digital ou dado de cliente. |
| **Quando usar** | Logo depois do `git init` e do `init` do SDD Open, num projeto novo; ou quando a `sdd-new-session` disser que o projeto não está no GitHub. |
| **Quando não usar** | Projeto que já está no GitHub (ela avisa e para). Pasta dentro do iCloud, OneDrive, Dropbox ou Google Drive — ela pede para mover antes. |
| **Como pedir** | *"use a skill sdd-iniciar-repo para pôr este projeto no git"* |
| **O que produz** | O `.gitignore`, o alarme contra dado de cliente (se você aceitar), a primeira versão salva e a cópia num repositório **privado** no GitHub. |
| **O que vai perguntar** | Uma etapa por vez, cada uma com OK: conferir o que há na pasta → separar o que não pode sair → instalar o alarme → salvar a primeira versão → publicar no GitHub. Se encontrar CPF/CNPJ em arquivo, pergunta se são fictícios ou autorizados antes de salvar. |

#### sdd-higiene-dado

| | |
|---|---|
| **Para que serve** | Instala um **alarme de commit**: toda vez que você for salvar uma versão, ele confere e recusa se encontrar CPF ou CNPJ válidos, arquivo de senhas (`.env`), certificado digital (`.pfx`, `.p12`, `.pem`) ou planilha nova. |
| **Quando usar** | Ao preparar a máquina do escritório; quando a `sdd-iniciar-repo` oferecer; quando um commit for recusado e você quiser entender por quê. |
| **Quando não usar** | Para limpar dado que já foi para o git — ela não mexe no histórico. Para parecer sobre LGPD — ela só alarma. |
| **Como pedir** | *"use a skill sdd-higiene-dado para proteger este projeto"* |
| **O que produz** | O alarme instalado no projeto: um arquivo `pre-commit` dentro da pasta `.git` ou, se o sdd-open já instalou os hooks dele (`sdd/hooks`), o alarme ligado nesses hooks por uma configuração do git. |
| **O que vai perguntar** | "Posso instalar?" — com as opções e o efeito de cada uma. Quando um commit for barrado: corrigir, dado fictício (ela troca o número por um inválido) ou gravar mesmo assim (só se você conferiu). |

#### sdd-new-session

| | |
|---|---|
| **Para que serve** | Abre uma **frente de trabalho**: uma cópia isolada do projeto, numa pasta própria fora da pasta do projeto, onde você trabalha numa coisa sem misturar com outra. |
| **Quando usar** | No começo de toda tarefa: nova feature, correção, experimento. |
| **Quando não usar** | Projeto sem nenhuma versão no GitHub — ela percebe, diz o que falta e não cria nada. |
| **Como pedir** | *"use a skill sdd-new-session — quero começar a feature de importar extratos"* |
| **O que produz** | Uma pasta nova, nascida da versão mais recente de produção, aberta no editor. O que ela descobre sozinha (a branch principal, o editor, o comando de testes) vai para o `sdd/config.yaml` da frente, só quando há evidência. |
| **O que vai perguntar** | O nome da frente (ela sugere). Se a conferência antes de criar achar problema (sem acesso ao GitHub, programa faltando), para com ⏸️ e diz o que fazer. |

#### sdd-configurar-revisores

| | |
|---|---|
| **Para que serve** | Configura quem faz a **revisão adversarial**: uma IA lê o que foi construído e aponta problemas, e outra, diferente, confere essa leitura. Sem isso, a publicação pede para você seguir sem revisão. |
| **Quando usar** | Quando uma fase (design, build ou publicação) disser que faltam os revisores; quando a `sdd-checar-ambiente` avisar; uma vez por computador. |
| **Quando não usar** | Num projeto sem o SDD Open instalado (ela avisa e para). |
| **Como pedir** | *"use a skill sdd-configurar-revisores"*; depois de reabrir o agente, *"continue a configuração dos revisores"* |
| **O que produz** | A escolha gravada nas preferências **deste computador** (`git config`, nunca vai para o GitHub) e a prova de que funciona, sem gastar. A chave do OpenRouter fica no perfil do seu terminal, gravada por você. |
| **O que vai perguntar** | Primeiro, o caminho: com dois agentes de IA instalados, usar os que você já tem (sem custo extra); com um só, **a sua assinatura revisa e o OpenRouter audita** (só a auditoria é paga por uso: poucos centavos de dólar numa mudança comum), só o OpenRouter, uma engine só ou agora não. No OpenRouter, ela mostra o site passo a passo (conta, crédito, chave com limite de US$ 5 por mês), para enquanto você grava a chave e reabre o agente, e pede o OK antes de gravar quem revisa e quem audita, dizendo o custo e o que sai do computador. **Nunca cole a chave na conversa**: se colar, ela manda apagar aquela chave e criar outra. |

#### sdd-roadmap

| | |
|---|---|
| **Para que serve** | Cuida da **fila de frentes** (`sdd/ROADMAP.md`): a ordem em que as frentes de trabalho vão ser feitas. Responde "onde estou?" e "o que faço agora?", e muda a fila quando você decide. |
| **Quando usar** | Quando o projeto tem mais de uma frente ao mesmo tempo; para pôr uma ideia nova na fila, mudar a ordem, encerrar ou descartar uma frente; na revisão semanal. A `sdd-new-session` a chama sozinha ao abrir uma frente num projeto com a fila. |
| **Quando não usar** | Num projeto com uma feature só (sem a fila, nada muda em nenhuma skill); para mudar o que uma feature faz — isso é o Define. |
| **Como pedir** | *"use a skill sdd-roadmap — onde estou?"*; *"voltei"* (um cartão curto: em que trabalho e em que tarefa você parou); *"mostra a fila"*; *"mostra o quadro"*; *"põe o relatório mensal no fim da fila, com apetite de 20 horas"*; *"quero começar a usar a fila"* |
| **O que produz** | Um commit de uma linha no `sdd/ROADMAP.md` da branch padrão, depois do seu OK; o estado de cada frente (fase, publicado, aberta) é calculado na hora, nunca escrito. |
| **O que vai perguntar** | A decisão (onde a frente entra, o que muda, por quê) e, antes de gravar, um OK só, com a mudança resumida. Ao descartar, quem depende da frente descartada. |

### Bloco 2 — Criar (o fluxo SDD)

#### sdd-kb

| | |
|---|---|
| **Para que serve** | Monta uma **base de conhecimento**: o que você sabe sobre um assunto (um processo do escritório, uma norma, um manual), organizado para a IA consultar de verdade em vez de você reexplicar em toda conversa. |
| **Quando usar** | Antes de um fluxo SDD sobre um assunto que a IA não conhece; quando você se pega repetindo as mesmas explicações; para catalogar leis, normas e políticas internas (perfil normativo, com o período em que cada regra vale). |
| **Quando não usar** | Para documentação de produto ou manual de uso — a KB é para a IA, não para o cliente. |
| **Como pedir** | *"use a skill sdd-kb — quero ensinar a IA sobre o Simples Nacional do escritório"* |
| **O que produz** | Uma pasta em `sdd/kb/` com conceitos (para entender) e receitas (para fazer), o índice `sdd/kb/_index.yaml` e as fontes registradas. A `sdd-define` passa a citar o domínio pelo nome da pasta. |
| **O que vai perguntar** | Qual é o assunto e onde ele termina; se tem regra que vale por período (sim → perfil normativo); e, no fim, a sua revisão — quem responde pelo conteúdo é você. |

#### sdd-engenharia-reversa-saas

| | |
|---|---|
| **Para que serve** | Estuda um sistema que já existe (um SaaS: sistema usado pela internet, por assinatura) **antes** do Brainstorm, para você definir a sua própria solução sabendo o que foi visto, o que está escrito e o que é suposição. É opcional. |
| **Quando usar** | Você quer construir algo parecido com um sistema que conhece (por exemplo, um sistema de BPO financeiro) e quer entender o que ele faz antes de decidir o que o seu vai fazer. |
| **Quando não usar** | Para copiar marca, tela ou código de outro produto, ou para entrar em conta que não é sua: ela recusa. Se você já tem o Brainstorm pronto, vá direto para a `sdd-define`. |
| **Como pedir** | *"use a skill sdd-engenharia-reversa-saas — quero estudar o sistema Exemplo (exemplo.com) e definir a minha solução de BPO financeiro"* |
| **O que produz** | `sdd/features/ENGENHARIA_REVERSA_{SAAS}.md`, com cada achado numerado, a fonte e o quanto dá para confiar; depois conduz o Brainstorm e o Define da sua solução, com as perguntas dessas duas skills. |
| **O que vai perguntar** | Qual é o sistema (nome e site); até onde vai o estudo quando as fontes públicas não mostram algo; e, daí em diante, as perguntas do Brainstorm e do Define. |
| **Limite** | Usa fontes públicas e a sua própria conta, só lendo; não copia marca nem código. Sem pesquisa na internet, o levantamento sai parcial e diz o que faltou. |

#### sdd-investigar

| | |
|---|---|
| **Para que serve** | Mostra, com prova, como o **seu** sistema funciona hoje na parte que você quer mudar, antes do Brainstorm. Só lê o código e os dados; nunca muda nada. É opcional. |
| **Quando usar** | Você vai mudar uma regra que já existe, ou chegou com uma pergunta como "hoje os alunos acessam todas as gravações, certo?". |
| **Quando não usar** | Para uma funcionalidade nova, que não mexe em nada existente; para estudar um sistema de outra empresa (é a `sdd-engenharia-reversa-saas`). |
| **Como pedir** | *"use a skill sdd-investigar — quero mudar a regra de acesso às gravações; hoje todo aluno vê tudo, certo?"* |
| **O que produz** | `sdd/features/INVESTIGACAO_{F}.md`, com 7 perguntas fixas (como funciona hoje, quantos casos, todas as variantes, todos os caminhos, o que já existe parecido, dados faltantes, decisões) e cada afirmação com a prova. Vale só para esta frente e é arquivado na publicação. |
| **O que vai perguntar** | A sua pergunta, como você a diria; e, se o agente não tiver acesso ao banco, se você roda as consultas prontas (só leitura) e cola os números. |
| **Limite** | Do banco entram só contagens: nunca nome, CPF, e-mail ou telefone. Pular é sempre possível e fica registrado no DEFINE. |

#### sdd-brainstorm

| | |
|---|---|
| **Para que serve** | Entende o problema antes de decidir a solução. Faz perguntas uma por vez, pede exemplos reais, mostra 2–3 jeitos de resolver e recomenda um. |
| **Quando usar** | Toda feature nova começa aqui, principalmente quando a ideia ainda está vaga. |
| **Quando não usar** | Quando problema, público, objetivos e limites já estão claros e escritos — aí vá direto ao Define. |
| **Como pedir** | *"use a skill sdd-brainstorm — quero um app para controlar os honorários do escritório"* |
| **O que produz** | `sdd/features/BRAINSTORM_NOME.md`: o problema, a abordagem escolhida, o que ficou de fora por enquanto. |
| **O que vai perguntar** | No mínimo 3 perguntas de descoberta; se você tem amostras (planilha, relatório, e-mail); qual abordagem seguir; e duas confirmações ("entendi certo?") antes de gravar. |

#### sdd-define

| | |
|---|---|
| **Para que serve** | Transforma o brainstorm numa lista do que o sistema **precisa fazer**, com testes de aceitação e o **Verify Gate** — o comando que decide se ficou pronto. |
| **Quando usar** | Logo depois do brainstorm, com o arquivo gravado. |
| **Quando não usar** | Para decidir como construir — isso é o Design. |
| **Como pedir** | *"use a skill sdd-define com o arquivo sdd/features/BRAINSTORM_HONORARIOS.md"* |
| **O que produz** | `sdd/features/DEFINE_NOME.md`: problema, usuários, objetivos por prioridade, critérios de sucesso com números, testes de aceitação, o que fica fora e o Verify Gate. Antes de entregar, ela confere o arquivo com `sdd/bin/verify-gate.sh --print` e com `sdd/bin/kb-dominios.py` (que só aceita bases que existem em `sdd/kb/`, ou "nenhum"). |
| **O que vai perguntar** | Só o que falta para ficar testável: números ("até 30 segundos ou até 2 minutos?"), casos de borda, o que fazer quando der erro. Uma pergunta principal por vez, com opções e "não sei". O que ela não souber vira uma dúvida marcada no documento, nunca um chute. |

#### sdd-governanca

| | |
|---|---|
| **Para que serve** | Revisão de governança para sistemas que tratam **dinheiro, saldo, lançamento, nota fiscal, tributo, folha ou dado pessoal**: compara o Define com um catálogo de regras (lançamento que não se apaga, partidas dobradas, trilha de auditoria…) e propõe requisitos que faltam. |
| **Quando usar** | Desde a v2.4.0 ela roda sozinha dentro de todo Define (o passo 11, Governança), num agente que não viu a conversa. Chame-a à parte só para revisar de novo um Define já escrito. |
| **Quando não usar** | Sistema sem esses temas — ela responde "não se aplica" em uma linha. |
| **Como pedir** | *"use a skill sdd-governanca com sdd/features/DEFINE_HONORARIOS.md"* |
| **O que produz** | `sdd/reviews/GOVERNANCA_REVIEW_NOME.md` e, para cada lacuna que você mandar aplicar, um requisito novo no Define com o roteiro que prova que a ação proibida falha. |
| **O que vai perguntar** | Item a item: aplicar, recusar com motivo ou adiar. Ela recomenda; quem decide e responde é o profissional. |

#### sdd-nbc-review

| | |
|---|---|
| **Para que serve** | Confere o Define de um sistema contábil contra as **Normas Brasileiras de Contabilidade (NBC)**: um revisor que não viu a conversa dá um veredito por teste de aceitação (de acordo, divergente, incompleto, fora da base) e aponta o requisito que falta no tema, por exemplo chamar de "receitas" o que só entrou no extrato. Cada citação é conferida por um programa. Cada achado sai como **correção**, **aprimoramento** ou **recomendação**. |
| **Quando usar** | O `sdd-define` a chama sozinho no fim, quando o Define fala de assunto contábil. Peça à mão quando mudar o Define depois, ou num Define antigo que decide como algo vai para as demonstrações: reconhecer, mensurar, apresentar ou divulgar receita, lançamento, DRE, balanço, estoque, depreciação, provisão, ativo biológico. |
| **Quando não usar** | Define sem regra contábil (ela responde "não se aplica" em uma linha); temas tributários (Funrural, CBS/IBS, ITR); sistema de outro país; atualizar as bases a partir do CFC (isso é a `sdd-kb`). Sem acesso aos arquivos do projeto (claude.ai, ChatGPT), ela não revisa de memória. |
| **Como pedir** | *"use a skill sdd-nbc-review com sdd/features/DEFINE_HONORARIOS.md"* |
| **O que produz** | Na 1ª vez, as 9 bases NBC em `sdd/kb/nbc-*`, que passam a ser suas e nunca são sobrescritas; o escopo do projeto em `sdd/NBC_ESCOPO.md`; e `sdd/reviews/NBC_REVIEW_NOME.md`, com cada achado, a regra citada e a sua decisão. Os achados que você mandar aplicar entram no Define, e os adiados viram pendência nele. Uma revisão refeita guarda a anterior em `sdd/reviews/historico/`. |
| **O que vai perguntar** | Na 1ª vez, o escopo numa mensagem só: porte contábil, setor especial e ano inicial; depois, só "mudou alguma coisa?". Achado a achado: aplicar, recusar ou adiar (os dois últimos com motivo) — nunca "aplicar todos". Não é selo de conformidade: a skill recomenda; o contador decide e responde. |

#### sdd-rtc-review

| | |
|---|---|
| **Para que serve** | Confere o Define contra a **reforma tributária do consumo**: CBS, IBS, Imposto Seletivo, a transição de PIS, Cofins, ICMS, ISS e IPI, e os documentos fiscais (NF-e, NFC-e, NFS-e, CT-e, BP-e). Um revisor que não viu a conversa dá um veredito por teste de aceitação e cada achado sai como **correção** (o requisito contraria a regra), **aprimoramento** (falta algo) ou **recomendação** (só quando há conflito entre fontes, premissa ou data não confirmada, ou regra que muda dentro do período). Cada citação leva a data-base e é conferida por um programa. |
| **Quando usar** | O `sdd-define` a chama sozinho no fim, depois da NBC, quando o Define fala de tributo sobre o consumo ou nota fiscal. Peça à mão quando mudar o Define depois, ou num Define antigo que calcula, destaca, credita ou apura tributo sobre o consumo, ou emite, valida ou lê documento fiscal. |
| **Quando não usar** | Define sem tributo sobre o consumo nem documento fiscal (ela responde "não se aplica" em uma linha); regra contábil (isso é a `sdd-nbc-review`); sistema de outro país; atualizar as bases (isso é a `sdd-kb`). Sem acesso aos arquivos do projeto (claude.ai, ChatGPT), ela não revisa de memória. |
| **Como pedir** | *"use a skill sdd-rtc-review com sdd/features/DEFINE_EMISSOR.md"* |
| **O que produz** | Na 1ª vez, as 2 bases RTC em `sdd/kb/rtc-legislacao` e `sdd/kb/rtc-documentos-fiscais`, que passam a ser suas e nunca são sobrescritas; o escopo em `sdd/RTC_ESCOPO.md`; e `sdd/reviews/RTC_REVIEW_NOME.md`. Quando duas fontes discordam, o achado traz as duas leituras e a que você escolher fica em `sdd/kb/rtc-proprio`, com o seu motivo, até a regra mudar. A recomendação aplicada vira premissa no Define e o achado adiado vira pendência. A base envelhece rápido: com mais de 60 dias, o relatório avisa. |
| **O que vai perguntar** | Na 1ª vez, o escopo numa mensagem só: período (de, até ou aberto), regimes (regular, Simples, Simples por fora, MEI) e documentos; depois, só "mudou alguma coisa?". Achado a achado: aplicar, recusar ou adiar (os dois últimos com motivo); no conflito, qual leitura e por quê. Não é parecer: a skill recomenda; o contador decide e responde. |

#### sdd-irpf-review

| | |
|---|---|
| **Para que serve** | Confere o Define contra o **imposto de renda da pessoa física (IRPF)** e a **retenção na fonte de quem paga pessoa física** (IRRF): folha, pró-labore, aluguel, lucros e dividendos, ganho de capital, aplicações, rendimentos do exterior e a declaração anual. Um revisor que não viu a conversa dá um veredito por teste de aceitação e cada achado sai como **correção** (o requisito contraria a regra), **aprimoramento** (falta algo) ou **recomendação** (só quando há conflito entre fontes, premissa ou data não confirmada, ou regra que muda dentro do período). Cada citação leva a data-base e é conferida por um programa. |
| **Quando usar** | O `sdd-define` a chama sozinho no fim, depois da NBC e da RTC, quando o Define fala de imposto de renda de pessoa física, e o Design não começa com achado sem decisão. Peça à mão quando mudar o Define depois, ou num Define antigo que calcula, retém, recolhe ou informa esse imposto. |
| **Quando não usar** | Define sem imposto de renda de pessoa física (ela responde "não se aplica" em uma linha); imposto da empresa, como IRPJ e CSLL; tributo sobre o consumo (isso é a `sdd-rtc-review`); regra contábil (isso é a `sdd-nbc-review`); atualizar a base (isso é a `sdd-kb`). Sem acesso aos arquivos do projeto (claude.ai, ChatGPT), ela não revisa de memória. |
| **Como pedir** | *"use a skill sdd-irpf-review com sdd/features/DEFINE_FOLHA.md"* |
| **O que produz** | Na 1ª vez, a base em `sdd/kb/irpf-legislacao`, que passa a ser sua e nunca é sobrescrita; o escopo em `sdd/IRPF_ESCOPO.md`; e `sdd/reviews/IRPF_REVIEW_NOME.md`. Quando duas fontes discordam, o achado traz todas as leituras e a que você escolher fica em `sdd/kb/irpf-proprio`, com o seu motivo, até a regra mudar. A base cobre por inteiro os anos-calendário de 2025 e 2026: fora deles, ou com mais de 60 dias, o relatório avisa. |
| **O que vai perguntar** | Na 1ª vez, o escopo numa mensagem só: anos-calendário, residência fiscal e rendimentos; depois, só "mudou alguma coisa?". Se o Define tiver um **CPF** válido, o `sdd-define` (ou ela, se pedida à mão) pede a troca por um número fictício antes de a IA ler; quem o mantiver registra o motivo. Achado a achado: aplicar, recusar ou adiar (os dois últimos com motivo). Não é parecer: a skill recomenda; o contador decide e responde. |

#### sdd-seguranca

| | |
|---|---|
| **Para que serve** | Lembra as trancas de segurança que a IA esquece (tabela que qualquer um lê, chave no código, registro de outra pessoa pelo id, CORS aberto…), a partir de um catálogo de 24 falhas, cada uma com a regra que previne, o teste, a decisão de design e a conferência à mão. |
| **Quando usar** | Ela roda dentro de todo Define (o passo 12, Segurança). Chame-a à parte para conferir antes de publicar (*"use a skill sdd-seguranca: checklist"*), para conferir o app já no ar, ou quando algo vazou. |
| **Quando não usar** | Projeto sem login, rota pública, dado de terceiros, envio de arquivo, banco nem IA paga — no Define ela responde "não se aplica" em uma linha. |
| **Como pedir** | *"use a skill sdd-seguranca com sdd/features/DEFINE_PORTAL.md"* · *"vazou a chave do banco"* |
| **O que produz** | Testes de aceitação novos no Define para os itens que você aplicar, a linha `Segurança` no Define e, no modo incidente, o roteiro de resposta. A varredura da publicação (`sdd/bin/seguranca-varredura.sh`) usa o mesmo catálogo. |
| **O que vai perguntar** | Item a item, até 5 por vez, do mais grave: aplicar, recusar com motivo ou adiar. No incidente, nada antes de fechar a porta. |

#### sdd-desempenho-banco

| | |
|---|---|
| **Para que serve** | Lembra o que deixa o banco lento quando a tabela cresce (política que chama `auth.uid()` uma vez por linha, chave estrangeira sem índice, lista sem limite, busca sem índice…), a partir de um catálogo de 17 falhas, cada uma com a regra que previne, o teste, a decisão de design e a conferência à mão. Nunca bloqueia a publicação e nunca escreve no banco. |
| **Quando usar** | Ela roda dentro de todo Define (o passo 13, Desempenho) e do Design (passo 5.8). Chame-a à parte quando o app ficar lento (*"use a skill sdd-desempenho-banco: o app está lento"*): ela olha o banco no ar só para ler, e só depois do seu OK. |
| **Quando não usar** | Projeto sem banco — no Define ela responde "não se aplica" em uma linha. |
| **Como pedir** | *"use a skill sdd-desempenho-banco com sdd/features/DEFINE_PEDIDOS.md"* · *"o advisor do Supabase mostrou avisos de desempenho"* |
| **O que produz** | A linha `Desempenho` no Define, testes novos para as fichas que você aplicar, as decisões de índice e paginação na seção `## Desempenho` do Design e, no diagnóstico, até 5 achados com o passo que confirma cada um. A varredura da publicação (`sdd/bin/desempenho-varredura.sh`) usa o mesmo catálogo e só avisa. |
| **O que vai perguntar** | No máximo uma pergunta no Define: quantas linhas a maior tabela terá em um ano. Com 10 mil ou mais, ficha a ficha: aplicar, recusar com motivo ou adiar. No diagnóstico, o seu OK antes de cada leitura do banco. |

#### sdd-ux-review

| | |
|---|---|
| **Para que serve** | Revisa a experiência de quem vai usar: o caminho de cada tarefa, onde a pessoa trava, os estados (vazio, erro, carregando), a acessibilidade — antes que o desenho endureça. |
| **Quando usar** | Em toda feature que alguém lê ou usa: tela, linha de comando, arquivo gerado, e-mail. |
| **Quando não usar** | Rotina que ninguém lê (ela registra o motivo e a fase fica ➖). |
| **Como pedir** | *"use a skill sdd-ux-review com sdd/features/DEFINE_HONORARIOS.md"* |
| **O que produz** | `sdd/reviews/UX_REVIEW_NOME.md`, com os requisitos de interação e o que é obrigatório para o Design. |
| **O que vai perguntar** | Se o Define não diz quem usa e em que situação (ou se você pedir), uma entrevista curta: quem usa, com que frequência, em que aparelho, e uma referência que você goste. |

#### ux-review-builder

| | |
|---|---|
| **Para que serve** | Cria, uma vez por projeto, o padrão de experiência dele (`sdd/UX_STANDARD.md`): público, referências, regras que dá para conferir olhando a tela, quem aprova mudanças. |
| **Quando usar** | Antes da primeira revisão de UX de um projeto com tela, ou quando o padrão precisa evoluir. |
| **Quando não usar** | Para revisar uma feature: isso é a `sdd-ux-review`, que lê o padrão. |
| **Como pedir** | *"use a skill ux-review-builder; quero criar o padrão de experiência do meu projeto"* |
| **O que produz** | `sdd/UX_STANDARD.md` e o molde do relatório de revisão; a `sdd-ux-review` passa a usar o padrão como régua. |
| **O que vai perguntar** | Uma pergunta por vez: quem usa, em que situação, referências de que você gosta, o que é inaceitável. |

#### sdd-design

| | |
|---|---|
| **Para que serve** | Decide **como** será feito, por escrito: os blocos do sistema, os arquivos que serão criados, as decisões técnicas e os motivos, como testar, o que fazer em cada erro. |
| **Quando usar** | Depois do Define (e das revisões de governança e UX, quando houver). |
| **Quando não usar** | Com o Define ainda cheio de dúvidas marcadas — responda antes no Define: enquanto houver uma, o Verify Gate devolve `5` e o Build não termina. |
| **Como pedir** | *"use a skill sdd-design com sdd/features/DEFINE_HONORARIOS.md"* |
| **O que produz** | `sdd/features/DESIGN_NOME.md`, com a lista exata de arquivos que o Build vai tocar, conferido por `sdd/bin/design-lint.py`. |
| **O que vai perguntar** | Decisões técnicas que só você pode tomar (onde guardar os dados, com que sistema integrar), sempre com opções e uma recomendada. Se o projeto já tem padrões, ela segue sem perguntar. |

#### sdd-build

| | |
|---|---|
| **Para que serve** | A IA **constrói** o que o Design descreveu — só aqueles arquivos, na ordem, verificando cada passo — e roda o Verify Gate. Só termina quando ele devolve `0`. |
| **Quando usar** | Com o Define e o Design gravados, dentro de uma frente aberta pela `sdd-new-session`. |
| **Quando não usar** | Fora de uma frente, ou com o Design incompleto. |
| **Como pedir** | *"use a skill sdd-build com sdd/features/DESIGN_HONORARIOS.md"* |
| **O que produz** | O código do projeto e `sdd/reports/BUILD_REPORT_NOME.md`, com a prova de cada verificação em `sdd/reports/evidence/`. "Deve funcionar" não vale como prova. |
| **O que vai perguntar** | O **modo** de execução (ela recomenda um); se quer uma revisão por outro agente; e, se descobrir algo que o Design não previu, para e pergunta em vez de improvisar. Em features com mais de uma camada (tela e banco, por exemplo), alguém que não viu a conversa confere o resultado — às vezes isso pede uma parada ⏸️ para você abrir uma sessão nova. |

### Bloco 3 — Fechar

#### sdd-handoff

| | |
|---|---|
| **Para que serve** | Registra o estado do trabalho — feito, pendente, próximos passos, o que não pode quebrar — e gera um **prompt de retomada** que a próxima sessão entende sozinha. |
| **Quando usar** | Ao parar por hoje; quando a conversa ficou longa; ao terminar uma etapa; **sempre** depois do Build. |
| **Quando não usar** | Para escrever manual ou documentação de entrega. Para publicar — isso é a release. |
| **Como pedir** | *"use a skill sdd-handoff — vou parar por hoje"* |
| **O que produz** | `sdd/handoffs/HANDOFF_NOME.md` (um por feature, etapa nova no topo) e o bloco de texto para colar na próxima sessão. |
| **O que vai perguntar** | Quase nada: ela procura a ficha que a feature já tem e a atualiza; se não tiver certeza de qual é, propõe uma e confirma. |

#### sdd-release

| | |
|---|---|
| **Para que serve** | Leva a frente para produção com **um único ponto de aprovação**: confere sozinha (Verify Gate, relatório, segredo, base atualizada), mostra uma vez o que vai subir e só publica depois do seu OK. |
| **Quando usar** | De dentro da pasta da frente, quando o trabalho está pronto e o handoff feito. |
| **Quando não usar** | Com trabalho pela metade ou teste falhando — ela detecta e não publica. |
| **Como pedir** | *"use a skill sdd-release para publicar esta frente"* |
| **O que produz** | A versão integrada em produção e conferida, o registro em `sdd/releases/` e a ficha da feature atualizada. |
| **O que vai perguntar** | Uma pergunta só, no fim de um bloco que diz o que sobe (em palavras), o que muda em produção, se o envio publica sozinho e se a publicação espera os testes — **sim** publica, **não** encerra sem publicar (a versão preparada fica só no seu computador). |
| **Depois de publicar** | Ela diz, uma frase por etapa, o que vem e se é agora ou pode esperar, e não pergunta mais nada, salvo se a conferência depois de publicar achar algo pior do que antes. Guarda o que a frente ensinou ao projeto numa fila (a **colheita** do caderno de armadilhas), anota na ficha o que falta e envia tudo num commit só de documentos; o julgamento das lições vem depois, num lote que você pede à `sdd-playbook`. Detalhes em [Curadoria do playbook e invariantes](playbook-curation.md). |

### Bloco 4 — Transversais (quando o caso pedir)

#### sdd-iterate

| | |
|---|---|
| **Para que serve** | Corrige um documento de fase (brainstorm, define ou design) quando o requisito ou o desenho muda no meio do caminho, mantendo o histórico e o Verify Gate coerentes. |
| **Quando usar** | "Mudou o requisito", "o design não funciona assim", ou quando o Verify Gate falha porque a premissa da spec estava errada. |
| **Quando não usar** | Para corrigir código — isso é o Build. |
| **Como pedir** | *"use a skill sdd-iterate — o cliente agora quer o relatório por semana, não por mês"* |
| **O que produz** | O documento atualizado no lugar, com a mudança registrada no histórico dele. |
| **O que vai perguntar** | Se a mudança deve descer para o documento seguinte (do Define para o Design, por exemplo) antes de fazer isso. |

#### sdd-playbook

| | |
|---|---|
| **Para que serve** | Mantém o **playbook** do projeto (`sdd/playbook.md`): as armadilhas que já morderam (landmines), cada uma com um código e o que fazer no lugar. As fases consultam o playbook antes de mexer num arquivo. |
| **Quando usar** | Ela trabalha sozinha em toda sessão; você a chama para ver ou revisar as armadilhas registradas. |
| **Quando não usar** | Para apagar ou reescrever o playbook — ele só cresce por acréscimo aprovado. |
| **Como pedir** | *"use a skill sdd-playbook — o que já mordeu neste projeto?"* |
| **O que produz** | Propostas de armadilha nova; a Release só as colhe, e quem aplica é o lote da curadoria, que você pede, com o seu OK em cada uma. |
| **O que vai perguntar** | No lote da curadoria: aprovar ou não cada armadilha proposta e, no fim, se envia a mudança. |

#### sdd-prompt-builder

| | |
|---|---|
| **Para que serve** | Escreve e refina os **prompts que o seu sistema vai usar em produção** (quando o app que você está construindo também chama uma IA por dentro). |
| **Quando usar** | Quando o Design ou o Build criar ou alterar um prompt do sistema. |
| **Quando não usar** | Para textos lidos por pessoas (e-mail, manual, aviso na tela). |
| **Como pedir** | Em geral o Build chama sozinho; para usar à mão: *"use a skill sdd-prompt-builder para o classificador de extratos"* |
| **O que produz** | O prompt com contrato de saída e critérios de completude. |
| **O que vai perguntar** | O que entra, o que deve sair e o que fazer quando faltar contexto. |

#### sdd-loop-builder

| | |
|---|---|
| **Para que serve** | Escreve a **ficha de um processo em que a resposta da IA decide o passo seguinte** (quando o app que você está construindo reavalia, reescreve ou tenta de novo a partir do que a própria IA respondeu): o que o processo faz, como confere o resultado sem confiar na IA e quando para. |
| **Quando usar** | Quando o inventário de prompts do Design traz `Tipo=loop`, ou quando um processo desses repete o mesmo erro, gasta sem controle ou diz que terminou sem conferir. |
| **Quando não usar** | Para uma chamada única à IA: use a `sdd-prompt-builder`. |
| **Como pedir** | Em geral o Build chama sozinho; para usar à mão: *"use a skill sdd-loop-builder para o conferidor de extratos"* |
| **O que produz** | A ficha do processo, a lista do que é IA e do que é código e os prompts que faltam escrever. |
| **O que vai perguntar** | O que o processo produz, que estrago um erro causa e se há exemplos com a resposta certa para medir. |

#### sdd-drive

| | |
|---|---|
| **Para que serve** | É o **piloto**: leva um DEFINE aprovado até "pronto para publicar" sozinho, construindo uma tarefa por sessão nova e rodando o teste final, até o limite de rodadas. Para antes de publicar. |
| **Quando usar** | Com o DEFINE pronto e uma frente de trabalho aberta, quando você quer voltar só para decidir. Também para retomar uma execução que caiu. |
| **Quando não usar** | Com dúvida aberta no DEFINE, ou na primeira feature de um projeto, quando vale ver cada fase de perto. Para publicar: use a `sdd-release`. |
| **Como pedir** | *"use a skill sdd-drive no DEFINE de relatórios"* |
| **O que produz** | O código em commits, o relatório do build e o `DRIVE_REPORT`, com o que aconteceu em cada rodada. |
| **O que vai perguntar** | Só o que é seu: o que fazer se o limite de rodadas acabar, ou se o comando do teste final mudar no meio. |

#### sdd-auditoria-harness

| | |
|---|---|
| **Para que serve** | Faxina: inventaria tudo que o projeto acumulou de configuração de IA (comandos, skills, instruções, scripts) e aponta o que ninguém usa e o que ficou diferente do código — sem alterar nada. |
| **Quando usar** | Quando "a configuração cresceu demais" ou "os documentos ainda batem com o código?". |
| **Quando não usar** | Para segurança (código malicioso em material de terceiro) — isso pede uma auditoria de segurança, fora deste pacote. |
| **Como pedir** | *"use a skill sdd-auditoria-harness"* |
| **O que produz** | Um relatório `AUDITORIA_SDD_DATA.md`. A limpeza continua sendo decisão sua. |
| **O que vai perguntar** | Nada — é só leitura. |

#### sdd-seguranca-plataforma

| | |
|---|---|
| **Para que serve** | Dá uma nota de 0 a 10 à configuração de segurança da sua conta na Vercel e na Cloudflare (proteção das prévias, firewall, chaves, zona) e um roteiro do que fazer primeiro. Só lê: nunca muda nada na conta. |
| **Quando usar** | Quando o app já está publicado na Vercel ou passa pela Cloudflare. A publicação (`sdd-release`) lembra na ficha quando a nota nunca foi medida ou venceu (refaça a cada 90 dias). |
| **Quando não usar** | Para o código do app: isso é a `sdd-seguranca`. Sem Node ≥ 20 no computador ela não roda (o `sdd-checar-ambiente` avisa). É uma skill para quem já publica, não para o primeiro projeto. |
| **Como pedir** | *"use a skill sdd-seguranca-plataforma"* · *"qual a nota de segurança da minha Vercel?"* |
| **O que produz** | Um relatório local na pasta `seguranca-plataforma/` do projeto, com a nota, o que falta e a data de refazer. Valor de chave, IP e e-mail nunca entram nele. |
| **O que vai perguntar** | O tipo do app (interno, para clientes ou público) e, para a Cloudflare, um token só de leitura que você mesmo cria. |

#### sdd-compartilhar

| | |
|---|---|
| **Para que serve** | Publica na biblioteca do seu grupo o que você produziu: uma base de conhecimento, um estudo de engenharia reversa ou uma especificação (Brainstorm e Define). Ela trabalha numa cópia: tira CPF, CNPJ, senha, e-mail, telefone e caminho do computador, e o seu original não muda. |
| **Quando usar** | Quando quiser mostrar o trabalho aos colegas. O grupo precisa ter uma biblioteca, e o endereço dela fica em `sdd/config.yaml` (`compartilhar: biblioteca_url`). |
| **Quando não usar** | Para publicar o app (`sdd-release`), para mandar Design ou código, ou para mudar um item já publicado. Tirar do ar também não é por aqui: fale com quem cuida da biblioteca. |
| **Como pedir** | *"use a skill sdd-compartilhar com sdd/kb/honorarios"* · *"compartilha minha especificação com o grupo"* |
| **O que produz** | O item na biblioteca, visível a todos os colegas com acesso, e uma linha no registro de envio, que fica só no seu computador. |
| **O que vai perguntar** | Que nomes de cliente trocar, o título e a categoria, e uma confirmação só, com tudo o que vai sair na tela. Depois você autoriza por um link, entrando com a sua conta no navegador. |

---

## 6. Seu primeiro projeto, do zero à publicação

Um caso só, do começo ao fim. Imagine: você tem a pasta `Honorarios` com uma planilha e alguns
scripts, e quer transformar em um app que controla os honorários do escritório.

### Dia 1 — Preparar

**1. Conferir a pasta.** A pasta `Honorarios` não pode estar dentro do iCloud, OneDrive, Dropbox ou
Google Drive. Se estiver, mova antes de começar.

**2. Instalar o SDD Open.** Abra o agente **dentro da pasta `Honorarios`** e peça para rodar, um por
vez (troque `codex` pelo seu agente):

```bash
git init -b main
git clone -b publicada https://github.com/robertodiasduarte/sdd-open.git ~/sdd-open
bash ~/sdd-open/bin/sdd-open.sh init --vendors codex --dry-run
bash ~/sdd-open/bin/sdd-open.sh init --vendors codex --yes
```

O `git init -b main` só cria o git vazio: nada é salvo ainda. Leia o plano do `--dry-run` antes do
`--yes`.

**3. Conferir o computador.**
> use a skill sdd-checar-ambiente

Resposta esperada: uma linha dizendo que está tudo certo, ou a lista do que falta. Se faltar algo
(python3, login no GitHub), siga os passos indicados e repita.

**4. Pôr o projeto no GitHub.**
> use a skill sdd-iniciar-repo para pôr este projeto no git

Ela percebe que o git já existe sem nenhuma versão salva e começa pelo inventário: mostra o que há na
pasta e sinaliza o que não pode sair (senhas, certificado, planilha com dado de cliente). Leia a
lista. Logo abaixo do cabeçalho do inventário vem a linha `gh:`, que diz se o GitHub CLI (o programa `gh`,
que cria o repositório no GitHub) está pronto: `ok`, `ausente` (não instalado), `deslogado` (instalado, sem
login) ou `sem resposta` (o GitHub não respondeu). Se não for `ok`, ela diz como instalar ou entrar antes da
etapa de publicar. Responda cada etapa. Aceite o alarme quando ela oferecer. No fim, o projeto está numa cópia
privada no GitHub.

**5. Abrir a primeira frente.**
> use a skill sdd-new-session — quero começar a feature de controle de honorários

Ela abre uma pasta nova, fora da pasta `Honorarios`, já no editor. **A partir daqui, trabalhe nessa
pasta**, não na original: abra o agente de novo dentro dela.

**5b. Configurar os revisores (uma vez por computador).**
> use a skill sdd-configurar-revisores

Ela olha o que o seu computador tem e recomenda um caminho. Com um agente só, a sua
assinatura revisa e um modelo do OpenRouter audita: leva uns 10 minutos, quase tudo no site, e só a auditoria custa por
uso (poucos centavos de dólar numa mudança comum). No meio, ela **para**: você grava a
chave com um comando no seu terminal (a chave não aparece) e fecha e abre o agente. Volte e peça *"continue a
configuração dos revisores"*. No fim, ela mostra 3 linhas ✅ (a chave aceita, os revisores gravados, o plano da
revisão). Se preferir não pagar agora, escolha **agora não**: na publicação, você escreve o motivo.

### Dia 1 — Criar

**6. Brainstorm.**
> use a skill sdd-brainstorm — quero um app para controlar os honorários: quem paga, quanto, quando venceu

Responda uma pergunta por vez. Quando ela pedir amostras, mande a planilha (ou diga que não tem).
Escolha a abordagem recomendada se não tiver motivo para outra. Confirme as duas paradas de
conferência. Resultado: `sdd/features/BRAINSTORM_CONTROLE_HONORARIOS.md`.

**Leia o arquivo.** Se algo saiu errado, diga agora.

**7. Define.**
> use a skill sdd-define com sdd/features/BRAINSTORM_CONTROLE_HONORARIOS.md

Ela vai perguntar o que falta para ficar testável. Resultado:
`sdd/features/DEFINE_CONTROLE_HONORARIOS.md`. **Leia** — principalmente "o que fica fora" e os testes
de aceitação: é isso que o app vai fazer, nem mais nem menos.

**8. Governança e UX.** Este sistema trata dinheiro e tem tela, então rode as duas revisões com o
Define antes de seguir:
> use a skill sdd-governanca com sdd/features/DEFINE_CONTROLE_HONORARIOS.md

> use a skill sdd-ux-review com sdd/features/DEFINE_CONTROLE_HONORARIOS.md

**9. Design.**
> use a skill sdd-design com sdd/features/DEFINE_CONTROLE_HONORARIOS.md

Decisões técnicas com opções e uma recomendada. Resultado:
`sdd/features/DESIGN_CONTROLE_HONORARIOS.md`. **Leia**: é a última parada barata.

### Dia 2 — Construir e fechar

**10. Build.**
> use a skill sdd-build com sdd/features/DESIGN_CONTROLE_HONORARIOS.md

Aceite o modo recomendado. Acompanhe o contador de tarefas no Status (`3 Tarefas 2/5`). No fim, ela
roda o Verify Gate; se falhar, corrige e repete — não termina com teste falhando. Resultado: o app
construído e `sdd/reports/BUILD_REPORT_CONTROLE_HONORARIOS.md`.

**11. Handoff.**
> use a skill sdd-handoff

Registra tudo e entrega o prompt de retomada. Guarde-o: é como você continua amanhã.

**12. Release.**
> use a skill sdd-release para publicar esta frente

Leia o bloco "o que sobe". Se estiver certo, **sim**. Pronto: a feature está em produção e a frente,
fechada.

---

## 7. O dia a dia depois do primeiro projeto

**Toda sessão de trabalho tem o mesmo ritmo:**

1. `sdd-new-session` — abre a frente (ou entre na pasta da frente que já existe).
2. Trabalhe: o fluxo SDD de uma feature, ou a continuação de uma.
3. `sdd-handoff` — antes de parar, sempre. Mesmo que tenha feito pouco.
4. `sdd-release` — só quando a frente está pronta.

**Para retomar:** abra o agente na pasta da frente e cole o prompt de retomada que o handoff gerou. Ele
manda ler `sdd/handoffs/HANDOFF_NOME.md` e traz o que a sessão nova precisa.

**Parou no meio para atender alguém?** Na volta, escreva *"voltei"* na mesma conversa: a `sdd-roadmap` mostra, em
poucas linhas, qual é o trabalho desta pasta, para que ele serve e em que tarefa ele parou.

**Uma frente por assunto.** Se no meio da feature A surgir a urgência B, abra outra frente para B.
Elas não se misturam — é para isso que a `sdd-new-session` existe.

**Quando a IA não conhece o assunto** (uma norma, um processo seu), monte a base com a `sdd-kb` antes
do brainstorm. As fases seguintes partem do terreno mapeado.

**Mudou o combinado no meio do caminho?** Peça a `sdd-iterate` em vez de editar o documento à mão:
ela mantém o histórico e o Verify Gate coerentes.

---

## 8. Quando algo dá errado

As skills já tratam os casos abaixo. O que você precisa saber é só como reagir.

| O que aconteceu | O que fazer |
|---|---|
| **Status com ⏸️** | Falta algo que só você resolve. Siga os passos numerados (onde, o quê, o que ver na tela), volte e repita o pedido. Nada foi publicado. |
| **O `init` ou o `sync` respondeu `CANCELADO`** | Faltou o `--yes`: o agente rodou sem um terminal onde você pudesse confirmar. Rode o `--dry-run`, leia o plano e repita com `--yes`. |
| **"este comando precisa de um repositório git"** | A pasta ainda não usa git. Confira que ela não está numa pasta sincronizada, rode `git init -b main` e repita o `init`. |
| **Verify Gate devolveu `2`, `3`, `4`, `5` ou `64`** | Veja a tabela da seção 3: `2` a skill corrige; `3` falta uma ferramenta; `4` precisa da sua assinatura; `5` volte ao Define e responda a dúvida, ou, se a mensagem diz GOVERNANÇA NÃO REVISADA, peça para rodar só os passos 11 (Governança) e 12 (Segurança) do `sdd-define` ([contexto e governança](context-and-governance.md)); se ela diz que uma revisão NBC, RTC ou IRPF não fechou, peça só o passo 14 ou decida o achado pendente; `64` volte ao Define. |
| **Commit recusado pelo alarme** | O arquivo tem CPF/CNPJ, senha ou certificado, ou é uma planilha nova. Escolha: **corrigir** (tirar o arquivo desta versão ou pô-lo na lista do que fica de fora), **dado fictício** (ela troca o número por um inválido e salva) ou **gravar mesmo assim** (só se você conferiu que pode sair do computador). |
| **Release não publicou** | Teste falhou, há segredo no que ia subir, ou a base está desatualizada. A skill diz qual. Corrija na frente e peça a release de novo. |
| **O `doctor` diz que uma skill está mais velha que o pacote, ou que um arquivo de `sdd/bin/` difere dele** | Rode o `upgrade` do pacote (seção 2, "Quando sair versão nova"): ele copia o que é do pacote e deixa ao lado o que você editou. Se o `doctor` diz que é edição sua e você quer a do pacote, apague o arquivo e rode o `upgrade` de novo. |
| **A skill respondeu sem Status nem opções** | A skill pode não ter carregado, ou a versão é antiga. Confira a linha de identificação e rode o `doctor`. |
| **A fase diz que faltam os revisores, ou a revisão parou por credencial do OpenRouter** | Peça a `sdd-configurar-revisores`: ela diz o que falta (a chave, o crédito, reabrir o agente) e conduz. Nunca cole a chave na conversa. |
| **"Não reconheço este erro"** | Peça a `sdd-checar-ambiente` e, se persistir, copie a resposta e peça ajuda a quem conhece git. |
| **Perdi a conversa** | Abra o agente na pasta da frente e cole o último prompt de retomada. Se não tiver, escreva *"voltei"* para ver em que tarefa o trabalho parou, e peça: *"leia sdd/handoffs/HANDOFF_NOME.md e me diga onde paramos"*. |

**O que nunca fazer:**
- rodar um comando copiado da internet "para destravar" — pergunte à skill primeiro;
- desligar o alarme de commit para "ir mais rápido";
- publicar sem ler o bloco "o que sobe";
- trabalhar na pasta original do projeto quando há uma frente aberta;
- editar as cópias em `.claude/skills/` ou `.cursor/skills/`: elas são regeneradas pelo `sync`.

---

## 9. Glossário

| Termo | Em palavras |
|---|---|
| **agente de código** | O programa em que você conversa com a IA e que mexe nos arquivos (Claude Code, Codex CLI e os outros da seção 1). |
| **skill** | Um roteiro que a IA segue para fazer uma coisa com método. |
| **git** | O programa que guarda o histórico de versões do projeto no seu computador. |
| **repositório** | O projeto, com seu histórico, guardado pelo git. |
| **GitHub** | O site onde fica a cópia do repositório, fora do seu computador. **Privado** = só você vê. |
| **commit** | Salvar uma versão: uma foto do projeto naquele momento, com uma mensagem. |
| **alarme de commit** (pre-commit) | Uma conferência automática que roda antes de cada commit e recusa se encontrar dado que não pode sair. |
| **branch** | Uma linha de trabalho separada dentro do repositório. A de produção costuma chamar `main`. |
| **frente de trabalho** (worktree) | Uma pasta própria, com sua branch, onde você trabalha numa coisa sem misturar com outra. |
| **push** | Enviar os commits para o GitHub. |
| **PR** (pull request) | O pedido para integrar uma branch em produção, com revisão e testes automáticos. |
| **CI** | Os testes automáticos que rodam no GitHub a cada envio. |
| **revisão adversarial** | Uma IA (o **revisor**) lê o que foi construído e aponta problemas; outra, diferente (o **auditor**), confere cada problema. O melhor é que nenhuma das duas seja a que construiu. |
| **OpenRouter** | Um serviço pago por uso que dá acesso a vários modelos de IA com uma conta só. |
| **chave de API** | Uma senha comprida que um serviço (como o OpenRouter) cria para um programa usar a sua conta. Nunca vai na conversa nem no projeto. |
| **perfil do terminal** | O arquivo que o terminal lê toda vez que abre (`~/.zshrc` no Mac, `~/.bashrc` no Linux); é onde a chave fica. |
| **release** | Publicar: integrar a frente em produção. |
| **fluxo SDD** | As fases brainstorm → define → design → build, cada uma lendo o documento da anterior. |
| **abordagem** | Um jeito de resolver o problema; a skill mostra dois ou três e recomenda um. |
| **amostra** | Um exemplo real do que entra e do que deve sair: uma planilha, um relatório, um e-mail. |
| **YAGNI** | A regra de deixar de fora o que não é necessário agora; fica anotado para depois. |
| **requisito** | Uma frase que diz o que o sistema precisa fazer. |
| **teste de aceitação** | A descrição de como saber que o requisito ficou certo. |
| **Verify Gate** | O comando que decide se a feature ficou pronta; devolve `0` quando passou (seção 3). |
| **dúvida marcada** | Um trecho da spec que ainda não tem resposta, escrito no lugar da dúvida; enquanto existir, o Verify Gate devolve `5`. |
| **conferidor** | Um pequeno programa em `sdd/bin/` que uma fase roda para checar o próprio documento. |
| **slot** | Uma linha do `sdd/config.yaml` com um comando do seu projeto (o de testes, o de publicar). Vazio quer dizer "pule este passo e diga que pulou". |
| **adaptador** | A cópia das skills e das regras no formato de um agente (`.claude/skills/`, `CLAUDE.md`). É gerada pelo `sync`; não edite. |
| **`sync`** | O comando que regenera os adaptadores a partir de `.agents/skills/`. |
| **`doctor`** | O diagnóstico da instalação: o que está instalado, a skill mais velha que o pacote, o arquivo de `sdd/bin/` diferente dele, o que falta. |
| **landmine** | Uma armadilha que já mordeu o projeto, registrada no playbook com o que fazer no lugar. |
| **playbook** | O arquivo `sdd/playbook.md`, com as landmines do projeto. |
| **contexto fresco** | Uma sessão do agente que não viu a conversa do build — quem confere não é quem construiu. |
| **evidência** | O arquivo que prova uma verificação (a saída do comando, gravada em `sdd/reports/evidence/`). |
| **bloco do OK** | O quadro que a release mostra antes de publicar: o que sobe, o que muda e se o envio publica sozinho. |
| **ledger** | O registro de cada publicação em `sdd/releases/`. |
| **handoff** | Passar o bastão: o registro do estado do trabalho para a próxima sessão. |
| **prompt de retomada** | O bloco de texto que você cola na próxima sessão para continuar de onde parou. |
| **base de conhecimento** (KB) | O que você sabe sobre um assunto, organizado para a IA consultar, em `sdd/kb/`. |
| **KB Domains** | A linha do Define que diz quais bases de `sdd/kb/` a feature usa (ou "nenhum"). |
| **domínio** | Um assunto com fronteira clara; na KB, uma pasta. |
| **vigência** | O período em que uma regra vale. |

---

## 10. Perguntas frequentes

**Qual agente eu uso?**
O que você já tem. As skills são as mesmas nos sete, e os documentos ficam na mesma pasta `sdd/`. Dá
para preparar mais de um no mesmo projeto: `--vendors claude,codex`.

**Preciso de conta no GitHub?**
Para a `sdd-iniciar-repo`, a `sdd-new-session` e a `sdd-release`, sim — é lá que fica a cópia de
segurança e a integração. Para brainstorm, define e design, não.

**Onde ficam os meus documentos?**
Em `sdd/`, dentro da pasta do projeto (ou da frente), e eles entram no git junto com o código: são o
histórico das decisões e é por eles que uma sessão nova continua. Dado de cliente, senha e certificado
nunca entram — o alarme de commit cuida disso.

**Posso pular o brainstorm?**
Só se problema, público, objetivos e limites já estão claros e escritos. Na dúvida, não pule — custa
15 minutos e evita construir a coisa errada.

**A skill fez uma pergunta que não entendi.**
Responda **"não sei"**. Ela explica com um exemplo e pergunta de novo.

**A skill quer rodar um comando. Posso deixar?**
Se a skill explicou o que o comando faz e você está na etapa em que ela disse que faria isso, sim.
Toda ação que publica, apaga ou envia para fora passa antes por "Sua decisão".

**Quanto tempo leva o primeiro projeto?**
Preparar: 20 a 40 minutos (mais se faltar instalar coisas). Brainstorm + define + design: 1 a 2
horas de conversa. Build: depende do tamanho; a skill mostra o progresso. Em geral, um dia para algo
pequeno.

**Fiz besteira e quero voltar atrás.**
O git guarda todas as versões salvas. Diga ao agente o que aconteceu — e, se não souber explicar,
rode a `sdd-checar-ambiente` e cole a resposta para quem puder ajudar.

**Como sei que as skills estão atualizadas?**
A linha de identificação da primeira resposta traz a versão da skill no seu projeto e o link da mais
nova publicada. O `doctor` diz a versão do projeto, a do pacote e a última publicada, e avisa quando sai uma maior
(seção 2, "Quando sair versão nova").

**Eu já uso o sdd-starter. E agora?**
Os nomes das skills coincidem de propósito: use **um ou outro** por projeto. O `doctor` só olha dentro
do projeto: ele avisa quando as skills do starter estão na pasta do projeto, mas não vê a instalação
global que o starter costuma fazer (a pasta pessoal do agente, como `~/.claude/skills/`,
`~/.agents/skills/` ou `~/.codex/skills/`). Se você instalou o starter assim, remova as pastas `sdd-*`
de lá (ou use o comando de remover do mesmo instalador) antes de usar o SDD Open; senão, o agente
pode carregar a skill do starter no lugar da do projeto.

---

*Este guia acompanha o SDD Open. Dúvidas e sugestões: abra uma issue no
[repositório](https://github.com/robertodiasduarte/sdd-open).*
