# BRAINSTORM: F40 — Datas da frente e investigação inicial no quadro

> Brainstorm curto: as decisões de produto vieram do dono do projeto (2026-12-03), olhando o quadro publicado da F38
> numa plataforma de alunos. O lado da plataforma (painel, banco) é de outra fatia, fora deste repositório.

## Problema

O painel de uma frente mostra objetivo, benefícios, funções, prioridade e esforço, mas não responde a três perguntas
que quem acompanha a fila faz: **desde quando** a frente está na fila, **quando** ela acabou, e se houve uma
**investigação** antes de começar (o que se pesquisou sobre o sistema antes do Define). A investigação inicial hoje
não tem lugar: o `INVESTIGACAO_<F>.md` da `sdd-investigar` é temporário (sai na release) e é por feature, não por
frente; o que se escreve antes de abrir a frente fica solto numa pasta qualquer.

## Decisões já tomadas (dono do projeto, 2026-12-03)

1. O quadro ganha a **data de cadastro** (quando a frente entrou na fila) e a **data de conclusão**.
2. A **investigação inicial** é um documento permanente da frente, em **pasta própria**: `sdd/investigacoes/<ID>.md`.
3. O quadro publicado leva só **que ela existe e a data**; o caminho é a convenção (a plataforma o monta pelo id); o
   conteúdo nunca sai do repositório.
4. O "prompt de retomada" no painel é gerado pela plataforma com o que o quadro já tem: nada muda aqui.

## Abordagens

| | A — derivar do git (escolhida) | B — chaves escritas na fila | C — datas dentro da ficha |
|---|---|---|---|
| Como | `cadastro` = 1º commit da padrão com o título `## <ID> `; `conclusao` = data da `decisao` ou do último ledger `shipado`; `investigacao` = 1º commit do arquivo | `- cadastro: …` e `- conclusao: …` na fila | seção nova na ficha |
| Prós | nada a escrever; não descola do repositório (regra "nenhum status escrito" da F33) | lê rápido | — |
| Contras | um `git log` por frente | descola; a fila não guarda status (D da F33) | a ficha é texto do aluno; quebra o molde de 7 seções |

## YAGNI (fora)

- Data de início (primeiro documento de fase): o `ultimo_movimento` e as fatias já contam o andamento.
- Publicar o conteúdo ou um resumo da investigação; anexos binários.
- Mostrar as datas no texto do `estado`/`quadro` (o consumidor é o JSON; o texto fica como está).

## Próximo passo

`/sdd-define` → `sdd/features/DEFINE_F40_QUADRO_DATAS_INVESTIGACAO.md`.
