# HANDOFF: Atos interpretativos nas bases normativas (F93, a skill sdd-kb)

> Ficha da feature — **1 arquivo por feature**, slices como subseções (mais recente no topo).

## Ficha

| Attribute | Value |
|-----------|-------|
| **Feature** | KB_DEGRAU_DECISAO_JUDICIAL |
| **Código** | F93 |
| **Objetivo** | quem mantém uma base normativa cataloga decisão judicial, decisão do CARF e solução de consulta, sabe quem cada ato obriga e não consegue tratar como confirmado o que só tem apoio de decisão provisória ou sem efeito geral |
| **Status** | 🚢 s1 publicada na v2.73.0 (`sdd-kb` 2.4.0); a frente segue com o modo Pesquisar (s2), o motor dos revisores (s3) e a correção das bases existentes (s4) |
| **Última sessão** | 2026-12-27 |
| **Branch / pasta** | `kb-atos-interpretativos` · a worktree dessa branch (`git worktree list`) |
| **Artefatos** | `sdd/anexos/F93/plano-atos-interpretativos.md` (o plano das 4 fatias) · da s1: `sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md`, `sdd/features/DESIGN_KB_DEGRAU_DECISAO_JUDICIAL.md`, `sdd/reports/BUILD_REPORT_KB_DEGRAU_DECISAO_JUDICIAL.md`, `sdd/reports/DRIVE_REPORT_KB_DEGRAU_DECISAO_JUDICIAL.md`, `sdd/reviews/LEDGER_REVISAO_KB_DEGRAU_DECISAO_JUDICIAL.md` |
| **Verify Gate** | 🟢 0 — `bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md`, 313 testes, 2026-12-27 |

## Publicado

<!-- publicado:inicio (gerado por sdd/bin/ficha-publicado.py a partir de sdd/releases/; não edite à mão) -->
- 2026-12-27 · s1 · 2.73.0 · parcial · CONCERNS · deploy release automática pelo workflow release.yml (push na main com a tag v2.73.0 no mesmo commit) · trilha completa · daa0a394
<!-- publicado:fim -->

## Falta

Ordem das fatias: `bash sdd/bin/roadmap.sh fatias F93`.

1. **Conduzir a s2, modo Pesquisar** (`sdd-kb` 2.5.0): plano, seções 3.6 e 4.
2. **Conduzir a s3, motor dos revisores NBC e RTC**: o `trazer` leva a ficha e as fontes de `apoio` para a base do aluno.
3. **Levar a s4, correção das bases existentes, só até o DEFINE** com a lista de mudanças, item por item: ela muda conteúdo que o Roberto decide.

🐛 bug fix
- a legenda de `sdd/kb/rtc-legislacao/fontes/CATALOGO.md` ainda lista os 9 tipos antigos e põe notícia oficial em `ato-tecnico` (é da s4).

✨ melhoria
- ler na fonte oficial a IN RFB 2.058/2021 (se mudou depois da IN RFB 2.183/2024) e o Regimento do CARF consolidado, arts. 99, 123 e 129: não abriram por acesso automático, e os textos da skill dizem isso.
- barrar CPF sem pontuação na ficha (G14, adiado): 11 dígitos seguidos também aparecem em número de processo.
- rodar o caso `ingerir-instrucao-no-ato` do `evals/cases.json` contra um modelo; hoje ele só existe no arquivo.
- pôr preço de `claude-opus-5-6` e `claude-haiku-5-5` em `sdd/precos/`: o custo da sessão saiu `n/d`.
- publicar o `sdd-starter` com a `sdd-kb` 2.4.0: a cópia foi gerada só como teste.

Curadoria: na fila (`sdd/curadoria/fila/KB_DEGRAU_DECISAO_JUDICIAL/20261227T213519Z`: 9 deltas, 1 candidata, 4 promoções).

## Definition of Done

- [x] A `sdd-kb` cataloga os atos com ficha e reprova status acima do teto (s1).
- [ ] A pessoa pede uma pesquisa e recebe a lista de candidatos antes de qualquer gravação (s2).
- [ ] O `trazer` dos revisores NBC e RTC leva a ficha e o `apoio` (s3).
- [ ] As bases de `sdd/kb/` têm cada linha da lista da s4 decidida pelo Roberto.

## ⛔ Landmines desta feature

- **Trava de ordem:** nenhuma base mãe do Open publica regra com ficha ou `apoio` antes de a s3 estar publicada; o motor atual não leva nenhum dos dois.
- **`log.md` não ganha operação nova:** o validador antigo recusaria a entrada. A pesquisa se registra na linha "Última pesquisa" do `index.md`.
- **Campo por preencher com chaves** (`{artigo}`) já passou como valor e sustentou `confirmado`: teste sempre a ficha com o texto do molde.
- **Colchetes duplos em teste** são lidos pelo `publish-gate` como link interno: monte o valor em pedaços.
- **Tabela dentro do File Manifest do DESIGN** é lida como dependência: ponha a verificação por tarefa numa seção `##` própria.
- **`test_python_resolver.Limpeza`** falha dentro do Claude Code pela proteção do `rm`. A autorização de 2026-12-27 valeu para uma execução só: peça outra.

## Eventos

- 2026-12-27 — o Roberto decidiu que a ficha exige `classificada_por` e `classificada_em` (achado G04 da governança); o valor anterior e o motivo vão para o `log.md`, sem trava.
- 2026-12-27 — o avaliador de contexto fresco reprovou o 1º ciclo (campo por preencher aceito) e aprovou o 2º.

## Veredito

- 🟡 CONCERNS: só os avisos do ledger `sdd/releases/KB_DEGRAU_DECISAO_JUDICIAL/s1_v2.73.0.yaml`, sem WAIVED.

---

## Prompt de retomada

```text
Conduza a s2 da F93 no SDD Open (modo Pesquisar da skill sdd-kb), do Define até a publicação.

Contexto: a F93 faz a sdd-kb catalogar decisão judicial, decisão do CARF e solução de consulta. A s1 saiu na v2.73.0 (sdd-kb 2.4.0): tipos de fonte, ficha do ato e teto de status. A s2 acrescenta o modo Pesquisar (sdd-kb 2.5.0).
Pasta: a worktree da branch kb-atos-interpretativos (ache com git worktree list). Confira com pwd e git status -sb; se a sessão nasceu em outra pasta, pare e avise.
Leia primeiro: sdd/handoffs/HANDOFF_KB_DEGRAU_DECISAO_JUDICIAL.md; sdd/anexos/F93/plano-atos-interpretativos.md, seções 3.6, 4 (fatia 2), 5 e 8; .agents/skills/sdd-kb/SKILL.md e references/manutencao.md, normativo.md, sourcing.md e como-falar.md.
Estado do gate da s1: bash sdd/bin/verify-gate.sh --strict sdd/features/DEFINE_KB_DEGRAU_DECISAO_JUDICIAL.md saiu 0 em 2026-12-27.

Tarefas:
1. git fetch origin && git merge origin/main. Confira a s1: gh release view v2.73.0, e bash sdd/bin/roadmap.sh fatias F93.
2. Siga .agents/skills/sdd-define/SKILL.md com a feature KB_DEGRAU_DECISAO_JUDICIAL_s2. Pronto quando bash sdd/bin/verify-gate.sh --checar aceitar a spec e as revisões de governança, NBC e RTC não tiverem achado sem decisão.
3. Siga a sdd-drive (desenho, revisão externa do DESIGN, construção). Pronto quando o DRIVE_REPORT disser gate-verde.
4. Revisão externa do código (sdd/bin/adversarial-review.sh) e avaliação em contexto fresco (sdd-build, modo veredito). Pronto com o loop em PRONTO e o veredito PASS.
5. Siga a sdd-release e confira a execução da tag em Linux, macOS e Windows e os arquivos da Release. Depois, a sdd-handoff.

Arquivos da s2: references/pesquisar.md (novo, com linha no MANIFEST.txt), references/manutencao.md, references/como-falar.md, SKILL.md, assets/INDEX_NORMATIVO_TEMPLATE.md e evals/cases.json (site recusado, página com instrução para a IA, sem internet, resumo de busca sem fonte lida).

Decidido pelo Roberto, não pergunte de novo (bash sdd/bin/roadmap.sh decisoes F93): a pesquisa só roda com o sim da pessoa e é oferecida uma vez, ao criar a base; decisão provisória, repercussão geral e repetitivo sem manifestação da PGFN ficam em premissa; notícia oficial sai de ato-tecnico, caso a caso; CARF e solução de consulta entram na frente.
Não faça: mexer em sdd/kb/ ou em scripts/motor_revisao.py; criar operação nova no log.md; contornar site que recusa acesso automático; tratar "não consegui acessar" como "não encontrado"; publicar o sdd-starter; encerrar a F93.
Landmines: a versão da skill sobe em 3 lugares (SKILL.md, evals/cases.json, CHANGELOG.md), confira com python3 scripts/check-versions.py --base v2.73.0; teste da sdd-kb tem cópia em scripts/starter/raiz/tests/; número de 11 dígitos e CPF ou CNPJ fictício são barrados na publicação; test_python_resolver.Limpeza falha dentro do Claude Code, peça autorização ao Roberto; git add só por nome, sem git stash.
```

---

## Histórico de slices

### s1, tipos de fonte, ficha do ato e travas — 2026-12-27

- Define, Design, piloto de 25 tarefas, revisão externa, avaliação e publicação numa sessão só, com a publicação autorizada pelo Roberto.
- O piloto parou uma vez, na tarefa 25: o `publish-gate` leu um valor de teste como link interno.
- As 11 bases de `sdd/kb/` dão a mesma saída da 2.3.4, byte a byte.
- Revisão externa: 3 rodadas do DESIGN e 1 do código, US$ 0,84 ao todo.
