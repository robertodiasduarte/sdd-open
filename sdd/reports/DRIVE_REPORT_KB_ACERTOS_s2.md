# DRIVE_REPORT: KB_ACERTOS_s2

A construção parou e precisa de você. Nada foi publicado. Rodadas vermelhas: 1 de 3.

| Campo | Valor |
|---|---|
| Motivo | bloqueio-humano |
| DEFINE | `sdd/features/DEFINE_KB_ACERTOS_s2.md` |
| Commit inicial | `9d81fe84d7a4` |
| Teste final | `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py \|\| { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b \|\| exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter \| xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0` |

o avaliador reprovou também no 3º ciclo, por abreviaturas de número; falta a decisão de corrigir e conferir de novo

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `0432d6579438` | 2 | `sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r1.log` |
| 2 | 2 | `4b72e95f316f` | 0 | `sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r2.log` |
| 3 | 2 | `10d75158407c` | 0 | `sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r3.log` |
| 4 | 2 | `63cc0ad915bf` | 0 | `sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r4.log` |

## Commits desde o início

- 7455fa89 test(F107 s2): provas, 14 sabotagens e teste final sobre o conserto do ciclo 2
- 63cc0ad9 fix(sdd-kb): SC e MS como estados não calam o aviso de CPF; mais nomes de processo e limite escrito (F107 s2)
- 1f91b637 docs(sdd): avaliação do ciclo 2 e construção bloqueada à espera de decisão (F107 s2)
- 76fa03ab test(F107 s2): provas, 13 sabotagens e teste final sobre o código corrigido
- 10d75158 docs(sdd): avaliação do ciclo 1 e registros atualizados (F107 s2)
- 6aaf97f4 fix(sdd-kb): número de processo com qualquer palavra antes do "nº", e endereço sem https:, não geram aviso de CPF (F107 s2)
- 048f62a7 docs(F107 s2): log do teste final sem pasta temporária da máquina
- 113931ec test(F107 s2): provas, sabotagens e teste final sobre o código junto com a main; rodada 4 da revisão
- 4b72e95f Merge remote-tracking branch 'origin/main' into kb-acertos
- eef56803 test(F107 s2): teste espelho do Starter acompanha o exemplo da sdd-kb 2.6.0; Define 1.2 com o arquivo liberado
- 70626008 fix(sdd-prompt-builder): 2.3.3, porque a cópia do starter mudou uma frase do molde e a versão não tinha subido
- c240a90a docs(sdd): rodada 3 da revisão do código (F107 s2)
- e3c5c283 fix(sdd-kb): aviso de CPF não repete o número do nome da ficha nem se cala quando o id é o CPF (F107 s2)
- 0432d657 test(F107 s2): teto de 20 páginas e recusa da oferta provados com 6 execuções
- df9aabd4 test(F107 s2): 18 execuções do Pesquisar refeitas sobre o texto da 2.6.0
- 7b4d6c96 docs(sdd): rodada 2 da revisão do código (F107 s2)
- c08fbe84 fix(sdd-kb): fim de frase depois de número, "n.º" e endereço em maiúsculas no aviso de CPF (F107 s2)
- aa543100 docs(sdd): rodada 1 da revisão do código (F107 s2)
- 26b35852 fix(sdd-kb): aviso de CPF lê o contexto inteiro e cala em endereço; testes no Python 3.9 (F107 s2)
- 1ec7b371 chore(manifest): teste dos acertos da sdd-kb entra no pacote (F107 s2)
- f2ae090d feat(sdd-kb): sdd-kb 2.6.0 — exemplo de NF-e conforme a nota técnica, artigos oficiais e aviso de CPF sem pontuação (F107 s2)
- d93b25b3 test(sdd-kb): fontes oficiais lidas, bancada e conferidor das execuções (F107 s2)
- 57e09c25 test(sdd-kb): módulo da wiki espera a versão 2.6.0, vermelho até a skill mudar (F107 s2)
- 398def41 test(sdd-kb): módulo normativo espera as datas, as fontes e o aviso novos, vermelho até a skill mudar (F107 s2)
- 994abd04 test(sdd-kb): 19 testes dos acertos da sdd-kb, vermelhos até a skill mudar (F107 s2)
- cc60d26b docs(sdd): revisão do Design dos acertos da sdd-kb (F107 s2)
- 62ec614e roadmap: editar F103
- 1a8b24b5 Merge remote-tracking branch 'origin/main' into kb-irpf
- 06b57afe docs(SDD_IRPF): ficha, custo e colheita da s3 (F103 s3)
- be94d144 docs(sdd): Design dos acertos da sdd-kb, com o anexo ensaiado (F107 s2)
- 58566f54 docs(SDD_EVAL_REVIEW): ficha, custo e colheita (F106 s2)
- 23f4f210 docs(SDD_EVAL_REVIEW_s2): a lição sobre o filtro de teste vai para uma seção que existe (F106 s2)
- ddeae3e9 docs(SDD_EVAL_REVIEW): registro da publicação da s2, com a revisão e as varreduras finais (F106 s2)
- 2ed08b6d Merge remote-tracking branch 'origin/main' into sdd-eval-review
- 2ee40bd2 release(SDD_EVAL_REVIEW): s2 — 40 casos e a recomendação do revisor (F106 s2)
- 8553261b fix(SDD_EVAL_REVIEW): sem nenhuma folha, o placar também diz qual arquivo falta (F106 s2)
- e4603644 test(SDD_EVAL_REVIEW): a regra contra uma conta feita à parte, e AT-004 e AT-006 pela linha de comando (F106 s2)
- 64cade65 docs(SDD_EVAL_REVIEW): BUILD_REPORT e placar da medida dos 3 modelos (F106 s2)
- 0c2fb9f7 Merge remote-tracking branch 'origin/main' into sdd-eval-review
- 60055eef docs(SDD_EVAL_REVIEW): evidências, sabotagens e Verify Gate da s2 (F106 s2)
- d8368596 docs(SDD_EVAL_REVIEW): frase do DEFINE que casava com um CNPJ de letras (F106 s2)
- e1675118 docs(SDD_EVAL_REVIEW): rodada 2 da revisão do código, sem achados (F106 s2)
- f6d00693 fix(SDD_EVAL_REVIEW): a folha só vale na leitura dela, e a regra aparece sem recomendação (F106 s2)
- 2f8c53f6 docs(SDD_EVAL_REVIEW): sabotagem do AT-005 no trecho atual (F106 s2)
- 239602f3 feat(SDD_EVAL_REVIEW): 40 casos, folha em partes, teto por modelo e recomendação do revisor (F106 s2)
- fac7f3a7 docs(SDD_EVAL_REVIEW): Design da s2 1.3 e registro da revisão (F106 s2)
- 1f83738c docs(SDD_EVAL_REVIEW): Design da s2 1.2, dúvida de custo testada nos extremos (F106 s2)
- 7ffbac58 docs(SDD_EVAL_REVIEW): Design da s2 1.1, custo empatado segue o desempate (F106 s2)
- 141ddda3 docs(SDD_EVAL_REVIEW): Design da s2 (F106 s2)
- 1e44cbde docs(SDD_EVAL_REVIEW): Define da s2, 40 casos e recomendação do revisor (F106 s2)

## Teste final alterado

- de `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0` para `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0`, aceito em 2026-12-31; agora: cmd: for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0

## Decidi sozinho

Nada.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
