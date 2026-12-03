# BRAINSTORM: F38 — Ficha da frente, prioridade e esforço na fila

> Brainstorm curto: as decisões de produto já vieram do dono do projeto (2026-12-02); aqui ficam a abordagem e o
> que ficou de fora. Quem pediu usa o quadro da fila (`roadmap.sh quadro --json`) numa plataforma de alunos, que
> mostra cada frente num cartão; o lado da plataforma é de outra fatia, fora deste repositório.

## Problema

Uma linha da fila (`sdd/ROADMAP.md`) diz a ordem, as features, a branch e um "por que" de uma frase. Isso não basta
para decidir nem para começar: falta o objetivo da frente, o que ela traz, o que ela faz, e o que já se sabe dela
(diagnóstico, decisões, perguntas abertas). Também falta dizer, sem mudar a ordem, o quanto ela importa (prioridade)
e o quanto ela custa (esforço). Hoje isso fica num documento solto ou na cabeça de quem abriu a frente, e a sessão
nova que abre a frente começa do zero.

## Decisões já tomadas (dono do projeto, 2026-12-02)

1. Uma **ficha** por frente, com seções fixas: Objetivo, Benefícios, Principais funções, Diagnóstico, Decisões,
   Perguntas abertas, Prompt de início.
2. **Prioridade** `alta | média | baixa` é **etiqueta**: não reordena a fila. O lint avisa quando uma "alta" está
   abaixo de uma "baixa".
3. **Esforço** `formiga | girafa | elefante` (formiga = até 1 dia; girafa = 2 a 5 dias; elefante = mais de 1 semana).
   Convive com `apetite`, que é o teto de tempo que a pessoa aceita gastar.
4. O quadro publicado leva só o **resumo**: objetivo, benefícios, principais funções, prioridade e esforço.
   Diagnóstico, decisões e perguntas abertas nunca saem do repositório.
5. A ficha muda pelo mesmo gravador da fila, no mesmo commit da linha, com o mesmo protocolo (OK antes do envio,
   push sem força, conflito para).

## Abordagens

| | A — ficha em arquivo próprio (escolhida) | B — ficha dentro da `sdd/ROADMAP.md` | C — ficha no ESCOPO da frente |
|---|---|---|---|
| Onde | `sdd/frentes/<ID>.md`, uma por frente | chaves multilinha no bloco da frente | `sdd/features/ESCOPO_<F>.md` |
| Prós | a fila continua de uma linha por chave; leitor estrito intacto; a ficha cresce sem poluir a fila | um arquivo só | já existe |
| Contras | mais um arquivo no commit do gravador | quebra o formato da fila (multilinha) e o leitor de quem ainda não atualizou | o ESCOPO conta como documento de fase: a frente passaria a "começada" só por ter ficha |

A ficha **não** é documento de fase: uma frente com ficha e sem nada mais continua "sem começar".

## YAGNI (fora)

- Reordenar a fila pela prioridade; nota numérica; prioridade calculada.
- Ficha com seções livres; anexos; histórico da ficha além do git.
- Publicar o diagnóstico, as decisões ou as perguntas abertas, mesmo resumidos.
- Subir o `formato` do JSON: os campos são novos e opcionais.

## Próximo passo

`/sdd-define` → `sdd/features/DEFINE_F38_FICHA_DA_FRENTE.md`.
