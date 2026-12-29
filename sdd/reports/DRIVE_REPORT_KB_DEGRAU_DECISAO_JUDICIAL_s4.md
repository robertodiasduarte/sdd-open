# DRIVE_REPORT: KB_DEGRAU_DECISAO_JUDICIAL_s4

O teste final passou e os relatórios estão prontos. Nada foi publicado. Rodadas vermelhas: 0 de 3.

| Campo | Valor |
|---|---|
| Motivo | gate-verde |
| DEFINE | `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md` |
| Commit inicial | `de5d86020bca` |
| Teste final | `for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14; do grep -qE 'def test_f93s4_at0'$n'_' tests/test_f93_bases_s4.py \|\| { echo sem teste: AT-0$n; exit 1; }; done && M=$(git merge-base HEAD origin/main) && git diff --quiet $M -- scripts/motor_revisao.py .agents/skills/sdd-kb sdd/kb/nbc-agronegocio sdd/kb/nbc-ativos sdd/kb/nbc-entidades-sem-fins-lucrativos && N=0 && for b in sdd/kb/*/; do python3 -B .agents/skills/sdd-kb/scripts/validate_kb.py $b \|\| exit 1; N=$((N+1)); done && [ $N = 11 ] && python3 -B .agents/skills/sdd-nbc-review/scripts/nbc_review.py semente . --conferir && python3 -B .agents/skills/sdd-rtc-review/scripts/rtc_review.py semente . --conferir && python3 -B scripts/nbc_cfc.py vigencias . && for t in test_f93_bases_s4 test_f93_trazer_ficha test_f79_nbc_review test_f79_nbc_s2 test_f87_rtc_bases test_f87_rtc_review test_f87_rtc_s4; do python3 -B -m unittest discover -s tests -p $t.py \|\| exit 1; done && python3 scripts/check-versions.py --base v2.75.0` |

Rodadas vermelhas: 0 de 3.

## Testes finais

| # | Rodada | Commit | Exit | Log |
|---|---|---|---|---|
| 1 | 1 | `d6725e894254` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/DRIVE-gate-r1.log` |
| 2 | 1 | `7e452e3c66cd` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/DRIVE-gate-r2.log` |
| 3 | 1 | `1167460b5947` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/DRIVE-gate-r3.log` |
| 4 | 1 | `f6e41f1c1b89` | 0 | `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s4/DRIVE-gate-r4.log` |

## Commits desde o início

- efa34d1d docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): relatório da construção, avaliação PASS e provas dos 14 critérios
- 2394ae10 docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): rodada 4 da revisão externa, sem achado grave
- f6e41f1c fix(KB_DEGRAU_DECISAO_JUDICIAL_s4): comparativo em texto na NBC TG 52 (R7) e exceção da entidade de investimento na dispensa (R9)
- 1167460b fix(KB_DEGRAU_DECISAO_JUDICIAL_s4): dispensa de consolidar completa (R9) e teste das três regras NBC corrigidas
- f9d7654a docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): rodada 2 da revisão externa, sem achado grave aberto
- 7e452e3c fix(KB_DEGRAU_DECISAO_JUDICIAL_s4): testes das bases rodam no Python 3.9 e protegem as capturas para sempre
- d6725e89 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): test_f93_bases_s4.py declarado no pacote
- 968cc46f feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): sdd-rtc-review 1.4.0 com a semente das 2 bases RTC, 96 regras
- 9d345de6 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): sdd-nbc-review 1.4.0 com a semente das 9 bases NBC, 382 regras
- 79d40d04 docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): robô do CFC sem aviso sobre as bases novas
- 6c29ae57 docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): as 2 conferências das regras contra o texto oficial (AT-006 e AT-014)
- f34b86de docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): motivo exato no histórico da base nbc-pequenas-e-micro
- 8614eb0a feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-pequenas-e-micro com a Orientação CFC 1 como orientação oficial
- de6ba830 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-demonstracoes-contabeis com a Orientação CFC 1 como orientação oficial
- 490a8410 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-receitas-e-passivos com a NBC TG 12 relida no CFC
- 2fe25185 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-grupos-e-investimentos com a dispensa e a exceção completas (R9 e R10)
- 3285981a feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-instrumentos-financeiros com a nota dos contratos de energia (R8 e R11)
- 18419839 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base nbc-quadro-geral com a NBC TG 52 (R6 e R7)
- fa81dfd2 feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base rtc-legislacao com os prazos da opção do Simples e a notícia da AGU (R5)
- 8a5da9c4 docs(KB_DEGRAU_DECISAO_JUDICIAL_s4): DEFINE lista os três apoios da regra do leiaute da NFS-e
- ff18ec7b feat(KB_DEGRAU_DECISAO_JUDICIAL_s4): base rtc-documentos-fiscais sem regra confirmada apoiada só em notícia (R1 a R4)
- d9a5f9ca test(KB_DEGRAU_DECISAO_JUDICIAL_s4): soma de 64 caracteres aceita no log.md da semente NBC
- 68aef470 test(KB_DEGRAU_DECISAO_JUDICIAL_s4): 29 testes das bases RTC e NBC (AT-001 a AT-014)

## Teste final alterado

Nenhuma troca.

## Decidi sozinho

- A linha NFSE-PAG-DOCATUAL foi relida na versão de 24/12/2026, porque é a fonte da R2; os valores antigos ficam no log. Para desfazer: voltar a linha e a data do catálogo.
- A frase de alcance da R4 vale só para o optante do Simples que não escolheu o regime regular de IBS e CBS, como pede a norma; a frase aprovada dizia Simples. Para desfazer: editar a regra NFE-UB12-10-PRODUCAO-SEM-REJEICAO.
- Apoios e localizadores de R2, R6, R7 e R8 completados conforme a conferência no texto oficial. Para desfazer: reverter os campos apoio e fonte.
- As duas regras da NBC TG 52 se citam por código, sem link, porque o link reprovava a base de quem trouxesse só uma. Para desfazer: repor o link.
- A trava de números longos aceita soma de 64 caracteres também no log.md. Para desfazer: retirar a exceção de tests/test_f79_nbc_review.py.
- Corrigido o motivo da OTCFC1 no histórico da base nbc-pequenas-e-micro: nenhuma regra dessa base se apoia nela.
- A R9 diz também que demonstrações consolidadas em IFRS servem (item 4C) e que o item 4D só fala em consolidadas, porque sem isso a opção do valor justo pareceria pacífica. Para desfazer: retirar as duas frases e refazer a conferência.
- Limite da revisão externa: o Roberto liberou a 4ª rodada em 2026-12-29, depois das correções de R7 e R9.

Nada foi publicado: publicar é decisão da pessoa, pela sdd-release.
