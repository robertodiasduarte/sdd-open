# Ledger da revisão — SDD_IRPF_s3

Revisão do DESIGN (rodadas D) e do código da revisão IRPF automática. Revisor `openrouter:openai/gpt-6.1-sol`, auditor
`openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | o AT-012 do `DEFINE_SDD_IRPF_s3.md` manda guardar só os 2 dígitos finais, e a Decision 5 do `DESIGN_SDD_IRPF_s2.md` já aceitou o limite (1 chance em 100) e proibiu código calculado do número. Uma troca por CPF de outro final pede nova decisão. O limite ficou escrito na Decision 2 | nao | EXTERNAL_REVIEW_20261230-140600 | contradiz-contexto |
| R2 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s3.md`, Decision 2 e Pattern 3: a trava do Windows era por DEFINE; agora é uma por projeto, na pasta temporária. O caso de dois DEFINEs entrou na Testing Strategy | nao | EXTERNAL_REVIEW_20261230-140600 | outro |
