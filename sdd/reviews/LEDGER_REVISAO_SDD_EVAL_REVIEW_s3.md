# Ledger da revisão — SDD_EVAL_REVIEW_s3

Revisão do DESIGN (F106 s3): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash. O auditor é um dos modelos que esta
fatia mede: a nota dele aqui não aprova nada, e cada achado foi conferido no código.
Rodada D1 sobre o DEFINE e o DESIGN 1.0: 1 achado, com o acordo do auditor.
revisor2: dispensado rodada=D1 — sem superfície de risco
Rodada D2 sobre a versão 1.1: nenhum achado do revisor; o auditor trouxe 1, que procede: o texto do DEFINE dizia uma folha, e o DESIGN usa duas.
revisor2: dispensado rodada=D2 — sem superfície de risco
Rodada D3 sobre o DEFINE 1.2 e o DESIGN 1.1: nenhum grave; 1 médio, com o acordo do auditor, aplicado no DESIGN 1.2.
revisor2: dispensado rodada=D3 — sem superfície de risco
Rodada 1 do código: 2 graves do revisor e 2 achados novos do auditor. Procede o R2, aplicado. O R1 foi negado pelo auditor, um dos medidos; por
isso a conta não é dele: foi conferido no DESIGN e no código, e o desempate concordou.
revisor2: dispensado rodada=1 — sem superfície de risco
Rodada 2 do código: nenhum grave do revisor; 2 médios, com o acordo do auditor, conferidos por execução e aplicados. O grave novo do auditor não
procede: a conta foi refeita e dá 6 a 0, não 3 a 0.
revisor2: dispensado rodada=2 — sem superfície de risco
Rodada 3 do código: 2 graves do revisor. O R1 repete o da rodada 1, e o desempate voltou a negá-lo. O R2 procede e foi aplicado. O R3, leve,
também. Os 2 achados novos do auditor não procedem.
revisor2: dispensado rodada=3 — sem superfície de risco
Limite de 3 rodadas (D4): Roberto escolheu "mais 1 rodada" em 2026-12-31, sem grave em aberto e com a correção do R2 por reler.
Rodada 4 do código (a extra, sobre a versão final, já com o conserto da saída no Windows): nenhum grave; 1 médio, anotado para a s4.
revisor2: dispensado rodada=4 — sem superfície de risco
Rodada 5 do código (depois de juntar a `main`, com o ajuste da saída de volta ao `__main__`): 1 grave do revisor, o mesmo das rodadas 1 e 3, negado de
novo pelo desempate, e 1 grave novo do auditor. Nenhum procede.
revisor2: dispensado rodada=5 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DEFINE, Verify Gate: `git diff --quiet origin/main`, sem o ancestral comum — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-182853 | contradiz-contexto |
| N1 | HIGH | APLICADA | rodada=D2 | DEFINE AT-007: 60 pares em duas folhas de 30, somadas no `leitor --conferir` — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-183716 | — |
| R1 | MED | APLICADA | rodada=D3 | DESIGN, Testing Strategy: o AT-005 ganha teste pelo `placar`, além do teste da função — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-185115 | at-sem-cobertura |
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | DESIGN, Decision 3: no desempate só é falha a resposta sem a última linha exata, como na revisão; `adversarial-review.sh` também não exige motivo, e o AT-003 pede a mesma leitura. O "motivo" do AT-008 é o da folha | nao | EXTERNAL_REVIEW_20261230-193227 | — |
| R2 | HIGH | APLICADA | rodada=1 | `pc.regra()` grava os limites em `medida.json`, e o placar não recomenda se mudaram; teste: test_s3_at008_motivos_de_nao_recomendar, vermelho antes | sim | EXTERNAL_REVIEW_20261230-193227 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `executar()` apaga `rodando` no `finally`, com erro ou sem; teste: test_s3_at003_um_achado_por_chamada_sem_a_resposta roda duas vezes a mesma medida | nao | EXTERNAL_REVIEW_20261230-193227 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | `cmd_rodar` recusa `--atual` fora dos medidos e grava todos em `medida.json`; só edição à mão tira o de hoje da lista | nao | EXTERNAL_REVIEW_20261230-193227 | — |
| R1 | MED | APLICADA | rodada=2 | `rodar --papel` confere também os pares antes da prova e do gasto; teste: test_s3_at007_pares_que_nao_servem, vermelho antes | sim | EXTERNAL_REVIEW_20261230-195217 | — |
| R2 | MED | APLICADA | rodada=2 | `mais_barato()` tira quem com certeza custou mais que outro; teste: test_s3_at005_mais_de_um_serve e a regra escrita à parte com 3 desafiantes, vermelho antes | nao | EXTERNAL_REVIEW_20261230-195217 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `comprovada()` compara com o fator 20, e `pc.regra()` devolve `vantagem_minima` 6; teste: test_s3_at005_so_troca_com_diferenca_comprovada (5 a mais não basta) | nao | EXTERNAL_REVIEW_20261230-195217 | — |
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | mesmo achado da rodada 1: DESIGN, Decision 3; o "motivo" do AT-008 é o da folha, conferido em `conferir()` | nao | EXTERNAL_REVIEW_20261230-200214 | — |
| R2 | HIGH | APLICADA | rodada=3 | `rodar --papel` recusa apelido de modelo, e a época compara o modelo sem o sufixo de cobrança; teste: test_s3_at006_apelido_de_modelo_recusado, e test_s3_at006_quem_conhecia_o_achado, vermelhos antes | sim | EXTERNAL_REVIEW_20261230-200214 | — |
| R3 | LOW | APLICADA | rodada=3 | prova que não é um objeto reprova com o id; teste: test_s3_at002_prova_que_nao_e_um_objeto, vermelho antes | nao | EXTERNAL_REVIEW_20261230-200214 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | a resposta gravada traz todos os vereditos lidos, também o NOVO; `veredito()` só não o conta na nota | nao | EXTERNAL_REVIEW_20261230-200214 | — |
| N2 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | `numeros` sai de `registro["modelos"]`, e não das respostas: o modelo de hoje sem resposta aparece com 0 e vira "faltam N chamadas" | nao | EXTERNAL_REVIEW_20261230-200214 | — |
| R1 | MED | REBATIDA_ESCOPO | rodada=4 | a observação é certa: `"teste": 123` numa prova editada à mão encerra `casos` com erro interno, sem o id. Nenhum modelo é chamado e nenhum dos 60 achados tem isso; o conserto fica anotado para a s4, para não mudar o código depois da revisão final | nao | EXTERNAL_REVIEW_20261231-085459 | — |
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | mesmo achado das rodadas 1 e 3: DESIGN, Decision 3; a revisão em uso também aceita o desempate sem motivo, e o "motivo" do AT-008 é o da folha | nao | EXTERNAL_REVIEW_20261231-130633 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | os 15 `espelho` passam em `casos --provar` (AT-001.log), e a medida `auditor1` tem a resposta de cada um: a condição não reprova nenhum | nao | EXTERNAL_REVIEW_20261231-130633 | — |
concluída: rodada=D3 design_sha256=d25f3fc57dab6605b3d5ca412def2b7e443dde07f80117b8e84047a801e6b876 EXTERNAL_REVIEW_20261230-185115
