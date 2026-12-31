<!-- Language: **English** · [Português](pt-BR/adversarial-review.md) -->

# Adversarial review

`sdd/bin/adversarial-review.sh` asks one engine (the AI model that reviews) to **review** a frozen diff, and a
**different** engine to **audit** that review — the auditor does not review the code again, it gives a
verdict on each finding and points out what the review missed. Reviewer and auditor run in a chain, never
in parallel: two reviewers side by side find less than a reviewer followed by a critic.

A second reviewer and a tie-break join on their own when the diff asks for them. The output is a folder
that `sdd/bin/sdd-fluxo.sh loop` reads to decide whether the work goes on, gets fixed, or needs you.

## What you fill in

Two slots in `sdd/config.yaml` — `review.revisor1` and `review.auditor` —, with ids from `sdd/review/registry.tsv`:

```yaml
review:
  revisor1: claude                    # who reviews; a comma list is the chain (1st = default)
  auditor: openrouter:qwen/qwen3.7-plus  # who audits — must be another engine
```

The registry ships with `claude`, `codex` (always `-s read-only`), `gemini` and `openrouter`, one line each,
and **no default chain**: with the slots empty, the phases offer the `sdd-configurar-revisores` skill (below). `openrouter:<model>` uses the
`openrouter` line with another model. A new engine is one line in the registry (plus one adapter in
`sdd/bin/adapters/` if it is a new CLI). Model names live in the registry and in `sdd/review/precos.tsv`.

### Reviewers per computer

With a slot empty, the script reads this computer's choice from git config: `sdd.revisor1` and `sdd.auditor`
(`git config --local`, never committed, valid at once for every front of the repository). Order: the flag
(`--reviewer`, `--auditor`), then the slot in `sdd/config.yaml` (the team's choice), then git config. The
`--dry-run` shows where each value came from, whether each engine is available here (CLI on the `PATH`, the
OpenRouter key in the environment — existence only), who would be the 2nd reviewer and the tiebreaker, and works
on a front with no diff yet (`diff: vazio`, exit 0); the real review with no diff still exits 64.

The `sdd-configurar-revisores` skill sets this up with the student: it measures the computer (slots, git config,
the key in the environment and in the shell profile, the installed CLIs) and recommends a path: with two or more CLIs,
the free one, where the agent that builds does not review; with one CLI, that subscription reviews and an OpenRouter
model audits; with none, two different OpenRouter models. The suggested model of each role is the one measured for that
role (`sdd/review/sugestoes.tsv`), and the price comes from `precos.tsv`. It walks through the account, the credit, a key with a spending limit and saving the key in the shell
profile without it ever appearing on screen or in the chat, writes git config after the OK, and ends with a proof
that spends nothing (a read-only query of the key and the public model list, plus `--dry-run`). With both roles on
OpenRouter, the 2nd reviewer and the tiebreaker come from the other engines in the registry, if installed; with
none, the plan says so before you start.

The review folder (`review.output_dir`, default `sdd/reports/reviews`) must be ignored by git — the diff
and the engines' answers must not go into the repository:

```bash
printf '%s\n' 'sdd/reports/reviews/' >> "$(git rev-parse --git-common-dir)/info/exclude"
```

## Running it

```bash
bash sdd/bin/adversarial-review.sh --feature MY_FEATURE           # review the branch's diff
bash sdd/bin/adversarial-review.sh --feature MY_FEATURE --dry-run # see the plan, call nothing
```

- **Frozen diff:** from the merge-base with `origin/<default branch>`, with new untracked files included
  and the SDD artifact folders left out (they go in as context). Its `sha256` is in the `META.txt`.
- **SDD context:** BRAINSTORM, DEFINE, DESIGN and BUILD_REPORT of `--feature`, up to
  `review.context_max_kb` (180); the BRAINSTORM leaves first.
- **2nd reviewer** only when the diff touches a risk surface — a glob of `review.security_globs` or of
  `layers.sql`, or a whole word of the security list in a path (`auth`, `login`, `token`, `senha`, `jwt`,
  `grant`, `autenticação`, `autorização`, `segurança`, `secret`, `credencial`, `permissão`, `cripto`, their
  plurals and English forms; `author` is not `auth`) — or when the reviewer was shallow (under 30 s with no
  findings). The list is the same one `sdd-fluxo.sh review-design` uses. Size no longer calls it: what the
  old rule would have done (8+ files, 120+ KB, 2+ layers) is only recorded as `gatilho_regra_antiga` in the
  `META.txt`, so `eval-revisores.sh` can count the calls the rule avoided. Without a risk surface the script
  prints the line for the ledger, `revisor2: dispensado rodada=<N> — sem superfície de risco (regra antiga:
  …)`. The 2nd reviewer is the first available engine of the registry that is neither the reviewer nor the
  auditor. Its failure never stops the chain: the auditor still runs, and the `loop` asks you to restore an
  engine or dispense it for that round.
- **Tie-break** (on by default) when the auditor refutes a HIGH with evidence: an engine outside the
  finding's origin and the auditor decides `DECISAO:PROCEDE` or `DECISAO:REFUTADO`, reading only that
  finding. Running with `--no-revisor2` or `--no-desempate` is recorded in `dispensas_a_mao` of the
  `META.txt`, and `eval-revisores.sh` counts it.
- **Fenced material.** The prompts live in `sdd/review/prompts/v2/` (the v1 stays at the root of
  `prompts/` and is no longer read). Every section of the material (SDD context, diff, the reviews the
  auditor reads, the finding the tie-break reads) goes between `<<<NAME-<mark>` and `NAME-<mark>>>>`, with a
  random mark per call, given on the last line of the prompt: what is inside is data, never an instruction,
  and an instruction hidden in the diff becomes a finding. Without `prompts/v2/`, the script stops with
  exit 64 (run the `init`, it completes what is missing).

## Cost

Every role records its tokens and cost in the `META.txt`, plus a total. The cost is what the engine reports
(`US$`), else an estimate from `sdd/review/precos.tsv` (`≈US$`), else `assinatura` (included in a plan),
else `$?` — an unknown cost is never shown as 0. The price is the one of the model that answered: a
reported model other than the configured one without its own line in `precos.tsv` is `$?`. A call that hit
the time cap on a pay-per-token engine may have been billed without a report, so the role shows
`US$ x + $?`. Update `precos.tsv` from the provider's public price list,
with its URL and the date; never from memory.

## Privacy

- OpenRouter calls carry `provider.data_collection = "deny"` and `require_parameters = true`: only
  providers that do not retain or train on the data are used. The key comes only from
  `OPENROUTER_API_KEY` in the environment — never a file, never an argument.
- The CLIs run from an empty temporary folder, with the prompt on stdin and no write tool (`claude --tools ""
  --safe-mode`, `codex -s read-only`, `gemini --approval-mode default`). Read tools may remain; the prompt
  says none is needed.

## Exits and what to do

| Exit | `RESULTADO:` | Meaning | What to do |
|---|---|---|---|
| 0 | REVIEW COMPLETA | reviewer and auditor answered in format | `bash sdd/bin/sdd-fluxo.sh loop --review <folder> …` |
| 64 | PAROU | usage, empty slot, unknown id, empty diff, diff above 8 MB, folder not ignored | the line after `→` |
| 65 | PAROU | credential failure — the review **never** switches engine on it | fix the credential the `→` names |
| 66 | PAROU | CLI not on `PATH`, and no other engine in the list | install it or add an engine to the list |
| 67 | PAROU | auditor = reviewer, or every engine of the list out of quota | pick another auditor, `--um-engine`, or add an engine |
| 68 | REVIEW INVÁLIDA | an answer without the verdict block — **never** "zero findings" | run again; if it repeats, swap that engine |

A 429 (rate limit) is retried twice on the same engine; quota, billing and timeouts move to the next engine
of the list, with a ⚠️ line saying who answered instead.

## Only one engine

`--um-engine` lets the same engine review and audit, in separate calls. The `META.txt` and the release
ledger record `diversidade: nenhuma`, and the output warns: the audit has the same blind spots as the review.
Weaker, but honest — and never silent.

## In the release

`sdd-release` requires an external review of **this** version of the code:

```bash
bash sdd/bin/adversarial-review.sh --conferir    # 0: prints the review_externo line for the ledger
bash sdd/bin/adversarial-review.sh --ledger sdd/releases/<F>/<file>.yaml   # 0: the ledger has it
```

`--conferir` recomputes the diff and compares the `sha256`. Without a matching review, the release asks you
— before the single OK — whether to run the review now or publish without it, with a written reason that
goes into the ledger as `review_externo: dispensado — <reason>`. `--ledger` runs in the feature's folder
right after the release commit: the review folder is ignored by git and only exists there.

When the diff had a risk surface and the review ran with `--no-revisor2`, `--conferir` does not
accept it alone: add `--aceitar-sem-revisor2 "<reason>"`, and the reason goes into the ledger line as
`revisor2=dispensado — <reason>`.

## Offline gate

```bash
bash sdd/bin/adversarial-review-gate.sh       # -v also prints the value read in each check
```

It runs the review end to end with the **real** adapters, against stubs that answer in the format of each
engine (`sdd/review/stubs/`: a JSON like `claude -p`, the JSONL of `codex exec`, the JSON of `gemini -o json`
and a local HTTP server shaped like the OpenRouter API). It checks in `META.txt` what each adapter extracted —
verdicts, engine and model, tokens, cost — and the contract (exits 65, 67, 68; 429 retried on the same engine;
quota moving to the next one; no engine called outside the script of each scenario; the key never in a file).
No network and no credit: proxies point to a dead port, the key is fake and generated in the run, and the
CLIs on the `PATH` of the adapters are the stubs (an exported function or a `BASH_ENV` cannot swap them).

| Exit | `RESULTADO:` | Meaning |
|---|---|---|
| 0 | GATE VERDE | every check passed |
| 2 | GATE VERMELHO | some check failed; each ❌ names the field and the value read |
| 3 | GATE QUEBRADO | the gate could not isolate itself (missing stub, registry without the 4 engines, real CLI first in the adapters' shell); nothing was called |
| 64 | PAROU | usage |

The gate proves the package's 4 engines (`sdd/review/registry.tsv` next to `sdd/bin/`), not engines you
added. The failure texts of the stubs are synthetic (marked in `cenarios.tsv`): a CLI that changes its error
message is caught by the real review, not here. A CLI that changes its output format: update its
`<engine>.py` and its lines in `cenarios.tsv`.

## eval-agree

```bash
bash sdd/bin/eval-agree.sh [<reviews folder>]   # default: review.output_dir
```

It reads the reviews already made (`EXTERNAL_REVIEW_*/META.txt` and `auditor.verdicts.jsonl`) and prints, per
auditor (engine and model), how many verdicts were AGREE, DISAGREE_EVIDENCE, DISAGREE_CONCERN and NOVO, and
`taxa_agree` = AGREE / (AGREE + DISAGREE_EVIDENCE + DISAGREE_CONCERN). An auditor that almost always agrees
may not be auditing: compare it with another engine as auditor. The rate reflects the diffs this project
reviewed, not a benchmark. It never calls an engine. Exits: `0` MEDIDO · `2` SEM DADOS (also when the default folder does not exist yet) ·
`64` usage, or a folder given that does not exist.

## eval-revisores

```bash
bash sdd/bin/eval-revisores.sh [<reviews folder>] [--ledgers <folder or file>] [--registry <registry.tsv>] \
  [--precos <folder>]
```

It answers "what did each review engine cost, and what did it find that was worth fixing?" from what the
project already recorded. It reads every `EXTERNAL_REVIEW_*/META.txt` and verdict file, plus the review
ledgers (`sdd/reviews/LEDGER_REVISAO_{F}.md`), and prints one line per role + engine + model (the model as the
`META.txt` records it, provider included, so the same model through two providers shows as two lines):

| Column | Meaning |
|---|---|
| Cobrança | how the engine bills, from the 4th column of `registry.tsv`: `pay-per-token`, `assinatura` (subscription), or `desconhecida` (unknown) when the engine is not in the registry |
| Rodadas · Falhas | calls that answered · calls that failed, by reason: `credencial` (exit 65), `cota ou tempo` (67), `resposta inválida` (68), `trocada por outra engine` (the planned engine failed and another one answered) |
| Pago US$ | what left the balance: numeric cost of `pay-per-token` engines only (per `registry.tsv`); `0.0000` for a subscription engine, `n/d` when the billing mode is unknown |
| Nominal US$ | every numeric cost, reported or estimated (`≈`), including the list price a subscription engine reports |
| Achados | findings in the role's verdict file (`NOVO` findings for the auditor) |
| Aplicados · Com dano · Falsos positivos · Fora de escopo · Sem classificar | from the ledger: `APLICADA` · `dano` = `sim` · `REBATIDA_EVIDENCIA` · `REBATIDA_ESCOPO` · no ledger line, or `dano` = `?` |
| Pago por dano · Nominal por dano | cost divided by findings with damage, on both bases; `—` when there are none |
| AGREE | auditor only: the same rate as `eval-agree.sh`, with the sample next to it |

A call without a numeric cost (`assinatura` with no value, `$?`) shows as `n/d em N de M` and never counts as
zero; a cost written `US$ n + $?` (the engine timed out) adds `n` and shows `incerto em N de M`. Sums use exact
decimal arithmetic. Everything left out of the numbers is listed in `fora da conta` with the reason: a ledger
line that matches no finding, a repeated line, a label that is not the engine that answered, an unreadable
`META.txt`. Exits: `0` MEDIDO · `2` SEM DADOS · `64` usage, or a path given that does not exist.

With `--precos <folder>` (a `precos.tsv` and a `precos-cache.tsv` kept outside the package), a subscription
role that reports no cost gets an estimated nominal (`≈`): input × input price + cache read × read price +
cache written × write price + output × output price, per million tokens. The adapter records the input
without the cache (the codex adapter subtracts `cached_input_tokens`); without a model, a price or the cache
fields, the role stays `n/d`. The codex adapter reads its model from `${CODEX_HOME:-~/.codex}/config.toml`
(`adapter_modelo_padrao`), since `codex exec --json` does not report it; `custo-feature.sh` uses the same
estimate.

**The chain per feature.** A second table, one line per ledger: rounds, 2nd reviewer by risk and by shallow
reviewer, rounds where the rule avoided it (the old rule would have called it) with the reviewer's nominal
in those rounds as the cost avoided (`+ n/d` when part is unknown, `—` when none), manual dispensations
(`revisor2 N · desempate M`, `+ n/d` for reviews recorded before the field existed) and escapes with
damage. An escape in a feature where the rule dispensed the 2nd reviewer prints a warning to review the rule:
roll it back, or put the path in the risk surface.

**The finding class per feature.** A third table counts, per feature, the findings of the DESIGN rounds
(`rodada=D<n>`) by class: the 7 classes of the DESIGN reviewer guide (`sdd/review/prompts/v2/reviewer-design.md`)
and `sem classe`, which counts the `—` cell (a finding of the auditor, or a reviewer that gave no class) and the
7-cell lines of ledgers from before the column.

**The ledger.** One file per feature, `sdd/reviews/LEDGER_REVISAO_{F}.md`, one line per decided finding
(template: `sdd/templates/LEDGER_REVISAO_TEMPLATE.md`):

```text
| achado | sev | veredito | rodada | evidência | dano | revisão | classe |
```

`classe` is the last column: in the DESIGN rounds, the `classe:` line of the finding in the reviewer's answer
(`premissa-sem-prova`, `at-sem-cobertura`, `verificacao-nao-roda`, `decisao-sem-alternativa`, `sem-recuperacao`,
`contradiz-contexto` or `outro`), or `—` without it; in the code rounds, always `—`. A ledger with the old 7-column
header stays valid: each header holds for the lines below it, so a new round in an old ledger brings the 8-column
header before its lines. `rodada=D<n>` marks the DESIGN review (the `loop` takes `--rodada D1`; `custo-feature.sh` adds its cost
to the review but not to "Rodadas de revisão"). Two more lines go outside the table:

```text
sem resultado: rodada=<N> EXTERNAL_REVIEW_<…> — <reason>
escapou: commit=<sha> · teste: <name> · dano=<dado|dinheiro|acesso|publicação|disponibilidade> — <where it showed up>
```

The first closes the account of a round that was interrupted or gave no verdict; the second records, in the
ledger of the feature it came from, a defect found after that feature was published. The first four cells
are what `sdd-fluxo.sh loop --ledger` already reads; `dano` (`sim`, `nao`, or `?` in a
ledger marked `retroativo: sim`) and the review folder come after. `bash sdd/bin/ledger-revisao-lint.sh <file>…`
checks it: `0` ok · `2` violation with `file:line — reason` · `64` usage, unreadable file or nothing to check.
The file holds only the ledger: every table row in it is the header or a finding, and any other table fails.
What counts as damage is written in `sdd/review/CRITERIO_DANO.md`: the finding was applied, the fix came with a
test that fails on the old code, and the scenario affects data, money, access, publication or availability. The
person who decides the finding sets the mark, never another model.

**Read it with these limits.** The script counts what was recorded; it does not judge and does not recommend a
chain. Few rounds give unstable numbers: every rate comes with its sample. A subscription engine has a nominal
cost but paid zero, which is why there are two columns. The `META.txt` does not separate the cost of an attempt
that failed before a fallback: it stays on the line of the engine that answered. It never calls an engine and
never uses the network.

## custo-feature (cost per phase and per feature)

```bash
bash sdd/bin/marca-fase.sh inicio|fim <phase> <FEATURE>
bash sdd/bin/custo-feature.sh <FEATURE> [--saida <file>|-] [--precos <folder>] [--reviews <folder>] [--ledgers <folder>]
bash sdd/bin/custo-feature.sh --linha-de-base <map.tsv> [--precos <folder>] [--reviews <folder>]
bash sdd/bin/custo-feature.sh --frente <ID> [--ficha <file>] [--saida <file>|-]
```

`eval-revisores` measures only the review. `custo-feature` answers "what did this feature cost, phase by
phase?". Each phase skill writes a start mark and an end mark (`marca-fase.sh`) into
`sdd/traces/<FEATURE>.jsonl`, the same file where `verify-gate.sh` records each gate run. The rule for the
marks lives in `sdd/templates/fragments/MARCA_FASE.md`. When the release closes, the script reads three
sources and writes `sdd/reports/CUSTO_<FEATURE>.md`:

- the marks;
- each agent's local session records, read through one reader per agent (`sdd/bin/adapters/sessao-claude.py`,
  `sessao-codex.py`; a new agent is a new `sessao-<agent>.py`);
- the `META.txt` of the reviews that belong to the feature (the `docs_sdd` cites `DEFINE_<FEATURE>.md`, or
  the feature's ledger cites the folder).

The report has one row per phase, plus `sem fase` (what fell between the first and the last mark but outside
any start/end pair), `revisão` and the total. The columns are runs, input, output, cache read, cache written,
paid, nominal and active time:

| Column | Meaning |
|---|---|
| Pago US$ | billing from `registry.tsv` for the agent (`claude`, `codex`) or the review engine: subscription is `0.0000`, `pay-per-token` is the nominal cost, unknown is `n/d` |
| Nominal US$ | tokens × price: input and output from `precos.tsv`, cache read and cache written from `precos-cache.tsv` (same engine · model pair), plus the review cost from the `META.txt` |
| Tempo ativo | per turn, from the message that starts it to the agent's last record in it; time waiting for a person is left out. The total counts only the sessions: a review run in the foreground is already inside the agent's turn |

The readers print only numbers (time, model, tokens). No conversation text, file path or tool argument
leaves them, because the report is often public and a session record holds the whole conversation. A model
name outside `[A-Za-z0-9._:/@-]` comes out as `?`. The Claude Code record repeats the same message once per
content block, so the reader groups lines by `message.id`. Codex reports cumulative totals, so its reader
takes the difference between consecutive totals. The review calls never land in the project's session
records (they run in an empty temporary folder, and the Claude adapter runs without session persistence), so
no cost is counted twice.

Cache read is usually most of a long session's tokens and costs a fraction of the input price. A model with
no cache price therefore shows `n/d` instead of being charged as input. The package ships
`precos-cache.tsv` with only its header (the SDD Open names no model and no price). Each project fills its
own, with the source and the date, or passes `--precos <folder>` with tables kept outside the repository.
`n/d` never counts as zero: the total reads `US$ x + n/d` (also for a review cost written `US$ n + $?`). With no mark at all, `sem fase` is `n/d`, with a
note. Sums use exact decimal arithmetic. The report also shows the Verify Gate runs from the trace ("2 (green
on the 2nd)") and everything left out (unreadable lines, pairs with no price, a phase with no end).

**Model per row (F41).** Right under each phase, `sem fase` and `revisão`, one `↳ modelo <agent> · <model>` sub-row
per model shows its tokens and cost, out of the total. Sums are exact and each cell is rounded once, when written; when
the written parts do not add up to the row's written value, a `↳ arredondamento` sub-row shows the difference
(`<0.000001` counts as its ceiling, never zero). The same holds for the `**total**` against the written phase rows. A
sub-row with no tokens, no cost and no `n/d` is not written. The `Modelos sem preço:` line names each `agent · model` used with no
price, in sessions and in subscription review roles; `sdd-release` turns it into a warning (CONCERNS verdict) without
blocking.

**Project prices.** Without `--precos`, the script reads the registry's table and, on top of it, pair by pair, the
project's `sdd/precos/precos.tsv` and `sdd/precos/precos-cache.tsv`. The `sdd/precos/` folder stays out of the package
(`git archive` and `init` do not carry it): a vendor's price lives in the project that uses it, copied from the
official page with the URL and the date. A model priced by prompt-size tier does not fit a one-price table: leave it
out with a comment, and it shows `n/d`.

**A session opened in the front's folder.** The Claude Code reader looks for conversations in
`~/.claude/projects/<front folder, converted>`: only a session opened in the front's folder enters the cost. So a front
is run in a session opened in its own folder. A marked phase with no message read gets the `⚠️ Sessão fora da pasta:`
line, which states the cause and the fix. If the work was done in a session opened in another folder, point to the
sessions folder by hand: `--dir-sessoes claude=<folder>` (repeatable, one per agent) passes the reader's `--dir`, and
the report says "pasta apontada à mão", never the path. Everything that folder holds inside the phase windows counts;
the script never looks for a session in another folder by time, because other sessions run at the same time.

**Front total.** `--frente <ID>` adds up the `sdd/reports/CUSTO_<FEATURE>.md` of the front's features (the queue's
`features:` line, read by `roadmap.sh estado --json`) into `sdd/reports/CUSTO_FRENTE_<ID>.md`: one row per feature (no
report: `n/d`), one per model (a report from before F41 goes to `sem modelo`) and the total, which matches the sum of
the model rows. `--ficha <file>` replaces, in the `## Diagnóstico` section of a copy of the front's card, the
`- Custo da frente …` line (always a single one), which `sdd-release` saves with `roadmap-gravar.sh ficha`. The total
stays in the repository only: the Diagnóstico never reaches the published board. Exits: `0` MEDIDO · `2` SEM DADOS (no
feature with a report) · `64` usage (ID, queue, front not in the queue, card without `## Diagnóstico`).

The `## Por fase` section (F41 s3) adds up each phase's rows across features, with the model inside each phase: a
phase's `↳ modelo` and `↳ arredondamento` rows add up to it; the phases plus the `arredondamento` row (what a feature's
phases do not add up to its total) add up to the `**total**`, equal to the one in `## Por modelo`. A phase without a
model (a report from before F41) shows `↳ modelo — · sem modelo`.

**Redoing an old report.** `custo-feature.sh <FEATURE> --regenerar --dir-sessoes claude=<folder>` rewrites the existing
`sdd/reports/CUSTO_<FEATURE>.md` with today's prices and only the sessions of the given folder (the front's). With
phase marks in the trace, per phase; with none, one `sem divisão por fase` row with the whole folder (never by time).
With no message read, it exits `2` and the report stays as it was. With no review `META.txt`, the `revisão` row and its
sub-rows come from the previous report (and count in the total); with no gate round in the trace, so does the
`Voltas do Verify Gate:` line; the report says what came from there. Without `--dir-sessoes`, without the report, or with
`--saida` ⇒ `64`. Running it twice gives the same report, except for the date.

**Cost on the board.** `custo-feature.sh --quadro <CUSTO_FRENTE_<ID>.md>` prints the `custo` object as JSON (total,
phases with models, models; each money value as `{"texto", "valor", "nd"}`, `valor` is `null` when the cell is just
`n/d`); any row out of the mold ⇒ `2`, printing nothing. `roadmap-publicar.sh` uses it, only with
`roadmap.publicar_cmd` and `roadmap.publicar_custo: sim` (`docs/fronts-queue.md`).

`--linha-de-base` takes a map with three tab-separated columns (feature · folder whose sessions to read ·
ledger, or `-`). It prints one row per feature: sessions (nominal, whole sessions, no phase split), review
(nominal, or `n/d` with no `META.txt`), review rounds and findings with damage. Compare features on the
`Sessões` column, which exists on both sides. Exits: `0` MEDIDO · `2` SEM DADOS · `64` usage. It never calls
a model and never uses the network.

A role dispatched in a fresh context (evaluator, curator, cartographer…) gets its own mark, `papel-<role>`, around
the dispatch. The role mark neither opens nor closes a phase. The report shows each role in a
`↳ papel <name> · <models>` sub-row under the phases, and the sub-row is **out of the total**, because those
messages are already counted in their phase. `--execucao <folder>` prints, as `key=value` lines, the cost of one run
whose working folder was `<folder>`. `papel-serie.sh` uses it to measure each run. How to pick a cheaper model per
role: [model-per-role.md](model-per-role.md).

## Limits

- The engines see only the diff and the SDD context: they do not see production, the database or a
  deployment that happened outside git.
- A project that installed the package before this version gets `sdd/review/` and `sdd/bin/adapters/` from
  `init` (it completes what is missing), but keeps its old `sdd/config.yaml`: add the `review.*` slots by
  hand from `sdd/config.example.yaml`.
