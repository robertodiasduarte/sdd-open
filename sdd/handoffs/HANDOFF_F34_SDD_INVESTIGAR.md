# HANDOFF: F34 Investigação da frente (`sdd-investigar`)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Objetivo** | Antes de alterar um comportamento que já existe, o aluno investiga o próprio sistema (código e dados, só leitura) num documento temporário da frente, `INVESTIGACAO_{F}.md`, que o Brainstorm e o Define leem |
| **Status** | ✅ DoD fechado — `v2.34.0` publicada em 2026-11-30 (`13654df`; Release conferida: `shasum -c` OK, `VERSION` = `v2.34.0`, skill no pacote, documentos fora); veredito 🟡 CONCERNS |
| **Última sessão** | 2026-11-30 |
| **Branch / pasta** | `f34-sdd-investigar` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar` (nunca enviada; base `origin/main` = `4239d6c`) |
| **Artefatos** | `sdd/archive/F34_SDD_INVESTIGAR/` (ESCOPO, BRAINSTORM, DEFINE 1.2, DESIGN 1.3, BUILD_REPORT, governança, ledger da revisão) · ledger `sdd/releases/F34_SDD_INVESTIGAR/s1_v2.34.0.yaml` · evidência `sdd/reports/evidence/F34_SDD_INVESTIGAR/` |
| **Verify Gate** | 🟢 0 com `--strict` no código final (3.232 testes, 6 pulados; `evidence/F34_SDD_INVESTIGAR/GATE-v2.34.0.log`) — `sdd/bin/verify-gate.sh sdd/features/DEFINE_F34_SDD_INVESTIGAR.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-11-30 · s1 · 2.34.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.34.0 no commit) · trilha completa · 13654df
<!-- publicado:fim -->

## Feito

- Ver o bloco Publicado e o ledger; o detalhe está no BUILD_REPORT arquivado.

## Falta

🐛 bug fix
- **A11 parcial na pergunta 4** (`evidence/F34_SDD_INVESTIGAR/A11.md`): a skill não achou um escritor indireto do
  mesmo dado nem um contorno de gatilho por outro campo, mesmo com a varredura obrigatória. Vai para a **F37
  Contestador da investigação** (na fila, depois da F34): contestador e busca pelo nome da coluna sozinho, provados num
  outro caso às cegas.
- Job do macOS (bash 3.2) do run da tag ainda rodava quando a Release saiu (run 46500020916); o push na `main` (run
  46500016367) passou. Conferir o fim dele: `gh run view 46500020916`.

✨ melhoria
- `evals/cases.json` da skill: os 4 casos de oferta estão `nao_executado`; rodar numa sessão nova e marcar o resultado.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes ficam
  pulados em toda release do Open.
- Curadoria: na fila (`sdd/curadoria/fila/F34_SDD_INVESTIGAR/20261130T195300Z`, 24 deltas, 2 candidatos). A fila tem
  8 publicações esperando julgamento: rode o lote da `sdd-playbook`.

## Definition of Done

- [x] `sdd/bin/verify-gate.sh sdd/features/DEFINE_F34_SDD_INVESTIGAR.md` sai 0 (`--strict`, 3.232 testes)
- [x] `report-lint.py` sai 0
- [x] A11 rodada (2 execuções às cegas; parcial na pergunta 4; registrada em `A11.md`, release CONCERNS)
- [x] `v2.34.0` publicada com a Release conferida e o papel na `main`; F34 encerrada na fila (`8be1979`)

## ⛔ Landmines desta feature

- **Literais no pacote:** telefone, e-mail, CPF ou sequência longa de dígitos escritos por extenso em teste ou
  comentário derrubam o publish-gate, e o Verify Gate o roda antes da suíte. Monte as amostras em tempo de execução
  (`"9876" + "54321"`).
- **Sabotagem que ficou muda:** depois de acrescentar uma camada de defesa, refaça as sabotagens. A do comentário sem
  espaço deixou de pegar e foi trocada (DESIGN 1.2).
- **Testes de contagem e versão espalhados:** skill nova e versão nova derrubam 20+ arquivos de teste. Rode a suíte
  inteira **antes** do gate, ou o `-k` dos módulos `test_f1*`, `test_f2*`, `test_conversa`, `test_docs` e
  `test_skill_lint`.
- **A pasta temporária da sessão some:** o rascunho do BUILD_REPORT e o script `at.sh` se perderam uma vez. Grave o que
  importa no repositório.

## Casos e testes em aberto

- **A11:** parcial na pergunta 4 (escritor indireto e contorno de gatilho por outro campo); vai para a próxima frente (contestador).
- `evals/cases.json`: os 4 casos estão como `nao_executado` (avaliação de comportamento do agente, fora do gate).

## Eventos

- 2026-11-29 — Escopo e brainstorm (D1 a D11) fechados com o Roberto; D2 mudou para "não trava, só avisa".
- 2026-11-30 — F33 encerrada na `main` (`4239d6c`): o ⛔ do Build foi liberado e a branch, rebaseada.
- 2026-11-30 — Roberto pediu o pipeline até a release; decisões de rotina pela recomendação.
- 2026-11-30 — A revisão externa D1 não rodou (`OPENROUTER_API_KEY` ausente); revisões em contexto fresco no lugar.
- 2026-11-30 — Sessão encerrada a pedido do Roberto durante a 2ª passada do gate (interrompida, log descartado).
- 2026-11-30 — A11 autorizada pelo Roberto (só leitura, caso entre as 10 últimas frentes do privado); 1ª execução às cegas perdeu 2 caminhos na pergunta 4; por decisão dele, a pergunta 4 virou varredura obrigatória (`8185db7`); 2ª execução ainda perdeu os 2. Decisão: publicar a `v2.34.0` com CONCERNS e o contestador vira a próxima frente (`evidence/F34_SDD_INVESTIGAR/A11.md`).
- 2026-11-30 — Publicada a `v2.34.0` (`13654df`), F37 incluída na fila (`a986e6d`), F34 encerrada (`8be1979`).
- 2026-11-30 — Retomada: AT-010 gravado (205 testes, verde antes e depois), gate verde em `2e71106`, BUILD_REPORT Complete.

## Veredito

- 🟡 CONCERNS: A11 parcial na pergunta 4 (vai para a F37); slots de lint, smoke e drift vazios no repositório;
  avaliador N.A. (1 camada). Revisão externa conferida (`EXTERNAL_REVIEW_20261130-160456`, diversidade modelo;
  rodada 1 com R1 e R2 aplicados e R3 rebatido, rodada 2 sem achados). Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.34.0`) — 2026-11-30

- Revisão externa (2 rodadas, US$ 0,23), raio de impacto limpo, gate `--strict` verde; A11 parcial registrada; CONCERNS.

### Build (sessão 1) — 2026-11-30

- Brainstorm, Define (governança 0 lacunas; segurança S18, S20, G14 e G16) e Design (revisão fresca com 12 achados)
  feitos; Build com 53 testes, 5 sabotagens e revisão do código (10 defeitos consertados).
- A 1ª passada do gate deu 3.226 testes com 2 falhas (ordem do README, `test_f21_textos`), consertadas; a 2ª foi
  interrompida pelo fim da sessão.
