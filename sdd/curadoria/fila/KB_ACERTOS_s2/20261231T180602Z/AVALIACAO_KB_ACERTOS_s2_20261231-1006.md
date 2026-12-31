<<<AVALIACAO
VEREDITO: PASS
FEATURE: KB_ACERTOS_s2 · ciclo 4 · código avaliado: c5e9bf04afa887ce81c89be4a26240b1c863e86a

Escopo julgado: AT-006, AT-007 e a parte do AT-010 que o validador pode quebrar. O PASS vale só para isso.

CONTAMINAÇÃO: nenhuma. Não abri BUILD_REPORT, DRIVE_REPORT, sdd/reviews/ nem os logs AVAL*/AVALIADOR*. Vi só os nomes desses arquivos (listagem da pasta e `git show --stat`), os títulos dos commits e o que o DEFINE e o arquivo de testes dizem dos ciclos anteriores.

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-006 | Cada forma da lista de aceite que avisa (`AVISA`, `Avaliador1` a `3`), numa ficha real pela linha de comando, com e sem `--strict` | 1 `WARN`, saída 0, número não repetido | 74 formas, 148 execuções, 0 divergências | PASS |
| AT-006 | Mesma ficha assinada, com e sem o CPF | A única mudança na saída é a linha do aviso, com o nome da ficha | 1 linha a mais, 0 a menos; saída 0 nos dois modos | PASS |
| AT-006 | 34 formas minhas (CPF/MF, tabela, negrito, cidade com SC ou MS, "CPF núm.", dois CPFs), 5 em campos da ficha e 2 em CRLF | Avisa, sem reprovar | 41 de 41 | PASS |
| AT-006 | Os dois textos da skill (leitura de `como-falar.md` e `normativo.md`, mais o teste `at006_os_dois_textos…`) | Dizem o que fazer com o aviso | Tirar antes do commit; "processo nº" antes, se for processo; não repetir o número; o aviso pode falhar | PASS |
| AT-007 | Cada forma da lista de aceite que cala, incluídas as abreviaturas novas ("nºs", "n.ºs", "No.", "núm.", "nros."), pela linha de comando, com e sem `--strict` | Nenhum aviso, saída 0 | 224 formas, 448 execuções, 0 divergências | PASS |
| AT-007 | 42 formas minhas nas situações da tabela do item 5 (verificador inválido, iguais de 0 a 9, número maior, código, endereço, processo e ato), 3 em campos da ficha e 2 em CRLF | Nenhum aviso | 47 de 47 | PASS |
| AT-006 e AT-007 | 3.000 CPFs sorteados, função direta: pessoa, "processo núm." e verificador trocado | Avisa, cala, cala | 0 erros | PASS |
| AT-010 (parte) | CPF, CNPJ e CNPJ alfanumérico com pontuação, em 6 contextos (2 modos) e no campo `ato` | Reprova sem repetir o número | 39 de 39 com saída 2 | PASS |
| AT-010 (parte) | As 12 bases de `sdd/kb/`, validador atual contra o da tag v2.78.0, com e sem `--strict` | Saída idêntica | 24 de 24 iguais (código e texto), nenhum aviso de CPF | PASS |
| AT-010 (resto: pastas sem mudança) | — | — | — | NÃO JULGADO neste ciclo |
| AT-001 a AT-005, AT-008, AT-009 | — | — | — | NÃO JULGADOS neste ciclo |

**Módulos permitidos:** `test_f107_kb_s2` 39 OK e `test_sdd_kb_normativo` 112 OK, em Python 3.15.0 e 3.9.6. O primeiro inclui testes de ATs fora do escopo; passaram, mas não os avaliei. Não rodei a suíte inteira nem o Verify Gate completo.

**Sabotagens, num clone temporário:** 8 de 8 fizeram os testes reprovar. O validador do commit anterior também reprova, em `test_a1_numero_abreviado`: os testes novos detectam o defeito que este commit conserta.

ACHADOS: nenhum que contrarie o contrato no escopo deste ciclo.

OBSERVAÇÕES (não pesam no veredito)

O1. **Formas de processo ou ato fora da lista que ainda avisam.** É o limite declarado no item 5; todas saem com código 0. `<cpf>` é um número de 11 dígitos com verificador válido, montado na hora:
   - `processo nºs. <cpf>` (com ponto depois de "nºs"; sem o ponto, cala)
   - `processo numero <cpf>` e `processo numeros <cpf>` (sem acento)
   - `processo número único <cpf>`
   - `procs. <cpf>`, `ROT <cpf>`, `AIRR nº <cpf>`
   - `processos <cpf>; <cpf2>` (o segundo, depois do ponto e vírgula)
   - `processo nº <cpf> (relator Fulano), <cpf2>`
   - `ação rescisória <cpf>` (o exemplo do próprio DEFINE; com "nº", cala)
   - "acórdão" com acento em caractere separado (Unicode NFD)

O2. **CPF de pessoa que passa calado na mesma oração de um processo.** Também está no limite declarado: `recurso do contribuinte nº <cpf>`, `processo de João nº <cpf>`, `processo da parte autora nº <cpf>, <cpf2>`. Em `CPF do autor do processo <cpf>` a palavra "CPF" aparece antes, mas não "logo antes", como pede a tabela do item 5. A frase do limite fala em "sem a palavra 'CPF' antes", um pouco menos precisa que a tabela.
   Reprodução de O1 e O2, na raiz do projeto, trocando o texto entre aspas (1 = avisa, 0 = cala):
   `python3 -B -c "import sys; sys.path[:0]=['tests','.agents/skills/sdd-kb/scripts']; import test_f107_kb_s2 as t, validate_kb as k; print(k.cpf_sem_pontuacao(f'processo nºs. {t.V}'))"`

O3. **Outra mensagem do validador, que não é o aviso, pode repetir o número.** Com `vincula: <cpf>` na ficha, sai `FAIL: … vincula '<cpf>' — use one of administracao, julgadores, partes` (saída 2). O contrato só proíbe a repetição no aviso, e essa mensagem já existia na v2.78.0. Fica como possível melhoria futura.

EVIDÊNCIAS
Gravei só estes 5 arquivos no projeto. Troquei números e caminhos por marcadores; a busca por 11 dígitos seguidos, CPF com pontuação e caminho da máquina não achou nada. Os scripts das sondas ficaram fora do projeto, numa pasta temporária.
- sdd/reports/evidence/KB_ACERTOS_s2/AVAL4-AT-006-007-lista.log
- sdd/reports/evidence/KB_ACERTOS_s2/AVAL4-AT-006-007-formas-proprias.log
- sdd/reports/evidence/KB_ACERTOS_s2/AVAL4-AT-010.log
- sdd/reports/evidence/KB_ACERTOS_s2/AVAL4-sabotagens.log
- sdd/reports/evidence/KB_ACERTOS_s2/AVAL4-modulos.log
>>>
