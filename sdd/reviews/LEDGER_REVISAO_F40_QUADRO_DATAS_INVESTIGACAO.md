# Ledger da revisão — F40_QUADRO_DATAS_INVESTIGACAO

Rodada 1 (código): revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash` (diversidade: vendor),
US$ 0,0064. O revisor não trouxe achados; o auditor trouxe 1 novo, conferido no código e rebatido.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `sdd/bin/roadmap-gravar.sh:560-568`: a 2ª tentativa chama `buscar()`, que faz `git fetch origin` e lê a fila, a ficha e a investigação do commit REMOTO; um push recusado por hook não muda o remoto, então a comparação falha e o caminho `ENVIADO` não é tomado. A regra da resposta perdida é da F33S2 (revisão D2, item 4b); a F40 só acrescentou a condição da investigação | nao | EXTERNAL_REVIEW_20261203-082721 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 9 arquivos (limiar 8))
