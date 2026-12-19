# HANDOFF: report-lint aceita a família arquivada (F82, hotfix da issue #50)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_REPORT_LINT_ARQUIVO |
| **Código** | F82.1 |
| **Objetivo** | a 2ª release de uma feature arquivada parar de reprovar no report-lint com "[avaliação ausente]" |
| **Status** | ✅ publicada (v2.62.2) |
| **Última sessão** | 2026-12-19 |
| **Branch / pasta** | `hotfix-report-lint-arquivo` · `~/rdd-worktrees/sdd-open-hotfix-report-lint-arquivo` |
| **Artefatos** | `sdd/archive/HOTFIX_REPORT_LINT_ARQUIVO/DEFINE_HOTFIX_REPORT_LINT_ARQUIVO.md` · `sdd/archive/HOTFIX_REPORT_LINT_ARQUIVO/DESIGN_HOTFIX_REPORT_LINT_ARQUIVO.md` · `sdd/archive/HOTFIX_REPORT_LINT_ARQUIVO/BUILD_REPORT_HOTFIX_REPORT_LINT_ARQUIVO.md` · `sdd/archive/HOTFIX_REPORT_LINT_ARQUIVO/LEDGER_REVISAO_HOTFIX_REPORT_LINT_ARQUIVO.md` |
| **Verify Gate** | exit 0 sobre o código final (`DRIVE-gate-r5.log`): 4.411 testes, 11 pulados |
| **Curadoria** | na fila: `sdd/curadoria/fila/HOTFIX_REPORT_LINT_ARQUIVO/20261219T215644Z` (6 deltas, 1 candidato) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-19 · s1 · 2.62.2 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main; a tag v2.62.2 nasce no job release) · trilha completa · f4883013
<!-- publicado:fim -->

## Feito

- **s1 (v2.62.2):** o `sdd/bin/report-lint.py` procura o DEFINE, o DESIGN e a avaliação (citada como evidência, no veredito e na prova de existência) também em `sdd/archive/{F}/` e na pasta do nome sem `_S<n>`. A pasta de trabalho vem antes da arquivada, e o nome exato antes da fatia irmã. A pasta de outra feature não conta. As 3 features arquivadas reais (UPGRADE_PROJETO_ATRASADO, AVISO_ASSINATURA_CODIGO_FONTE, CHAVE_SEM_ECO_E_TESTES_DE_DATA) saem VERDE. Reimplementação do patch da issue #50, contribuído por @pauloferreiracontabil. Teste novo: `tests/test_report_lint_arquivo.py` (13 testes).

## Decidido pelo agente (sem perguntar; dizer se algum não vale)

- Aplicar os 2 achados da revisão externa (R1 HIGH: DEFINE ou DESIGN arquivado passava à frente do vivo; R1@claude MED: fatia irmã passava à frente do nome exato arquivado), cada um com teste.
- Dos 13 scripts de `sdd/bin` que citam `sdd/features` ou `sdd/reviews`, nenhum quebra a 2ª release de feature arquivada; a lista com o motivo de cada um está no `## Raio` do DESIGN e no BUILD_REPORT.
- Deixar a dica `git add -f sdd/reviews/<nome>` como está, mesmo quando a avaliação ignorada está no arquivo: o exit fica certo e o caso não acontece hoje.

## Falta

- 🐛 **A prova de existência da avaliação é só pelo nome do arquivo:** a avaliação arquivada da release anterior vale para a release nova da mesma feature (limitação registrada no DEFINE).
- 🐛 **BUILD_REPORT de fatia em minúscula (`_s<n>`, F36 e F41)** continua reprovando no report-lint, como antes.
- 🐛 **`test_python_resolver.Limpeza` reprova dentro do Claude Code** (guarda do `rm` no PATH); o teste final desta frente rodou com a guarda fora do PATH, por autorização do Roberto.
- ✨ **sdd-starter e repositório Wordpress** recebem a correção a partir da v2.62.2.
- ✨ **Responder a issue #50** com o texto do relatório final (o Roberto posta).
- 🧹 A fila da curadoria tem 18 publicações esperando o lote da sdd-playbook.

## Definition of Done

- [x] AT-001 a AT-006 verdes, cada um com o vermelho antes gravado, e 6 sabotagens acusadas
- [x] Verify Gate em 0 sobre o código final
- [x] Avaliador de contexto fresco: PASS
- [x] Revisão externa sem achado pendente (3 rodadas; R1 e R1@claude aplicados com teste)
- [x] Release v2.62.2 publicada no GitHub, 2026-12-19 às 20h30 (run 50544734915 do `release.yml`, verde, commit `f4883013`)

## ⛔ Landmines desta feature

- Busca em várias pastas pede ordem explícita: pasta antes de nome, e o glob aberto por último; senão um documento arquivado ou de fatia irmã passa à frente do vivo.

## Eventos

- 2026-12-19 — Roberto: "2" (rodar aqui o teste final do drive com a guarda do `rm` fora do PATH).
- 2026-12-19 — Brief da frente com a release autorizada de antemão quando tudo estivesse ok.

## Veredito

- v2.62.2: CONCERNS (avisos no `s1_v2.62.2.yaml`), estado shipado.

## Prompt de retomada

```text
Frente F82 (report-lint aceita a família arquivada) publicada na v2.62.2. Leia `sdd/handoffs/HANDOFF_HOTFIX_REPORT_LINT_ARQUIVO.md` (Falta) para o que sobrou.
```
