# Upgrading SDD Open in a project

[Português](pt-BR/upgrade.md)

When a new SDD Open version ships, your project does not change by itself: `init` never overwrites what already
exists, and `sync` only regenerates the adapters. `upgrade` is what brings the new version into the project. It copies
what belongs to the package and you did not edit, puts the new version **next to** each file you edited, and commits
nothing.

Just want the short step-by-step and a ready-made text to tell your students? See
[Update your SDD Open](update-your-sdd-open.md).

## How you find out

- `doctor` shows the project version, the package version and the latest published one:
  `✅ versão: projeto v2.17.0 · pacote v2.17.0 · última publicada v2.17.0`. When a newer one exists it adds
  `⚠️ saiu a v2.18.0 (seu projeto está na v2.17.0)` and the command to upgrade.
- `sdd-new-session` (when opening a work front) and `sdd-release` (at the start of a release) pass the same notice on in
  one sentence. They never stop or ask: you upgrade when you want to.
- Every skill starts with the opening line (`sdd/bin/abertura.sh`, since v2.55.0): when the project is out of date, it
  adds the line `⚠️ SDD Open desatualizado`, with the project version, the latest published one and the commands below
  on a single line. It checks at most once a day and keeps the answer outside the project, in your user's cache folder.
  The same opening warns when the skill the agent loaded is a different version from the project's, and says the fix.
- A project installed before v2.55.0 only shows the opening line after its first `upgrade`: its skills are the old
  version's. Until then, the notice comes from `doctor`, `sdd-new-session` and `sdd-release`.
- The check is an anonymous `git ls-remote` of the public repository, with a 5-second ceiling. Nothing from your
  project is sent. Offline, `doctor` says `ℹ️ versão nova: não conferida` and carries on.
- To turn it off: `open:` → `check_updates: false` in `sdd/config.yaml` (whole project), or `SDD_OPEN_CHECK_UPDATES=0`
  in the environment (that terminal only).

## The commands

With the package in a clone (`~/sdd-open`), from inside the project folder:

```bash
git -C ~/sdd-open fetch                                 # look for new package versions
git -C ~/sdd-open checkout publicada                    # the branch that only has published versions
git -C ~/sdd-open pull                                  # move to the latest
bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run       # show the plan, write nothing
bash ~/sdd-open/bin/sdd-open.sh upgrade                 # show the plan again and ask [y/N]
```

No `~/sdd-open` folder? First run the `git clone` from [Install](quickstart.md#1-install).
With the package downloaded from the Releases page, replace `~/sdd-open` with the extracted folder
(`sdd-open-v2.18.0`).

## Package behind

Before writing anything, `upgrade` and `init` (also with `--dry-run`) check whether the package folder is the latest
published version, with the same query `doctor` uses. If a version newer than the package's has shipped, they stop with
`🛑 este pacote (<versão>) está atrás da última versão publicada (<versão>)` (this package is behind the latest
published version), exit with code `64` and do not change a single byte of the project: without this stop, they would
install the old version. The fix comes on the next line. With the package in a clone, run the 3 `git -C ~/sdd-open …`
commands from [The commands](#the-commands) (`fetch`, `checkout publicada` and `pull`) and the same command again. With
the folder downloaded from the Release, download the Release of the published version and run the same command from the
new folder.

Offline (or with the query refused), the check does not happen: a line
`ℹ️  versão do pacote: não conferida — <motivo>` (package version: not checked) appears and the command carries on.
With the check turned off (`check_updates: false` or `SDD_OPEN_CHECK_UPDATES=0`), it carries on with no new line; that
is also how to carry on on purpose with a package that is behind.

## The signature

After showing the plan and before asking, `upgrade` checks that the package folder is the one that was published: it downloads
`sdd-open-<version>.tar.gz` and `atestado.sigstore.json` (2 MB) from the Release, checks the signature with `gh` and
compares the files of the downloaded package with the ones in your folder, every one that can reach the project. It
needs no GitHub login. `init` runs the same check before installing.

- Checked: `✅ assinatura: o pacote v2.46.0 é o publicado em github.com/robertodiasduarte/sdd-open, sem alteração`.
- Could not check (no `gh`, old `gh`, no internet, clone version without a Release): `⚠️  assinatura: não
  conferida — <reason>; o upgrade segue.`, with the fix on the next line.
- The signature does not match, or a file in the folder differs from the published one: `upgrade` stops **before
  writing anything**, says what to do and exits with code `2`.

The result goes into the record, on the line `assinatura: conferida` or `assinatura: não conferida (<reason>)`. To
check a downloaded package by hand: [Checking the signature](../README.md#-checking-the-signature).

## In the SDD Open source code

Whoever works in the SDD Open repository itself (clone, worktree or fork) has no installed package to check. There, the
opening line of the skills replaces the signature ⚠️ with:

```text
ℹ️ Código-fonte do SDD Open: a assinatura RDD não se aplica aqui, só no projeto que instala o pacote.
```

It means: "SDD Open source code: the RDD signature does not apply here, only in the project that installs the package."
`verificar` answers `RESULTADO: NÃO SE APLICA` (does not apply), with exit code `20`. Do not run `init` or `upgrade` in
that folder: they would install the package over the source code, and the ⚠️ would come back. The ⚠️ also stays in the
package downloaded from the Release, in a folder copied into another project and in a shallow clone (`--depth`), because
there is no way to prove there that it is the source code. The line does not say that the files are the published ones.

## Projects installed from `main`

The install commands used to download `main`, which is usually ahead of the latest published version. The record of
those projects has a version like `v2.46.1-5-g1a2b3c4`. The commands above work for them too:

- the project has the same files as the published version: `upgrade` accepts it, and only the record changes;
- the project has files that have not shipped in a published version yet: `upgrade` stops without writing anything
  (code `64`). There is nothing to fix now; when the next version ships, repeat the commands.

## The plan

`upgrade` compares every file the package installs (the skills in `.agents/skills/` and the `sdd/` files `init`
copies) with the new version and with the previous install, recorded in `sdd/open-instalado.txt`:

| Plan line | What it is | What `upgrade` does |
|---|---|---|
| `= N iguais ao pacote novo` | already the new version | nothing |
| `+ N novos` | the new package has it, the project does not | copies it |
| `~ N do pacote, sem edição sua` | from the package, unedited (what the previous version installed) | replaces it with the new version |
| `⚠️ N editados por você` | edited by you: differs from both the previous and the new version | **does not touch it**; puts the new version next to it |
| `⚠️ N saíram do pacote` | the previous version installed it, the new one dropped it | **does not delete it**; only lists it |

Before the `[y/N]` it says: "Nada que você editou será tocado. Nada será commitado." (nothing you edited will be
touched; nothing will be committed). Up to 10 names per line; the rest with `--verbose`.

## Afterwards

- Each edited file gets `<file>.novo` (the new version) and `<file>.diff` (from yours to the new one) under
  `sdd/upgrade/<version>/`. Merge whenever you like; the folder can be deleted afterwards and does not need to be
  committed.
- `upgrade` ends by running `sync` (adapters) and `doctor`, with `RESULTADO: ATUALIZADO` or
  `RESULTADO: ATUALIZADO, N PARA MESCLAR` (N to merge).
- Check with `git status` and commit in a work front, like any change. `sdd/open-instalado.txt` goes along: it is what
  lets the next `upgrade` tell the package's files from yours.
- If something fails midway, the record does not change: run `upgrade` again and it resumes (what was already copied
  becomes "equal").

## Projects installed before v2.17.0

Those projects have no `sdd/open-instalado.txt`. Without it, `upgrade` stops before writing and asks for the package
of the version the project has, with `--de`:

```bash
bash ~/sdd-open/bin/sdd-open.sh upgrade --de v2.12.1    # the tag of the version the project has (from the clone)
# or, with the old package folder (it must be named sdd-open-vX.Y.Z):
git -C ~/sdd-open archive --prefix=sdd-open-v2.12.1/ v2.12.1 | tar -x -C /tmp
bash ~/sdd-open/bin/sdd-open.sh upgrade --de /tmp/sdd-open-v2.12.1
```

Not sure of the version? Look at the commit that installed SDD Open
(`git log --reverse --oneline -- sdd/playbook.md | head -1`) or at the Release you downloaded. If the `--de` folder
does not look like the project's version (fewer than half of the files match), the plan warns before the `[y/N]`.

## Exit codes

`0` upgraded, up to date, dry run or cancelled · `1` write failure (run again, it resumes) · `2` the package does not
match the published one (nothing was written) · `64` usage or precondition: no record and no `--de`, `--de` that is
not a package, package older than the project, package behind the latest published version, project from `main` with
unpublished files, unknown package version.
