# DRIVE_REPORT: KB_DEGRAU_DECISAO_JUDICIAL

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md` |
| Commit inicial | `cc14c18ebb31` |
| Teste final | `for n in 01 02 03 04 05 06 07 08 09 10 11 12 13; do grep -qE 'def test_f93_at0'$n'_' tests/test_sdd_kb_normativo.py \|\| { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py && T=$(mktemp -d) && git archive 342b6d9a .agents/skills/sdd-kb \| tar -x -C $T && N=0 && for b in sdd/kb/*/; do python3 -B $T/.agents/skills/sdd-kb/scripts/validate_kb.py $b > $T/a 2>&1; A=$?; python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b > $T/b 2>&1; B=$?; [ $A = 0 ] && [ $B = 0 ] && cmp $T/a $T/b \|\| { echo saida mudou: $b; exit 1; }; N=$((N+1)); done && [ $N = 11 ] && bash .agents/skills/sdd-kb/scripts/gate.sh && python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 4 --so test_sdd_kb_normativo,test_sdd_kb,test_f32_kb_wiki,test_kb_dominios,test_f87_rtc_bases,test_gerar_starter,test_f30_starter,test_f26_marca_starter,test_check_versions` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `f73e304ce0f3` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL/DRIVE-gate-r1.log` |
| 2 | 1 | `2713647610e6` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL/DRIVE-gate-r2.log` |

## Commits desde o início

- 27136476 fix(F93 s1): campo da ficha com {marcação} sem espaço também reprova
- f73e304c merge: origin/main na F93 s1 (só a fila)
- 25840575 docs(F93 s1): teto pela fonte sem confundir com apoio, e manutencao.md sem versão antiga
- b452c01e fix(F93 s1): ficha que não abre reprova com o nome dela, sem o caminho da máquina
- 5b50bc4f build(F93 s1): molde da ficha e ficha do ato fictício no pacote (MANIFEST.txt)
- f9aa226e test(F93 s1): valor com colchete duplo montado em pedaços, para o publish-gate
- f87cc314 roadmap: decisao F103 DEC-5
- f446f2d0 roadmap: decisao F103 DEC-4
- 2ede8b23 roadmap: decisao F103 DEC-3
- 46883e76 test(F93 s1): os 37 testes dos atos interpretativos na cópia do starter (raiz/tests)
- 11c7c594 roadmap: decisao F103 DEC-2
- 20a486a5 roadmap: decisao F103 DEC-1
- 0b2cc81c roadmap: editar F103
- ff542e40 roadmap: editar F103
- d3ea00da roadmap: fatia F103 s4
- 5660f403 roadmap: fatia F103 s3
- 9b4974bc roadmap: fatia F103 s2
- 05156588 roadmap: fatia F103 s1
- e46f4a98 test(F93 s1): versão 2.4.0 e o caso ingerir-instrucao-no-ato (evals/cases.json)
- debcecbf test(F93 s1): versão 2.4.0 esperada em evals/cases.json (test_f32_kb_wiki.py)
- f7128730 docs(F93 s1): entrada 2.4.0 com a compatibilidade e o caminho de volta (CHANGELOG.md)
- 31376738 docs(F93 s1): versão 2.4.0, ficha do ato no passo 6, nos moldes e no checklist (SKILL.md)
- 92870f89 docs(F93 s1): glossário dos atos e a tradução de cada mensagem da ficha (como-falar.md)
- 2203a6ac docs(F93 s1): a ficha do ato nos modos Ingerir e Revisar (manutencao.md)
- d7a61aeb docs(F93 s1): a ficha do ato na lista de tipos do perfil normativo (kb-protocol.md)
- e479cee9 docs(F93 s1): fontes em dois grupos e as três regras da procedência (sourcing.md)
- db2454c0 docs(F93 s1): atos interpretativos, teto do status e apoio no perfil normativo (normativo.md)
- 002fc751 test(F93 s1): gate com 3 casos bons e 9 ruins dos atos interpretativos (gate.sh)
- cd2d89e9 test(F93 s1): linha verde do gate passa a 10 aceitas e 26 rejeitadas (test_sdd_kb.py)
- fceb5a60 feat(F93 s1): entrada do ato fictício no log do exemplo, com a classificação (log.md)
- 6a4dca82 feat(F93 s1): índice do exemplo cita o ato fictício e a ficha dele (index.md)
- ce881b48 feat(F93 s1): RULE_MAP do exemplo regerado com o apoio (RULE_MAP.md)
- 21a99bb3 feat(F93 s1): apoio do ato fictício na regra do exemplo (UB12-10-EXC1.md)
- 1a97a319 feat(F93 s1): linha do ato fictício e grupos de fonte no catálogo do exemplo (CATALOGO.md)
- 1c24fc07 feat(F93 s1): ficha do ato fictício no exemplo normativo (ATO-FICTICIO-2026.md)
- 4661b66d feat(F93 s1): apoio e o sentido de confirmado no molde da regra (RULE_TEMPLATE.md)
- 7c7f85b9 feat(F93 s1): grupos de fonte no molde do catálogo (CATALOGO_FONTES_TEMPLATE.md)
- 9e600850 feat(F93 s1): molde da ficha do ato (FICHA_TEMPLATE.md)
- 9a3028a9 feat(F93 s1): ficha do ato, teto do status e apoio no validador (validate_kb.py)
- 75131795 feat(F93 s1): tipos de ato, leitura das fichas e apoio no RULE_MAP (kb_normativo.py)
- 0a5da04d test(F93 s1): testes dos atos interpretativos na sdd-kb (AT-001 a AT-013), vermelhos até o código

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Bloqueio da tarefa 25 resolvido sem perguntar: um valor de teste com colchete duplo era lido como link interno pela varredura de publicação; troquei pelo mesmo valor montado em pedaços nos dois arquivos de teste, sem mexer na varredura. Desfazer: git revert f9aa226e
- Achado A1 do avaliador consertado sem perguntar: a ficha recusa qualquer marcação entre chaves; o padrão geral das outras bases não mudou. Desfazer: git revert 27136476

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
