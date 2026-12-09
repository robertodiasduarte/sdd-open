# Ledger da revisão — ASSINATURA_SKILLS

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), auditor openrouter deepseek-v4-flash.
Rodada D1, do DESIGN (US$ 0,003): revisor sem achados (só documentos no diff); o auditor saiu fora do formato (aspas sem
escape no JSON dos vereditos), e as 2 notas HIGH dele foram lidas e aplicadas no DESIGN.

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 4 e Pattern 2: os 2 arquivos da Release baixados antes do `gh`, falha de download vira não conferida; teste: tests/test_f51_assinatura.py::AT006_NaoConferida.test_sem_atestado_na_release | sim | EXTERNAL_REVIEW_20261209-083655 |
| N2 | HIGH | APLICADA | rodada=D1 | DESIGN Decision 4 e Pattern 2: a ajuda do `gh` precisa ter `--bundle` e `--signer-workflow`, senão gh antigo; teste: tests/test_f51_assinatura.py::AT006_NaoConferida.test_gh_sem_signer_workflow | sim | EXTERNAL_REVIEW_20261209-083655 |
