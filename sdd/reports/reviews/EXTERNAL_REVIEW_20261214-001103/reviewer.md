## 1. Veredito geral

**REPROVADO**

O diff implementa a maior parte do contrato, mas o reenvio pode declarar sucesso sem gravar a decisão solicitada: uma linha histórica já substituída é confundida com a confirmação de que o primeiro envio entrou. Isso compromete o registro por acréscimo e viola o AT-008.

## 2. Conformidade com o DEFINE e o DESIGN

| Critério | Avaliação pelo material fornecido |
|---|---|
| AT-001 | Implementado: arquivo próprio, commit exclusivo e ensaio sem envio, com testes correspondentes. |
| AT-002 | Implementado: numeração pelo maior código, acréscimo, estados e data explícita. |
| AT-003 | Implementado: substituição e confirmação com reaproveitamento do texto. |
| AT-004 | As recusas previstas estão representadas no código e nos testes. |
| AT-005 | A linha nova passa pela varredura; a dispensa é recusada também no texto copiado por `--confirma`. |
| AT-006 | Implementado: decididas e propostas vigentes, nessa ordem, com aviso para linhas inválidas. |
| AT-007 | Implementado: listagem com estado e conferência do molde compartilhado. |
| AT-008 | **Não cumprido integralmente:** o reconhecimento de envio já realizado aceita uma decisão histórica que já estava substituída antes da tentativa, conforme R1. O teste existente cobre somente uma linha correspondente acrescentada durante a concorrência. |
| AT-009 | O diff mantém as decisões fora do quadro e inclui testes de preservação dos contratos existentes. |
| AT-010 | Uso, skill, molde e ambas as documentações foram atualizados, incluindo G14 e os limites conhecidos. |

O BUILD_REPORT informa Verify Gate com exit 0, 4.123 testes e 11 pulados. Essa execução não foi verificada independentemente nesta revisão; o cenário de R1 não aparece nos testes fornecidos.

## 3. Achados

### R1 — Reconhecimento indevido de sucesso no reenvio

` sdd/bin/roadmap-gravar.sh:1109` — **HIGH · CONFIRMED**

A busca por uma linha correspondente no reenvio inclui decisões históricas substituídas, permitindo declarar `ENVIADO` sem acrescentar a decisão solicitada.

**Cenário concreto:** o arquivo contém `DEC-1` com data de hoje, estado `proposta` e texto `X`; `DEC-2` substitui essa linha por `Y`. A pessoa solicita novamente uma proposta `X`, com a mesma data e sem `--substitui`. A primeira tentativa prepara `DEC-3`, pois a comparação inicial considera apenas decisões vigentes. Outra sessão acrescenta uma decisão diferente e provoca a recusa do push. Na segunda tentativa, a comparação da linha 1109 encontra a antiga `DEC-1`, ignorando que ela já estava substituída, e encerra com sucesso. A nova proposta `X` não é gravada nem aparece entre as decisões vigentes no prompt, contrariando o AT-008.

## 4. Bloco de vereditos

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/roadmap-gravar.sh","linha":1109,"severidade":"HIGH","confianca":"CONFIRMED","resumo":"O reenvio pode confundir uma decisão histórica já substituída com o pedido enviado e declarar sucesso sem gravar a nova decisão."}
VERDICTS>>>