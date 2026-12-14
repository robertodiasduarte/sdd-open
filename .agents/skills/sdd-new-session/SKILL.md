---
name: sdd-new-session
description: >-
  Abre uma frente de trabalho isolada do SDD Open: confere antes, pelo checar.sh da sdd-checar-ambiente
  (ou à mão, sem bash), se a pasta, o git, o repositório, o remoto e o acesso a ele estão no lugar (sem
  pedir senha e sem criar nada se algo faltar), cria uma git worktree fora da pasta do projeto com uma
  branch nova nascida da branch padrão ATUALIZADA do remoto, grava no sdd/config.yaml da frente os slots
  vazios que descobriu com evidência, e abre no editor. Use quando o usuário disser /sdd-new-session,
  "abrir uma frente", "nova sessão", "nova tarefa isolada" ou quiser começar uma feature/correção sem
  misturar com outra em andamento.
compatibility: Requer git >= 2.20 e um agente com acesso ao terminal (bash, zsh ou PowerShell). Branch padrão, editor, pasta das frentes, testes e checagem de sintaxe vêm de sdd/config.yaml; slot vazio é descoberto e gravado no config da frente, com a evidência.
license: MIT
metadata:
  author: Roberto Dias Duarte
  version: "1.16.2"
  updated: "2026-12"
  source: "https://github.com/robertodiasduarte/sdd-open/releases/latest"
  fase: "0"
---

# sdd-new-session — abrir uma frente

Na primeira resposta desta skill, informe a versão numa linha, uma vez só, antes do Status:
`sdd-new-session v1.16.2 · dez/2026`

**Abertura.** Rode `bash sdd/bin/abertura.sh --skill sdd-new-session --versao 1.16.2` e repita, logo depois da versão, as linhas que ele imprimir, como estão. Sem esse arquivo no projeto: se houver `sdd/bin/versao-nova.sh`, rode-o e repita a linha dele só quando sair 10; sem os dois, nada.

Um comando, uma tarefa, um diretório: `git worktree` + branch nova nascida do estado **remoto atual**
da branch padrão. A outra ponta é a `sdd-release`.

## Como falar com o aluno

Leia `references/como-falar.md` antes da primeira resposta: o glossário desta skill, o Status preenchido
e um exemplo completo. Pergunta e parada seguem `sdd/templates/fragments/PERGUNTA_DECISAO.md`.
Quem usa esta skill, em geral, nunca usou git nem terminal.

| Etapa | Nome para o aluno | Passos desta skill |
|---|---|---|
| 1 | Pré-voo | Passo 0 |
| 2 | Conhecer o repositório | Passo 1 (só na 1ª vez) |
| 3 | Criar a frente | Passo 2 |
| 4 | Abrir no editor | Passo 3 |

A tradução de cada achado do pré-voo está em "Como traduzir cada achado": ela vale como o "O que foi
feito" e a parada desta skill.

Toda resposta, nesta ordem (pule a parte sem conteúdo):

1. **Status** — uma linha que começa pelo nome da fase: `Nova sessão: ✅ 1 Pré-voo · ▶️ 2 Conhecer o repositório · ⬜ 3 Criar a frente · ⬜ 4 Abrir no editor`
   (✅ concluída, não só visitada · ▶️ a de agora · ⬜ por fazer · ⏸️ parada · ➖ pulada). Ao voltar a uma
   etapa, o motivo vai em Agora.
2. **O que foi feito** — frases curtas, sem saída de comando; registra em 1 linha a escolha do aluno.
3. **Agora: etapa N — nome** — 2 a 4 frases. Se for criar algo, diga em passos numerados o que vai fazer e o
   que **não** vai acontecer (nada vai para a internet; nenhum arquivo seu é alterado). Antes de algo demorado,
   diga o que vai rodar e que o aluno não precisa responder.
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

## Slots do config (`sdd/config.yaml`)

`project.default_branch` · `editor` · `worktree_base` · `project.test_cmd` · `project.lint_cmd`.
**Slot vazio = descobrir** (Passo 1). Com evidência (de onde o valor veio), ele é gravado no `sdd/config.yaml da
frente` (Passo 2, item 6) e declarado na resposta; sem evidência, fica vazio e a resposta diz isso.
Nunca adivinhe e nunca sobrescreva slot cheio: só slot vazio é gravado.

## Regra de todo comando que fala com o remoto

`fetch`, `push`, `pull`, `ls-remote` e `remote show` rodam **sem pedir senha**: `GIT_TERMINAL_PROMPT=0 git …`
no bash/zsh; no PowerShell, `$env:GIT_TERMINAL_PROMPT=0; git …`. Sem isso, um remoto que exige login faz o
git pedir a senha no terminal, e você fica esperando uma resposta que o usuário não vê. Ao usuário, mostre
só a forma do shell em uso. Se um desses comandos ficar parado, olhe se o editor (VS Code, Cursor) abriu
uma janela de login do GitHub — ela é um jeito legítimo de logar e não é desligada.

## Passo 0 — Confirme que dá para abrir a frente (antes de criar qualquer coisa)

Rode `git --version`. São 3 situações diferentes, com respostas diferentes:

- **A ferramenta não executa comando nenhum** (você está num aplicativo de chat, sem acesso ao computador
  do usuário): **pare** e diga que esta tarefa precisa de um agente com acesso ao terminal, aberto na pasta
  do projeto, com o comando de instalação atual do agente que você é.
- **O comando executa, mas o git não existe** (`git: command not found`; no PowerShell,
  `CommandNotFoundException` ou `'git' is not recognized`): **pare** e diga *"O git não está instalado
  neste computador."* com o link https://git-scm.com/downloads, e que depois de instalar é preciso fechar
  e abrir o terminal de novo. Não diga que você está num aplicativo de chat: você está no terminal.
- **O git existe**: siga para o pré-voo. Ele também responde quando a pasta **não** é um repositório, e
  diz qual é o caso.

### Pré-voo pelo script (caminho principal)

Com bash, e com a skill `sdd-checar-ambiente` na mesma pasta de skills desta (`.agents/skills/`,
`.claude/skills/` ou `.cursor/skills/`), rode de dentro da pasta do projeto:

```bash
bash <pasta das skills>/sdd-checar-ambiente/scripts/checar.sh --frente
```

**Leia a saída; não a repasse ao usuário.** Pelo código de saída:

- **exit 1** (bloco `🔴 Impede o trabalho`) ⇒ **pare**. Para cada achado, responda pela tabela **Como
  traduzir cada achado** abaixo (a linha cujo trecho aparece na mensagem) e termine com *"Nada foi criado.
  Depois de resolver, peça a frente de novo."*
- **exit 0** com a linha `✅ Pronto para abrir a frente: repo <r>, principal <b>` ⇒ siga para o Passo 1;
  o `<b>` é a branch principal do projeto (o slot `project.default_branch` quando ela existe no remoto; senão, a do
  remoto).
- **Qualquer outra coisa** — o script não existe, não há bash (PowerShell puro), ou saiu 0 **sem** essa
  linha (versão antiga, que não conhece o `--frente`) ⇒ faça o **Pré-voo à mão** abaixo.

### Pré-voo à mão (sem bash ou sem o script)

Nesta ordem, parando na primeira que falhar:

0. **Pasta sincronizada** (antes de tudo, com ou sem repositório): o caminho (`pwd -P` no bash/zsh,
   `(Get-Location).Path` no PowerShell) tem `Library/Mobile Documents`, `Library/CloudStorage`, `iCloudDrive`,
   `OneDrive`, `Dropbox`, `Google Drive`, `My Drive` ou `Meu Drive`; ou, no Mac, a pasta está em `~/Desktop` ou
   `~/Documents` e `ls -ld ~/Library/Mobile\ Documents/com~apple~CloudDocs/Documents` (ou `Desktop`) mostra um
   atalho (`->`) — é a Mesa e Documentos no iCloud, e o caminho não muda. ⇒ *"Esta pasta está dentro do
   <provedor>, que sincroniza tudo o que muda — o .git e as frentes se corrompem ou duplicam."*: mover o projeto
   para fora da nuvem (ex.: `~/Projetos`) pelo Finder ou Explorador de Arquivos e abrir o terminal lá.

Com `git rev-parse --show-toplevel` falhando, a pasta não é um repositório: **pare** e diga **qual** é o caso,
nesta ordem:

- A. **Pasta pessoal** — a pasta é `~` (`$HOME`; no PowerShell, `$env:USERPROFILE`) ⇒ *"O terminal está na sua
  pasta pessoal, não na pasta de um projeto."* (não varra a pasta pessoal).
- B. **Git numa subpasta** — bash/zsh:
  `find . -mindepth 1 -maxdepth 3 \( -name node_modules -o -name .Trash -o -name Library \) -prune -o -name .git -print`;
  PowerShell: `Get-ChildItem -Recurse -Depth 2 -Force -Filter .git -ErrorAction SilentlyContinue | Where-Object { $_.FullName -notmatch 'node_modules' } | ForEach-Object { Split-Path $_.FullName -Parent }`.
  Uma pasta ⇒ *"O projeto está em ./X — o terminal foi aberto uma pasta acima dele."*: abrir o agente de novo
  dentro dela. Duas ou três ⇒ liste e pergunte qual. Mais de três ⇒ diga quantas e pergunte qual é o projeto,
  sem listar todas.
- C. **Pasta vazia** — nada além de `.DS_Store`, `desktop.ini`, `Thumbs.db` (`ls -A`; no PowerShell,
  `Get-ChildItem -Force`) ⇒ *"Ainda não há projeto nesta pasta."*: começar pela skill `sdd-brainstorm`; o git
  entra quando houver o que guardar.
- D. **Arquivos sem git** ⇒ *"Este projeto ainda não usa git — e a frente nasce do git."*: a skill
  `sdd-iniciar-repo` põe o projeto no git e num GitHub privado.

Depois, o remoto, nesta ordem, parando na primeira que falhar:

1. `git remote` vazio ⇒ *"O repositório não tem remoto — a frente nasce dele."* com
   `git remote add origin <url do repositório>`. Há remoto, mas nenhum chamado `origin` (um fork com só
   `upstream`, por exemplo) ⇒ *"O repositório tem remoto, mas nenhum chamado origin — a frente nasce do
   origin."* com `git remote rename <nome> origin` (ou `git remote add origin <url>`). Não é login.
2. Com janela de login do editor configurada (`GIT_ASKPASS` ou `SSH_ASKPASS` definidos, ou `git config core.askPass` não vazio — o terminal de VS Code ou Cursor), comece por um diagnóstico: a mesma consulta
   sem a janela e sem credencial guardada, que não pede nada a ninguém, com teto de 10 segundos —
   `GIT_TERMINAL_PROMPT=0 GIT_ASKPASS= GCM_INTERACTIVE=never GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=8" git -c credential.helper= -c core.askPass= ls-remote --heads origin`
   (PowerShell: `$a=$env:GIT_ASKPASS; try { $env:GIT_TERMINAL_PROMPT=0; $env:GIT_ASKPASS=''; $env:GCM_INTERACTIVE='never'; git -c credential.helper= -c core.askPass= ls-remote --heads origin } finally { $env:GIT_ASKPASS=$a }`).
   Parado ou erro de rede ⇒ é rede (veja abaixo), não janela: `GIT_ASKPASS` definido não prova login
   nenhum — com a rede parada o git nem chega a pedir senha. Qualquer outra resposta ⇒ o remoto respondeu;
   siga. Depois (ou direto, sem `GIT_ASKPASS`), a consulta de verdade, com a janela do editor ligada (quem
   está logado por ela passa): `GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=8" git ls-remote --heads origin`
   (o `GIT_SSH_COMMAND` só se o usuário não tiver ssh próprio configurado — `GIT_SSH_COMMAND`, `GIT_SSH` ou
   `core.sshCommand`; com ele, o ssh não fica parado pedindo a frase-senha da chave nem a confirmação do host)
   (PowerShell: `$env:GIT_TERMINAL_PROMPT=0; $env:GCM_INTERACTIVE='never'; git ls-remote --heads origin` —
   o `GCM_INTERACTIVE` impede a janela do gerenciador de credenciais do Windows, sem desligar a credencial
   já guardada). Passou de 10 segundos sem resposta?
   Interrompa e veja quem está esperando. Leia o resultado:
   - `could not read Username`, `Authentication failed`, `Permission denied (publickey)`,
     `Repository not found` ⇒ *"O GitHub não deixou este computador ler o repositório: ou o endereço está
     errado, ou o repositório é privado e este computador não está logado no GitHub."* com `gh auth login`
     (sem `gh`: instalar em https://cli.github.com); alternativas, numa linha só: chave SSH ou o
     gerenciador de credenciais do git. Remoto fora do GitHub (GitLab, Bitbucket…) ⇒ *"O remoto `<host>`
     recusou o acesso deste computador (login ou permissão)."* — o remédio é o login daquele serviço, nunca
     `gh auth login`.
   - `Host key verification failed` ⇒ este computador nunca confirmou a identidade do servidor por SSH:
     `ssh -T git@<host>` e responder `yes`. Não é problema de login.
   - Parado **depois de o diagnóstico ter pedido login** (`could not read Username`,
     `terminal prompts disabled`, `Permission denied (`) ⇒ *"A janela de login do editor está esperando
     resposta."*: responder a janela, ou `gh auth login` para não depender dela. Nunca diga "sem internet"
     nesse caso.
   - Diagnóstico parado, parado sem prova de pedido de login, `Could not resolve host`, `timed out`,
     `Failed to connect` ⇒ *"Não consegui falar
     com `<host>` agora (sem internet ou rede bloqueada)."* — **não** fale em senha nem em login.
   - Qualquer outra mensagem ⇒ *"Não consegui ler o remoto:"* com a 1ª linha do erro, letra a letra, e
     `git remote -v` para conferir o endereço. Não chute a causa.
3. Nenhuma branch listada ⇒ *"O repositório remoto ainda não tem nenhum commit — a frente nasce dele."*
   com o primeiro commit (`git add <arquivos>` e `git commit -m "primeiro commit"`) e
   `GIT_TERMINAL_PROMPT=0 git push -u origin <branch atual>`.

### Como traduzir cada achado

O usuário recebe "Diga" e os passos — nunca o relatório do script nem a linha de erro do git. A 1ª coluna
é um trecho literal da mensagem do `checar.sh --frente`: a linha certa é a cujo trecho aparece no achado.

| Achado (trecho da mensagem) | Diga | Passos (um comando por passo, com o que esperar) |
|---|---|---|
| `Esta pasta está dentro do` | Esta pasta é sincronizada pela nuvem (o provedor vem na mensagem), e aqui o histórico do projeto se corrompe. | 1. Mover a pasta do projeto para fora da nuvem (ex.: `~/Projetos`) pelo Finder ou Explorador de Arquivos. 2. Abrir o terminal e o agente na pasta nova. |
| `O terminal está na sua pasta pessoal` | O terminal está aberto na sua pasta pessoal, não na pasta de um projeto. | 1. Abrir o agente de novo dentro da pasta do projeto. |
| `o terminal foi aberto uma pasta acima dele` | O projeto está na subpasta que a mensagem cita, um nível abaixo de onde o terminal foi aberto. | 1. Abrir o agente de novo dentro dessa subpasta. |
| `Há repositórios git nas subpastas` | Há mais de um projeto aqui dentro; preciso saber qual é o seu. | Pergunte, com uma opção por subpasta citada: **"Qual destas pastas é o seu projeto?"** — e diga como abrir o agente lá dentro. |
| `pastas com git aqui dentro` | Há várias pastas com projeto aqui dentro; preciso saber qual é a sua. | Pergunte: **"Qual é a pasta do seu projeto? Responda com o nome dela."** |
| `Ainda não há projeto nesta pasta` | Esta pasta está vazia: ainda não há projeto para abrir uma frente. | 1. Começar pela skill `sdd-brainstorm`; o git entra quando houver o que guardar. |
| `Este projeto ainda não usa git` | Este projeto ainda não usa git — e a frente nasce do git. | Ofereça a skill `sdd-iniciar-repo` (vem com o sdd-open): **"Posso pôr este projeto no git e num GitHub privado, conferindo antes o que não pode ir?"** — sim: siga a `sdd-iniciar-repo`; não: pare. |
| `O git não está instalado` | O git não está instalado neste computador. | 1. Instalar por https://git-scm.com/downloads. 2. Fechar e abrir o terminal. |
| `O repositório não tem remoto` | Este projeto ainda não tem uma cópia no GitHub — e a frente nasce dela. | Projeto ainda sem GitHub: a mesma oferta da `sdd-iniciar-repo` (ela retoma de onde o projeto parou). Repositório já existe no GitHub: 1. `git remote add origin <endereço>` (não mostra nada). |
| `nenhum chamado origin` | O projeto tem uma cópia remota com outro nome; a frente precisa que ela se chame origin. | 1. `git remote rename <nome> origin` (não mostra nada). |
| `ainda não tem nenhum commit` | A cópia no GitHub ainda está vazia; a frente nasce da primeira versão salva. | Já há versão salva neste computador: 1. `GIT_TERMINAL_PROMPT=0 git push -u origin <branch atual>` (mostra o envio). Sem nenhuma: 1. `git add <arquivos, pelo nome>`. 2. `git commit -m "primeira versão"`. 3. o mesmo envio. |
| `ainda não confirmou a identidade de` | Este computador nunca confirmou a identidade do servidor; não é problema de senha. | 1. `ssh -T git@<host>` (mostra a impressão digital e pergunta se confia). 2. No GitHub, conferir a impressão digital em https://docs.github.com/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints antes de responder `yes`. |
| `não deixou este computador ler` | O GitHub não deixou este computador ler o repositório: ou o endereço está errado, ou ele é privado e este computador não está logado. | 1. `gh auth login` (abre o navegador; entre com a conta do GitHub e volte). 2. Pedir a frente de novo. |
| `recusou o acesso deste computador` | O remoto (fora do GitHub) recusou o acesso deste computador — login ou permissão. | 1. Fazer o login daquele serviço (token ou chave SSH cadastrada nele); nunca `gh auth login`. |
| `Não consegui falar com` | Não consegui falar com o remoto agora: sem internet ou rede bloqueada — não é senha. | 1. Quando a conexão voltar, pedir a frente de novo. |
| `A janela de login do editor está esperando` | O seu editor abriu uma janela de login que está esperando a sua resposta. | 1. Responder a janela (ou `gh auth login`, para não depender dela). |
| `Não consegui ler o remoto:` | Não consegui ler a cópia do projeto por um motivo que não reconheço. | 1. `git remote -v` — conferir se o endereço do origin é o do seu repositório. 2. Pedir a frente de novo. |
| Qualquer outro achado | Não consegui conferir o projeto por um motivo que não reconheço. | 1. Pedir a frente de novo; se repetir, rodar a skill `sdd-checar-ambiente` para o diagnóstico completo. |

Qualquer parada do Passo 0 termina com *"Nada foi criado. Depois de resolver, peça a frente de novo."*
Pré-voo saudável não vira relatório: uma linha (`✅ Pronto para abrir a frente: repo <r>, principal <b>`) e
siga.

⛔ Não invente uma frente assumindo como o projeto é. Uma frente criada a partir de suposição falha na
primeira vez que for usada, e o usuário não vai saber por quê.

<!-- INSTALAR-INICIO -->
**Instalar o `git` e o `gh` (o programa do GitHub para o terminal)** — o comando do sistema em uso:

| Sistema | git | gh |
|---|---|---|
| macOS | `xcode-select --install` (ou `brew install git`) | `brew install gh` (sem Homebrew: o instalador em https://cli.github.com) |
| Windows | `winget install --id Git.Git -e` | `winget install --id GitHub.cli -e` |
| Linux | o gerenciador da distribuição (`sudo apt install git`) | https://github.com/cli/cli/blob/trunk/docs/install_linux.md |

Depois de instalar, feche e abra o terminal. Login no GitHub: `gh auth login` → **GitHub.com** → **HTTPS** →
**Yes** → **Login with a web browser**. O `gh` não é obrigatório: quem entra por chave SSH ou pelo gerenciador de
credenciais do git não precisa dele.
<!-- INSTALAR-FIM -->

## Passo 1 — Descubra os slots (não pergunte o que dá para descobrir)

Leia o `sdd/config.yaml` do checkout principal. Para cada slot, guarde o valor e, se veio de descoberta,
a evidência — ela vai para o Passo 2, item 6.

- **Branch padrão** — a "HEAD branch" de `GIT_TERMINAL_PROMPT=0 git remote show origin` (nunca o `principal` da linha ✅ do pré-voo,
  que já prefere o slot e tornaria a comparação abaixo inútil). Não é "a branch em que estou agora".
  - `project.default_branch` vazio ⇒ use a do remoto (evidência: `git remote show origin`).
  - Cheio e igual à do remoto ⇒ siga.
  - Cheio e **diverge** da do remoto (o exemplo do config vem com `main`; o remoto pode ser `master`) ⇒
    **pare e pergunte** qual vale, com as duas opções e o efeito de cada uma. Nada foi criado; slot cheio
    nunca é sobrescrito. A resposta vale para esta frente (é dela que a frente nasce); o slot só muda se o
    usuário pedir, e aí no config da frente, com a evidência.
- **Pasta das frentes** — `worktree_base`; vazio ⇒ `../<nome-do-repo>-frentes` (evidência: "padrão do
  sdd-open"). Fora do repositório: dentro dele, a worktree apareceria como arquivo não rastreado em todas as
  outras frentes.
- **Editor** — `editor`; **cheio ⇒ use como está**, inclusive com argumentos (`open -a "Cursor"`); `terminal:<agente>`
  (`terminal:claude`, `terminal:codex`) ⇒ modo terminal com esse agente (Passo 3). Slot vazio ⇒ a preferência deste
  computador, `git config --get sdd.editor` rodado na pasta do projeto (cheia ⇒ use como está, do mesmo jeito). **As
  duas vazias ⇒ pergunte, uma vez só, e nunca escolha sozinho:** rode `bash <pasta da sdd-checar-ambiente>/scripts/checar.sh --editores` (uma linha por
  editor achado neste computador, `<nome><TAB><comando>`, na ordem da detecção: o PATH, depois o app do macOS por
  `open -a "<App>"`, depois o `.cmd` de `%LOCALAPPDATA%\Programs`; nada e exit 1 sem editor; sem bash, `Get-Command
  <nome>` sobre `code`, `cursor`, `code-insiders`, `windsurf`, `zed`, `subl`, `idea`, `pycharm`, `webstorm` e os mesmos
  caminhos do `%LOCALAPPDATA%`). **Confira a lista antes de usá-la:** ela só vale se a `version:` do `SKILL.md` da
  `sdd-checar-ambiente` for 1.5.0 ou maior **e** toda linha não vazia da saída tiver a forma `<nome><TAB><comando>`
  (exatamente um TAB, texto dos dois lados). Uma `sdd-checar-ambiente` anterior à 1.5.0 não conhece `--editores`, cai no
  diagnóstico normal e sai 0: a saída seria o resumo do ambiente, não editores. Versão menor, versão ilegível ou linha
  fora da forma ⇒ trate como "nenhum editor achado", diga em 1 frase que a `sdd-checar-ambiente` instalada é antiga e
  que atualizá-la (o `doctor` do pacote aponta a skill velha; o guia do aluno, em "Quando sair versão nova", diz
  como) traz a lista, e siga. Depois, pergunte:

  **Sua decisão** — [D2 · muda o produto] **Onde você quer abrir as frentes deste projeto?**
  - **o 1º editor da lista** (recomendado) — o 1º na ordem da detecção (o comando no PATH vem antes do app do macOS
    e do `.cmd` do Windows); grava o comando dele como ele saiu da lista.
  - **cada outro editor da lista**, pelo nome — grava o comando dele.
  - **só no terminal, com Claude Code** — sem editor: a frente abre num terminal novo e você roda `claude` nela;
    grava `editor: "terminal:claude"`.
  - **só no terminal, com Codex** — o mesmo, com `codex`; grava `editor: "terminal:codex"`.
  - **dizer o meu comando** — você diz o comando que abre o seu editor, ou `terminal:<comando do seu agente>`; grava
    como você disser.
  - **não sei** — explico em uma frase o que cada opção faz e repito a pergunta.

  Sem editor achado, a pergunta só tem as opções de terminal, **dizer o meu comando** e **não sei**. A resposta é uma
  preferência deste computador, não do projeto: grave-a com `git config --local sdd.editor '<valor>'` na pasta do
  projeto, nunca no slot (o `sdd/config.yaml` da frente só chega à branch padrão na integração, e a pergunta voltaria em
  cada frente aberta até lá). O `git config` vale na hora para todas as frentes deste repositório, nunca é commitado, e a
  pergunta não volta enquanto ele estiver cheio. Diga na resposta onde ficou, como trocar
  (`git config --local sdd.editor '<outro>'`) e que, para fixar o editor para o time todo, basta preencher o slot `editor`.
- **Testes e checagem de sintaxe** — `project.test_cmd` e `project.lint_cmd`, só com **evidência literal**,
  nesta ordem (a primeira fonte que tiver o comando vence):
  1. o comando que um workflow de `.github/workflows/` roda num step de teste (ou de lint), copiado do
     `run:` como está;
  2. `scripts.test` do `package.json` ⇒ `npm test` — exceto o placeholder do npm
     (`echo "Error: no test specified" && exit 1`); `scripts.lint` ⇒ `npm run lint`;
  3. alvo `test:` (ou `lint:`) do `Makefile` ⇒ `make test` (`make lint`).

  Duas fontes diferentes no mesmo nível (dois workflows com comandos diferentes, por exemplo) ou nenhuma
  ⇒ o slot fica vazio e a resposta diz por quê. O `test_cmd` alimenta os gates `kind: test`: um chute
  roda a coisa errada.
- **Lint e tipos sem evidência** — com `project.lint_cmd` e `project.typecheck_cmd` vazios depois da busca acima,
  confira a `version:` do `SKILL.md` da `sdd-checar-ambiente` (anterior à 1.8.0, ela não conhece o modo e rodaria o
  diagnóstico inteiro, com rede: pule este passo) e rode `bash <pasta da sdd-checar-ambiente>/scripts/checar.sh --linter`:
  uma linha `stack<TAB>lint<TAB>tipos<TAB>instalar` por stack sem linter, ou saída 1 sem nada a sugerir. Linha sem os
  3 TABs vale como nada a sugerir. Com sugestão, diga em 1 frase o que o linter
  confere ("lê o código e aponta erro de estilo e de tipos antes de rodar") e pergunte uma vez:

  **Sua decisão** — [D2 · muda o produto] **Gravo os comandos de lint e de tipos da sua stack no `sdd/config.yaml` desta frente?**
  - **gravar** (recomendado) — grava `lint_cmd` e, quando a linha traz, `typecheck_cmd`; o Build passa a conferir o
    código a cada tarefa. Antes do 1º Build, você instala a ferramenta com o comando de instalar da linha.
  - **agora não** — os slots ficam vazios; o Build segue sem lint e diz isso no relatório.
  - **não sei** — explico com um exemplo o que o linter acharia e repito a pergunta.

  Esta skill nunca instala a ferramenta: o comando de instalar é do aluno.
- **Preparação** — `package.json` versionado com `node_modules` no `.gitignore` ⇒ `npm install` na pasta
  nova; mesma lógica para `requirements.txt` e `composer.json`. `.env` no `.gitignore` com `.env.example`
  versionado ⇒ copiar o `.env` do checkout principal.
- **Skills do agente fora do git** — cada pasta em `.claude/skills/` ou `.agents/skills/` sem nenhum arquivo
  versionado (`git ls-files <pasta>` vazio, pasta por pasta) ⇒ precisa ser copiada para a frente; sem isso, a
  `sdd-release` não existe dentro dela.

## Passo 2 — Crie a frente

1. **Slug** do nome da tarefa: minúsculas, hífens, sem acento ("Relatório mensal" → `relatorio-mensal`).
2. **Aborte se a branch ou a pasta já existirem** (`git show-ref --verify refs/heads/<slug>`,
   `GIT_TERMINAL_PROMPT=0 git ls-remote --heads origin <slug>`, e a pasta `<pasta das frentes>/<slug>`).
   Não invente outro nome: peça outro ao usuário. Nada pode ter sido criado antes desta checagem.
3. `GIT_TERMINAL_PROMPT=0 git fetch origin "+refs/heads/<padrão>:refs/remotes/origin/<padrão>"` (refspec
   explícito: num clone de uma branch só, o fetch só com o nome da branch não atualiza `origin/<padrão>`) e
   `git worktree add <pasta das frentes>/<slug> -b <slug> origin/<padrão>` — a partir do estado **remoto**,
   não do local, que pode estar atrasado.
4. Na pasta nova: a preparação, se houver; os arquivos locais (`.env`), copiados do checkout principal; e
   os **documentos SDD da feature** que ainda não foram salvos no git (o BRAINSTORM, o DEFINE e o DESIGN
   escritos no checkout principal não vêm com a worktree):
   `bash <pasta das skills>/sdd-new-session/scripts/copiar-docs.sh <checkout principal> <pasta das frentes>/<slug> <slug>`,
   rodado do checkout principal, porque o script pode ainda não existir na branch de onde a frente nasceu.
   Ele só copia quando o nome é **idêntico** ao da frente (`DEFINE_RELATORIO_MENSAL.md` ↔
   `relatorio-mensal`), nunca sobrescreve o que a frente já tem e nunca segue link. Repasse em palavras:
   quantos copiou e quais; cada `MOVIDO` (a investigação, `INVESTIGACAO_{F}.md`, é da frente: saiu do checkout
   principal depois de conferida a cópia, e entra no 1º commit da frente); cada `PARECIDO`, com o motivo ("o nome é parecido, não idêntico: não copiei")
   e onde copiar à mão se for desta frente; cada `NAO_COPIADO` (o documento está num commit do checkout
   principal que ainda não foi enviado: enviar o commit e atualizar a frente, ou copiar à mão);
   `NADA A COPIAR` não é erro. Qualquer outro exit ⇒ diga a causa
   que ele imprimiu; a frente já existe e continua válida.
   Copie também **cada pasta de skill não versionada** (a descoberta acima), a partir do checkout principal
   (caminhos absolutos, entre aspas):
   `mkdir -p "<frente>/.claude/skills" && cp -R "<checkout principal>/.claude/skills/<skill>" "<frente>/.claude/skills/"`,
   idem `.agents/skills/`. Confira que `<frente>/.claude/skills/sdd-release` (ou `.agents/skills/sdd-release`)
   existe quando existe no checkout principal — sem ela, a frente não consegue ser fechada. O agente pode pedir
   aprovação para escrever na pasta de skills: se a cópia for negada, **não pare** — termine a frente e, na
   resposta, entregue o comando de cópia pronto.
5. Abra no editor. O comando é `<editor> "<pasta da frente>"`, com o slot como ele está. **Com o slot
   `terminal:<agente>`, ou sem editor, não aborte**: é o modo terminal — a frente já está pronta, e o Passo 3 diz como
   seguir nela.
6. **Grave os slots descobertos no `sdd/config.yaml da frente`** (`<pasta das frentes>/<slug>/sdd/config.yaml`),
   nunca no do checkout principal: lá o arquivo ficaria modificado, a frente não o veria, e o `git pull`
   depois da integração abortaria. Regras:
   - só slot vazio (`""` ou sem valor) recebe valor; slot cheio fica como está; o `editor` não entra aqui (a escolha
     dele vai para o `git config`, no Passo 1);
   - valor com aspas duplas dentro (`open -a "Visual Studio Code"`, o caminho de um `.cmd`) vai entre aspas
     simples no YAML: `editor: 'open -a "Visual Studio Code"'`;
   - na linha de cima do slot, a evidência: `# descoberto por sdd-new-session (AAAA-MM-DD): <evidência>`;
   - mesma chave, mesma indentação; nada mais do arquivo muda; **não commite** — o valor vai para a branch
     padrão junto com a feature.

   ```yaml
   project:
     # descoberto por sdd-new-session (2026-10-29): .github/workflows/ci.yml, step "Unit tests"
     test_cmd: "python3 -m unittest discover -s tests"
   ```

   A frente não tem `sdd/config.yaml` (o `sdd/` não está versionado na branch padrão) ⇒ **não grave**;
   diga os valores descobertos e que, para as frentes herdarem, o `sdd/config.yaml` precisa ser commitado
   na branch padrão.

**O que esta skill NÃO faz:** não commita, não faz push, não apaga (salvo a investigação `MOVIDO` do passo 4, já
copiada e conferida), não integra. Só cria (a exceção é a linha
da fila de frentes do Passo 3, com `sdd/bin/roadmap.sh`, o seu OK, e 11 sem a fila ⇒ nada). Fechar a frente
é da `sdd-release`.

## Passo 3 — Responda

1. **Caminho** da pasta e **nome da branch**.
2. **Como encerrar**: a `sdd-release` de dentro da pasta nova; à mão, depois de integrar,
   `git worktree remove "<pasta>"` e `git branch -d <slug>`.
3. **Slots gravados** no `sdd/config.yaml` da frente, cada um com o valor e a evidência; slots que ficaram
   vazios e por quê. Avise que eles chegam à branch padrão junto com a feature.
4. **Em modo terminal** (slot `terminal:<agente>`, ou sem editor), o **Próximo passo** são 3 passos numerados:
   1. abra um terminal novo; 2. `cd "<pasta da frente>"`; 3. rode nele o agente do slot (`claude`, `codex`…; sem
   slot, o que você usa).
5. **Fila de frentes:** se a frente tem `sdd/bin/roadmap.sh`, siga de dentro dela o modo **Abrir frente** da skill
   `sdd-roadmap`: o `roadmap.sh estado` saindo 11 (projeto sem a fila) ⇒ nada, nenhuma frase; senão, uma pergunta só,
   que já é o OK de gravar a linha `branch:` na fila (o único envio desta skill: 1 commit na branch padrão, pelo gravador);
   frente nova recebe o código do gravador: leia-o da linha `CODIGO: F<n>` e diga-o na resposta ("frente F60").
   Depois, com `sdd/bin/roadmap-publicar.sh`, rode-o: 0 com a linha `ℹ️  custo:` ⇒ repita-a uma vez (o aluno decide se manda o custo das frentes no quadro: `publicar_custo: sim` manda, `nao` cala a linha); senão 0 ou 11 ⇒ nada; 20 ou outro ⇒ a linha de aviso dele, sem
   parar, repetida no resumo final (o quadro publicado fica velho até o conserto que ela diz).
   **Ficha da frente:** com a frente escolhida (existente ou nova), rode `bash sdd/bin/roadmap.sh ficha <ID> --prompt`
   de dentro dela. `0` ⇒ entregue o texto na resposta final, num bloco de código, com a linha "Prompt de início da
   ficha da frente: cole na janela nova"; `10` (prompt vazio) ou `11` (sem ficha) ⇒ nada; `2` ⇒ uma frase ("a ficha da
   frente está fora do molde: peça a sdd-roadmap"), sem parar. Nunca mostre o Diagnóstico, as Decisões nem as
   Perguntas abertas fora do Prompt de início.
6. **Versão nova do SDD Open:** se a frente tem `sdd/bin/versao-nova.sh`, rode `bash sdd/bin/versao-nova.sh` de dentro
   dela. Exit 10 ⇒ uma frase, com as 2 versões da linha que ele imprimiu: "Saiu a versão v2.18.0 do SDD Open (este
   projeto está na v2.17.0). Não precisa parar agora; quando quiser, peça ao agente para atualizar." Qualquer outro exit,
   ou sem o script: nada. Nunca vira pergunta nem parada. Se a abertura desta resposta já mostrou o aviso de SDD Open
   desatualizado, não repita.
7. **Última linha, destacada**, na forma que vale para este computador:
   - com editor: `⚠️ Continue na janela nova. Esta sessão do agente continua presa à pasta onde foi aberta —
     nenhum cd muda isso. Build, commit e push rodam lá dentro.`
   - em modo terminal: `⚠️ Continue num terminal novo aberto na pasta da frente. Esta sessão do agente continua presa
     à pasta onde foi aberta — nenhum cd muda isso. Build, commit e push rodam lá.`

## Por que cada regra existe

- **A frente se conduz numa sessão aberta na pasta dela** — o `custo-feature.sh` lê as conversas pela pasta em que a
  sessão foi aberta (`~/.claude/projects/<pasta convertida>`); conduzida de outra pasta, a frente sai com as fases
  zeradas (a F42 saiu assim), e o script nunca adivinha a sessão pelo horário, porque outras rodam ao mesmo tempo.

- **O pré-voo vem antes de qualquer criação** — sem remoto, com o remoto vazio ou sem login, o
  `git worktree add … origin/<padrão>` falha no meio; parar antes, dizendo a causa e que nada foi criado, é
  o que permite simplesmente pedir de novo.
- **O pré-voo é um script, com tradução numa tabela** — o script decide o caso do mesmo jeito sempre; a
  tabela diz ao usuário o que fazer sem colar saída crua. Um teste do sdd-open confere que toda mensagem do
  script tem linha na tabela. Sem bash, o caminho à mão continua valendo.
- **Git ausente não é "você está no app de chat"** — o diagnóstico errado manda instalar o agente que já
  está instalado.
- **Nenhum comando de rede pede senha** — o pedido de senha aparece no terminal do agente, não na tela do
  usuário; o agente trava sem que ninguém veja.
- **A branch nasce de `origin/<padrão>` atualizada** — nascer da branch atual herda trabalho pela metade
  de outra tarefa.
- **A mesma branch não abre em duas worktrees** — o Git recusa. Por isso não se volta para a branch padrão
  dentro da pasta da frente: integra-se pela `sdd-release` e atualiza-se no checkout principal.
- **Worktree e branch órfãs se acumulam** — depois de integrar, `git worktree remove` **e** `git branch -d`.
  O `-d` minúsculo é proteção: só apaga o que já foi integrado.
- **Pasta que não é repositório tem quatro casos opostos** — "abra na pasta certa" e "ponha o projeto no git"
  são conselhos contrários; uma frase única para os dois deixava o aluno sem saber qual era o caso dele.
- **Skill fora do git não vai sozinha para a frente** — a worktree só traz o que está versionado; sem a cópia,
  a frente nasce sem a `sdd-release` e não consegue ser fechada.
- **Branch padrão que diverge do remoto para tudo** — o `fetch` de `origin/<padrão>` falharia no meio da
  criação, ou a frente nasceria da branch errada.
- **Slot só com evidência literal, e só o vazio** — um comando de teste chutado faz o Verify Gate rodar a
  coisa errada; sobrescrever um slot cheio apaga uma decisão do usuário.
- **Grava na frente, não no checkout principal** — o principal ficaria com o config modificado, a frente
  não veria o valor, e o `git pull` depois da integração abortaria.
- **A sessão do agente não migra** — abrir a pasta nova abre outra janela; sem o aviso final, a frente
  inteira acaba sendo feita no lugar errado.

## Encerramento (obrigatório)

Feche com o **resumo de etapa** (`sdd/templates/fragments/RESUMO_ETAPA.md`); o 🏃 é
`/sdd-new-session`.

### Fluxo encadeado

Ao fechar, rode `bash sdd/bin/sdd-fluxo.sh seguir <fase> <DEFINE> <próxima>` só quando a linha
"Nesta skill" abaixo nomeia o `seguir` (contrato em `sdd/templates/fragments/FLUXO_ENCADEADO.md`).
Exit 0: escreva a linha de transição que o script imprimiu, o recibo **Decidi sozinho** (se houver) e
chame a próxima fase nesta sessão. Exit 1 com `encadeamento desligado`: só o Próximo passo acima, sem
repassar a linha. Exit 1 por outro motivo: diga o motivo em 1 frase e mostre o Próximo passo. Exit 64:
repasse a saída e trate como desligado. A pergunta `[auto · de rotina]` com o encadeamento ligado
vira a opção recomendada e uma linha do recibo; as marcadas D1 a D5 continuam perguntadas. "Pare"
desliga nesta chamada (`--parar`).

Nesta skill: não encadeia — a fase seguinte roda na pasta nova, em outra janela (troca de janela,
não decisão).

---

Parte do SDD Open by RDD — https://github.com/robertodiasduarte/sdd-open
