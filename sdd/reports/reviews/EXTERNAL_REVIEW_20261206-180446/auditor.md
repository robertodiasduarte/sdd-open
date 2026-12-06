## Auditoria por achado

### R1@codex
**Veredito:** AGREE  
**Justificativa:** A regex `FORMA_ARGUMENTO = re.compile(r"^`[^`]+`\s*:\s*[^\s–—-]")` (`sdd/bin/design-lint.py:63`) aceita a crase de abertura de `` `—` `` como primeiro caractere válido, porque a crase não está no conjunto excluído `[^\s–—-]`. Assim, um argumento cujo valor de validação é só um traço em negrito ou crase passa no lint, contrariando AT-004.

### R2@codex
**Veredito:** AGREE  
**Justificativa:** A mesma regex (`sdd/bin/design-lint.py:63`) recusa o hífen inicial de `-100 <= ajuste <= 0`, barrando uma validação concreta de intervalo negativo como “argumento sem validação em código”, o que excede a restrição de só rejeitar traço vazio.

### R3@codex
**Veredito:** AGREE  
**Justificativa:** O teste `test_designs_de_features_saem_como_saiam_antes_da_frente` (`tests/test_design_lint.py:549`) depende de `git show e33e5a0` e chama `skipTest` quando não há `.git` (ambiente do `git archive` do Verify Gate). O Verify Gate nunca executa a comparação de não-regressão prometida pelo AT-006.

### R1@claude
**Veredito:** AGREE  
**Justificativa:** Idêntico ao R3@codex: o teste de não-regressão contra o lint anterior é pulado no Verify Gate (`tests/test_design_lint.py:549–550`), invalidando a prova do AT-006.

### R2@claude
**Veredito:** AGREE  
**Justificativa:** Em `sdd/bin/design-lint.py:158`, `valor.strip("`* .").lower() == "n/a"` não casa `'N.A.'` (vira `'na'`), permitindo que uma ferramenta irreversível com `Confirmação humana = "N.A. — sem tela"` passe sem a falta, fragilizando a G17.

### R3@claude
**Veredito:** AGREE  
**Justificativa:** O laço genérico de molde (`sdd/bin/design-lint.py:179`) exclui `CAMPOS_IRREVERSIVEL` da verificação; quando `Reversível? = sim`, campos como `Alternativa só leitura = {a ferramenta que mostra sem mudar}` passam sem falta, contrariando a Decision 2 do DESIGN.

## Achados novos

### N1 — `docs/llm-in-code.md:75` / `docs/pt-BR/llm-in-code.md:63` — HIGH

**Cenário concreto de falha:** O SDD DESIGN (tabela de Landmines) trata LM-012/LM-054 como “✔ tratado” e exige que o exemplo ilustrativo descreva a regra “em palavras, sem número” e sem “chave com forma de `sk-`”. O diff adiciona exatamente `a key shaped like \`sk-\`` na versão em inglês e `uma chave com forma de \`sk-\`` na versão em português. A `seguranca-varredura.sh` (que deveria barrar) não rodou no diff, ou o texto não foi neutralizado. O resultado é que o pacote público passa a conter o padrão proibido, quebrando o contrato de vendor-agnosticismo e expondo um artefato de segurança (formato `sk-` de chave de API) no exemplo.

As duas revisões deixaram passar esse defeito grave de violação de Landmine.

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1@codex","veredito":"AGREE","justificativa":"A regex aceita a crase de abertura de traço em negrito, permitindo argumento sem validação (AT-004)."}
{"achado":"R2@codex","veredito":"AGREE","justificativa":"A regex rejeita hífen inicial de intervalo negativo (ex. -100), barrando validação concreta."}
{"achado":"R3@codex","veredito":"AGREE","justificativa":"Teste de não-regressão é pulado no Verify Gate porque git show falha sem .git na árvore exportada."}
{"achado":"R1@claude","veredito":"AGREE","justificativa":"Mesma evidência de R3@codex: comparação com lint anterior nunca executa no Verify Gate."}
{"achado":"R2@claude","veredito":"AGREE","justificativa":"strip() não casa 'N.A.' como 'n/a', permitindo irreversível sem confirmação passar."}
{"achado":"R3@claude","veredito":"AGREE","justificativa":"Chaves de molde em campos condicionais de ferramenta reversível passam sem falta."}
{"achado":"N1","veredito":"NOVO","severidade":"HIGH","arquivo":"docs/llm-in-code.md","linha":75,"resumo":"Adiciona 'sk-' ao exemplo ilustrativo, violando Landmine LM-012/LM-054 que o DESIGN dizia tratado."}
VERDICTS>>>