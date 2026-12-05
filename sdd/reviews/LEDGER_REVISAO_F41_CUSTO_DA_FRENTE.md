# Ledger da revisão — F41_CUSTO_DA_FRENTE (s2)

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial da s2. O ledger da s1 está em
> `sdd/archive/F41_CUSTO_DA_FRENTE/LEDGER_REVISAO_F41_CUSTO_DA_FRENTE.md`. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`, desempate `claude`.

revisor2: dispensado rodada=1 — sem superfície de risco

sem resultado: rodada=1 EXTERNAL_REVIEW_20261205-131412 — o auditor falhou em 68 s (exit 67, sem custo); uma chamada mínima à OpenRouter respondeu 200 em seguida e a rodada foi refeita

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@codex | MED | REBATIDA_EVIDENCIA | rodada=1 | sdd/config.yaml é local e não versionado: git status mostra ?? (fora do índice), nenhum commit da s2 o contém (git log origin/main..HEAD -- sdd/config.yaml vazio) e a release commita só pelo nome; entra no diff da revisão só porque o congelador inclui os não rastreados (o mesmo R2 das rodadas 2 e 3 da s1); auditor DISAGREE_EVIDENCE | nao | EXTERNAL_REVIEW_20261205-131637 |
