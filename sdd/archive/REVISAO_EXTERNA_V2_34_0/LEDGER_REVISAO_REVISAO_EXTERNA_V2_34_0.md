# Ledger da revisão — REVISAO_EXTERNA_V2_34_0

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`; lido por `bash sdd/bin/sdd-fluxo.sh loop --ledger` e por
> `bash sdd/bin/eval-revisores.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Origem: a revisão externa da instalação da v2.34.0 num projeto (codex + qwen3.7-plus, 7 achados no pacote:
R1/R2 HIGH e R4 da `sdd-investigar`, R3/N2 do `roadmap.sh`, R5 do `validate_kb.py`, N1 do e-mail) e a marca
`ok-grep-q` que o projeto pôs no `verify-gate.sh`. Os consertos vieram cada um com teste vermelho no código antigo.
Rodadas 1 a 5 abaixo: revisor codex (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (git config deste
computador), US$ 0,05 no total. Achados do filtro de código indentado da `sdd-kb` foram consertados enquanto podiam
esconder link quebrado (falso negativo); na rodada 5 sobraram só falsos positivos de borda (link de exemplo que
reprova à toa), registrados como limite: o validador é uma heurística, não um parser CommonMark.

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=1 | teste: `test_titulo_logo_depois_da_lista_fecha_a_lista` — título logo depois do item fecha a lista | nao | EXTERNAL_REVIEW_20261130-213044 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `conserto_pequeno` devolver False é o que gera o aviso "worktree sem linha na fila"; teste: `test_git_diff_que_falha_nao_vira_conserto_pequeno` | nao | EXTERNAL_REVIEW_20261130-213044 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | `--ref` vai numa lista de argumentos, sem shell; a mensagem nomeia a referência | nao | EXTERNAL_REVIEW_20261130-213044 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=2 | teste: `test_titulo_recuado_dentro_do_item_nao_fecha_a_lista` — título recuado escondia link quebrado | nao | EXTERNAL_REVIEW_20261130-213250 |
| R2 | MED | APLICADA | rodada=2 | teste: `test_separador_na_margem_fecha_a_lista` | nao | EXTERNAL_REVIEW_20261130-213250 |

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=3 | teste: `test_citacao_com_titulo_dentro_do_item_nao_fecha_a_lista` — recuo do item na linha crua | nao | EXTERNAL_REVIEW_20261130-213700 |
| R2 | MED | APLICADA | rodada=3 | teste: `test_titulo_com_recuo_menor_que_o_do_item_fecha_a_lista` | nao | EXTERNAL_REVIEW_20261130-213700 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=3 | repete o N1 da rodada 1: o False gera o aviso da worktree | nao | EXTERNAL_REVIEW_20261130-213700 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=3 | `d["ults"]` é sempre gravado pelo `derivar` antes do lint (`sdd/bin/roadmap.sh`, `DER[f.id] = {…, "ults": ults, …}`) | nao | EXTERNAL_REVIEW_20261130-213700 |

revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | APLICADA | rodada=4 | teste: `test_titulo_que_fecha_a_sublista_fica_no_item_pai` — pilha de recuos; a regra anterior escondia link quebrado | nao | EXTERNAL_REVIEW_20261130-213949 |
| R2 | MED | APLICADA | rodada=4 | teste: `test_paragrafo_com_recuo_menor_que_o_do_item_fecha_a_lista` | nao | EXTERNAL_REVIEW_20261130-213949 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=4 | `git diff --name-only` sai 0 com diferenças (só `--exit-code`/`--quiet` saem 1); teste: `test_arquivo_citado_mudou_vence_so_ele` passa | nao | EXTERNAL_REVIEW_20261130-213949 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | idem N1: `git diff --name-only` sai 0 com diferenças | nao | EXTERNAL_REVIEW_20261130-213949 |

revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_ESCOPO | rodada=5 | falso positivo de borda (citação na margem logo depois do item): link de exemplo reprova à toa, nenhum link quebrado escapa; limite da heurística, registrado | nao | EXTERNAL_REVIEW_20261130-214531 |
| R2 | MED | REBATIDA_ESCOPO | rodada=5 | falso positivo de borda (item numerado de 5 colunas, bloco de 4 espaços): link de exemplo reprova à toa; limite da heurística, registrado | nao | EXTERNAL_REVIEW_20261130-214531 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=5 | idem rodada 4: `git diff --name-only` sai 0 com diferenças | nao | EXTERNAL_REVIEW_20261130-214531 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=5 | idem rodada 4 | nao | EXTERNAL_REVIEW_20261130-214531 |
