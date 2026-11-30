# INVESTIGAÇÃO: {FEATURE}

Conferido em: {AAAA-MM-DD} · Commit: {sha curto do HEAD} · Vale até: o início do Build (código: até um arquivo citado mudar; dados: 7 dias)
Pergunta de partida: {a frase do aluno, como ele disse}

## O que descobrimos

{Até 5 linhas, em linguagem de aluno: o que muda a decisão. Cite os IDs (I-nn).}

<!-- Cada afirmação é uma linha de tabela: | I-nn | classe | afirmação | evidência |
     Classes e evidência exigida:
       codigo          caminho:linha (ex.: src/acesso.py:42)
       dados           Q-nn · AAAA-MM-DD · rodada por <quem>   (a consulta vai em ## Consultas, ### Q-nn)
       documentado     <documento> §<seção>
       informado       <quem>, AAAA-MM-DD                      (conferida? outra afirmação diz "confere I-nn")
       inferido        de I-nn[, I-nn]
       nao_verificado  falta: <o que faltou para verificar>
     Dos dados, só contagem ou formato: nunca nome, CPF, e-mail, telefone ou valor de um registro. -->

## 1. Como funciona hoje

{O caminho principal, no código. Com sdd/contexto/<slug>.md válido, cite o mapa do cartógrafo em vez de remapear.}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-01 | codigo | {o que o código faz} | {caminho:linha} |

## 2. Quantos casos reais

{Números dos dados. Sem acesso: a afirmação fica nao_verificado e a consulta vai pronta para o aluno rodar.}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|
| I-02 | dados | {quantos} | Q-01 · {AAAA-MM-DD} · rodada por {quem} |

## 3. Todas as variantes

{Cada tipo, categoria e formato do objeto que a mudança toca.}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|

## 4. Todos os caminhos

{Por onde alguém chega ao resultado, e quem mais lê ou grava o mesmo dado. A mudança cobre todos? Uma afirmação codigo
por ocorrência (grava / lê); para cada gatilho ou trava, por que caminho o valor muda sem passar por ele.}

Varredura: {cada coluna, tabela ou chave buscada em todo o repositório, separadas por vírgula}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|

## 5. O que já existe parecido

{Regra, função ou tela parecida, e por que serve ou não serve.}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|

## 6. Dados faltantes ou sujos

{O que a regra nova vai precisar e não está lá.}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|

## 7. Decisões, perguntas abertas e fora do escopo

{O que o Brainstorm e o Define consomem. Cite a base de cada decisão: (base: I-nn).}

| ID | Classe | Afirmação | Evidência |
|---|---|---|---|

- D-1: {decisão ou pergunta} (base: {I-nn})

## Consultas

### Q-01

```sql
-- só leitura: select, with … select, explain (sem analyze)
select count(*) from {tabela} where {condição};
```
