# Ledger da revisão — SDD_EVAL_REVIEW_s4

> Revisor `codex`, auditor `openrouter:qwen/qwen3.7-plus`. Teto de US$ 0,50 no total, autorizado pelo Roberto em 2027-01-02, controlado por quem
> conduz, somando o custo depois de cada rodada. Conferido por `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | teste: `test_s4_at008_a_troca_grava_so_pelo_diagnostico_e_se_desfaz`; sem par anterior, o roteiro agora dá o comando que apaga as duas chaves, e o teste o executa | nao | EXTERNAL_REVIEW_20270102-082950 | — |
| R2 | MED | APLICADA | rodada=1 | teste: `test_s4_at006_desvio_do_leitor_com_a_medida_ja_aberta`; com o id da medida, o programa recusava a pasta (exit 64) e o roteiro parava | nao | EXTERNAL_REVIEW_20270102-082950 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `base` é o próprio `prova_revisor` (`scripts/prova_conferentes.py:21`); `test_s4_at002_placar_dos_dois_papeis` e `test_s4_at005_todo_campo_e_todo_tipo` passam por essas duas chamadas | nao | EXTERNAL_REVIEW_20270102-082950 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=2 | com `parou` preenchido, `reservar` devolve `None` e nada é enviado; `test_s4_at001_na_ultima_chamada_e_na_retomada` confere zero pedidos na retomada | nao | EXTERNAL_REVIEW_20270102-083603 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=2 | a chamada fica dentro do `try` de `Conjunto.forma`, e `forma_prova` confere o tipo antes; 12 execuções com a prova inteira de outro tipo: exit 2, o id certo, sem erro interno | nao | EXTERNAL_REVIEW_20270102-083603 | — |

revisor2: dispensado rodada=1 — sem superfície de risco
revisor2: dispensado rodada=2 — sem superfície de risco
