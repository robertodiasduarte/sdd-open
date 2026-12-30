# Escopo IRPF do projeto

- **Anos-calendário:** de {AAAA} até {AAAA | aberto}
- **Residência:** {residente | nao-residente | saida-definitiva — um ou mais, separados por vírgula}
- **Rendimentos:** {trabalho | aluguel | lucros-dividendos | aplicacoes | ganho-de-capital | exterior | rural | outros — um ou mais, separados por vírgula}

<!--
Como preencher (apague este comentário no escopo gravado). O `irpf_review.py funil` e o `conferir` leem as 3 linhas
em negrito acima. Campo ausente, valor fora da lista, ano fora da forma AAAA ou ano final antes do inicial dão
"escopo ausente" (exit 3), e a skill refaz a pergunta.

- Anos-calendário: o ano em que a pessoa recebe o rendimento, e não o ano em que entrega a declaração. A declaração
  entregue em 2026 trata do ano-calendário 2025. Escreva "aberto" quando o sistema não tem data para acabar. O ano
  entra inteiro, de 1º de janeiro a 31 de dezembro.
- Residência: a da pessoa física que recebe — residente (mora no Brasil para o imposto) · nao-residente (mora fora) ·
  saida-definitiva (deixou ou vai deixar o Brasil).
- Rendimentos: trabalho (salário, pró-labore, autônomo) · aluguel · lucros-dividendos (inclui juros sobre capital
  próprio) · aplicacoes (renda fixa, bolsa, fundos, criptoativos, previdência) · ganho-de-capital (venda de bens) ·
  exterior (o que vem de fora do Brasil) · rural · outros (pensão, prêmios, benefício de previdência).
- O escopo é do projeto, não de um DEFINE: a skill o confirma em 1 linha a cada revisão, e "mudou" reabre só a
  pergunta mudada.
-->
