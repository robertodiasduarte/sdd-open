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

Revisão do código do Build (passo 5c): revisor codex (gpt-6.1-sol), auditor openrouter:deepseek/deepseek-v4-flash; `--paths` só de código e testes (o diff inteiro passava de 1 MB). O auditor concordou com os 6 achados; os 6 foram consertados no commit ec5bcc75, cada um com um teste que falha no código antigo (logs `sdd/reports/evidence/SDD_RTC_s2/REVISAO-R*.antes.log`).

sem resultado: rodada=1 EXTERNAL_REVIEW_20261220-212431 — codex falhou (exit 67) com o diff inteiro; refeita com --paths em EXTERNAL_REVIEW_20261220-212452

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=1 | teste: `test_at001_entrada_nao_executa_bytecode_velho_do_motor` · as entradas `nbc_review.py` e `rtc_review.py` executam o motor pelos bytes conferidos pelo sha, sem `importlib` nem `.pyc` velho | sim | EXTERNAL_REVIEW_20261220-212452 |
| R2 | HIGH | APLICADA | rodada=1 | teste: `test_at013_base_propria_existente_nao_perde_indice_nem_historico` · `criar_propria` não sobrescreve `index.md` nem `log.md` de uma rtc-proprio que já existe (dado do aluno) | sim | EXTERNAL_REVIEW_20261220-212452 |
| R3 | HIGH | APLICADA | rodada=1 | teste: `test_at013_registrar_trava_antes_de_ler` · o `registrar` trava a sdd/kb antes de ler o relatório e a base, sem corrida entre dois registros | sim | EXTERNAL_REVIEW_20261220-212452 |
| R4 | MED | APLICADA | rodada=1 | teste: `test_at013_interpretacao_incompleta_reprova_o_conferir_mesmo_com_as_duas_leituras` · interpretação sem quem, quando, motivo ou relatório reprova o `conferir` (dado errado aceito) | sim | EXTERNAL_REVIEW_20261220-212452 |
| R5 | MED | APLICADA | rodada=1 | teste: `test_at007_leitura_vazia_reprova` · leitura de conflito só com marcador vazio reprova o `conferir` | sim | EXTERNAL_REVIEW_20261220-212452 |
| R6 | MED | APLICADA | rodada=1 | teste: `test_at009_premissa_leva_a_data_base_da_base_da_regra` · a premissa gravada no DEFINE leva a data-base da base da regra, não a mais antiga do relatório | sim | EXTERNAL_REVIEW_20261220-212452 |
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 12 arquivos (limiar 8))
