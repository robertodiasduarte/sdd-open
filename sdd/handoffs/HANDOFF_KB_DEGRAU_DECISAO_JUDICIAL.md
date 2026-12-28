# HANDOFF: Atos interpretativos nas bases normativas (F93, a skill sdd-kb)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL |
| **Código** | F93 |
| **Objetivo** | quem mantém uma base normativa cataloga decisão judicial, decisão do CARF e solução de consulta, sabe quem cada ato obriga, pesquisa atos novos em site oficial e não consegue tratar como confirmado o que só tem apoio de decisão provisória ou sem efeito geral |
| **Status** | 🚢 s2 publicada na v2.74.0 (`sdd-kb` 2.5.0, modo Pesquisar); a frente segue com o motor dos revisores (s3) e a correção das bases RTC e a atualização da base NBC (s4). As bases NBC, RTC e IRPF ainda não foram atualizadas com a skill nova |
| **Última sessão** | 2026-12-28 |
| **Branch / pasta** | `kb-atos-interpretativos` · a worktree dessa branch (`git worktree list`) |
| **Artefatos** | `sdd/anexos/F93/plano-atos-interpretativos.md` (o plano das 4 fatias) · da s2: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL_s2.md` · da s1: os mesmos nomes, sem `_s2` |
| **Verify Gate** | 🟢 0 — `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`, 331 testes, 2026-12-28 |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-28 · s2 · 2.74.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.74.0 no mesmo commit) · trilha completa · a4b101ed
- 2026-12-27 · s1 · 2.73.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.73.0 no mesmo commit) · trilha completa · daa0a394
<!-- publicado:fim -->

## ⚠️ Atualizar as bases NBC, RTC e IRPF com a sdd-kb nova

Decisão do Roberto em 2026-12-27. A `sdd-kb` 2.5.0 é a ferramenta; as três bases ainda estão como antes dela. **Só depois da s3:** até lá, o
motor que leva regra nova para a base do aluno não leva a ficha do ato nem a fonte de `apoio`.

| Base | O que fazer | Onde |
|---|---|---|
| RTC (`sdd/kb/rtc-*`) | corrigir as regras apoiadas na decisão do STF ou só em notícia e pesquisar atos novos | s4 desta frente |
| IRPF | rever as 11 regras com a ficha do ato e pesquisar atos novos | F103, branch `kb-irpf` |
| NBC (`sdd/kb/nbc-*`) | pesquisar atos novos e atualizar | s4 desta frente, incluída pelo Roberto em 2026-12-28 |

O Roberto escolhe o que entra, ato por ato. Gravou numa base `nbc-*` ou `rtc-*`, inclusive só a linha "Última pesquisa": regere a semente do
revisor e confira com `semente --conferir`; sem isso, `test_f79_nbc_review`, `test_f79_nbc_s2` e `test_f87_rtc_review` reprovam.

## Falta

Ordem das fatias: `bash sdd/bin/roadmap.sh fatias F93`.

1. **Conduzir a s3, motor dos revisores NBC e RTC**: o `trazer` leva a ficha e as fontes de `apoio` para a base do aluno.
2. **Levar a s4, correção das bases RTC e atualização da base NBC, só até o DEFINE** com a lista de mudanças, item por item: ela muda conteúdo que o Roberto decide.
3. **Atualizar a base IRPF** com a `sdd-kb` nova, na F103, depois da s3.

🐛 bug fix
- a legenda de `sdd/kb/rtc-legislacao/fontes/CATALOGO.md` ainda lista os 9 tipos antigos e põe notícia oficial em `ato-tecnico` (é da s4).
- conferir na nota técnica o `finNFe` do exemplo normativo da `sdd-kb`: ele diz 2 ou 4, e várias respostas de teste disseram que ajuste é 3 (candidata a outra frente).

✨ melhoria
- usar o modo Pesquisar uma vez contra os sites reais: as 18 execuções usaram páginas fictícias.
- exercitar o teto de 20 páginas por rodada e a recusa da oferta, que hoje só têm prova de texto.
- lacuna escrita com as palavras "pendente de revisão" na linha "Última pesquisa" faria o `--strict` recusar uma base assinada: avisar no texto da skill.
- ler na fonte oficial a IN RFB 2.058/2021 (se mudou depois da IN RFB 2.183/2024) e o Regimento do CARF consolidado, arts. 99, 123 e 129: não abriram por acesso automático, e os textos da skill dizem isso.
- barrar CPF sem pontuação na ficha (G14, adiado): 11 dígitos seguidos também aparecem em número de processo.
- pôr em `sdd/precos/` o preço dos modelos do Claude em uso (`claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`): o custo da sessão saiu `n/d`.
- publicar o `sdd-starter` com a `sdd-kb` 2.5.0: a cópia foi gerada só como teste.
- o `CUSTO_FRENTE_F93.md` só soma a s1: a linha `features:` da F93 na fila não lista a `KB_DEGRAU_DECISAO_JUDICIAL_s2`. O custo da s2 está em `sdd/reports/CUSTO_KB_DEGRAU_DECISAO_JUDICIAL_s2.md`.

Curadoria: na fila (`sdd/curadoria/fila/KB_DEGRAU_DECISAO_JUDICIAL_s2/20261228T131745Z`: 11 deltas, 1 candidata, 4 promoções).

## Definition of Done

- [x] A `sdd-kb` cataloga os atos com ficha e reprova status acima do teto (s1).
- [x] A pessoa pede uma pesquisa e recebe a lista de candidatos antes de qualquer gravação (s2).
- [ ] O `trazer` dos revisores NBC e RTC leva a ficha e o `apoio` (s3).
- [ ] As bases de `sdd/kb/` têm cada linha da lista da s4 decidida pelo Roberto.
- [ ] As bases NBC e RTC passaram pela `sdd-kb` nova (s4); a do IRPF, na F103.

## ⛔ Landmines desta feature

- **Trava de ordem:** nenhuma base mãe do Open publica regra com ficha ou `apoio` antes de a s3 estar publicada; o motor atual não leva nenhum dos dois.
- **`log.md` não ganha operação nova:** o validador antigo recusaria a entrada. A pesquisa se registra na linha "Última pesquisa" do `index.md`.
- **Texto da skill e execuções andam juntos:** `casos/conferir.py`, em `sdd/reports/evidence/KB_DEGRAU_DECISAO_JUDICIAL_s2/`, amarra as 18 execuções aos textos da `sdd-kb`. Mudou um deles, o Verify Gate da s2 reprova até as execuções serem refeitas.
- **Campo por preencher com chaves** (`{artigo}`) já passou como valor e sustentou `confirmado`: teste sempre a ficha com o texto do molde.
- **Colchetes duplos em teste** são lidos pelo `publish-gate` como link interno: monte o valor em pedaços.
- **Tabela dentro do File Manifest do DESIGN** é lida como dependência: ponha a verificação por tarefa numa seção `##` própria.
- **`test_python_resolver.Limpeza`** falha dentro do Claude Code pela proteção do `rm`. As autorizações da s1 e da s2 valeram para uma execução cada: peça outra.

## Eventos

- 2026-12-28 — Release da v2.74.0 no ar: testes da tag verdes em Linux, macOS e Windows; soma do pacote conferida e `sdd-kb` 2.5.0 dentro dele, igual à da tag.
- 2026-12-28 — mudança de escopo: o Roberto incluiu na s4 a atualização da base NBC com a `sdd-kb` nova.
- 2026-12-28 — o Roberto autorizou uma execução do `test_python_resolver.Limpeza` sem a proteção do `rm`; passou.
- 2026-12-27 — o Roberto decidiu que as bases NBC, RTC e IRPF serão atualizadas com a `sdd-kb` nova, depois dela publicada.
- 2026-12-27 — o Roberto decidiu que a linha "Última pesquisa" mantém as lacunas ainda abertas e mostra o antes e o depois, e dispensou as revisões NBC e RTC da spec da s2: o alarme veio só de nomes de site.
- 2026-12-27 — o Roberto decidiu que a ficha exige `classificada_por` e `classificada_em` (achado G04 da governança); o valor anterior e o motivo vão para o `log.md`, sem trava.

## Veredito

- 🟡 CONCERNS: só os avisos do ledger `sdd/releases/KB_DEGRAU_DECISAO_JUDICIAL/s2_v2.74.0.yaml`, sem WAIVED.

---

## Prompt de retomada

```text
Conduza a s3 da F93 no SDD Open (motor dos revisores NBC e RTC), do Define até a publicação. Responda em português.

Contexto: a F93 faz a sdd-kb catalogar e pesquisar decisão judicial, decisão do CARF e solução de consulta. A s1 saiu na v2.73.0 (ficha do ato, campo apoio e teto de status) e a s2 na v2.74.0 (modo Pesquisar, sdd-kb 2.5.0). A s3 faz o comando trazer dos revisores levar a ficha e as fontes de apoio para a base do aluno.
Pasta: a worktree da branch kb-atos-interpretativos (ache com git worktree list). Confira com pwd e git status -sb; se a sessão nasceu em outra pasta, pare e avise.
Leia primeiro: sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md; sdd/anexos/F93/plano-atos-interpretativos.md, seções 3.2, 3.3, 4 (fatia 3), 5 e 8; scripts/motor_revisao.py e scripts/gerar-motor-revisao.py.
Estado do gate da s2: bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL_s2.md saiu 0 em 2026-12-28.

Tarefas:
1. git fetch origin && git merge origin/main. Confira a s2: gh release view v2.74.0, e bash sdd/bin/roadmap.sh fatias F93.
2. Siga .agents/skills/sdd-define/SKILL.md com a feature KB_DEGRAU_DECISAO_JUDICIAL_s3. Pronto quando bash sdd/bin/verify-gate.sh --checar aceitar a spec e nenhum achado das revisões ficar sem decisão.
3. Siga a sdd-drive (desenho, revisão externa do DESIGN, construção). Pronto quando o DRIVE_REPORT disser gate-verde.
4. Revisão externa do código (sdd/bin/adversarial-review.sh) e avaliação em contexto fresco (sdd-build, modo veredito). Pronto com o loop em PRONTO e o veredito PASS.
5. Siga a sdd-release e confira a execução da tag em Linux, macOS e Windows e os arquivos da Release. Depois, a sdd-handoff.

Arquivos da s3: scripts/motor_revisao.py (ler_regra lê apoio; trazer leva as fontes de apoio e as fichas que faltam; ficha mudada aparece nas novidades), as cópias em sdd-nbc-review e sdd-rtc-review regeradas por scripts/gerar-motor-revisao.py, com a versão de cada skill, tests/test_f87_rtc_s4.py e tests/test_f79_nbc_s2.py. Ficha editada pelo aluno não é sobrescrita.

Depois da s3, por decisão do Roberto, as bases NBC, RTC e IRPF precisam ser atualizadas com a sdd-kb nova: RTC e NBC na s4, IRPF na F103.
Decidido pelo Roberto, não pergunte de novo: bash sdd/bin/roadmap.sh decisoes F93.
Não faça: mexer em sdd/kb/ na s3; publicar regra com ficha ou apoio em base mãe antes de a s3 sair; mudar os textos da sdd-kb sem refazer as 18 execuções da s2; publicar o sdd-starter; encerrar a F93.
Landmines: a versão das skills dos revisores sobe em mais de um lugar, confira com python3 scripts/check-versions.py --base v2.74.0; número de 11 dígitos e CPF ou CNPJ fictício são barrados na publicação; test_python_resolver.Limpeza falha dentro do Claude Code, peça autorização ao Roberto; git add só por nome, sem git stash.
```

---

## Histórico de slices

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
