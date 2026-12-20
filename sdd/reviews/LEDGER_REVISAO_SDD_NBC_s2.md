# Ledger da revisão — SDD_NBC_s2

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Release, rodada 1: revisor `codex` (gpt-6.1-sol, pela assinatura), auditor `openrouter:deepseek/deepseek-v4-flash`
(US$ 0,0176), diversidade de vendor. O auditor concordou com os 4 achados. Os 4 foram aplicados com teste vermelho
antes (`sdd/reports/evidence/SDD_NBC_s2/RED-release-R1-R4.log`).

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_at007_registro_sem_escrita_nao_perde_o_texto_editado` · com o registro sem escrita, a base era gravada e o texto editado pelo aluno se perdia; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at006_cadeia_de_substituicoes_vem_inteira_e_fecha_as_vigencias` · na cadeia A ← B ← C, trazer C deixava A aberta junto com C; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R3 | MED | APLICADA | rodada=1 | teste: `test_at012_linha_de_tabela_no_texto_que_saiu_nao_vale_como_decisao` · uma linha de tabela no texto arquivado escondia a novidade de outra regra; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
| R4 | MED | APLICADA | rodada=1 | teste: `test_at008_entrada_errada_sai_com_erro_e_nao_grava_nada` (caso `--quando com segundo 99`) · `14:05:99Z` gravava a decisão; commit 2cacd18a | sim | EXTERNAL_REVIEW_20261220-141629 |
