# Ledger da revisão — SDD_EVAL_REVIEW_s2

Revisão do DESIGN (F106 s2): revisor openrouter:openai/gpt-6.1-sol (a conta do codex está sem crédito), auditor
openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN 1.0: 1 achado, com o acordo do auditor.
Rodada D2 sobre a versão 1.1: 1 achado, com o acordo do auditor, que trouxe 1.
revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=D2 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 3: o custo só impede a recomendação quando falta custo informado; com os dois informados e iguais, vale o desempate pelo total — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-140210 | contradiz-contexto |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN Decision 3: a conta inteira é refeita com cada custo no mínimo e no máximo; o empate no limite segue o desempate — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261230-140827 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | `sdd/features/DESIGN_SDD_EVAL_REVIEW_s2.md:119`: os números são de defeitos (1 por caso), não de achados; o intervalo só conta o caso que chega a 2 de 3 passadas com os `não sei` valendo sim, e cada achado é de um caso só, então os casos viram de forma independente e todo par é possível | nao | EXTERNAL_REVIEW_20261230-140827 | — |
