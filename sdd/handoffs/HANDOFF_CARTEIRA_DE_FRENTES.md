# HANDOFF: F53 — Carteira de frentes

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_CARTEIRA_DE_FRENTES.md`), não na memória de nenhum agente.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | CARTEIRA_DE_FRENTES (frente F53) |
| **Objetivo** | antes de uma frente entrar na fila, uma conta por script diz se ela se paga (payback já descontado o custo de manter, ponto de equilíbrio, custo por unidade) e dá um de 4 vereditos; "não fazer" fica registrado com as horas poupadas |
| **Status** | 🚢 fatia 1 publicada na v2.49.0 (parcial); faltam a fatia 2 (a tese) e a 3 (orçado × realizado) |
| **Última sessão** | 2026-12-11 |
| **Branch / pasta** | `f53-carteira-de-frentes` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f53-carteira-de-frentes` |
| **Artefatos** | `sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md` · `sdd/features/DESIGN_CARTEIRA_DE_FRENTES.md` · `sdd/reports/BUILD_REPORT_CARTEIRA_DE_FRENTES.md` · `sdd/releases/CARTEIRA_DE_FRENTES/s1_v2.49.0.yaml` |
| **Verify Gate** | 🟢 0 com `--strict` (`sdd/reports/evidence/CARTEIRA_DE_FRENTES/GATE.log`), com publish-gate e a suíte inteira (3958 testes) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-11 · s1 · 2.49.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.49.0 no mesmo commit) · trilha completa · c604671
<!-- publicado:fim -->

## Feito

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

1. **Fatia 2 (a tese do projeto)**: DEFINE próprio. Aceites já escritos na ficha da frente (`sdd/frentes/F53.md`,
   itens 11 a 13): sem a tese gravada, a inclusão pede as 3 perguntas antes da conta; frente que contradiz a tese
   recebe o alerta; a tese não sai no quadro.
2. **Fatia 3 (orçado × realizado)**: depois da 2.
- 🐛 nenhum.
- ✨ métricas de código não medidas (lizard e jscpd ausentes).
- ✨ os 5 alunos: o prompt para testarem a conta ainda não foi escrito.
- Avisos da release que não abortaram: lint, landmines, drift, testes do diff e smokes pulados (slots vazios, o
  repositório do pacote não tem `sdd/config.yaml`); dois Verify Gates finais caíram no subteste SIGINT da F23 porque
  foram lançados com `&` (candidato ao playbook no BUILD_REPORT); a F59 publicou a v2.48.0 no meio do build (rebase).
- Alertas de segurança: nenhum (varredura `NADA ACHADO`; sem banco).
- Curadoria: na fila (`sdd/curadoria/fila/CARTEIRA_DE_FRENTES/20261212T002041Z`), com 2 candidatos ao playbook.

## Definition of Done

- [x] 4 perguntas uma por vez e o resultado vindo do script (AT-001, AT-010, AT-013)
- [x] os 3 casos da investigação e um por ramo no arquivo de casos (AT-002, AT-003, AT-009)
- [x] nunca se paga ⇒ não fazer; fronteiras exatas com um caso que o float erra (AT-004, AT-012)
- [x] não fazer e contrariar gravam o motivo; lista com as horas poupadas (AT-005, AT-006)
- [x] obrigatória sem conta e com descrição (AT-007); nenhum `R$` no `quadro --json` (AT-008)
- [x] fila, ficha e quadro como antes (AT-011)
- [x] Verify Gate 0 · revisão pós-build PRONTO · BUILD_REPORT com lint 0 · release da fatia 1 publicada (v2.49.0)

## ⛔ Landmines desta feature

- Dois leitores do mesmo arquivo (o gravador e o `carteira.sh`) divergem em silêncio: a revisão achou isso 3 vezes.
  Faça isto: o gravador lê a conta linha a linha com `strip()`, como o `carteira.sh`; mexeu num, mexa no outro.
- O `publish-gate` recusa sequência de mais de 11 dígitos em arquivo do pacote (LM-012): nota com float longo no
  `casos.json` vira texto.
- Suíte com teste de sinal não roda com `&`: o processo nasce ignorando o SIGINT. Rode em primeiro plano ou pelo
  segundo plano da ferramenta.

## Casos e testes em aberto

- nenhum na fatia 1.

## Eventos

- 2026-12-11 — Roberto respondeu as 14 perguntas do DEFINE e pediu "/sdd-build da fatia 1, pipeline autônomo até
  o release", com o push previamente autorizado "quando tudo ok".
- 2026-12-11 — a F59 publicou a v2.48.0 (incluir sem ID, `sdd-roadmap` 1.4.0) no meio do build: rebase, a conta
  reaplicada sobre o incluir novo, `sdd-roadmap` 1.5.0 e Open v2.49.0.
- 2026-12-12 — push na main com a tag v2.49.0 (`c604671`); Release v2.49.0 no ar às 01:45Z (run 48904813224,
  Linux, Windows e Mac verdes; o job do macOS levou 1h26, contra 59 min na F59).

## Recomendações

- No DEFINE da fatia 2, decidir primeiro onde a tese vive (fora do quadro, como a conta) e se ela entra no mesmo
  commit da 1ª frente.

## Veredito

- 🟡 CONCERNS na fatia 1: só avisos (slots vazios, gate relançado); nenhum achado crítico, nada dispensado.

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f53-carteira-de-frentes && git status` — árvore limpa na branch `f53-carteira-de-frentes`.
2. `git fetch origin && git reset --keep origin/main` — a fatia 1 entrou na main por cherry-pick.

## Tarefas

1. **Fatia 2 de ponta a ponta** — pipeline autônomo do Define à release, pelo Prompt de retomada. Pronto quando: a
   release da fatia 2 está no ar e a ficha registra a versão.

## Ship

- **Publicar:** a fatia 2 por `/sdd-release`, depois do OK.
- **Limpar:** a frente só fecha depois da fatia 3; a worktree fica.

---

## Prompt de retomada

```text
Retomar a feature CARTEIRA_DE_FRENTES (frente F53), fatia 2: a tese do projeto. Siga o pipeline autônomo até
a release: /sdd-define → /sdd-ux-review → /sdd-design → /sdd-build → /sdd-release. Release com push autorizado
pelo Roberto quando tudo estiver verde (gate --strict 0, revisão externa PRONTO, report-lint e trilha verdes).

Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f53-carteira-de-frentes · branch f53-carteira-de-frentes.
Leia primeiro: esta ficha, sdd/frentes/F53.md (Decisões e o Prompt de início, aceites 11 a 13),
sdd/investigacoes/F53.md e sdd/features/DEFINE_CARTEIRA_DE_FRENTES.md (fatia 1, para o formato e as decisões).

Setup: a pasta ficou atrás da main (a fatia 1 entrou por cherry-pick). Sobraram 3 arquivos locais fora de commit:
sdd/traces/CARTEIRA_DE_FRENTES.jsonl (modificado), sdd/reports/CUSTO_CARTEIRA_DE_FRENTES.md e
sdd/reports/CUSTO_FRENTE_F53.md (novos). Compare cada um com origin/main; se a main já tem tudo, descarte as cópias
locais; se a cópia local tiver algo a mais, pare e mostre ao Roberto. Depois: git fetch origin && git reset --keep
origin/main, e confirme árvore limpa.

Escopo da fatia 2 (já decidido, não refaça):
- Uma vez por aplicativo, 3 perguntas: que problema resolve e para quem; o que muda para a equipe ou para o
  cliente; como o escritório quer ser conhecido.
- A tese mora em sdd/TESE.md, nasce na primeira inclusão, uma seção por aplicativo. É pedida pela ausência do
  arquivo, conferida por script, nunca pela memória do agente. "Depois" não bloqueia: a frente entra só com a
  conta e o lembrete volta na revisão semanal. O agente nunca reescreve a tese sozinho.
- A cada frente, nenhuma pergunta a mais: o agente confere a frente contra a tese e só fala quando vê contradição.
  O alerta é recomendação; contrariar exige o motivo, gravado. A tese muda o veredito por regra, nunca por nota.
- O texto da tese não sai no quadro publicado nem no quadro --json.
Aceites: (11) sem a tese gravada, a inclusão pede as 3 perguntas antes da conta, conferido por script; "depois"
não bloqueia; (12) frente que contradiz a tese recebe o alerta, e o aluno decide; (13) o texto da tese não sai
no quadro.
Fora: orçado × realizado (fatia 3), categoria aposta, horas empatadas, campos novos no quadro, tela da plataforma.

Perguntas que o DEFINE fecha: se a tese entra no mesmo commit da 1ª frente; o formato do sdd/TESE.md e quem o
confere; como a contradição é detectada sem critério inventado (regra explícita, não julgamento solto); o que a
revisão semanal mostra quando falta a tese. Decisão de produto vai ao Roberto, uma pergunta por vez, explicada
para leigo, com prós, contras e recomendação; o resto o agente decide e registra nas Clarifications.

Artefatos: sdd/features/DEFINE_CARTEIRA_DE_FRENTES_s2.md e DESIGN_CARTEIRA_DE_FRENTES_s2.md; o ledger de revisão
continua em sdd/reviews/LEDGER_REVISAO_CARTEIRA_DE_FRENTES.md (rodadas D<n> no DESIGN, inteiros no código).
Release: próxima versão livre conferida na hora (a main já tem v2.50.0; outras frentes publicam em paralelo);
sdd-roadmap sobe de 1.5.0 para a próxima minor; MANIFEST, docs/fronts-queue.md (en e pt-BR) e o molde juntos.

Não faça: chave nova no quadro --json; a tese ou qualquer R$ no quadro publicado; conta de cabeça (sempre pelo
carteira.sh); mexer na sdd-brainstorm, sdd-define ou sdd-new-session; --force; git add -A; imprimir a chave da
OpenRouter (credenciais: set -a; . ~/.config/rdd-eval.env; set +a).
Landmines da fatia 1:
- Suíte e Verify Gate nunca com & nem nohup &: o teste de SIGINT da F23 cai. Use o run_in_background.
- Não mexa na árvore com o gate rodando; código mudou, o gate deixa de valer.
- Antes do gate final, git fetch e confira se a main andou nos mesmos arquivos (a F59 publicou no meio da fatia 1).
- Quem lê sdd/TESE.md (o agente, o script e o gravador) lê do mesmo jeito: na fatia 1 os dois leitores da conta
  divergiam e a revisão achou o mesmo defeito 3 vezes.
- A colheita exige o BUILD_REPORT e a ficha commitados, e candidatos ao playbook em seção ativa.
Fecho: ficha atualizada, colheita, quadro publicado; a worktree fica (falta a fatia 3).
```

---

## Histórico de slices

### s1 — 2026-12-11

- Investigação, teste em papel, Define, UX review, Design (4 rodadas de revisão) e Build. A F59 publicou no meio e
  forçou o rebase; a revisão do código trouxe 3 vezes o mesmo tipo de defeito (dois leitores da conta).
