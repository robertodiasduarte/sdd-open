# HANDOFF: F36 Conferência automática do app publicado (`seguranca-app.sh`)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F36_SEGURANCA_APP |
| **Objetivo** | O modo app publicado da `sdd-seguranca` deixa de ser todo à mão: um script lê o que qualquer visitante recebe e dá a nota pelo valor; a ficha fala só do que é da frente |
| **Status** | ✅ DoD fechado — `v2.36.0` (S2, o banco visto de fora) publicada em 2026-12-01 (`ba14d00`; Release conferida: `shasum -c` OK, `VERSION` = `v2.36.0`, script e skill 1.2.0 no pacote, documentos fora); veredito 🟡 CONCERNS; a frente segue em F36S3 (consertos do script) e F36S4 (auditor de skills) |
| **Última sessão** | 2026-12-01 |
| **Branch / pasta** | `f36-seguranca-app-s2` · `~/rdd-worktrees/sdd-open-f36-seguranca-app-s2` (a release aterrissou como um commit único; a suíte do GitHub rodou antes na branch `f36-s2-release-ci`) |
| **Artefatos** | `sdd/archive/F36_SEGURANCA_APP/` (S1 sem sufixo; S2 com `_s2`: BRAINSTORM, DEFINE, DESIGN, BUILD_REPORT, governança, ledger da revisão) · ledgers `sdd/releases/F36_SEGURANCA_APP/s1_v2.35.0.yaml` e `s2_v2.36.0.yaml` · evidência `sdd/reports/evidence/F36_SEGURANCA_APP/` |
| **Verify Gate** | 🟢 0 na S2 (3.330 testes, 7 pulados, mais 80 da F36; `evidence/F36_SEGURANCA_APP/GATE-s2.log`); suíte do GitHub verde no commit único (18 de 18, Windows e macOS inclusive) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-01 · s2 · 2.36.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.36.0 no commit) · trilha completa · ba14d00
- 2026-12-01 · s1 · 2.35.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (tag v2.35.0 no commit) · trilha completa · 04739ef
<!-- publicado:fim -->

## Feito

- **S2 (`v2.36.0`):** `seguranca-app.sh` 1.2.0 confere o banco com a chave pública da página: S01 (tabela legível),
  S03 (função exposta), S04 (bucket público, só com 3 respostas seguidas) e S08 (cadastro aberto ou sem confirmação);
  só GET e HEAD, teto de 10 pedidos ao banco dentro dos 30, banco só se estiver em `security.app_dominios`; chave de
  serviço servida é incidente e nunca é usada; `--nomes`. `sdd-seguranca` 1.2.0, `sdd-define` 2.11.0 (linha de
  gatilhos no passo 12 e no `web/MODO_WEB.md`), `sdd-release` 2.24.0. Prova com Supabase local 3 vezes verde; evals da
  skill 3/3 nos 3 casos (inclusive os 2 da S1); 4 rodadas de revisão do código; raio de impacto sem quebra
  (`evidence/F36_SEGURANCA_APP/RAIO-s2.md`).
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
- **Revisão externa dispensada na última versão** (D4, 2026-12-01): os consertos da rodada 4 e a regra das 3
  respostas seguidas do bucket não tiveram revisão externa própria (o auditor esgotou o tempo nas rodadas 3 e 4);
  rodar uma revisão na F36S3, que mexe no `seguranca-app.sh`.
- **Raio de impacto (ressalvas):** `.agents/skills/sdd-release/references/seguranca.md` não cita o caso parcial do
  `--ficha` (banco fora da lista dá ℹ️, não ✅); `web/MODO_WEB.md` da `sdd-define` não fixa os nomes exatos dos
  gatilhos (o leitor diferencia maiúsculas e acento); a linha de gatilhos é gravada por dois passos (vale a primeira).
- **Storage do Supabase:** responde "Object not found" a bucket privado em parte dos pedidos; as 3 respostas seguidas
  reduzem, não eliminam, o falso "público".
- **CI do `main`:** o `publish-gate` caía desde a S1 pelo download do `gitleaks` (HTTP 618) e uma vez por
  `test_f28_revisores` no macOS (eco da chave), fora da F36.
- **D11, fora do Open:** rodar a ferramenta da plataforma privada contra `sdd/fixtures/seguranca-app/` e registrar
  aqui só a contagem de divergências.
- Slots vazios no repositório (`sdd/config.yaml` ausente): lint, landmines, drift, testes do diff e os 3 smokes
  pulados.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).
- Curadoria: na fila (`sdd/curadoria/fila/F36_SEGURANCA_APP/20261201T172521Z`, 11 deltas, 2 candidatos). A fila
  passou do limite (10 publicações): rode o lote da `sdd-playbook`.

## Veredito

- 🟡 CONCERNS na S2: revisão externa da última versão dispensada pelo Roberto depois do teto (D4), com motivo no
  ledger; ressalvas do raio de impacto; slots vazios. Nenhum WAIVED.
- 🟡 CONCERNS: revisão externa da última versão dispensada pelo Roberto depois do teto (D4), com motivo no ledger;
  slots vazios; avaliador N.A. (1 camada). Nenhum WAIVED.

## Histórico de slices

### Release s2 (`v2.36.0`) — 2026-12-01

- Gate verde na árvore da frente; suíte do GitHub verde no commit único (`f36-s2-release-ci`); push atômico da `main`
  e da tag. O run da tag caiu no download do `gitleaks` (Windows) e no `test_f28_revisores` do macOS, o mesmo que
  passou na branch de teste; com a tag e a `main` no mesmo commit, rodou de novo só o que falhou e publicou. D4 duas vezes: uma rodada a mais, depois aceitar e registrar. Lições: o storage do Supabase erra a
  resposta de bucket privado; editar a árvore com a suíte rodando inventa falha; o auditor estoura o tempo com diff
  grande.

### Release s1 (`v2.35.0`) — 2026-12-01

- Gate `--strict` verde; suíte do GitHub verde num commit único (a fatia do Windows que caiu por erro 618 de
  infraestrutura rodou de novo e passou); raio de impacto com 2 quebras consertadas; chave inventada do teste mascarada
  nos logs de sabotagem. A suíte da publicação caiu 2 vezes pelo mesmo erro 618 de infraestrutura no Windows
  (nenhum teste falhou); o run da tag rodou de novo só as tarefas que falharam, com a tag e a `main` no mesmo commit.

### Build (sessão 1) — 2026-11-30

- Escopo, Brainstorm (D2: a skill lê a URL; D7: `## Sondas`), Define (12 ATs; governança 0 lacunas; segurança S10 e
  S17) e Design (8 decisões; revisão D1 com 6 achados aplicados).
