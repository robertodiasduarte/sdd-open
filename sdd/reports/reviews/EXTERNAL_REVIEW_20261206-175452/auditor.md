## Auditoria por achado

### R1@codex — AGREE
A regex `FORMA_ARGUMENTO = r"^`[^`]+`\s*:\s*\S"` em `sdd/bin/design-lint.py:~63` aceita o caractere `—` (traço) como `\S`, portanto um item como `` `telefone`: — `` passa como validação preenchida. O campo não é considerado vazio e o item não é detectado como sem validação, contrariando AT-004.

### R2@codex — AGREE
Em `sdd/bin/design-lint.py:~241`, o nome da ferramenta é extraído com `nome = cels[c_nome].strip("`*")` sem verificar se ficou vazio. Uma linha `ferramenta` com a célula `Nome` em branco é aceita e nenhuma falta é emitida, embora o DESIGN (Decisão 3) afirme que o lint confere a existência do nome.

### R3@codex — DISAGREE_CONCERN
O fragmento (`sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:~26`) pergunta "a ação muda algo?" como critério de inclusão, o que excluiria ferramentas só de leitura. O DESIGN não define explicitamente que ferramentas apenas de leitura devem ser inventariadas como linha própria (o exemplo `view_balance` aparece como alternativa, não como linha). O modo web inclui leitura, criando dúvida razoável, mas não há evidência de que o DEFINE ou o DESIGN exijam a inclusão de ferramentas somente de leitura no inventário.

### R1@claude — AGREE
`tests/test_design_lint.py:535` contém `skipTest("sem o git da frente")` quando `.git` não existe. No Verify Gate (`git archive HEAD`) o diretório não tem `.git`, portanto a comparação de não-regressão com os DESIGNs de `sdd/features/` nunca é executada, deixando AT-006 sem prova nesse ambiente.

### R2@claude — AGREE
O `skipTest` sem `.git` em `tests/test_f41_s3_custo_no_quadro.py:204` também impede asserções sobre `.gitattributes` que independem da existência do repositório, conforme descrito.

### R3@claude — AGREE
O exemplo ilustrativo em `docs/llm-in-code.md:52` e `docs/pt-BR/llm-in-code.md:51` preenche `Refator de?` com `novo` na linha da ferramenta, contradizendo a regra do molde que manda `n/a` nas colunas de prompt para linhas `ferramenta`.

### R4@claude — AGREE
O checklist em `.agents/skills/sdd-design/web/MODO_WEB.md:280` ainda orienta "classificar cada item como `one-shot` ou `loop`", sem incluir `tool`, contradizendo a linha adicionada logo acima e a referência `llm-prompts.md`.

## Achados novos

Não há defeitos de severidade HIGH ou MED que as revisões não tenham citado.

## Bloco de vereditos

<<<VERDICTS
{"achado":"R1@codex","veredito":"AGREE","justificativa":"regex FORMA_ARGUMENTO aceita traco como validacao preenchida"}
{"achado":"R2@codex","veredito":"AGREE","justificativa":"nome vazio na linha ferramenta nao gera falta"}
{"achado":"R3@codex","veredito":"DISAGREE_CONCERN","justificativa":"criterio de inclusao de ferramenta so leitura e duvidoso nao ha evidencia clara de defeito"}
{"achado":"R1@claude","veredito":"AGREE","justificativa":"skipTest sem git impede prova de AT-006 no Verify Gate"}
{"achado":"R2@claude","veredito":"AGREE","justificativa":"skip sem git tambem pula assercoes independentes de git"}
{"achado":"R3@claude","veredito":"AGREE","justificativa":"exemplo ilustrativo usa novo em Refator de? contra regra do molde"}
{"achado":"R4@claude","veredito":"AGREE","justificativa":"checklist web omite tool na classificacao"}
VERDICTS>>>