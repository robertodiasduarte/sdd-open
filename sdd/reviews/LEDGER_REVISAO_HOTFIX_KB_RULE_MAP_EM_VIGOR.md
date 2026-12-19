# Ledger da revisão — HOTFIX_KB_RULE_MAP_EM_VIGOR

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`; critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN: dispensável (`sdd-fluxo.sh review-design` saiu 1: 0 arquivos novos, sem superfície de segurança).

Rodada 1 (versão final, depois da junção com a v2.62.0): revisor `codex` (gpt-6.1-sol), auditor
`openrouter:deepseek/deepseek-v4-flash`, diversidade de vendor. O revisor aprovou, conferindo AT a AT; o auditor não
achou nada novo. Custo: US$ 0,0024.

sem achados: rodada=1 EXTERNAL_REVIEW_20261219-120727
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))

Rodada 2 (depois do conserto das bases NBC e da semente, achado pelo raio de impacto): as mesmas engines. O revisor
aprovou de novo; o auditor trouxe 1 achado novo, rebatido com medição. Custo: US$ 0,0156.

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 25 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | o starter não tem `sdd/bin/` (`scripts/gerar-starter.py:328`: só o init do sdd-open o cria) nem `sdd/kb/` (`.gitattributes:17` exclui `sdd/**` do pacote); os dois testes que faltam na cópia (`kb-dominios` e AT-009) não teriam o que testar lá; `test_gerar_starter.py` roda a cópia no starter gerado: 34 OK. A frase do DEFINE que prometia "os mesmos testes" foi corrigida | nao | EXTERNAL_REVIEW_20261219-121536 |
