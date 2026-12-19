# DRIVE_REPORT: HOTFIX_KB_RULE_MAP_EM_VIGOR

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 1 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` |
| Commit inicial | `b7b3208c943d` |
| Teste final | `test -f tests/test_sdd_kb_normativo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_sdd_kb*.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_kb_dominios.py' && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f32_kb_wiki.py' && bash .agents/skills/sdd-kb/scripts/gate.sh && ! git grep -n -i -e 'em vigor' -e 'in force' -- .agents/skills/sdd-kb` |

Rodadas vermelhas: 1 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `920cdc6ff2ec` | 2 | `sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r1.log` |
| 2 | 2 | `6141a9df6499` | 0 | `sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r2.log` |
| 3 | 2 | `717fbfb59c8b` | 0 | `sdd/reports/evidence/HOTFIX_KB_RULE_MAP_EM_VIGOR/DRIVE-gate-r3.log` |

## Commits desde o início

- 717fbfb5 Merge origin/main (v2.62.0) na frente F81
- cdbbfcea docs(f81): BUILD_REPORT, avaliação PASS e evidência de cada AT
- 6141a9df test(f81): F32 espera a sdd-kb 2.3.4 no evals/cases.json (issue #51)
- 17e1938c docs(f81): DESIGN inclui o teste da F32 que fixa a versão da sdd-kb
- 920cdc6f test(f81): AT-005 aceita o caminho da skill que o starter reescreve
- a8b4a675 roadmap: incluir F83
- 24f13a14 test(f81): RULE_MAP de teste do kb-dominios com a legenda e "sem termo final" (issue #51)
- b0ea7763 docs(f81): CHANGELOG da sdd-kb 2.3.4 manda regerar o RULE_MAP (issue #51)
- ccfc4362 chore(f81): sdd-kb 2.3.4 no SKILL.md (issue #51)
- 74a5089f chore(f81): evals/cases.json da sdd-kb na versão 2.3.4 (issue #51)
- 17ddcf47 docs(f81): DESIGN inclui evals/cases.json na versão 2.3.4
- 7ba006d0 docs(f81): referência normativa diz "sem termo final" e explica a legenda do RULE_MAP (issue #51)
- 0a74c26a Merge origin/main (F82 no roteiro) na sdd-nbc
- a801f098 docs(f81): receita de vigência do exemplo sem "em vigor" (issue #51)
- 1e544db7 fix(f81): regera o RULE_MAP do exemplo normativo com "sem termo final" e a legenda
- ec75c6f3 fix(f81): validate_kb usa "sem termo final" nas mensagens de vigência
- cffe5f28 fix(f81): RULE_MAP diz "sem termo final" e traz a legenda de premissa
- 661b10b9 roadmap: incluir F82
- c9f5896a docs(f81): DESIGN do RULE_MAP sem "em vigor"
- 5a5335b4 release(SDD_NBC): s1 v2.62.0 — sdd-nbc-review 1.0.0, revisão do DEFINE contra as NBC
- e6b501d0 Merge origin/main (F80 e F81 no roteiro) na sdd-nbc
- f3be9e04 F79 s1: BUILD_REPORT com o Verify Gate r6 (código da correção R1) e evidência dos ATs refeita
- b9d0c2db F79 s1: ledger da revisão externa da release (rodada 3)
- 98ae41bc F79 s1: ledger da revisão externa da release (rodadas 1 e 2)
- a6777775 F79 s1: revisão externa da release (R1) — id de regra com ponto (NBC TG 48) aceito na conferência
- a694e6f7 F79 s1: BUILD_REPORT (Complete) com a evidência de cada AT e o Verify Gate r5
- a47c83b3 F79 s1: avaliação ciclo 6 (PASS), limitada à regressão do ciclo 5 e às correções do ciclo 4
- 3c694807 F79 s1: avaliação ciclo 5 (NEEDS_WORK) e correção — id solto só conta como regra quando é de uma família de ids da base; linha Decisão fora da varredura
- eb1eae97 F79 s1: avaliação ciclo 4 — citação conferida no relatório inteiro; termo do alarme com qualquer espaço ou quebra de linha
- 64d61725 F79 s1: avaliação ciclo 4 (NEEDS_WORK) — citação fora da linha Regras e termo do alarme partido por quebra de linha
- 2ccd193f F79 s1: só Receita Federal/Estadual/Municipal é o órgão (decisão do aluno, D6); caso real de CBS revisado inteiro
- 4c7d77da F79 s1: avaliação ciclo 3 (NEEDS_WORK); id com pontuação em volta e alvo de link com título conferidos
- a0270c74 F79 s1: avaliação ciclo 2 (NEEDS_WORK) e correção — Receitas no plural e conta com maiúscula disparam; regra citada pelo alvo do link conferida
- 6ca10336 F79 s1: avaliação de contexto fresco, ciclo 1 (NEEDS_WORK)
- d9562de4 F79 s1: avaliação ciclo 1 — id solto conferido, Receita de… dispara o alarme, fronteira vigia .git
- 75860825 F79 s1: nbc_review troca a saída para UTF-8 antes do main; marca do starter conta 21
- 2f547327 merge origin/main na sdd-nbc (F78, v2.61.0)
- 62a301c9 F79 s1: testes de contagem — 28 skills, 21 no starter, 26 com termo, 50 perguntas
- 874722ab F79 s1: README e quickstarts do starter — 21 skills, sdd-nbc-review
- 98b466db F79 s1: sdd-nbc-review no starter (lista, openai.tsv, 3 aceites de fixture real)
- edca8066 F79 s1: guia do aluno — ficha da sdd-nbc-review no bloco Criar
- 44831bd9 F79 s1: AGENTS.md.tmpl cita a sdd-nbc-review
- df4cc13b F79 s1: README e README.pt-BR — 28 skills, sdd-nbc-review (opcional) no bloco Criar
- 61cd71e1 F79 s1: CNPJ inválido do teste montado em partes (publish-gate)
- 85bbf5ef F79 s1: MANIFEST com a sdd-nbc-review e o teste
- ad1a21b8 F79 s1: tests/test_f79_nbc_review.py — AT-001 a AT-013 sobre pastas temporárias; as 5 sabotagens do DESIGN derrubam o teste
- 16a295c6 F79 s1: 10 relatórios do gabarito gravados por revisores frescos (10/10)
- 2cffe6d3 F79 s1: evals/cases.json da sdd-nbc-review (10 cenários alinhados ao gabarito)
- b7f16c14 F79 s1: manifest.json da sdd-nbc-review (núcleo, caminhos, o que ainda não prova)
- 5a9ba141 F79 s1: SKILL.md da sdd-nbc-review v1.0.0 (9 etapas, decisão por achado, DEFINE e base como dado, linha de responsabilidade)
- 9ac5c6b2 F79 s1: manifest cita test_decisoes_lint
- 31a350b9 F79 s1: como falar com o aluno na revisão NBC (glossário, mensagens fixas, escopo, decisão por achado, parada)
- 126e7e5a F79 s1: molde do relatório alinhado ao conferir (N.A. mantém ## Achados)
- c7f87a35 F79 s1: brief do revisor NBC fresco (funil, vereditos, requisito que falta, retorno)
- 97810692 F79 s1: procedimento da revisão NBC (passos 1 a 9, mensagens fixas, alarme)
- 713eff01 F79 s1: molde do escopo NBC (porte, setor, ano)
- a3af4c68 F79 s1: molde do relatório NBC_REVIEW (âncoras do conferir)
- e8441bd6 F79 s1: semente das 9 bases NBC
- 00b5eb83 F79 s1: semente escapa números longos (Decision 8)
- 6d048638 F79 s1: nbc_review.py (instalar, funil, conferir, fronteira, gabarito, semente)
- d8354ee0 F79 s1: casos e gabarito da sdd-nbc-review (5 reais anonimizados, 5 sintéticos)
- 37c945fc F79 s1: revisão D2 do design
- 4dac5436 F79 s1: revisão D1 do design (selo da fronteira)
- 25f867fb F79 s1: design da sdd-nbc-review
- 6b45afba F79 s1: bases NBC, brainstorm, define, governança e UX review

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

Nada.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
