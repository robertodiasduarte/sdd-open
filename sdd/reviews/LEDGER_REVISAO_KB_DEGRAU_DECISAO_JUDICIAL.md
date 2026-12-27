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

Rodada D3 sobre os consertos da D2, com os mesmos modelos: nenhum achado grave. Custo: US$ 0,1969.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=D3 | nesta gramática `null` é "campo sem valor", igual a não escrever a linha: `parse_frontmatter` devolve `None` nos dois casos, o `RULE_TEMPLATE.md` ensina `null`, e o `sanitize_rule` já aceita `conflito_com: null` do mesmo jeito (`if cc is not None and …`). Nenhum id se perde, então nenhuma trava é desligada; reprovar só o `apoio` criaria duas regras para o mesmo sinal | nao | EXTERNAL_REVIEW_20261227-153825 |
revisor2: dispensado rodada=D3 — sem superfície de risco (regra antiga: 148 KB (limiar 120))
concluída: rodada=D3 design_sha256=c05da20d994a706cb0541a1e70763cfeb6b6bbc0f10dc957eb05da08fe3c4106 EXTERNAL_REVIEW_20261227-153825

## Revisão do código

Rodada 1 sobre o código final do Build (depois do conserto do achado A1 do avaliador), com os mesmos modelos: nenhum achado, e o auditor
não acrescentou nenhum. Custo: US$ 0,2673. Total da frente até aqui: US$ 0,8415. Depois dela só mudaram documentos: um título do DESIGN
(`###` virou `##`, para o conferidor antigo não ler a tabela de verificação como dependência) e uma frase do DEFINE.

sem achados: rodada=1 EXTERNAL_REVIEW_20261227-170304
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 26 arquivos (limiar 8))
