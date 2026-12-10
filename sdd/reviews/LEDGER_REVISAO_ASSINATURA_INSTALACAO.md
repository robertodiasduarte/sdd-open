# Ledger da revisão — ASSINATURA_INSTALACAO

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash.
Rodada D1, do DESIGN (US$ 0,0022). Os 8 achados da revisão fresca com execução estão no Advisor Ledger do DESIGN.

Rodada 1, do código (US$ 0,0041): 1 achado grave, o auditor concordou; aplicado.

revisor2: dispensado rodada=D1 — sem superfície de risco
revisor2: dispensado rodada=1 — sem superfície de risco (regra antiga: 20 arquivos (limiar 8))

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | redação da Decision 4 do DESIGN: a mesma lista de instaláveis dos 2 lados; o código já nasceu assim | nao | EXTERNAL_REVIEW_20261209-165002 |
| R1 | HIGH | APLICADA | rodada=1 | teste: tests/test_f55_assinatura_instalacao.py::AT006_Reprova.test_pasta_a_mais_sem_permissao_reprova_sozinha · a pasta que não dá para abrir entra na lista e reprova | sim | EXTERNAL_REVIEW_20261209-211143 |
