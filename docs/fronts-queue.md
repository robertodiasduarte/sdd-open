<!-- Language: **English** · [Português](pt-BR/fronts-queue.md) -->

# The fronts queue: `sdd/ROADMAP.md` and `roadmap.sh`

The phases (Define, Design, Build, Release) control what happens **inside** one feature. When a project has several
fronts at once, three questions are left without a command: *what do I do now?*, *what is open and forgotten?* and
*is the written plan still true?* The fronts queue answers them.

## The queue holds only what a person decides

`sdd/ROADMAP.md` lives on the default branch. Copy [the template](../sdd/templates/ROADMAP_TEMPLATE.md) to start.

```markdown
formato: 1
corte: v2.30.0

## F33 Roadmap
- features: F33_ROADMAP
- branch: feat/f33-roadmap
- por que: one line on why it sits here

## F34 Smoke test
- depois de: F33
- features: F34_SMOKE
```

- **Position is order.** A front "on hold" is simply lower in the queue.
- **Keys:** `features` (the features of the front: a slice with its own id, or a feature whose ledger has `s1`, `s2`…),
  `depois de` (only when the dependency is real), `branch`, `proxima` (the next slice, never "2 of 3"), `por que`, and
  `decisao: encerrada|descartada AAAA-MM-DD, motivo` for a front closed or dropped without a final ledger.
- **No status.** Phase, published slices and "in progress" are derived on each run from the documents, the release
  ledgers, the worktrees and the branches. A status key is rejected.
- **`corte`** (a tag or a date) marks the past: whatever was published up to it does not ask for a line.
- **One writer:** the queue changes only on the default branch.

## The commands

All of them read the queue from `origin/<default branch>` (or the local branch without the remote), never write, never
use the network, and exit `11` with no warning when the queue does not exist.

| Command | Answers | Exit codes |
|---|---|---|
| `bash sdd/bin/roadmap.sh estado` | the queue in order: state, phase, slices, where it is, last movement, open count | `0` · `2` malformed queue · `10` empty |
| `bash sdd/bin/roadmap.sh quadro` | the same fronts as `estado`, in the board columns NÃO INICIADO (not started) · PRÓXIMO (the `proximo` front, if it has not started) · EM ANDAMENTO (open) · PUBLICADO (closed); dropped fronts sit outside the columns | same as `estado` |
| `bash sdd/bin/roadmap.sh proximo` | one front: the first not closed whose dependencies are closed, with the next action and the command that starts it | `0` · `10` nothing to do · `20` blocked (unknown `depois de`, unresolved `corte`, only fronts that depend on a dropped one) · `2` |
| `bash sdd/bin/roadmap.sh lint` | writing errors in the queue (fail) and drift from the disk (warn) | `0` · `2` |
| `bash sdd/bin/roadmap.sh codigo <FEATURE>` | the feature's catalog code, `CODIGO: F<n>.<k>` (see below); `<FEATURE>_s<m>` gives `CODIGO: F<n>.<k>/s<m>` | `0` · `10` no code · `2` · `64` |

**The resume card: `cartao.sh`.** `estado` shows the whole queue; whoever comes back from an interruption wants only
the work of the folder they are in. `bash sdd/bin/cartao.sh` answers in up to 8 lines: the front, what it is for, the
slice, the phase, the task in progress and how to see the queue. In the conversation, ask "onde estou?" or "voltei". A smaller
card also shows up by itself when each phase opens (Brainstorm, Define, UX Review, Design, Build and Release) and, in Build,
before each task.

| Command | Answers | Exit codes |
|---|---|---|
| `bash sdd/bin/cartao.sh --abrindo <phase>` | the opening card, a list of up to 5 items, with that phase in progress; more than one open feature: one item with the names. `abertura.sh` calls it and stays silent outside `0` | `0` · `10` · `64` |
| `bash sdd/bin/cartao.sh --tarefa [--feature <FEATURE>]` | the Build task in progress, in up to 2 items: "Tarefa N de M" and "Pronto quando" | `0` · `10` also without the task list · `20` · `64` |
| `bash sdd/bin/cartao.sh [--feature <FEATURE>] [--raiz <dir>]` | the card of this folder's branch | `0` · `10` outside a front (default branch, detached HEAD, nothing started) · `20` more than one open feature: pick one with `--feature` · `64` |

- **Where it comes from.** The front, from the queue (the one with this folder's branch); "Para quê", from the
  Objetivo of the front's card; the slice, from `roadmap.sh fatias`; the phase, from the documents the branch changed
  and the last phase mark; the task, from the first `- [ ]` of `sdd/reports/progress/PROGRESS_<FEATURE>.md`, which
  `sdd-build` writes in every build.
- **In plain words.** Each text has a place for the version anyone understands, up to 160 characters, and the card shows it
  first: the 1st paragraph of the card's Objetivo; the slice's `--simples`; the "Em palavras simples" sentence at the top of the
  DEFINE, which wins over the slice's; and the "Tarefas em palavras simples" section of the DESIGN. In new documents the checks
  (`simples.py define`, `design-lint.py` and the writer) refuse an empty or long text; an old document stays valid, and the card
  shows the technical text.
- **Closed front and unreadable file.** With `decisao:` in the queue, the card says "frente encerrada" (or "descartada") and
  nothing to do. With the queue, the front's card or the slices out of format, one Aviso line says which.
- **What is not recorded is said so**, never guessed: "tarefa não registrada", "sem descrição registrada". What waits
  for you exists only in the conversation.
- **Without the queue**, or on a branch with no front, the smaller card comes out: feature, what for, phase and task.
- Read-only and offline. The card goes to stdout; `RESULTADO:` goes to stderr. Each project text becomes one line, up
  to 160 characters, with no control characters.

**A front is closed** when it has `decisao:`, or the last ledger of each of its features is `shipado`, and no worktree
or branch of it is still open. When in doubt, the lower state wins: a `pausa` ledger or an open worktree keeps it open.

**`lint` fails** on an unknown key or format, a malformed `decisao`, a feature in two fronts, a front without
`features`, a name out of the pattern, a `depois de` to a front not in the queue, a `corte` that does not resolve,
and a queue changed on a branch other than the default one. **It warns** on a worktree or branch with no line (a small
fix on the short track, with no phase document, is skipped), a feature after the cut with no front, work started
before its dependency is closed, and a `decisao` with the worktree still open.

`--fila <file>` reads the queue from a draft file instead of the default branch, to try a queue before committing it.

**Next front rules.** A dropped front (`decisao: descartada`) does not release the fronts that depend on it: they are
never the next one, `estado` shows `espera <ID> (descartada)`, `lint` warns, and when nothing else is left `proximo`
exits `20` naming the `depois de` line. When the first candidate has not started and an open candidate sits below it,
`proximo` returns the open one with the line "há frente aberta abaixo de <ID>: retome-a, ou desça <ID> na fila."

`lint --so-fila` checks only the queue text and the cut, without reading the disk (the writer validates this way).

**An open slice.** When a front is open on a branch that has commits outside the default branch and was born after the
front's last ledger (still `parcial` or `pausa`), the phase comes from the phase documents that branch added or changed;
with none, the next action is the Brainstorm. Until the new worktree has its first commit, the old next action shows.

**`--json`** (with `estado` and `quadro`): stdout is only one JSON document, the same for both commands (`"comando"`
tells which), with `"formato": 1`; messages and the `RESULTADO:` line go to stderr, and outside exit `0` stdout stays
empty. Top level: `formato`, `comando`, `fila` (`ref`, `commit`, `data`, `ensaio`), `corte`, `proximo` (`id`, `acao`,
`nota`), `referencias_quebradas`, `resumo` (`abertas`, `sem_comecar`, `encerradas`), `frentes`. Each front: `id`,
`nome`, `posicao`, `estado`, `coluna` (`depois`, `proximo`, `em_andamento`, `publicado`, `descartada`), `fase`,
`features`, `depois_de`, `espera`, `branch`, `onde` (`tipo`, `remota`), `ultimo_movimento`, `fatias`, `proxima`,
`por_que`, `decisao`, `apetite` (`horas`, `ate`), `prioridade` (`alta`, `media`, `baixa` or `null`), `esforco`
(`formiga`, `girafa`, `elefante` or `null`) and `ficha` (`null`, or `objetivo`, `beneficios` and `funcoes`, up to 600
characters each; the rest of the card never goes in), `cadastro` (`AAAA-MM-DD` of the commit that put the front in
the queue; renaming does not change it), `conclusao` (only for a closed front: the `decisao` date, or the date of the
most recent `shipado` ledger; otherwise `null`) and `investigacao` (`{"data": "AAAA-MM-DD"}` of the commit that created
`sdd/investigacoes/<ID>.md`, or `null`; never the path nor the content). Since `v2.50.0`, each front also carries
`codigos` (`{"<feature>": "F<n>.<k>", …}` in the `features` order, or `null` for a text-ID front) and each `fatias`
item carries `codigo` (`F<n>.<k>/s<m>`, or `null` without a code or with a `slice_id` other than `s<m>`). Keys only get added, never renamed or removed. No path, command,
machine name or person name goes in it; the queue texts do (front names, `por que`, `proxima`, the decision reason),
so mind what you write there if the board leaves your computer.

## Writing the queue: `roadmap-gravar.sh`

The queue changes only through `bash sdd/bin/roadmap-gravar.sh <verb> … [--push]`: it fetches `origin/<default
branch>`, applies the change in memory, validates it with `roadmap.sh lint --so-fila`, and builds a one-line commit on
top of the fetched branch without touching any working folder, index or local branch. Without `--push` it shows the
change and sends nothing; with `--push` it pushes, and if the push is rejected it fetches again, re-applies the verb on
the new queue and tries once more (if another session changed the same front meanwhile, it stops instead). It never
forces.

| Verb | Does |
|---|---|
| `criar --de <file>` | creates the queue (only when it does not exist) |
| `incluir --nome … --features A,B [--depois-de …] [--branch …] [--proxima …] [--por-que …] [--apetite …] [--antes-de <ID>] [--prioridade …] [--esforco …] [--ficha <file>] [--investigacao <file>]` | adds a front (no position: at the end), with the code the writer gives (see below); with `--ficha`, the queue and `sdd/frentes/F<n>.md` in the same commit; with `--investigacao`, also `sdd/investigacoes/F<n>.md` |
| `ficha <ID> --de <file>` | writes or replaces the front's card (one commit with only it) |
| `investigacao <ID> --de <file> [--nome <name>]` | writes or replaces the front's initial investigation (one commit with only it; UTF-8 text, not empty, up to 100 KB); with `--nome`, an extra investigation at `sdd/investigacoes/<ID>/<nome>.md` (name reduced to `[a-z0-9-]`, up to 60) |
| `apontamento <ID> --para <path> --texto <sentence>` · `apontamento <ID> --para <path> --retirar` | points, from front `<ID>`, to another front's investigation or attachment in `sdd/apontamentos/<ID>.md` (one commit with only it; see below) |
| `decisao <ID> --texto <text> [--decidida] [--por <who>] [--substitui DEC-<n>]` · `decisao <ID> --confirma DEC-<n> --por <who>` | appends a dated decision to `sdd/decisoes/<ID>.md` (one commit with only it; see below) |
| `fatia <ID> --nome <name> --entrega <text> --simples <text> [--depois-de s<j>] [--antes-de s<j>]` · `fatia <ID> s<m> [--nome …] [--entrega …] [--simples …] [--depois-de s<j>\|""] [--antes-de s<j> \| --fim]` · `fatia <ID> s<m> --descartar --motivo <text>` | adds, edits or drops a planned slice in `sdd/fatias/<ID>.md` (one commit with only it; see below) |
| `anexo <ID> --de <file> [--nome <name>] [--aceito-nao-conferido]` | writes or replaces a supporting document of the front at `sdd/anexos/<ID>/<name>.<ext>` (one commit with only it; name reduced to `[a-z0-9-]`, up to 60; `md`, `txt`, `csv`, `json`, `yaml` or `yml`; up to 100 KB) |
| `feature <ID> <FEATURE>` | adds a feature to a front |
| `mover <ID> (--antes-de <ID> \| --topo \| --fim)` | moves a front |
| `editar <ID> [--nome\|--branch\|--depois-de\|--proxima\|--por-que\|--apetite\|--prioridade\|--esforco <value>]` | changes a key (`""` removes it) |
| `encerrar\|descartar <ID> --motivo … [--data AAAA-MM-DD]` | records the decision (date: today, unless given) |
| `conta <ID> --de <file>` | records or replaces the front's account (`incluir … --conta <file>` for a new front) |

**The front's code.** `incluir` takes no ID: the writer gives the code `F<n>`, with n = 1 + the highest number among
the queue's `F<n>` IDs and the `F<n>.md` cards and investigations on the fetched default branch (`F1` in a queue with
none; no leading zeros). If the push is rejected because another session added a front, the number is recomputed on the
2nd try ("o código mudou: F60 → F61"). The output gives the code on the line `CODIGO: F<n>`; without `--push`,
`CODIGO PROVISÓRIO: F<n>`, which may change on push. In the card and the investigation, write `{{CODIGO}}` in the title
and wherever you would cite the number: the writer replaces it with the code (in the `ficha <ID>` and
`investigacao <ID>` verbs, with the given `<ID>`). A card title with a hand-written code is refused (`2`); `incluir`
with an ID is a usage error (`64`). Older fronts with text IDs stay valid; `lint` warns about a text-ID front added
after the first `F<n>` (it came from a folder with a package older than `v2.48.0`) and about an ID with a leading zero
(`F059`).

**The feature and slice code** (`v2.50.0`). A feature's code is `F<n>.<k>`: `k` is its position, counted from 1, in the
`features` line of front `F<n>` (the writer only appends, so the code does not move); a slice's code is
`F<n>.<k>/s<m>`. `bash sdd/bin/roadmap.sh codigo <FEATURE>` prints `CODIGO: F59.1`, and `codigo CODIGO_DE_CATALOGO_s2`
(the name of a slice's own DEFINE) prints `CODIGO: F59.1/s2` (a feature whose whole name ends in `_s<m>` wins). Outside
the queue, or in a text-ID front, it exits `10` with no `CODIGO:` line. The phase skills end the Status line with the
code, the DEFINE gets the `Código` row and the release ledger the `feature_codigo` field; without a code they are left
out, and old DEFINEs and ledgers stay valid. When a recorded code differs from the position (someone reordered the
`features` line by hand), `lint` warns, citing the file, the recorded code and the position's code (`código gravado
diferente da posição`); the ledger is never edited.

Exit codes: `0` OK · `2` the queue would be invalid (also unknown front, repeated id, second decision) · `10` nothing
changes · `11` no queue (use `criar`) · `20` fetch failed or push rejected twice · `64` usage (no `origin`, no git
identity). The `sdd-roadmap` skill drives the conversation and asks for one OK before `--push`; `sdd-new-session`
records `branch:` when it opens a front, `sdd-release` and `sdd-handoff` end with the `proximo` line, and
`sdd-checar-ambiente` flags open worktrees with no line. Without the queue, none of them changes.

## Using the queue

- **Pull the next one.** Start the front `proximo` names; keep the open fronts at the top, so finishing comes before
  starting.
- **Few open fronts.** `estado` ends with the open count. There is no hard limit; two or three is a good reference for
  one person.
- **Appetite.** Decide beforehand how many hours and until which date a front is worth it: `- apetite: 20 h`,
  `- apetite: até 2026-12-15` or both (`20 h até 2026-12-15`). `estado`, `quadro` and the JSON show it; nothing is
  computed from it. When it runs out, stop and decide: cut scope, move it down, or drop it (the circuit breaker). A
  queue that uses `apetite` needs the package `v2.33.0` or newer in every worktree: an older `roadmap.sh` rejects the
  key until that worktree is updated.
- **Weekly review.** `lint` → `estado` → `carteira.sh lista` (did a "sem conta" front get its numbers?) → reorder
  → `proximo`, one decision at a time.
- **Dropping a front** means reviewing who depends on it: they stay blocked until someone removes the `depois de`.
- **A worktree isolates files, not the database or external services:** two open fronts touching the same database
  can still collide.

- **Priority and effort.** `- prioridade: alta` (or `média`, `baixa`) is a label: it does not change the order, and
  `lint` warns when an "alta" sits below a "baixa". `- esforco: girafa` is the size: `formiga` up to 1 day, `girafa` 2
  to 5 days, `elefante` more than 1 week. It lives alongside `apetite` (the ceiling you accept to spend). Needs package
  `v2.38.0` or newer in every worktree.
- **The front's card.** `sdd/frentes/<ID>.md` (template `sdd/templates/FICHA_FRENTE_TEMPLATE.md`), with 7 fixed
  sections: Objetivo, Benefícios, Principais funções, Diagnóstico, Decisões, Perguntas abertas and Prompt de início. It
  only changes through the writer and does not count as a phase document (a front with only a card is still not
  started). `roadmap.sh ficha <ID>` shows it, `--prompt` only the Prompt de início (`sdd-new-session` hands it over
  when opening the front), and `roadmap.sh ficha --checar <file>` checks a draft. Only Objetivo, Benefícios and
  Principais funções go into the JSON; do not write third parties' personal data in the card: it stays in git history.
- **Initial investigation.** `sdd/investigacoes/<ID>.md`: what was researched **before** starting the front (how the
  system works today, how many cases, what already exists). It is permanent: unlike the `sdd-investigar`
  `INVESTIGACAO_<F>.md`, it is not retired at release. It only changes through the writer (`incluir … --investigacao`
  or `investigacao <ID> --de`), does not count as a phase document, and the JSON carries only the date it came in;
  `lint` warns about an investigation with no front in the queue. No third-party personal data: it stays in git
  history. Needs package `v2.39.0` or newer.
- **Attachments.** `sdd/anexos/<ID>/`: the front's supporting documents (input, research with its sources, feasibility
  assessment, design of a slice), several per front, written from any folder by the `anexo` verb. `ficha <ID> --prompt`
  ends with the line `Anexos da frente (sdd/anexos/<ID>/): …`; the board and the JSON do not show them. Before sending,
  the attachment and the investigation go through `docs-varredura.sh`: a secret, a person's e-mail, a valid CPF/CNPJ, a
  certificate, a private key or an archive is refused, without printing the excerpt. Without gitleaks the scan comes
  out not checked and the writer refuses; `--aceito-nao-conferido`, with the person's OK, writes with the other rules
  still applied. Needs package `v2.53.0` or newer.
- **Dated decisions.** `sdd/decisoes/<ID>.md`: one line per decision, append-only, written by the `decisao` verb —
  `- DEC-<n> · YYYY-MM-DD · <state> · <text>[ · substitui DEC-<m>]`, state `decidida por <who>`, `proposta por <who>`
  or `proposta`. The writer gives the code; without `--decidida` the line is a proposal; `--decidida` requires `--por`.
  `--substitui DEC-<m>` makes the new line replace one that is still valid; `--confirma DEC-<m> --por <who>` turns a
  proposal into a decision, copying its text. Text on one line, up to 500 characters; `--por` up to 60, without `·`;
  `--data` defaults to today and is never in the future. Text and `--por` go through `docs-varredura`, and the
  `docs-varredura: aceito` waiver is refused here. `ficha <ID> --prompt` ends with the decided lines and then the
  proposals still valid; `roadmap.sh decisoes <ID>` lists every line with `vale` or `substituída por DEC-<m>`, and
  `roadmap.sh decisoes --checar <file>` checks the format. `roadmap.sh decisoes --na-ficha [<ID>]` lists, read-only,
  the text under `## Decisões` in the cards on the default branch (`<ID> · <k> · <text>`, with the count in that
  front's log), so `sdd-roadmap` can propose writing each one with `decisao`, one at a time and with an OK. Not the
  same as the queue key `decisao:` (closed or dropped). Two limits: the writer cannot know who really decided (`--por` is what the agent types; the barrier is the
  person's OK on the full line); and an outdated clone, with an old `roadmap.sh`, shows the start prompt without the
  decisions. Needs package `v2.56.0` or newer.
- **Planned slices.** `sdd/fatias/<ID>.md`: one line per slice, in the planned order, written only by the `fatia` verb —
  `- s<m> · <name> · <what it delivers>[ · em palavras simples: <text>][ · depois de s<j>][ · descartada YYYY-MM-DD: <reason>]`. The writer gives the
  code (1 + the highest in the file, in the ledgers and in the phase documents of every feature of the front). Editing
  changes only line `s<m>` (and its position, with `--antes-de` or `--fim`); dropping keeps the line, with the date and
  the reason, and a published slice is never dropped. Name up to 80 characters, without `·`; what it delivers up to
  300; the plain-words text up to 160, without `·`; reason up to 200; the four go through `docs-varredura`, without the `docs-varredura: aceito` waiver. The state
  is not written: `roadmap.sh fatias <ID>` derives it (`publicada <label>` from the ledger, `em construção` when a
  phase document of the slice exists in the default branch or in the front's open branch, `planejada`, or the written
  `descartada`) and marks with ⚠️ a dependency that does not exist; `estado` adds the unpublished ones to the
  `fatias:` line, `proximo` says `s<m> <name>` of the first planned one instead of "decidir a próxima fatia" (only
  without `proxima:`), and `ficha <ID> --prompt` ends with the list. `roadmap.sh fatias --checar <file>` checks the
  format. `quadro` and `--json` never read `sdd/fatias/`. A front with its slices written as text in the card is
  moved by hand, one call per slice. Needs package `v2.57.0` or newer.
- **Investigations and pointers.** A front may have extra investigations, `sdd/investigacoes/<ID>/<nome>.md`, written
  by `investigacao <ID> --de <file> --nome <name>` (the main one does not change). When a front needs another front's
  investigation or attachment, it keeps a pointer instead of a copy: `sdd/apontamentos/<ID>.md`, one line per target,
  `- <target path> · <sentence>`, written only by `apontamento <ID> --para <path> --texto <sentence>`. The target is
  `sdd/investigacoes/<ID2>.md`, `sdd/investigacoes/<ID2>/<nome>.md` or `sdd/anexos/<ID2>/<file>`, of another front,
  existing in the default branch; the same target again replaces the sentence in place, and `--retirar` removes the
  line. Sentence on one line, up to 300 characters, through `docs-varredura`, without the waiver. Without `--push`, the
  writer shows the diff and a warning: the scan does not recognise a client's name or other personal data in free
  text, so read it before sending. `roadmap.sh investigacoes <ID>` (and `ficha <ID> --prompt`, after the prompt and
  before the attachments) shows the investigations, each with `conferida em YYYY-MM-DD` (from its `Conferido em:`
  header) or `gravada em YYYY-MM-DD` (its last commit), and the pointers, with ⚠️ when the target no longer exists;
  `0` OK, `11` nothing, `2` pointer file out of format. To take a finding to **another repository**,
  `bash sdd/bin/investigacao-resumo.sh <file> --listar`, then `--itens I-01,I-03` and/or `--secoes 2,5`
  `--para <new file outside any git repository>`: only the chosen items (with the table header) or sections, a header
  with the front, the date and the code version (never the repository or file name), through `docs-varredura`; the
  person reads it whole before attaching it at the destination. `quadro` and `--json` never read these files; an old
  `roadmap.sh` lint warns about the extra investigations without failing. Needs package `v2.67.0` or newer.
- **Writer version.** In every verb, with or without `--push`, the writer and the neighbours it runs (`roadmap.sh`,
  `decisoes.py`, `fatias.py`, `simples.py`, `apontamentos.py`, `carteira.sh`, `docs-varredura.sh` and `.py`) are compared with `sdd/bin/<name>` of `origin/<default>`: equal to
  an old version in its history ⇒ 2, nothing sent (update the folder: `git pull`, or `git merge origin/<default>` in a
  front); different and outside the history ⇒ one warning line, and it writes; missing in the default branch ⇒ nothing.
- **Removing personal data that got in.** Attachments, investigations (also the extra ones), decisions, planned slices
  (`sdd/fatias/`) and pointers (`sdd/apontamentos/`) live in git history: rewriting
  the queue file, or `apontamento … --retirar`, does not erase the old version. If personal data got in, removing it is the repository owner's
  decision: rewrite history with `git filter-repo` (for example `git filter-repo --replace-text <file>`), force-push
  the default branch, and ask whoever has a clone or a fork to clone again; until then, they keep a copy. The scan
  before sending stays the barrier.

## The front's account: `carteira.sh`

Before a front goes into the queue, `sdd-roadmap` (1.5.0) asks the effort and **4 questions, one at a time**: who
does it today and how (the role, never the person's name); how many times a month and how long each time (or how
much money comes in or stops going out); what one hour of that person is worth (`nao sei` is fine when everything is
in hours); and how much the front costs per month to keep (tool or AI, people reviewing, exceptions). The numbers
come from the script, never from mental math:

| Command | Does | Exit codes |
|---|---|---|
| `carteira.sh conta --de <file> [--json]` | the result: payback (already net of the monthly cost), break-even in times per month to pay back in 12 months, cost per unit today and with the solution, and one verdict | `0` · `2` invalid account · `64` usage |
| `carteira.sh conferir <file>` | checks the account file: keys, numbers, the recorded verdict equal to the computed one, the reason when the choice differs | `0` · `2` · `64` |
| `carteira.sh lista [--raiz <dir>]` | the "não fazer" fronts with the hours saved and the total, and the "sem conta" ones with what is missing | `0` · `11` no queue · `64` |

- **Formula.** Gain = times × minutes ÷ 60 (or times × money ÷ hourly value); keep = money to keep ÷ hourly value +
  hours to keep; payback = implementation hours ÷ (gain − keep). Implementation hours: the number the student gives,
  or formiga 8, girafa 24, elefante 60. Exact fractions; verdicts compare the exact value before rounding.
- **Verdicts.** Net gain ≤ 0 or payback over 36 months ⇒ **não fazer** ("never pays back" when net ≤ 0); elefante (or
  more than 40 h) ⇒ **fatiar**; payback up to 12 months ⇒ **fazer agora**; otherwise **estacionar**. A mandatory front
  (law, security or a defect in something already published) goes in without the account, with an hour ceiling. A
  missing number ⇒ **sem conta**; a missing monthly cost ⇒ the best case, where only the bad verdicts count. The
  account is an order of magnitude: it separates 5 weeks from 30 years, not 5 from 6 months.
- **The account file.** `sdd/contas/<ID>.md` (template `sdd/templates/CONTA_FRENTE_TEMPLATE.md`), one `- key: value`
  line per answer plus `veredito`, `escolha` and `motivo`. It only changes through the writer (`incluir … --conta` or
  `conta <ID> --de`), in the same commit as the queue line, after `carteira.sh conferir`; a line with a line break or a
  control character is refused. The board never reads it, but it is in git: in a public repository anyone sees the
  hourly value, so the skill offers to answer in hours.
- **"Não fazer".** Accepting it records the front already dropped: `decisao: descartada <date>, não fazer: <reason>;
  poupa <N> h`. `carteira.sh lista` sums the hours saved. Going against a verdict records the reason in the account.
- **No money on the board.** The writer refuses `R$` followed by a number in `--nome`, `--por-que`, `--proxima`,
  `--motivo` and the "não fazer" reason, and `roadmap.sh ficha --checar` refuses it in the 3 public sections of the
  card. `quadro --json` masks any `R$ <number>` already recorded as `R$ …`, with the same keys. Needs package
  `v2.49.0` or newer.

### The project thesis: `sdd/TESE.md`

Once per app, before the first account, `sdd-roadmap` (1.6.0) asks **3 questions, one at a time**: what problem the
app solves and for whom (the kind of client, never names); what changes for the team or the client; how the firm
wants to be known. The script decides whether to ask, not the agent's memory:

| Command | Does | Exit codes |
|---|---|---|
| `carteira.sh tese [--raiz <dir>]` | the thesis read from the queue's ref (`roadmap.sh ref`): the apps and the `nao sei` answers | `0` recorded · `2` off the template · `10` no thesis · `11` no queue · `64` |
| `carteira.sh conferir-tese <file>` | checks the thesis: one `## <app>` section with `problema`, `muda`, `marca` and `data`, one line per answer, up to 300 characters, no control characters | `0` · `2` · `64` |
| `carteira.sh conferir <account> --tese <file>` | an account that quotes the thesis: the quote must be in it | `0` · `2` · `64` |
| `roadmap.sh ref [--raiz <dir>]` | `REF: <name>`, the ref the queue (and the thesis) are read from, also with an empty queue | `0` · `11` no queue · `64` |

- **Once.** Without `sdd/TESE.md` on the default branch, adding a front asks the 3 questions before the account; with
  it, none. "Later" never blocks: the front goes in with the account only, and the first line of `carteira.sh lista`
  reminds ("📝 Falta a tese do projeto"). The thesis is born in the same commit as the front (`incluir … --tese
  <file>`; refused when it already exists) and only changes through `roadmap-gravar.sh tese --de <file>`, when the
  student asks. The agent never rewrites it on its own.
- **No extra question per front.** The agent checks the front against the thesis and only warns when it copies, word
  for word, a passage of an answer (3 words or more, never `nao sei`) that the front contradicts. The account records
  `tese_trecho` and `tese_porque`, and the verdict gets a ceiling: **fazer agora** and **fatiar** become
  **estacionar**; the rest stays. Taking another path asks for the reason, like any verdict. The writer checks the
  quote against the thesis that will be on the default branch after the push and refuses one that is not in it.
- **Nothing on the board.** The board and `quadro --json` never read `sdd/TESE.md`: each front's keys do not change.
  The thesis lives in git; in a public repository, anyone can see it. Needs package `v2.51.0` or newer.

## Publishing the board: `roadmap-publicar.sh`

To show the board somewhere else (a learning platform, a team page), put a command of yours in the
`roadmap.publicar_cmd` slot of `sdd/config.yaml`. `bash sdd/bin/roadmap-publicar.sh` runs it at the end of
`sdd-new-session`, `sdd-release` and `sdd-handoff`, with `bash -c` at the repository root, the `quadro --json`
document on stdin and a 60 s limit. The SDD Open knows no platform: the command decides what to send and where.

| Exit | Meaning |
|---|---|
| `0` | the command exited `0` (one line: "publicado") |
| `11` | nothing to do: empty slot, no `sdd/config.yaml`, no queue, or a queue with no fronts; nothing runs |
| `20` | not published: the command failed, was not found, passed the limit (it is killed), the slot has an unclosed quote, or the queue could not be read; one warning line |
| `64` | usage |

It never stops the skill that calls it, and it never shows the command or its output, so a token cannot leak to the
terminal or a report. The calling skill repeats the warning line in its final summary: an unpublished board goes stale
until someone applies the fix the line names. To see what the command receives: `bash sdd/bin/roadmap.sh quadro --json`.

**Fronts' cost (F41 s3).** Off by default: whoever sees the board would see how much the project spent, and the choice
is yours. `roadmap.publicar_custo: sim` (or `git config sdd.quadro-publicar-custo sim`) adds the `custo` key to each
front: `null` without `sdd/reports/CUSTO_FRENTE_<ID>.md` in the commit the queue came from (or with a row out of the
mold); otherwise `gerado`, `features` (`com_relatorio`, `total`), `parcial` (feature without a report,
`sem divisão por fase`, `sem modelo` or `n/d` in the total), `total`, `fases` (each with `modelos`) and `modelos`, with
tokens (`entrada`, `saida`, `cache_lido`, `cache_criado`) and `pago` and `nominal` as `{"texto", "valor", "nd"}`
(`valor` is `null` when the cell is just `n/d`: never zero). Empty or missing: what is sent is the `quadro --json`
output, byte for byte, plus the `ℹ️  custo:` line, which the skills repeat so you can decide; `nao`: the same, without
the line. Any other value: no cost and a warning line. `roadmap.sh quadro --json` does not change: the cost is added only
when sending.

### Keeping the token: `quadro-token.sh`

The token never goes in `sdd/config.yaml` (it goes to git), and an `export` in the shell profile does not reach every
agent session (a session opened before, a desktop app, Windows) and makes the AI handle the value. Keep it in a file of
yours instead, written by you:

1. In **your own** terminal window (never through the agent): `bash sdd/bin/quadro-token.sh guardar <name>`, where
   `<name>` is the project's nickname on the platform (`a-z`, `0-9`, `-`). Paste the token: it does not show. It is saved
   to `${XDG_CONFIG_HOME:-~/.config}/sdd/quadro/<name>`, folder `700`, file `600`. Without a terminal it exits `64`.
2. In `sdd/config.yaml`, under `roadmap:`, add `publicar_token: "<name>"`.
3. In the command, use `$SDD_QUADRO_TOKEN`: the publisher reads the file and hands the value to the command only, in
   that variable. Example: `publicar_cmd: 'curl -sf --max-time 20 -X POST -H "Authorization: Bearer $SDD_QUADRO_TOKEN"
   -H "Content-Type: application/json" --data-binary @- https://<platform>/publish'`.

`bash sdd/bin/quadro-token.sh conferir <name>` says whether the token is saved (`0`), missing (`1`) or readable by other
users (`2`: `chmod 600 <file>`, or `chmod 700` on the `sdd` or `quadro` folder), never showing it. On Windows (Git Bash) the permission is not checked.

**Without `sdd/config.yaml` in git** (each front folder would be born without the slot), use the repository's local git
config, which every worktree sees and nothing commits: `git config sdd.quadro-publicar-cmd '<command>'` and
`git config sdd.quadro-token <name>`. The value in `sdd/config.yaml` wins when both exist.

The old way, a command that reads an environment variable of yours, keeps working as before.

| Warning (exit `20`) | Fix |
|---|---|
| the board token is not saved on this computer (the warning never shows the nickname: it may be the token itself, put there by mistake) | `bash sdd/bin/quadro-token.sh guardar <nickname>`, in your own terminal |
| the token file can be read by other users | `chmod 600 <file>` |
| the token folder (`sdd` or `quadro`) can be read or changed by other users | `chmod 700 <folder>` |
| the token file is a shortcut to another file, or the folder is a shortcut to another folder | delete the shortcut and save again |
| the token path is not a regular file, the file is over 4096 bytes, or the token has a space, line break or another character a token does not have | save it again |
| the token name in `publicar_token` is not valid (the value is not shown: it may be the token itself) | put the nickname there, not the token |
| the queue could not be read (`roadmap.sh` exited 2): it has an error, or this folder's SDD Open is older than it | `bash sdd/bin/roadmap.sh lint`; on "unknown key", update the SDD Open in this folder (`bin/sdd-open.sh upgrade`) |
| the command exited 22 (with `curl -f`, the platform refused: wrong, expired or other project's token) | save the token again, or check the command |
