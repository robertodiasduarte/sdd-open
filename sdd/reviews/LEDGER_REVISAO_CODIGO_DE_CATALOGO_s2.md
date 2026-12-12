# Ledger da revisão — CODIGO_DE_CATALOGO_s2

Revisão do DESIGN (rodada D1): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | MED | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/verify-gate.sh:240-245 lê a linha do cmd sem carregar YAML; verify-gate.sh --print mostra o cmd íntegro; mesma forma da s1 (R1 rebatida) e da F40, publicadas | nao | EXTERNAL_REVIEW_20261211-195317 |

revisor2: dispensado rodada=D1 — sem superfície de risco

Revisão do código (rodada 1): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash. O revisor não achou defeito; o auditor trouxe N1.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | PRINCIPAL é indexado por feature, não por frente: arvore() faz feats.setdefault(f, …) com f de feature_do_caminho (sdd/bin/roadmap.sh:658-664); o AT004_LintAvisa.test_codigo_descolado_avisa_com_arquivo exige 3 avisos, um deles o de sdd/releases/A/s1_v1.0.0.yaml (F5.9 × F5.1), e passa (sdd/reports/evidence/CODIGO_DE_CATALOGO_s2/AT-004.log); a sabotagem do AT-004 derruba os 3 | nao | EXTERNAL_REVIEW_20261211-201039 |

revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 29 arquivos (limiar 8))

Revisão do código (rodada 2, depois de mover o caso do verbo para o AT-002): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash. O revisor não achou defeito; o auditor trouxe N1.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | LINHA_CODIGO (sdd/bin/roadmap.sh:108) já tira os espaços: os \s* em volta do grupo preguiçoso descartam os espaços das pontas: a célula "   F5.1/s2    " vira 'F5.1/s2' (conferido com python3); o AT004 usa a linha do molde e passa | nao | EXTERNAL_REVIEW_20261211-204513 |

revisor2: dispensado rodada=2 — sem superfície de risco (regra antiga: 29 arquivos (limiar 8))

Revisão do código (rodada 3, depois do merge da main com a F53): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash.

sem achados: rodada=3 EXTERNAL_REVIEW_20261211-214149

revisor2: dispensado rodada=3 — sem superfície de risco (regra antiga: 29 arquivos (limiar 8))
