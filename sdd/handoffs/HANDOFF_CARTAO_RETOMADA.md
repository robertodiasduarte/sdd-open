# HANDOFF: Cartão de retomada (F78, fatia 1 de 2: o cartão a pedido)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTAO_RETOMADA |
| **Código** | F78.1 |
| **Objetivo** | quem volta de uma interrupção saber, em segundos, a frente, para quê, a fatia, a fase e a tarefa em andamento |
| **Status** | 🚢 fatia 1 publicada (v2.61.0); fatia 2 em espera por decisão do Roberto (DEC-1, 2026-12-18) |
| **Última sessão** | 2026-12-18 |
| **Branch / pasta** | `f78-cartao-de-retomada` (pasta e branch local removidas em 2026-12-18; a sessão nova as recria) |
| **Artefatos** | `sdd/features/BRAINSTORM_CARTAO_RETOMADA.md` · `sdd/features/DEFINE_CARTAO_RETOMADA.md` · `sdd/features/DESIGN_CARTAO_RETOMADA.md` · `sdd/reports/BUILD_REPORT_CARTAO_RETOMADA.md` · `sdd/reviews/LEDGER_REVISAO_CARTAO_RETOMADA.md` |
| **Verify Gate** | `--strict` exit 0 sobre `d0aa0648` (4.338 testes, 11 pulados), no terminal do Roberto |
| **Curadoria** | na fila: `sdd/curadoria/fila/CARTAO_RETOMADA/20261217T190732Z` (9 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-17 · s1 · 2.61.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.61.0 no mesmo commit) · trilha completa · c7659c78
<!-- publicado:fim -->

## Feito

- **s1 (v2.61.0, commit `c7659c78`):** `sdd/bin/cartao.sh`, só leitura e sem rede; "voltei" e "onde estou" mostram o cartão antes da fila (`sdd-roadmap` 1.11.0); o Build grava a lista de progresso em todo modo (`sdd-build` 2.22.0). A Release v2.61.0 saiu em 2026-12-17, às 18h19 (runs 50134171397, 50134170925 e o publish-gate 50134171460, todos verdes).

## Decidido pelo agente (sem perguntar; dizer se algum não vale)

- Trocar o revisor externo: o `codex` estava sem cota; a revisão rodou com `deepseek/deepseek-v4-pro` e o auditor `qwen/qwen3.7-plus`, pela OpenRouter.
- Rebater os 4 achados da revisão, com a evidência no ledger, sem mudar o código.
- Numerar a versão como 2.61.0 (função nova, sem quebra).

## Falta

- ✨ **Antes da fatia 2, mostrar o cartão a 2 ou 3 alunos:** os testes provam que ele diz o que está registrado, não que ajuda quem volta.
- ✨ **Fatia 2:** palavras simples no DEFINE e no manifest, e o cartão na abertura de fase e de tarefa.
- 🐛 **`test_python_resolver.Limpeza` trava dentro do Claude Code:** o `rm` da sessão é um protetor que procura "o próximo `rm` do PATH" e, no PATH restrito do teste, acha o atalho que aponta para ele mesmo. Já tinha aparecido na v2.60.1. O teste precisa deixar de depender do `rm` da sessão.
- 🐛 **`test_f75_chave_e_data` é intermitente no macOS do GitHub** (Ctrl-C ignorado; run 50107365554 do `publish-gate`): pode reprovar uma release sem defeito nela.
- 🐛 **Frente encerrada cuja branch segue na fila** aparece no cartão como "ainda não começou".
- ✨ **Fila com erro de formato não é avisada no cartão:** ele cai no cartão menor sem dizer por quê.
- ✨ **O arquivamento da `sdd-release` não cita o `PROGRESS_<FEATURE>.md`:** a lista de progresso fica para trás quando a feature encerra.
- ✨ **Modo web:** o molde em tabela, sem caixinhas, não alimenta a tarefa do cartão.
- ✨ **A linha da fatia leva junto "depois de s1"**, texto que não ajuda quem retoma.
- ✨ **O AT-009 só confere o texto das skills,** não o comportamento do agente.
- 🧹 A fila da curadoria tem 14 publicações esperando julgamento: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] AT-001 a AT-010 verdes e 8 sabotagens pegas
- [x] Verify Gate `--strict` em 0 sobre o código publicado
- [x] Revisão externa conferida sobre o código final (3 rodadas, 0 graves abertos)
- [x] Release v2.61.0 publicada no GitHub (workflow `release.yml`), 2026-12-17 às 18h19
- [ ] Fatia 2

## ⛔ Landmines desta feature

- O Verify Gate roda num terminal fora do Claude Code enquanto o 🐛 do `test_python_resolver` não for consertado; não tire o protetor do `rm` do PATH para passar.
- A suíte inteira leva pouco mais de 1 hora; não mexa na pasta enquanto ela roda.
- O `cartao.sh` só conta o `PROGRESS` que esta branch mudou: um antigo da `main` não reabre o Build.

## Eventos

- 2026-12-18 — Roberto: "a fatia 2 não será feita agora. vou avaliar primeiro." Decisão gravada na fila (DEC-1); a próxima ação da F78 diz que a s2 está em espera. Pasta e branch local removidas; as pastas da revisão externa (ignoradas pelo git) foram copiadas para `sdd/reports/reviews/` do clone principal.
- 2026-12-17 — Roberto: "execute o pipeline autonomo. release previamente autorizado" e "release, incluindo push, previamente autorizado quando tudo ok".
- 2026-12-17 — 1º Verify Gate vermelho pelo protetor do `rm`; o Roberto rodou o gate no próprio terminal e saiu verde.

## Veredito

- v2.61.0: CONCERNS (avisos no `s1_v2.61.0.yaml`), estado parcial (fatia 1 de 2).

## Prompt de retomada

```text
Frente F78 (cartão de retomada do SDD Open), fatia 2: palavras simples no DEFINE e no manifest, e o cartão na abertura de fase e de tarefa. Leia `sdd/handoffs/HANDOFF_CARTAO_RETOMADA.md` (Falta e Landmines) e `bash sdd/bin/roadmap.sh fatias F78`. A s2 está em espera (DEC-1 em `bash sdd/bin/roadmap.sh decisoes F78`): antes de começar, pergunte ao Roberto o resultado da avaliação do cartão da fatia 1 e se a s2 segue como planejada. Comece pela `sdd-brainstorm`.
```
