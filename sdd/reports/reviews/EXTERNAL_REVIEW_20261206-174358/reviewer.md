## 1. Veredito geral

**REPROVADO**

O diff implementa o contrato e seu roteamento nos dois modos, mas o lint ainda aceita ferramentas sem contrato próprio e campos obrigatórios sem conteúdo válido. Também rejeita validações concretas que usam chaves. Esses comportamentos impedem considerar cumpridos os critérios de aceitação.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 e AT-003:** os caminhos usuais estão implementados, incluindo dispensa dos campos de prompt e exigência de alternativa e confirmação para ferramentas irreversíveis.
- **AT-002, AT-004 e AT-005:** atendimento incompleto. Listas sem itens passam, enquanto validações preenchidas com quantificadores entre chaves são recusadas (R2 e R3).
- **AT-006:** o uso de dicionários com `setdefault` elimina linhas de ferramenta com número repetido, comprometendo a conferência de um contrato por linha (R1). O teste sobre DESIGNs existentes também não compara o exit nem as faltas com uma referência anterior.
- **AT-007 e AT-009:** as regras textuais e os testes correspondentes aparecem nas superfícies previstas, incluindo os dois modos da Build.
- **AT-008 e Verify Gate:** há inclusão do teste no `MANIFEST.txt` e atualização das versões. Não há resultados de execução no material para confirmar suíte, starter, teto das skills ou CI macOS/Windows.

## 3. Achados

### R1 — Linhas com o mesmo número perdem seu contrato individual

`sdd/bin/design-lint.py:225` — **HIGH · CONFIRMED**

`ferramentas.setdefault(numero, nome)` descarta silenciosamente ferramentas posteriores com o mesmo número, permitindo aprovação sem contrato próprio para cada linha.

**Cenário:** o inventário contém duas ferramentas diferentes com `# = 2`, mas somente um bloco `#### Ferramenta 2:` completo para a primeira. A segunda linha desaparece do dicionário, ambas ficam fora da contagem de prompts e nenhuma falta é emitida pelo contrato ausente da segunda ferramenta.

### R2 — Listas obrigatórias aceitam somente separadores

`sdd/bin/design-lint.py:157` — **MED · CONFIRMED**

A validação ignora itens vazios sem exigir pelo menos um item válido em argumentos ou referências de uso.

**Cenário:** com os demais campos completos, `Argumentos com efeito externo = ;` passa pela verificação inicial e produz zero itens para validar. Analogamente, `Usada por = ,` produz apenas referências vazias, ignoradas na linha 163. O contrato é aceito sem declarar `nenhum`, uma validação de argumento ou qualquer prompt consumidor.

### R3 — Chaves de validações concretas são tratadas como molde

`sdd/bin/design-lint.py:114` — **MED · CONFIRMED**

`vazio_ou_molde` usa `CHAVE`, que considera qualquer conteúdo entre chaves um marcador não preenchido.

**Cenário:** um contrato declara `` `telefone`: o código exige correspondência integral com `[0-9]{10,11}` ``. O quantificador `{10,11}` é uma regra concreta de validação, mas o lint acusa ausência de `Argumentos com efeito externo` e reprova o DESIGN preenchido.

## 4. Bloco de vereditos

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":225,"severidade":"HIGH","confianca":"CONFIRMED","resumo":"Ferramentas com número repetido são descartadas silenciosamente, permitindo aprovação sem contrato próprio para cada linha."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":157,"severidade":"MED","confianca":"CONFIRMED","resumo":"Argumentos com efeito externo e Usada por aceitam listas compostas somente por separadores, sem nenhum item válido."}
{"achado":"R3","arquivo":"sdd/bin/design-lint.py","linha":114,"severidade":"MED","confianca":"CONFIRMED","resumo":"Validações concretas com chaves, como quantificadores de regex, são rejeitadas como campos de molde não preenchidos."}
VERDICTS>>>