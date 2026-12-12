# Ledger da revisão — ASSINATURA_VERIFICAR

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash.
Rodada D1, do DEFINE, DESIGN e UX review (US$ 0,0021): aprovado com ressalvas, sem achados. A 1ª tentativa
(EXTERNAL_REVIEW_20261212-075306) parou sem o auditor, por falta da chave no ambiente; não conta como rodada.

Rodada 1, do código (US$ 0,0028): 1 achado grave e 1 leve, o auditor concordou; aplicados em `dea47c3`. 1 novo
do auditor, rebatido: o git não guarda permissão além do bit de execução, e o `init` e o `upgrade` já gravam o registro
pelo mesmo temporário desde a v2.17.

Rodada 2, do código (US$ 0,0020): 1 achado grave (o `rm` do temporário que falha), o auditor concordou; aplicado em `aeaa9e4`.

Rodada 3, do código (US$ 0,0021): o revisor sem achados; 1 novo do auditor, rebatido com medição.
Rodada 4, do código depois do raio de impacto da release (US$ 0,0032): versão das 6 skills, teste no MANIFEST e o
verificar nos textos da CLI; sem achados.

sem achados: rodada=D1 EXTERNAL_REVIEW_20261212-075446
sem achados: rodada=4 EXTERNAL_REVIEW_20261212-085346
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 33 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_atalho_no_lugar_do_temporario_nao_leva_a_escrita` · bin/lib/versao.sh (rm -f do temporário antes de escrever, também no registro_escrever) | nao | EXTERNAL_REVIEW_20261212-081012 |
| R2 | LOW | APLICADA | rodada=1 | teste: `test_registro_sem_quebra_no_fim_fica_sem` · bin/lib/versao.sh | nao | EXTERNAL_REVIEW_20261212-081012 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | o registro vai para o git, que só guarda o bit de execução; registro_escrever (init e upgrade) grava pelo mesmo .sddtmp + mv desde a v2.17 (bin/lib/versao.sh) | nao | EXTERNAL_REVIEW_20261212-081012 |
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_atalho_que_nao_sai_nao_e_seguido` · bin/lib/versao.sh (sem_temporario: sem tirar o temporário, não escreve) | nao | EXTERNAL_REVIEW_20261212-081457 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o $(…) tira a quebra do fim: com quebra, tail -c 1 dá vazio e nada é removido (medido); test_regrava_so_as_duas_linhas compara o registro inteiro, quebra final incluída | nao | EXTERNAL_REVIEW_20261212-081831 |
