# Revisão do diff F23A1: contrato de ferramenta

## 1. Veredito geral

**APROVADO COM RESSALVAS**

O diff entrega o que o DEFINE e o DESIGN pedem:
- o Tipo `ferramenta` no molde e no template;
- o bloco `#### Ferramenta N:` com os seis campos;
- o lint com as mensagens do Pattern 3 e as constantes que as sabotagens trocam (`if reversivel == "não":` e `if not FORMA_ARGUMENTO.match(item):`, uma vez cada);
- as frases do Pattern 4 nas 11 superfícies, com o teste de texto e o mutante;
- os exemplos ilustrativos nos dois idiomas;
- as versões subidas nos `SKILL.md`, nos `MODO_WEB.md` e nos testes de versão.

Há quatro ressalvas:
- **R1:** a troca de `n_linhas` por `n_prompt` na contagem de blocos muda as faltas de um DESIGN antigo sem a coluna `Tipo`, o que contraria a não-regressão do AT-006.
- **R2:** o teste que cobre o AT-006 nos DESIGNs de `sdd/features/` não compara o exit com o de antes, como o DEFINE promete, e por isso não pega a R1.
- **R3:** o critério de "chaves de molde" ficou mais largo do que o DESIGN decidiu.
- **R4:** linha ou bloco de ferramenta com número repetido é ignorado em silêncio.

Nada disso bloqueia o caminho principal.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001:** cumprido. A linha `ferramenta` faz `continue` antes de entrar em `tipos_prompt` e na contagem de blocos de prompt, e o bloco não exige campos de prompt. O teste é `test_contrato_completo_passa_sem_os_campos_de_prompt`.
- **AT-002:** cumprido para ausente, vazio, traço e molde, com o nome da ferramenta e do campo. Ressalva na R3: o critério de "chaves" é mais largo que "chaves de molde".
- **AT-003:** cumprido. `sim`/`não` são normalizados sem crase e negrito, e com `não` são exigidas a Alternativa só leitura e a Confirmação humana, que também não podem ser `n/a`.
- **AT-004:** cumprido. Os itens são separados por `;`, conferidos por `FORMA_ARGUMENTO`, e `nenhum` é aceito.
- **AT-005:** cumprido. `Usada por` só aceita números de linhas `one-shot` ou `loop`, e a autorreferência é recusada.
- **AT-006:** parcial.
  - Os casos sem linha `ferramenta` em fixture passam, e linha sem bloco ou bloco sem linha é falta.
  - Um DESIGN com seção de prompts sem a coluna `Tipo` ganha uma falta nova (R1).
  - O teste sobre `sdd/features/` só procura mensagens de ferramenta e não compara o exit com o de antes, como a seção Cobertura do Verify Gate promete (R2).
- **AT-007:** cumprido. `tests/test_f23a1_ferramenta.py` cobre as frases do Pattern 4 nas 11 superfícies, com mutante por frase. A linha 12 está em português, conforme a revisão 1.2 do DESIGN.
- **AT-009:** cumprido. A frase aparece 1 vez em `sdd-build/SKILL.md` e está presente no modo web, e "a confirmação é do código, não do prompt" está nos textos, com teste e mutante.
- **AT-008:** não verificável pelo material.
  - Confirmado no diff: o arquivo novo está no `MANIFEST.txt` e as versões foram subidas nos testes.
  - Não verificado: a execução da suíte, o gerador do starter e o teto de 500 linhas. Pelo DESIGN, `sdd-build` estava em 386 linhas e ganhou 6.
- **Decisão 4 (LM-035):** o texto novo das skills do starter não cita `sdd/bin/`, então nenhuma troca era necessária.
- **Limitação:** a atribuição de `n_linhas` em `lint_prompts` fica fora dos hunks e foi inferida pelo nome e pelo uso.

## 3. Achados

**R1.** `sdd/bin/design-lint.py:256`. Severidade MED, confiança PLAUSIBLE.
- **Defeito:** `n_prompt` só é incrementado dentro de `if "Tipo" in cabecalho:`, mas agora é a base da comparação de contagem. Antes, essa comparação usava `n_linhas`.
- **Cenário:** um DESIGN em andamento com o inventário antigo, sem a coluna `Tipo` e com 1 linha e 1 bloco `#### Prompt 1:`. Hoje ele sai 1 só pela coluna que falta. Com o diff, ganha também a falta "são 0 linha(s) no inventário e 1 bloco(s) de contrato", que contradiz a tabela, que tem linhas.
- **Por que importa:** o AT-006 pede o mesmo exit e as mesmas faltas para DESIGN sem linha `ferramenta`, e a doc descreve justamente esse caso ("um DESIGN em andamento com o inventário antigo reprova uma vez").
- **Premissa não verificada:** que `n_linhas` recebe o número de linhas de dados, em código fora do hunk.

**R2.** `tests/test_design_lint.py:497`. Severidade MED, confiança CONFIRMED.
- **Defeito:** `test_designs_de_features_nao_ganham_mensagem_de_ferramenta` só confere a ausência das mensagens que casam com `MENSAGENS_DE_FERRAMENTA`. Ele não compara o exit nem as faltas com as de antes, como a seção Cobertura do Verify Gate promete.
- **Cenário:** um DESIGN de `sdd/features/` que passe a sair 1 por uma falta nova sem o texto "Ferramenta", como a falta de contagem da R1 ou qualquer outra regressão de `lint_prompts`, continua verde no gate.

**R3.** `sdd/bin/design-lint.py:114`. Severidade MED, confiança CONFIRMED.
- **Defeito:** `vazio_ou_molde` usa `CHAVE`, que casa qualquer par de chaves, em vez de `CHAVE_MOLDE`. O DESIGN diz "chaves de molde", e o próprio lint já trata JSON preenchido como valor legítimo nos blocos de prompt.
- **Cenário 1:** `` `filtro`: só aceita `{"status": "aberto"}` `` em Argumentos com efeito externo sai 1 com "Ferramenta 2 (x) sem o campo Argumentos com efeito externo". O campo está preenchido, e a mensagem aponta a falta errada.
- **Cenário 2:** uma validação descrita como regex, como `` `telefone`: casa `^\d{10,11}$` ``, também é recusada como campo ausente.

**R4.** `sdd/bin/design-lint.py:125`. Severidade LOW, confiança CONFIRMED.
- **Defeito:** `blocos.setdefault(...)` e, em `lint_prompts`, `ferramentas.setdefault(numero, nome)` descartam em silêncio um bloco ou uma linha de ferramenta com número repetido.
- **Cenário 1:** duas linhas `ferramenta` com `#` = 2, por exemplo de copiar e colar, e um só bloco `#### Ferramenta 2:`. O lint sai 0, e a segunda ferramenta fica sem contrato.
- **Cenário 2:** dois blocos `#### Ferramenta 2:`. O segundo, que pode estar incompleto, nunca é conferido.
- **Por que importa:** os dois casos contrariam "contar linhas e blocos juntos" do AT-006.

<<<VERDICTS
{"achado":"R1","arquivo":"sdd/bin/design-lint.py","linha":256,"severidade":"MED","confianca":"PLAUSIBLE","resumo":"Contagem de blocos passou a usar n_prompt, que fica 0 sem a coluna Tipo, e DESIGN antigo ganha falta nova e enganosa, contrariando o AT-006"}
{"achado":"R2","arquivo":"tests/test_design_lint.py","linha":497,"severidade":"MED","confianca":"CONFIRMED","resumo":"Teste do AT-006 sobre sdd/features só procura mensagem de ferramenta e não compara exit nem faltas com o de antes, como o Verify Gate promete"}
{"achado":"R3","arquivo":"sdd/bin/design-lint.py","linha":114,"severidade":"MED","confianca":"CONFIRMED","resumo":"vazio_ou_molde usa CHAVE em vez de CHAVE_MOLDE e recusa como campo ausente valor preenchido com JSON ou regex entre chaves"}
{"achado":"R4","arquivo":"sdd/bin/design-lint.py","linha":125,"severidade":"LOW","confianca":"CONFIRMED","resumo":"setdefault descarta em silêncio linha ou bloco de ferramenta com número repetido, deixando contrato sem conferência"}
VERDICTS>>>