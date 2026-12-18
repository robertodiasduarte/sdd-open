# Escopo NBC do projeto

- **Porte:** {grande | pequena | micro — um ou mais, separados por vírgula}
- **Setor:** {nenhum | sem-fins-lucrativos | agronegocio — um ou mais, separados por vírgula}
- **Ano:** {AAAA}

<!--
Como preencher (apague este comentário no escopo gravado). O `nbc_review.py funil` e o `conferir` leem as 3 linhas
em negrito acima; texto entre parênteses nelas é ignorado. Campo ausente, valor fora da lista ou ano fora da forma
AAAA dão "escopo ausente" (exit 3), e a skill refaz a pergunta.

- Porte é o contábil, não o fiscal (Simples Nacional não decide):
  micro = microentidade (NBC TG 1002) · pequena = pequena empresa (NBC TG 1001) · grande = normas completas.
  Com mais de um porte, o funil traz as regras de todos. Na dúvida, a skill mostra o critério de enquadramento
  da base nbc-quadro-geral em 1 frase.
- O setor é nenhum, ou o setor especial que o sistema atende — sem-fins-lucrativos (ITG 2002) ou agronegocio
  (NBC TG 29). "nenhum" junto de um setor vale como só o setor.
- O ano é aquele a partir do qual o sistema vale; o funil traz só as regras vigentes nele.
- O escopo é do projeto, não de um DEFINE: a skill o confirma em 1 linha a cada revisão, e "mudou" reabre só a
  pergunta mudada.
-->
