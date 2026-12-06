## Veredito geral

**APROVADO COM RESSALVAS.** O diff entrega o contrato de ferramenta como o DEFINE e o DESIGN descrevem: Tipo `ferramenta`, bloco `#### Ferramenta N:` com seis campos, a conferência no `design-lint.py`, a G17 (Confirmação humana) e o roteamento nas skills e no modo web. As mensagens do lint seguem o Pattern 3 do DESIGN, e as frases canônicas do Pattern 4 estão nos arquivos. Os defeitos que achei não quebram o lint: um enfraquece a prova do AT-006 no Verify Gate, outro suja o repositório com artefatos binários, e dois são de baixo impacto.

## Conformidade com o DEFINE e o DESIGN

- **AT-001 a AT-005:** cumpridos pela leitura do código e pela classe `Ferramentas`. Há casos verde e vermelho para cada campo, para Reversível? inválido, para irreversível sem alternativa ou sem confirmação, para argumento sem forma `` `arg`: validação `` e para Usada por inexistente. Não rodei a suíte.
- **AT-006:** o código cumpre. A linha de ferramenta sai da contagem de blocos `#### Prompt`, e a ferramenta sem bloco é falta. A parte "mesmo exit dos DESIGNs de `sdd/features/`" **não é provada no Verify Gate** (ver R1).
- **AT-007 e AT-009:** `tests/test_f23a1_ferramenta.py` confere as frases por arquivo, com mutante. A frase de AT-009 aparece uma vez no `sdd-build/SKILL.md`, e os dois modos exigem o teste "a chamada da IA sem a confirmação humana não executa". O contrato diz que a confirmação é do código.
- **AT-008:** parcialmente comprometido por dois `.pyc` commitados fora do `MANIFEST.txt` (R2). O arquivo de teste novo está no MANIFEST e as skills ficam abaixo de 500 linhas.
- **Divergências com o DESIGN:**
  - Há testes alterados fora do File Manifest: `test_f41_s3`, para o caso sem `.git`, e os testes de versão. São consequência da mudança e benignos.
  - O texto sobre onde mora a descrição da ferramenta é inconsistente (R3).
  - O docstring do teste novo diz "12 superfícies" e a tabela tem 11, o que é cosmético.
- **Limitações do material:**
  - Não vi `celulas()`, `preenchido()`, `apoio.py` nem o início do `design-lint.py`.
  - Não vi se testes de outras skills afirmam as versões antigas de `sdd-prompt-builder` (2.2.2) e `sdd-loop-builder` (1.0.2), que subiram sem ajuste de teste no diff.
  - O conteúdo dos `.pyc` não é revisável.

## Achados

**R1 — `tests/test_design_lint.py:584` — MED — CONFIRMED**
- **Defeito:** o teste que compara o lint novo com o de antes sobre os DESIGNs de `sdd/features/` dá `skipTest` quando não há `.git`, e depende do hash fixo `e33e5a0`.
- **Cenário:** o Verify Gate roda de `git archive HEAD`, sem `.git`, então a comparação do AT-006 é sempre pulada e a suíte sai verde sem provar a não-regressão. O mesmo acontece em clone raso ou depois de squash que perca o commit. O DEFINE promete que o AT-006 compara com o exit de antes dentro do gate. O `test_fixture_de_design_sai_como_antes_da_frente` cobre só a fixture.

**R2 — `sdd/bin/__pycache__/skill-lint.cpython-315.pyc:1` — MED — CONFIRMED**
- **Defeito:** o diff adiciona dois bytecodes compilados, `sdd/bin/__pycache__/skill-lint.cpython-315.pyc` e `tests/__pycache__/apoio.cpython-315.pyc`. Eles não estão no File Manifest nem no `MANIFEST.txt`, que só ganhou a linha do teste novo.
- **Cenário:** o repositório é público e o AT-008 exige que todo arquivo novo esteja no MANIFEST, então o `publish-gate.sh` pode recusar o pacote. Se não recusar, o artefato de uma máquina local (Python 3.15) é publicado. Se o gate recusa ou aceita esses arquivos, o material não permite afirmar.

**R3 — `sdd/templates/fragments/LLM_PROMPTS_DESIGN.md:37` — LOW — CONFIRMED**
- **Defeito:** o molde se contradiz sobre onde fica a descrição da ferramenta. O trecho do arquivo de destino diz que o código da ferramenta guarda "a descrição que o modelo lê". O roteador do mesmo fragmento, o `sdd-build/SKILL.md` e o `sdd-integration.md` dizem que a descrição vai no prompt de `Usada por`, e que a linha não grava prompt.
- **Cenário:** a Build segue uma das duas instruções. Pode gravar a descrição no arquivo de código ou no prompt, ou nos dois, e as cópias divergem com o tempo.

**R4 — `sdd/bin/design-lint.py:184` — LOW — CONFIRMED**
- **Defeito:** o último laço, que acusa chaves de molde em linhas extras do bloco, usa `CHAVE_MOLDE`. Os campos do contrato usam `CHAVE_MOLDE_FERRAMENTA`, que isenta quantificadores como `{10,11}`.
- **Cenário:** uma linha extra do bloco, por exemplo `| **Observação** | casa `[0-9]{10,11}` |`, é acusada como "sem preencher". O exit sai 1 por falso positivo, inconsistente com o tratamento dos campos obrigatórios.

<<<VERDICTS
{"achado":"R1","arquivo":"tests/test_design_lint.py","linha":584,"severidade":"MED","confianca":"CONFIRMED","resumo":"A comparação do AT-006 com o lint anterior é pulada sem .git (Verify Gate via git archive) e depende de hash fixo, então a não-regressão não é provada no gate."}
{"achado":"R2","arquivo":"sdd/bin/__pycache__/skill-lint.cpython-315.pyc","linha":1,"severidade":"MED","confianca":"CONFIRMED","resumo":"Dois .pyc compilados (cpython-315) entram no diff fora do File Manifest e do MANIFEST.txt, contra o AT-008 e em repositório público."}
{"achado":"R3","arquivo":"sdd/templates/fragments/LLM_PROMPTS_DESIGN.md","linha":37,"severidade":"LOW","confianca":"CONFIRMED","resumo":"O molde diz que a descrição da ferramenta fica no código de destino, mas o roteador e a Build dizem que ela vai no prompt de Usada por."}
{"achado":"R4","arquivo":"sdd/bin/design-lint.py","linha":184,"severidade":"LOW","confianca":"CONFIRMED","resumo":"A checagem de chaves de molde em linhas extras do bloco usa CHAVE_MOLDE e acusa quantificadores de regex como {10,11}, ao contrário dos campos do contrato."}
VERDICTS>>>