# HANDOFF: F53 — Carteira de frentes

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_CARTEIRA_DE_FRENTES.md`), não na memória de nenhum agente.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES (frente F53) |
| **Objetivo** | antes de uma frente entrar na fila, uma conta por script diz se ela se paga (payback já descontado o custo de manter, ponto de equilíbrio, custo por unidade) e dá um de 4 vereditos; "não fazer" fica registrado com as horas poupadas; a tese do projeto (3 perguntas, uma vez por aplicativo) põe teto em estacionar na frente que a contradiz |
| **Status** | 🏁 encerrada em 2026-12-12: fatias 1 (v2.49.0) e 2 (v2.51.0) publicadas; a fatia 3 (orçado × realizado) fica para quando houver alunos com frentes publicadas há 30 dias, retomada pelo prompt abaixo (worktree e branch apagadas: recriar pela sdd-new-session) |
| **Última sessão** | 2026-12-12 |
| **Branch / pasta** | `f53-carteira-de-frentes` (apagada em 2026-12-12, tudo na main) |
| **Artefatos** | `sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md` · `sdd/features/DESIGN_CARTEIRA_DE_FRENTES.md` · `sdd/reports/BUILD_REPORT_CARTEIRA_DE_FRENTES.md` · `sdd/releases/CARTEIRA_DE_FRENTES/s1_v2.49.0.yaml` · fatia 2: `DEFINE_…_s2.md` · `DESIGN_…_s2.md` · `BUILD_REPORT_CARTEIRA_DE_FRENTES_s2.md` · `s2_v2.51.0.yaml` |
| **Verify Gate** | 🟢 0 com `--strict` nas duas fatias: s1 3958 testes (`evidence/CARTEIRA_DE_FRENTES/GATE.log`), s2 4003 testes (`evidence/CARTEIRA_DE_FRENTES_s2/GATE.log`) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-12 · s2 · 2.51.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.51.0 no mesmo commit) · trilha completa · ca7e2cc
- 2026-12-11 · s1 · 2.49.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.49.0 no mesmo commit) · trilha completa · c604671
<!-- publicado:fim -->

## Feito

- **Fatia 2, a tese do projeto (v2.51.0).** Duas decisões do Roberto: a contradição só vale com o trecho da tese
  citado palavra por palavra (o script confere), e o efeito é teto em estacionar (fazer agora e fatiar viram
  estacionar). Código: leitor único da tese no `carteira.sh` (`tese`, `conferir-tese`, `conferir --tese`, a linha
  da tese no `lista`), `incluir --tese` e verbo `tese` no gravador (a conta conferida contra a tese a cada tentativa),
  `roadmap.sh ref`, molde `TESE_TEMPLATE.md`, `sdd-roadmap` 1.6.0, docs EN/PT. Provas: `tests/test_f53s2_tese.py`
  (28 testes), 7 casos do teto no `casos.json`, 4 sabotagens novas e as 5 da fatia 1 refeitas. Revisão do código em
  4 rodadas (5 a 8): aplicadas a tese fora do molde que barrava conta sem trecho, o lembrete sem as 3 perguntas e o
  trecho vazio; rebatidas com prova 3 (constantes que já eram globais, ramo "sem conta" já coberto).

- **Investigação e teste em papel** (`sdd/investigacoes/F53.md` §9): a fórmula aplicada a 10 frentes encerradas
  bateu em 6; limites de 12 e 36 meses e "obrigatória inclui defeito em algo publicado", aceitos pelo Roberto.
- **DEFINE** da fatia 1: AT-001 a AT-013, 14 perguntas fechadas uma por vez; aritmética exata em frações (G09).
- **UX review** do texto que o aluno lê; **DESIGN** com revisão D1 a D4 (codex + deepseek), laço PRONTO.
- **Código**: `sdd/bin/carteira.sh` (conta, conferir, lista), `--conta` e verbo `conta` no `roadmap-gravar.sh`,
  máscara de `R$` no `quadro --json` e recusa de reais nos textos públicos, molde `CONTA_FRENTE_TEMPLATE.md`,
  `sdd-roadmap` 1.5.0 (4 perguntas, aviso de repositório público, revisão semanal com `carteira.sh lista`), docs EN/PT.
- **Provas**: `tests/test_f53_carteira_de_frentes.py` (39 testes) e `tests/fixtures/carteira/casos.json` (22 casos,
  fonte única da fórmula); baseline vermelho em `AT-*.antes.log` (AT-011 verde, como pede o `shall continue to`);
  5 sabotagens pegas sobre o código final.
- **Revisão do código**: 3 rodadas e 1 de conferência (codex + deepseek). Aplicadas: os dois leitores da conta
  (gravador e `carteira.sh`) passaram a ler igual (recuo, comentário, espaço Unicode) e a multa com "não sei" sai
  "sem conta". Rebatidas com prova: equilíbrio na multa (V = 1 é artifício), frente sem arquivo de conta (fila
  antiga), quebra de linha num valor (vira linha do arquivo), ref da fila (é o nome da branch).

## Falta

1. **Fatia 3 (orçado × realizado)**: quando houver alunos com frentes publicadas; pergunta aberta na ficha da frente
   (`sdd/frentes/F53.md`): como o agente lembra do orçado × realizado depois de 30 dias.
- 🐛 nenhum.
- ✨ métricas de código não medidas (lizard e jscpd ausentes).
- ✨ os 5 alunos: o prompt está em `sdd/features/TESTE_5_ALUNOS_CARTEIRA_DE_FRENTES.md`; falta mandar e juntar os
  5 retornos (a tabela do arquivo diz como ler; resultado antes da fatia 3).
- Avisos da release que não abortaram: lint, landmines, drift, testes do diff e smokes pulados (slots vazios, o
  repositório do pacote não tem `sdd/config.yaml`); dois Verify Gates finais caíram no subteste SIGINT da F23 porque
  foram lançados com `&` (candidato ao playbook no BUILD_REPORT); a F59 publicou a v2.48.0 no meio do build (rebase).
- Alertas de segurança: nenhum (varredura `NADA ACHADO`; sem banco).
- Curadoria: na fila (`sdd/curadoria/fila/CARTEIRA_DE_FRENTES/20261212T002041Z`), com 2 candidatos ao playbook.
- Fatia 2, avisos que não abortaram: os mesmos slots vazios; a main andou 2 commits na fila durante o gate (só
  `sdd/ROADMAP.md`, fora do diff), rebase sem conflito e a revisão conferida no mesmo diff; o laço da revisão com
  `--teto 7` porque o ledger da frente numera as rodadas desde a fatia 1 (candidato ao playbook); AT-009 reescrito
  como não-regressão.
- Curadoria da fatia 2: na fila (`sdd/curadoria/fila/CARTEIRA_DE_FRENTES_s2/20261212T110515Z`), 1 candidato.

## Definition of Done

- [x] 4 perguntas uma por vez e o resultado vindo do script (AT-001, AT-010, AT-013)
- [x] os 3 casos da investigação e um por ramo no arquivo de casos (AT-002, AT-003, AT-009)
- [x] nunca se paga ⇒ não fazer; fronteiras exatas com um caso que o float erra (AT-004, AT-012)
- [x] não fazer e contrariar gravam o motivo; lista com as horas poupadas (AT-005, AT-006)
- [x] obrigatória sem conta e com descrição (AT-007); nenhum `R$` no `quadro --json` (AT-008)
- [x] fila, ficha e quadro como antes (AT-011)
- [x] Verify Gate 0 · revisão pós-build PRONTO · BUILD_REPORT com lint 0 · release da fatia 1 publicada (v2.49.0)
- [x] fatia 2: AT-001 a AT-010 do DEFINE_…_s2 verdes; Verify Gate 0; revisão PRONTO; release publicada (v2.51.0)

## ⛔ Landmines desta feature

- Dois leitores do mesmo arquivo (o gravador e o `carteira.sh`) divergem em silêncio: a revisão achou isso 3 vezes.
  Faça isto: o gravador lê a conta linha a linha com `strip()`, como o `carteira.sh`; mexeu num, mexa no outro.
- O `publish-gate` recusa sequência de mais de 11 dígitos em arquivo do pacote (LM-012): nota com float longo no
  `casos.json` vira texto.
- Suíte com teste de sinal não roda com `&`: o processo nasce ignorando o SIGINT. Rode em primeiro plano ou pelo
  segundo plano da ferramenta.
- O ledger da revisão é um só para a frente: as rodadas do código da fatia 2 começaram na 5, e o `sdd-fluxo.sh loop`
  conta o teto pelo número. Faça isto: na fatia 3, `--teto <última rodada + 3>`, dito no BUILD_REPORT.
- A tese é lida só pelo `carteira.sh`; o gravador chama o `conferir --tese`/`conferir-tese`. Mexeu na tese, mexa só ali.

## Casos e testes em aberto

- nenhum nas fatias 1 e 2.

## Eventos

- 2026-12-11 — Roberto respondeu as 14 perguntas do DEFINE e pediu "/sdd-build da fatia 1, pipeline autônomo até
  o release", com o push previamente autorizado "quando tudo ok".
- 2026-12-11 — a F59 publicou a v2.48.0 (incluir sem ID, `sdd-roadmap` 1.4.0) no meio do build: rebase, a conta
  reaplicada sobre o incluir novo, `sdd-roadmap` 1.5.0 e Open v2.49.0.
- 2026-12-12 — push na main com a tag v2.49.0 (`c604671`); Release v2.49.0 no ar às 01:45Z (run 48904813224,
  Linux, Windows e Mac verdes; o job do macOS levou 1h26, contra 59 min na F59).

- 2026-12-12 — Roberto pediu a fatia 2 em pipeline autônomo até a release, com push autorizado com tudo verde;
  decidiu "citar o trecho" e "teto em estacionar". Push na main com a tag v2.51.0 (`ca7e2cc`).
- 2026-12-12 — Release v2.51.0 no ar às 12:21Z (run 48966634756: Linux, Windows 16/16 e macOS verdes; o
  macOS de novo passou de 1h).

## Recomendações

- Na fatia 3, guardar as entradas e a versão da fórmula com a conta (G11), para o realizado ser comparado com a
  conta daquele dia.

## Veredito

- 🟡 CONCERNS na fatia 1: só avisos (slots vazios, gate relançado); nenhum achado crítico, nada dispensado.
- 🟡 CONCERNS na fatia 2: só avisos (slots vazios, teto do laço, AT-009); nenhum achado crítico, nada dispensado.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f53-carteira-de-frentes && git status` — árvore limpa na branch `f53-carteira-de-frentes`.
2. `git fetch origin && git reset --keep origin/main` — a fatia 2 entrou na main por push direto; a branch só fica
   atrás pelo commit de papel.

## Tarefas

1. **Fatia 3 de ponta a ponta** — quando houver alunos com frentes publicadas há 30 dias; Define, UX, Design, Build
   e release, pelo Prompt de retomada. Pronto quando: a release da fatia 3 está no ar e a frente fecha.

## Ship

- **Publicar:** a fatia 3 por `/sdd-release`, depois do OK.
- **Limpar:** a frente foi encerrada em 2026-12-12 com a fatia 3 adiada, e a worktree apagada; na retomada, reabrir
  a frente na fila (ou incluir uma nova para a fatia 3) e, no fim, encerrar e apagar a worktree.

---

## Prompt de retomada

```text
Retomar a feature CARTEIRA_DE_FRENTES (frente F53), fatia 3: orçado × realizado. Antes, confirme com o Roberto
que já há alunos com frentes publicadas há 30 dias ou mais (a fatia depende disso); sem isso, pare e diga.
Pipeline: /sdd-define → /sdd-ux-review → /sdd-design → /sdd-build → /sdd-release, com o push só depois do OK
dele (ou autorizado por ele quando tudo estiver verde).

Pasta: recriar pela sdd-new-session (worktree em ~/rdd-worktrees, branch f53-carteira-de-frentes a partir da main).
Leia primeiro: esta ficha, sdd/frentes/F53.md (a pergunta aberta da fatia 3), sdd/investigacoes/F53.md e os
DEFINE das fatias 1 e 2 (sdd/features/ ou sdd/archive/CARTEIRA_DE_FRENTES/).
Setup: git fetch origin && git reset --keep origin/main; árvore limpa.

Escopo (da ficha da frente): 30 dias depois de publicar, comparar o que a conta previu (payback, ponto de
equilíbrio) com o que aconteceu. Perguntas que o DEFINE fecha: como o agente lembra depois de 30 dias (revisão
semanal, roadmap.sh estado ou fecho da release); onde o realizado é gravado; o que se compara. Guardar as entradas
e a versão da fórmula com a conta (G11). Decisão de produto vai ao Roberto, uma pergunta por vez, para leigo, com
prós, contras e recomendação.
Fora: categoria aposta, horas empatadas, campos novos no quadro, tela da plataforma.

Não faça: chave nova no quadro --json; a tese, o realizado ou qualquer R$ no quadro publicado; conta de cabeça
(sempre pelo carteira.sh); --force; git add -A; imprimir a chave da OpenRouter (credenciais: set -a;
. ~/.config/rdd-eval.env; set +a).
Landmines: suíte e Verify Gate nunca com & (use o run_in_background); não mexa na árvore com o gate rodando;
antes do gate final, git fetch e confira se a main andou nos mesmos arquivos; o ledger da revisão é da frente
(rodadas do código seguem de 9; passe --teto <última + 3> ao sdd-fluxo.sh loop); a conta e a tese têm um leitor
só, o carteira.sh.
Fecho: ficha, colheita, quadro publicado; com a fatia 3, a frente fecha e a worktree pode sair.
```

---

## Histórico de slices

### s1 — 2026-12-11

- Investigação, teste em papel, Define, UX review, Design (4 rodadas de revisão) e Build. A F59 publicou no meio e
  forçou o rebase; a revisão do código trouxe 3 vezes o mesmo tipo de defeito (dois leitores da conta).

### s2 — 2026-12-12

- Define (2 decisões do Roberto), UX review, Design (revisão D5 sem achados), Build e release v2.51.0. A revisão do
  código achou de novo um caso de leitura da tese que barrava o que não devia (tese fora do molde); o leitor ficou só
  no `carteira.sh`, e a tese só é lida quando a conta a cita.
