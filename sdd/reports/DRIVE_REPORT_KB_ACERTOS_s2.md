# DRIVE_REPORT: KB_ACERTOS_s2

Execução em andamento. Nada foi publicado. Rodadas vermelhas: 1 de 3.

| Campo | Valor |
|---|---|
| Motivo | em andamento |
| DEFINE | `sdd/features/DEFINE_KB_ACERTOS_s2.md` |
| Commit inicial | `9d81fe84d7a4` |
| Teste final | `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py \|\| { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b \|\| exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter \| xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0` |

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `0432d6579438` | 2 | `sdd/reports/evidence/KB_ACERTOS_s2/DRIVE-gate-r1.log` |

## Commits desde o início

- eef56803 test(F107 s2): teste espelho do Starter acompanha o exemplo da sdd-kb 2.6.0; Define 1.2 com o arquivo liberado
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
- be94d144 docs(sdd): Design dos acertos da sdd-kb, com o anexo ensaiado (F107 s2)

## Teste final alterado

- de `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0` para `for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0`, aceito em 2026-12-31; agora: cmd: for n in 001 002 003 004 005 006 007 008 009 010; do grep -qE 'def test_f107s2_at'$n'_' tests/test_f107_kb_s2.py || { echo sem teste: AT-$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py scripts/starter sdd/precos ':(exclude)scripts/starter/raiz/tests/test_sdd_kb_normativo.py' && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py --autoteste && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py && python3 -B sdd/reports/evidence/KB_ACERTOS_s2/casos/conferir.py --autoteste && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b || exit 1; done && bash .agents/skills/sdd-kb/scripts/gate.sh && echo test_f107_kb_s2 test_sdd_kb_normativo test_sdd_kb_pesquisar test_sdd_kb test_f32_kb_wiki test_kb_dominios test_gerar_starter | xargs -n 1 -P 3 sh -c 'python3 -B -m unittest discover -s tests -p $0.py' && python3 scripts/check-versions.py --base v2.78.0

## Decidi sozinho

Nada.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
