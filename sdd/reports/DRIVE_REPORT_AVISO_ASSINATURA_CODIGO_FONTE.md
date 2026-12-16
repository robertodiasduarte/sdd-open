# DRIVE_REPORT: AVISO_ASSINATURA_CODIGO_FONTE

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_AVISO_ASSINATURA_CODIGO_FONTE.md` |
| Commit inicial | `d2edad496853` |
| Teste final | `test -f tests/test_f74_codigo_fonte.py && /usr/bin/python3 scripts/check-versions.py --base origin/main && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f74*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f55*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f66*.py' && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f22_versao.py'` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `b36ed5c5b34e` | 0 | `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/DRIVE-gate-r1.log` |
| 2 | 1 | `a1139fd23535` | 0 | `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/DRIVE-gate-r2.log` |
| 3 | 1 | `8784a9994e64` | 0 | `sdd/reports/evidence/AVISO_ASSINATURA_CODIGO_FONTE/DRIVE-gate-r3.log` |

## Commits desde o início

- ecfecd38 docs(f74): relatório do build, avaliação do ciclo 3 (PASS) e suíte inteira
- 8784a999 docs(f74): evidência sobre o código final, com a sabotagem da rede
- 7a4d4e0a fix(f74): em clone raso e parcial a regra não vai à rede (achado C2-A1 do avaliador)
- 584e5f28 docs(f74): ciclo 2 do avaliador reprova (C2-A1, rede em clone raso e parcial); build parado à espera do Roberto
- a1139fd2 docs(f74): evidência sobre o código corrigido
- 0e928ce7 fix(f74): o .git/info/grafts também não finge o histórico (achado A1 do avaliador)
- 4c903de9 test(f74): separa a instalação da biblioteca do teste de não regressão, com a evidência
- b36ed5c5 docs(f74): evidência das sabotagens
- 45f0030c test(f74): o histórico pode vir de outro clone, para a sabotagem não pular os testes
- 9194c1e2 feat(f74): no código-fonte do SDD Open, o aviso da assinatura não se aplica
- 8f9a0b06 docs(f74): design do aviso no código-fonte

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Construí as 9 tarefas nesta sessão, sem um agente novo por tarefa: são poucos arquivos, acoplados (modo default do sdd-build). Para desfazer: refazer a tarefa com references/executor.md.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
