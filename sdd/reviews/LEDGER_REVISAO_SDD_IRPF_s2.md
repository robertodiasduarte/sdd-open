# Ledger da revisão — SDD_IRPF_s2

Revisão do DESIGN da skill `sdd-irpf-review`. Revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash`.

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s2.md`, Pattern 5: a máscara usava o 3º bloco do CPF em vez dos 2 dígitos finais; agora o grupo tem nome. A prova dos trechos reprovou as 18 formas antes e passou depois; sabotagem AT-005 (b) nova | nao | EXTERNAL_REVIEW_20261229-154800 | contradiz-contexto |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `scripts/motor_revisao.py:1086` e `:1109`: `conferir_datas` já calcula a idade pela `Data-base:` e exige o aviso, ligado por `aviso_base_velha_dias`. O revisor não recebeu o motor. A Decision 3 passou a dizer isso | nao | EXTERNAL_REVIEW_20261229-154800 | — |
| N2 | HIGH | APLICADA | rodada=D1 | `DESIGN_SDD_IRPF_s2.md`, Decision 5 já pedia a recusa em `--quem` e `--motivo`, sem o código; entrou `erro_de_cpf` no Pattern 5, com o caso na Testing Strategy | nao | EXTERNAL_REVIEW_20261229-154800 | — |
