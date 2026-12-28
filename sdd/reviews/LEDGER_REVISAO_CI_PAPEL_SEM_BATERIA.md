# Ledger da revisão — CI_PAPEL_SEM_BATERIA

> Uma linha por achado decidido. Conferido por `bash sdd/bin/ledger-revisao-lint.sh`; critério da coluna `dano`:
> `sdd/review/CRITERIO_DANO.md`.

Revisor: openai/gpt-6.1-sol pela OpenRouter (o `codex` configurado está sem crédito desde 2026-12-22). Auditor:
deepseek/deepseek-v4-flash pela OpenRouter.

## DESIGN

sem achados: rodada=D1 EXTERNAL_REVIEW_20261228-110613
revisor2: dispensado rodada=D1 — sem superfície de risco
concluída: rodada=D1 design_sha256=ea876476fb1dbb68746973dc7d68d1cf01fb9a0dc7bb84e2d38ba3fd86b3978c EXTERNAL_REVIEW_20261228-110613

sem achados: rodada=D2 EXTERNAL_REVIEW_20261228-112057
revisor2: dispensado rodada=D2 — sem superfície de risco

## Código

2º revisor: claude (claude-fable-5-2), que entrou sozinho pela superfície de risco.

| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
|---|---|---|---|---|---|---|---|
| R1@claude | MED | REBATIDA_EVIDENCIA | rodada=1 | `scripts/bateria-da-main.py:56` consulta só execuções de `release.yml`, da tag, e a linha 66 exige o mesmo commit e o evento push; o `publish-gate.yml` não aparece no programa | nao | EXTERNAL_REVIEW_20261228-110616 | — |
| R2@claude | LOW | APLICADA | rodada=1 | teste: `test_at007_a_busca_acha_cada_forma_de_ler`; a busca passa a ver `ler(...)`, função do módulo que junta a raiz e `os.path.join` | nao | EXTERNAL_REVIEW_20261228-110616 | — |
| R3@claude | LOW | APLICADA | rodada=1 | teste: `test_at007_excecao_com_outra_caixa_e_codigo`; a exceção não olha mais a caixa das letras | nao | EXTERNAL_REVIEW_20261228-110616 | — |
| N1 | HIGH | REBATIDA_EVIDENCIA | rodada=1 | `.github/workflows/publish-gate.yml` não tem `concurrency`, então nenhum push cancela outro; o checkout sem `ref` traz o commit do próprio push, e `sdd/bin/docs-varredura.sh:7` varre os documentos da árvore, não o histórico | nao | EXTERNAL_REVIEW_20261228-110616 | — |
| N2 | MED | REBATIDA_EVIDENCIA | rodada=1 | `scripts/papel-sem-bateria.py:25` é lista de permissão com `fullmatch`: `sdd/features/`, `sdd/reports/` e as outras não estão nela e contam como código; provado em `test_at006_nome_so_parecido` | nao | EXTERNAL_REVIEW_20261228-110616 | — |
| R1@claude | HIGH | REBATIDA_EVIDENCIA | rodada=2 | o mesmo R1 da rodada 1, com a premissa ainda não lida pelo revisor: `scripts/bateria-da-main.py:56` consulta só o `release.yml`, da tag e do mesmo commit, e nunca o `publish-gate.yml`; o `paths:` do `release.yml` não tem a fila, então gravação da fila não o dispara | nao | EXTERNAL_REVIEW_20261228-111643 | — |
| N1 | MED | REBATIDA_EVIDENCIA | rodada=2 | `scripts/papel-sem-bateria.py:114` grava com `with`: falha ao gravar é exceção, o programa sai com erro e o `if` de `.github/workflows/publish-gate.yml:72` roda tudo; o próprio auditor conclui que o diff está seguro em cada cenário | nao | EXTERNAL_REVIEW_20261228-111643 | — |
concluída: rodada=D2 design_sha256=f259fac1083c3f12ac725ac2b3e45816e744d4fc9f1e3a07536ea62c9232435d EXTERNAL_REVIEW_20261228-112057
