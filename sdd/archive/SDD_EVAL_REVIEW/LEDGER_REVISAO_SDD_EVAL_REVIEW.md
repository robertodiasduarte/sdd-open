# Ledger da revisão — SDD_EVAL_REVIEW

Revisão do DESIGN (F106 s1): revisor openrouter:openai/gpt-6.1-sol (a conta do codex está sem crédito), auditor
openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN. O auditor concordou com os 3 achados e trouxe 3.
Rodada D2 sobre a versão 1.1: 2 achados, os 2 com o acordo do auditor, que trouxe 4.
Rodada D3 sobre a versão 1.2: 2 achados; o auditor concordou com 1, refutou 1 com evidência e trouxe 1.
Rodada D4 (além do teto de 3, com o OK do mantenedor em 2026-12-29) sobre a versão 1.3: 1 achado, com o acordo do auditor, que trouxe 1.
Pergunta D4, resposta do mantenedor em 2026-12-29: seguir para o código. A versão 1.4 do DESIGN não foi relida; a revisão do código lê o
programa já com as correções da D4 (R1 e N1).
Rodada 1 sobre o código (commit 688e8d80): 3 achados, com o acordo do auditor, que trouxe 1.
Rodada 2 (commit 5654bd09): 2 achados, com o acordo do auditor, que trouxe 2.
Rodada 3 (commit cb71fa33): 2 achados, com o acordo do auditor, que trouxe 1.
Rodada 4 (commit cb96e60b, além do teto de 3, com o OK do mantenedor em 2026-12-29): 2 achados, com o acordo do auditor, que trouxe 1.
Pergunta D4, resposta do mantenedor em 2026-12-29: rodar o piloto já com a correção da rodada 4 e deixar a revisão final para antes da release.
Rodada 5 (a revisão final, em 2026-12-30, sobre a versão que saiu do piloto, com a regra nova de correção): 1 achado médio, com o acordo do
auditor, que trouxe 2 médios; nenhum grave.
Rodada 6 (em 2026-12-30, com o OK do mantenedor, porque o conserto do R1 e o de um teste mudaram o código): 2 achados médios, com o acordo do
auditor, que trouxe 1 marcado como grave, refutado por execução.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decisions 4 e 5 e Recuperação: o livro grava o início e o custo máximo antes do envio; a chamada sem fim conta pelo máximo — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-164149 | sem-recuperacao |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 4 e Configuration: `--chamadas` (120) por modelo e medida, contado pelo livro, com tentativas e retomada — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-164149 | at-sem-cobertura |
| R3 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 6: 5 e 5, e um lado completa o outro até 10 | nao | EXTERNAL_REVIEW_20261229-164149 | contradiz-contexto |
| N1 | HIGH | REBATIDA_ESCOPO | rodada=D1 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:31`: o único usuário é o mantenedor, dono dos dois arquivos, no próprio computador; adulteração por ele não é risco desta ferramenta. O descasamento por engano é recusado: a folha tem de ter os mesmos itens da chave (Decision 6) | nao | EXTERNAL_REVIEW_20261229-164149 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/features/DESIGN_SDD_EVAL_REVIEW.md:142`: o pior caso é de propósito, para o teto valer sempre; num pedido de 100 KB para o gpt-6.1-sol, a entrada pelo máximo é US$ 0,20 de uma reserva de US$ 1,48, e a sobra volta quando a chamada termina | nao | EXTERNAL_REVIEW_20261229-164149 | — |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/bin/adversarial-review.sh:132`: 64 é o código de uso em todos os scripts do pacote, e o motivo vem escrito na saída; ninguém automatiza esta ferramenta | nao | EXTERNAL_REVIEW_20261229-164149 | — |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN Decision 3: título e cada frase da explicação do gabarito, pontuado ou conhecido, reprovam o material — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-164800 | contradiz-contexto |
| R2 | HIGH | APLICADA | rodada=D2 | DESIGN Decision 6 e AT-007 do DEFINE: o provável que cai na amostra leva junto os duvidosos da mesma passada — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-164800 | outro |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:66`: o AT-002 já manda reprovar o caso com mais de um defeito pontuado; o DESIGN não repete o que o critério diz | nao | EXTERNAL_REVIEW_20261229-164800 | — |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DESIGN_SDD_EVAL_REVIEW.md:197`: a chamada com início e sem resposta gravada é repetida na retomada; só o custo da perdida fica contado pelo máximo. Nenhuma passada some | nao | EXTERNAL_REVIEW_20261229-164800 | — |
| N3 | MED | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:72`: o AT-008 já exige a frase quando a concordância é menor que 9 em 10 | nao | EXTERNAL_REVIEW_20261229-164800 | — |
| N4 | MED | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:67`: o AT-003 já exige gravar modelo, tokens, custo e segundos | nao | EXTERNAL_REVIEW_20261229-164800 | — |
| R1 | HIGH | APLICADA | rodada=D3 | DESIGN Decision 3: a explicação procurada é a do defeito pontuado; o conhecido só tem título, arquivo e regiões — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-165715 | contradiz-contexto |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=D3 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:65`: os 12 são do conjunto deste repositório, conferidos pelo teste do AT-001; o programa não fixa o tamanho, e o auditor refutou o achado | nao | EXTERNAL_REVIEW_20261229-165715 | — |
| N1 | MED | APLICADA | rodada=D3 | DESIGN Decision 3: a procura usa o gabarito de todos os casos do conjunto — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-165715 | — |
| R1 | HIGH | APLICADA | rodada=D4 | DESIGN Decision 5: só os erros documentados sem cobrança contam zero; outro 5xx conta pelo máximo — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-170544 | premissa-sem-prova |
| N1 | HIGH | APLICADA | rodada=D4 | DESIGN Decision 4, Rationale: conferir o saldo e gravar a reserva na mesma trava — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261229-170544 | — |
| R1 | HIGH | APLICADA | rodada=1 | a chave guarda as respostas que a folha cobre, e o placar recusa quando chegou outra; teste: test_at008_resposta_que_chega_depois_da_folha_recusa | sim | EXTERNAL_REVIEW_20261229-171420 | — |
| R2 | MED | APLICADA | rodada=1 | `decimal()` só aceita de 0 a 1 milhão e até 50 casas, com precisão 100 também nas threads; teste: test_at011_teto_invalido_nao_chama; só acontecia com um teto que ninguém usa | nao | EXTERNAL_REVIEW_20261229-171420 | — |
| R3 | MED | APLICADA | rodada=1 | coluna Fora do gabarito no placar; teste: test_at008_placar; o número faltava, nenhum saía errado | nao | EXTERNAL_REVIEW_20261229-171420 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `scripts/prova_revisor.py:758`: `respostas()` devolve toda passada de todo caso, com None na que falta, então a contagem de cada caso sempre existe; o teste test_at008_resposta_que_chega_depois_da_folha_recusa pede o placar com casos sem resposta e ele sai | nao | EXTERNAL_REVIEW_20261229-171420 | — |
| R1 | HIGH | APLICADA | rodada=2 | `anota()` fecha a linha cortada antes de gravar a próxima; teste: test_at005_queda_no_meio_conta_a_chamada_perdida (vermelho em 5654bd09) | sim | EXTERNAL_REVIEW_20261229-172130 | — |
| R2 | MED | APLICADA | rodada=2 | a pasta das respostas leva um pedaço do sha256 do nome do modelo; teste: test_at005_modelos_de_nome_parecido_nao_dividem_respostas (vermelho em 5654bd09) | sim | EXTERNAL_REVIEW_20261229-172130 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `scripts/prova_revisor.py:582`: o envio só acontece depois que a linha `inicio` está inteira no disco, então o número perdido numa linha cortada é de uma chamada que nunca saiu; o caso em que um `inicio` enviado sumia era o do R1, já consertado | nao | EXTERNAL_REVIEW_20261229-172130 | — |
| N2 | MED | REBATIDA_ESCOPO | rodada=2 | `sdd/features/DEFINE_SDD_EVAL_REVIEW.md:31`: ferramenta de um mantenedor no próprio computador; medida em disco de rede com duas execuções ao mesmo tempo está fora do uso | nao | EXTERNAL_REVIEW_20261229-172130 | — |
| R1 | HIGH | APLICADA | rodada=3 | o arquivo temporário leva o mesmo nome único da pasta de respostas; teste: test_at005_modelos_de_nome_parecido_ao_mesmo_tempo (vermelho em cb71fa33) | sim | EXTERNAL_REVIEW_20261229-173207 | — |
| R2 | MED | APLICADA | rodada=3 | a checagem do git olha o livro e cada resposta da medida, não só uma sonda; teste: test_at010_medida_liberada_por_excecao_recusa (vermelho em cb71fa33) | sim | EXTERNAL_REVIEW_20261229-173207 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `scripts/prova_revisor.py:680`: o pedido leva o mesmo texto que a procura leu, decodificado do mesmo jeito (`errors="replace"`); o que o modelo recebe é o que foi conferido | nao | EXTERNAL_REVIEW_20261229-173207 | — |
| R1 | HIGH | APLICADA | rodada=4 | o git precisa ignorar a pasta `runs/` inteira, onde exceção não vale; teste: test_at010_medida_liberada_por_excecao_recusa (vermelho em cb96e60b) | sim | EXTERNAL_REVIEW_20261229-174043 | — |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=4 | `sdd/features/DESIGN_SDD_EVAL_REVIEW.md:185`: a mesma passada tenta até 3 vezes na rodada; se cada envio contasse, a 1ª passada já pararia o modelo e as duas regras seriam uma só. A pendência que conta é a da passada; a mensagem dizia "chamadas" e agora diz "passadas" | nao | EXTERNAL_REVIEW_20261229-174043 | — |
| N1 | HIGH | APLICADA | rodada=4 | o mesmo conserto do R1: medida, chave, folha e placar ficam na pasta ignorada; o teste confere que nada de `runs` aparece no `git status` | nao | EXTERNAL_REVIEW_20261229-174043 | — |
| R1 | MED | APLICADA | rodada=5 | o caso limpo é reprovado quando o commit da prova não é o do material; teste: test_at002_limpo_provado_noutro_commit (vermelho em 32663e6d) | sim | EXTERNAL_REVIEW_20261230-094037 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=5 | `scripts/prova_revisor.py:938`: o achado de outro arquivo com `sim` vale como achado do defeito; contá-lo também como fora do gabarito seria contar duas vezes. A divergência não some: baixa a concordância na amostra | nao | EXTERNAL_REVIEW_20261230-094037 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=5 | `scripts/prova_revisor.py:920`: resposta que o programa não entende não vale e não some: o placar sai PARCIAL, com a contagem, e exit 3; folha sem leitor é recusada com o conserto | nao | EXTERNAL_REVIEW_20261230-094037 | — |
| R1 | MED | REBATIDA_ESCOPO | rodada=6 | `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl:1`: a observação é certa, mas nos 10 casos com defeito desta fatia o nome do teste casa com 1 teste só (conferido em 2026-12-30); a trava entra na s2, antes de criar os 28 casos novos, e está anotada no BUILD_REPORT | nao | EXTERNAL_REVIEW_20261230-102508 | — |
| R2 | MED | REBATIDA_ESCOPO | rodada=6 | `sdd/evals/SDD_EVAL_REVIEW/cases.jsonl:11`: a observação é certa, mas os 2 casos limpos desta fatia têm `teste` nulo e rodam o módulo inteiro (conferido em 2026-12-30); a trava entra na s2, com a do R1 | nao | EXTERNAL_REVIEW_20261230-102508 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | `scripts/prova_revisor.py:354`: commit sem o teste não passa: o `unittest` roda 0 testes, e o caso é reprovado com "o teste nem carrega"; executado em 2026-12-30 com o real-1 apontando para o 1º commit do repositório | nao | EXTERNAL_REVIEW_20261230-102508 | — |
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
revisor2: dispensado rodada=D4 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco
revisor2: dispensado rodada=2 — sem superfície de risco
revisor2: dispensado rodada=3 — sem superfície de risco
revisor2: dispensado rodada=4 — sem superfície de risco
revisor2: dispensado rodada=5 — sem superfície de risco
revisor2: dispensado rodada=6 — sem superfície de risco
