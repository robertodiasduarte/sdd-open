# Ledger da revisão — KB_ACERTOS_s2

Revisão do DESIGN (rodada D1): revisor codex (gpt-6.1-sol), que não trouxe achado; auditor openrouter:deepseek/deepseek-v4-flash, que trouxe N1 a N3.
Os três foram conferidos no protótipo e rebatidos com a prova na linha.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | a leitura para trás para na primeira palavra que não nomeia ato nem liga ao número (Decision 2): "No processo citado, a ementa traz o contribuinte X", "Acórdão. Ementa: o recorrente João," e "O acórdão tratou do processo administrativo. O autor", seguidos de um CPF, avisam os três; os casos de `AVISA` em `tests/test_f107_kb_s2.py` cobrem isso. Número de processo no texto também cala, por decisão do Roberto (DEFINE, item 5) | nao | EXTERNAL_REVIEW_20261230-181305 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D1 | a F93 está encerrada, e o `conferir.py` dela só confere a pasta `final/`, refeita nesta fatia com a data nova; a Decision 3 declara a mudança, de uma constante; quem refizer de novo muda a data junto, como o selo dos textos já exige | nao | EXTERNAL_REVIEW_20261230-181305 | — |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=D1 | o Verify Gate roda `test_f107_kb_s2`, e `test_f107s2_at010_bases_com_a_mesma_saida` compara a saída inteira dos dois validadores, base por base, e exige 0 avisos novos | nao | EXTERNAL_REVIEW_20261230-181305 | — |

revisor2: dispensado rodada=D1 — sem superfície de risco
concluída: rodada=D1 design_sha256=3bd10276126272fb9399cec858f4b261bb1df42e7fb49f5c2225398dacc67391 EXTERNAL_REVIEW_20261230-181305
