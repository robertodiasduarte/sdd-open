# Ledger da revisão — SDD_DESIGN_CONFERIDO_s2

> Revisão do DESIGN: revisor `codex` (gpt-6.1-sol), auditor `openrouter:deepseek/deepseek-v4-flash`, desempate
> `claude` (claude-opus-5-5) no R1 (PROCEDE). Primeiro ledger com a coluna `classe` (a s2 a introduz; o lint aceita o
> cabeçalho de 8 colunas depois do Build desta fatia).

revisor2: dispensado rodada=D1 — sem superfície de risco

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decision 5: o hash sai dos bytes lidos antes e depois de `congelar()`; diferença ⇒ 64 sem pasta (o auditor rebateu, o desempate deu PROCEDE) | nao | EXTERNAL_REVIEW_20261222-152737 | contradiz-contexto |
| R2 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decision 5 e Pattern 2: `design_sha256 : <nome>=<hash>` por DESIGN; nome ausente no META conta como diferente | nao | EXTERNAL_REVIEW_20261222-152737 | contradiz-contexto |
