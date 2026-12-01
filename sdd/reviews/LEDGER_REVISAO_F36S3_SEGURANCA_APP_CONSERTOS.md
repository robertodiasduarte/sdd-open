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
