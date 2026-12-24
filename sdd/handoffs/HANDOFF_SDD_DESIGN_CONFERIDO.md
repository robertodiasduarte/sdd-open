# HANDOFF: Design conferido pela máquina (F88)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO (frente F88; s1, s2 e s3 publicadas; frente encerrada) |
| **Objetivo** | O DESIGN chega ao Build sem falta que a máquina possa achar: o lint confere o obrigatório, a revisão de outro modelo tem um registro só e é exigida na release, e os documentos que a skill gera ficam no formato que os scripts leem. |
| **Status** | ✅ s3 publicada na v2.72.1 em 2026-12-24 (a tag v2.72.0 não virou Release: a CI do Windows reprovou 1 teste da s3, consertado na v2.72.1). As 3 fatias publicadas: s1 na v2.66.0, s2 na v2.71.2 (pela F87; a tag v2.71.0 não virou Release) e s3 na v2.72.1 |
| **Última sessão** | 2026-12-24 |
| **Branch / pasta** | `f88-sdd-design-conferido` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido` (a apagar: comando em Ship) |
| **Artefatos** | insumos: `sdd/anexos/F88/aprimoramento-sdd-design.md` (plano v1.1) · `sdd/anexos/F88/revisao-codex-plano-v1.md` · `sdd/frentes/F88.md` · `sdd/contas/F88.md` · `sdd/decisoes/F88.md` · `sdd/fatias/F88.md`. Documentos de fase das 3 fatias (DEFINE, DESIGN, BUILD_REPORT, ledger da revisão e, na s2 e na s3, a revisão de governança) arquivados em `sdd/archive/SDD_DESIGN_CONFERIDO/` · ledgers da release em `sdd/releases/SDD_DESIGN_CONFERIDO/` · custo por fatia em `sdd/reports/CUSTO_SDD_DESIGN_CONFERIDO_s1.md`, `_s2.md` e `_s3.md` |
| **Verify Gate** | `bash sdd/bin/verify-gate.sh sdd/archive/SDD_DESIGN_CONFERIDO/DEFINE_SDD_DESIGN_CONFERIDO_s3.md` — 2026-12-24, no Terminal do Roberto, sobre `2b3528de` (o código final da s3 antes do conserto do Windows): exit 0. O conserto mudou só um teste; a suíte inteira da v2.72.1 passou na CI nos 3 sistemas |
| **Curadoria** | na fila: `sdd/curadoria/fila/SDD_DESIGN_CONFERIDO_s3/20261224T164845Z` (7 deltas, todos "ajudou"; 4 promoções para o lote da `sdd-playbook` julgar) e `sdd/curadoria/fila/SDD_DESIGN_CONFERIDO_s2/20261223T153640Z` |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-24 · s3 · 2.72.1 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.72.1 no mesmo commit) · trilha completa · 78037202
- 2026-12-24 · s3 · 2.72.0 · shipado · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.72.0 no mesmo commit) · trilha completa · fe481115
- 2026-12-23 · s2 · 2.71.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.71.0 no mesmo commit) · trilha completa · 0f832497
- 2026-12-22 · s1 · 2.66.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.66.0 no mesmo commit) · trilha completa · 3d0ed4e6
<!-- publicado:fim -->

## Feito

- Diagnóstico medido sobre os 67 DESIGNs (612 decisões) do repositório RDD, em 2026-12-20: plano, seção 2.
- Pesquisa externa (Anthropic, OpenAI, 4 papers de 2026) e mapeamento para a skill: plano, seção 3.
- Revisão adversarial do plano v1.0 pelo Codex `gpt-6-astra` (raciocínio alto, sandbox só leitura): 12 achados, todos aplicados no plano v1.1; os HIGH conferidos no código. Resposta na íntegra: `sdd/anexos/F88/revisao-codex-plano-v1.md`; vereditos: plano, seção 9.
- DEFINE da s1 (2026-12-20): 11 ATs em EARS, Verify Gate composto (`tests/test_f88_design_conferido.py`), governança N.A. (revisor fresco), segurança S18 aplicada (AT-011) e S20 recusada, desempenho N.A.
- DESIGN da s1 (2026-12-21): 8 decisões, 40 arquivos no manifest; revisão adversarial D1 (R1 e N1, HIGH, aplicados na v1.1) e D2 sem achados; `loop --rodada D2` = PRONTO.
- Build da s1 (2026-12-21): 40 itens, 31 testes da F88, 4 sabotagens pegas; revisão do código em 2 rodadas (2 achados aplicados, 4 rebatidos; loop PRONTO na rodada 2); primeira linha `concluída:` gravada pelo `loop --design` (rodada D2).
- Release da s1 (2026-12-22): v2.66.0 publicada pela `sdd-release`, ledger `sdd/releases/SDD_DESIGN_CONFERIDO/s1_v2.66.0.yaml`, veredito CONCERNS, estado parcial. A CI do Windows barrou duas tentativas: a barra invertida do `relpath` na mensagem do `seguir` (consertada, com teste) e um travamento do bash do Git for Windows ao gravar um heredoc de 65537 a 65660 bytes num pipe (o corpo do `adversarial-review.sh` tinha 65670 e as sabotagens do `test_revisao_gate` o levavam para a faixa); consertado com um comentário que tira o corpo da faixa e um teste (`RaioDoHeredocNoWindows`) que vigia todo heredoc `<<'PY'` de `sdd/bin`. A tag v2.66.0 foi recriada duas vezes, sempre antes de existir Release, com o OK do Roberto. A F88 fechou com 45 testes.
- Fatia s2 (2026-12-22 e 23): Define com as 4 pendências da s1 por decisão do Roberto; DESIGN em 8 decisões, revisado em 4 rodadas (a 4ª liberada pelo Roberto, D4), com 7 graves aplicados, todos no hash do DESIGN no META; Build com 25 testes novos (70 na F88) e 4 sabotagens pegas; revisão do código em 3 rodadas (1 conserto, 4 rebatidos); raio de impacto da release por 4 leitores (1 conserto da INV-002). Publicada na v2.71.0; a revisão do código foi dispensada com motivo pelo Roberto porque só a main por baixo mudou (o mesmo código, provado arquivo por arquivo).
- Fatia s3 (2026-12-23 e 24): Define com os 5 pontos ✨ da s2, a regra reprovando sempre (nenhum dos 91 DESIGNs do repositório reprova), a S20 aplicada como as travas da sondagem só leitura e a S05 recusada com motivo; DESIGN revisado em 3 rodadas (D1 e D2 com 3 graves aplicados, D3 sem achados); Build com 34 testes da s3 (103 na F88) e 4 sabotagens pegas; revisão do código em 6 rodadas (as 4 a 6 liberadas pelo Roberto depois do teto): 2 consertos e 8 rebatidos com prova; o gate da sessão pegou 3 leitores não previstos e o raio de impacto da release achou a pasta com barra no fim, todos consertados com teste vermelho antes. A v2.72.0 não virou Release (o Windows reprovou um teste que conferia a mensagem inteira); o conserto saiu na v2.72.1.
- Fila: F88 incluída (76e8950), 3 fatias planejadas (s1 355c4b1 e 4d6c23c, s2 406ba93, s3 e364bca), plano anexado (c0f1676), decisão DEC-1 decidida por Roberto (1e4611a).

## Falta

1. ✅ ~~**s3**~~: publicada na v2.72.1.
2. ✅ ~~✨ O texto da ação `REVISAO_DESIGN` do `sdd-drive` não citava a coluna `classe`~~: feito na s3 (AT-009).
3. ✅ ~~✨ O BLOQUEADO por DESIGN mudado sem roteiro na skill do drive~~: feito na s3 (AT-009).
4. ✅ ~~✨ A mensagem do lint do ledger dizia "falta a célula `dano`" quando faltava a `classe`~~: feito na s3 (AT-010).
5. ✅ ~~✨ A nota do Advisor Ledger no template web citava o que o starter não tem~~: feito na s3 (AT-010).
6. ✅ ~~✨ O `loop` dizia "≠ o atual" quando o META não tinha a chave do DESIGN~~: feito na s3 (AT-010).
7. Rodar o eval do Prompt 1 (revisão real do `reviewer-design` em 3 DESIGNs) e cronometrar a conferência manual do DESIGN: são do mantenedor, ainda não feitos.
8. ✅ ~~🐛 O `AT006Templates` da s2 reprovava no Windows~~: consertado e publicado na v2.71.2 pela F87.
9. **Outras frentes:** as tags `v2.67.0` (F62) e `v2.68.0` (F23/SDD_RTC) foram criadas em commits sem o conserto do heredoc (`04a4248f`); a F62 já recriou a v2.67.0 em `13cade31`.
10. ✨ O `camadas_do_design` do `report-lint.py` lê o manifest sem pular bloco cercado (já estava na main; o AT-005 da s3 exigiu que essa contagem não mudasse).
11. ✨ O `--self-test` do `sdd-drive.sh` dá traceback se faltar o `report-lint.py` ao lado dele (a conferência dos arquivos do BIN não o inclui).
12. ✨ O `ler_mapa` com valor vazio no `sdd/config.yaml`, consertado na s3 no `report-lint.py` e no `qualidade-regras.sh`, segue nas cópias do `seguranca-varredura.sh`, do `seguranca-app.sh`, do `desempenho-varredura.sh` e do `seguranca-motor.py` (já estava na main).
13. ✨ O `design-lint.py` repete o caminho do DESIGN como a pessoa o digitou, com `\` no Windows (já era assim na v2.71.3; o R1@claude da rodada 6 da revisão do código).
14. ✨ O `custo-feature.sh --frente F88` saiu "SEM DADOS": a fila lista a feature `SDD_DESIGN_CONFERIDO`, e os relatórios são por fatia (`CUSTO_SDD_DESIGN_CONFERIDO_s1.md` a `_s3.md`), que o script não junta; o `CUSTO_FRENTE_F88.md` não foi gravado. Somadas à mão, as 3 fatias dão cerca de US$ 161,5 nominais e US$ 2,40 pagos (a s2 tem uma parte n/d), em cerca de 12h27 de tempo ativo.
15. ℹ️ Alerta: a tag `v2.72.0` (`fe481115`) ficou sem Release, como a `v2.71.0`; ninguém deve recriá-la.
- ℹ️ Conferência do app publicado não rodou nesta publicação (sem APP_PUBLICADO.md).

## Definition of Done

- [x] `design-lint.py` reprova DESIGN sem Landmines, sem Testing Strategy, com `#` repetido no manifest e sem `## LLM Prompts` quando o DEFINE pede; avisa AT não citado, ADR incompleto e documento acima do teto; lê Dependencies pelo cabeçalho.
- [x] Teste de concordância: o número de tarefas do `sdd-drive.sh` é igual ao `**Total Files:**` aprovado pelo lint, nas fixtures.
- [x] A revisão do DESIGN fecha com uma linha de conclusão (rodada `D<n>`, hash do DESIGN revisado, inclusive com zero achados); o `seguir design` a aceita só com o hash atual; HIGH aplicada continua exigindo nova rodada; DESIGN antigo com `## Advisor Ledger` continua valendo.
- [x] A `sdd-release` exige a revisão do DESIGN quando `sdd-fluxo.sh review-design` a dá como exigida, ou uma dispensa com motivo escrito (DEC-1).
- [x] O prompt de `plan-review` aceita 0 a 3 riscos, orienta por classes com `outro`, severidade pelo dano em `HIGH`/`MED`/`LOW`.
- [x] Produtores consertados: `ADVISOR_CONSULT.md` (`##`), `web/references/advisor-review.md` (coluna de veredito), `web/references/llm-prompts.md` (nomes em português), `sdd-drive.sh:116` (sem registro duplo).
- [x] O lint novo roda sobre um acervo de referência sem regressão além das exceções listadas no CHANGELOG.

## ⛔ Landmines desta feature

- O `loop` do `sdd-fluxo.sh` lê o ledger **por posição** (a rodada na 4ª célula): coluna nova só no fim, nunca no meio.
- O `design-lint.py` lê a **última** coluna do manifest como Dependencies: coluna nova no fim esconde ciclo até a D1 trocar a leitura pelo cabeçalho.
- O `sdd-drive.sh` acha o manifest pelo cabeçalho `File`/`Arquivo` e lê só a 1ª tabela; remover a coluna `Agent` não o afeta.
- Exigir os campos de ADR reprovaria entre 38 e 50 das 612 decisões do acervo RDD: na s1 é aviso.
- O `seguir` já confere o Status `Ready for Build` antes do lint; reprovar `Draft` no lint só importa no uso isolado.
- Toda mudança vale também para a variante web da skill (`web/MODO_WEB.md`, `web/assets/DESIGN_TEMPLATE.md`, `web/references/`).

## Casos e testes em aberto

- Os 10 minutos por DESIGN da conta (`sdd/contas/F88.md`) são estimativa: cronometrar na s1 (decidido no Define).
- Acervo do teste de regressão do lint: os 83 DESIGNs deste repositório, com até 10 exceções listadas no teste (decidido no Define; o RDD é privado e fica fora). Simulação do Define: 9 de 83 com alguma regra nova; confirmar no Build.
- O AT-011 pede que o material do revisor do DESIGN mantenha a cerca contra instrução escondida: hoje a revisão do DESIGN usa o mesmo prompt do código (`sdd/review/prompts/v2/reviewer.md`).

## Eventos

- 2026-12-24 — A CI da tag v2.72.0 reprovou no Windows (fatia 7) o teste do AT-002 que exigia nenhuma `\` na mensagem inteira; o Roberto escolheu publicar o conserto na v2.72.1, com a rodada 6 da revisão do código, sem mexer na tag enviada. A v2.72.1 saiu em `78037202`; a F88 se encerrou.
- 2026-12-24 — Roberto rodou o Verify Gate no Terminal duas vezes (verde sobre `d3bc41a0` e sobre `2b3528de`), liberou as rodadas 4 e 5 da revisão do código (D4 e D3) e deu o OK da release.
- 2026-12-23 — Define da s3: Roberto escolheu os 5 pontos ✨ da s2, a regra nova reprovando sempre, a S20 aplicada e a S05 recusada com motivo.
- 2026-12-20 — Plano v1.0 escrito a partir da avaliação da `sdd-design` no repositório RDD e de pesquisa externa; revisado pelo Codex `gpt-6-astra` (o `gpt-6.2-astra` foi recusado pela conta ChatGPT do Codex); v1.1 com os 12 achados aplicados.
- 2026-12-20 — Roberto decidiu: uma frente com 3 fatias (uma por onda), no fim da fila, conta com as 4 respostas recomendadas (veredito fatiar), ficha como proposta.
- 2026-12-20 — Roberto decidiu (DEC-1): a release passa a exigir a revisão do DESIGN quando exigida, ou dispensa com motivo; entra na s1.
- 2026-12-20 — Define da s1: Roberto decidiu as 4 perguntas pelas recomendações (o `loop` grava a conclusão, com o hash do DESIGN no momento da conclusão; aviso acima de 800 linhas; cronometrar os minutos; acervo = os 83 DESIGNs daqui) e, na segurança, aplicar a S18 e recusar a S20.
- 2026-12-21 — Roberto ligou o encadeamento automático nesta worktree (`sdd/config.yaml` local, não versionado).
- 2026-12-21 — Design: Roberto decidiu que a release aceita a conclusão da revisão de qualquer versão do DESIGN e avisa quando ele mudou depois.
- 2026-12-21 — Build da s1 concluído; o gate da sessão ficou com 1 falha conhecida do ambiente.
- 2026-12-22 — Roberto rodou o Verify Gate no Terminal (verde, sobre `eda0f6ff`) e deu o OK da release; a v2.66.0 saiu depois de duas barragens da CI do Windows (relpath e heredoc), com a tag movida duas vezes antes de existir Release, cada uma com o OK dele.
- 2026-12-22 — Define da s2: Roberto incluiu as 4 pendências da s1, a classe só nas rodadas do DESIGN, o `eval-revisores` contando a classe, o `loop` sem concluir com DESIGN mudado, e recusou a S20; no Design, liberou a 4ª rodada da revisão (D4).
- 2026-12-23 — Roberto pôs crédito na OpenRouter para a rodada 3 da revisão do código, rodou o Verify Gate no Terminal (verde sobre `14943e28`), autorizou release e push e escolheu dispensar com motivo a revisão do código que não conferia só pela main; a v2.71.0 saiu em `0f832497`.
- 2026-12-23 — A CI da tag v2.71.0 reprovou no Windows (fatia 3: o AT-006 da s2, caminho com `\` no `git show`; fatia 13: `test_f87_rtc_s4.Injecao`, CRLF no motor da F87), então a v2.71.0 não virou Release. A sessão da F87 publica os dois consertos na v2.71.2; a tag v2.71.0 ficou onde está.
- 2026-12-20 — Frente aberta nesta worktree; a sessão que a abriu nasceu no espelho do RDD e não conduz Build nem Release.

## Recomendações

- A F88 está encerrada: as pendências ✨ de Falta (10 a 14) cabem numa frente nova pequena, se alguém as quiser; nenhuma quebra consumidor.
- Antes de mexer em `adversarial-review.sh`, lembre do teste `RaioDoHeredocNoWindows`: nenhum heredoc de `sdd/bin` pode ficar entre 65000 e 66000 bytes.
- Num teste, caminho passado ao git vai com `.as_posix()`, e a conferência de `\` olha só o caminho que o script escreve, nunca a mensagem inteira: no Windows o caminho que a pessoa passa vem com `\` (a s2 e a s3 deixaram passar um cada).
- Ponha a branch em dia com a main logo antes de pedir o gate do Terminal e de rodar a `--conferir` da revisão do código.

## Veredito

- v2.72.1: CONCERNS (avisos no `s3_v2.72.1.yaml`), estado shipado (fatia 3 de 3); a v2.72.0 (`s3_v2.72.0.yaml`) não virou Release.
- v2.71.0: CONCERNS (avisos no `s2_v2.71.0.yaml`), estado parcial (fatia 2 de 3).
- v2.66.0: CONCERNS (avisos no `s1_v2.66.0.yaml`), estado parcial (fatia 1 de 3).

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido && GIT_TERMINAL_PROMPT=0 git fetch origin && git merge origin/main` — a frente fica em dia com a fila (sem conflito esperado).
2. Ler `sdd/anexos/F88/aprimoramento-sdd-design.md` (seções 2, 4 e 9) e `sdd/decisoes/F88.md`.

## Tarefas

1. ✅ s1, s2 e s3 escritas, construídas e publicadas (v2.66.0, v2.71.2 e v2.72.1).

## Ship

- **Publicado:** v2.72.1, pela `sdd-release` desta pasta.
- **Limpar:** de fora da pasta, `git worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido && git branch -D f88-sdd-design-conferido` (o `-d` recusa: a release aterrissa por cherry-pick).

## Prompt de retomada

```text
A frente F88 do SDD Open (Design conferido pela máquina) está encerrada: s1 na v2.66.0, s2 na v2.71.2 e s3 na
v2.72.1. Não há fatia a retomar. Para tratar as pendências ✨ que ficaram (itens 10 a 14 de Falta em
sdd/handoffs/HANDOFF_SDD_DESIGN_CONFERIDO.md), abra uma frente nova pela /sdd-new-session, com uma pasta própria a
partir de origin/main. Os documentos de fase estão em sdd/archive/SDD_DESIGN_CONFERIDO/. Fale em português, para
leigo, com a recomendação primeiro.
```

---

## Histórico de slices

### abertura da frente — 2026-12-20

- Avaliação da `sdd-design` no repositório RDD: lint rodado nos 67 DESIGNs, teste por mutação, cobertura de ATs, registro da revisão.
- Pesquisa externa e plano v1.0; revisão do Codex com 12 achados; plano v1.1.
- Fila do Open: F88 com conta, ficha, 3 fatias, anexo e DEC-1; worktree criada a partir de `origin/main` (4d6c23c).
