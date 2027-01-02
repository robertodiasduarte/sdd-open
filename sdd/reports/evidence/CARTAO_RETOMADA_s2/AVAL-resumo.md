# Avaliação do comportamento (A-001): o agente mostra mesmo o cartão?

Sessões novas do agente (claude-opus-5-6, modo `-p`, sem conversa), cada uma na sua cópia de um projeto de exemplo instalado pelo `init`. O
pedido não cita o cartão. É amostra pequena.

## Versão final (a que vale)

| Situação | Pedido | Sessões | O que apareceu | Arquivo |
|---|---|---|---|---|
| abrir uma fase | `/sdd-brainstorm` com a ideia | 1 | cartão da fase, 5 linhas: 1 de 1 | `AVAL-1-abrir-fase.txt` |
| começar uma tarefa | `/sdd-build`, só a próxima tarefa | 3 | cartão da fase: 3 de 3 · as 2 linhas da tarefa que vem, na resposta final: 3 de 3 · as 2 linhas antes de mexer no código: 0 de 3 | `AVAL-2-tarefa-1.txt` a `-3.txt` |
| voltar no meio | `voltei` | 1 | cartão a pedido, com a tarefa 3 de 5: 1 de 1 | `AVAL-3-voltei.txt` |

**Leitura:** na resposta que a pessoa lê ao parar, o cartão apareceu sempre. A mensagem no meio do trabalho, antes de cada tarefa, está na
instrução, mas não é garantida; na conversa aberta ela não foi medida. Depois destas sessões, a `sdd-build` mudou só na frase do modo `briefs`, e o cartão, só no número da tarefa quando há prontas fora de ordem.

## Redações descartadas (situação "começar uma tarefa")

| Redação | Sessões | As 2 linhas da tarefa | Cartão da fase |
|---|---|---|---|
| "repita em Agora as linhas" | 1 | 0 de 1 | 1 de 1 |
| "mande na hora, antes do primeiro arquivo" | 3 | 1 de 3, antes do código | 1 de 3 |
| a mesma, com um aviso na saída do comando | 3 | 0 de 3, antes do código | 2 de 3 |

O aviso na saída do comando não ajudou e não ficou.
