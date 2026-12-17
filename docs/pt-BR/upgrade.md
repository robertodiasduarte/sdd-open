# Atualizar o SDD Open num projeto

[English](../upgrade.md)

Quando sai versão nova do SDD Open, o projeto não muda sozinho: o `init` nunca sobrescreve o que já existe, e o `sync`
só regenera os adaptadores. Quem leva a versão nova para o projeto é o `upgrade`. Ele copia o que é do pacote e você
não editou, deixa a versão nova **ao lado** de cada arquivo que você editou, e não commita nada.

Quer só o passo a passo curto e um texto pronto para avisar os alunos? Veja
[Atualize seu SDD Open](atualize-seu-sdd-open.md).

## Como você fica sabendo

- O `doctor` diz a versão do projeto, a do pacote e a última publicada:
  `✅ versão: projeto v2.17.0 · pacote v2.17.0 · última publicada v2.17.0`. Quando sai uma maior, ele acrescenta
  `⚠️ saiu a v2.18.0 (seu projeto está na v2.17.0)` e o comando para atualizar.
- A `sdd-new-session` (ao abrir uma frente) e a `sdd-release` (no começo da publicação) repassam o mesmo aviso em uma
  frase. Não param nem perguntam nada: você atualiza quando quiser.
- Toda skill abre com a linha de abertura (`sdd/bin/abertura.sh`, desde a v2.55.0): com o projeto desatualizado, ela
  traz a linha `⚠️ SDD Open desatualizado`, com a versão do projeto, a última publicada e os comandos abaixo numa linha
  só. Ela consulta no máximo uma vez por dia e guarda a resposta fora do projeto, na pasta de cache do seu usuário. A
  mesma abertura avisa quando a skill que o agente carregou é outra versão que a do projeto, e diz o conserto.
- Projeto instalado antes da v2.55.0 só mostra a linha de abertura depois do 1º `upgrade`: as skills dele são as da
  versão antiga. Até lá, o aviso vem do `doctor`, da `sdd-new-session` e da `sdd-release`.
- A consulta é um `git ls-remote` anônimo do repositório público, com teto de 5 segundos. Nada do seu projeto é
  enviado. Sem internet, o `doctor` diz `ℹ️ versão nova: não conferida` e segue normalmente.
- Para desligar: `open:` → `check_updates: false` no `sdd/config.yaml` (o projeto todo), ou
  `SDD_OPEN_CHECK_UPDATES=0` no ambiente (só aquele terminal).

## Os comandos

Com o pacote num clone (`~/sdd-open`, como no guia do aluno), de dentro da pasta do projeto:

```bash
git -C ~/sdd-open fetch                                 # busca as versões novas do pacote
git -C ~/sdd-open checkout publicada                    # a branch que só tem versões publicadas
git -C ~/sdd-open pull                                  # vai para a última
bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run       # mostra o plano, sem escrever nada
bash ~/sdd-open/bin/sdd-open.sh upgrade                 # mostra o plano de novo e pergunta [y/N]
```

Não tem a pasta `~/sdd-open`? Rode antes o `git clone` de [Instalar](quickstart.md#1-instalar).
Com o pacote baixado da página de Releases, troque `~/sdd-open` pela pasta extraída (`sdd-open-v2.18.0`).

## Pacote atrasado

Antes de escrever qualquer coisa, o `upgrade` e o `init` (também com `--dry-run`) conferem se a pasta do pacote é a
última versão publicada, com a mesma consulta do `doctor`. Se saiu uma versão maior que a do pacote, eles param com
`🛑 este pacote (<versão>) está atrás da última versão publicada (<versão>)`, saem com código `64` e não mudam nenhum
byte do projeto: sem essa parada, instalariam a versão velha. O conserto vem na linha de baixo. Com o pacote num
clone, rode os 3 comandos `git -C ~/sdd-open …` de [Os comandos](#os-comandos) (`fetch`, `checkout publicada` e
`pull`) e o mesmo comando de novo. Com a pasta baixada da Release, baixe a Release da versão publicada e rode o mesmo
comando da pasta nova.

Sem internet (ou com a consulta recusada), a conferência não acontece: aparece uma linha
`ℹ️  versão do pacote: não conferida — <motivo>` e o comando segue. Com a checagem desligada (`check_updates: false`
ou `SDD_OPEN_CHECK_UPDATES=0`), ele segue sem linha nova; é assim também que se segue de propósito com um pacote
atrasado.

## A assinatura

Depois de mostrar o plano e antes de perguntar, o `upgrade` confere se a pasta do pacote é a que foi publicada: baixa da Release o
`sdd-open-<versão>.tar.gz` e o `atestado.sigstore.json` (2 MB), confere a assinatura com o `gh` e compara os arquivos
do pacote baixado com os da sua pasta, todos os que podem chegar ao projeto. Não pede login no GitHub. O `init` faz a
mesma conferência antes de instalar.

- Conferiu: `✅ assinatura: o pacote v2.46.0 é o publicado em github.com/robertodiasduarte/sdd-open, sem alteração`.
- Não deu para conferir (sem `gh`, `gh` antigo, sem internet, versão do clone sem Release): `⚠️  assinatura: não
  conferida — <motivo>; o upgrade segue.`, com o conserto na linha de baixo.
- A assinatura não confere, ou um arquivo da pasta difere do publicado: o `upgrade` para **antes de escrever qualquer
  coisa**, diz o que fazer e sai com código `2`.

O resultado fica no registro, na linha `assinatura: conferida` ou `assinatura: não conferida (<motivo>)`. Conferir à
mão um pacote baixado: [Conferir a assinatura](../../README.pt-BR.md#-conferir-a-assinatura).

## No código-fonte do SDD Open

Quem trabalha no próprio repositório do SDD Open (clone, worktree ou fork) não tem um pacote instalado para conferir. Ali
a abertura das skills troca o ⚠️ da assinatura por:

```text
ℹ️ Código-fonte do SDD Open: a assinatura RDD não se aplica aqui, só no projeto que instala o pacote.
```

O `verificar` responde `RESULTADO: NÃO SE APLICA`, com código `20`. Não rode `init` nem `upgrade` nessa pasta: eles
instalariam o pacote por cima do código-fonte, e o ⚠️ voltaria. O ⚠️ também continua no pacote baixado da Release, na
pasta copiada para outro projeto e no clone raso (`--depth`), porque neles não dá para provar que é o código-fonte. A
linha não diz que os arquivos são os publicados.

## Projeto instalado pela `main`

Antes, os comandos de instalar baixavam a `main`, que costuma estar à frente da última versão publicada. O registro
desses projetos tem uma versão como `v2.46.1-5-g1a2b3c4`. Os comandos acima também servem para eles:

- os arquivos do projeto são os mesmos da versão publicada: o `upgrade` aceita, e só o registro muda;
- o projeto tem arquivos que ainda não saíram numa versão publicada: o `upgrade` para sem escrever nada (código `64`).
  Não precisa fazer nada agora; quando sair a próxima versão, repita os comandos.

## O plano

O `upgrade` compara cada arquivo que o pacote instala (as skills em `.agents/skills/` e os arquivos de `sdd/` que o
`init` copia) com a versão nova e com a instalação anterior, registrada em `sdd/open-instalado.txt`:

| Linha do plano | O que é | O que o `upgrade` faz |
|---|---|---|
| `= N iguais ao pacote novo` | o arquivo já é o da versão nova | nada |
| `+ N novos` | o pacote novo tem e o projeto não | copia |
| `~ N do pacote, sem edição sua` | o arquivo é o que a versão anterior instalou | troca pela versão nova |
| `⚠️ N editados por você` | o arquivo difere da versão anterior e da nova | **não toca**; põe a versão nova ao lado |
| `⚠️ N saíram do pacote` | a versão anterior instalou, a nova não tem mais | **não apaga**; só avisa |

Antes do `[y/N]` ele diz: "Nada que você editou será tocado. Nada será commitado." Até 10 nomes por linha aparecem; o
resto, com `--verbose`.

## Depois

- Cada arquivo editado ganha, em `sdd/upgrade/<versão>/`, o `<arquivo>.novo` (a versão nova) e o `<arquivo>.diff` (o
  que muda do seu para o novo). Mescle quando quiser; a pasta pode ser apagada depois e não precisa ir para o git.
- O `upgrade` termina rodando o `sync` (adaptadores) e o `doctor`, e com `RESULTADO: ATUALIZADO` ou
  `RESULTADO: ATUALIZADO, N PARA MESCLAR`.
- Confira com `git status` e commite numa frente, como qualquer mudança. O `sdd/open-instalado.txt` vai junto: é ele
  que permite ao próximo `upgrade` separar o que é do pacote do que é seu.
- Se algo falhar no meio, o registro não muda: rode o `upgrade` de novo, ele retoma (o que já foi copiado vira "igual").

## Projeto instalado antes da v2.17.0

Esses projetos não têm o `sdd/open-instalado.txt`. Sem ele, o `upgrade` para antes de escrever e pede o pacote da
versão que o projeto tem, com `--de`:

```bash
bash ~/sdd-open/bin/sdd-open.sh upgrade --de v2.12.1    # a tag da versão que o projeto tem (do clone)
# ou, com a pasta do pacote antigo (o nome precisa ser sdd-open-vX.Y.Z):
git -C ~/sdd-open archive --prefix=sdd-open-v2.12.1/ v2.12.1 | tar -x -C /tmp
bash ~/sdd-open/bin/sdd-open.sh upgrade --de /tmp/sdd-open-v2.12.1
```

Não sabe a versão? Veja a mensagem do commit que instalou o SDD Open
(`git log --reverse --oneline -- sdd/playbook.md | head -1`) ou a Release que você baixou. Se a pasta do `--de` não
parecer a versão do projeto (menos da metade dos arquivos batem), o plano avisa antes do `[y/N]`.

## Códigos de saída

`0` atualizado, em dia, simulação ou cancelado · `1` falha de escrita (rode de novo, ele retoma) · `2` o pacote não
confere com o publicado (nada foi escrito) · `64` uso ou pré-condição: sem registro e sem `--de`, `--de` que não é
pacote, pacote mais velho que o projeto, pacote atrás da última versão publicada, projeto da `main` com arquivos
ainda não publicados, versão do pacote desconhecida.
