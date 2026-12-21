# Escopo RTC do projeto

- **Período:** de {AAAA-MM-DD} até {AAAA-MM-DD | aberto}
- **Regimes:** {regular | simples | simples-por-fora | mei — um ou mais, separados por vírgula}
- **Documentos:** {nfe | nfce | nfse | cte | bpe | nenhum — um ou mais, separados por vírgula}

<!--
Como preencher (apague este comentário no escopo gravado). O `rtc_review.py funil` e o `conferir` leem as 3 linhas
em negrito acima. Campo ausente, valor fora da lista, data fora da forma AAAA-MM-DD ou fim antes do início dão
"escopo ausente" (exit 3), e a skill refaz a pergunta.

- Período: o dia em que o sistema começa a valer e o dia em que deixa de valer, ou "aberto" quando não tem fim.
  O funil traz toda regra cuja vigência cruza esse período, inclusive as da transição (2026 a 2033).
- Regimes: regular (lucro real ou presumido, regime regular do IBS e da CBS) · simples (Simples Nacional, recolhendo
  IBS e CBS dentro do DAS) · simples-por-fora (optante do Simples que recolhe IBS e CBS por fora) · mei.
- Documentos: os documentos fiscais que o sistema emite ou lê — nfe (NF-e, modelo 55) · nfce (NFC-e, modelo 65) ·
  nfse (NFS-e nacional) · cte (CT-e) · bpe (BP-e) · nenhum (o sistema não toca em documento fiscal).
- O escopo é do projeto, não de um DEFINE: a skill o confirma em 1 linha a cada revisão, e "mudou" reabre só a
  pergunta mudada.
-->
