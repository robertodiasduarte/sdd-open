# HANDOFF: RULE_MAP da sdd-kb sem "em vigor" (F81, hotfix da issue #51)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | HOTFIX_KB_RULE_MAP_EM_VIGOR |
| **Código** | F81.1 |
| **Objetivo** | o RULE_MAP de uma KB normativa parar de dizer "em vigor" para regra que ninguém conferiu (premissa, não confirmada ou que começa no futuro) |
| **Status** | ✅ publicada (v2.62.1) |
| **Última sessão** | 2026-12-19 |
| **Branch / pasta** | `hotfix-kb-rule-map-em-vigor` · `~/rdd-worktrees/sdd-open-hotfix-kb-rule-map-em-vigor` |
| **Artefatos** | `sdd/archive/HOTFIX_KB_RULE_MAP_EM_VIGOR/DEFINE_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` · `sdd/archive/HOTFIX_KB_RULE_MAP_EM_VIGOR/DESIGN_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` · `sdd/archive/HOTFIX_KB_RULE_MAP_EM_VIGOR/BUILD_REPORT_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` · `sdd/archive/HOTFIX_KB_RULE_MAP_EM_VIGOR/LEDGER_REVISAO_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` |
| **Verify Gate** | exit 0 sobre o código final (`GATE-release.log`); suíte inteira 4.398 testes, 1 falha do ambiente da sessão |
| **Curadoria** | na fila: `sdd/curadoria/fila/HOTFIX_KB_RULE_MAP_EM_VIGOR/20261219T183758Z` (3 deltas, 1 candidato) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-19 · s1 · 2.62.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main; a tag v2.62.1 nasce no job release) · trilha completa · f6fc88b9
<!-- publicado:fim -->

## Feito

- **s1 (v2.62.1):** sdd-kb 2.3.4. Sem `vigencia.ate`, a célula Vigência diz "`<de>` → sem termo final", para todo status e toda data de início, sem ler relógio; o cabeçalho ganha a legenda de que `premissa` e `nao-confirmado` não se aplicam sem ressalva escrita. Validador, referência, exemplo e o padrão "conferir vigência" acertados. As 9 bases `sdd/kb/nbc-*` e a semente da sdd-nbc-review (1.0.1) regeradas. Release v2.62.1 publicada em 2026-12-19 às 17h13 (run da release das 17h13 de 19/12 do `release.yml`, verde, commit `04ff6b8e`).

## Decidido pelo agente (sem perguntar; dizer se algum não vale)

- Regerar as 9 bases NBC e a semente da sdd-nbc-review nesta frente (o raio de impacto achou as duas no formato antigo), com o bump para 1.0.1 e o AT-009 prendendo isso.
- Cancelar o run 50511711693 do `release.yml` (commit 45405df7): reprovado no Windows e segurando a fila do run seguinte.

## Falta

- 🐛 **O `release.yml` não dispara com conserto só de teste ou documento** e não aceita disparo manual (`workflow_dispatch`); a v2.62.1 só saiu com uma linha nova no CHANGELOG da sdd-kb. Na fila como **F84** (`bash sdd/bin/roadmap.sh ficha F84`).
- 🐛 **Teste novo que compara arquivo byte a byte precisa rodar no Windows antes do push:** o AT-007 reprovou no CI (fatias 3 e 11) porque o `write_text` grava `\r\n` lá.
- 🐛 **`test_python_resolver.Limpeza` reprova dentro do Claude Code** (guarda do `rm` no PATH); passa com o PATH do sistema. Na fila como **F85**.
- ✅ **sdd-starter e repositório Wordpress:** feitos em 2026-12-19. O sdd-starter v1.6.1 saiu gerado da v2.62.1; o Wordpress foi atualizado para a v2.62.1, com o RULE_MAP da KB normativa dele regerado.
- ✨ **Toda KB normativa dos projetos** reprova no validador até regerar o RULE_MAP (comando no CHANGELOG da sdd-kb 2.3.4).
- 🧹 A fila da curadoria tem 17 publicações esperando o lote da sdd-playbook: numa sessão própria (`/sdd-new-session`), "rode o lote da curadoria".

## Definition of Done

- [x] AT-001 a AT-009 verdes, cada um com o vermelho antes gravado, e 3 sabotagens acusadas
- [x] Verify Gate em 0 sobre o código final
- [x] Avaliador de contexto fresco: PASS
- [x] Revisão externa sem achado pendente (3 rodadas; N1 e R1 rebatidos com evidência)
- [x] Release v2.62.1 publicada no GitHub, 2026-12-19 às 17h13

## ⛔ Landmines desta feature

- O RULE_MAP é conferido byte a byte pelo validador: nada nele pode depender da data de hoje ou da de geração.
- Mudar o formato do RULE_MAP obriga a regerar as bases `sdd/kb/nbc-*` e a semente da sdd-nbc-review (`nbc_review.py semente .`), senão quebra o consumidor.

## Eventos

- 2026-12-19 — Roberto: issue #51 respondida e fechada; sdd-starter e Wordpress liberados e feitos; F84 e F85 na fila.
- 2026-12-19 — Roberto: "Pode" (acrescentar a linha do Windows ao CHANGELOG da sdd-kb e fazer o push que dispara a release).
- 2026-12-19 — Brief da frente com a release autorizada de antemão quando tudo estivesse ok.

## Veredito

- v2.62.1: CONCERNS (avisos no `s1_v2.62.1.yaml`), estado shipado.

## Prompt de retomada

```text
Frente F81 (RULE_MAP da sdd-kb sem "em vigor") publicada na v2.62.1. Leia `sdd/handoffs/HANDOFF_HOTFIX_KB_RULE_MAP_EM_VIGOR.md` (Falta) para os consertos que sobraram.
```
