# Ledger da revisão — SDD_DESIGN_CONFERIDO_s3

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta fatia. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`; lido por `bash sdd/bin/sdd-fluxo.sh loop --ledger` (as 4 primeiras células) e
> por `bash sdd/bin/eval-revisores.sh` (todas). Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Revisão do DESIGN: revisor `openrouter:openai/gpt-6.1-sol`, auditor `openrouter:deepseek/deepseek-v4-flash` (a conta do
Codex está sem crédito); teto de 3 rodadas. Ledger novo desta fatia: as rodadas começam em D1 (LM-083).

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, Decisions 1 e 2, Patterns 1 e 2: `caminhos_da_celula` troca `\` por `/` e normaliza com `posixpath.normpath`, então `.\supabase\migrations\1.sql` cai na regra (caso no AT-002) | nao | EXTERNAL_REVIEW_20261223-185147 | contradiz-contexto |
| N1 | HIGH | APLICADA | rodada=D1 | DESIGN v1.1, a mesma normalização tira o `./` do meio: `./supabase/./migrations/1.sql` cai na regra (caso no AT-002) | nao | EXTERNAL_REVIEW_20261223-185147 | — |
| R1 | HIGH | APLICADA | rodada=D2 | DESIGN v1.2, Decision 1 e Error Handling: `sdd/config.yaml` achado e ilegível reprova com "não consegui ler sdd/config.yaml" em vez de valer como "sem `layers:`" (caso no AT-002: config que é uma pasta) | nao | EXTERNAL_REVIEW_20261223-185618 | contradiz-contexto |
concluída: rodada=D3 design_sha256=27af43b639d34cefafdae04c2f1be0222637403c195f3d175ebc82a03c5aee7b EXTERNAL_REVIEW_20261223-190157
