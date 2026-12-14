# Ledger da revisão — ASSINATURA_EM_TODA_SKILL

> Uma linha por achado decidido, de todas as rodadas da revisão adversarial desta frente. Conferido por
> `bash sdd/bin/ledger-revisao-lint.sh`. Critério da coluna `dano`: `sdd/review/CRITERIO_DANO.md`.

Engines: revisor codex (gpt-6.1-sol), 2º revisor claude (claude-opus-5-5), auditor openrouter deepseek-v4-flash.

Rodada D1, do DEFINE e do DESIGN (US$ 0,4596): o codex saiu em 28 s sem achados (não conta como revisão); o 2º
revisor achou 2 leves e o auditor 1 novo. A 1ª tentativa (EXTERNAL_REVIEW_20261213-211625) parou sem o auditor, por
falta da chave no ambiente; os 5 achados do 2º revisor nela foram tratados antes da D1 (commit 79c6af2: gate com o
`test_gerar_starter`, texto do AT-006, Status, A-002 conferida em `bin/sdd-open.sh:771-772`, epoch no futuro).

sem resultado: rodada=D1 EXTERNAL_REVIEW_20261213-211625 — o auditor parou por falta da chave no ambiente; achados tratados no commit 79c6af2

| achado | sev | veredito | rodada | evidência | dano | revisão |
|---|---|---|---|---|---|---|
| R1@claude | LOW | APLICADA | rodada=D1 | DEFINE: Out of Scope e AT-010 dizem que o aviso de versão da sdd-new-session e da sdd-release deixa de se repetir na mesma resposta (escopo da frente: abertura e aviso de versão) | nao | EXTERNAL_REVIEW_20261213-211848 |
| R2@claude | LOW | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/abertura.sh, `versao_de`: o sed só devolve `version: "X.Y.Z"` com dígitos; fora disso, vazio e nenhum aviso | nao | EXTERNAL_REVIEW_20261213-211848 |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=D1 | sdd/bin/abertura.sh, `versao_de`: arquivo ausente ⇒ vazio ⇒ sem aviso; teste: `test_skill_fora_do_projeto_nao_avisa` | nao | EXTERNAL_REVIEW_20261213-211848 |
