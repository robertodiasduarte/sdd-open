# DRIVE_REPORT: HOTFIX_REPORT_LINT_ARQUIVO

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 2 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md` |
| Commit inicial | `7b04d4febcdb` |
| Teste final | `test -f tests/test_report_lint_arquivo.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && for s in adversarial-review.sh avaliador-guard.sh cartao.sh contexto-lint.sh custo-feature.sh docs-extract-decisions.sh eval-revisores.sh investigacao-lint.sh ledger-revisao-lint.sh sdd-drive.sh sdd-fluxo.sh docs-varredura.py kb-dominios.py; do grep -q '^\| .'$s'. \|' sdd/features/DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md \|\| exit 1; done && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*report_lint*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'` |

Rodadas vermelhas: 2 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `f8ad20923f94` | 2 | `sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r1.log` |
| 2 | 2 | `b58060b14318` | 2 | `sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r2.log` |
| 3 | 3 | `1868e2155b94` | 0 | `sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r3.log` |
| 4 | 3 | `b34fdb26d400` | 0 | `sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r4.log` |
| 5 | 3 | `894a306ef17c` | 0 | `sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/DRIVE-gate-r5.log` |

## Commits desde o início

- 26d93936 docs(F82): teste final r5 verde depois do fechamento da F81 (issue #50)
- 894a306e Merge remote-tracking branch 'origin/main' into hotfix-report-lint-arquivo
- 522029d1 docs(F82): Pattern 1 do DESIGN com caminho_do_design e teste final r4 verde (issue #50)
- 3a805e4d roadmap: encerrar F81
- 6d007320 docs(HOTFIX_KB_RULE_MAP_EM_VIGOR): ficha, changelog e colheita
- e4a1cd1f roadmap: editar F79
- b34fdb26 docs(F82): BUILD_REPORT, avaliação PASS e evidência de cada AT (issue #50)
- f0c1d5f1 Merge remote-tracking branch 'origin/main' into hotfix-report-lint-arquivo
- 1868e215 Merge remote-tracking branch 'origin/main' into hotfix-report-lint-arquivo
- 04ff6b8e docs(sdd-kb): CHANGELOG 2.3.4 diz como o rule-map se comporta no Windows (issue #51)
- 12e017ed test(HOTFIX_KB_RULE_MAP_EM_VIGOR): AT-007 aceita o fim de linha do Windows (issue #51)
- 45405df7 docs(HOTFIX_KB_RULE_MAP_EM_VIGOR): resultado da suíte inteira no BUILD_REPORT (issue #51)
- f6fc88b9 release(HOTFIX_KB_RULE_MAP_EM_VIGOR): s1 v2.62.1 — RULE_MAP da sdd-kb sem "em vigor" (sdd-kb 2.3.4, sdd-nbc-review 1.0.1)
- b2872816 Merge origin/main (papel da v2.62.0) na frente F81
- f1f4254a Merge origin/main na sdd-nbc (papel da v2.62.0)
- f381cc05 docs(SDD_NBC): ficha, changelog e colheita
- f14b14ff docs(f81): revisão externa rodada 2 (N1 rebatido) e DEFINE preciso sobre a cópia do teste no starter
- 6351de18 docs(f81): DRIVE_REPORT
- bd420f76 docs(f81): AT-009 no DEFINE, DESIGN e BUILD_REPORT; ledger da revisão e evidência
- fed72333 fix(f81): bases NBC e semente da sdd-nbc-review com o RULE_MAP novo (sdd-nbc-review 1.0.1)
- 717fbfb5 Merge origin/main (v2.62.0) na frente F81
- cdbbfcea docs(f81): BUILD_REPORT, avaliação PASS e evidência de cada AT
- b58060b1 Merge remote-tracking branch 'origin/main' into hotfix-report-lint-arquivo
- 003c9fdb review(F82): ledger da revisão, rodada 3 sem achados (issue #50)
- 3245267b fix(F82): o DEFINE de outra fatia não passa na frente do exato arquivado (revisão externa, rodada 2; issue #50)
- 549809e8 design(F82): a pasta manda antes do nome no DEFINE e no DESIGN; ledger da revisão, rodada 1 (issue #50)
- a372e797 fix(F82): no report-lint a pasta de trabalho manda antes do nome (revisão externa R1, issue #50)
- 6141a9df test(f81): F32 espera a sdd-kb 2.3.4 no evals/cases.json (issue #51)
- 17e1938c docs(f81): DESIGN inclui o teste da F32 que fixa a versão da sdd-kb
- 920cdc6f test(f81): AT-005 aceita o caminho da skill que o starter reescreve
- f8ad2092 fix(F82): report-lint procura também na família arquivada em sdd/archive/{F}/ (issue #50)
- 9f1b7452 manifest(F82): declara tests/test_report_lint_arquivo.py (issue #50)
- b0bed9a9 define(F82): AT-003 diz o que o lint faz com o DEFINE de outra feature
- 23ebf7f4 test(F82): report-lint com a família arquivada em sdd/archive/{F}/ (issue #50)
- a8b4a675 roadmap: incluir F83
- 24f13a14 test(f81): RULE_MAP de teste do kb-dominios com a legenda e "sem termo final" (issue #51)
- b0ea7763 docs(f81): CHANGELOG da sdd-kb 2.3.4 manda regerar o RULE_MAP (issue #51)
- 7e702b96 design(F82): pastas da feature no report-lint e raio dos 13 scripts (issue #50)
- ccfc4362 chore(f81): sdd-kb 2.3.4 no SKILL.md (issue #51)
- 74a5089f chore(f81): evals/cases.json da sdd-kb na versão 2.3.4 (issue #51)
- 17ddcf47 docs(f81): DESIGN inclui evals/cases.json na versão 2.3.4
- 0a83e363 Merge remote-tracking branch 'origin/main' into hotfix-report-lint-arquivo
- 7ba006d0 docs(f81): referência normativa diz "sem termo final" e explica a legenda do RULE_MAP (issue #51)
- 0a74c26a Merge origin/main (F82 no roteiro) na sdd-nbc
- a801f098 docs(f81): receita de vigência do exemplo sem "em vigor" (issue #51)
- 1e544db7 fix(f81): regera o RULE_MAP do exemplo normativo com "sem termo final" e a legenda
- ec75c6f3 fix(f81): validate_kb usa "sem termo final" nas mensagens de vigência
- cffe5f28 fix(f81): RULE_MAP diz "sem termo final" e traz a legenda de premissa
- c9f5896a docs(f81): DESIGN do RULE_MAP sem "em vigor"
- 5a5335b4 release(SDD_NBC): s1 v2.62.0 — sdd-nbc-review 1.0.0, revisão do DEFINE contra as NBC
- e6b501d0 Merge origin/main (F80 e F81 no roteiro) na sdd-nbc
- f3be9e04 F79 s1: BUILD_REPORT com o Verify Gate r6 (código da correção R1) e evidência dos ATs refeita
- b7b3208c test(f81): RULE_MAP sem "em vigor", legenda e mapa sem relógio (vermelhos antes da correção)
- d7757118 docs(f81): DEFINE do RULE_MAP sem "em vigor" e revisão de governança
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
