# Ledger da revisão — SDD_RTC_s3

Revisão do DESIGN da s3 (as revisões NBC e RTC disparadas no fim da `sdd-define`): revisor codex (gpt-6.1-sol), 2º revisor claude, auditor openrouter:deepseek/deepseek-v4-flash. Rodada D1 sobre o DEFINE e o DESIGN, no pipeline pedido pelo Roberto em 2026-12-21. O codex terminou em 24 s sem achados, o que não conta como revisão; os achados R são do 2º revisor.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | MED | APLICADA | rodada=D1 | DESIGN Decisions 2 e 3: as revisões são conferidas antes da linha Governança, e só a falta dela não para o Design — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R2@claude | MED | REBATIDA_EVIDENCIA | rodada=D1 | `scripts/motor_revisao.py:1275`: `achar_raiz` parte de `os.path.abspath`, que não resolve link; o link para outro projeto cai fora da raiz. Auditor: DISAGREE_CONCERN. O teste do AT-011 cobre o cenário | nao | EXTERNAL_REVIEW_20261221-163832 |
| R3@claude | MED | APLICADA | rodada=D1 | DESIGN Decision 5: sem o 3º argumento, a foto guarda antes todo relatório decidido do tema — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R4@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 3: a leitura cobre os mesmos casos da tabela da Decision 2 — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R5@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 2: busca só por bytes ASCII e, na dúvida, para — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| R6@claude | LOW | APLICADA | rodada=D1 | DESIGN Decision 2: âncora exata, com teste nos dois leitores — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261221-163832 |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=D1 | `.agents/skills/sdd-define/SKILL.md` tem 463 linhas e o passo 14 até 25 (488); `tests/test_conversa.py:86` reprova acima de 500 | nao | EXTERNAL_REVIEW_20261221-163832 |
