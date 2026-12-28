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
