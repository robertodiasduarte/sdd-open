# Ledger da revisão — CHAVE_SECRETA_NO_COMMIT

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Rodada D1 (Design): o revisor padrão, Codex, parou por falta de crédito na conta. A revisão saiu com
deepseek/deepseek-v4-pro no papel de revisor e qwen/qwen3.7-plus no de auditor, só nesta rodada.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261216-144119 — Codex sem crédito (exit 67)
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | sdd/features/DESIGN_CHAVE_SECRETA_NO_COMMIT.md, Decision 4: a H3 busca a forma em base64 do papel anon; medição de 16/12: 48 de 48 anon reconhecidos e 0 de 96 de outros papéis | nao | EXTERNAL_REVIEW_20261216-144157 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D2 | a forma procurada inclui as aspas do valor, então só casa com um campo cujo valor inteiro é service_role; medição de 16/12: 0 de 48 JWT anon trazem uma das 3 formas; um JWT com os dois valores fica barrado de propósito (lado seguro), e a expressão S11 já o recusaria | nao | EXTERNAL_REVIEW_20261216-144532 |
| R1@openrouter-deepseek-deepseek-v4-pro | MED | APLICADA | rodada=1 | o hook mascara o nome antes de comparar com a saída da busca; teste: tests/test_f60_chave_secreta.py::AT004Gitleaks::test_at004_chave_no_nome_do_arquivo_nao_sai_inteira (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R1.antes.log) | nao | EXTERNAL_REVIEW_20261216-151924 |
| R2@openrouter-deepseek-deepseek-v4-pro | LOW | REBATIDA_EVIDENCIA | rodada=1 | o \s* da expressão já consome os espaços e o limpa_motivo faz strip: motivo com 4 espaços antes de <motivo> é recusado; prova: tests/test_f60_chave_secreta.py::AT005Dispensa::test_at005_commit_e_publicacao, caso "motivo do exemplo com espaços", verde no código antigo | nao | EXTERNAL_REVIEW_20261216-151924 |
| R3@openrouter-deepseek-deepseek-v4-pro | MED | REBATIDA_EVIDENCIA | rodada=1 | a recusa do <motivo> já existia no segredos.py, linha 270, fora do diff; prova: o caso "motivo do exemplo" do mesmo teste | nao | EXTERNAL_REVIEW_20261216-151924 |
| R1@claude | MED | APLICADA | rodada=1 | teste: tests/test_f60_chave_secreta.py::AT004Gitleaks::test_at004_chave_no_nome_do_arquivo_nao_sai_inteira; a chave no nome do arquivo saía inteira na mensagem da H3; toda mensagem do hook passa agora pelo --mascarar (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R1.antes.log) | sim | EXTERNAL_REVIEW_20261216-151924 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | o instalar carimba na cópia a versão do SKILL.md (alarme.sh, VERSAO e o echo "# versão:"); prova: tests/test_f60_chave_secreta.py::AT007SemFerramentas::test_at007_verificar_avisa_da_copia_de_versao_anterior confere o carimbo | nao | EXTERNAL_REVIEW_20261216-151924 |
| R3@claude | LOW | APLICADA | rodada=1 | sem o roteiro no projeto, a mensagem traz o endereço dele no GitHub; teste: tests/test_f60_chave_secreta.py::AT007SemFerramentas::test_at007_copiado_em_git_hooks_sem_o_resto_do_pacote (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R1.antes.log) | nao | EXTERNAL_REVIEW_20261216-151924 |
| R4@claude | LOW | APLICADA | rodada=1 | os 41 métodos passaram a test_at0NN_* | nao | EXTERNAL_REVIEW_20261216-151924 |
| R5@claude | LOW | APLICADA | rodada=1 | o motivo conta letras, não bytes; teste: tests/test_f60_chave_secreta.py::AT005Dispensa::test_at005_commit_e_publicacao, caso "duas letras com acento" (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R1.antes.log) | nao | EXTERNAL_REVIEW_20261216-151924 |
