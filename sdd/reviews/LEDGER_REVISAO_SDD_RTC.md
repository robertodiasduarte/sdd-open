# Ledger da revisão — SDD_RTC

Revisão do DESIGN da s1 (bases RTC): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash; diversidade de fornecedor. Rodada D1 sobre o DESIGN, sem achados; rodadas 1 a 3 sobre o código da release; no teto de 3 (D4), sem achado aberto, a 4ª rodada conferiu o código final (3 achados médios, 1 aplicado) e a 5ª fechou sem achados, pela opção recomendada (autorização do Roberto em 2026-12-20: seguir as recomendações).

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `AT005Rastros.test_fixtures_reprovam` (fixture `/home/Fulano`); a parte de Windows já casava e ganhou fixture — caminho `/home/` com maiúscula passava na conferência e iria no pacote | sim | EXTERNAL_REVIEW_20261220-095534 |
| R2 | HIGH | APLICADA | rodada=1 | `sdd/kb/rtc-documentos-fiscais/alcance.json`: EVT e SPLIT em `todos` (nenhum título limita o documento; critério conservador da Decisão 2) — sem teste que falhe no código antigo | nao | EXTERNAL_REVIEW_20261220-095534 |
| R3 | MED | APLICADA | rodada=1 | teste: `AT008MotivoDaRestricao.test_motivo_sem_trecho_do_titulo`; 3 motivos reescritos com o trecho do título — a tabela só vale no funil da fatia 2 | nao | EXTERNAL_REVIEW_20261220-095534 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `git show origin/main:.agents/skills/sdd-nbc-review/scripts/nbc_review.py` tem o verbo `funil`; `AT007FunilNbc` verde na main | nao | EXTERNAL_REVIEW_20261220-095534 |

| R1 | MED | APLICADA | rodada=2 | teste: `AT008MotivoDaRestricao.test_regime_restrito_com_trecho_que_so_nomeia_o_documento` — cada dimensão restrita precisa de trecho citado que nomeie um valor dela; motivo da NFE-SIMPLES passou a citar 'NF-e' | nao | EXTERNAL_REVIEW_20261220-095938 |
| R2 | MED | APLICADA | rodada=2 | teste: `AT005Rastros.test_nome_privado_reprova_pelo_hash` (fixtures `segredox-main` e `segre_dox`) — o nome privado com sufixo iria no pacote | sim | EXTERNAL_REVIEW_20261220-095938 |
| R3 | MED | APLICADA | rodada=2 | teste: `AT005Rastros.test_fixtures_reprovam` (fixtures `/home/_ci` e `D:\1dados`) — caminho que não começa por letra iria no pacote | sim | EXTERNAL_REVIEW_20261220-095938 |
| R1 | HIGH | APLICADA | rodada=3 | `sdd/kb/rtc-documentos-fiscais/alcance.json`: NFE-SIMPLES com regime `todos` (a regra vale também para CRT 3 com opção pendente pelo Simples) — sem teste que falhe no código antigo | nao | EXTERNAL_REVIEW_20261220-100316 |
| R1 | MED | APLICADA | rodada=4 | teste: `AT002Links.test_excecao_so_vale_para_fontes_registro_captura_txt` — a exceção do nome antigo passou a ser o caminho `fontes/registro-captura-*.txt`, não só o nome | nao | EXTERNAL_REVIEW_20261220-100710 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=4 | `sdd/kb/rtc-legislacao/alcance.json` (campo `criterio`): incluir um valor a mais só alarga o funil, que é o lado conservador; o motivo da TRANS-SIMPLES diz que o MEI é optante do Simples | nao | EXTERNAL_REVIEW_20261220-100710 |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=4 | `tests/test_f87_rtc_bases.py:381-382`: o `finally` devolve o valor guardado da global, inclusive quando uma asserção falha | nao | EXTERNAL_REVIEW_20261220-100710 |
sem achados: rodada=D1 EXTERNAL_REVIEW_20261220-070723
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
revisor2: dispensado rodada=4 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
sem achados: rodada=5 EXTERNAL_REVIEW_20261220-101326
revisor2: dispensado rodada=5 — sem superfície de risco (regra antiga: 150 arquivos (limiar 8))
