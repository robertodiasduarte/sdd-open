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
| 1 | 1 | `34888e2c14a0` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r1.log` |
| 2 | 1 | `7a1c38e3f583` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r2.log` |
| 3 | 1 | `beace3d9acdb` | 0 | `sdd/reports/evidence/SDD_NBC_s2/DRIVE-gate-r3.log` |

## Commits desde o início

- ec7a5a92 F79 s2: BUILD_REPORT; AT-009 com o homônimo residual como risco aceito (DEFINE 1.4, DESIGN 1.5)
- d065b5b9 F79 s2: avaliação do ciclo 3 (NEEDS_WORK, 1 achado: limite da lista de países) e gate r3 verde
- beace3d9 F79 s2: homônimo de país só na forma de país (A6 do avaliador, ciclo 2) e DESIGN 1.4
- fa50d7e2 F79 s2: teste do homônimo de país (ACHADO-C2-1), vermelho antes do código
- f237a7bc F79 s2: avaliação do ciclo 2 (NEEDS_WORK, 1 achado) e gate r2 verde
- 7a1c38e3 F79 s2: nbc_review.py com A3 e A5 do avaliador (ciclo 1)
- a424ef7f F79 s2: teste do AT-013 com pontuação crua e chave de sigla (fecha a sabotagem do RE_CODIGO)
- 58ec7819 F79 s2: nbc_cfc.py com A1, A2 e A4 do avaliador (ciclo 1)
- a0ad9bae F79 s2: testes de A1–A5 do avaliador, vermelho antes do código
- a7140155 F79 s2: avaliação do ciclo 1 (NEEDS_WORK, 5 achados) e DESIGN 1.3 com A1–A5
- 34888e2c F79 s2: description da sdd-nbc-review dentro de 1.024 com a marca do starter
- 76c1bbd0 F79 s2: origem pelo CFC (TG 1000 R1, 1001, 1002, ITG 1000), linha de base real e semente
- b69047b7 F79 s2: MANIFEST com os arquivos novos e contagem do test_decisoes_lint (52)
- b20a503a F79 s2: nbc_cfc.py troca a saída dentro do bloco principal (F16W2)
- 932ac620 F79 s2: relatório SAF-T regravado por revisor fresco (linha Jurisdição)
- b3e7864a F79 s2: design, tarefa 7 inclui a contagem do test_decisoes_lint
- 65be24bf F79 s2: sdd-nbc-review 1.1.0 (etapa 10 Novidades, registro NBC_SEMENTE, linha Jurisdição, fronteira da skill)
- 81d50426 F79 s2: nbc_review.py (novidades, decidir, jurisdição, fronteira da skill) e semente com histórico
- 545817bc F79 s2: workflow nbc-cfc.yml (conferência mensal, issue do mês)
- d2355ae5 F79 s2: nbc_cfc.py (conferir, publicar, vigencias, linha-de-base) e nbc_cfc.json
- 314337c5 F79 s2: teste dos 13 ATs, vermelho antes do código
- 7917a1fc F79 s2: manifest em 8 tarefas, teste primeiro
- ba9dd809 F79 s2: revisão fresca do DESIGN aplicada (R1-R5)
- 689c8b56 F79 s2: design

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Tarefa 7 também atualiza a contagem do test_decisoes_lint (50 → 52 perguntas), por serem números fixados como a versão; desfazer: reverter b3e7864a e a linha do teste
- nbc_cfc.py: a troca da saída para UTF-8 foi para dentro do bloco principal, no padrão dos scripts do pacote (test_f16w2_saida); desfazer: reverter o commit do reparo
- Description da sdd-nbc-review encurtada (tirado 'uma por vez' e o 2º 'nova') para caber em 1.024 caracteres com a marca do starter; desfazer: reverter 34888e2c
- ITG 1000 também passou a apontar para o CFC (wp-content), além das NBC TG 1000/1001/1002, por ter o mesmo SHA-256 da cópia local; desfazer: voltar as linhas ITG1000 dos 4 catálogos

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
