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
Rodada 5, do conserto depois da v2.52.0 reprovar no CI (US$ 0,5527, com o 2º revisor): o subprocess do teste do
verbo passa encoding; sem achados.
A rodada 5 não conta: o revisor e o 2º revisor saíram rasos (menos de 30 s, diff de 1 linha). Rodada 6, o diff
inteiro da frente (--base ad56489, 33 arquivos, US$ 0,0029): o revisor sem achados; 1 novo do auditor, rebatido com
medição.
Rodada 7, depois do rebase sobre o conserto equivalente que outra sessão publicou na main (780d451), o mesmo intervalo
(US$ 0,0024): o revisor sem achados; 1 novo do auditor, rebatido: a mudança apontada é de outra frente.

sem achados: rodada=D1 EXTERNAL_REVIEW_20261212-075446
sem achados: rodada=4 EXTERNAL_REVIEW_20261212-085346
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 33 arquivos (limiar 8))
revisor2: dispensado rodada=6 — sem superfície de risco (regra antiga: 33 arquivos (limiar 8))
revisor2: dispensado rodada=7 — sem superfície de risco (regra antiga: 34 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_atalho_no_lugar_do_temporario_nao_leva_a_escrita` · bin/lib/versao.sh (rm -f do temporário antes de escrever, também no registro_escrever) | nao | EXTERNAL_REVIEW_20261212-081012 |
| R2 | LOW | APLICADA | rodada=1 | teste: `test_registro_sem_quebra_no_fim_fica_sem` · bin/lib/versao.sh | nao | EXTERNAL_REVIEW_20261212-081012 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=1 | o registro vai para o git, que só guarda o bit de execução; registro_escrever (init e upgrade) grava pelo mesmo .sddtmp + mv desde a v2.17 (bin/lib/versao.sh) | nao | EXTERNAL_REVIEW_20261212-081012 |
| R1 | HIGH | APLICADA | rodada=2 | teste: `test_atalho_que_nao_sai_nao_e_seguido` · bin/lib/versao.sh (sem_temporario: sem tirar o temporário, não escreve) | nao | EXTERNAL_REVIEW_20261212-081457 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | o $(…) tira a quebra do fim: com quebra, tail -c 1 dá vazio e nada é removido (medido); test_regrava_so_as_duas_linhas compara o registro inteiro, quebra final incluída | nao | EXTERNAL_REVIEW_20261212-081831 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | medido: no macOS 26.7, `printf 'a\nb\na\n' \| /usr/bin/grep -m1 a` imprime 1 linha com rc 0 (BSD grep 2.6.0, GNU compatible); o AT-002 (🔏 conferida) passa no Mac e passou no job macOS do run 48974388774 | nao | EXTERNAL_REVIEW_20261212-113014 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=7 | a mudança em `sdd/WORKFLOW_CONTRACTS.yaml` é o commit d0f2f75 (docs(contratos), de outra frente), já na main antes desta rodada; entrou no diff só porque a revisão usou --base ad56489 para cobrir a frente inteira (`git log ad56489..HEAD -- sdd/WORKFLOW_CONTRACTS.yaml`) | nao | EXTERNAL_REVIEW_20261212-115119 |
