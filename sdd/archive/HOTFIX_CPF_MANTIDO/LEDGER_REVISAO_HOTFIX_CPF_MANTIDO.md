# Ledger da revisão — HOTFIX_CPF_MANTIDO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Revisor codex (gpt-6.1-sol); auditor qwen3.7-plus pela OpenRouter. A revisão do DESIGN é dispensável pela regra; rodou por
decisão do agente, porque a mudança trata de dado pessoal. Nas duas rodadas o codex aprovou sem achados e o auditor não
terminou.

sem resultado: rodada=D1 EXTERNAL_REVIEW_20270102-083040 — o revisor aprovou sem achados; o auditor falhou depois de 12 minutos
sem resultado: rodada=D2 EXTERNAL_REVIEW_20270102-084451 — o revisor aprovou sem achados; o auditor passou do teto de 15 minutos

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_at009_sinal_no_comeco_de_saida_grande` (caso "vermelho e código 127"); o vermelho declarado é conferido antes da ferramenta ausente; o defeito já existia antes da frente | nao | EXTERNAL_REVIEW_20270102-090117 | — |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at005_manter_nao_passa_por_cima_de_atalho` e `test_at005_manter_nao_passa_por_cima_de_arquivo_estragado`; `guardar_impressao` recusa o lugar já ocupado por atalho ou arquivo estragado | nao | EXTERNAL_REVIEW_20270102-090117 | — |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 30 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | teste: `test_at002_define_com_milhares_de_cpfs`; o limite de leitura do arquivo local saiu | nao | EXTERNAL_REVIEW_20270102-090821 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | `scripts/motor_revisao.py:221` já converte cada algarismo antes do cálculo; o teste citado, `test_at002_algarismos_de_outro_alfabeto_nao_quebram_a_decisao`, passa | nao | EXTERNAL_REVIEW_20270102-090821 | — |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 30 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=3 | teste: `test_at005_registro_que_nao_grava_devolve_o_arquivo_local_como_estava`; o arquivo local da decisão anterior volta como estava quando o registro não grava | nao | EXTERNAL_REVIEW_20270102-091535 | — |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 30 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `sdd/bin/verify-gate.sh:86`: o pipe está dentro da função, e ali `local` vale; no bash 3.2 a `contem` sai 0 quando acha e 1 quando não acha, com 400 KB; `test_at009_sinal_no_comeco_de_saida_grande` e `test_at010_falha_no_comeco_de_saida_grande_prova_dentes` passam | nao | EXTERNAL_REVIEW_20270102-093056 | — |

revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 30 arquivos (limiar 8))

A rodada 4 passa do teto de 3: a conferência da release achou uma quebra (relatório já revisado, aberto em outro computador),
o código mudou e a revisão da rodada 3 deixou de valer. Não sobrou achado grave aberto.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=5 | teste: `test_at004_o_relatorio_nunca_cita_a_decisao_de_outro_numero`; defeito do conserto da quebra achada na release; o `manter-cpf` passa a trocar a linha do relatório pela decisão que vale, e a conferência volta a aceitar só decisão válida | nao | EXTERNAL_REVIEW_20270102-095544 | — |

revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 31 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=6 | o mesmo N1 da rodada 4: `sdd/bin/verify-gate.sh:86` tem o pipe dentro da função, e ali `local` vale; testado no bash 3.2 com 400 KB; `test_at009_sinal_no_comeco_de_saida_grande` passa e a sabotagem `AT-009.sabotagem.log` o deixa vermelho | nao | EXTERNAL_REVIEW_20270102-100521 | — |

revisor2: dispensado rodada=6 — sem superfície de risco (regra antiga: 31 arquivos (limiar 8))
