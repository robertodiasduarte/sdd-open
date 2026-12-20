# Códigos de commit reescritos — SDD_NBC_s2

> Na release (2026-12-20), o histórico local da branch `sdd-nbc-s2`, que nunca tinha ido ao GitHub, foi reescrito por
> decisão do Roberto: a variável `GH_TOKEN` com o valor `token-de-teste` no teste do `publicar` (um token falso, lido só pelo `gh` de
> mentira do PATH) ganhou a dispensa `sdd-seguranca: aceito S11` em cada commit, porque a varredura de segredos olha
> também os commits antigos. O conteúdo final é idêntico. As avaliações e os logs de evidência ficam como vieram e
> citam os códigos velhos; esta tabela liga cada um ao novo. Os relatórios do Build e do drive e o PROGRESS já citam
> os novos.

| Antes | Depois | Commit |
|---|---|---|
| `4790f657` | `4790f657` | F79 s2: brainstorm, define, governança e UX review |
| `689c8b56` | `689c8b56` | F79 s2: design |
| `ba9dd809` | `ba9dd809` | F79 s2: revisão fresca do DESIGN aplicada (R1-R5) |
| `7917a1fc` | `7917a1fc` | F79 s2: manifest em 8 tarefas, teste primeiro |
| `314337c5` | `3339553b` | F79 s2: teste dos 13 ATs, vermelho antes do código |
| `d2355ae5` | `5553ae08` | F79 s2: nbc_cfc.py (conferir, publicar, vigencias, linha-de-base) e nbc_cfc.json |
| `545817bc` | `6676ac1e` | F79 s2: workflow nbc-cfc.yml (conferência mensal, issue do mês) |
| `81d50426` | `cfcb586e` | F79 s2: nbc_review.py (novidades, decidir, jurisdição, fronteira da skill) e semente com histórico |
| `65be24bf` | `7cc49119` | F79 s2: sdd-nbc-review 1.1.0 (etapa 10 Novidades, registro NBC_SEMENTE, linha Jurisdição, fronteira da skill) |
| `b3e7864a` | `2a3fbe37` | F79 s2: design, tarefa 7 inclui a contagem do test_decisoes_lint |
| `932ac620` | `4cfa1f91` | F79 s2: relatório SAF-T regravado por revisor fresco (linha Jurisdição) |
| `b20a503a` | `7316d3ba` | F79 s2: nbc_cfc.py troca a saída dentro do bloco principal (F16W2) |
| `b69047b7` | `13a5f333` | F79 s2: MANIFEST com os arquivos novos e contagem do test_decisoes_lint (52) |
| `76c1bbd0` | `c4d49963` | F79 s2: origem pelo CFC (TG 1000 R1, 1001, 1002, ITG 1000), linha de base real e semente |
| `34888e2c` | `128fe31d` | F79 s2: description da sdd-nbc-review dentro de 1.024 com a marca do starter |
| `a7140155` | `a64c2b83` | F79 s2: avaliação do ciclo 1 (NEEDS_WORK, 5 achados) e DESIGN 1.3 com A1–A5 |
| `a0ad9bae` | `e67834cb` | F79 s2: testes de A1–A5 do avaliador, vermelho antes do código |
| `58ec7819` | `9608c512` | F79 s2: nbc_cfc.py com A1, A2 e A4 do avaliador (ciclo 1) |
| `a424ef7f` | `4fefec0e` | F79 s2: teste do AT-013 com pontuação crua e chave de sigla (fecha a sabotagem do RE_CODIGO) |
| `7a1c38e3` | `00c70152` | F79 s2: nbc_review.py com A3 e A5 do avaliador (ciclo 1) |
| `f237a7bc` | `aa23f53a` | F79 s2: avaliação do ciclo 2 (NEEDS_WORK, 1 achado) e gate r2 verde |
| `fa50d7e2` | `25b99373` | F79 s2: teste do homônimo de país (ACHADO-C2-1), vermelho antes do código |
| `beace3d9` | `124d7ad2` | F79 s2: homônimo de país só na forma de país (A6 do avaliador, ciclo 2) e DESIGN 1.4 |
| `d065b5b9` | `1f275688` | F79 s2: avaliação do ciclo 3 (NEEDS_WORK, 1 achado: limite da lista de países) e gate r3 verde |
| `ec7a5a92` | `74d87197` | F79 s2: BUILD_REPORT; AT-009 com o homônimo residual como risco aceito (DEFINE 1.4, DESIGN 1.5) |
| `42c53614` | `e2d46141` | F79 s2: relatório do piloto, PROGRESS e rastro das fases |
| `299b0855` | `79086202` | Merge origin/main (F87 s1, bases RTC) na sdd-nbc-s2; MANIFEST com as linhas dos dois lados |
| `94cac286` | `387d5dd2` | F79 s2: dispensa S11 no token falso do teste do publicar |
| `79317a0f` | `48a87d89` | F79 s2: rastro da fase de release |
