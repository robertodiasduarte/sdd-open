# Ledger da revisão — CHAVE_SECRETA_NO_COMMIT

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Rodada D1 (Design): o revisor padrão, Codex, parou por falta de crédito na conta. A revisão saiu com
deepseek/deepseek-v4-pro no papel de revisor e qwen/qwen3.7-plus no de auditor, só nesta rodada.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261216-144119 — Codex sem crédito (exit 67)
sem resultado: rodada=3 EXTERNAL_REVIEW_20261216-172845 — parada à mão: o commit revisado trazia uma senha inventada por extenso num teste; corrigido e refeita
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
| R1@openrouter-deepseek-deepseek-v4-pro | MED | APLICADA | rodada=2 | o limite de 10 chaves por arquivo saiu: cada chave aparece com a sua linha, como pede o AT-001; teste: tests/test_f60_chave_secreta.py::AT001Commit::test_at001_mais_de_dez_chaves_no_arquivo_saem_todas (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R2.antes.log) | nao | EXTERNAL_REVIEW_20261216-171349 |
| R2@openrouter-deepseek-deepseek-v4-pro | HIGH | REBATIDA_EVIDENCIA | rodada=2 | a função existe fora do diff: sdd/bin/seguranca-app.sh:792, def papel(chave); prova: o teste test_at020 do app publicado, que passa pela linha apontada, está verde | nao | EXTERNAL_REVIEW_20261216-171349 |
| R1@claude | MED | APLICADA | rodada=2 | o hook só consulta a dispensa no script que conhece os modos; com o antigo, a credencial continua recusada e o aviso sai também com o alarme ligado; teste: tests/test_f60_chave_secreta.py::AT001Commit::test_at001_script_de_versao_anterior_nao_solta_a_credencial (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R2.antes.log) | sim | EXTERNAL_REVIEW_20261216-171349 |
| R2@claude | LOW | APLICADA | rodada=2 | sem o script, ou com o antigo, o hook mascara só a chave e mantém o resto do caminho; teste: tests/test_f60_chave_secreta.py::AT001Commit::test_at001_sem_o_script_a_credencial_sai_com_o_arquivo_e_sem_a_chave (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R2.antes.log) | nao | EXTERNAL_REVIEW_20261216-171349 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | binascii.Error é subclasse de ValueError (issubclass devolve True no Python 3.9), então o except de segredos.py, chave_publica, já trata o base64 inválido | nao | EXTERNAL_REVIEW_20261216-171349 |
| R1@claude | LOW | APLICADA | rodada=3 | a recusa pelo nome do arquivo também passa pela máscara; teste: tests/test_f60_chave_secreta.py::AT006Mascara::test_at006_chave_no_nome_de_planilha_com_o_alarme_ligado (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R3.antes.log) | sim | EXTERNAL_REVIEW_20261216-172937 |
| R2@claude | LOW | APLICADA | rodada=3 | arquivo recusado pelo nome também tem a chave apontada, com linha, tipo e roteiro; teste: tests/test_f60_chave_secreta.py::AT001Commit::test_at001_chave_em_arquivo_recusado_pelo_nome_sai_com_linha_e_roteiro (vermelho antes: evidence/CHAVE_SECRETA_NO_COMMIT/REVISAO-R3.antes.log) | nao | EXTERNAL_REVIEW_20261216-172937 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=3 | o mesmo N1 da rodada 2: binascii.Error é subclasse de ValueError (issubclass devolve True no Python 3.9), então o except já o trata | nao | EXTERNAL_REVIEW_20261216-172937 |
