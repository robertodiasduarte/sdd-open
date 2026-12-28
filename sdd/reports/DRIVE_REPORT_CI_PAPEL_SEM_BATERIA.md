# DRIVE_REPORT: CI_PAPEL_SEM_BATERIA

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_CI_PAPEL_SEM_BATERIA.md` |
| Commit inicial | `518cce3bbeed` |
| Teste final | `test -f tests/test_f104_papel_sem_bateria.py && for n in 1 2 3 4 5 6 7 8; do grep -q 'def test_at00'$n'_' tests/test_f104_papel_sem_bateria.py \|\| { echo sem teste: AT-00$n; exit 1; }; done && /usr/bin/python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v[0-9]*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && bash sdd/bin/docs-varredura.sh . && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_f104_papel_sem_bateria.py' && SDD_TEST_BASH=/bin/bash SDD_OPEN_CHECK_UPDATES=0 /usr/bin/python3 -B scripts/testes-por-modulo.py --paralelo 4 --teto-unidade 900` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `8174735fd514` | 0 | `sdd/reports/evidence/CI_PAPEL_SEM_BATERIA/DRIVE-gate-r1.log` |

## Commits desde o início

- 8174735f docs(F104): segunda revisão do DESIGN e o par de não regressão do AT-008
- 814c1d32 docs(F104): a medida das leituras de papel e a premissa conferida
- 245a1dda Merge remote-tracking branch 'origin/main' into ci-papel-sem-bateria
- f91b986d docs(F104): segunda rodada da revisão externa no ledger
- 4d17ef71 docs(F104): provas dos 8 critérios e ledger da revisão externa
- 0cc9b11f fix(F104): exceção da lista sem olhar a caixa, e a busca de leituras vê função leitora e os.path.join
- bfc1f094 roadmap: editar F103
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
- ab21c8a1 roadmap: editar F103
- 7524275b roadmap: editar F93
- 0f744663 docs(F104): DESIGN da entrada que separa push de papel e push de código

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Lista de papel inclui também contas, investigações, apontamentos e TESE.md, porque o gravador os envia no mesmo commit; para desfazer, tire a pasta da lista em scripts/papel-sem-bateria.py
- DEFINE_*.md guardado numa pasta da fila conta como código, porque test_f87_revisoes_automaticas.py mede todos eles; para desfazer, tire o (?!DEFINE_) da lista em scripts/papel-sem-bateria.py
- test_f17_textos.py e test_seguranca_catalogo.py passam a ler só o MANIFEST.txt, porque liam a fila; sdd/kb, sdd/precos e GOVERNANCA_PADRAO.md, que não vão no pacote, saem dessas duas buscas; para desfazer, reverta 59816f73 e 71be0be7
- Apagar papel, e código posto e tirado no mesmo push, rodam a bateria inteira: na dúvida, testa; para desfazer, aceite o estado D em papel_neutro
- Roberto autorizou em 2026-12-28 rodar o teste final sem a proteção do rm no PATH, só nesse comando, por causa do test_python_resolver.Limpeza

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
