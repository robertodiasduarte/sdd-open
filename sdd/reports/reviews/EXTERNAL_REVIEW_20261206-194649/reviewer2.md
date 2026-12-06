## 1. Veredito geral

**APROVADO.** O diff entrega o que DEFINE e DESIGN prometem. O lint confere os seis campos do contrato, as mensagens são as do Pattern 3, e as sabotagens do DESIGN têm alvo único no arquivo (`if reversivel == "não":` e `if not FORMA_ARGUMENTO.match(item):`). As frases do Pattern 4 estão nos 11 arquivos de texto, e o DESIGN sem linha `ferramenta` segue pelo caminho antigo. Não achei defeito de correção ou segurança no lint. Restam dois achados LOW, ambos PLAUSIBLE, sobre a robustez do teste de regressão e uma ambiguidade de texto no fragmento. Não vi nenhuma tentativa de instrução dirigida ao revisor dentro do DIFF.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-005:** cumpridos. A linha `ferramenta` não exige campos de prompt, e a classe `Ferramentas` cobre cada falta com a mensagem nomeando ferramenta e campo, ou ferramenta e argumento. `Usada por` só aceita números de linhas one-shot ou loop, e a conferência de decimal evita traceback com dígitos como `²`.
- **AT-006:** cumprido no que roda no gate. Sem linha `ferramenta`, o caminho é o antigo, e a contagem de blocos `#### Prompt` passa a considerar só linhas de prompt. A comparação com o lint de `e33e5a0` sobre `sdd/features/` se pula sem `.git`, o que ocorre no Verify Gate (`git archive`). O BUILD_REPORT registra essa limitação como decisão, então não a trato como defeito. O DEFINE, porém, listava essa comparação na cobertura do gate, e o que cobre o gate é o golden da fixture.
- **AT-007 e AT-009:** cumpridos. As frases canônicas estão em todos os arquivos da tabela, a frase `a chamada da IA sem a confirmação humana não executa` aparece uma vez no `sdd-build/SKILL.md`, e o modo web a repete. O contrato diz que a confirmação é do código, em fragmento, docs e skills.
- **AT-008:** o `MANIFEST.txt` ganhou o teste novo, e os pins de versão foram atualizados. Não pude verificar a suíte nem o teto de 500 linhas pelo diff, só o relato de gate verde no BUILD_REPORT.
- **Desvios do DESIGN:** `FORMA_ARGUMENTO`, as constantes novas e as faltas de número repetido estão documentados nos Deviations e no DESIGN v1.3. Não os conto como divergência.

## 3. Achados

**R1** · `tests/test_design_lint.py:617` · LOW · PLAUSIBLE
O teste `test_designs_de_features_saem_como_saiam_antes_da_frente` fixa o SHA `e33e5a0` e se pula (`skipTest`) quando o `git show` falha.
- **Cenário:** um job de CI com checkout raso (`fetch-depth: 1`) tem `.git`, mas não tem o commit `e33e5a0`. O teste se pula em silêncio, e a regressão do AT-006 sobre `sdd/features/` deixa de ser verificada no `testes-windows` e no macOS.
- **Premissa não verificada:** a profundidade do checkout do CI não está no material.

**R2** · `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:115` · LOW · PLAUSIBLE
O fragmento mantém a frase "Num arquivo deste inventário, a saída 2 é o esperado e o arquivo é gravado", mas o novo texto define o "Arquivo de destino" da linha `ferramenta` como código da ferramenta, não como arquivo de prompt.
- **Cenário:** se o guard que produz a "saída 2" (fora do diff) trata todo destino do inventário como arquivo de prompt a ser gravado pela skill, o código da ferramenta, por exemplo `src/tools/close_month.py`, cai nessa regra. A Build pode bloquear ou rotear errado a escrita desse código.
- **Premissa não verificada:** o comportamento desse guard. Se ele só olha `**/prompts/**` ou linhas `one-shot` e `loop`, o achado cai.

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":617,"severidade":"LOW","confianca":"PLAUSIBLE","resumo":"O teste de regressão do AT-006 fixa o SHA e1 33e5a0 e se pula em silêncio em checkout raso, deixando a comparação com o lint antigo sem efeito no CI."}
{"achado":"R2","arquivo":"sdd/templates/fragments/LLM_PROMPTS_DESIGN.md","linha":115,"severidade":"LOW","confianca":"PLAUSIBLE","resumo":"A regra de saída 2 para arquivo do inventário pode atingir o código da ferramenta, cujo destino agora não é arquivo de prompt."}
VERDICTS>>>