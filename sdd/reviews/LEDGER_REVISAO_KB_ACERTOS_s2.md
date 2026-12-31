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

Revisão do código (passo 5c), feita antes das 24 execuções para que uma correção de texto não as invalidasse: revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash, que concordou com os três. Consertos com os testes da classe `RevisaoExterna1`, vermelhos no código antigo (`sdd/reports/evidence/KB_ACERTOS_s2/REVISAO-1.antes.log`). A leitura nova do aviso foi comparada com a antiga em 60 mil textos sorteados: só difere no número dentro de endereço, que é o R3.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_r1_sem_recurso_do_python_310` · os testes gravam por `write_bytes`; o módulo roda no Python 3.9.6 | nao | EXTERNAL_REVIEW_20261230-182200 | — |
| R2 | MED | APLICADA | rodada=1 | teste: `test_r2_contexto_longe_do_numero` · uma passada só pelo texto, sem janela de 200 caracteres | nao | EXTERNAL_REVIEW_20261230-182200 | — |
| R3 | MED | APLICADA | rodada=1 | teste: `test_r3_cpf_no_endereco_nao_avisa` · endereço de página vence o rótulo "CPF" | nao | EXTERNAL_REVIEW_20261230-182200 | — |

revisor2: dispensado rodada=1 — sem superfície de risco

Rodada 2, mesmo revisor e auditor. O auditor discordou dos três; conferidos no código, os três existem: `"º".isalpha()` é verdadeiro no Python, e o fim de frase e o `HTTPS://` foram reproduzidos. Consertos com os testes da classe `RevisaoExterna2`, vermelhos antes (`sdd/reports/evidence/KB_ACERTOS_s2/REVISAO-2.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | teste: `test_r1_ponto_final_depois_do_numero_do_processo` · o ponto final saiu do pedaço numérico | nao | EXTERNAL_REVIEW_20261230-182554 | — |
| R2 | LOW | APLICADA | rodada=2 | teste: `test_r2_abreviaturas_de_numero` · "º" isolado não encerra o contexto | nao | EXTERNAL_REVIEW_20261230-182554 | — |
| R3 | LOW | APLICADA | rodada=2 | teste: `test_r3_endereco_em_maiusculas` · endereço sem distinguir maiúsculas | nao | EXTERNAL_REVIEW_20261230-182554 | — |

revisor2: dispensado rodada=2 — sem superfície de risco

Rodada 3, mesmo revisor e auditor, sobre o código com as 24 execuções prontas. Consertos com os testes da classe `RevisaoExterna3`, vermelhos antes (`sdd/reports/evidence/KB_ACERTOS_s2/REVISAO-3.antes.log`).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=3 | teste: `test_r1_numero_no_nome_nunca_sai_no_aviso` · o aviso esconde do nome da ficha todo número de 11 dígitos ou mais, mesmo dentro de um código | nao | EXTERNAL_REVIEW_20261230-183948 | — |
| R2 | MED | APLICADA | rodada=3 | teste: `test_r2_id_igual_ao_numero_nao_esconde_o_cpf` · o id repetido no corpo só cala quando não vem logo depois de "CPF" | nao | EXTERNAL_REVIEW_20261230-183948 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | campo com recuo não chega ao aviso: a leitura da ficha já reprova, com "indented key 'ato' without a parent key" (`parse_frontmatter`, em `kb_normativo.py`) | nao | EXTERNAL_REVIEW_20261230-183948 | — |

revisor2: dispensado rodada=3 — sem superfície de risco

Rodada 4, uma a mais que o limite de 3, autorizada por Roberto Dias Duarte em 2026-12-31 para que os consertos da rodada 3 também fossem lidos. Mesmo revisor e auditor, sobre o código final já junto com a main. 0 graves e 1 médio, em que os dois concordaram. O avaliador achou o mesmo defeito, mais amplo (`sdd/reviews/AVALIACAO_KB_ACERTOS_s2_20261231-0919.md`, A2), e os dois foram corrigidos juntos, com os testes da classe `Avaliador1`.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=4 | teste: `test_a2_endereco_sem_https` · endereço sem `https:` também cala o aviso | nao | EXTERNAL_REVIEW_20261231-084538 | — |

revisor2: dispensado rodada=4 — sem superfície de risco

Rodada 5, autorizada por Roberto Dias Duarte em 2026-12-31: a primeira sobre o diff inteiro da frente (22 arquivos), com o código final já junto com a main. O revisor não achou nada. O auditor abriu 1 achado, marcado como grave, e a execução mostra que ele não procede: a proteção existe desde antes desta fatia e não aparece no diff porque a fatia não mexeu nela.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | `.agents/skills/sdd-kb/scripts/validate_kb.py:455` · teste: `test_pending_inside_fenced_block_is_not_pending` · o `--strict` já ignora a frase em bloco de código e entre crases, e a recusa no texto corrido (`sdd/reports/evidence/KB_ACERTOS_s2/REVISAO-5-N1.log`) | nao | EXTERNAL_REVIEW_20261231-100836 | — |

revisor2: dispensado rodada=5 — sem superfície de risco
