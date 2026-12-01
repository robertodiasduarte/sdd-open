# HANDOFF: F36 Conferência automática do app publicado (`seguranca-app.sh`)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Objetivo** | O modo app publicado da `sdd-seguranca` deixa de ser todo à mão: um script lê o que qualquer visitante recebe e dá a nota pelo valor; a ficha fala só do que é da frente |
| **Status** | ✅ DoD fechado — `v2.35.0` publicada em 2026-12-01 (`04739ef`; Release conferida: `shasum -c` OK, `VERSION` = `v2.35.0`, script e `## Sondas` no pacote, documentos fora); veredito 🟡 CONCERNS; a S2 (o banco visto de fora) é a próxima versão desta frente |
| **Última sessão** | 2026-12-01 |
| **Branch / pasta** | `f36-seguranca-app` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f36-seguranca-app` (nunca enviada; a release aterrissou como um commit único) |
| **Artefatos** | `sdd/archive/F36_SEGURANCA_APP/` (ESCOPO, BRAINSTORM, DEFINE 1.3, DESIGN 1.1, BUILD_REPORT, governança, ledger da revisão) · ledger `sdd/releases/F36_SEGURANCA_APP/s1_v2.35.0.yaml` · evidência `sdd/reports/evidence/F36_SEGURANCA_APP/` |
| **Verify Gate** | 🟢 0 com `--strict` (3.293 testes, 6 pulados; `evidence/F36_SEGURANCA_APP/GATE-v2.35.0.log`); suíte do GitHub verde no commit único, Windows inclusive |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-01 · s1 · 2.35.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.35.0 no commit) · trilha completa · 04739ef
<!-- publicado:fim -->

## Feito

- `sdd/bin/seguranca-app.sh`: 19 sondas (S13 pelo valor, S14, S15, S11 no JS, S23, S24), nota A+ a F e nota por
  presença, relatório mascarado e escapado, `--ficha` com `--commit`; fichas S23 e S24 e a seção `## Sondas`.
- `sdd-seguranca` 1.1.0 (modo app publicado e linha `(segurança) gatilhos:`), `sdd-release` 2.23.0 (item 10, duas
  paradas, item 14 sem a linha fixa), starter, docs EN e PT, `cli-conventions`, READMEs e `MANIFEST.txt`.
- 42 testes, 7 sabotagens; revisão do DESIGN e 4 rodadas do código (41 aplicados, 4 rebatidos); raio de impacto com 2
  quebras consertadas (`evidence/F36_SEGURANCA_APP/RAIO.md`).

## Falta

🐛 bug fix
- Nenhum conhecido.

✨ melhoria
- **S2 desta frente:** S01, S03, S04 e S08 vistos de fora com a chave pública que a página carrega (Supabase local de
  teste); `/.env` atrás de redirecionamento já é seguido, só dentro da lista.
- **D11, fora do Open:** rodar a ferramenta da plataforma privada contra `sdd/fixtures/seguranca-app/` e registrar
  aqui só a contagem de divergências.
- **Revisão externa dispensada na última versão** (D4): os consertos da rodada 4 e do raio de impacto não tiveram
  revisão externa própria; rodar uma revisão na próxima frente que tocar o `seguranca-app.sh`.
- **`sdd-define`, passo 12:** cita só recusado e adiado na sessão `### Segurança`, sem a linha de gatilhos (pede
  versão nova e o `web/MODO_WEB.md`).
- **Evals da skill:** `app-publicado-automatico` e `app-publicado-slot-vazio` ainda não executados em contexto novo.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- Curadoria: na fila (`sdd/curadoria/fila/F36_SEGURANCA_APP/20261201T030032Z`, 15 deltas, 2 candidatos). A fila
  passou do limite: rode o lote da `sdd-playbook`.

## Veredito

- 🟡 CONCERNS: revisão externa da última versão dispensada pelo Roberto depois do teto (D4), com motivo no ledger;
  slots vazios; avaliador N.A. (1 camada). Nenhum WAIVED.

## Histórico de slices

### Release s1 (`v2.35.0`) — 2026-12-01

- Gate `--strict` verde; suíte do GitHub verde num commit único (a fatia do Windows que caiu por erro 618 de
  infraestrutura rodou de novo e passou); raio de impacto com 2 quebras consertadas; chave inventada do teste mascarada
  nos logs de sabotagem. A suíte da publicação caiu 2 vezes pelo mesmo erro 618 de infraestrutura no Windows
  (nenhum teste falhou); o run da tag rodou de novo só as tarefas que falharam, com a tag e a `main` no mesmo commit.

### Build (sessão 1) — 2026-11-30

- Escopo, Brainstorm (D2: a skill lê a URL; D7: `## Sondas`), Define (12 ATs; governança 0 lacunas; segurança S10 e
  S17) e Design (8 decisões; revisão D1 com 6 achados aplicados).
