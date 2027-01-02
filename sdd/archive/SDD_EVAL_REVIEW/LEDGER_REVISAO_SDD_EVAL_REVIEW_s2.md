# Ledger da revisão — SDD_EVAL_REVIEW_s2

Revisão do DESIGN (F106 s2): revisor openrouter:openai/gpt-6.1-sol (a conta do codex está sem crédito), auditor
openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN 1.0: 1 achado, com o acordo do auditor.
Rodada D2 sobre a versão 1.1: 1 achado, com o acordo do auditor, que trouxe 1.
Rodada D3 sobre a versão 1.2: 1 achado, com o acordo do auditor, que trouxe 2 médios.
Pergunta D4, resposta do mantenedor em 2026-12-30: seguir para o código. A versão 1.3 do DESIGN não foi relida; a revisão do código lê o
programa já com a correção da D3.
Rodada 1 sobre o código: 2 achados; o auditor concordou com 1, refutou 1 e trouxe 2, os 2 refutados por execução.
revisor2: dispensado rodada=1 — sem superfície de risco
Rodada 2 sobre o código (commit f6d00693): nenhum achado, nem do revisor nem do auditor.
revisor2: dispensado rodada=2 — sem superfície de risco
sem achados: rodada=2 EXTERNAL_REVIEW_20261230-142847
Rodada 3 sobre o código, já com o codex (a cota voltou) e depois de juntar a `main`: nenhum achado. A ressalva do revisor, 3 testes que o DESIGN
prometia e não existiam, foi atendida no commit e4603644.
revisor2: dispensado rodada=3 — sem superfície de risco
sem achados: rodada=3 EXTERNAL_REVIEW_20261230-173847
Rodada 4 (codex): 1 achado leve, com o acordo do auditor, consertado no commit 8553261b.
revisor2: dispensado rodada=4 — sem superfície de risco
Rodada 5 (codex) sobre a versão final, commit 8553261b: nenhum grave que proceda. O médio é certo, não atinge a medida1 e fica anotado para a s3.
revisor2: dispensado rodada=5 — sem superfície de risco
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco
revisor2: dispensado rodada=D3 — sem superfície de risco
escapou: commit=dfa57ece142a64fe804dbfec54b065f012221fe8 · teste: test_s2_at003_saida_em_utf8_num_sistema_cp1252 · dano=publicação — nos testes do Windows da main, depois da publicação da s2

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 3: o custo só impede a recomendação quando falta custo informado; com os dois informados e iguais, vale o desempate pelo total — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-140210 | contradiz-contexto |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN Decision 3: a conta inteira é refeita com cada custo no mínimo e no máximo; o empate no limite segue o desempate — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-140827 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DESIGN_SDD_EVAL_REVIEW_s2.md:119`: os números são de defeitos (1 por caso), não de achados; o intervalo só conta o caso que chega a 2 de 3 passadas com os `não sei` valendo sim, e cada achado é de um caso só, então os casos viram de forma independente e todo par é possível | nao | EXTERNAL_REVIEW_20261230-140827 | — |
| R1 | HIGH | APLICADA | rodada=D3 | DESIGN Decision 3: sem limite de combinações; cada leitura vira só o total ou "não passa", e todas as misturas são testadas — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-141154 | contradiz-contexto |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D3 | `sdd/features/DEFINE_SDD_EVAL_REVIEW_s2.md:67`: os 20 `HIGH` são critério deste conjunto, e o teste do AT-001, que roda no Verify Gate, reprova com menos; o programa serve a conjuntos de outro tamanho | nao | EXTERNAL_REVIEW_20261230-141154 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=D3 | `sdd/features/DESIGN_SDD_EVAL_REVIEW_s2.md:104`: teste herdado não servir de prova é a consequência escrita da decisão; a recusa sai na montagem do caso, com o motivo, e nenhum dos 40 usa teste herdado | nao | EXTERNAL_REVIEW_20261230-141154 | — |
| R1 | HIGH | APLICADA | rodada=1 | cada folha leva um código sorteado, guardado na chave, e o placar recusa a folha de outra leitura; teste: test_s2_at007_folha_de_outra_leitura_recusa | sim | EXTERNAL_REVIEW_20261230-142254 | — |
| R2 | MED | APLICADA | rodada=1 | a regra, os preços e as datas saem também quando não há recomendação; teste: test_s2_at005_ninguem_passa | nao | EXTERNAL_REVIEW_20261230-142254 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `scripts/prova_revisor.py:1002`: a conta exige 9 `não` em 10; o teste test_s2_at005_amostra_no_limite aceita 1 discordância e recusa 2 | nao | EXTERNAL_REVIEW_20261230-142254 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | `tests/test_f106_s2_recomendacao.py:277`: o teste da chamada faltando exige a saída 3 e passa; `cmd_placar` sai 3 antes do 0 | nao | EXTERNAL_REVIEW_20261230-142254 | — |
| R1 | LOW | APLICADA | rodada=4 | sem nenhuma folha, o placar também diz o nome da que falta; teste: test_s2_at007_parte_faltando_trocada_ou_sem_leitor_recusa_com_o_nome | nao | EXTERNAL_REVIEW_20261230-174602 | — |
| R1 | MED | REBATIDA_ESCOPO | rodada=5 | `scripts/prova_revisor.py:1121`: a observação é certa (falta o "até" na frase quando há chamada sem valor informado), mas a tabela do mesmo placar já diz "até", e a medida1 não tem nenhuma chamada assim (conferido em 2026-12-30); o conserto fica anotado para a s3 | nao | EXTERNAL_REVIEW_20261230-175214 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | `scripts/prova_revisor.py:754`: o modelo por assinatura imprime a linha dele e sai do laço (`continue`) antes da conta que usa o preço | nao | EXTERNAL_REVIEW_20261230-175214 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=5 | DESIGN Decision 3: a dúvida que só aparece com outro custo depende do custo, e é chamada assim; a recomendação é impedida nos dois casos, e o teste test_s2_at003_at005_a_regra_bate_com_a_conta_feita_a_forca confere a classificação | nao | EXTERNAL_REVIEW_20261230-175214 | — |
