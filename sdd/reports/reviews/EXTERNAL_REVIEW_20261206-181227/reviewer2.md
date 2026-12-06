## 1. Veredito geral

**APROVADO COM RESSALVAS.** O lint, o molde, as skills, o modo web e os docs cumprem AT-001 a AT-005, AT-007 e AT-009, e o contrato de mensagens do Pattern 3 do DESIGN foi implementado como descrito. Li o `lint_ferramentas`, o pareamento por número, a contagem separada de blocos de prompt e de ferramenta, e as condições `if reversivel == "não":` e `if not FORMA_ARGUMENTO.match(item):`, uma vez cada. Não encontrei defeito de correção ou segurança no lint. A ressalva é que o AT-006 (não regressão sobre os DESIGNs de `sdd/features/`) não é provado pelo Verify Gate declarado: o teste que o cobre vira `skip` quando roda de um `git archive`. Não achei tentativa de instrução dirigida ao revisor dentro do DIFF.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-005:** cumpridos. A classe `Ferramentas` cobre o contrato completo passando sem campos de prompt e uma falta por AT: campo ausente, vazio, traço ou molde; `Reversível?` inválido; irreversível sem alternativa ou sem confirmação; argumento sem validação; `Usada por` inexistente. As mensagens batem com o Pattern 3.
- **AT-006:** cumprido só em parte. A linha de ferramenta sem bloco é falta, e `test_fixture_de_design_sai_como_antes_da_frente` cobre a fixture no gate. A comparação com o exit de antes sobre `sdd/features/` não roda no gate (ver R1). A mensagem de Tipo inválido mudou para "esperado one-shot, loop ou ferramenta", o que o DESIGN prevê expressamente e não conta como divergência.
- **AT-007 e AT-009:** cumpridos. Conferi uma a uma as frases do Pattern 4 nas 11 superfícies e todas aparecem no diff. A frase do AT-009 aparece uma vez em `sdd-build/SKILL.md`, e o texto diz que a confirmação é do código.
- **AT-008:** não verificável só pelo diff. `MANIFEST.txt` traz o teste novo, as versões foram subidas junto nos `SKILL.md` e nos `MODO_WEB.md`, e o teto de 500 linhas parece respeitado. O resultado da suíte, do gerador do starter e do job `testes-windows` não está no material.
- **Limitação:** os 35 testes antigos de `test_design_lint.py` e a premissa A-001 não estão no diff. Se algum teste antigo fixa o texto "esperado one-shot ou loop", ele quebraria com a mensagem nova. Isso não pôde ser verificado.
- **Pontos menores sem achado:** o `NAO_SE_APLICA` trata como ausente o texto que começa com `nenhum`, e o `NENHUM` aceita qualquer texto depois de "nenhum" em Argumentos. Ambos são decisões do DESIGN (Pattern 3).

## 3. Achados

**R1 · `tests/test_design_lint.py:586` · MED · CONFIRMED**
- **Defeito:** a comparação do AT-006 com o exit do lint anterior, sobre os DESIGNs de `sdd/features/`, vira `skipTest` no ambiente do Verify Gate, então o gate não prova a não regressão que o DEFINE promete.
- **Cenário:**
  - O gate roda de `git archive HEAD` extraído, sem `.git`.
  - Nessa cópia, `sdd/features/` não existe (a própria docstring reconhece isso).
  - Em `test_designs_de_features_saem_como_saiam_antes_da_frente`, a condição `(RAIZ / ".git").exists()` é falsa, `r` fica `None` e o teste chama `self.skipTest(...)`.
  - O `e33e5a0` está fixo no código. Com checkout raso no CI, ou com o commit descartado depois de um squash, o `git show` falha e o teste também é pulado.
  - Se uma edição futura mudar o exit de um DESIGN existente sem linha `ferramenta`, o gate continua verde. Só a fixture única de `test_fixture_de_design_sai_como_antes_da_frente` fica protegida.

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":586,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação do AT-006 com o lint anterior sobre sdd/features vira skipTest no git archive do Verify Gate, que não prova a não regressão prometida."}
VERDICTS>>>