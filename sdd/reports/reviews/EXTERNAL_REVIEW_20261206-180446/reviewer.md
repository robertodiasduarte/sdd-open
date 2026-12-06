## 1. Veredito geral

**REPROVADO**

O diff implementa o contrato e o roteamento nas superfícies previstas, mas a validação dos argumentos aceita conteúdo sem validação e recusa uma validação legítima. Além disso, o teste de comparação com o lint anterior é sempre pulado no Verify Gate baseado em `git archive`.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-003:** há separação entre contratos de prompts e ferramentas, campos obrigatórios e exigências condicionais para irreversíveis. Entretanto, um contrato completo pode ser recusado pelo problema R2.
- **AT-004:** cumprimento parcial. A expressão regular não distingue corretamente uma validação preenchida de um marcador sem conteúdo, conforme R1 e R2.
- **AT-005:** a implementação confere referências de `Usada por` contra números de linhas `one-shot` e `loop`.
- **AT-006:** há testes de contagem e compatibilidade, mas a comparação com o comportamento anterior não roda no Verify Gate declarado, conforme R3.
- **AT-007 e AT-009:** as regras textuais, o roteamento nos dois modos e a exigência do teste de confirmação humana estão presentes, acompanhados dos testes de texto e mutantes.
- **AT-008:** o arquivo novo está no `MANIFEST.txt` e as versões das duas skills foram sincronizadas com o modo web. Não há alteração visível nas frentes explicitamente proibidas.

Limitação: o material não contém resultados de execução que comprovem a suíte completa, o gerador do starter, o teto das skills ou o job Windows.

## 3. Achados

### R1 — Validação ausente passa quando envolvida em marcação Markdown

`sdd/bin/design-lint.py:166` — **MED · CONFIRMED**

A conferência aceita uma validação composta apenas por traço quando ele está envolvido em crases ou negrito.

**Cenário:** mantendo o restante do contrato completo, preencher `Argumentos com efeito externo` com `` `telefone`: `—` `` faz `FORMA_ARGUMENTO` aceitar a crase como primeiro caractere da validação. Não há chaves de molde nem outro teste que rejeite esse conteúdo, e o lint aceita um argumento sem validação preenchida, contrariando o AT-004.

### R2 — Validação legítima iniciada por número negativo é recusada

`sdd/bin/design-lint.py:63` — **MED · CONFIRMED**

A expressão regular proíbe qualquer validação iniciada por hífen, mesmo quando há conteúdo concreto depois dele.

**Cenário:** um contrato completo com `` `ajuste`: -100 <= ajuste <= 0 `` é recusado como “argumento sem validação em código”. A regra documenta um intervalo válido, mas o primeiro caractere `-` está excluído pela expressão regular. Isso contraria a aceitação do contrato completo e excede a restrição contra valores compostos somente por traços.

### R3 — Verify Gate pula a comparação de não regressão

`tests/test_design_lint.py:549` — **MED · CONFIRMED**

O teste de comparação com o lint anterior é desativado no ambiente usado pelo próprio Verify Gate.

**Cenário:** o comando declarado extrai `git archive HEAD` e executa a suíte nessa árvore, que não contém `.git`. Assim, `r` recebe `None` e o teste chama `skipTest` antes de comparar qualquer DESIGN ou fixture. Uma alteração incompatível pode escapar dessa verificação com o gate verde, deixando sem execução a comparação prometida pelo AT-006.

## 4. Bloco de vereditos

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":166,"severidade":"MED","confianca":"CONFIRMED","resumo":"A conferência aceita validação composta apenas por traço quando envolvida em marcação Markdown."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":63,"severidade":"MED","confianca":"CONFIRMED","resumo":"A expressão regular recusa validações legítimas iniciadas por número negativo."}
{"achado":"R3","arquivo":"tests/test_design_lint.py","linha":549,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação com o lint anterior é sempre pulada na árvore sem .git usada pelo Verify Gate."}
VERDICTS>>>