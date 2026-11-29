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

## The three commands

All three read the queue from `origin/<default branch>` (or the local branch without the remote), never write, never
use the network, and exit `11` with no warning when the queue does not exist.

| Command | Answers | Exit codes |
|---|---|---|
| `bash sdd/bin/roadmap.sh estado` | the queue in order: state, phase, slices, where it is, last movement, open count | `0` · `2` malformed queue · `10` empty |
| `bash sdd/bin/roadmap.sh proximo` | one front: the first not closed whose dependencies are closed, with the next action and the command that starts it | `0` · `10` nothing to do · `20` blocked (unknown `depois de`, unresolved `corte`) · `2` |
| `bash sdd/bin/roadmap.sh lint` | writing errors in the queue (fail) and drift from the disk (warn) | `0` · `2` |

**A front is closed** when it has `decisao:`, or the last ledger of each of its features is `shipado`, and no worktree
or branch of it is still open. When in doubt, the lower state wins: a `pausa` ledger or an open worktree keeps it open.

**`lint` fails** on an unknown key or format, a malformed `decisao`, a feature in two fronts, a front without
`features`, a name out of the pattern, a `depois de` to a front not in the queue, a `corte` that does not resolve,
and a queue changed on a branch other than the default one. **It warns** on a worktree or branch with no line (a small
fix on the short track, with no phase document, is skipped), a feature after the cut with no front, work started
before its dependency is closed, and a `decisao` with the worktree still open.

`--fila <file>` reads the queue from a draft file instead of the default branch, to try a queue before committing it.
