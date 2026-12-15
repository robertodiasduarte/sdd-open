# DRIVE_REPORT: UPGRADE_PROJETO_ATRASADO

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_UPGRADE_PROJETO_ATRASADO.md` |
| Commit inicial | `c820b00c78c4` |
| Teste final | `test -f tests/test_f73_upgrade_atrasado.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f73*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `17f6bdc81be9` | 0 | `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/DRIVE-gate-r1.log` |
| 2 | 1 | `b010f933b384` | 0 | `sdd/reports/evidence/UPGRADE_PROJETO_ATRASADO/DRIVE-gate-r2.log` |

## Commits desde o início

- da819155 build(UPGRADE_PROJETO_ATRASADO): BUILD_REPORT; AT-001..003 non-regression (DEC-6)
- 11fab06c review(UPGRADE_PROJETO_ATRASADO): avaliação ciclo 2 — PASS; evidência antes/depois por AT e gate r2
- b010f933 merge(UPGRADE_PROJETO_ATRASADO): traz a origin/main (v2.57.0); sdd-roadmap 1.10.0
- a816de54 review(UPGRADE_PROJETO_ATRASADO): avaliação ciclo 1 — NEEDS_WORK (base atrasada)
- 8d50bdb2 docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): ficha no encerramento da sessão
- 6edd28b8 roadmap: ficha F62
- d7e3bb75 docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): ficha, custo e colheita
- e00f5373 roadmap: fatia F62 s4
- 661bb884 roadmap: decisao F62 DEC-11
- 1d3134f2 roadmap: decisao F62 DEC-10
- 110d7ed9 roadmap: decisao F62 DEC-9
- 6ea44130 roadmap: decisao F62 DEC-8
- 07031583 roadmap: decisao F62 DEC-7
- 00374ab2 release(ROADMAP_SEM_PERDA_DE_DETALHE): s3 v2.57.0 — a fatia planejada na fila, com o verbo fatia e a conferência da versão do gravador
- 6af3f53b test(ROADMAP_SEM_PERDA_DE_DETALHE_s3): Verify Gate verde, suíte inteira
- 17f6bdc8 build(UPGRADE_PROJETO_ATRASADO): MANIFEST com as 2 páginas novas e o teste do salto
- 4dc2a4e7 build(UPGRADE_PROJETO_ATRASADO): teste do salto v2.47.2, pacote atrasado e decisoes --na-ficha
- 0919733e build(UPGRADE_PROJETO_ATRASADO): upgrade em inglês com Package behind e link da página nova
- b96c0c3a build(UPGRADE_PROJETO_ATRASADO): upgrade pt-BR com Pacote atrasado e link da página nova
- 5af28ecd docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): passagem de bastão com o gate refeito
- 2321d44b build(UPGRADE_PROJETO_ATRASADO): página Update your SDD Open (inglês)
- c2930083 build(UPGRADE_PROJETO_ATRASADO): página Atualize seu SDD Open (pt-BR)
- b20d0eff build(UPGRADE_PROJETO_ATRASADO): fronts-queue cita decisoes --na-ficha
- d7c1146c build(UPGRADE_PROJETO_ATRASADO): fronts-queue pt-BR cita decisoes --na-ficha
- 5dded2c9 build(UPGRADE_PROJETO_ATRASADO): sdd-roadmap 1.9.0, modo Decisões que estão nas fichas
- 09fbd9fb handoff(UPGRADE_PROJETO_ATRASADO): DEC-5 no cabeçalho
- 288cb1df handoff(UPGRADE_PROJETO_ATRASADO): estado no build, tarefa 3 de 11
- 433c546f docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 7 — os dois achados novos do auditor rebatidos com prova
- 5fd50f10 build(UPGRADE_PROJETO_ATRASADO): roadmap.sh decisoes --na-ficha lista as decisões do texto das fichas
- 27391f72 test(ROADMAP_SEM_PERDA_DE_DETALHE_s3): sabotagens refeitas sobre o conserto
- 6fbf0975 fix(ROADMAP_SEM_PERDA_DE_DETALHE_s3): raio de impacto e revisão, rodada 6 — as fatias somam todas as features da frente
- 75616d81 docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): relatório do build com o gate verde e passagem de bastão
- c5f65eb0 docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 5 sem achados
- 7b4291e7 fix(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 4 — última linha sem quebra e o aviso de dependência no Prompt
- 4a0659a9 test(ROADMAP_SEM_PERDA_DE_DETALHE_s3): sabotagem do AT-002 no código novo
- 0894e9a3 fix(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 3 — cada linha guarda o próprio fim de linha
- 1e64f8b8 fix(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 2 — o Prompt de início traz as publicadas que só têm ledger
- d5e5e1e5 fix(ROADMAP_SEM_PERDA_DE_DETALHE_s3): revisão, rodada 1 — versão trocada em merge, motivo com outro descarte, reenvio já aplicado
- b74eca04 test(ROADMAP_SEM_PERDA_DE_DETALHE_s3): evidências antes e depois e sabotagens
- f5d7b8ce feat(ROADMAP_SEM_PERDA_DE_DETALHE_s3): a fatia planejada na fila e a conferência da versão do gravador
- c374f71e docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): design da fatia planejada na fila
- abee5d2b docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): define da fatia planejada na fila, com governança e segurança
- 71b723d7 chore(ROADMAP_SEM_PERDA_DE_DETALHE_s3): marca de fase do define
- a60da800 docs(ROADMAP_SEM_PERDA_DE_DETALHE_s3): brainstorm da fatia planejada na fila
- 2c2ab3b6 build(UPGRADE_PROJETO_ATRASADO): pacote atrasado para upgrade e init antes de escrever
- afc298ad define(UPGRADE_PROJETO_ATRASADO): ensaio da RDD fora do Open (DEC-5)
- 0a2844c7 roadmap: decisao F73 DEC-5
- d2c7808a design(UPGRADE_PROJETO_ATRASADO): revisão fresca registrada no Advisor Ledger; ATs 002-006 afinados
- 534a0230 handoff(UPGRADE_PROJETO_ATRASADO): estado da F73 para retomada
- c563dc59 design(UPGRADE_PROJETO_ATRASADO): decisões 1 a 6, manifest de 11 arquivos
- 8f10f8f1 trace(UPGRADE_PROJETO_ATRASADO): marcas de fase
- 50d0b30e roadmap: decisao F73 DEC-4
- 27eff79d roadmap: decisao F73 DEC-3
- fdc0d7e1 roadmap: decisao F73 DEC-2

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

Nada.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
