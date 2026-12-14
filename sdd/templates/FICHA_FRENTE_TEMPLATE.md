# {{CODIGO}} <nome da frente>

<!-- Ficha da frente: uma por frente, em sdd/frentes/<ID>.md na branch padrão. Grave só pelo gravador:
     bash sdd/bin/roadmap-gravar.sh incluir --nome … --features … --ficha <arquivo>   (frente nova)
     bash sdd/bin/roadmap-gravar.sh ficha <ID> --de <arquivo>                        (trocar a ficha)
     {{CODIGO}} vira o código da frente (F<n>), que o gravador dá: escreva-o no título e onde citaria o número.
     As 7 seções são fixas e nesta ordem; uma seção pode ficar vazia ("não sei" deixa vazio).
     Só Objetivo, Benefícios e Principais funções saem no quadro publicado (roadmap.sh quadro --json, até 600
     caracteres cada). Diagnóstico, Decisões, Perguntas abertas e Prompt de início ficam só no repositório.
     Não escreva dado pessoal de terceiros (nome, CPF, e-mail, telefone de cliente): a ficha fica no histórico do git,
     e regravá-la não apaga o que já foi gravado. -->

## Objetivo

<!-- Em 1 ou 2 frases: o que esta frente entrega quando estiver pronta. -->

## Benefícios

<!-- Para quem é e o que melhora para essa pessoa. -->

## Principais funções

<!-- O que ela faz, uma linha por função. -->

## Diagnóstico

<!-- O que já se sabe hoje: o problema, os números, o que já foi tentado. Fica só no repositório. -->

## Decisões

<!-- O que já foi decidido e por quê. Fica só no repositório. Decisão nova, com data, estado (decidida ou proposta)
     e quem decidiu, vai por acréscimo em sdd/decisoes/<ID>.md, que regravar a ficha não apaga:
     bash sdd/bin/roadmap-gravar.sh decisao <ID> --texto "…" (a skill sdd-roadmap conduz). -->

## Perguntas abertas

<!-- O que ainda falta decidir. Fica só no repositório. -->

## Prompt de início

<!-- O texto que a sessão nova recebe ao abrir a frente (a sdd-new-session o entrega). Fica só no repositório. -->
