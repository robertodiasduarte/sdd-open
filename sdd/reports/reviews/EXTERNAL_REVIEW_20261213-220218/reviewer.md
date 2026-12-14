## 1. **Veredito geral**

**APROVADO COM RESSALVAS**

O diff implementa o fluxo principal previsto, com módulo compartilhado, gravação por acréscimo, confirmação, reenvio e documentação. Há um defeito na validação de arquivos malformados: uma proposta sem autor pode passar no `--checar` e desaparecer do Prompt de início sem aviso.

## 2. **Conformidade com o DEFINE e o DESIGN**

- **AT-001 a AT-003:** os caminhos de criação, numeração, preservação das linhas e confirmação estão implementados, com testes correspondentes.
- **AT-004 e AT-005:** há validações das opções, limites, datas e dispensa de varredura, além da chamada à varredura para a linha nova.
- **AT-006 e AT-007:** cumprimento parcial. A organização das decisões e os diagnósticos existem, mas o parser aceita um estado malformado que provoca omissão silenciosa no prompt — R1.
- **AT-008:** o diff implementa reenvio com novo código, reconhecimento da decisão já enviada e recusa de alvo substituído, com testes desses cenários.
- **AT-009:** a fila permanece fora do commit de decisões; há testes de isolamento do quadro e preservação da chave `decisao:`.
- **AT-010:** ajuda, skill, molde e ambas as documentações foram atualizados, incluindo G14 e os limites conhecidos.
- **Verify Gate:** não é possível afirmar aprovação: não foram fornecidos resultados de execução, e a revisão solicitada é exclusivamente estática.
- **Limitação:** os auxiliares preexistentes e partes dos scripts estão fora do diff; suas garantias não puderam ser verificadas integralmente.

## 3. **Achados**

**R1 — `sdd/bin/decisoes.py:58` · MED · CONFIRMED**

O parser aceita uma linha `proposta por` com autor composto apenas de espaços e cria um estado inválido, que o prompt omite sem aviso.

**Cenário concreto:** um arquivo contém `- DEC-1 · 2026-12-13 · proposta por   · texto`. A expressão regular aceita os espaços como autor; em seguida, `.strip()` transforma o campo em `proposta por`, e `partition(" por ")` deixa de separar estado e autor. A linha entra sem erro com estado `proposta por`: `decisoes --checar` retorna sucesso, mas `ficha --prompt` não a inclui entre as propostas nem informa linha fora do molde. Isso contraria o diagnóstico prometido para arquivos malformados.

## 4. **Bloco de vereditos**

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/decisoes.py","linha":58,"severidade":"MED","confianca":"CONFIRMED","resumo":"Uma proposta com autor composto apenas de espaços passa no --checar e é omitida do Prompt de início sem aviso."}
VERDICTS>>>