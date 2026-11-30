# HANDOFF: F34 Investigação da frente (`sdd-investigar`)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | F34_SDD_INVESTIGAR |
| **Objetivo** | Antes de alterar um comportamento que já existe, o aluno investiga o próprio sistema (código e dados, só leitura) num documento temporário da frente, `INVESTIGACAO_{F}.md`, que o Brainstorm e o Define leem |
| **Status** | 🔨 em andamento — Build concluído (gate verde, BUILD_REPORT Complete); falta a A11 (OK do Roberto) e a release (`v2.34.0`) |
| **Última sessão** | 2026-11-30 |
| **Branch / pasta** | `f34-sdd-investigar` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar` (nunca enviada; base `origin/main` = `4239d6c`) |
| **Artefatos** | `sdd/features/ESCOPO_F34_SDD_INVESTIGAR.md` · `BRAINSTORM_` · `DEFINE_` (1.1) · `DESIGN_` (1.2) · `sdd/reviews/GOVERNANCA_REVIEW_F34_SDD_INVESTIGAR.md` · `sdd/reviews/LEDGER_REVISAO_F34_SDD_INVESTIGAR.md` · `sdd/reports/BUILD_REPORT_F34_SDD_INVESTIGAR.md` (rascunho) · `sdd/reports/evidence/F34_SDD_INVESTIGAR/` |
| **Verify Gate** | 🟢 0 em `2e71106` (2026-11-30; 3.226 testes, 6 pulados, 45 min; `evidence/F34_SDD_INVESTIGAR/GATE.log`) — `sdd/bin/verify-gate.sh sdd/features/DEFINE_F34_SDD_INVESTIGAR.md` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
<!-- publicado:fim -->

## Feito

- **Papel:**
  - escopo e brainstorm: D1 a D11 fechadas com o Roberto em 29/11;
  - DEFINE 1.1: 11 ATs. A governança, revisada por um agente fresco, deu 0 lacunas; a segurança aplicou S18, S20, G14
    e G16; desempenho N.A.;
  - DESIGN 1.2: 12 decisões e 36 itens; 12 achados da revisão fresca aplicados.
- **Código** (commits `a224ddc` a `033a8dd`; prova: `tests/test_f34_sdd_investigar.py`, 53 testes verdes):
  - skill `sdd-investigar` 1.0.0: SKILL, como-falar, molde em `assets/`, `evals/cases.json` e o lint em `scripts/`;
  - `sdd/bin/investigacao-lint.sh`;
  - `copiar-docs.sh` (MOVIDO);
  - `sdd-archive.py` (prefixos novos);
  - `verify-gate.sh` (aviso);
  - `trilha.sh` (aviso de banco);
  - texto nas skills: brainstorm 2.6.0, define 2.10.0, build 2.18.0, release 2.22.0 e new-session 1.11.0;
  - `AGENTS.md.tmpl` (linha `Inv`, regra 7), `DEFINE_TEMPLATE.md`, `RESUMO_ETAPA.md`, `config.example.yaml`;
  - starter com 20 skills (lista, openai.tsv, raiz, troca nova), MANIFEST, READMEs, guia, cli-conventions,
    WORKFLOW_CONTRACTS.
- **Revisão do código** em contexto fresco: 10 defeitos, todos consertados com teste em `032ab6a`
  (`REVISAO-CODIGO.antes.log` vermelho, `REVISAO-CODIGO.log` verde).
- **Evidência:**
  - `AT-nnn.antes.log` vermelhos e `AT-nnn.log` verdes para AT-001 a AT-009 e AT-011;
  - 5 sabotagens pegas: `AT-002.sabotagem-cpf.log`, `AT-002.sabotagem.log`, `AT-003`, `AT-005` e `AT-007`;
  - `check-versions` verde, publish-gate verde e `test_gerar_starter` verde.

## Falta

1. Esperar o Verify Gate verde sobre `8185db7` (o lint mudou com a varredura) e registrar a linha no BUILD_REPORT.
2. Rodar a `/sdd-release` (minor `v2.34.0`, veredito CONCERNS pela A11), com 1 OK do Roberto antes do push.
3. Incluir na fila (`sdd/ROADMAP.md`, pelo `roadmap-gravar.sh`) a próxima frente: o revisor contestador da investigação,
   com a busca pelo nome da coluna sozinho, provado num outro caso do privado às cegas.

## Definition of Done

- [x] `sdd/bin/verify-gate.sh sdd/features/DEFINE_F34_SDD_INVESTIGAR.md` sai 0 (`2e71106`)
- [x] `python3 sdd/bin/report-lint.py sdd/reports/BUILD_REPORT_F34_SDD_INVESTIGAR.md` sai 0
- [x] A11 rodada (2 execuções às cegas; parcial na pergunta 4; registrada em `A11.md`, release CONCERNS)
- [ ] `v2.34.0` publicada com a Release conferida e o papel na `main`; F34 encerrada na fila (`sdd/ROADMAP.md`)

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
- 2026-11-30 — Retomada: AT-010 gravado (205 testes, verde antes e depois), gate verde em `2e71106`, BUILD_REPORT Complete.

## Recomendações

- **Rodar o gate sozinho na máquina.** Ele leva ~36 min e tem testes com teto de tempo: sabotagem, AT-010 ou outra
  suíte em paralelo podem estourar o teto.
- **Gravar o AT-010 antes do gate** (leva ~2 min), assim o gate final já roda sobre a árvore com a evidência
  commitada.

## Veredito

- Sem release ainda.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar && git status --short` — esperado: nada.
2. `git fetch -q origin && git log --oneline -1 origin/main` — se não for `4239d6c`, rebasear (`git rebase origin/main`)
   e rodar os testes da F34 de novo.

## Ship

- **Publicar:** `/sdd-release F34_SDD_INVESTIGAR` (`v2.34.0`), com 1 OK do Roberto antes do push.
- **Limpar:** depois da release, a `sdd-release` arquiva os documentos e encerra a F34 na fila; a worktree sai com
  `git worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar` (rodado fora dela).

---

## Prompt de retomada

```text
Retomar a feature F34_SDD_INVESTIGAR (sdd-open, skill nova sdd-investigar: investigação do próprio sistema, só
leitura, antes do Brainstorm; documento temporário INVESTIGACAO_{F}.md).

Contexto: o Build terminou (gate verde em 2e71106, BUILD_REPORT Complete); faltam a A11 e a release. O código e 53 testes estão verdes e commitados (último commit 033a8dd), as
revisões em contexto fresco foram aplicadas, o check-versions, o publish-gate e o test_gerar_starter estão verdes. Falta
o Verify Gate final verde, o AT-010, o BUILD_REPORT final, a prova A11 e a release v2.34.0. O Roberto pediu o pipeline
até a release; as decisões de rotina seguem a recomendação, mas o OK do push e o da A11 são dele.
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f34-sdd-investigar · branch f34-sdd-investigar (nunca enviada).
Leia primeiro: sdd/handoffs/HANDOFF_F34_SDD_INVESTIGAR.md, depois sdd/features/DEFINE_F34_SDD_INVESTIGAR.md e
sdd/features/DESIGN_F34_SDD_INVESTIGAR.md, e o rascunho sdd/reports/BUILD_REPORT_F34_SDD_INVESTIGAR.md.
Estado do gate: a 1ª passada saiu 2 em 2026-11-30 (90c4c22: 2 falhas do test_f21_textos, consertadas em 033a8dd);
a 2ª foi interrompida.

Tarefas, em ordem:
1. Setup: git status --short (vazio); git fetch -q origin; se origin/main != 4239d6c, git rebase origin/main.
2-4. FEITO em 2026-11-30: AT-010 verde antes e depois; Verify Gate verde em 2e71106 (GATE.log); BUILD_REPORT
   Complete e report-lint 0.
5. Perguntar ao Roberto o OK para a A11 (DEFINE C9): refazer a investigação no projeto privado, só leitura, e conferir
   se a skill acha os achados 1, 4 e 6 do ESCOPO §2.2 sem ajuda. Só contagens voltam para cá
   (sdd/reports/evidence/F34_SDD_INVESTIGAR/A11.md). Se falhar no 4 ou no 6, o revisor contestador (D7) volta para esta
   frente antes da release. Sem OK: pendência na ficha e release CONCERNS.
6. /sdd-release F34_SDD_INVESTIGAR (minor v2.34.0), com 1 OK do Roberto antes do push.

Não faça: escrever em banco de produção de ninguém; pôr no repositório nome, tabela, função ou caminho do projeto
privado (só a forma e as contagens); usar a tabela "Estado das frentes" do PLANO (congelada: a fila é sdd/ROADMAP.md,
só pelo roadmap-gravar.sh); rodar sabotagem ou outra suíte em paralelo com o gate.
Landmines: amostras de telefone, e-mail, CPF ou dígitos longos são montadas em tempo de execução (publish-gate);
skill ou versão nova derruba testes de contagem espalhados; a pasta temporária da sessão some, então grave no
repositório o que importa.
```

---

## Histórico de slices

### Build (sessão 1) — 2026-11-30

- Brainstorm, Define (governança 0 lacunas; segurança S18, S20, G14 e G16) e Design (revisão fresca com 12 achados)
  feitos; Build com 53 testes, 5 sabotagens e revisão do código (10 defeitos consertados).
- A 1ª passada do gate deu 3.226 testes com 2 falhas (ordem do README, `test_f21_textos`), consertadas; a 2ª foi
  interrompida pelo fim da sessão.
