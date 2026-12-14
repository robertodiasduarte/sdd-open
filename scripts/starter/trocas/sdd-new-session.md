# Trocas da sdd-new-session para o starter. A fila de frentes (F33 S2, com a ficha da F38) e a versão nova (F22) só valem com o sdd/bin do
# SDD Open: saem as duas, e a última linha volta a ser o item 5.

## SKILL.md
<<<< antes
Ofereça a skill `sdd-iniciar-repo` (vem com o sdd-open):
====
Ofereça a skill `sdd-iniciar-repo` (vem com o starter):
>>>> depois

<<<< antes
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
====
5. **Última linha, destacada**, na forma que vale para este computador:
>>>> depois

## SKILL.md
<<<< antes
**O que esta skill NÃO faz:** não commita, não faz push, não apaga (salvo a investigação `MOVIDO` do passo 4, já
copiada e conferida), não integra. Só cria (a exceção é a linha
da fila de frentes do Passo 3, com `sdd/bin/roadmap.sh`, o seu OK, e 11 sem a fila ⇒ nada). Fechar a frente
====
**O que esta skill NÃO faz:** não commita, não faz push, não apaga (salvo a investigação `MOVIDO` do passo 4, já
copiada e conferida), não integra. Só cria. Fechar a frente
>>>> depois
