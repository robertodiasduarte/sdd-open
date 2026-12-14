## 1. Veredito geral

**REPROVADO**

O diff segue a arquitetura proposta, mas não cumpre integralmente a validação de entrada e a cobertura exigida pelo DEFINE. Há também uma possível passagem da dispensa de varredura pelo caminho de confirmação, que precisa ser fechada.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-003:** o fluxo implementado contempla acréscimo, numeração, estados, substituição e confirmação, com testes correspondentes.
- **AT-004:** cumprimento parcial: `--data ""` é aceito como hoje, embora uma data explicitamente fora do molde deva ser recusada (R2).
- **AT-005:** o texto copiado por `--confirma` não passa pelo bloqueio explícito de dispensa (R1). Além disso, o teste do comportamento sem gitleaks é pulado justamente quando essa ferramenta está ausente (R3).
- **AT-006 e AT-007:** leitura, ordenação do prompt, indicação de substituição e diagnóstico do molde estão implementados.
- **AT-008:** o diff contempla renumeração no reenvio, reconhecimento da decisão já enviada e recusa de alvo substituído.
- **AT-009:** os caminhos de quadro permanecem separados das decisões; há testes de comparação e da chave `decisao:` existente.
- **AT-010:** ajuda, skill, template, documentação e MANIFEST receberam as alterações previstas.
- **Verify Gate:** não foi executado, conforme o escopo desta revisão; não é possível atestar `exit 0`.

Limitação: os auxiliares de varredura, montagem do commit e a base dos testes não estão integralmente no material; comportamentos que dependem deles não puderam ser confirmados.

## 3. Achados

### R1 — A confirmação não reaplica o bloqueio de dispensa ao texto copiado

`sdd/bin/roadmap-gravar.sh:1033` — **HIGH · PLAUSIBLE**

O bloqueio de `docs-varredura:` examina os argumentos antes de `--confirma` carregar o texto da proposta, deixando o texto copiado fora dessa proteção.

**Cenário:** a branch padrão contém uma proposta no molde, inserida manualmente ou por importação, com CPF válido e `docs-varredura: aceito` na mesma linha. Ao confirmar essa proposta, `TEXTO_DEC` inicialmente é `None`; depois o texto é copiado e enviado diretamente à varredura. Se o auxiliar preservar a dispensa descrita no SDD — implementação ausente do diff —, a confirmação acrescentará outra linha com o dado, contrariando o AT-005.

### R2 — Uma data explicitamente vazia é convertida em hoje

`sdd/bin/roadmap-gravar.sh:350` — **MED · CONFIRMED**

A expressão `OPC.get("--data") or datetime.date.today().isoformat()` trata uma data vazia como ausência da opção.

**Cenário:** `decisao F1 --texto "escolha" --data "" --push`, com frente existente e varredura aprovada, grava a decisão com a data atual. O AT-004 exige recusar a data fora do molde, sem enviar.

### R3 — O teste sem gitleaks também depende da presença do gitleaks

`tests/test_f62_decisao.py:142` — **MED · CONFIRMED**

O `skipUnless` aplicado à classe inteira desativa inclusive o teste destinado a verificar o funcionamento sem gitleaks.

**Cenário:** quando `s1.TEM_GITLEAKS` é falso, o unittest pula `test_sem_gitleaks_recusa_e_com_a_opcao_aplica_as_regras_proprias`. Assim, nessa configuração, a suíte deixa de verificar tanto a recusa obrigatória quanto a manutenção das regras de dado pessoal com `--aceito-nao-conferido`, exigidas pelo AT-005.

## 4. Bloco de vereditos

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/roadmap-gravar.sh","linha":1033,"severidade":"HIGH","confianca":"PLAUSIBLE","resumo":"O texto copiado por --confirma não passa pelo bloqueio explícito de docs-varredura:, podendo preservar uma dispensa de dado pessoal."}
{"achado":"R2","arquivo":"sdd/bin/roadmap-gravar.sh","linha":350,"severidade":"MED","confianca":"CONFIRMED","resumo":"--data vazio é convertido na data atual em vez de ser recusado como data fora do molde."}
{"achado":"R3","arquivo":"tests/test_f62_decisao.py","linha":142,"severidade":"MED","confianca":"CONFIRMED","resumo":"O skipUnless da classe pula também o teste do comportamento sem gitleaks quando a ferramenta está ausente."}
VERDICTS>>>