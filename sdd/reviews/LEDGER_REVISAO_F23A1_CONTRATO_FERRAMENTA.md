# Ledger da revisão — F23A1_CONTRATO_FERRAMENTA

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN, rodada D1 (`EXTERNAL_REVIEW_20261206-153058`, `--paths` DEFINE + DESIGN): revisor codex (assinatura), auditor
OpenRouter US$ 0,0008. Um achado HIGH (R1), confirmado pelo auditor, mas de escopo: a revisão exigiu a implementação, que é a fase Build.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | o diff era só DEFINE e DESIGN por desenho; o lint, as skills e os testes entram na fase Build (File Manifest, linhas 1 a 19) e serão revisados nas rodadas de código | nao | EXTERNAL_REVIEW_20261206-153058 |
| R1@codex | HIGH | APLICADA | rodada=1 | linha ferramenta com # repetido sumia no dicionário; agora é falta (teste: tests/test_design_lint.py::Ferramentas::test_duas_linhas_ferramenta_com_o_mesmo_numero) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R2@codex | MED | APLICADA | rodada=1 | lista só de separadores passava sem item; agora é falta do campo (teste: tests/test_design_lint.py::Ferramentas::test_lista_so_de_separadores_nao_vale) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R3@codex | MED | APLICADA | rodada=1 | `{10,11}` e JSON preenchido eram lidos como molde; a ferramenta tem molde próprio que só pega chave sem aspas, dois-pontos nem quantificador (teste: tests/test_design_lint.py::Ferramentas::test_validacao_com_chaves_concretas_vale) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R1@claude | MED | APLICADA | rodada=1 | sem a coluna Tipo, n_prompt ficava 0 e criava falta de contagem que o lint de antes não dava; n_prompt começa em n_linhas (teste: tests/test_design_lint.py::Ferramentas::test_inventario_antigo_sem_coluna_tipo_nao_ganha_falta_de_contagem) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R2@claude | MED | APLICADA | rodada=1 | o teste dos DESIGNs existentes só procurava mensagem de ferramenta; agora compara exit e saída com o design-lint do commit e33e5a0 (teste: tests/test_design_lint.py::Ferramentas::test_designs_de_features_saem_como_saiam_antes_da_frente) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R3@claude | MED | APLICADA | rodada=1 | mesmo defeito do R3@codex, conserto e teste os mesmos (teste: tests/test_design_lint.py::Ferramentas::test_validacao_com_chaves_concretas_vale) | nao | EXTERNAL_REVIEW_20261206-174358 |
| R4@claude | LOW | APLICADA | rodada=1 | bloco #### Ferramenta repetido não era conferido; agora é falta, junto com a linha repetida (teste: tests/test_design_lint.py::Ferramentas::test_dois_blocos_com_o_mesmo_numero) | nao | EXTERNAL_REVIEW_20261206-174358 |
| N1 | HIGH | APLICADA | rodada=1 | mesmo defeito do R1@claude; sem a coluna Tipo o exit já era 1, então a falta nova era só mensagem enganosa (teste: tests/test_design_lint.py::Ferramentas::test_inventario_antigo_sem_coluna_tipo_nao_ganha_falta_de_contagem) | nao | EXTERNAL_REVIEW_20261206-174358 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | o DESIGN F23A1 (linha 283) decide que `nenhum` vale em qualquer caixa, com ou sem texto depois; o texto depois explica e não esconde argumento | nao | EXTERNAL_REVIEW_20261206-174358 |
| N3 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | mesma decisão do N2; o teste test_argumentos_nenhum_passa guarda a decisão do DESIGN, não é erro de teste | nao | EXTERNAL_REVIEW_20261206-174358 |

revisor2: dispensado rodada=D1 — sem superfície de risco
