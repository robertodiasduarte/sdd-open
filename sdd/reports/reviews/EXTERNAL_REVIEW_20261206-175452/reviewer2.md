# Revisão: F23A1 Contrato de ferramenta

## 1. Veredito geral

**APROVADO COM RESSALVAS**

O diff entrega o que o DEFINE e o DESIGN prometem:
- **Lint:** o `design-lint.py` ganha o contrato de ferramenta, com as mensagens exatas do Pattern 3, as duas condições sabotáveis escritas uma vez só e o pareamento separado entre `#### Prompt` (por posição) e `#### Ferramenta` (pelo número).
- **Texto:** as 12 superfícies trazem as frases canônicas do Pattern 4.
- **Versões:** as versões sobem junto com os dois `web/MODO_WEB.md`.
- **Testes:** a classe `Ferramentas` cobre AT-001 a AT-006.

Não encontrei defeito de correção no lint. As ressalvas são de prova e de texto:
- A comparação de não-regressão do AT-006 com os DESIGNs de `sdd/features/` é pulada dentro do Verify Gate.
- Um teste de outra frente passou a ser pulado no mesmo ambiente.
- Dois textos ensinam o contrário da regra que o próprio diff introduz.

## 2. Conformidade com o DEFINE e o DESIGN

- **AT-001:** cumprido. A linha `ferramenta` sai da contagem de blocos de prompt e não precisa dos campos de prompt (`test_contrato_completo_passa_sem_os_campos_de_prompt`, `test_linha_ferramenta_conta_fora_do_numero_de_blocos_de_prompt`).
- **AT-002:** cumprido. Os quatro campos são testados nos casos ausente, vazio, traço, negrito e molde, e a mensagem nomeia a ferramenta e o campo.
- **AT-003:** cumprido. `Reversível?` inválido gera falta, e com `não` a falta de alternativa ou de confirmação também (incluindo `n/a`). O trecho `if reversivel == "não":` aparece uma vez só.
- **AT-004:** cumprido. `FORMA_ARGUMENTO` é idêntica ao Pattern 3, os itens são separados por `;` e `nenhum` é aceito. O trecho `if not FORMA_ARGUMENTO.match(item):` aparece uma vez só.
- **AT-005:** cumprido. A referência tem de ser um número de linha `one-shot` ou `loop`, e a mensagem cita o número.
- **AT-006:** cumprido no código. Não há mudança de caminho sem linha `ferramenta`, e a linha sem bloco é falta. **A prova contra os DESIGNs de `sdd/features/` não roda no Verify Gate (R1).**
- **AT-007:** cumprido. `test_f23a1_ferramenta.py` confere as frases das 11 entradas da tabela do Pattern 4, cada uma com mutante.
- **AT-009:** cumprido. A frase aparece exatamente uma vez em `sdd-build/SKILL.md` e também no gate web. A regra "a confirmação é do código" está presente e tem mutante.
- **AT-008:** o `MANIFEST.txt` traz o teste novo e as versões dos `MODO_WEB.md` sobem. O diff não mostra troca em `scripts/starter/trocas/`, e nenhum texto novo em skill do starter cita `sdd/bin/`, então não parece necessária. Não pude verificar o resultado do gerador nem a contagem de linhas das skills.
- **Exemplos ilustrativos (Success Criteria):** presentes e marcados nas duas línguas. Há uma incoerência com a regra do molde (R3).
- **Modo web (Decision 4):** o Type `tool` e o contrato resumido entraram. Uma linha do checklist ficou desatualizada (R4).

## 3. Achados

**R1** — `tests/test_design_lint.py:535` — **MED** — **CONFIRMED**
- **Defeito:** a comparação de não-regressão do AT-006 só roda com `.git` e com o commit `e33e5a0` alcançável. No Verify Gate ela vira `skipTest`, e o gate fica verde sem provar o AT-006.
- **Cenário:** o Verify Gate extrai `git archive HEAD` num diretório temporário, sem `.git`, e o próprio comentário do teste diz que `sdd/features` não vem no pacote. O teste chega ao `skipTest` e nenhum DESIGN de `sdd/features/` é comparado com o lint de antes.
- **Agravantes:**
  - O mesmo vale para um checkout raso no CI ou para um histórico reescrito que perca o `e33e5a0`.
  - Uma regressão de exit ou de mensagem nesses DESIGNs passaria pelo gate.
- **Contraste:** o Success Criterion pede "os DESIGNs de `sdd/features/` com seção de prompts continuam com o mesmo exit".

**R2** — `tests/test_f41_s3_custo_no_quadro.py:204` — **LOW** — **CONFIRMED**
- **Defeito:** o `skipTest` sem `.git` foi posto no início de `test_at017_nao_ignorado`. Isso pula também as asserções que só leem `.gitattributes` e não precisam do repositório.
- **Cenário:** no Verify Gate, que roda sem `.git`, a conferência do `.gitattributes` desse AT-017 de outra frente deixa de rodar em silêncio.
- **Escopo:** a mudança está fora do File Manifest da fatia.

**R3** — `docs/llm-in-code.md:52` — **LOW** — **CONFIRMED**
- **Defeito:** o exemplo ilustrativo contradiz a regra do molde que ele ilustra.
- **O que diz o molde:** o fragmento manda deixar `n/a` nas colunas só de prompt de uma linha `ferramenta`, e `Refator de?` está entre elas.
- **O que faz o exemplo:** a linha `close_month` usa `novo` em `Refator de?`. O mesmo acontece em `docs/pt-BR/llm-in-code.md:51` e na fixture `LINHA_FERRAMENTA`.
- **Cenário:** o aluno copia o exemplo e preenche `Refator de?` na linha da ferramenta contra a regra escrita. O lint não acusa, então a divergência entre as duas fontes de instrução persiste.

**R4** — `.agents/skills/sdd-design/web/MODO_WEB.md:280` — **LOW** — **CONFIRMED**
- **Defeito:** logo abaixo da linha nova sobre `tool`, o checklist do modo web continua mandando "classificar cada item como `one-shot` ou `loop`", sem `tool`.
- **Cenário:** um agente no modo web segue o checklist passo a passo e classifica a ferramenta como `one-shot`. Isso contradiz `references/llm-prompts.md`, que já lista `loop`/`one-shot`/`tool`.
- **Efeito:** no starter não há lint para pegar o erro.

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":535,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação de não-regressão do AT-006 com sdd/features vira skipTest sem .git, então o Verify Gate (git archive) nunca a executa."}
{"achado":"R2","arquivo":"tests/test_f41_s3_custo_no_quadro.py","linha":204,"severidade":"LOW","confianca":"CONFIRMED","resumo":"O skip sem .git no início do teste AT-017 também pula as asserções do .gitattributes, que não precisam do repositório."}
{"achado":"R3","arquivo":"docs/llm-in-code.md","linha":52,"severidade":"LOW","confianca":"CONFIRMED","resumo":"O exemplo ilustrativo preenche Refator de? com novo na linha ferramenta, contra a regra do molde que manda n/a nas colunas só de prompt."}
{"achado":"R4","arquivo":".agents/skills/sdd-design/web/MODO_WEB.md","linha":280,"severidade":"LOW","confianca":"CONFIRMED","resumo":"O checklist web ainda manda classificar cada item como one-shot ou loop, sem tool, contradizendo a linha acima e a referência."}
VERDICTS>>>