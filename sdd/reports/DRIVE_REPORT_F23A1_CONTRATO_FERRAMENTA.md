# DRIVE_REPORT: F23A1_CONTRATO_FERRAMENTA

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 2 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_F23A1_CONTRATO_FERRAMENTA.md` |
| Commit inicial | `77de40ef37b9` |
| Teste final | `T=$(mktemp -d) && git archive HEAD \| tar -x -C $T && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $T && cd $T && SDD_TEST_BASH=/bin/bash /usr/bin/python3 -B -m unittest discover -s tests -p 'test_*.py'` |

Rodadas vermelhas: 2 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `d199dcb6003c` | 2 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r1.log` |
| 2 | 2 | `b500d3f3a4a0` | 0 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r2.log` |
| 3 | 2 | `864f179e2d83` | -15 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r3.log` |
| 5 | 2 | `40c4c2366f4b` | 2 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r5.log` |
| 6 | 3 | `fc1022c84b2c` | -15 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r6.log` |
| 7 | 3 | `5ab9890a3006` | 0 | `sdd/reports/evidence/F23A1_CONTRATO_FERRAMENTA/DRIVE-gate-r7.log` |

## Commits desde o início

- c690bc9 F23A1: BUILD_REPORT, custo e evidência do gate final
- 666f76d F23A1: logs das sabotagens sobre o código final
- 37a2ca6 F23A1: evidência dos ATs regerada sobre o código final
- 5ab9890 F23A1: consertos da revisão de conferência (separadores, # repetido entre prompt e ferramenta, quantificador em linha extra, molde) e ledger da rodada 4
- fc1022c F23A1: tira dois .pyc que entraram por engano no commit dos consertos da 2ª rodada
- 40c4c23 F23A1: consertos da 3ª rodada de revisão (traço em marcação, número negativo, N.A. na irreversível, molde nos campos condicionais) e ledger
- 1c44fe9 F23A1: ledger da rodada 2 da revisão
- 77d00cc F23A1: consertos da 2ª rodada de revisão (traço não é validação, nome vazio, toda ferramenta entra, exemplo com n/a, checklist web)
- 864f179 F23A1: ledger da revisão (rodada 1) e a pasta da revisão externa
- b9acacd F23A1: consertos da revisão externa (número repetido, lista só de separadores, chaves concretas, contagem sem coluna Tipo)
- eca9ab6 F23A1: sabotagens (AT-003, AT-004, AT-009) e evidência do AT-008
- 3d8daca F23A1: evidência por AT (log atual e antes da frente)
- b500d3f F23A1: consertos do 1º teste final (linhas do modo web, meses das versões, teste sem .git)
- d199dcb F23A1: parêntese a mais no gate web
- 047e634 F23A1: pins de versão dos testes e a confirmação é do código também no gate web
- c5683bf F23A1: MANIFEST declara tests/test_f23a1_ferramenta.py
- fb4afbe F23A1: teste de texto do contrato de ferramenta, com mutante por frase
- 536db0a F23A1: llm-in-code em pt-BR explica a linha Tipo=ferramenta, com exemplo e o roteador do Build
- 58e2bdf F23A1: llm-in-code explica a linha Tipo=ferramenta, com exemplo e o roteador do Build
- 7848c00 F23A1: safety_and_effects do loop-builder aponta para a linha Tipo=ferramenta; sdd-loop-builder v1.0.3
- 0bfd18d F23A1: S20 do catálogo aponta para a linha Tipo=ferramenta; sdd-seguranca v1.7.1
- 2a66e2c F23A1: MODO_WEB do sdd-build v2.19.0 com a linha tool no gate de prompts
- dad62a5 F23A1: llm-prompt-gate do modo web ganha a seção tool
- 8e29eb0 F23A1: sdd-build v2.19.0 roteia o Tipo ferramenta e exige os testes do contrato
- e4e2a96 F23A1: MODO_WEB do sdd-design v2.13.0 com a linha tool do inventário
- f51d9fe F23A1: DESIGN v1.2, frases do gate web em português
- 586df57 F23A1: llm-prompts do modo web ganha o Tipo tool e o contrato da ferramenta
- 7b03a8b F23A1: sdd-design v2.13.0 roteia o Tipo ferramenta no passo 5.5
- 869674f F23A1: sdd-prompt-builder v2.3.0 aponta a regra <tools> do contrato de ferramenta
- d43fee9 F23A1: integração do prompt-builder roteia o Tipo ferramenta
- 87a996b F23A1: regra <tools> do prompt-builder ganha o contrato da descrição da ferramenta
- 57538be F23A1: DESIGN_TEMPLATE lista o Tipo ferramenta e o bloco do contrato
- e551221 F23A1: testes do contrato de ferramenta no design-lint (classe Ferramentas)
- 1480663 F23A1: design-lint confere o contrato de cada linha ferramenta
- 655c6c1 F23A1: molde do inventário ganha o Tipo ferramenta e o bloco do contrato
- f1012da F23A1: Advisor Ledger da revisão D1

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

Nada.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
