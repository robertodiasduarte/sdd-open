<!-- Language: **English** · [Português](README.pt-BR.md) -->

# SDD Open by RDD

**Executable acceptance, not prose — in the agent you already use.**

Spec-Driven Development for **Claude Code, Codex CLI, Gemini CLI, Cursor, Kimi Code, Grok Build
and GLM via Claude Code**. One source (`.agents/skills/` + `AGENTS.md`), generated per-agent
adapters, and a mechanism the other frameworks lack: every spec carries a command with an exit
code that decides whether the phase is done.

```yaml
verify_gate:
  kind: test
  cmd: "npm test -- src/checkout/pricing.test.ts"
  pass_when: "exit 0"
```

That is not documentation. `sdd/bin/verify-gate.sh` runs the command, and the Build and Release
phases treat its result as blocking. Acceptance stops being a paragraph someone skims and
becomes something a machine executes.

## Install (2 commands)

```bash
git clone -b publicada https://github.com/robertodiasduarte/sdd-open.git ~/sdd-open
cd my-project && bash ~/sdd-open/bin/sdd-open.sh init --vendors codex   # or claude, gemini, cursor, kimi
```

`init` shows the plan, asks for your confirmation, and ends with a per-agent diagnosis. Nothing
of yours is overwritten. [Full quickstart →](docs/quickstart.md)

To update, from inside the project folder:

```bash
git -C ~/sdd-open fetch
git -C ~/sdd-open checkout publicada
git -C ~/sdd-open pull
bash ~/sdd-open/bin/sdd-open.sh upgrade
```

These commands always take you to the latest published version, even if you installed from `main` before.
No `~/sdd-open` folder? First run the `git clone` from Install, above.

## What ships

| Mechanism | What it does | Where |
|---|---|---|
| **Verify Gate** | acceptance as a command, with a six-state exit contract (`0/2/3/4/5/64`) — including *inconclusive* and *needs a human signature*, because "red or green" lies when a tool is missing or the criterion is aesthetic. Output always ends in `RESULTADO:` + what to do; `--strict` for CI | `sdd/bin/verify-gate.sh` · `sdd/templates/fragments/VERIFY_GATE.md` |
| **EARS grammar** | acceptance tests in fixed patterns (When / While / If–Then / Where / shall); the *unwanted* pattern forces you to name the failure mode before building | `fragments/EARS.md` |
| **Clarify protocol** | ambiguity becomes a marker in the spec, never an assumption; an active marker returns exit `5`, a distinct state no loop can "fix" by iterating the design | `fragments/CLARIFY.md` |
| **Graded release verdict** | PASS / CONCERNS / FAIL / WAIVED; a waiver is human-only, class-restricted, with a written reason. Publishing takes a single approval, after one block that says what goes up and whether the push publishes by itself | skill `sdd-release` |
| **Evidence contract** | in the build report a criterion only becomes `true` with an openable file or a dated human receipt — "should work" is `false` | `sdd/bin/report-lint.py` · `fragments/EVIDENCIA.md` |
| **Landmine playbook (ACE-lite)** | pitfalls with stable IDs, *helped/bit* counters, greppable surfaces and delta-only updates — a session proposes, the Release phase applies with human approval | `sdd/playbook.md` · `sdd/bin/playbook-lint.sh` · skill `sdd-playbook` |
| **Fresh-context evaluation** | whoever judges did not build: an agent without the build conversation proves each criterion by executing, never by reading the diff | skill `sdd-build` › `references/contexto-fresco.md` |
| **Prompt engineering as a deliverable** | when the spec inventories a production prompt, the Build phase writes it through a skill with an explicit output contract, written-out formulas and a rule for missing context — instead of letting the model estimate. Wired as a replaceable slot (`prompts.builder_skill`), shipped with a default | skill `sdd-prompt-builder` |
| **Second-vendor adversarial review** | fixed-format answer (verdict, ≤3 risks, fixes, what to ignore); every note is applied or rebutted in writing | `fragments/ADVISOR_CONSULT.md` |
| **Read-only harness audit** | a harness accretes: commands nobody calls, agents nobody dispatches, docs that drifted from the code. One read-only pass inventories every command, agent, skill, hook and script, measures inbound references and recency, and emits a single `AUDITORIA_SDD_<date>.md` — it never deletes: the cleanup itself stays a human decision | skill `sdd-auditoria-harness` · `scripts/collect_evidence.py` |
| **Governance review** | for financial, accounting or tax systems, checks the DEFINE against a curated catalog (entries that cannot be deleted, period close, audit trail, segregation of duties, exact arithmetic…) and recommends EARS requirements with a negative test the Verify Gate runs; a legal basis is only cited once confirmed in the catalog; one decision per item, and a rejection is recorded as an accepted risk. Since v2.4.0 it runs inside every Define (step 11), by a fresh agent, and the Verify Gate exits 5 until it closes | skill `sdd-governanca` |
| **Security built into the flow** | one catalog of the 24 most common security failures of AI-built apps feeds the `AGENTS.md` rules for your stack, the Define's acceptance tests, the Design's security section and a read-only scan on every release that blocks only a literal secret and a new table without row-level security ([details](docs/security.md)) |
| **Database performance in the flow** | one catalog of 17 common performance failures of apps on Supabase or Postgres (a policy that calls `auth.uid()` per row, a foreign key without an index, a list without a limit…) feeds one volume question in the Define, the index and policy decisions of the Design, a read-only scan on every release that only warns, and a live diagnosis on request, read-only and with your OK each time ([details](docs/performance.md)) |
| **Knowledge base** | what you know about a domain (a process, a regulation, a manual) organized as concepts and recipes the agent can consult; for regulations, the period each rule applies, the source with SHA-256 and the rule → source → test map. The Define cites only domains that exist, checked by `sdd/bin/kb-dominios.py` | skill `sdd-kb` · `sdd/kb/` |
| **SaaS reverse engineering** | if you want to build something similar to a system that already exists, you study that product **before** the Brainstorm: `ENGENHARIA_REVERSA_{SAAS}.md` carries each finding with its source and class (observed, documented, reported, inferred, unverified), checked by a lint; then the skill drives the Brainstorm and the Define of **your** solution. Public sources and your own account only, no copying of brand or code; without web search the survey comes out partial | skill `sdd-engenharia-reversa-saas` |
| **Investigating the front** | before changing a behaviour that already exists, look at how your own system works **today** — code and data, read-only: `INVESTIGACAO_{F}.md` answers 7 fixed questions (how it works today, how many real cases, every variant, every path, what similar thing exists, missing or dirty data, decisions) with each claim's class and evidence, checked by a lint that refuses writing queries, personal data and secrets. Temporary: it belongs to the front and is archived at release; skipping it is one line in the DEFINE and never blocks | skill `sdd-investigar` |
| **Handoff by feature card** | one file per feature in the repository, with a self-contained resume prompt — no dependency on any agent's memory | skill `sdd-handoff` · `sdd/handoffs/` |

## The 31 skills

| Block | Skills | When |
|---|---|---|
| **Prepare** | `sdd-checar-ambiente` · `sdd-iniciar-repo` · `sdd-higiene-dado` · `sdd-new-session` · `sdd-configurar-revisores` · `sdd-roadmap` | once per computer and per project (is everything ready? put it in git, a commit alarm against client data, who reviews and who audits — the CLIs you already have or OpenRouter, step by step, the key never in the chat); the new-session for every work front; the roadmap for the order of the fronts |
| **Create** | `sdd-kb` (optional) · `sdd-engenharia-reversa-saas` (optional) · `sdd-investigar` (optional) · `sdd-brainstorm` · `sdd-define` · `sdd-governanca` · `sdd-nbc-review` (optional) · `sdd-rtc-review` (optional) · `sdd-irpf-review` (optional) · `sdd-seguranca` · `sdd-desempenho-banco` · `sdd-ux-review` · `sdd-design` · `sdd-build` | once per feature — the SDD flow |
| **Close** | `sdd-handoff` · `sdd-release` | at the end of each session and of each front |
| **Cross-cutting** | `sdd-iterate` · `sdd-playbook` · `sdd-prompt-builder` · `sdd-loop-builder` · `sdd-drive` · `sdd-auditoria-harness` · `ux-review-builder` · `sdd-seguranca-plataforma` · `sdd-compartilhar` | when the case calls for it (`ux-review-builder`: once per project, the UX standard that `sdd-ux-review` reads; `sdd-seguranca-plataforma`: the security score of your Vercel and Cloudflare setup, read only, needs Node ≥ 20; `sdd-compartilhar`: publishes a knowledge base, a reverse-engineering study or a spec to your group's library, from a cleaned copy and after one confirmation) |

New to git and the terminal? The [student guide](docs/pt-BR/guia-do-aluno.md) (PT) walks the whole
path, from the first install to the first release.

## The workflow

```text
prepare once:  sdd-checar-ambiente · sdd-iniciar-repo · sdd-higiene-dado · (optional) sdd-kb
every front:   sdd-new-session

/sdd-brainstorm → /sdd-define (domain map + governance inside) → /sdd-ux-review → /sdd-design → /sdd-build → /sdd-release
  (optional)           ↑                                             (if UI)           ↑             │             │
                       └──────────────── /sdd-iterate corrects course ─────────────────┘             │             │
                                                                                                     ▼             ▼
                                                                            the Verify Gate runs here — and again here — blocking both times
```

`sdd-handoff` and `sdd-playbook` are transversal: they close sessions and accumulate what bit.

## How the agent-agnosticism works

- **One source:** `.agents/skills/sdd-*/` — the [Agent Skills](https://agentskills.io) standard
  that Codex, Gemini CLI and Kimi Code read natively.
- **One contract:** `AGENTS.md` with a managed block (`<sdd-open-instructions>…`) that coexists
  with whatever you already had in the file.
- **Generated adapters**, never hand-maintained: `sdd-open.sh sync` writes `.claude/skills/`,
  `.cursor/skills/`, `CLAUDE.md`, `GEMINI.md` and `.gemini/settings.json` from the source, with a
  header that says so; `sync --check` detects when someone edited a copy.
- **User territory:** `sdd/` (specs, reports, handoffs, playbook, config) is never touched by `sync`.

Works on macOS and Linux, tested in CI on every release; on Windows (Git Bash/WSL) the full suite runs in CI on every pull request and every release, and a red Windows run holds the release (since v2.16.1; tests that need a resource Windows lacks, such as a fifo or POSIX permissions, are skipped there). bash 3.2, zero zsh, zero symlinks.

## Documentation

- [Quickstart](docs/quickstart.md) ([PT](docs/pt-BR/quickstart.md)) — install, configure, first spec
- [CLI conventions](docs/cli-conventions.md) (PT) — command vocabulary and exit codes
- [Verify Gate contract](docs/verify-gate-contract.md) ([PT](docs/pt-BR/verify-gate-contract.md))
- [Adaptation guide](docs/adaptation-guide.md) ([PT](docs/pt-BR/adaptation-guide.md)) — config slots, landmines, worktrees
- [Comparison](docs/comparison.md) ([PT](docs/pt-BR/comparison.md)) — Spec-Kit, OpenSpec, BMAD, Kiro, Tessl
- [Upgrading](docs/upgrade.md) ([PT](docs/pt-BR/upgrade.md)) — the new-version notice and the `upgrade` verb: what it copies, what it leaves for you to merge, nothing committed
- [Git hooks](docs/hooks.md) ([PT](docs/pt-BR/hooks.md)) — the pre-commit rules `init` installs, the data-hygiene alarm, the `--no-verify` limit
- [Chained flow](docs/chained-flow.md) ([PT](docs/pt-BR/chained-flow.md)) — decision classes in every question, `flow.autonomous`, the stop with exit 40 when the agent cannot open a fresh session
- [LLM in the code](docs/llm-in-code.md) ([PT](docs/pt-BR/llm-in-code.md)) — the process-in-a-loop skill, the prompt router and inventory, the prompt drift scan and the contrast meter.
- [Context and governance](docs/context-and-governance.md) ([PT](docs/pt-BR/context-and-governance.md)) — the domain map (step 1.5) and the governance review (step 11) of the Define, the exit 5 after upgrading, project patterns
- [Playbook curation and invariants](docs/playbook-curation.md) ([PT](docs/pt-BR/playbook-curation.md)) — what a release harvests from the feature, what enters without a question, the invariants file and its lock.
- [Driving a feature](docs/sdd-drive.md) ([PT](docs/pt-BR/sdd-drive.md)) — `sdd-drive` takes one DEFINE to "ready to publish" with a round limit, resume and 12 stop reasons, and never publishes; also `deploy-do-sha.sh` and `sdd-archive.py`.
- [Security built into the flow](docs/security.md) ([PT](docs/pt-BR/security.md)) — the `sdd-seguranca` catalog, phase by phase, the release scan (`seguranca-varredura.sh`), its two blocks, the line waiver and incident mode
- [Fronts queue](docs/fronts-queue.md) ([PT](docs/pt-BR/fronts-queue.md)) — `sdd/ROADMAP.md`, a short queue with no status, and `roadmap.sh` (`estado`, `proximo`, `lint`), written only by `roadmap-gravar.sh` (skill `sdd-roadmap`): what to do now, what is open and forgotten, and whether the plan still matches the repository
- [Database performance in the flow](docs/performance.md) ([PT](docs/pt-BR/performance.md)) — the `sdd-desempenho-banco` catalog, phase by phase, the release scan (`desempenho-varredura.sh`) that never blocks, and the read-only live diagnosis (`desempenho-diagnostico.sh`)
- [Adversarial review](docs/adversarial-review.md) ([PT](docs/pt-BR/adversarial-review.md)) — one engine reviews the frozen diff, another audits the review; reviewers per computer (`git config`, set up by `sdd-configurar-revisores`); cost per role, privacy, the external review the release requires, the offline gate and `eval-agree`
- [Roadmap](docs/roadmap.md) ([PT](docs/pt-BR/roadmap.md)) — what is planned and what is under evaluation
- [Student guide](docs/pt-BR/guia-do-aluno.md) (PT) — step by step for someone who never used git or a terminal

## The path

- **[sdd-starter](https://github.com/robertodiasduarte/sdd-starter)** — the on-ramp: skills for
  agents without a filesystem (claude.ai, ChatGPT). No executable gate.
- **SDD Open** — the highway: this repository. Skill names coincide on purpose; use one or the
  other per project.

## Language

Skills, templates and command messages are in **Brazilian Portuguese** — the language of the
community this comes from. The mechanics (gate, exit codes, layout) are language-neutral.
README and quickstart exist in English.

## Security alerts on skills.sh

The skills.sh audit of Nov 29, 2026 (Snyk) flagged `sdd-release` and `sdd-seguranca` for **W007** (the agent searched
for keys by reading the diff, so a key's value could reach the model) and `sdd-release` for **W011** (it read pull-request
comments anyone can write). Both are fixed: a script searches and prints only `file:line`, the type and a masked value,
and PR comments are read only from repository members, as data ([security.md](docs/security.md)). The low-risk alerts
that remain are by design: **W013** in skills that publish, deploy or rotate keys (always with your approval and a way
back) and **W011** in `sdd-kb` and `ux-review-builder`, which read the documents and pages you give them; `sdd-kb` also
opens the official pages it finds when you ask it to search, and treats what it reads as data, never as instructions.

## 🔏 Checking the signature

**What it is.** Every version published here ships with a digital signature, like a factory seal. GitHub itself creates it at publishing time, and nobody can change the file without the check catching it.

**Why it matters.** Skills are instructions your AI follows. If someone changes the package on the way (in a group chat, an e-mail, a site that mirrors the material), your AI starts following someone else. The check shows, in 1 minute, whether the file you have is exactly the one published here.

**How to check.**

**When it is automatic.** `sdd-open.sh` checks on its own when installing (`sdd-open.sh init`) and when updating (`sdd-open.sh upgrade`), if 3 conditions hold: the package is a published version (the [Install](#install-2-commands) commands take care of that), `gh` is installed (step 1 below) and there is internet.

- Checked: `✅ assinatura:` appears and it carries on.
- A condition is missing: `⚠️ assinatura: não conferida` (not checked) appears, with the reason, and it carries on without checking.
- Failed: `🛑 assinatura:` appears and it stops, without writing anything to the project.

If the reason is "não tem Release" (no Release), your SDD Open folder is not on a published version: run the update commands.

**Check whenever you want.** Every skill starts with an opening line that shows whether the signature was checked (🔏) or not (⚠️), and when, the project version and whether it is up to date; when the project is out of date, or when the skill the agent loaded is a different version from the project's, one more line comes with the command to fix it. To check now, in the project folder: `bash ~/sdd-open/bin/sdd-open.sh verificar`. It downloads the published version the project has, checks the signature and compares the project's SDD Open files with it: it says they match or lists what changed, which may be your own edit. The line is only a reminder; the check is `verificar`.

The steps below are for downloading the package by hand.

1. Install `gh`, GitHub's command-line program. It is a one-time step and needs no GitHub account.
   - Mac: `brew install gh`
   - Windows: `winget install --id GitHub.cli -e`, then close and reopen the terminal.
2. On the version's page (Releases), also download the file `atestado.sigstore.json` and keep it in the same folder as the package.
3. In the terminal, go to the downloads folder:
   - Mac: `cd ~/Downloads`
   - Windows: `cd $HOME\Downloads`
4. Paste the command, with the version you downloaded in place of `v2.46.0`:
   ```
   gh attestation verify sdd-open-v2.46.0.tar.gz --repo robertodiasduarte/sdd-open --bundle atestado.sigstore.json
   ```
5. Look for this line in the answer:
   - ✅ `✓ Verification succeeded!` — the file is the one published here, with no change at all. Go ahead. If a notice about a new `gh` version also shows up, ignore it: the ✓ line is what counts.
   - ❌ any other answer — do not use this file. See the table below.

| It failed and… | What to do |
|---|---|
| the file turned into a folder | Check the `.tar.gz`, not the folder. |
| you extracted it and compressed it again | The new file is a different one. Check the original, downloaded from here. |
| the file is called "Source code (tar.gz)" | That file is not signed. Download `sdd-open-v<X.Y.Z>.tar.gz`. |
| the answer says `gh` does not exist | Do step 1 and reopen the terminal. |
| the answer says it could not find `atestado.sigstore.json` | Do step 2. |
| none of these | Download the package again from this page and check again. If it fails again, do not use the file and tell the author. |

**No `gh`?** On a Mac, in the downloads folder, with the `SHA256SUMS.txt` of the same version: `shasum -a 256 -c SHA256SUMS.txt` — the package shows up with `OK`. That only shows the download is not corrupted. It does not prove who published it: whoever swaps the package swaps the list too.

**What the signature does not say.** It proves the file is the one published here, unchanged. It does not prove that the skill is safe or correct: for someone else's skill, read the content before installing.

## Contributing, license and attribution

Releases are curated; open an issue before a PR — [CONTRIBUTING.md](CONTRIBUTING.md).
MIT — [LICENSE](LICENSE). The phase structure descends from Luan Moreno Maciel's **AgentSpec**;
what was added is listed in [NOTICE](NOTICE).
