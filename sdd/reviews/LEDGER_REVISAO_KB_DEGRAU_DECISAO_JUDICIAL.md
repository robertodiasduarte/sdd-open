# Ledger da revisão — KB_DEGRAU_DECISAO_JUDICIAL

Revisão do DESIGN, com o protótipo em anexo. O `sdd-fluxo review-design` a deu como dispensável (2 arquivos novos, sem
superfície de segurança no manifest); ela rodou porque o combinado desta frente pede. Revisor
`openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`. Custo da D1: US$ 0,1950.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | teste: `test_f93_at005_numero_em_campo_ou_linha_quebrada_nao_sai_em_mensagem_nenhuma` · a trava de CPF e CNPJ vem antes das outras e é a única mensagem da ficha; vermelho no protótipo anterior | sim | EXTERNAL_REVIEW_20261227-152856 |
| R2 | HIGH | APLICADA | rodada=D1 | teste: `test_f93_at006_regra_que_tem_o_ato_como_fonte_tambem_declara` · a exceção saiu, e citar a si mesma não conta; vermelho no protótipo anterior | sim | EXTERNAL_REVIEW_20261227-152856 |
revisor2: dispensado rodada=D1 — sem superfície de risco (regra antiga: 144 KB (limiar 120))

Rodada D2 sobre os consertos da D1, com os mesmos modelos; o auditor concordou com o R1. Custo: US$ 0,1823.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D2 | teste: `test_f93_at005_cpf_ou_cnpj_na_ficha_reprova_sem_repetir_o_numero`, com 5 documentos em 5 vizinhanças · só um dígito vizinho afasta a trava; número antigo do CARF e endereço de site continuam passando (`test_f93_at005_numero_de_processo_passa`); vermelho no protótipo anterior | sim | EXTERNAL_REVIEW_20261227-153317 |
revisor2: dispensado rodada=D2 — sem superfície de risco (regra antiga: 146 KB (limiar 120))
