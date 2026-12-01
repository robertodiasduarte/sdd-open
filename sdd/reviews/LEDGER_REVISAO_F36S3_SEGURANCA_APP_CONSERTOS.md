# Ledger da revisão — F36S3_SEGURANCA_APP_CONSERTOS

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Gravado em
> `sdd/reviews/LEDGER_REVISAO_{FEATURE}.md` logo depois de cada rodada (passo 5c da `sdd-build`).
> Conferido por `bash sdd/bin/ledger-revisao-lint.sh`; lido por `bash sdd/bin/sdd-fluxo.sh loop --ledger`
> (as 4 primeiras células) e por `bash sdd/bin/eval-revisores.sh` (todas). Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex`, 2º revisor `claude`, auditor `openrouter:deepseek/deepseek-v4-flash`. Rodada D1 sobre o
DEFINE e o DESIGN; o revisor `codex` terminou em 24 s sem achados (o script não a conta como revisão), e o 2º revisor
fez a revisão.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN 1.1, Decision 7, e DEFINE 1.1, AT-007: com a linha de gatilhos, o catálogo não é usado e nenhuma ressalva sai | nao | EXTERNAL_REVIEW_20261201-185238 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `seguir()` devolve "redirecionamentos demais (mais de 5)", não "sem orçamento" (`sdd/bin/seguranca-app.sh`, fim de `seguir`); o laço de 302 do AT-006 entra em "não conferido" | nao | EXTERNAL_REVIEW_20261201-185238 |
| R1@codex | HIGH | APLICADA | rodada=1 | teste: test_at004_hsts_malformado_e_achado · valor de qualquer diretiva do HSTS (não só max-age) tem de ser token ou quoted-string inteiro; `includeSubDomains="` passava (REVISAO-CODIGO-R1.antes.log) | sim | EXTERNAL_REVIEW_20261201-190437 |
| R1@claude | LOW | APLICADA | rodada=1 | teste: test_r1_claude_map_achado_depois_de_outro_sem_resposta_nao_fica_nao_conferido · .map achado tira o "não conferido" do .map anterior (REVISAO-CODIGO-R1.antes.log) | nao | EXTERNAL_REVIEW_20261201-190437 |
| R1@codex | MED | APLICADA | rodada=2 | teste: test_r1_claude_map_achado_depois_de_outro_sem_resposta_diz_qual_map_ficou_sem_resposta · o conserto da rodada 1 apagava o .map sem resposta; agora cada .map sem resposta fica em "não conferido" com o endereço e a nota continua parcial (REVISAO-CODIGO-R2.antes.log) | nao | EXTERNAL_REVIEW_20261201-191356 |
| R2@codex | MED | APLICADA | rodada=2 | teste: test_at004_hsts_malformado_e_achado · o HSTS é lido diretiva a diretiva a partir da posição; `;` dentro de aspas não corta (`ext="a;b"`) (REVISAO-CODIGO-R2.antes.log) | nao | EXTERNAL_REVIEW_20261201-191356 |
| R1@claude | MED | APLICADA | rodada=2 | teste: test_r2_claude_corte_de_resposta_do_banco_nao_grava_o_nome · corte de resposta do banco gravava o caminho com o nome do bucket sem --nomes; agora sai "uma resposta do banco" (REVISAO-CODIGO-R2.antes.log) | sim | EXTERNAL_REVIEW_20261201-191356 |
| R2@claude | LOW | APLICADA | rodada=2 | o mesmo conserto do R2@codex; teste: test_at004_hsts_malformado_e_achado | nao | EXTERNAL_REVIEW_20261201-191356 |
| N1 | HIGH | APLICADA | rodada=2 | o mesmo conserto do R1@codex; teste: test_r1_claude_map_achado_depois_de_outro_sem_resposta_diz_qual_map_ficou_sem_resposta | nao | EXTERNAL_REVIEW_20261201-191356 |
| N2 | MED | APLICADA | rodada=2 | o teste da rodada 1 passou a exigir o .map sem resposta listado e a nota parcial (vermelho contra 7036cb6: REVISAO-CODIGO-R2.antes.log) | nao | EXTERNAL_REVIEW_20261201-191356 |
| R1@codex | HIGH | APLICADA | rodada=3 | teste: test_at004_hsts_malformado_e_achado · `includeSubDomains=true` passava; diretiva sem valor na RFC 6797 6.1.2 (desempate: PROCEDE) (REVISAO-CODIGO-R3.antes.log) | sim | EXTERNAL_REVIEW_20261201-192024 |
| R2@codex | HIGH | APLICADA | rodada=3 | teste: test_at005_referrer_policy_pelo_ultimo_valor_conhecido · `unsafe-url, NO-REFERRER` passava pelo lower(); o valor vale como veio (REVISAO-CODIGO-R3.antes.log) | sim | EXTERNAL_REVIEW_20261201-192024 |
| R1@claude | MED | APLICADA | rodada=3 | teste: test_at001_modulo_plantado_na_pasta_ou_no_pythonpath_nao_roda · a sondagem da versão em `sdd/bin/lib/python.sh` rodava o `sitecustomize.py` do PYTHONPATH (medido); agora `-E -s` (REVISAO-CODIGO-R3.antes.log) | sim | EXTERNAL_REVIEW_20261201-192024 |
