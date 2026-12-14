# Atualize seu SDD Open

[English](../update-your-sdd-open.md)

O projeto não muda sozinho quando sai versão nova do SDD Open. Se você instalou há algumas semanas e não roda o
`doctor`, o seu projeto provavelmente está atrasado: as skills novas citam comandos que o script dele ainda não tem
(por exemplo, `roadmap-gravar.sh decisao` responde `verbo desconhecido: decisao` em projeto da v2.47). Esta página
diz como conferir e como atualizar sem perder o que você editou. A referência completa é [Atualizar o SDD Open num
projeto](upgrade.md).

## 1. Como saber a sua versão

- Abra o `sdd/open-instalado.txt` do projeto: a linha `versao:` é a versão instalada.
- Ou rode o `doctor` de dentro da pasta do projeto: `bash ~/sdd-open/bin/sdd-open.sh doctor`. Ele mostra a versão do
  projeto, a do pacote e a última publicada, e avisa `⚠️ saiu a vX.Y.Z` quando há uma maior.

## 2. Os comandos

Primeiro leve o pacote à última versão publicada, com os 3 comandos `git -C ~/sdd-open …` de
[Os comandos](upgrade.md#os-comandos). Depois, de dentro da pasta do projeto:

```bash
bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run       # mostra o plano, sem escrever nada
bash ~/sdd-open/bin/sdd-open.sh upgrade                 # mostra o plano de novo e pergunta [y/N]
```

O salto é de uma vez só, de qualquer versão com o `sdd/open-instalado.txt` (v2.17.0 em diante) até a atual: não
precisa passar pelas versões do meio.

## 3. O que acontece com o que você editou

| O arquivo | O que o `upgrade` faz |
|---|---|
| é do pacote e você não editou | troca pela versão nova |
| você editou | **não toca**; põe a versão nova ao lado, em `sdd/upgrade/<versão>/<arquivo>.novo` e `.diff` |
| saiu do pacote | **não apaga**; só avisa |

Nada é commitado: confira com `git status` e commite numa frente, junto com o `sdd/open-instalado.txt`.

## 4. Instalado antes da v2.55.0

Desde a v2.55.0 toda skill abre com uma linha que avisa quando o projeto está desatualizado. Projeto instalado antes
dela não tem essa linha: as skills dele são as da versão antiga, então ele não avisa nada até o 1º `upgrade`. Até lá,
o aviso só vem do `doctor`, da `sdd-new-session` e da `sdd-release`. Por isso vale rodar os comandos acima uma vez,
mesmo sem aviso nenhum.

## 5. Pacote atrasado

Se a pasta do pacote (`~/sdd-open`) está atrás da última versão publicada, o `upgrade` e o `init` param antes de
escrever qualquer coisa, também com `--dry-run`: dizem `🛑 este pacote (…) está atrás da última versão publicada (…)`
e saem com código `64`. Sem essa parada, eles instalariam a versão velha. O conserto vem na linha de baixo: com o
pacote num clone, os 3 comandos `git -C ~/sdd-open …` de [Os comandos](upgrade.md#os-comandos) e o mesmo comando de
novo; com a pasta baixada da Release, baixar a Release da versão publicada e rodar da pasta nova.

Sem internet, a conferência não acontece: o comando diz `ℹ️  versão do pacote: não conferida` e segue. Para seguir de
propósito com um pacote atrasado, rode com `SDD_OPEN_CHECK_UPDATES=0`.

## 6. Texto pronto para avisar os alunos

Copie e mande no canal da turma:

```text
Saiu versão nova do SDD Open. Projeto instalado há algumas semanas provavelmente está atrasado, e as skills novas
usam comandos que o projeto antigo não tem. Atualize: leve o pacote à última versão (git -C ~/sdd-open fetch,
checkout publicada, pull) e, na pasta do projeto, rode bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run e depois
sem o --dry-run. O que você editou não é tocado e nada é commitado. Passo a passo:
https://github.com/robertodiasduarte/sdd-open/blob/main/docs/pt-BR/atualize-seu-sdd-open.md
```
