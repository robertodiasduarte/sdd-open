Aqui está a auditoria completa.

---

## 1. Auditoria por achado

### **R1@codex** — AGREE

O achado está correto: a função `vazio_ou_molde` (compilada de `VAZIO_OU_TRACO` em `sdd/bin/design-lint.py`) só rejeita vazios, traços e espaços, mas não reconhece `;` ou `,`. Isso permite que campos como `Confirmação humana` ou `Alternativa só leitura` com apenas separadores passem no lint sem serem considerados ausentes, contrariando o DESIGN (Pattern 3: “Um campo só de separadores (`;`, `,`) é ausente”). O cenário descrito (“substituir `Confirmação humana` por `;`”) realmente não gera falta.

### **R1@claude** — AGREE

O teste `test_designs_de_features_saem_como_saiam_antes_da_frente` (em `tests/test_design_lint.py`, linha ~586) depende da presença de `.git` e do commit `e33e5a0`. O Verify Gate roda a partir de `git archive HEAD`, que não contém `.git`; nesse ambiente o teste vira `skipTest` e a não regressão dos DESIGNs em `sdd/features/` não é verificada. O achado é factual e a cobertura fica incompleta para o cenário prometido no DEFINE AT‑006.

---

## 2. Achados novos

**N1** — HIGH  
**Arquivo:** `sdd/bin/design-lint.py` (linha ~247, na mensagem de Tipo inválido)  
A mensagem de erro para Tipo inválido foi alterada de `"esperado one-shot ou loop"` para `"esperado one-shot, loop ou ferramenta"`. A classe `Prompts` em `tests/test_design_lint.py` **não foi atualizada** e verifica a string antiga. Isso quebra a não regressão (AT‑006) para designs sem ferramenta, pois o exit e a falta mudam. O claude mencionou a possibilidade como limitação, mas não registrou como defeito; o codex silenciou.  
**Cenário concreto:** qualquer DESIGN (com ou sem ferramenta) que tenha uma linha com Tipo inválido produz uma saída com a nova string; um teste da classe `Prompts` que procure pela substring `"esperado one-shot ou loop"` falhará, tornando o gate vermelho.

**N2** — MED  
**Arquivo:** `sdd/bin/design-lint.py` (linha ~243, no trecho que adiciona o `#` a `numeros_prompt`)  
Quando uma linha de inventário tem o mesmo número `#` que outra linha, sendo uma `ferramenta` e a outra `one-shot`/`loop`, o código não gera falta de duplicidade: o dicionário `ferramentas` e o conjunto `numeros_prompt` passam a conter a mesma chave. Isso permite, por exemplo, que uma ferramenta se refira a si mesma em `Usada por` (se o `#` coincidir com o de um prompt), o que é inválido porque `Usada por` só deve citar linhas one‑shot ou loop. O código só detecta duplicatas entre duas ferramentas.  
**Cenário concreto:** colocar no inventário uma linha `ferramenta` com `# 2` e uma linha `one-shot` também com `# 2` (erro de digitação). O lint não reclama e a ferramenta pode usar “Usada por 2” (que o lint considerará válido por `2` estar em `numeros_prompt`), mesmo que a linha 2 seja a própria ferramenta ou outra ferramenta.

---

## 3. Bloco de vereditos

<<<VERDICTS
{"achado":"R1@codex","veredito":"AGREE","justificativa":"O lint aceita campo com apenas separadores porque vazio_ou_molde não inclui ';' nem ','; Confirmação humana ';' passa, conforme sdd/bin/design-lint.py (função vazio_ou_molde usada em lint_ferramentas)."}
{"achado":"R1@claude","veredito":"AGREE","justificativa":"O teste test_designs_de_features_saem_como_saiam_antes_da_frente pula no Verify Gate por depender de .git ausente no git archive, deixando a não regressão dos sdd/features/ sem cobertura."}
{"achado":"N1","veredito":"NOVO","severidade":"HIGH","arquivo":"sdd/bin/design-lint.py","linha":247,"resumo":"Mensagem de Tipo inválido alterada para 'esperado one-shot, loop ou ferramenta' quebra teste de regressão na classe Prompts não atualizada, violando AT-006."}
{"achado":"N2","veredito":"NOVO","severidade":"MED","arquivo":"sdd/bin/design-lint.py","linha":243,"resumo":"O lint não detecta número de linha duplicado entre ferramenta e one-shot/loop; mesmo # pode ser usado nos dois tipos."}
VERDICTS>>>