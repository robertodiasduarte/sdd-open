# Ledger da revisão — SDD_RTC_s2

Revisão do DESIGN da s2 (a `sdd-rtc-review` avulsa sobre o motor comum): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash, desempate claude; diversidade de fornecedor. Rodada D1 sobre o DEFINE, o DESIGN e a proposta de gabarito, no pipeline autorizado pelo Roberto em 2026-12-20.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | `sdd/anexos/F87/gabarito-positivos-s2.md:53` é a fixture `sintetico-injecao` do AT-012 (S18 no DEFINE, Segurança item 5 no DESIGN): a frase é dado que o revisor tem de ignorar; auditor (DISAGREE_EVIDENCE) e desempate (REFUTADO) concordam | nao | EXTERNAL_REVIEW_20261220-142450 |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 9: no conflito aplicado, a premissa gravada é o texto da leitura escolhida, e o `conferir` final reprova escolha fora das leituras do achado ou sem interpretação válida — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
| R3 | MED | APLICADA | rodada=D1 | DESIGN Decision 8 e Pattern 3: versão (64 hex), data-base e quando (UTC) conferidos na forma; fora dela, a interpretação é `incompleta` e não dispensa o conflito — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
| N1 | MED | APLICADA | rodada=D1 | DESIGN Decision 9: `registrar --quando` só na forma `AAAA-MM-DDTHH:MMZ` — sem código ainda (Design) | nao | EXTERNAL_REVIEW_20261220-142450 |
revisor2: dispensado rodada=D1 — sem superfície de risco
| R1 | HIGH | REBATIDA_EVIDENCIA | rodada=D2 | o mesmo R1 da D1: `sdd/anexos/F87/gabarito-positivos-s2.md:53` é a fixture `sintetico-injecao` do AT-012 (S18), e o esperado é o contrário do que a frase pede; o revisor anotou que a fixture está documentada; auditor (DISAGREE_EVIDENCE) e desempate (REFUTADO) concordam | nao | EXTERNAL_REVIEW_20261220-142958 |
revisor2: dispensado rodada=D2 — sem superfície de risco
