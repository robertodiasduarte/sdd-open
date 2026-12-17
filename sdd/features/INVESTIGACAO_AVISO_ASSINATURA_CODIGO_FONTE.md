# INVESTIGAÇÃO: AVISO_ASSINATURA_CODIGO_FONTE

Conferido em: 2026-12-16 · Commit: 50a1ca7a · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: Por que toda skill abre com "⚠️ Assinatura RDD não conferida neste projeto" no próprio repositório do SDD Open, e por que seguir o aviso não resolve?

## O que descobrimos

- O aviso sai porque falta o registro `sdd/open-instalado.txt`, e nenhum script distingue "projeto sem registro" de "código-fonte do pacote" (I-01, I-02).
- Seguir o aviso leva a um beco: `verificar` sai 20 e manda ao 1º upgrade; o `init` criaria 235 arquivos aqui e o `upgrade --de` gravaria o registro que não deve existir (I-03 a I-07).
- O zip da Release e uma cópia da pasta têm quase todos os arquivos do código-fonte: arquivo, sozinho, não prova nada (I-10, I-11).
- O histórico do git prova: o 1º commit do SDD Open é ancestral de qualquer clone, worktree ou fork, e de nenhum projeto comum (I-12, I-13).

## 1. Como funciona hoje

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | A frase lê só o registro; sem ele, cai no último `else` e imprime o ⚠️ "neste projeto" | sdd/bin/assinatura-frase.sh:74 |
| I-02 | codigo | A abertura repassa a frase como veio, sem olhar que pasta é | sdd/bin/abertura.sh:63 |
| I-03 | codigo | `verificar` sem versão no registro sai 20 e manda rodar o doctor e "o 1º upgrade" | bin/sdd-open.sh:1344 |

## 2. Quantos casos reais

O SDD Open não tem banco. Medido num clone descartável desta branch, com a consulta de versão desligada.

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-04 | codigo | `doctor` aqui sai 0 com 5 avisos que mandam rodar `init` ou `sync`, e diz que "o 1º upgrade pede --de" | bin/sdd-open.sh:941 |
| I-05 | codigo | `init --vendors claude` planeja 235 arquivos a criar e 1 a atualizar; aplicado, cria `.claude/`, `AGENTS.md`, `CLAUDE.md` e `sdd/config.yaml` e liga `core.hooksPath`, mas não grava o registro, porque `sdd/` já existia: o ⚠️ continua | bin/sdd-open.sh:874 |
| I-06 | codigo | `upgrade` sem registro sai 64 e pede `--de` | bin/sdd-open.sh:1176 |
| I-07 | codigo | `upgrade --de v2.58.0 --yes` termina em ATUALIZADO e grava o registro com `assinatura: não conferida (versão sem Release)`: o ⚠️ continua | bin/sdd-open.sh:1308 |

## 3. Todas as variantes

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-08 | inferido | Pastas que parecem o código-fonte: clone, worktree, fork, clone raso, zip da Release, cópia da pasta num projeto, clone que recebeu `init` | de I-05, I-10 |
| I-09 | codigo | No clone, o `VERSION` tem o texto `$Format` sem expandir | .gitattributes:11 |
| I-10 | codigo | No zip (`git archive`), o `VERSION` sai com a versão; `bin/`, `scripts/`, `tests/`, `MANIFEST.txt` e `.gitattributes` vão junto | .gitattributes:11 |
| I-11 | inferido | Uma cópia do clone sem o `.git` leva o `$Format` e todos os arquivos: só o histórico a separa do código-fonte | de I-09, I-10 |
| I-12 | nao_verificado | O commit 4669ca42 (15/08/2026) é a única raiz do histórico e ancestral da v2.58.0 e do HEAD; a pergunta ao git leva 16 ms | falta: um `caminho:linha`; visto com `git rev-list --max-parents=0 HEAD` e `git merge-base --is-ancestor` em 2026-12-16 |

## 4. Todos os caminhos

Varredura: open-instalado, assinatura-frase, abertura.sh, REGISTRO_REL, $Format

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-13 | inferido | Ter os objetos do SDD Open no repositório não basta para ser ancestral do HEAD; juntar os dois históricos exige um merge de propósito | de I-12 |
| I-14 | codigo | lê: a abertura lê a versão do registro para o aviso de versão; sem registro não há consulta | sdd/bin/abertura.sh:74 |
| I-15 | codigo | lê: o versao-nova lê a versão do registro | sdd/bin/versao-nova.sh:63 |
| I-16 | codigo | grava: o `init` só na 1ª instalação | bin/sdd-open.sh:874 |
| I-17 | codigo | grava: o `upgrade`, por último | bin/sdd-open.sh:1308 |
| I-18 | codigo | Os testes da F55 e da F66 exigem o ⚠️ num projeto sem registro | tests/test_f66_abertura.py:184 |

## 5. O que já existe parecido

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-19 | codigo | `raiz_de_clone` diz se a pasta é a raiz de um clone, de qualquer repositório: serve de parte, não de prova | bin/lib/versao.sh:22 |

## 6. Dados faltantes ou sujos

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-20 | inferido | O clone raso (`--depth`) não tem o 1º commit: não dá para reconhecer, e o ⚠️ fica | de I-12 |

## 7. Decisões, perguntas abertas e fora do escopo

- D-1: reconhecer por arquivos e histórico juntos, com qualquer sinal de instalação vencendo (base: I-05, I-11, I-13)
- D-2: fora do escopo: impedir `init` e `upgrade --de` no código-fonte (base: I-05, I-07)

## Consultas

Nenhuma: não há banco.
