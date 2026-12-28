# Ledger da revisão — KB_DEGRAU_DECISAO_JUDICIAL_s3

Revisão do DESIGN, com a spec e o protótipo em anexo. Revisor `openrouter:openai/gpt-6.1-sol`, auditor
`openrouter:deepseek/deepseek-v4-flash`. Custo da D1: US$ 0,2285.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=D1 | teste: `test_f93s3_at008_ato_sozinho_nao_atualiza_o_vinculado_de_outra_regra`, vermelho no protótipo anterior · trazer um ato sozinho só leva a solução vinculada que falta na base | sim | EXTERNAL_REVIEW_20261228-130802 | — |
| R2 | MED | APLICADA | rodada=D1 | teste: `test_f93s3_at010_vinculada_que_a_semente_nao_tem`, vermelho no protótipo anterior · a vinculada que nem a semente tem entra no aviso de fonte que falta | nao | EXTERNAL_REVIEW_20261228-130802 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `scripts/motor_revisao.py`, `recuar`: o corpo passa por `sem_controle` antes de sair · `test_f93s3_at010_texto_da_ficha_e_dado` põe `\x1b[2J` e `\x07` no corpo e reprova qualquer caractere de controle na saída | nao | EXTERNAL_REVIEW_20261228-130802 | — |
revisor2: dispensado rodada=D1 — sem superfície de risco
concluída: rodada=D1 design_sha256=c774d7e17618ef3275730a6c29b3f68e79cdd769676a881e3dfd84021978961f EXTERNAL_REVIEW_20261228-130802

Rodada 1 sobre o código, com os mesmos modelos. O auditor concordou com o R1 e discordou do R2. Custo: US$ 0,3838.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_f93s3_at009_o_mapa_de_regras_tambem_se_completa`, vermelho antes · a retomada de um ato trazido sozinho sempre confere o `RULE_MAP.md` | sim | EXTERNAL_REVIEW_20261228-134958 | — |
| R2 | MED | REBATIDA_EVIDENCIA | rodada=1 | `comparar-motor.py` está versionado no commit d11ffb00, fora do anexo; o Verify Gate o chama pelo caminho e saiu 0 | nao | EXTERNAL_REVIEW_20261228-134958 | — |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 2 sobre o conserto da rodada 1, com os mesmos modelos. O auditor concordou com os dois achados e trouxe um. Custo: US$ 0,3788.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_f93s3_at010_ato_que_muda_de_tipo_e_perde_a_ficha`, vermelho antes (o `validate_kb.py` reprovava a base) · a linha e a ficha do aluno ficam como estão, com aviso | sim | EXTERNAL_REVIEW_20261228-135727 | — |
| R2 | MED | APLICADA | rodada=2 | teste: `test_f93s3_at010_ficha_com_nome_fora_da_forma_e_avisada`, vermelho antes · o `novidades` diz qual ficha ficou de fora e o que fazer | nao | EXTERNAL_REVIEW_20261228-135727 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `base` é definida no começo de `decidir_extra`, fora do trecho que mudou; `test_f93s3_at007_ato_que_mudou_sozinho_e_item` traz um ato sozinho nos dois revisores e passa | nao | EXTERNAL_REVIEW_20261228-135727 | — |
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 3 sobre os consertos da rodada 2, com os mesmos modelos. O auditor concordou com os dois achados e repetiu o N1. Custo: US$ 0,3867.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=3 | teste: `test_f93s3_at004_sem_a_secao_ela_e_criada`, vermelho antes · índice sem a seção "Conflitos entre fontes" ganha a seção e a linha | nao | EXTERNAL_REVIEW_20261228-140213 | — |
| R2 | LOW | APLICADA | rodada=3 | teste: `test_f93s3_at006_espaco_na_ponta_da_linha_tambem_e_edicao`, vermelho antes · só o fim de linha fica fora da comparação | nao | EXTERNAL_REVIEW_20261228-140213 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | repete o N1 da rodada 2 · `base` e `pasta` são definidas no começo de `decidir_extra`; `test_f93s3_at007_ato_que_mudou_sozinho_e_item` passa nos dois revisores | nao | EXTERNAL_REVIEW_20261228-140213 | — |
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 4, além do teto de 3, liberada pelo Roberto em 2026-12-28 (até 2 rodadas, parando na primeira sem conserto grave).
Nenhum achado grave. Custo: US$ 0,3978. Total da fatia: US$ 1,7756.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=4 | a ordem das gravações é log, fichas, catálogo (`escritas` em `decidir_extra` e a ordenação estável de `gravar_decisao`): não há queda com o catálogo novo e a ficha faltando · queda simulada em 6 pontos nos dois revisores, e a repetição completou a ficha, o catálogo e o mapa | nao | EXTERNAL_REVIEW_20261228-140816 | — |
| R2 | LOW | REBATIDA_ESCOPO | rodada=4 | procede, só para espaços e linhas em branco no fim da seção de conflitos; nenhum texto do aluno se perde · fica como candidata para a s4 | nao | EXTERNAL_REVIEW_20261228-140816 | — |
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 5, a última das 2 liberadas pelo Roberto em 2026-12-28. O código mudou depois da rodada 4 por achados da avaliação em contexto fresco
(A1 a A5) e do raio de impacto, por isso a versão nova foi revisada. Custo: US$ 0,4291. Total da fatia: US$ 2,2047.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=5 | teste: `test_f93s3_at007_orientacao_sem_ficha_tambem_e_item`, vermelho antes · a linha de um ato sem ficha que muda sozinha vira item · o Roberto decidiu corrigir nesta fatia e liberou mais 1 rodada | nao | EXTERNAL_REVIEW_20261228-142644 | — |
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 6, liberada pelo Roberto em 2026-12-28 ao decidir corrigir o R1 da rodada 5. Nenhum achado grave do revisor; o do auditor não procede.
Custo: US$ 0,4463. Total da fatia: US$ 2,6510.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_ESCOPO | rodada=6 | reproduzido: o id de uma fonte com caractere de controle sai cru na linha `Ato:` do `novidades`; nada é gravado errado · o AT-010 trata do texto da ficha, e o id só teria esse caractere se a semente publicada pelo projeto o trouxesse · fica como candidata para a s4 | nao | EXTERNAL_REVIEW_20261228-144026 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | `catalogo_por_id` lê linha por linha e aceita uma linha só: `test_f93s3_at007_orientacao_que_nao_sustenta_confirmado` e `test_f93s3_at003_orientacao_de_duas_regras_avisa_da_outra` dependem dessa leitura e passam nos dois revisores | nao | EXTERNAL_REVIEW_20261228-144026 | — |
revisor2: dispensado rodada=6 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 7, liberada pelo Roberto em 2026-12-28 junto com a proteção geral, depois da segunda avaliação em contexto fresco. O código mudou, e o
R1 da rodada 6 foi corrigido de passagem (`test_f93s3_at010_id_do_ato_com_controle_sai_limpo_nas_novidades`, vermelho antes). Nenhum achado
grave. Custo: US$ 0,4750. Total da fatia: US$ 3,1260.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_ESCOPO | rodada=7 | reproduzido: com a ficha na semente e sem a linha dela no catálogo da semente, trazer só o ato registra a decisão e não muda a ficha · o `validate_kb.py` reprova base mãe assim (`check_ficha`: "is not in fontes/CATALOGO.md"), e nenhuma base publicada tem ficha · nada do aluno se perde · fica como candidata para a s4 | nao | EXTERNAL_REVIEW_20261228-150527 | — |
revisor2: dispensado rodada=7 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

Rodada 8, liberada pelo Roberto em 2026-12-28 depois da terceira avaliação em contexto fresco, com a regra de parada: o que sobrar de raro,
sem perda de texto do aluno e fora das bases publicadas, sai como limite conhecido, em nome dele. O R1 da rodada 7 foi corrigido de passagem
(`test_f93s3_at007_ato_sem_linha_na_semente_nao_diz_que_trouxe`, vermelho antes). Custo: US$ 0,5129. Total da fatia: US$ 3,6389.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=8 | o cenário pede o catálogo gravado antes da ficha, e a ordem é log, fichas, catálogo (`plano_do_ato` e a ordenação estável de `gravar_decisao`, que o revisor disse não ter visto) · queda simulada em 7 pontos do trazer só da SC-2 com a SC-1 vinculada nova: a repetição completou as 2 fichas e o catálogo em todos, e o `validate_kb.py` aprovou | nao | EXTERNAL_REVIEW_20261228-153204 | — |
| R2 | MED | REBATIDA_ESCOPO | rodada=8 | reproduzido: `novidades` para com erro do Python quando uma regra da semente cita ato que só o catálogo do aluno tem · o `validate_kb.py` reprova base mãe assim ("not in fontes/CATALOGO.md"), e nenhuma base publicada tem ato · nada é gravado · limite conhecido pela regra de parada do Roberto, candidata para a s4 | nao | EXTERNAL_REVIEW_20261228-153204 | — |
revisor2: dispensado rodada=8 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))
