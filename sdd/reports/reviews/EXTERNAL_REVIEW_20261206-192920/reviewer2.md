## 1. Veredito geral

**APROVADO COM RESSALVAS.** O diff cumpre os 9 ATs do DEFINE e segue o DESIGN, nos 19 arquivos do manifest e nos Patterns 3 e 4. As duas condições das sabotagens (`if reversivel == "não":` e `if not FORMA_ARGUMENTO.match(item):`) aparecem uma vez cada no lint. Não achei defeito de correção nem de segurança no caminho principal. Sobraram duas ressalvas de baixo impacto: uma exceção do teste do AT-006 que esconde o risco da premissa A-001, e uma conversão `int()` que pode lançar traceback com um dígito Unicode. Nada no DIFF tenta instruir o revisor.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-005:** cobertos pela classe `Ferramentas` em `tests/test_design_lint.py`, com um caso verde e um vermelho por falta, mais as bordas das rodadas de revisão. As mensagens batem com o Pattern 3.
- **AT-006:** cumprido em parte.
  - A contagem de linhas e blocos por tipo está correta (`n_prompt` contra `len(blocos)`), e a linha de ferramenta sem bloco é falta.
  - A comparação com o lint antigo (`e33e5a0`) sobre `sdd/features/` só roda onde há `.git` e o commit existe. No `git archive` do Verify Gate a pasta não existe (`sdd/** export-ignore`), então o gate prova só o golden da fixture. O BUILD_REPORT registra isso em "Decidi sozinho"; não conto como defeito, mas é menos do que o DEFINE prometia em "Cobertura".
  - A mensagem de Tipo inválido mudou para "esperado one-shot, loop ou ferramenta". É o que o DESIGN manda (Pattern 3), com o exit inalterado.
  - A premissa A-001 segue sem validação. Ver R1.
- **AT-007:** as 11 superfícies trazem as frases do Pattern 4, conferidas por `tests/test_f23a1_ferramenta.py` com mutante. As frases que li no diff estão presentes, e a frase do AT-009 aparece uma vez no `sdd-build/SKILL.md`.
- **AT-009:** a `sdd-build` (SKILL e `llm-prompt-gate.md`) exige o teste "a chamada da IA sem a confirmação humana não executa". O fragmento, os docs e a skill dizem que a confirmação é do código.
- **AT-008 e Verify Gate:** não posso reexecutar. O BUILD_REPORT afirma exit 0 em `5ab9890`, com 3.791 testes. As versões das skills subiram junto com as linhas dos dois `MODO_WEB.md` e os 11 pins de teste, e o `MANIFEST.txt` ganhou o teste novo.
- **Critério de prova:** os exemplos ilustrativos (`fechar_mes`/`close_month` e o argumento de telefone) estão nos docs en e pt-BR, marcados como ilustrativos.
- **Limitação:** `celulas`, `BLOCO_PROMPT` e `Sandbox.roda` não estão no diff. Assumi o comportamento pelo uso.

## 3. Achados

**R1 — `tests/test_design_lint.py:611` — LOW — PLAUSIBLE**
- **Defeito:** o teste de AT-006 pula (`continue`) todo DESIGN de `sdd/features/` que tenha uma célula `ferramenta`. Esse é exatamente o caso que a premissa A-001, ainda não validada, diz que mudaria o exit.
- **Cenário:** se algum DESIGN existente tiver `Tipo=ferramenta` (o lint antigo o recusava com exit 1), o lint novo pode passar a aceitá-lo ou a dar outras faltas. O teste não acusa nada, porque o pula em silêncio. A regressão de AT-006 fica invisível, e o teste só roda onde há `.git` e `e33e5a0`. Premissa não verificável pelo material: o conteúdo atual de `sdd/features/`.

**R2 — `sdd/bin/design-lint.py:181` — LOW — CONFIRMED**
- **Defeito:** `ref.isdigit()` seguido de `int(ref)` (e o mesmo par em `cels[c_num].strip().isdigit()` seguido de `int(cels[c_num])`) lança `ValueError` para caracteres que são `isdigit()` mas não decimais, como `²`.
- **Cenário:** `Usada por` = `1²` (marca de nota de rodapé) ou `#` = `²` faz o lint terminar com traceback. O exit continua 1, mas sem a frase `RESULTADO: VERMELHO` nem a falta nomeada, que o contrato do lint promete.

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":611,"severidade":"LOW","confianca":"PLAUSIBLE","resumo":"O teste de AT-006 pula em silêncio DESIGNs de sdd/features com célula ferramenta, escondendo o risco da premissa A-001 não validada."}
{"achado":"R2","arquivo":"sdd/bin/design-lint.py","linha":181,"severidade":"LOW","confianca":"CONFIRMED","resumo":"isdigit() seguido de int() lança ValueError com dígitos como '²' em Usada por ou na coluna #, dando traceback em vez da falta nomeada."}
VERDICTS>>>