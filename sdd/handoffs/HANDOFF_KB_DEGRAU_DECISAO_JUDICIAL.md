# HANDOFF: Atos interpretativos nas bases normativas (F93, a skill sdd-kb)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL |
| **Código** | F93 |
| **Objetivo** | quem mantém uma base normativa cataloga decisão judicial, decisão do CARF e solução de consulta, sabe quem cada ato obriga, pesquisa atos novos em site oficial e não consegue tratar como confirmado o que só tem apoio de decisão provisória ou sem efeito geral |
| **Status** | 🚢 s3 publicada na v2.75.0 (`sdd-nbc-review` e `sdd-rtc-review` 1.3.0): os revisores levam a ficha do ato e as fontes de apoio para a base do aluno. s4 com o DEFINE pronto e cada mudança decidida pelo Roberto; falta o Design, o Build e a publicação. As bases NBC, RTC e IRPF ainda não foram atualizadas com a `sdd-kb` nova |
| **Última sessão** | 2026-12-29 |
| **Branch / pasta** | `kb-atos-interpretativos` · a worktree dessa branch (`git worktree list`) |
| **Artefatos** | `sdd/anexos/F93/plano-atos-interpretativos.md` (o plano das 4 fatias) · da s4: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md`, `sdd/reviews/GOVERNANCA_REVIEW_KB_DEGRAU_DECISAO_JUDICIAL_s4.md` · da s3: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s3.md` · da s2: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s2.md` · da s1: os mesmos nomes, sem `_s2` |
| **Verify Gate** | 🟢 0 — `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, 570 testes, 2026-12-28 |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-28 · s3 · 2.75.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.75.0 no mesmo commit) · trilha completa · eadcb3b3
- 2026-12-28 · s2 · 2.74.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.74.0 no mesmo commit) · trilha completa · a4b101ed
- 2026-12-27 · s1 · 2.73.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.73.0 no mesmo commit) · trilha completa · daa0a394
<!-- publicado:fim -->

## ⚠️ Atualizar as bases NBC, RTC e IRPF com a sdd-kb nova

Decisão do Roberto em 2026-12-27. A `sdd-kb` 2.5.0 é a ferramenta; as três bases ainda estão como antes dela. A s3 saiu na v2.75.0, então o
motor já leva a ficha do ato e a fonte de `apoio`: **o caminho está livre**.

| Base | O que fazer | Onde |
|---|---|---|
| RTC (`sdd/kb/rtc-*`) | corrigir as regras apoiadas na decisão do STF ou só em notícia e pesquisar atos novos | s4 desta frente |
| IRPF | rever as 11 regras com a ficha do ato e pesquisar atos novos | F103, branch `kb-irpf` |
| NBC (`sdd/kb/nbc-*`) | pesquisar atos novos e atualizar | s4 desta frente, incluída pelo Roberto em 2026-12-28 |

O Roberto escolhe o que entra, ato por ato. Gravou numa base `nbc-*` ou `rtc-*`, inclusive só a linha "Última pesquisa": regere a semente do
revisor e confira com `semente --conferir`; sem isso, `test_f79_nbc_review`, `test_f79_nbc_s2` e `test_f87_rtc_review` reprovam.

## Falta

Ordem das fatias: `bash sdd/bin/roadmap.sh fatias F93`.

1. **Levar a s4 do Design ao Build.** O DEFINE está pronto, com 8 regras, 11 linhas de catálogo e as fontes, tudo decidido pelo Roberto em 2026-12-28 e 29. A publicação pede o OK dele.
2. **Antes de publicar o primeiro ato numa base mãe, corrigir ou evitar os 7 limites conhecidos** do motor: a tabela do `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s3.md`, seção "Limites conhecidos", diz o que fazer com cada um.
3. **Atualizar a base IRPF** com a `sdd-kb` nova, na F103.

🐛 bug fix
- quem trouxe regra da RTC com a v2.74.0 ou anterior pode ter a base reprovada na `sdd-kb`: falta uma fonte no catálogo e as linhas de conflito no índice. A v2.75.0 não repete o defeito nem conserta a base; o aluno roda o `validate_kb.py` e acerta com a `sdd-kb`.
- regra, família ou tabela que volta a um texto já trazido não aparece de novo nas novidades; já era assim na v2.74.0.
- repetir o comando com outro horário, depois de uma queda, pode guardar 2 vezes o texto que saiu; nenhum texto se perde.
- a ficha do aluno que é link para fora da base é lida e mostrada; a gravação é recusada.
- a legenda de `sdd/kb/rtc-legislacao/fontes/CATALOGO.md` ainda lista os 9 tipos antigos e põe notícia oficial em `ato-tecnico` (é da s4).
- conferir na nota técnica o `finNFe` do exemplo normativo da `sdd-kb`: ele diz 2 ou 4, e várias respostas de teste disseram que ajuste é 3 (candidata a outra frente).

✨ melhoria
- exercitar o caminho novo do `trazer` com um ato verdadeiro: até aqui, só bases fictícias.
- usar o modo Pesquisar uma vez contra os sites reais: as 18 execuções usaram páginas fictícias.
- exercitar o teto de 20 páginas por rodada e a recusa da oferta, que hoje só têm prova de texto.
- lacuna escrita com as palavras "pendente de revisão" na linha "Última pesquisa" faria o `--strict` recusar uma base assinada: avisar no texto da skill.
- ler na fonte oficial a IN RFB 2.058/2021 (se mudou depois da IN RFB 2.183/2024) e o Regimento do CARF consolidado, arts. 99, 123 e 129: não abriram por acesso automático, e os textos da skill dizem isso.
- barrar CPF sem pontuação na ficha (G14, adiado): 11 dígitos seguidos também aparecem em número de processo.
- pôr em `sdd/precos/` o preço dos modelos do Claude em uso (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`): o custo da sessão saiu `n/d`.
- publicar o `sdd-starter` com a `sdd-kb` 2.5.0 e os revisores 1.3.0: a cópia foi gerada só como teste.
- o `CUSTO_FRENTE_F93.md` só soma a s1: a linha `features:` da F93 na fila não lista a s2 nem a s3. O custo de cada uma está no `CUSTO_` da própria fatia, em `sdd/reports/`.

Curadoria: na fila (`sdd/curadoria/fila/KB_DEGRAU_DECISAO_JUDICIAL_s3/20261228T214121Z`: 7 deltas, 1 candidata, 4 promoções).

## Definition of Done

- [x] A `sdd-kb` cataloga os atos com ficha e reprova status acima do teto (s1).
- [x] A pessoa pede uma pesquisa e recebe a lista de candidatos antes de qualquer gravação (s2).
- [x] O `trazer` dos revisores NBC e RTC leva a ficha e o `apoio` (s3).
- [ ] As bases de `sdd/kb/` têm cada linha da lista da s4 decidida pelo Roberto.
- [ ] As bases NBC e RTC passaram pela `sdd-kb` nova (s4); a do IRPF, na F103.

## ⛔ Landmines desta feature

- **Primeiro ato numa base mãe:** nenhuma base publicada tem ficha nem linha de ato. A primeira passa pelos 7 limites conhecidos do motor; confira a tabela do DEFINE da s3 antes de gravar.
- **O motor é um só:** mude `scripts/motor_revisao.py` e rode `python3 scripts/gerar-motor-revisao.py`; não edite as cópias dentro das duas skills.
- **Expressão que lê dado (INV-005):** forma nova no motor entra na lista "Formas dos dados que o motor lê" do DEFINE da s3, com um teste.
- **`log.md` não ganha operação nova:** o validador antigo recusaria a entrada. A pesquisa se registra na linha "Última pesquisa" do `index.md`.
- **Texto da skill e execuções andam juntos:** `casos/conferir.py`, em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/`, amarra as 18 execuções aos textos da `sdd-kb`. Mudou um deles, o Verify Gate da s2 reprova até as execuções serem refeitas.
- **Campo por preencher com chaves** (`{artigo}`) já passou como valor e sustentou `confirmado`: teste sempre a ficha com o texto do molde.
- **Colchetes duplos em teste** são lidos pelo `publish-gate` como link interno: monte o valor em pedaços.
- **Tabela dentro do File Manifest do DESIGN** é lida como dependência: ponha a verificação por tarefa numa seção `##` própria.
- **`test_python_resolver.Limpeza`** falha dentro do Claude Code pela proteção do `rm`. As autorizações da s1, da s2 e da s3 valeram para uma execução cada: peça outra.

## Eventos

- 2026-12-28 — Release da v2.75.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma e atestado do pacote conferidos; os 2 revisores 1.3.0 dentro dele, iguais aos da tag.
- 2026-12-28 — o Roberto mandou escrever a lista e os testes de formas da INV-005 sem mexer no motor; os 7 testes saíram sem leitura externa, por escolha dele.
- 2026-12-28 — o Roberto aceitou publicar a s3 com os limites raros anotados (regra de parada do 4º ciclo de avaliação).
- 2026-12-28 — o Roberto liberou 5 rodadas de revisão externa e 2 ciclos de avaliação além do limite do método e mandou pôr a proteção geral: conferir uma cópia da base com o validador antes de gravar algo ligado a um ato.
- 2026-12-28 — o Roberto decidiu que cada troca de ficha ou de linha do catálogo registra o antes, o depois, quem decidiu e quando.
- 2026-12-28 — Release da v2.74.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma do pacote conferida e `sdd-kb` 2.5.0 dentro dele, igual à da tag.
- 2026-12-29 — DEFINE da s4 pronto, 14 critérios. Condição para o futuro: antes de uma versão mudar de novo um ato já publicado, corrigir o limite 6 do motor.
- 2026-12-28 — mudança de escopo: o Roberto incluiu na s4 a atualização da base NBC com a `sdd-kb` nova.
- 2026-12-28 — o Roberto autorizou uma execução do `test_python_resolver.Limpeza` sem a proteção do `rm`; passou.
- 2026-12-27 — o Roberto decidiu que as bases NBC, RTC e IRPF serão atualizadas com a `sdd-kb` nova, depois dela publicada.
- 2026-12-27 — o Roberto decidiu que a linha "Última pesquisa" mantém as lacunas ainda abertas e mostra o antes e o depois, e dispensou as revisões NBC e RTC da spec da s2: o alarme veio só de nomes de site.
- 2026-12-27 — o Roberto decidiu que a ficha exige `classificada_por` e `classificada_em` (achado G04 da governança); o valor anterior e o motivo vão para o `log.md`, sem trava.

## Veredito

- 🟡 CONCERNS: só os avisos do ledger `sdd/releases/KB_DEGRAU_DECISAO_JUDICIAL/s3_v2.75.0.yaml`, sem WAIVED.

---

## Prompt de retomada

```text
Conduza a s4 da F93 no SDD Open (correção das bases RTC e atualização da base NBC), do Design até o Verify Gate verde. Não publique: a publicação pede o OK do Roberto. Responda em português.

Contexto: a F93 faz a sdd-kb catalogar e pesquisar decisão judicial, decisão do CARF e solução de consulta. s1, s2 e s3 estão publicadas (v2.73.0 a v2.75.0). O DEFINE da s4 está pronto, com cada mudança de conteúdo decidida pelo Roberto. É a primeira fatia que muda conteúdo publicado em sdd/kb/.
Pasta: a worktree da branch kb-atos-interpretativos (ache com git worktree list). Confira com pwd e git status -sb; se a sessão nasceu em outra pasta, pare e avise.
Leia primeiro: sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md; sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md; .agents/skills/sdd-kb/references/manutencao.md e normativo.md; .agents/skills/sdd-rtc-review/references/procedimento.md, seção "Atualização da base mãe".
Estado do gate da s4: vermelho de propósito, sem tests/test_f93_bases_s4.py. bash sdd/bin/verify-gate.sh --checar aceita a spec.

Tarefas:
1. git fetch origin && git merge origin/main. Se sdd/kb/ mudou na main, confira se a lista da spec continua valendo.
2. Siga .agents/skills/sdd-design/SKILL.md com o DEFINE da s4. Pronto com o DESIGN aceito e a revisão externa sem achado pendente.
3. Siga .agents/skills/sdd-drive/SKILL.md: teste antes, vermelho visto, depois o conteúdo. Baixe de novo cada fonte e anote data, método e SHA-256.
4. Rode a conferência das 8 regras contra o texto oficial com um agente em contexto fresco (AT-014).
5. Gravou numa base nbc-* ou rtc-*: regere a semente do revisor e confira com semente --conferir.
Pronto quando bash sdd/bin/verify-gate.sh sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s4.md sair 0. Pare e peça ao Roberto o OK para publicar.

Decidido pelo Roberto, não pergunte de novo: bash sdd/bin/roadmap.sh decisoes F93 e a seção "Mudanças decididas" do DEFINE.
Não faça: mudar conteúdo fora da lista; mexer no motor dos revisores ou nos textos da sdd-kb; mexer na base do IRPF, que é da F103; trazer as normas novas da reforma, que são da F87 s6; publicar o sdd-starter; encerrar a F93.
Landmines: git archive deixa sdd/ de fora, use git checkout-index para copiar o repositório; no decidir, regra se pede pelo código e ficha pelo caminho; número de 11 dígitos e CPF ou CNPJ fictício são barrados na publicação; test_python_resolver.Limpeza falha dentro do Claude Code, peça autorização ao Roberto; git add só por nome, sem git stash.
```

---

## Histórico de slices

### s3, motor dos revisores NBC e RTC — 2026-12-28

- O `trazer` leva, com a regra, as fontes de apoio, as linhas do catálogo que faltam e a ficha de cada ato; ato que muda sozinho vira item das novidades.
- O que o aluno editou não é trocado sem ele mandar; cada troca registra o antes e o depois.
- Antes de gravar algo ligado a um ato, uma cópia da base passa pelo validador da `sdd-kb`.
- Revisão externa: 1 rodada do DESIGN e 8 do código, US$ 3,64 ao todo; 4 ciclos de avaliação em contexto fresco.
- Com as sementes publicadas, os 2 revisores dão a mesma saída da v2.74.0.

### s2, modo Pesquisar — 2026-12-28

- A pessoa pede, ou aceita a oferta ao criar a base, e recebe até 10 candidatos lidos em site oficial, antes de qualquer gravação.
- 18 execuções com agentes em contexto fresco, refeitas 2 vezes porque o texto mudou depois delas.
- A revisão do código achou que "não sei" gravaria a linha da pesquisa; consertado com teste vermelho antes.
- Revisão externa: 3 rodadas do DESIGN e 2 do código, US$ 0,83 ao todo.

### s1, tipos de fonte, ficha do ato e travas — 2026-12-27

- Define, Design, piloto de 25 tarefas, revisão externa, avaliação e publicação numa sessão só, com a publicação autorizada pelo Roberto.
- O piloto parou uma vez, na tarefa 25: o `publish-gate` leu um valor de teste como link interno.
- As 11 bases de `sdd/kb/` dão a mesma saída da 2.3.4, byte a byte.
- Revisão externa: 3 rodadas do DESIGN e 1 do código, US$ 0,84 ao todo.
