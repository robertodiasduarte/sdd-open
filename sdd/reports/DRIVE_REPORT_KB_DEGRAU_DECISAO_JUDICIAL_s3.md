# DRIVE_REPORT: KB_DEGRAU_DECISAO_JUDICIAL_s3

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md` |
| Commit inicial | `e53cd7fe6398` |
| Teste final | `for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do grep -qE 'def test_f93s3_at0'$n'_' tests/test_f93_trazer_ficha.py \|\| { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb .agents/skills/sdd-kb .agents/skills/sdd-nbc-review/semente .agents/skills/sdd-rtc-review/semente && python3 scripts/gerar-motor-revisao.py --conferir && python3 -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py semente . --conferir && python3 -B .agents/skills/sdd-rtc-review/scripts/rtc_review.py semente . --conferir && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/comparar-motor.py v2.74.0 && python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_f93_trazer_ficha,test_f79_nbc_review,test_f79_nbc_s2,test_f87_rtc_review,test_f87_rtc_s4,test_f87_rtc_bases,test_f87_motor_comum,test_f87_revisoes_automaticas,test_check_versions` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `1eeb28c35603` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r1.log` |
| 2 | 1 | `9ba93bf720e4` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r2.log` |
| 3 | 1 | `22b15fd66576` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r3.log` |
| 4 | 1 | `fa2af4e0baac` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r4.log` |
| 5 | 1 | `cd1208f1b5dc` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r5.log` |
| 6 | 1 | `83fc9e7aa5d3` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r6.log` |
| 7 | 1 | `cdc21e8d7c34` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r7.log` |
| 8 | 1 | `536b4e4f0afa` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r8.log` |
| 9 | 1 | `eadcb3b34e78` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s3/DRIVE-gate-r9.log` |

## Commits desde o início

- 81933031 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): teste final sobre o código já com a main
- eadcb3b3 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): registro da release v2.75.0
- 9bf67c3b docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): relatório da construção, suíte inteira e teste da limpeza
- f152bf74 Merge remote-tracking branch 'origin/main' into kb-atos-interpretativos
- 8883ab3a docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): varreduras de segurança e de desempenho da publicação
- 290a393d docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): parecer do quarto ciclo da avaliação e os limites conhecidos na spec
- 7d9b87d6 roadmap: editar F104
- 24cc787f roadmap: encerrar F104
- 1409e978 docs(CI_PAPEL_SEM_BATERIA): ficha, custo e colheita
- 02044995 test(KB_DEGRAU_DECISAO_JUDICIAL_s3): evidência refeita dos 14 critérios sobre o conserto do 3º ciclo, e revisão externa concluída na rodada 8
- 536b4e4f fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): conferência com o log e apesar de link quebrado, sem alerta falso de link; ato que volta a um texto já trazido é item; conflito nulo não é conflito (avaliação do 3º ciclo, AT-003, AT-004, AT-007, AT-012)
- c0819450 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): parecer e evidência do terceiro ciclo da avaliação
- f63468de docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): caminho da pasta temporária fora dos logs do Verify Gate
- 803972d5 test(KB_DEGRAU_DECISAO_JUDICIAL_s3): evidência refeita dos 14 critérios sobre a proteção geral, e revisão externa concluída na rodada 7
- cdc21e8d fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): o validador da sdd-kb confere uma cópia da base antes de gravar, e a ficha que só o aluno tem não esconde a mudança do ato (avaliação do 2º ciclo, AT-003, AT-007, AT-008, AT-010)
- a87068ec Merge remote-tracking branch 'origin/main' into kb-atos-interpretativos
- 5d47cdc2 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): parecer e evidência do segundo ciclo da avaliação
- c7244d5c test(KB_DEGRAU_DECISAO_JUDICIAL_s3): evidência refeita dos 14 critérios sobre o código final, e revisão externa concluída na rodada 6
- 83fc9e7a fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): orientação oficial sem ficha vira item das novidades, e a troca de tipo da linha entra na conferência (R1 da rodada 5, AT-003, AT-007, AT-009)
- 44c8598d roadmap: decisao F103 DEC-9
- 1a599900 roadmap: decisao F103 DEC-8
- cb09e444 roadmap: decisao F103 DEC-7
- ee545b4a roadmap: decisao F103 DEC-6
- ce395b25 roadmap: editar F103
- cd1208f1 fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): ato sozinho não deixa a base reprovada, linha de lei não é trocada e pasta de regras que é link recusa (avaliação e raio de impacto, AT-004, AT-007, AT-010, AT-012, AT-014)
- c3c3fd86 test(KB_DEGRAU_DECISAO_JUDICIAL_s3): evidência de antes, depois e sabotagem dos 14 critérios, testes finais e revisão do código concluída
- fa2af4e0 fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): índice sem a seção de conflitos ganha a seção, e espaço na ponta da linha conta como edição (R1 e R2 da rodada 3, AT-004 e AT-006)
- 22b15fd6 fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): ato que muda de tipo não deixa a base reprovada, e ficha com nome fora da forma é avisada (R1 e R2 da rodada 2, AT-010)
- 9ba93bf7 fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): a retomada de um ato trazido sozinho completa o RULE_MAP (R1 da revisão do código, AT-009)
- 1eeb28c3 build(KB_DEGRAU_DECISAO_JUDICIAL_s3): o teste novo no pacote (MANIFEST.txt)
- e50bd0e3 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): pontuação do manifesto da sdd-rtc-review e anexo igual a ele
- cd36ca03 chore(KB_DEGRAU_DECISAO_JUDICIAL_s3): manifest da sdd-rtc-review na versão 1.3.0, com o que o decidir grava
- 5f96f654 chore(KB_DEGRAU_DECISAO_JUDICIAL_s3): manifest da sdd-nbc-review na versão 1.3.0, com o que o decidir grava
- 5f81fe89 chore(KB_DEGRAU_DECISAO_JUDICIAL_s3): evals da sdd-rtc-review na versão 1.3.0
- e7899238 chore(KB_DEGRAU_DECISAO_JUDICIAL_s3): evals da sdd-nbc-review na versão 1.3.0
- 2c77228f docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): anexo igual ao SKILL.md da sdd-rtc-review
- 81088b92 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): sdd-rtc-review 1.3.0, com a ficha do ato na etapa 10
- 831c7d4a fix(KB_DEGRAU_DECISAO_JUDICIAL_s3): versão que só muda uma ficha de ato também é novidade nos textos das duas skills (AT-013)
- 25c1d23f docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): sdd-nbc-review 1.3.0, com a ficha do ato na etapa 10
- bba319a0 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): o registro da RTC explica como ler a linha de um ato
- 13e63fbd docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): o registro da NBC explica como ler a linha de um ato
- df7a1fbc docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): as falas da RTC explicam a ficha do ato
- 14808de7 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): as falas da NBC explicam a ficha do ato
- 70f49339 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): o procedimento RTC explica a ficha do ato e a conferência no fim
- a7236695 docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): linha em branco antes de "A ficha do ato" no procedimento da NBC e no anexo
- 879b1dea docs(KB_DEGRAU_DECISAO_JUDICIAL_s3): o procedimento NBC explica a ficha do ato e a conferência no fim
- 50605a78 feat(KB_DEGRAU_DECISAO_JUDICIAL_s3): cópia do motor na sdd-rtc-review e o MOTOR_SHA256 dela
- 69040eb2 feat(KB_DEGRAU_DECISAO_JUDICIAL_s3): cópia do motor na sdd-nbc-review e o MOTOR_SHA256 dela
- b9deab39 feat(KB_DEGRAU_DECISAO_JUDICIAL_s3): a ajuda do rtc_review.py fala da ficha do ato
- da840a9f feat(KB_DEGRAU_DECISAO_JUDICIAL_s3): a ajuda do nbc_review.py fala do item e da ficha do ato
- bcc0f43e feat(KB_DEGRAU_DECISAO_JUDICIAL_s3): o motor leva as fontes e a ficha do ato ao trazer (AT-001 a AT-011, AT-014)
- d11ffb00 test(KB_DEGRAU_DECISAO_JUDICIAL_s3): comparação do motor com a v2.74.0 (AT-012)
- d25f2664 test(KB_DEGRAU_DECISAO_JUDICIAL_s3): testes do trazer com ficha e apoio (AT-001 a AT-014)
- 8f6f4ddc Merge remote-tracking branch 'origin/main' into kb-atos-interpretativos
- 323f8297 roadmap: editar F103
- bd92aabd release(F104): push só de papel da fila não roda a bateria (sem tag)
- a4c0be66 Merge remote-tracking branch 'origin/main' into ci-papel-sem-bateria
- 8b9023e7 docs(F104): teste final verde, veredito PASS e relatório da construção
- 8174735f docs(F104): segunda revisão do DESIGN e o par de não regressão do AT-008
- 814c1d32 docs(F104): a medida das leituras de papel e a premissa conferida
- 245a1dda Merge remote-tracking branch 'origin/main' into ci-papel-sem-bateria
- f91b986d docs(F104): segunda rodada da revisão externa no ledger
- 4d17ef71 docs(F104): provas dos 8 critérios e ledger da revisão externa
- 0cc9b11f fix(F104): exceção da lista sem olhar a caixa, e a busca de leituras vê função leitora e os.path.join
- 795347c2 Merge remote-tracking branch 'origin/main' into ci-papel-sem-bateria
- 47afe875 build(F104): o programa da entrada e o teste dele no pacote (MANIFEST.txt)
- e387cd8c docs(F104): DEFINE e DESIGN com a exceção dos DEFINE_*.md e o segundo teste que lia a fila
- 71be0be7 fix(F104): DEFINE guardado como papel conta como código, e a busca de termos lê só o pacote
- 42b7a6ee test(F104): AT-001 a AT-008 do push só de papel, com o programa e a varredura executados
- b87b3690 feat(F104): publish-gate com job de entrada; push só de papel da fila não roda a bateria
- c7555f0d test(F104): o teste da F97 compara o job Windows sem as linhas da entrada de cada workflow
- c90b1403 test(F104): a comparação dos workflows desconta as linhas da entrada de cada um
- 59816f73 test(F104): o teste da F17 lê só os arquivos do pacote, não o papel da fila
- 43113e7c feat(F104): programa da entrada que diz se o push é só papel da fila
- 0f744663 docs(F104): DESIGN da entrada que separa push de papel e push de código
- 518cce3b docs(F104): DEFINE do push só de papel sem bateria, com a revisão de governança

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- A sdd-nbc-review e a sdd-rtc-review passam a avisar quando a versão só muda uma ficha de ato, sem regra nova; achado do executor na tarefa 14, corrigido no anexo, nos textos e no teste at013. Desfazer: git revert do commit 831c7d4a.
- Limite da revisão externa: o Roberto liberou até 2 rodadas além das 3 (D4, 2026-12-28). Nada a desfazer: é só leitura do código.
- Trazer só o ato é recusado quando a base do aluno deixaria de passar no validador (AT-007) — por que: o MUST pede base aprovada depois do trazer — para desfazer: tirar a frase do AT-007 e choques_novos do motor
- Avaliação em contexto fresco reprovada 2 vezes: o Roberto liberou o 3º ciclo em 2026-12-28, com proteção geral (o validador da sdd-kb confere uma cópia antes de gravar), mais 1 avaliação e 1 rodada da revisão externa
- Avaliação em contexto fresco reprovada pela 3ª vez: em 2026-12-28 o Roberto mandou corrigir, com mais 1 rodada da revisão externa e 1 avaliação; se depois sobrar só caso raro, que não perde texto do aluno e não ocorre com as bases publicadas, publica-se com ele como limite conhecido, em nome dele; mais que isso, parar e perguntar

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
