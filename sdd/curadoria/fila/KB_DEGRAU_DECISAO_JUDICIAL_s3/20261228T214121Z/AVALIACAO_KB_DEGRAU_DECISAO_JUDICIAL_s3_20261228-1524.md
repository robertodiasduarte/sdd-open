<<<AVALIACAO
FEATURE: KB_DEGRAU_DECISAO_JUDICIAL_s3 · modo: veredito · ciclo: 3 · commit avaliado: f63468de
VEREDITO: **NEEDS_WORK**. 12 ATs passam e 2 falham em casos de canto: AT-007 e AT-012. O Verify Gate está verde.

**Por que não é PASS.** Três sondas quebram o texto literal do AT-007 e uma quebra o do AT-012. As quatro usam uma base que o `validate_kb.py` aprova e se repetem nos 2 revisores. Todas são de uso raro: nenhuma regra publicada hoje cai nelas, porque há 0 atos nas sementes publicadas e 0 `conflito_com: null` em `sdd/kb/`. Se o Roberto aceitar algum caso como limite conhecido, o DEFINE precisa dizer isso, porque o texto atual não abre a exceção.

**Verify Gate:** rodei o comando do DEFINE uma vez, sob `caffeinate -i`. Saiu com exit 0: 121 unidades, 539 testes, 0 falhas, 0 pulados. Log: `AVAL3-gate.log`.

**Contaminação:** não abri BUILD_REPORT, DRIVE_REPORT, PROGRESS, ledger, pareceres nem os logs AVAL e AVAL2.
- O histórico de versões do DEFINE e do DESIGN e os títulos dos commits citam os ciclos anteriores, então eu sabia que houve avaliação e que a "proteção geral" nasceu dela.
- Li o motor e `tests/test_f93_trazer_ficha.py` para achar casos de canto e reaproveitei só os moldes de base fictícia dos testes. As afirmações das sondas são minhas, e o juiz é o `validate_kb.py`.

## Tabela por AT
Tudo rodou nos 2 revisores (NBC e RTC).

| AT | Sonda | Esperado | Observado | Resultado |
|---|---|---|---|---|
| AT-001 | regra com 3 apoios (ids entre aspas), vinculada em cadeia de 2, conflito com ato e com regra; catálogo em CRLF; semente com um ato não citado | entram só as citadas, 1 vez; o resto byte a byte igual | entraram 6 ids, sem o não citado; as outras linhas iguais | PASS |
| AT-002 | mesma regra; recusar e adiar; regra que substitui outra | fichas iguais às da semente, citadas no log e no índice; recusar e adiar gravam 0 | 5 fichas iguais e citadas; 0 arquivos na base ao recusar e adiar | PASS |
| AT-003 | os 4 cenários, mais a regra que substitui outra | validador exit 0 | exit 0 em todos, sem aviso | PASS |
| AT-004 | índice em CRLF com nota do aluno | 1 linha com regra, ids e onde ler; as antigas iguais | 1 linha certa; as antigas iguais. Canto do `---`: achado A6 | PASS |
| AT-005 | aluno na v1, semente na v3 | ficha e linha da v3 | as duas da v3, sem dizer "você mudou" | PASS |
| AT-006 | aluno editou a ficha, a linha ou as duas | fica como está; o resto vem; diz qual ato | assim nos 3 casos; o ato aparece depois como item | PASS |
| AT-007 | item próprio e as 3 decisões; ato sem ficha; só a linha; 3 travas; 3 cantos | mostrar, decidir, e recusar com 0 arquivos o que reprovaria | o caminho comum e as 3 travas passam. **Os 3 cantos falham:** a base sai reprovada com "TRAZIDA" (A2, A3) e o ato diferente não aparece (A4) | **FAIL** |
| AT-008 | regra com 3 atos (novo, atualizado, editado); decidir o ato com a regra adiada | listar situação, vínculo e estado; recusar e dizer a regra | os 3 atos certos; trazer, recusar e adiar o ato são recusados citando R-1, 0 arquivos | PASS |
| AT-009 | falhei cada uma das gravações (5 a 8 pontos por caso, 3 casos), com uma 2ª queda em seguida | o mesmo comando completa; 1 entrada no log, 1 linha no registro | estado final igual ao sem queda; só a ordem das linhas "Alterado" do índice pode mudar | PASS |
| AT-010 | fonte ausente, 3 nomes ruins, link em 4 lugares, ficha em cp1252, sem leitura ou pasta; texto com controle, injeção e linha que imita decisão | dizer, sem erro do Python, 0 fora da base; texto é dado | tudo assim; `../` recusa a semente inteira (exit 64) | PASS |
| AT-011 | 3 versões publicadas; gerar 2 vezes | sha de cada versão; arquivo igual | 3 e 3 shas; linha de lei fora; 2ª geração igual | PASS |
| AT-012 | gate, mais 120 regras reais sem conflito e as 39 com conflito, v2.74.0 × agora; base fictícia com `conflito_com` `[]`, `null` e `~` | byte a byte igual | 120 de 120 iguais, e `[]` igual. **`null` e `~` gravam uma linha falsa no índice** (A1) | **FAIL** |
| AT-013 | textos das 2 skills, versões, `--conferir` no gate | os 3 avisos, 1.3.0, cópias iguais | tudo presente; cópias iguais | PASS |
| AT-014 | troca com e sem edição; quedas; log ou registro sem permissão ou no lugar de uma pasta; pasta `sdd` travada | id, antes, depois, quem, quando e texto guardado; sem registro, 0 arquivos | assim em todos; o "antes" é o da base original | PASS |

Não há superfície visual. NAO_VERIFICADO: Windows de verdade e Python 3.9 (não instalado aqui; rodei em 3.15).

## ACHADOS
**Reprodução de A1 a A5 nos 2 revisores:** o programa inteiro está no fim de `AVAL3-achados.log`; rode com `python3 -`, da raiz. Os trechos abaixo usam os moldes de `tests/test_f93_trazer_ficha.py`.

**A1 · média · BLOQUEIA AT-012 · base aprovada: sim**
- **O que acontece:** regra sem conflito escrita `conflito_com: null` (ou `~`) é tratada como regra com conflito. O índice do aluno ganha "**R-1** — em conflito com null…", o que é falso e não existia na v2.74.0. Vazio e `[]` estão certos.
- **Reproduzir:** `instala()`; `regras["R-1"] = regra("R-1", conflito="null", corpo="Novo.")`; `publica()`; `traz("R-1")`; olhar o `index.md`.
- **Causa provável:** em `ler_regra`, `conflito_com` não passa por `nulo()`, como `apoio` passa; `anotar_conflitos` recebe `["null"]`.

**A2 · média · BLOQUEIA AT-007 · base aprovada: sim**
- **O que acontece:** se a última entrada do `log.md` é de data posterior ao `--quando`, trazer só o ato grava, diz "FICHA DO ATO TRAZIDA" sem aviso, e o validador passa a reprovar ("date … goes back"). O AT manda recusar com 0 arquivos. Ao trazer uma regra com ato, o mesmo caso é avisado.
- **Quando ocorre:** pede hora local passada como UTC ou entrada do log com data adiantada.
- **Reproduzir:** `com_ato_instalado()`; `ato_muda()`; `publica()`; acrescentar `## [2027-02-04] ingerir | Nota` ao log; `decidir(iid("DEC-1"), "trazer")` com `--quando 2027-02-03T14:05Z` sai 0; `validate_kb.py` sai 2.
- **Causa provável:** `travas_do_ato` confere a cópia sem o `log.md` e o `index.md` que serão gravados.

**A3 · média · BLOQUEIA AT-007 · base aprovada: sim, mas raro**
- **O que acontece:** um link simbólico quebrado na base (ex.: `fontes/original.pdf` apontando para arquivo que sumiu) desliga a conferência em silêncio. O ato que seria recusado entra, e a base reprova.
- **Reproduzir:** SC-2 vinculada a SC-9; na versão nova, SC-9 vira `decisao-administrativa` e SC-2 perde o vínculo. `decidir` SC-9 sai 1 sem o link; com o link sai 0, e o validador sai 2.
- **Causa provável:** o `copytree` de `recusas_novas` dá erro e o `except` devolve `[]`. O DESIGN prevê "se a cópia falha, a decisão segue", mas o AT-007 não abre essa exceção.
- **Correção sugerida:** copiar os links como links (`symlinks=True`) ou, se a conferência falhar, dizer que ela não rodou.

**A4 · média-baixa · BLOQUEIA AT-007 · base aprovada: sim**
- **O que acontece:** ato trazido na v2 e na v3; a base mãe volta ao texto exato da v2. As novidades dizem "SEM NOVIDADES" e o `decidir` diz "JÁ DECIDIDA", mas o aluno está com a v3.
- **Reproduzir:** função `a4` do log.
- **Causa provável:** `ultima_decisao` acha a decisão antiga pelo sha, sem ver que houve outra depois. Pela leitura do código, as regras usam a mesma busca; não testei esse caso com regra.

**A5 · média-baixa · não bloqueia AT · base aprovada: sim, e ocorre com a semente publicada**
- **O que acontece:** aviso falso. Regra com ato, apoio ou conflito e link para outra base recebe "a sdd-kb recusaria a base … broken link", mas o validador aprova a base do aluno.
- **Reproduzir com dado real:** instalar a semente NBC publicada, apagar `nbc-entidades-sem-fins-lucrativos/rules/ITG2002-9-SUBVENCAO.md` da base do aluno e trazer `ITG2002-9-SUBVENCAO`. Foi a única das 39 regras com conflito.
- **Efeito:** manda o aluno consertar o que não está quebrado; e a saída muda além das exceções que o AT-012 prevê para regra com conflito.
- **Causa provável:** a cópia temporária leva só a base do item, sem as vizinhas de `sdd/kb/`.

**A6 · baixa · não bloqueia · base aprovada: sim**
- **O que acontece:** se a seção "Conflitos entre fontes" tem um separador `---` e a regra já é citada depois dele, o motor acrescenta outra linha. O validador considera a seção até o próximo `##`. Nada se perde.
- **Reproduzir:** Canto 8 de `AVAL3-cantos.log`.

**A7 · baixa · não bloqueia · base aprovada: sim**
- **O que acontece:** se o trazer do ato cai, a skill é atualizada com outra versão do ato e o comando é refeito, a base fica com a v3, mas a linha `atos trocados` do log guarda o "depois" da v2. O registro fica com o sha da v3.
- **Reproduzir:** Canto 9 de `AVAL3-AT-010e011.log`.

**Observações, sem pedir ação**
- Retomar uma queda com outro `--quando` pode guardar 2 vezes o texto que saiu; nada se perde.
- Ato que perde a ficha e muda de tipo não é trocado, mesmo sem edição do aluno. Está no DESIGN; se a regra nova for `confirmado`, a base reprova, com aviso claro.

## Evidências
Pasta: sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/
- `AVAL3-gate.log`
- `AVAL3-AT-001a004.log`
- `AVAL3-AT-005a008.log`
- `AVAL3-AT-009e014.log`
- `AVAL3-AT-010e011.log`
- `AVAL3-AT-012-todas-as-regras.log`
- `AVAL3-AT-012e013.log`
- `AVAL3-cantos.log`: as linhas FALHA são os achados
- `AVAL3-achados.log`: reprodução de A1 a A5, com o programa

Os caminhos da máquina foram trocados, e não há número de 11 dígitos nos logs. Não editei código nem documento, não usei git de escrita nem rede, e não encerrei processo algum.
AVALIACAO>>>
