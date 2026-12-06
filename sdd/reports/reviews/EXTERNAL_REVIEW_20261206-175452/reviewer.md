**Veredito geral — REPROVADO**

A implementação cobre a maior parte do fluxo previsto, mas ainda aceita contratos incompletos e traz uma orientação que exclui ferramentas somente de leitura. Essas lacunas comprometem o inventário que a feature pretende tornar verificável.

**Conformidade com o DEFINE e o DESIGN**

- **AT-001 e AT-003:** o diff separa ferramentas de prompts e verifica reversibilidade, alternativa somente de leitura e confirmação humana.
- **AT-002 e AT-004:** há verificações de preenchimento e formato, mas uma validação de argumento contendo apenas traço passa, conforme R1.
- **AT-005:** as referências de `Usada por` são conferidas contra linhas `one-shot` e `loop`.
- **DESIGN, decisão 3:** a existência do nome da ferramenta não é conferida, conforme R2.
- **AT-007:** as superfícies receberam o contrato, mas o fragmento restringe o inventário a ações que alteram dados, contrariando o escopo de toda ferramenta chamada pela IA, conforme R3.
- **AT-009:** os dois modos da Build exigem o teste de chamada sem confirmação e atribuem a recusa ao código.
- **AT-006, AT-008 e Verify Gate:** o material não contém resultados de execução que comprovem regressão, suíte completa, gerador do starter ou CI Windows. A comparação histórica acrescentada também é pulada quando não existe `.git`, como no archive usado pelo gate.

**Achados**

**R1 — `sdd/bin/design-lint.py:63` — MED — CONFIRMED**

A expressão de argumento aceita um traço como validação preenchida. Em um contrato válido nos demais campos, `Argumentos com efeito externo` contendo `` `telefone`: — `` passa: o campo inteiro não é considerado vazio e `\S` aceita o traço. O lint aprova, portanto, um argumento sem validação descrita, contrariando o AT-004.

**R2 — `sdd/bin/design-lint.py:241` — MED — CONFIRMED**

O lint registra a ferramenta sem verificar se seu nome está preenchido. Ao apagar `fechar_mes` da célula `Nome` de uma linha válida e manter seu número e contrato completos, `nome` fica vazio e nenhuma falta é acrescentada. O DESIGN é aceito apesar de a decisão 3 prometer a conferência da existência do nome.

**R3 — `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:26` — MED — CONFIRMED**

O critério de inclusão do fragmento exige alteração de estado e deixa ferramentas somente de leitura fora do inventário. Para uma ferramenta `consultar_saldo` que apenas consulta dados, a resposta a “a ação muda algo?” é negativa; seguindo esse roteador, o autor omite sua linha e contrato. Isso contraria a exigência de inventariar toda ferramenta chamada pela IA e diverge do modo web, que inclui leitura explicitamente.

**Bloco de vereditos**

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":63,"severidade":"MED","confianca":"CONFIRMED","resumo":"A expressão de argumento aceita apenas um traço como validação preenchida, aprovando contrato sem validação descrita."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":241,"severidade":"MED","confianca":"CONFIRMED","resumo":"O lint aceita uma linha de ferramenta com o nome vazio, contrariando a conferência prometida pelo DESIGN."}
{"achado":"R3","arquivo":"sdd/templates/fragments/LLM_PROMPTS_DESIGN.md","linha":26,"severidade":"MED","confianca":"CONFIRMED","resumo":"O roteador do fragmento condiciona a inclusão à alteração de estado e exclui ferramentas somente de leitura do inventário obrigatório."}
VERDICTS>>>