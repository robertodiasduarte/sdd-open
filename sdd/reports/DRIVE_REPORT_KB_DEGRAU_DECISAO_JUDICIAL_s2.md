# DRIVE_REPORT: KB_DEGRAU_DECISAO_JUDICIAL_s2

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md` |
| Commit inicial | `fb2cd2e1836a` |
| Teste final | `for n in 01 02 03 04 05 06 07 08 09 10 11 12 13; do grep -qE 'def test_f93s2_at0'$n'_' tests/test_sdd_kb_pesquisar.py \|\| { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- sdd/kb scripts/motor_revisao.py .agents/skills/sdd-kb/scripts && T=$(mktemp -d) && git archive v2.73.0 .agents/skills/sdd-kb \| tar -x -C $T && N=0 && for b in sdd/kb/*/; do python3 -B $T/.agents/skills/sdd-kb/scripts/validate_kb.py $b > $T/a 2>&1; A=$?; python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b > $T/b 2>&1; B=$?; [ $A = 0 ] && [ $B = 0 ] && cmp $T/a $T/b \|\| { echo saida mudou: $b; exit 1; }; N=$((N+1)); done && [ $N = 11 ] && python3 -B sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/casos/conferir.py && bash .agents/skills/sdd-kb/scripts/gate.sh && python3 scripts/check-versions.py --base $(git describe --tags --abbrev=0 --match 'v*' origin/main) && P=$(bash scripts/montar-pacote.sh) && PUBLISH_GATE_MODE=ci bash scripts/publish-gate.sh $P && python3 -B scripts/testes-por-modulo.py --paralelo 6 --so test_sdd_kb_pesquisar,test_sdd_kb_normativo,test_sdd_kb,test_f32_kb_wiki,test_kb_dominios,test_f87_rtc_bases,test_gerar_starter,test_f30_starter,test_f26_marca_starter,test_check_versions` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `5b26e7f8a00d` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/DRIVE-gate-r1.log` |
| 2 | 1 | `3c09da044add` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/DRIVE-gate-r2.log` |

## Commits desde o início

- 3c09da04 docs(F93 s2): avaliação em contexto fresco (PASS) e relatório da construção
- a11c3eef test(F93 s2): evidência de antes, depois e sabotagem refeita sobre o texto final
- da8f4d9f test(F93 s2): 18 execuções refeitas sobre o texto final, e a prova do "não sei"
- 506a668d docs(F93 s2): ledger da 2ª rodada da revisão do código
- 75bfb2de fix(F93 s2): "não sei" não grava a linha da pesquisa, e o aviso de segurança dos READMEs diz que a sdd-kb abre páginas
- e8afcdb7 test(F93 s2): evidência de antes, depois e sabotagem dos 13 critérios, e o teste final verde
- 5b26e7f8 test(F93 s2): conferir.py — relê as execuções do modo Pesquisar (AT-011, AT-013)
- 45e712af build(F93 s2): o modo Pesquisar e o teste dele no pacote (MANIFEST.txt)
- 5a119101 test(F93 s2): evals da sdd-kb 2.5.0 — cinco casos do modo Pesquisar
- 77a49cce test(F93 s2): test_f32_kb_wiki passa a exigir a versão 2.5.0 e os cinco modos
- 5993280b docs(F93 s2): entrada 2.5.0 no CHANGELOG da sdd-kb
- d5e7d8d0 feat(F93 s2): sdd-kb 2.5.0 — a oferta da pesquisa e o quinto modo no SKILL.md
- eb8ba07a feat(F93 s2): a linha "Última pesquisa" no molde do índice normativo
- adcc43a0 test(F93 s2): contagem de perguntas das skills, 59 → 61 (os dois exemplos do modo Pesquisar)
- 8cdf477c feat(F93 s2): como-falar com o glossário, o status, a oferta e os exemplos do Pesquisar
- 7a4dec68 feat(F93 s2): kb-protocol fala em cinco modos de manutenção
- de016349 feat(F93 s2): a seção Pesquisar na manutenção e a exceção da regra do log
- 9a1a69a4 feat(F93 s2): modo Pesquisar — as regras, o passo a passo e os sites (pesquisar.md)
- 8b1babdf test(F93 s2): testes do modo Pesquisar (vermelho esperado)

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- Atualizei tests/test_decisoes_lint.py (59 para 61 perguntas), arquivo fora do File Manifest: os dois exemplos novos de como-falar.md trazem uma pergunta cada, e toda frente que acrescenta pergunta atualiza esse número. Para desfazer: reverter o commit da contagem e tirar os exemplos.
- Marquei a tarefa 6 (molde do índice) com o at013 ainda vermelho: a tabela do DESIGN pedia esse teste cedo demais, porque ele também lê o SKILL.md, da tarefa 7. O at013 é conferido na 7 e no teste final. Para desfazer: reabrir a linha no PROGRESS.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
