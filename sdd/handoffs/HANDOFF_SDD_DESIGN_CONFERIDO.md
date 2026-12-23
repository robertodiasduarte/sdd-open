# HANDOFF: Design conferido pela máquina (F88)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).
> Vive no repositório (`sdd/handoffs/HANDOFF_{FEATURE}.md`), não na memória de nenhum agente:
> viaja com o projeto e qualquer agente, em qualquer máquina, retoma daqui.

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | SDD_DESIGN_CONFERIDO (frente F88; s1 e s2 publicadas; falta a s3) |
| **Objetivo** | O DESIGN chega ao Build sem falta que a máquina possa achar: o lint confere o obrigatório, a revisão de outro modelo tem um registro só e é exigida na release, e os documentos que a skill gera ficam no formato que os scripts leem. |
| **Status** | 🚢 s2 na main desde 2026-12-23 com a tag v2.71.0 (estado parcial, veredito CONCERNS), mas a tag não virou Release: a CI do Windows reprovou o AT-006 da s2 e um teste da F87; o código da s2 vai ao ar na v2.71.2, publicada pela F87 com os dois consertos. s3 por fazer |
| **Última sessão** | 2026-12-23 |
| **Branch / pasta** | `f88-sdd-design-conferido` · `/Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido` |
| **Artefatos** | insumos: `sdd/anexos/F88/aprimoramento-sdd-design.md` (plano v1.1) · `sdd/anexos/F88/revisao-codex-plano-v1.md` (revisão externa do plano v1.0) · `sdd/frentes/F88.md` · `sdd/contas/F88.md` · `sdd/decisoes/F88.md` · `sdd/fatias/F88.md`. Documentos de fase da s1: `sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s1.md` (o `s` minúsculo é o padrão da fila: código F88.1/s1) · `sdd/features/DESIGN_SDD_DESIGN_CONFERIDO_s1.md` (v1.1) · `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s1.md` · `sdd/reports/BUILD_REPORT_SDD_DESIGN_CONFERIDO_s1.md` · documentos de fase da s2: `sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md` · `sdd/features/DESIGN_SDD_DESIGN_CONFERIDO_s2.md` (v1.4) · `sdd/reviews/LEDGER_REVISAO_SDD_DESIGN_CONFERIDO_s2.md` · `sdd/reports/BUILD_REPORT_SDD_DESIGN_CONFERIDO_s2.md` · `sdd/releases/SDD_DESIGN_CONFERIDO/s2_v2.71.0.yaml` |
| **Verify Gate** | `bash sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_s2.md` — 2026-12-23, no Terminal do Roberto, sobre `14943e28` (o código final com a main da v2.69.1): 4905 testes, 0 falhas, exit 0. Depois dele entrou só a main da v2.70.0 (F87), sem arquivo de código em comum; a suíte inteira da árvore publicada rodou na CI da release |
| **Curadoria** | na fila: `sdd/curadoria/fila/SDD_DESIGN_CONFERIDO_s2/20261223T153640Z` (13 deltas, todos "ajudou"; 4 promoções e 1 sugestão para o lote da `sdd-playbook` julgar) |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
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
- Fila: F88 incluída (76e8950), 3 fatias planejadas (s1 355c4b1 e 4d6c23c, s2 406ba93, s3 e364bca), plano anexado (c0f1676), decisão DEC-1 decidida por Roberto (1e4611a).

## Falta

1. **s3** (`bash sdd/bin/roadmap.sh fatias F88`): interfaces entre camadas, recuperação exigida por efeito e premissas das decisões com origem e estado.
2. ✨ O texto da ação `REVISAO_DESIGN` do `sdd-drive` (`sdd/bin/sdd-drive.sh`, `.agents/skills/sdd-drive/SKILL.md`) não cita a coluna `classe`; o lint acusa a linha de 7 células sob o cabeçalho de 8.
3. ✨ O BLOQUEADO da revisão do DESIGN por DESIGN mudado não tem roteiro próprio na skill do drive (a saída é um `--teto` maior, LM-083).
4. ✨ Com uma linha de 7 células sob o cabeçalho de 8, a mensagem do lint do ledger começa por "falta a célula `dano`", embora a que falta seja a `classe`.
5. ✨ A nota do Advisor Ledger no template web do DESIGN cita `sdd/reviews` e o `sdd-fluxo.sh`, que o starter não tem (o texto é condicional).
6. ✨ O `loop` diz "≠ o atual" quando o META não tem a chave deste DESIGN; a frase devia dizer que a chave falta.
7. Rodar o eval do Prompt 1 (revisão real do `reviewer-design` em 3 DESIGNs) e cronometrar a conferência manual do DESIGN: são do mantenedor, ainda não feitos.
8. 🐛 O `AT006Templates` da s2 (`tests/test_f88_s2_classe_condicionais.py:297`) reprova no Windows: `str(p.relative_to(RAIZ))` dá `sdd\templates\…` e o `git show <ref>:<caminho>` exige `/` (exit 128). Achado pela sessão da F87, que publica o conserto (`.as_posix()`) na v2.71.2; a CI do Windows da v2.71.0 deve cair por ele e pelo teste da F87 do CRLF. Não publicar o mesmo conserto em paralelo.
9. **Outras frentes:** as tags `v2.67.0` (F62) e `v2.68.0` (F23/SDD_RTC) foram criadas em commits sem o conserto do heredoc (`04a4248f`); a F62 já recriou a v2.67.0 em `13cade31`.

## Definition of Done

- [ ] `design-lint.py` reprova DESIGN sem Landmines, sem Testing Strategy, com `#` repetido no manifest e sem `## LLM Prompts` quando o DEFINE pede; avisa AT não citado, ADR incompleto e documento acima do teto; lê Dependencies pelo cabeçalho.
- [ ] Teste de concordância: o número de tarefas do `sdd-drive.sh` é igual ao `**Total Files:**` aprovado pelo lint, nas fixtures.
- [ ] A revisão do DESIGN fecha com uma linha de conclusão (rodada `D<n>`, hash do DESIGN revisado, inclusive com zero achados); o `seguir design` a aceita só com o hash atual; HIGH aplicada continua exigindo nova rodada; DESIGN antigo com `## Advisor Ledger` continua valendo.
- [ ] A `sdd-release` exige a revisão do DESIGN quando `sdd-fluxo.sh review-design` a dá como exigida, ou uma dispensa com motivo escrito (DEC-1).
- [ ] O prompt de `plan-review` aceita 0 a 3 riscos, orienta por classes com `outro`, severidade pelo dano em `HIGH`/`MED`/`LOW`.
- [ ] Produtores consertados: `ADVISOR_CONSULT.md` (`##`), `web/references/advisor-review.md` (coluna de veredito), `web/references/llm-prompts.md` (nomes em português), `sdd-drive.sh:116` (sem registro duplo).
- [ ] O lint novo roda sobre um acervo de referência sem regressão além das exceções listadas no CHANGELOG.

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

- Comece a s3 pelos pontos ✨ de Falta que tocam os mesmos arquivos (drive e mensagens do lint e do loop).
- Antes de mexer em `adversarial-review.sh`, lembre do teste `RaioDoHeredocNoWindows`: nenhum heredoc de `sdd/bin` pode ficar entre 65000 e 66000 bytes.
- Caminho de arquivo passado ao git num teste vai com `.as_posix()`: no Windows o `relative_to` e o `relpath` dão `\` (a s2 deixou passar um, no AT-006).
- Ponha a branch em dia com a main logo antes de pedir o gate do Terminal: duas publicações de outras frentes no meio da release fizeram a `--conferir` da revisão do código deixar de bater.

## Veredito

- v2.71.0: CONCERNS (avisos no `s2_v2.71.0.yaml`), estado parcial (fatia 2 de 3).
- v2.66.0: CONCERNS (avisos no `s1_v2.66.0.yaml`), estado parcial (fatia 1 de 3).

## Setup

1. `cd /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido && GIT_TERMINAL_PROMPT=0 git fetch origin && git merge origin/main` — a frente fica em dia com a fila (sem conflito esperado).
2. Ler `sdd/anexos/F88/aprimoramento-sdd-design.md` (seções 2, 4 e 9) e `sdd/decisoes/F88.md`.

## Tarefas

1. **Escrever o DEFINE da s1** — Pronto quando: `sdd/bin/verify-gate.sh sdd/features/DEFINE_SDD_DESIGN_CONFERIDO_S1.md` sai 2 (vermelho, antes do código) e não 5 nem 64.
2. **Escrever o DESIGN da s1 e revisá-lo por outro modelo** — Pronto quando: `python3 sdd/bin/design-lint.py` sai 0 e a revisão tem conclusão registrada.
3. **Construir e publicar** — Pronto quando: a `sdd-release` publica com o Verify Gate em 0.

## Ship

- **Publicar:** pela `sdd-release` desta pasta (versão nova do pacote).
- **Limpar:** `git worktree remove /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido` e `git branch -d f88-sdd-design-conferido`, depois de integrar.

---

## Prompt de retomada

```text
Retomar a feature SDD_DESIGN_CONFERIDO (frente F88 do SDD Open, fatia s3: interfaces, recuperação e premissas).

Contexto: a s1 (v2.66.0) deu ao DESIGN um lint que confere o obrigatório e uma revisão por outro modelo com
conclusão registrada; a s2 (v2.71.0) pôs a classe do achado no fim do ledger da revisão, o hash do DESIGN no META
da revisão e as seções condicionais no template.
Pasta: /Users/robertoduarte/rdd-worktrees/sdd-open-f88-sdd-design-conferido · branch f88-sdd-design-conferido.
Leia primeiro: sdd/handoffs/HANDOFF_SDD_DESIGN_CONFERIDO.md (Falta), sdd/fatias/F88.md, a seção 6 de
sdd/anexos/F88/aprimoramento-sdd-design.md e os avisos de sdd/releases/SDD_DESIGN_CONFERIDO/s2_v2.71.0.yaml.

Próxima ação: pôr a branch em dia com origin/main (a release aterrissa por cherry-pick; com só `?? sdd/config.yaml`
no status, `git reset --hard origin/main`) e rodar /sdd-define da s3.
Não faça: coluna nova no manifest; o corpo de heredoc de sdd/bin entre 65000 e 66000 bytes.
Landmines: o loop lê o ledger por posição (4 primeiras células); o lint do ledger exige a classe sob o cabeçalho
de 8; o sdd-drive acha o manifest pelo cabeçalho; campos de ADR são aviso; toda mudança vale também para a variante web.
```

---

## Histórico de slices

### abertura da frente — 2026-12-20

- Avaliação da `sdd-design` no repositório RDD: lint rodado nos 67 DESIGNs, teste por mutação, cobertura de ATs, registro da revisão.
- Pesquisa externa e plano v1.0; revisão do Codex com 12 achados; plano v1.1.
- Fila do Open: F88 com conta, ficha, 3 fatias, anexo e DEC-1; worktree criada a partir de `origin/main` (4d6c23c).
