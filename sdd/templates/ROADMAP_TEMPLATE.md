# Roadmap

> Molde da fila de frentes. Copie para `sdd/ROADMAP.md` e edite só na branch padrão (main): é de lá que o
> `bash sdd/bin/roadmap.sh` lê. A posição de cada frente é a ordem. Não escreva status: `roadmap.sh estado` mostra a
> fase, as fatias publicadas e onde cada frente está, a partir dos documentos, dos ledgers e das branches.
> Sem `sdd/ROADMAP.md`, nada muda no projeto. Guia: docs/fronts-queue.md.

formato: 1
corte: v1.0.0
<!-- corte: tudo o que foi publicado até esta tag (ou data AAAA-MM-DD) é passado e não pede linha na fila -->

## F1 Nome curto da frente
- features: F1_NOME_DA_FEATURE
- branch: feat/f1-nome
- por que: uma linha com o motivo desta posição
- apetite: 20 h até 2026-12-15
<!-- apetite (opcional): quanto tempo você aceita gastar na frente: "20 h", "até 2026-12-15" ou os dois -->
- prioridade: alta
- esforco: girafa
<!-- prioridade (opcional): alta, média ou baixa; é etiqueta, não muda a ordem (o lint avisa "alta" abaixo de "baixa") -->
<!-- esforco (opcional): formiga (até 1 dia), girafa (2 a 5 dias) ou elefante (mais de 1 semana) -->
<!-- ficha (opcional): sdd/frentes/F1.md, molde sdd/templates/FICHA_FRENTE_TEMPLATE.md, gravada pelo roadmap-gravar.sh -->

## F2 Outra frente
- depois de: F1
- features: F2_PRIMEIRA, F2B_SEGUNDA
- proxima: o que vem na próxima fatia, em poucas palavras
