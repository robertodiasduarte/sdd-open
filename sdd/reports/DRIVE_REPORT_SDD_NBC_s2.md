# DRIVE_REPORT: SDD_NBC_s2

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_SDD_NBC_s2.md` |
| Commit inicial | `4790f657d94c` |
| Teste final | `test -f tests/test_f79_nbc_s2.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f79*.py' && /usr/bin/python3 scripts/nbc_cfc.py vigencias . && /usr/bin/python3 .agents/skills/sdd-nbc-review/scripts/nbc_review.py gabarito .agents/skills/sdd-nbc-review/evals && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `128fe31d6f47` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r1.log` |
| 2 | 1 | `00c7015201be` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r2.log` |
| 3 | 1 | `124d7ad24112` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r3.log` |

## Commits desde o início

- 74d87197 F79 s2: BUILD_REPORT; AT-009 com o homônimo residual como risco aceito (DEFINE 1.4, DESIGN 1.5)
- 1f275688 F79 s2: avaliação do ciclo 3 (NEEDS_WORK, 1 achado: limite da lista de países) e gate r3 verde
- 124d7ad2 F79 s2: homônimo de país só na forma de país (A6 do avaliador, ciclo 2) e DESIGN 1.4
- 25b99373 F79 s2: teste do homônimo de país (ACHADO-C2-1), vermelho antes do código
- aa23f53a F79 s2: avaliação do ciclo 2 (NEEDS_WORK, 1 achado) e gate r2 verde
- 00c70152 F79 s2: nbc_review.py com A3 e A5 do avaliador (ciclo 1)
- 4fefec0e F79 s2: teste do AT-013 com pontuação crua e chave de sigla (fecha a sabotagem do RE_CODIGO)
- 9608c512 F79 s2: nbc_cfc.py com A1, A2 e A4 do avaliador (ciclo 1)
- e67834cb F79 s2: testes de A1–A5 do avaliador, vermelho antes do código
- a64c2b83 F79 s2: avaliação do ciclo 1 (NEEDS_WORK, 5 achados) e DESIGN 1.3 com A1–A5
- 128fe31d F79 s2: description da sdd-nbc-review dentro de 1.024 com a marca do starter
- c4d49963 F79 s2: origem pelo CFC (TG 1000 R1, 1001, 1002, ITG 1000), linha de base real e semente
- 13a5f333 F79 s2: MANIFEST com os arquivos novos e contagem do test_decisoes_lint (52)
- 7316d3ba F79 s2: nbc_cfc.py troca a saída dentro do bloco principal (F16W2)
- 4cfa1f91 F79 s2: relatório SAF-T regravado por revisor fresco (linha Jurisdição)
- 2a3fbe37 F79 s2: design, tarefa 7 inclui a contagem do test_decisoes_lint
- 7cc49119 F79 s2: sdd-nbc-review 1.1.0 (etapa 10 Novidades, registro NBC_SEMENTE, linha Jurisdição, fronteira da skill)
- cfcb586e F79 s2: nbc_review.py (novidades, decidir, jurisdição, fronteira da skill) e semente com histórico
- 6676ac1e F79 s2: workflow nbc-cfc.yml (conferência mensal, issue do mês)
- 5553ae08 F79 s2: nbc_cfc.py (conferir, publicar, vigencias, linha-de-base) e nbc_cfc.json
- 3339553b F79 s2: teste dos 13 ATs, vermelho antes do código
- 7917a1fc F79 s2: manifest em 8 tarefas, teste primeiro
- ba9dd809 F79 s2: revisão fresca do DESIGN aplicada (R1-R5)
- 689c8b56 F79 s2: design

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Tarefa 7 também atualiza a contagem do test_decisoes_lint (50 → 52 perguntas), por serem números fixados como a versão; desfazer: reverter 2a3fbe37 e a linha do teste
- nbc_cfc.py: a troca da saída para UTF-8 foi para dentro do bloco principal, no padrão dos scripts do pacote (test_f16w2_saida); desfazer: reverter o commit do reparo
- Description da sdd-nbc-review encurtada (tirado 'uma por vez' e o 2º 'nova') para caber em 1.024 caracteres com a marca do starter; desfazer: reverter 128fe31d
- ITG 1000 também passou a apontar para o CFC (wp-content), além das NBC TG 1000/1001/1002, por ter o mesmo SHA-256 da cópia local; desfazer: voltar as linhas ITG1000 dos 4 catálogos

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
