## 1. Veredito geral

**REPROVADO**

O diff implementa o contrato nas superfícies previstas, mas o lint ainda aceita entradas que o DESIGN exige recusar. Além disso, a comparação de regressão prometida para AT-006 é ignorada no próprio Verify Gate.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-005:** os caminhos principais estão implementados e recebem testes. Permanecem lacunas na rejeição de campos sem conteúdo e na unicidade dos números do inventário (R1 e R2).
- **AT-006:** há testes de compatibilidade, mas a comparação com o lint anterior não roda no Verify Gate baseado em `git archive` (R3).
- **AT-007 e AT-009:** as regras aparecem nos modos local e web, incluindo validação dos argumentos e teste da chamada irreversível sem confirmação humana.
- **AT-008:** o teste novo consta no manifesto e as versões foram atualizadas. Não foram fornecidos resultados que comprovem suíte, starter e CI Windows verdes.
- **Limitação:** os dois arquivos `.pyc` adicionados estão representados como conteúdo binário, sem código legível para revisão.

## 3. Achados

### R1 — Campos condicionais aceitam apenas separadores

`sdd/bin/design-lint.py:156` — **MED · CONFIRMED**

O lint considera preenchidos campos compostos apenas por separadores, contrariando a regra explícita do DESIGN.

**Cenário:** em um contrato válido com `Reversível? = não`, substituir `Alternativa só leitura` por `;` e `Confirmação humana` por `,` não gera falta: esses valores passam tanto por `vazio_ou_molde` quanto por `NAO_SE_APLICA`. O contrato é aceito sem os dois conteúdos obrigatórios.

### R2 — Duplicidade entre número de prompt e ferramenta passa

`sdd/bin/design-lint.py:245` — **MED · CONFIRMED**

A verificação de números repetidos compara ferramentas apenas com outras ferramentas, permitindo duplicidade com uma linha de prompt.

**Cenário:** um inventário contém um prompt `one-shot` com `# = 1` e uma ferramenta também com `# = 1`, acompanhados de `#### Prompt 1:` e `#### Ferramenta 1:` completos. Com `Usada por = 1`, o lint aceita o inventário, embora o DESIGN determine rejeitar números de linha repetidos.

### R3 — Comparação de regressão é ignorada no Verify Gate

`tests/test_design_lint.py:584` — **MED · CONFIRMED**

O teste que compara o comportamento com a versão anterior é pulado quando executado pelo Verify Gate definido para a feature.

**Cenário:** o gate extrai `git archive HEAD` para um diretório sem `.git`; consequentemente, `r` recebe `None` e o teste executa `skipTest`. Uma regressão nos DESIGNs existentes pode passar pelo gate sem a comparação exigida por AT-006.

## 4. Bloco de vereditos

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":156,"severidade":"MED","confianca":"CONFIRMED","resumo":"Campos obrigatórios da ferramenta irreversível aceitam valores compostos apenas por separadores."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":245,"severidade":"MED","confianca":"CONFIRMED","resumo":"A checagem de duplicidade permite que uma ferramenta tenha o mesmo número de uma linha de prompt."}
{"achado":"R3","arquivo":"tests/test_design_lint.py","linha":584,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação de regressão exigida por AT-006 é ignorada no Verify Gate executado sem diretório .git."}
VERDICTS>>>