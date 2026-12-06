## 1. **Veredito geral**

**REPROVADO.** O diff implementa o contrato e seu roteamento nas superfícies previstas, mas o lint ainda aceita campos obrigatórios contendo apenas separadores, contrariando uma regra explícita do DESIGN. Isso permite aprovar uma ferramenta irreversível sem confirmação humana preenchida.

## 2. **Conformidade com o DEFINE e o DESIGN**

- **AT-001:** o código separa ferramentas de prompts e dispensa os campos exclusivos de prompt.
- **AT-002 e AT-003:** atendimento incompleto. Campos contendo apenas `;` ou `,` passam em situações nas quais o DESIGN determina que sejam considerados ausentes (R1).
- **AT-004 e AT-005:** a validação da forma dos argumentos e das referências a prompts está implementada, com testes.
- **AT-006:** há testes do caminho legado e comparação histórica. A comparação histórica, porém, é ignorada no ambiente do Verify Gate por depender de `.git`.
- **AT-007 e AT-009:** as regras aparecem nas superfícies previstas, incluindo os dois modos da Build, com testes de texto e mutantes.
- **AT-008:** o novo teste consta no `MANIFEST.txt`, e as versões da Design e da Build foram atualizadas também no modo web.

Limitação: não foram fornecidos resultados do Verify Gate, do gerador do starter ou do CI Windows; essas execuções não podem ser confirmadas pela leitura do diff.

## 3. **Achados**

**R1 — `sdd/bin/design-lint.py:117` — MED — CONFIRMED**

A detecção de campo ausente não reconhece valores compostos apenas por separadores, embora o DESIGN exija essa rejeição.

**Cenário concreto:** em um contrato completo com `Reversível? = não`, substituir `Confirmação humana` por `;` mantém o campo aprovado: `VAZIO_OU_TRACO` não reconhece o separador e `NAO_SE_APLICA` também não o rejeita. Com os demais campos válidos, o lint sai 0 sem haver confirmação humana preenchida. O mesmo ocorre com `Alternativa só leitura = ,` e `Efeito = ;`.

## 4. **Bloco de vereditos**

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":117,"severidade":"MED","confianca":"CONFIRMED","resumo":"O lint aceita campos obrigatórios contendo apenas separadores, permitindo aprovar ferramenta irreversível sem confirmação humana preenchida."}
VERDICTS>>>