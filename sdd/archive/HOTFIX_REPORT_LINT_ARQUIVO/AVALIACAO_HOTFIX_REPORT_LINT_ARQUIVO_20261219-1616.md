<<<AVALIACAO
FEATURE: HOTFIX_REPORT_LINT_ARQUIVO · modo: veredito · ciclo: 1
veredito: PASS

Como provei: rodei o `sdd/bin/report-lint.py` da branch e o de `origin/main` (copiado com `git show` para o scratchpad, servindo de linha de base) sobre 16 cenários montados por mim, cada um num repositório git novo em /private/tmp/claude-501/s/910939617439/scratchpad/aval/sb. O script é /private/tmp/claude-501/s/910939617439/scratchpad/aval/probe.sh. Rodei também o lint sobre as features reais arquivadas, os testes `test_*report_lint*.py` e as partes do Verify Gate que não são a suíte inteira. Os logs ficaram em sdd/reports/evidence/HOTFIX_REPORT_LINT_ARQUIVO/AVAL-*.log.

| AT | sonda | esperado | observado | resultado |
|----|-------|----------|-----------|-----------|
| AT-001 | AVAL-sondas-fixture.log, cenários A1 e A1b. A1: a avaliação `AVALIACAO_FOO_*` está só em `sdd/archive/FOO/`, citada como `sdd/reviews/…` na tabela e no veredito. A1b: a fatia `FOO_S2`, com a avaliação em `sdd/archive/FOO/`. Bordas: A1c (avaliação arquivada vazia) e A1d (avaliação arquivada ignorada pelo git) | exit 0; as bordas continuam reprovando | A1 e A1b saem 0 (VERDE). O lint do main sai 1 nos dois (AVAL-sondas-fixture-baseline-main.log). A1c sai 1 com "está vazio"; A1d sai 1 com "o git o IGNORA" | PASS |
| AT-002 | Cenários A2a–A2f. A2a: DEFINE `manual-ux` só no arquivo, com recibo. A2b: DEFINE `test` arquivado, com recibo. A2c: DEFINE base arquivado para a fatia `FOO_S3`. A2d: ATs do DEFINE arquivado, com `Antes=N.A.` num AT de gate test. A2f: DESIGN arquivado que toca 2 camadas, com `avaliador: N.A.` | o kind, os ATs e as camadas lidos do arquivo | A2a sai 0. A2b e A2c saem 1 com "recibo humano só vale em gate manual-ux (kind=test)". A2d sai 1 com `[vermelho antes] N.A. não vale`. A2f sai 1 com "N.A. não vale … toca 2 camadas (app, tests)". O main sai 0 em A2b, A2c, A2d e A2f, porque não lê nada do arquivo | PASS |
| AT-003 | Cenários A3, A3b, A3c e A2e. A3: a avaliação de FOO só em `sdd/archive/OUTRA/`. A3b: a avaliação em `sdd/archive/FOOBAR/` (prefixo parecido). A3c: o DEFINE de FOO em `archive/OUTRA`, com recibo. A2e: o DEFINE em `archive/OUTRA`, com `Antes=N.A.`. A2g é o controle do DESIGN alheio | ignora a pasta alheia: `[avaliação ausente]` com a mensagem mandando gravar em `sdd/reviews/`; recibo com o aviso de "sem DEFINE localizável" | A3 e A3b saem 1 com `[avaliação ausente] … em sdd/reviews/` e "→ rode o avaliador e grave `sdd/reviews/AVALIACAO_FOO_…`". A3c sai 0 com o aviso "recibo aceito sem DEFINE_FOO.md localizável". A2e sai 0 com o aviso "sem `sdd/features/DEFINE_FOO.md`". A2g sai 0 com o aviso "DESIGN_FOO.md não encontrado" | PASS |
| AT-004 | AVAL-at004.log: `report-lint.py sdd/archive/<F>/BUILD_REPORT_<F>.md` nas 3 features. A linha de base com o lint do main está em AVAL-at004-baseline-main.log | exit 0 nas 3 | UPGRADE_PROJETO_ATRASADO, AVISO_ASSINATURA_CODIGO_FONTE e CHAVE_SEM_ECO_E_TESTES_DE_DATA saem 0 (VERDE). Com o lint do main, as 3 saem 1 | PASS |
| AT-005 | Cenários A5 e A5b. A5: sem avaliação em pasta nenhuma. A5b: avaliação viva em `sdd/reviews`. AVAL-testes-report-lint.log: `unittest discover -p 'test_*report_lint*.py' -v`. AVAL-varredura-arquivo.log: os 40 BUILD_REPORT do arquivo, lint novo contra lint do main | A5 sai 1; A5b sai 0; os testes passam; nenhum relatório passa a reprovar | A5 sai 1 com `[avaliação ausente]`. A5b sai 0. Os testes rodam 99 e dão OK, exit 0. Na varredura: 33 relatórios saem 0 nos dois lints, 3 passam de 1 para 0 e 4 saem 1 nos dois (ver a observação abaixo). Não há nenhum que saía 0 e agora sai 1. A suíte inteira não rodou por instrução. O log do build DRIVE-gate-r3.log diz VERDE, mas não executei | PASS (a parte da suíte inteira não verificada) |
| AT-006 | AVAL-at006-raio.log: o laço `grep` do Verify Gate sobre o `## Raio` do DESIGN | as 13 linhas, cada uma com veredito e motivo | 13 de 13 presentes, todas "não quebra", com motivo e linha citada. Exit 0 | PASS |

ACHADOS
1. [processo, precisa ser resolvido antes da release; não é defeito do conserto] O Verify Gate, como está escrito, sai vermelho hoje no termo `check-versions.py --base origin/main`.
   - Reprodução: `cd /Users/robertoduarte/rdd-worktrees/sdd-open-hotfix-report-lint-arquivo && /usr/bin/python3 scripts/check-versions.py --base origin/main`
   - Saída: `FAIL: sdd-kb: a skill mudou desde origin/main e a versão não subiu (2.3.4 -> 2.3.4)`, exit 1 (AVAL-gate-versao-pacote.log).
   - Causa: o origin/main andou depois do último merge na branch. O commit `04ff6b8e docs(sdd-kb): CHANGELOG 2.3.4 …` não está na branch, então a diferença em dois pontos parece "a branch removeu" 2 linhas do `.agents/skills/sdd-kb/CHANGELOG.md`.
   - Contraprova: contra o merge-base `12e017ed`, `check-versions` dá PASS (28 skills) e o `publish-gate` sai GREEN, G1 a G5 (AVAL-gate-versao-pacote-mergebase.log).
   - Conserto: trazer o origin/main para a branch e refazer o gate, como a própria restrição "Paralelo" do DEFINE já pede.

Observação (não é achado; fora do escopo declarado no DEFINE): 4 relatórios de fatia com sufixo `_s<n>` minúsculo saem 1 tanto no lint novo quanto no do main:
- `F36_SEGURANCA_APP/BUILD_REPORT_F36_SEGURANCA_APP_s2.md`
- `F41_CUSTO_DA_FRENTE/BUILD_REPORT_F41_CUSTO_DA_FRENTE_s2.md`, `_s3.md` e `_s4.md`

O motivo é outra regra: a evidência está em `evidence/<base>/` e não em `evidence/<F>_s<n>/`. Não tem relação com o arquivo. O DEFINE já deixa de fora a retirada do sufixo minúsculo. Reprodução: `python3 sdd/bin/report-lint.py sdd/archive/F41_CUSTO_DA_FRENTE/BUILD_REPORT_F41_CUSTO_DA_FRENTE_s2.md`.

Atribuição: o commit `f8ad2092` e o cabeçalho de `tests/test_report_lint_arquivo.py` creditam @pauloferreiracontabil e a issue #50. O crédito no CHANGELOG fica para a release; não verifiquei e não é um AT.

NAO_VERIFICADO: a suíte inteira (`test_*.py`) do AT-005 e do Verify Gate, que não rodei por instrução do ambiente.
>>>

CONTAMINAÇÃO: não
