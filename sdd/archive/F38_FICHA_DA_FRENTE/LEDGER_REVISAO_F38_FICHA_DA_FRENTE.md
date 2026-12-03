# Ledger da revisão — F38_FICHA_DA_FRENTE

Rodada 1 (código até `b739ca4`): revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`
(diversidade: vendor; US$ 0,0157 na OpenRouter). Um achado do revisor (R1) e um novo do auditor (N1).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | `ficha <ID> --prompt` imprimia `RESULTADO: OK` depois do prompt (`sdd/bin/roadmap.sh:302`); agora sai com `sys.exit(0)` e o AT-008 compara a saída inteira; a sabotagem (volta o `fim(0, "OK")`) fica vermelha (`AT-008.sabotagem.log`) | nao | EXTERNAL_REVIEW_20261202-215553 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/bin/roadmap-gravar.sh:56-58` monta e exporta `SDD_ROADMAP_BIN` com o caminho absoluto do próprio script antes de qualquer verbo; rodado de uma subpasta de outro repositório e com a variável tirada do ambiente, ela vale `<open>/sdd/bin` (`R1-N1-roadmap-bin.log`) | nao | EXTERNAL_REVIEW_20261202-215553 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))

Rodada 2 (código com o conserto do R1, `9893df1`): mesmo par, US$ 0,0254. O revisor não achou nada; o auditor achou 1 (N1).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | nada é apagado: o gravador guarda a ficha como o aluno escreveu (só CRLF→LF e o `\n` final, `roadmap-gravar.sh:275-278` e `:617`); o leitor ignora o comentário HTML só ao montar as seções, como o Markdown faz ao mostrar (comentário não aparece na tela), e é isso que tira do JSON as orientações do molde (decisão registrada no Drift do BUILD_REPORT, travada por `AT004…test_comentario_do_molde_nao_sai`); cortar menos texto nunca publica mais (`R2-N1-comentario.log`) | nao | EXTERNAL_REVIEW_20261202-220523 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
