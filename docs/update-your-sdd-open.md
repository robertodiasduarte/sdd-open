# Update your SDD Open

[Português](pt-BR/atualize-seu-sdd-open.md)

Your project does not change by itself when a new SDD Open version ships. If you installed it a few weeks ago and do
not run `doctor`, your project is probably behind: the new skills mention commands its scripts do not have yet (for
example, `roadmap-gravar.sh decisao` answers `verbo desconhecido: decisao`, unknown verb, in a v2.47 project). This
page says how to check and how to update without losing what you edited. The full reference is [Upgrading SDD Open in
a project](upgrade.md).

## 1. How to find your version

- Open the project's `sdd/open-instalado.txt`: the `versao:` line is the installed version.
- Or run `doctor` from inside the project folder: `bash ~/sdd-open/bin/sdd-open.sh doctor`. It shows the project
  version, the package version and the latest published one, and says `⚠️ saiu a vX.Y.Z` (vX.Y.Z is out) when there
  is a newer one.

## 2. The commands

First bring the package to the latest published version, with the 3 `git -C ~/sdd-open …` commands from
[The commands](upgrade.md#the-commands). Then, from inside the project folder:

```bash
bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run       # show the plan, write nothing
bash ~/sdd-open/bin/sdd-open.sh upgrade                 # show the plan again and ask [y/N]
```

The jump happens in one go, from any version that has `sdd/open-instalado.txt` (v2.17.0 onwards) to the current one:
there is no need to go through the versions in between.

## 3. What happens to what you edited

| The file | What `upgrade` does |
|---|---|
| belongs to the package and you did not edit it | replaces it with the new version |
| you edited it | **does not touch it**; puts the new version next to it, in `sdd/upgrade/<version>/<file>.novo` and `.diff` |
| was dropped from the package | **does not delete it**; only warns |

Nothing is committed: check with `git status` and commit in a work front, together with `sdd/open-instalado.txt`.

## 4. Installed before v2.55.0

Since v2.55.0 every skill starts with a line that warns when the project is out of date. A project installed before
that version does not have this line: its skills are the old version's, so it warns about nothing until the first
`upgrade`. Until then, the notice only comes from `doctor`, `sdd-new-session` and `sdd-release`. That is why it is
worth running the commands above once, even without any notice.

## 5. Package behind

If the package folder (`~/sdd-open`) is behind the latest published version, `upgrade` and `init` stop before writing
anything, also with `--dry-run`: they say `🛑 este pacote (…) está atrás da última versão publicada (…)` (this package
is behind the latest published version) and exit with code `64`. Without this stop, they would install the old
version. The fix comes on the next line: with the package in a clone, the 3 `git -C ~/sdd-open …` commands from
[The commands](upgrade.md#the-commands) and the same command again; with the folder downloaded from the Release,
download the Release of the published version and run from the new folder.

Offline, the check does not happen: the command says `ℹ️  versão do pacote: não conferida` (package version: not
checked) and carries on. To carry on with a package behind on purpose, run with `SDD_OPEN_CHECK_UPDATES=0`.

## 6. Ready-made text to tell your students

Copy it and send it to the class channel:

```text
A new SDD Open version is out. A project installed a few weeks ago is probably behind, and the new skills use
commands the old project does not have. Update: bring the package to the latest version (git -C ~/sdd-open fetch,
checkout publicada, pull) and, in the project folder, run bash ~/sdd-open/bin/sdd-open.sh upgrade --dry-run, then
without --dry-run. What you edited is not touched and nothing is committed. Step by step:
https://github.com/robertodiasduarte/sdd-open/blob/main/docs/update-your-sdd-open.md
```
