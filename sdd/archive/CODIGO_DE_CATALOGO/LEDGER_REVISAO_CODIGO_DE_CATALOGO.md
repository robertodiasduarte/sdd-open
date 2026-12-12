# Ledger da revisão — CODIGO_DE_CATALOGO

Revisão do DESIGN (rodada D1): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/verify-gate.sh:240-245 lê a linha do cmd sem carregar YAML; --print mostra o cmd íntegro; mesma forma no DEFINE da F40 | nao | EXTERNAL_REVIEW_20261211-135058 |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 4: "1º push entrou" por sha do commit enviado (base == commit_1), não por igualdade de texto | nao | EXTERNAL_REVIEW_20261211-135058 |

revisor2: dispensado rodada=D1 — sem superfície de risco

Revisão do código (rodada 1): revisor openrouter:qwen/qwen3.7-plus, auditor openrouter:deepseek/deepseek-v4-flash (o codex falhou por cota ou cobrança em EXTERNAL_REVIEW_20261211-140126, sem veredito).

sem resultado: rodada=1 EXTERNAL_REVIEW_20261211-140126 — codex falhou (exit 67, cota ou cobrança)

sem achados: rodada=1 EXTERNAL_REVIEW_20261211-161858

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 17 arquivos (limiar 8))
