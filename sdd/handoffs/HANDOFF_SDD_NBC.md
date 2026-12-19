# HANDOFF: Revisão das NBC no DEFINE (F79, fatia 1 de 2: a skill sdd-nbc-review)

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_NBC |
| **Código** | F79.1 |
| **Objetivo** | o aluno contador ter, depois do Define, uma revisão dos requisitos contábeis do DEFINE contra as Normas Brasileiras de Contabilidade, decidindo ele achado a achado |
| **Status** | 🚢 fatia 1 publicada (v2.62.0); fatia 2 planejada |
| **Última sessão** | 2026-12-19 |
| **Branch / pasta** | `sdd-nbc` · `~/rdd-worktrees/sdd-open-sdd-nbc` |
| **Artefatos** | `sdd/features/BRAINSTORM_SDD_NBC.md` · `sdd/features/DEFINE_SDD_NBC.md` · `sdd/features/DESIGN_SDD_NBC.md` · `sdd/reports/BUILD_REPORT_SDD_NBC.md` · `sdd/reviews/LEDGER_REVISAO_SDD_NBC.md` · `sdd/reviews/AVALIACAO_SDD_NBC_20261218-ciclo1.md` a `ciclo6.md` |
| **Verify Gate** | exit 0 sobre o código final (4.389 testes, 11 pulados), no terminal do Roberto (`DRIVE-gate-r6.log`) |
| **Curadoria** | na fila: `sdd/curadoria/fila/SDD_NBC/20261219T132852Z` (9 deltas, 0 candidatos) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-19 · s1 · 2.62.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.62.0 no mesmo commit) · trilha completa · 5a5335b4
<!-- publicado:fim -->

## Feito

- **s1 (v2.62.0):** skill `sdd-nbc-review` 1.0.0 e as 9 bases NBC em `sdd/kb/nbc-*`. A skill instala as bases no projeto do aluno na 1ª vez (depois são dele), guarda o escopo em `sdd/NBC_ESCOPO.md`, um revisor fresco dá um veredito por AT, o script `nbc_review.py` confere cada regra citada e dispara o alarme quando um DEFINE com termo contábil sai como "não se aplica". Gabarito de 10 casos (3 reais do curso, 7 sintéticos), 10 de 10. A Release v2.62.0 saiu em 2026-12-19, às 15h10 (run 50493143560 do `release.yml`, verde).

## Decidido pelo agente (sem perguntar; dizer se algum não vale)

- Desempate da revisão externa desligado na 3ª rodada: o `codex` estava sem crédito e falhou na 2ª.
- Numerar a versão como 2.62.0 (skill nova, sem quebra).
- Juntar a `main` na branch duas vezes durante a release (só o roteiro mudou: F80 a F82), sem refazer o Verify Gate.

## Falta

- ✨ **Fatia 2:** atualização periódica da base mãe das NBC (`bash sdd/bin/roadmap.sh fatias F79`).
- ✨ **Revisão externa, para a s2:** o veredito "fora da jurisdição" não passa pelo alarme de termos contábeis; a fronteira não vigia a skill instalada fora do projeto.
- ✨ **Pontos que só o revisor pega:** nome de campo como `receita_bruta`, o verbo "debitar" e data impossível no escopo.
- 🐛 **Código de revisão com letras de família da base (ex.: `REV-02`)** é lido como regra citada e reprova o relatório; a mensagem diz o que corrigir.
- ✨ **O mapa do caminho do guia do aluno** (`docs/pt-BR/guia-do-aluno.md`) não mostra a `sdd-nbc-review`.
- ✨ **AT-009 do caso real do Conciliador:** o gabarito aceita "de acordo" ou "incompleto"; o Roberto pode pedir só "de acordo".
- 🐛 **`test_python_resolver` trava dentro do Claude Code** (protetor do `rm`); o Verify Gate segue rodando no terminal do Roberto.
- 🐛 **A evidência bruta não foi anexada à Release:** o GitHub recusa anexo em release imutável (`HTTP 422: Cannot upload assets to an immutable release`), então o `anexar-bruto.sh` nunca funciona neste repositório. O bruto continua em `sdd/reports/evidence/SDD_NBC/bruto/` (os CPF e CNPJ gerados pelo avaliador no AT-009 foram mascarados). O script precisa anexar antes de a Release ser publicada, ou o passo sair do fluxo.
- 🐛 **O publish-gate do push falhou no macOS** (run 50493146065), como no commit do roteiro anterior (run 50490780638, `test_f75_chave_e_data`, intermitente); a Release saiu porque o `release.yml` passou.
- 🧹 A fila da curadoria passou do limite: quando puder, rode o lote da `sdd-playbook`.

## Definition of Done

- [x] AT-001 a AT-013 verdes (51 testes), cada um com o vermelho antes gravado
- [x] Gabarito 10 de 10
- [x] Verify Gate em 0 sobre o código publicado
- [x] Avaliador de contexto fresco: ciclo 6 PASS
- [x] Revisão externa conferida sobre o código final (3 rodadas; 1 bug corrigido, o resto rebatido ou levado para a s2)
- [x] Release v2.62.0 publicada no GitHub (workflow `release.yml`, commit `0a74c26a`), 2026-12-19 às 15h10
- [ ] Fatia 2

## ⛔ Landmines desta feature

- As bases do aluno nunca são sobrescritas pela skill; a s2 atualiza a base mãe e só avisa o aluno.
- O alarme separa o órgão da conta só por "Receita Federal/Estadual/Municipal" (decisão do Roberto, D6): não afrouxar para "a Receita".
- Conferir id de regra em todo o relatório exige filtrar pela família (TG, ITG, CTG, OTCFC, REV), senão SAF-T, UTF-8 e SHA-256 reprovam relatório válido.
- Ids da NBC TG 48 têm ponto (`TG48-3.1.1-…`).
- A revisão externa do diff inteiro com as 9 bases custa perto de US$ 10 com o 2º revisor.

## Eventos

- 2026-12-19 — Roberto: "sim, pode publicar a v2.62.0".
- 2026-12-19 — Roberto: "sigo as recomendacoes" (rebater o apontamento da fixture do AT-012; revisão nova sem o 2º revisor).
- 2026-12-18 — Roberto autorizou os ciclos 3 a 6 do avaliador e decidiu a regra do órgão "Receita" (D6).
- 2026-12-18 — Verify Gate rodado no terminal do Roberto (r3 a r6) por causa do protetor do `rm`.

## Veredito

- v2.62.0: CONCERNS (avisos no `s1_v2.62.0.yaml`), estado parcial (fatia 1 de 2).

## Prompt de retomada

```text
Frente F79 (revisão das NBC no DEFINE, SDD Open), fatia 2: atualização periódica da base mãe das NBC. Leia `sdd/handoffs/HANDOFF_SDD_NBC.md` (Falta e Landmines) e `bash sdd/bin/roadmap.sh fatias F79`. Comece pela `sdd-brainstorm`.
```
