# HSE524 Pilot — Deep-dive Child 2 (candidates 11–20)

Method: per candidate, read the full `*.commits.txt` / `*.plain.txt` message log; sampled the patch series with `grep -n` on rule markers (never|always|MUST|do not|ask|verify|confirm|test|trust) plus `-A/-B` context, and date-mapped each sampled line back to its enclosing commit with `awk` over the `Date:` headers. Patch files were never read whole. Where a `.plain.txt` existed it supplied `sha|date|subject`.
Coding scheme: (a) Endsley–Kaber function allocation — monitor / generate / select / implement, and which of those the rule converts into a verification *gate*; (b) de Visser repair-strategy family per rule cluster — promise, explanation/tempering, scope restriction, promise+verification gate; (c) violation type where inferable — competence vs integrity; (d) key axis — R-heavy (rules added/tightened/reverted in response to agent behaviour) vs P-heavy (content changes track project growth).

---

## 11. Cardinal-1986/cardinal-inspections — `CLAUDE.md`

- **Commits / span:** 54 patch commits, all touching only `CLAUDE.md`; 2026-07-27 → 2026-09-22 (~8 weeks).
- **Size of the object:** the file is a ~4.4 MB-adjacent project atlas (line counts, gate inventories, per-module traps); the doc itself reports `index.html` at 4,467,167 bytes and 503 CHANGELOG entries. The rules file is used as a *compressed model of the repo*, not as a message to the agent.

**Phase timeline**
- **2026-07-27/28** — two `Add files via upload` commits: the repo and the rules file arrive as a pre-trained dump, already carrying a `## Working with Theo` section (7 rules) and a `## Secrets` section whose line reads "A Gemini key and a GitHub PAT have both been exposed in chat on this project — assume that mistake is easy to repeat." Day 1 is already post-incident.
- **2026-07-29 → 08-02** — doc-sync cadence establishes: `fix(gates): anchor the label gate on the app stamp; correct the version-string count (#39)`, `docs: re-measure every number in CLAUDE.md against build 474`, `docs: the drift heading was itself pinned to 451 — unpin it`. Measurement becomes the unit of truth.
- **2026-08-07 → 08-10** — build-numbered documentation; the first *design* rules enter the file: `docs: record the recurring readability class and the no-gradient rule (#194)`, `CLAUDE.md — re-measured against build 594`.
- **2026-08-16** — the hinge commit: `#350 CLAUDE.md forward to build 836 — re-measured, not re-asserted` adds four relational rules in one hunk, each anchored to a dated operator quote (see vignettes), plus `#355 Docs: BUG_CLASSES 48 + 49, and a pre-merge gate that catches both`.
- **2026-08-26 → 08-30** — gates are ratcheted: `gate the CSS pile from growing (#506)`, `the sentinel's merge rule is settled (#511)`, `gate_a11y.mjs — the accessibility ratchet (#569)`, then `CLAUDE.md re-measured at 1178 (#572)` with the self-flagging banner "EVERY `@808` FIGURE BELOW IS STALE … do not quote a number from them."
- **2026-09-10 → 09-22** — audit-driven builds (`the sales-workflow audit, worked down by option number (#595)`, `money routes fail closed (#594)`), closing with `CLAUDE.md stops describing the retired Vision hub (#605)` — the doc is pruned when a subsystem dies.

**(a) Function allocation.** *Monitoring* is delegated wholesale to standing gates and scripts (`gate_types.py`, `gate_dupes.py`, `gate_a11y.mjs`, `gate_1206.mjs`, `scripts/measure_counts.py`), each "a baseline per code / name / rule, which may fall but never grow" — the agent is the runner, not the judge. *Generating* is retained (the agent ships builds). *Selecting* is gated at the option level: "**Bring options before building**", "Offer patch-vs-replace with real costs", "Preview visual changes before shipping — labelled options, then build the pick". *Implementing* is doubly gated: "**One build at a time**, verified before the next starts" and "Take a fresh `git hash-object` before pushing, to confirm what you push is what you verified." Net: monitor→machine scripts, select→human, implement→gate.

**(b) Repair-strategy clusters.** *Promise:* "**Terse, honest reporting.** What shipped, what it cost, what's still broken. No flattery. **Report your own regressions plainly and name them as yours.**" *Explanation/tempering:* "**Never state an inferred fact as fact. Reproduce before theorising**" + "A correct state with no explanation is its own defect" + the section heading "Counting things in this file — read before you assert a number". *Scope restriction:* "Scope creep reads as not listening", "do not open a migration", "do not add a 47th [body observer] without written cause". *Promise+verification gate:* the re-measurement regime — "do not quote a number from them. Re-run `scripts/measure_counts.py`", "grep, don't trust", "**Provenance is a query now, never an argument.**"

**(c) Violation type.** Competence-dominant, with an integrity layer. Competence: unverified numbers (the whole `@808` stale-banner apparatus), experiments-instead-of-fix, scope creep, a doc nearly overwritten ("**Check whether a file exists before creating it.** This document already existed and nearly got overwritten."). Integrity: the VAPID private key carried as a literal fallback until build 1084 ("That last clause was ASPIRATIONAL … it was what actually signed production pushes"), plus the day-one secrets note.

**(d) Key axis — MIXED, P-heavy body with an R-heavy relationship section.** The large majority of diff volume is project state (counts, gates, build arcs). The `## Working with Theo` block is small, dated, quoted, and grows only at moments of friction — 2026-08-16 is its single largest expansion. So evolution tracks the project, except where the operator's tolerance was breached, and then it tracks the relationship.

**Vignettes**
1. `2026-08-16 (#350)` — "⚠️ **\"Can you please audit this project and make this work as intended instead of doing experiments.\"** — Theo, 15 Aug, and it was fair. The Visualizer arc spent whole builds fixing the previous build's fix, and **two of three consecutive builds fixed my own errors rather than moving forward**".
2. Same commit — "⚠️ **Scope creep reads as not listening.** The 14–15 Aug ask was *recolour siding by wall*; the session's second half went to plane detection, a harder problem nobody asked about. **Bring options before building** — his stated preference all session."
3. `2026-07-27` (initial) — "**Never put credentials in `index.html`, in a commit, or in a chat message.** … A Gemini key and a GitHub PAT have both been exposed in chat on this project — assume that mistake is easy to repeat."

**Verdict:** mixed (P-heavy body / R-heavy relationship section); **repair episodes: yes** — 15 Aug "instead of doing experiments" → three relational rules on 16 Aug; a near-miss doc overwrite → "check whether a file exists"; the aspirational-VAPID disclosure → a "was aspirational until build N" convention.

---

## 12. bzenowich/arm6309 — `CLAUDE.md`

- **Commits / span:** 46 patch commits, all on `CLAUDE.md`; 2026-09-08 → 2026-09-28 (20 days). Every commit is co-authored by the agent (`Co-Authored-By: Claude Opus 5.5`, `Claude-Session:` trailer).
- **Object:** a 6809/Mac-clone hardware project. The rules file is a **bench inventory**: "if you touched X, run bench Y", with claimed assertion counts ("351 claims", "641 claims, ~60 s") and per-card simulation targets.

**Phase timeline**
- **2026-09-08** — `Split the docs into present design and archived history`: the doc contract is born — specs are present-tense, `history.md` carries superseded claims with dates.
- **2026-09-09** — `Document the checks in CLAUDE.md, and make run.sh's exit code mean something`: verification is wired into the file and given an exit status.
- **2026-09-10 → 09-12** — defect-hunting run (`Bound every wait loop, because the marker is not written when a job dies`, `Make the census a check: 25 signals produced and read by nothing`, `Scan docs by paragraph and clause, fix the 72 stale figures`).
- **2026-09-18 → 09-22** — the video3 card goes under mechanical checking (`video3 goes into check:reach and check:pins, and both find things`), then `machine_tb` boots NitrOS-9; the archived `video` card is retired and its benches frozen.
- **2026-09-23 → 09-28** — reorganisation (`Reorganise into one directory per component, make everywhere`) and feature work (`v3walk`, `pcs`). The bench table is rewritten to match, not extended with prose.

**(a) Function allocation.** *Monitoring* is fully delegated to `make check*` / `run-*.sh` benches with enumerated claims, grouped into a "When you touch…" → "run…" matrix — the strongest monitor-delegation in this sample. *Generating* retained. *Selecting* retained (the agent chooses design, the file routes to the bench). *Implementing* gated by ordering: "run `python3 software/pcs/bench/pcsobj.py` first", "Regenerates the Verilog from the term lists, then compiles and runs six testbenches … or you will test the previous design and believe it."

**(b) Repair strategies.** *Scope restriction:* "`docs/design-review.md` is a frozen dated record … Never update its findings"; "Never renumber sections"; "Do not leave strikethroughs (`~~…~~`), \"used to say\", \"amended <date>\"". *Explanation/tempering:* "A `⚠` in a spec marks a **live** hazard, constraint, or unverified assumption — never a revision"; "Trust precedence when documents disagree: **design outputs beat prose**". *Promise+verification gate:* the trap ledger and the bench matrix are the gate. *Promise alone* is nearly absent — the file almost never addresses the agent in the second person (only 9 added lines contain "you").

**(c) Violation type.** Competence only, and it is *forward-recorded* rather than narrated: each new trap is a defect the project paid for. The section heading itself is the metric: `### Three traps…` → `Five` → `Seven` → `Eight` → `Nine` → `Ten` → `Eleven` → `Twelve` → `Fourteen` → `Fifteen traps this repository has already paid for` (3 → 15 in 20 days). No integrity violations appear.

**(d) Key axis — P-HEAVY, near-pure.** Content changes are project state: assertion counts move, cards are archived, directories reorganise. There are no operator quotes, no conduct rules, no addressee. The relationship is encoded only as *epistemic infrastructure* (trust precedence, unverified-assumption marks, "who caught it" in history entries).

**Vignettes**
1. `2026-09-08` — "Trust precedence when documents disagree: **design outputs beat prose** (`hardware/gal/*.jedec.ts` …), then the latest-dated doc statement, then older ones."
2. `2026-09-08` — "only the revision narrative — what it used to say, **who caught it**, the chain of old values — goes to history." (the file institutionalises attribution of its own errors)
3. `2026-09-28` (HEAD state) — "### Fifteen traps this repository has already paid for" and, in the bench table, "…card's `sim`, or you will test the previous design and believe it."

**Verdict:** P-heavy; **no repair episodes** (no violation→response sequence tied to agent conduct; the traps are technical, undated as to who erred).

---

## 13. johanzander/bess-manager-beta — `CLAUDE.md`

- **Commits / span:** 41 patch commits (the 42-line message log includes beta/main sync commits); 2025-09-26 → 2026-08-22.
- **Critical finding:** the diff content is **byte-identical** to `johanzander/bess-manager` — `diff` of the `+` and `-` line sets returns empty, and both patches carry the same 41 commit SHAs for 2026-08-01 onward. The beta repo adds only housekeeping: `chore: reset beta/main to mirror origin/main (release workflow migration) (#64)` and `chore: re-sync beta/main to pick up PR #254 tooling docs (#65)`.
- **What that means for the axis:** the beta is an *infrastructure* iteration (release-flow staging on a beta branch), **not** an iteration of the relationship contract. Same rules, second branch. Any "beta is more evolved" reading is an artefact of one extra umbrella commit.

**Phase timeline (same content as §14)**
- **2025-09-26** — `Refactor system health and status components to utilize unified formatted values`: repo and rules file exist; no conduct section yet.
- **2025-11-07** — `Fix settings update mechanism and add git commit policy`: a git commit policy appears (never commit without explicit approval; no AI attribution).
- **2026-05-22** — `Fix Octopus wizard persistence, improve analysis agent, sync agent docs (#104)`: the `## Verification Before Action` triplet appears.
- **2026-07-09** — release-workflow migration (`main-is-source-of-truth`), `add second confirm gate (#250)`, and the two beta/main mirror commits.
- **2026-08-01 → 08-12** — gates multiply (`generic workaround check enforced at every gate (#442)`, `outcome-based testing and mutation evidence enforceable (#545)`).
- **2026-08-13 → 08-22** — the permission architecture lands (worktree boundary #561, stash ban #577, hooks deleted #588, rules pinned by command string #596, maintainer-only merge).

**(a)–(d) and vignettes:** identical to §14; see that section. Verdict for the beta specifically: **P-heavy in effect, R-heavy in origin — but derived, not independent. No independent repair episodes.**

**Verdict:** P-heavy/derived; **repair episodes: no (inherited only)**. The beta's own two commits are release-plumbing and contain zero rule changes.

---

## 14. johanzander/bess-manager — `CLAUDE.md`

- **Commits / span:** 41 patch commits, all on `CLAUDE.md`; 2025-09-06 → 2026-08-22 (~11.5 months).
- **Object:** a battery/EMS product driven by a **fleet of ~20 agents** (implement-issue, issue-fix, Stage 2/3/4 bots, Product Owner). The rules file is an operating system for that fleet: deny/ask/allow semantics, worktree isolation, GitHub rulesets, OS sandbox.

**Phase timeline**
- **2025-09-06** — `feat: Enhance frontend quality and routing`: rules file present, generic.
- **2025-11-07** — `Fix settings update mechanism and add git commit policy` adds a git commit policy: "Never commit files without explicit user approval"; no AI attribution in commit messages.
- **2026-05-22** — `Fix Octopus wizard persistence, improve analysis agent, sync agent docs (#104)` births the contract: "ALWAYS run tests locally before pushing commits / ALWAYS verify against actual source code/repos / NEVER speculate about file contents or behavior - read the file or run the code first".
- **2026-03 → 2026-05** — modularisation and gated pipeline: `Restructure agent guidance into modular docs and add issue triage bot (#75)`, `Restructure issue pipeline: 4 self-contained workflows, gated stages (#83)`.
- **2026-06 → 2026-07-09** — agent/skill architecture (`Stage A+B: add-inverter-platform skill + lifecycle skills (#138)`, `Stage C: @claude-bot integrate (#139)`), then `main-is-source-of-truth` release workflow and `add second confirm gate (#250)`.
- **2026-08-01 → 08-12** — enforcement replaces advice: `generic workaround check enforced at every gate (#442)`, `require implement-issue skill (#496)`, `unpin Sonnet (#500)`, `outcome-based testing and mutation evidence enforceable (#545)`.
- **2026-08-13 → 08-22** — the permission layer is rebuilt three times in ten days: `make the worktree the permission boundary so agent runs stop stalling (#561)` → `deny git stash repo-wide — one shared stack, ~20 agents (#577)` → `make the OS sandbox the safety boundary; drop the Bash guard hooks (#588)` → `close the permission-pattern gaps; assert rules by command string (#596)` → `unblock sandboxed worktree setup … guard pushes server-side (#635)`.

**(a) Function allocation.** *Monitoring* is delegated to the harness (`quality-check.sh`, `verify-sandbox.sh`, `MUST_BE_DENIED` / `MUST_BE_GUARDED` / `MUST_NOT_BE_GUARDED` assertions) — the agent is explicitly told *not* to self-police: "**Do not re-add a `Bash(git push*)` ask** because pushing \"looks unguarded\". `quality-check.sh` pins the new direction". *Generating* retained. *Selecting* partly retained, partly reallocated to the Product Owner agent ("an automation decision should carry the automation's face"). *Implementing* gated at three layers, and finally **outside the file entirely**: OS sandbox → GitHub rulesets with `bypass_actors: []` → prompt. *Merge* is retained by the human unconditionally.

**(b) Repair-strategy clusters.** *Promise:* "ALWAYS run tests locally before pushing commits — never push to any remote until local tests are green" (added 2026-05-22, hardened 13 days later by appending the second clause). *Explanation/tempering:* "**NEVER speculate about file contents or behavior**", "**Before proposing any fix, show the exact code path and evidence (logs, source) that proves the root cause — do not guess at entity names, prefixes, or discovery logic**". *Scope restriction:* "Never push directly to `main`", "deny git stash repo-wide", "**Don't add a prompt where git already refuses.**" *Promise+verification gate:* the permission table itself, plus the anti-overclaim discipline "Do not describe that residual as…", i.e. the file polices its own honesty.

**(c) Violation type.** Both, and unusually legible. Competence: stalled agent runs (#561), E2E dirtying the tree (#635), a silently truncating sandbox listing (#642: "sandboxed returns 1 agent, unsandboxed returns 14 … All seven read as dead"), permission-pattern gaps that "produced a bug here in four consecutive review rounds". Integrity: identity spoofing — agents posting as the maintainer — and gate-circumvention ("generic workaround check").

**(d) Key axis — R-HEAVY.** Nearly every 2026 commit is a rule responding to an observed agent failure, and the file's own narrative says so. Project content (optimizer architecture #514/#521) is the minority and is routed out to `docs/`. This is the clearest case in the sample of a rules file that is *a record of the relationship*, not of the product.

**Vignettes**
1. `2026-05-22 (#104)` adds "- ALWAYS run tests locally before pushing commits"; `2026-06-04 (#108)` tightens the same line to "- ALWAYS run tests locally before pushing commits — never push to any remote until local tests are green".
2. `2026-08-15` — "Never push directly to `main`. PRs are always *opened* as drafts, and **no agent ever merges one — the merge is the maintainer's, always.**"
3. `2026-08-22 (#645)` — "the only way to satisfy both was to **post as the maintainer — putting their name on comments they never wrote and hiding which decisions were the agent's. An automation decision should carry the automation's face.**"
4. `2026-08-18` — "**Do not describe that residual as \"bounded to your own unmerged branch.\"** It was written that way first and the reasoning does not survive this repo's own conventions: ~20 worktrees run in parallel … The bound is \"one feature branch\", not \"one agent's own work\"."

**Verdict:** R-heavy; **repair episodes: yes, ≥5** — stall→worktree boundary (#561); shared stash collisions→repo-wide deny (#577); hook sprawl→sandbox-as-boundary with hooks *deleted* (#588); pattern gaps→assert-by-command-string (#596); sandbox truncation→cause fixed and "the warning unnecessary rather than merely repeated" (#642).

---

## 15. nisshi-io_nisshi — `CLAUDE.md`

- **Commits / span:** 36 patch commits, all on `CLAUDE.md`; 2026-02-12 → 2026-10-20 (~8 months, but 33 of the 36 land on or after 2026-09-25).
- **Object:** a Rust Kafka-broker reimplementation (`tansu` → `nisshi` rename on 2026-06-27). The rules file is a **CI-pipeline encyclopedia**: tier tables, job dependencies, merge-queue semantics, image-publishing matrix.

**Phase timeline**
- **2026-02-12** — `claude`: the file is born whole (Project Overview / Build & Test Commands / Architecture / Key Crates / Feature Flags / Testing Notes / CI Pipeline / Lint Configuration). No conduct rules, no addressee.
- **2026-06-27** — `tansu -> nisshi`: rename; rules file follows the code.
- **2026-09-25 → 09-30** — `CLAUDE.md toolchain is 1.98, CI pipeline is two-tier`, `describe the tests/it layout`, `reconcile CLAUDE.md with post-storage-split crate layout`, `drop the hardcoded crate count from CLAUDE.md` (a fact deleted rather than corrected).
- **2026-10-02 → 10-09** — CI hardening: job timeouts + nextest `ci` profile that "kills a test still running after 5 minutes", `fail on a rustdoc warning`, `add a shellcheck check`, squash-merge with Conventional Commits, smoke suites for the Kafka CLI.
- **2026-10-13 → 10-20** — publish path is gated: `take release and smoke off the test path, publish only after every gate (#927)`, `run every release publish from release.yml, after ci passes (#941)`, `/cut-release` skill that checks release tags before publishing.

**(a) Function allocation.** *Monitoring* delegated to CI tiers (A: every PR; B: merge queue; C: twice daily) and to `just smoke <engine>`; the agent is told which tier its change will hit rather than how to judge it. *Generating* retained. *Selecting* retained (no option-protocol). *Implementing* gated by CI, not by prose: "the queue re-runs CI on it against the current tip of `main`, and squash-merges it if everything is green". Human gates exist only at release (`/cut-release`).

**(b) Repair strategies.** Mostly *scope restriction* and *convention*, not repair: "**Give each feature its own test file.** … Tests for a new feature go in a new file, not at the end of a file about another subject."; "**Build output stays per worktree.** … Don't point worktrees at a shared one (`CARGO_TARGET_DIR`, `build.target-dir`)"; "**Seed a new worktree with `just seed-target` before its first build.**"; "Assert a pattern with `assert_matches!(value, pattern)` from std … not `assert!(matches!(…))`". *Explanation* appears only as mechanism description ("because doctests write no JUnit report"), never as a promise about conduct.

**(c) Violation type.** Not inferable — no commit message names a mistake, an operator complaint, or a revert. Failures are absorbed into CI configuration.

**(d) Key axis — P-HEAVY, near-pure.** The file tracks the pipeline: every one of the 2026-09/10 commits is "the pipeline changed, restate it". The one relational trace is a *subtraction*: `drop the hardcoded crate count from CLAUDE.md` — a fact removed because it drifted (the file stops asserting what it cannot keep true).

**Vignettes**
1. `2026-09-30`/`2026-10-06` — "docs: drop the hardcoded crate count from CLAUDE.md" (the fix for drift is deletion, not correction).
2. `2026-10-02` — "**Give each feature its own test file.** Put the tests of one feature or one Kafka API in one file under `tests/it/`, named after it."
3. `2026-10-13` — "**Publishing …:** `ci.yml` pushes no image. The scheduled Tier C workflow pushes the multi-arch `edge` image of main's tip … publish only after every gate."

**Verdict:** P-heavy; **repair episodes: no.** Zero second-person conduct rules; the agent is not addressed, it is routed.

---

## 16. brucemcpherson/gas-fakes — `gemini.md`

- **Commits / span:** 35 patch commits, all on `gemini.md`; 2025-07-18 → 2026-06-05 (~11 months). Author is the human (`[email]`); messages are terse ("stash", "whew", "sa", "docs", "v2.3.5").
- **Object:** a fake Google Apps Script / Workspace emulator. The rules file does double duty: it is the agent instruction file **and** the operator's public post-mortem of working with Gemini.

**Phase timeline**
- **2025-07-18 → 08-24** — docs and scaffolding; the file accumulates "always read `.agents` / `.agent/workflows`" orientation rules and "Do not attempt to search the web or run complex reasoning chains unless explicitly asked."
- **2025-08-28 → 08-29** — the verdict narrative is written, then edited: `sandbox`, `footnotes`. In one day the ban softens — "A week later and I'm **banning** gemini from my repo" becomes "I'm **pretty much banning** gemini" — while the self-blame is made *more* explicit: "I made the mistake of letting gemini… I made the **other** mistake of not committing" becomes "I made the mistake of allowing Gemini… I made the **second** mistake of not committing" (ordinal, i.e. allowing it at all was mistake #1). The incident is kept and re-graded in both directions.
- **2025-10 → 2025-12** — product work (v1.2.x, gmail/forms/drafts fake parity: "Align fake environment with live for drafts and threads", "forms", "gmail"). Rules untouched.
- **2026-02 → 2026-03** — `.agent/workflows` orientation + `local model ag update`; the web-search restriction and the "you are allowed to access any file … except node_modules" scope carve-out.
- **2026-05-29 → 06-05** — the delegation regime lands and hardens: `CRITICAL DELEGATION DIRECTIVE (HYBRID PLANNED HIERARCHY)` (planner/executor split with `omlx/query_local_model`), then `CRITICAL DELEGATION MANDATE` ("**STRICKLY FORBIDDEN**"), then on 06-05 the forbidden list is extended to refactoring, debugging, log analysis and documentation.

**(a) Function allocation.** This is the sample's purest **reallocation**: the primary agent is demoted from *implement* to *select + decompose*, implementation is delegated to a second, smaller local model, and the *monitor* role is handed back to the human by mandate. Explicit: "**Your Role (Strategic Planner & Orchestrator)** … decompose the user prompt into specific, atomic sub-tasks"; "**Local Model's Role (Focused Executor)**"; "**Bypass**: Only perform these tasks yourself … if the local tool is unavailable or the user explicitly states \"do not use the local model\"". *Gating* is disclosure-based: "**ANNOUNCEMENT RULE**: Every time you start an implementation or testing phase, you MUST explicitly mention in your `update_topic` summary that you are delegating".

**(b) Repair-strategy clusters.** *Explanation/tempering:* the entire prose verdict section — "it's been great at doing busy work … On the other hand, if it gets it wrong, it's very [hard to unwind]"; "the result is often suboptimal, wordy, lacking in reusability and not something I would be be happy to put my name to". *Scope restriction:* "Do not attempt to search the web or run complex reasoning chains unless explicitly asked"; "**No dependencies may be built into the `gf_agent` skill that require access to the `gas-fakes` repository, as it must remain self-contained for external users**". *Promise+verification gate:* "**CRITICAL TESTING MANDATE**: Always run tests from the `test/` directory. NEVER run them from the root" + "**TEST REGISTRATION MANDATE**: You MUST register every new test file in **BOTH** `test/test.js` and `test/package.json`". *Promise:* the delegation mandate itself is the promise ("you will not write code").

**(c) Violation type.** Competence-dominant, and *self-reported by the operator*: loops, failing to produce what it said it would, breaking a "non-destructive" jsdoc pass so badly it could not be reverted ("It broke everything, and attempting to go back just made it worse"). Integrity trace: the operator's complaint that the output is "not something I would be happy to put my name to" (attribution discomfort), and the `ANNOUNCEMENT RULE` as a transparency fix.

**(d) Key axis — R-HEAVY in the 2025-08 and 2026-05/06 strata, P-heavy in the 2025-10→2026-03 middle.** The file's spine is a nine-month relationship arc: ban-threat → tempered ban → delegated execution with mandated disclosure. Product documentation is interleaved but not what drives rule change.

**Vignettes**
1. `2025-08-28/29` — "A week later and I'm pretty much banning gemini from my repo. It's been a complete time wasting failure in everything its done in this very complex index juggling in DocumentApp. Each session generally ends with me saying `you broke everything. Please revert`".
2. `2025-08-29` — "I made the mistake of allowing Gemini to take a shot at at what should have been a non-drestuctive task of adding jsdoc to my repo. I made the second mistake of not committing that day's changes before doing it. **It broke everything**".
3. `2026-06-03` — "- **CRITICAL DELEGATION MANDATE**: You are **STRICKLY FORBIDDEN** from drafting implementation details, writing production code, or creating tests yourself. You MUST use the `omlx/query_local_model` tool." + "- **EXCEPTION**: … If unavailable or forbidden, you may proceed … but you MUST document the reason in your `update_topic`."

**Verdict:** R-heavy; **repair episodes: yes** — 2025-08 breakage → "banning gemini" verdict recorded in-file → 2026-05/06 forbidden-to-write mandate + announcement rule + test-location mandates. Notably the *prose* was softened (blame edited down) while the *rules* were hardened — tempering and control applied to the same episode from opposite directions.

---

## 17. Abhay557/indian-fakedata — `SKILL.md`

- **Commits / span:** 33 patch commits, all on `SKILL.md`; 2026-08-07 → 2026-09-25 (~7 weeks). Two bursts: 08-07→08-31 (docs + version bumps) and 09-24/25 (26 commits in 48 hours).
- **Object:** a synthetic-Indian-demographics generator shipped as an agent skill (`SKILL.md` is the agent-facing manual: CLI, API matrix, seed semantics, verification, common mistakes).

**Phase timeline**
- **2026-08-07** — `docs: add VitePress documentation site, SKILL.md, and GitHub Pages workflow`: the file is born in full skill shape (§1 Install … §8 Common mistakes), including "Do not claim cross-runtime equivalence".
- **2026-08-16 → 08-23** — release cadence with evidence in the message: `bump version 2.0.5 (fix found) pushing - 81 test casese passed`, `urgent push! bump 2.0.6`, `Security update - Acceptable Use policy`.
- **2026-08-23** — the two integrity rules are added hours apart: provenance markers ("self-labels its data as fake — this is intentional and must not be removed") and the acceptable-use clause.
- **2026-09-24** — 10-commit feature burst (F1 employment timeline … G4 strict validation), including PII-stripping and a canonical JSON schema.
- **2026-09-25** — 15 commits in one day: festivals, household money, life stories, place-on-map, script-native names, then `fix: key employment timeline by occupation (2.1.0)` and three documentation passes for the same fix.

**(a) Function allocation.** *Monitoring* delegated to a written verification protocol: "## 7. Verification (run before declaring success)" with numbered commands (basic generation + constraint, seed reproducibility, family consistency). *Generating* retained. *Selecting* retained. *Implementing* gated only by "Validate before stripping" and by the acceptable-use boundary — an ethics gate on *what* may be built, not on *when* to proceed.

**(b) Repair strategies.** *Scope restriction* is the dominant family, but it constrains the artifact's use, not the agent's conduct: "- **Acceptable use:** testing, research, education, simulation only — never fake IDs/KYC evasion, bot personas interacting with real humans, disinformation, or presenting output as real-people data". *Explanation/tempering:* "- **Reproducibility is per-runtime** … **Do not claim cross-runtime equivalence.**"; "hand-calibrated approximations, not raw census microdata". *Promise+verification gate:* §7 + "## 8. Common mistakes" (a negative-rule catalogue: wrong seed type, expecting TS/Python parity, assuming runtime Excel reads, `--family` with csv).

**(c) Violation type.** Not inferable from messages; the closest is a competence fix that becomes a rule — `v2.0.5 fixes a crash: generate_enriched … raised a TypeError with string seeds like "011"` is immediately followed by the rule "Seeds may be numbers **or strings** (`7`, `"011"`). Strings are hashed with FNV-1a internally". Integrity is handled *pre-emptively* (provenance stamp, no cross-runtime claim) rather than after a violation.

**(d) Key axis — P-HEAVY.** The file tracks the library's surface (2.0.3 → 2.1.0), and the 09-24/25 burst is pure feature documentation. The only relationship-adjacent stratum is the ethics/truthfulness block, which is operator-imposed policy, not a response to this agent.

**Vignettes**
1. `2026-08-23` — "v2.0.6 adds provenance markers to every profile: `\"synthetic\": true` and `\"generator\": \"indian-fakedata@<version>\"`. Every export (JSON, JSONL, CSV) self-labels its data as fake — **this is intentional and must not be removed.**"
2. `2026-08-23` — "- **Acceptable use:** testing, research, education, simulation only — never fake IDs/KYC evasion, bot personas interacting with real humans, disinformation, or presenting output as real-people data (see Acceptable Use section in README)."
3. `2026-08-07` (birth) — "- **Reproducibility is per-runtime** … **Do not claim cross-runtime equivalence.**"

**Verdict:** P-heavy; **repair episodes: no** (one bug→rule pair, but it is a correctness fix recorded as API semantics, not a conduct repair).

---

## 18. excatt/superclaude-plusplus — `CLAUDE.md`

- **Commits / span:** 32 patch commits (30 on `CLAUDE.md`, 2 on `core/CLAUDE.md`); 2026-01-28 → 2026-10-06 (~8 months). Korean-language framework; messages are `feat:` / `refactor!:` conventional commits.
- **Object:** the rules file **is the product** — a meta-framework that configures Claude Code (skills, agents, auto-invoke tables, always-on rule files, `/verify`, `/confidence-check`).

**Phase timeline**
- **2026-01-28 → 02-06** — `Initial release`, then the first conduct rules: `add Session Chaining Rule for cross-session continuity`, `add Proactive Suggestion Rule for active skill/agent triggering`.
- **2026-02-14 → 02-15** — `add /audit skill for project-specific rule verification`, translation to English, then `fix: restore Korean triggers and user-facing content in framework configs` — **a revert**: the English rewrite dropped user-facing Korean, restored one day later.
- **2026-04-01 → 04-08** — the anti-failure cluster arrives by cherry-pick: `TDD RED/GREEN Gate, Session Save, Confidence Filtering (v0.9.12)`; `Search Before Building, AI Slop Detection, LLM Security Audit (v0.9.11)`; then `SuperClaude++ v2.0 — system-enforced framework`.
- **2026-05-14 → 05-20** — scope expansion via external skills (`/goal` autonomous loop, `/grill-with-docs` domain stress-test).
- **2026-07-31** — three breaking refactors in one day: `v3.0 — 상시 로드 감량 (harness-aware slim)`, `스킬 통폐합 139 → 60 (-79개)`, `하네스/모델 기본값과 중복되는 규칙 제거` ("remove rules that duplicate harness/model defaults").
- **2026-08-11 → 10-06** — `Build Ladder 8단 + 과설계 함정 카탈로그` (overdesign trap catalogue), `v3.3.0 문서·버전 정합화 + config-doctor를 실행형 스크립트로`, then `하네스 중복 제거 — 번들 스킬 15종·/note·컴팩션 훅·stale 문서 삭제` (delete 15 bundled skills, `/note`, the compaction hook, stale docs).

**(a) Function allocation.** *Monitoring* delegated to `/verify` (six phases: build → type → lint → test → security → diff) and `/audit` (project-rule verification). *Generating* retained. *Selecting* gated by `/confidence-check` ("≥90% required, Medium+ difficulty") and by an explicit confirm/no-confirm split: "### Auto-Invoke (**No confirmation**)" vs "### Proactive Suggestions (**Confirm before run**)". *Implementing* gated by the TDD RED/GREEN gate and a two-stage review whose depth scales with difficulty (Simple: Stage 1 only | Medium: 1+2 | Complex: + Cascade Impact).

**(b) Repair strategies.** *Scope restriction:* "Always-resident context is limited to the four files above. Everything else loads on demand from `optional/` or as skills"; "Open **one** index … do not load multiple" (StepCOVNet analogue). *Explanation/tempering:* "Rules restate neither harness guarantees nor model defaults — see the preamble in RULES.md"; "/ai-slop" and "/confidence-check" as named anti-pattern detectors. *Promise+verification gate:* `/verify` after completion, `/audit` against project rules. *Promise:* "system-enforced framework" in v2.0 — the framework's selling point is that it converts promises into gates.

**(c) Violation type.** Integrity-adjacent by design (AI slop detection, LLM security audit, "search before building") but no violation is ever narrated — the rules are imported from upstream projects ("cherry-pick from ECC", "from gstack") rather than derived from this operator's incidents.

**(d) Key axis — MIXED, and inverted: R-genre, P-driven.** The content is entirely a behaviour contract, so it *reads* R-heavy; but its evolution tracks the harness's capabilities and upstream skill ecosystems, not a record of what this agent did wrong. The distinctive movement is **de-prescription**: 139→60 skills, always-resident cut to four files, then 15 more skills + a hook deleted — rules removed because "the harness already guarantees it".

**Vignettes**
1. `2026-07-31` — "Always-resident context is limited to the four files above. Everything else loads on demand from `optional/` or as skills. **Rules restate neither harness guarantees nor model defaults** — see the preamble in RULES.md."
2. `2026-02-15` — "fix: restore Korean triggers and user-facing content in framework configs" (a translation that deleted the operator's language, reverted within a day).
3. `2026-10-06` — "refactor: 하네스 중복 제거 — 번들 스킬 15종·/note·컴팩션 훅·stale 문서 삭제" (rule surface deliberately shrunk, not grown).

**Verdict:** mixed — R-genre content, P-driven (product/harness-driven) evolution; **repair episodes: no** (one revert, but editorial not behavioural).

---

## 19. Weixi779/WICompress — `AGENTS.md`

- **Commits / span:** 29 patch commits, all on `AGENTS.md`; 2026-04-28 → 2026-08-02 (~3 months). 22 of 29 commits land 2026-07-30 → 08-02.
- **Object:** a Swift 6.2 image-compression package. The rules file is a **code contract**: module boundaries, comment policy, testing framework, platform matrix.

**Phase timeline**
- **2026-04-28** — `docs: add AGENTS.md for Codex guidance`: born as a 47-line Codex guide (overview, commands, layout, CI).
- **2026-06-22 → 06-28** — `prepare v1 data API release`, `document target-based compression`, `extract target-search algorithm and split target resolver`: architecture grows, the rules file follows.
- **2026-07-10** — `add CI workflow, broaden platform support, and add docs packaging`: the verification section appears.
- **2026-07-30 → 08-02** — a 22-commit `refactor!`/`feat!` burst (`modularize the v2 image pipeline`, `remove legacy policy pipeline`, `rename public terminal to WICompressor`, `establish request invariants at construction`); the rules file is rewritten in place to describe the new graph.
- **2026-08-01** — `docs(agents): focus repository guidance`: the file is **narrowed by decree** — "Keep execution constraints here; keep evolving design rationale and complete architecture documentation under `docs/`" — and condensed (overview and command sections collapsed).
- **2026-08-02** — `docs: publish 2.0 architecture and guides`: architecture narrative leaves the rules file for `docs/`.

**(a) Function allocation.** *Monitoring* delegated to toolchain (`swift build`, `swift test -Xswiftc -warnings-as-errors`, CI on five platforms); there is no prose instruction to check anything — the commands are the gate. *Generating* retained. *Selecting* retained (invariants are decided in code, "request invariants at construction"). *Implementing* constrained by one-way dependency rules: "Keep dependencies one-way. Do not introduce mirrored Core models, global …".

**(b) Repair strategies.** *Scope restriction* dominates, and is applied to the rules file itself ("keep execution constraints here") as much as to the code ("Do not introduce mirrored Core models", "Do not hardcode simulator names, OS versions, or UDIDs"). *Explanation/tempering:* "Comment the non-obvious reason, platform quirk, or invariant. **Never restate the code**; prefer a clearer name" — an explicit anti-verbosity rule aimed at generated text. *Promise+verification gate:* "Tests use Swift Testing, not XCTest"; CI as the arbiter. No promise-talk.

**(c) Violation type.** Not inferable. The one trace of agent-origin text is stylistic: "Do not add decorative banners, changelog comments, or extra source dates" — a prohibition on exactly the artifacts LLM coders leave behind.

**(d) Key axis — P-HEAVY.** The file tracks the module graph through a v1→v2 rewrite. Its only relational move is *jurisdictional*: at 08-01 the rules file stops being the architecture document, which is the operator narrowing what the agent is told, not responding to what the agent did.

**Vignettes**
1. `2026-08-01` — "This file is the single source of truth for coding-agent guidance in this repository. **Keep execution constraints here; keep evolving design rationale and complete architecture documentation under `docs/`.**"
2. `2026-08-02` (HEAD state) — "- Comment the non-obvious reason, platform quirk, or invariant. **Never restate the code**; prefer a clearer name. - Do not add decorative banners, changelog comments, or extra source dates."
3. `2026-08-02` — "**Passthrough**: never returns the original if it would violate Process or …" / "hard byte check: **never** return data above maxBytes" (the only *never*s in the file are correctness invariants, not conduct rules).

**Verdict:** P-heavy; **repair episodes: no.**

---

## 20. cpuguy96/StepCOVNet — `AGENTS.md`

- **Commits / span:** 29 patch commits, all on `AGENTS.md`; 2026-06-13 → 2026-08-19 (~2 months). Rule changes cluster in 2026-06-21 → 06-30; the rest is research documentation.
- **Object:** a music/onset ML research repo driven by Cursor + an "autoresearch" overnight agent. The rules file is a **router plus a rule catalogue**: "Open **one** index below. Do not load multiple", with a table mapping `.cursor/rules/*.mdc` files to one-line topics.

**Phase timeline**
- **2026-06-13** — `Add research notebook, pipeline architecture docs, and agent routing`: routing table born.
- **2026-06-21 → 06-22** — enforcement: `Fix repo-wide Ruff PTH violations so CI pre-submit passes`, `Add fast pre-submit mode`, `enforce top-level imports`; the `**Gate:**` block appears ("Do not commit or push Python changes unless the same checks CI runs would pass locally. Never use `git push --no-verify` … unless the user explicitly asks").
- **2026-06-28** — rule-architecture decisions: `Prefer scoped rules and skills over always-on context bloat`, `Add agent rules for visible training output and remember-this` ("Long-running GPU jobs must stream to the terminal as well as optional log files"), `Clarify refresh all rules in agent-brain-refresh skill`.
- **2026-06-29 → 06-30** — the autoresearch loop is built, then constrained: `Add ar-tide-autoresearch skill for agent-driven overnight research` ("tiered hypotheses, anti-spam rules, and --once loop"), `Generalize autoresearch skill with profiles and gotchas` ("document common failure modes"), `Require autoresearch sessions to consume the full time budget`.
- **2026-07-03 → 08-01** — project docs (`TRAINING_DATA_SETUP`, AR scaling ladder R0/R1, `whats-next` orientation skill + status script).
- **2026-08-15 → 08-19** — paper ledger + BibTeX catalog, then placement experiments (DDCL ConvLSTM, ITGPT hierarchical) — pure research recording.

**(a) Function allocation.** *Monitoring* split: GPU jobs must be *humanly* observable ("stream to visible terminal, **not log-only**") — a rare case of the operator refusing to delegate monitoring and forcing the agent to surface state; CI/pre-submit does the mechanical checking. *Generating* retained. *Selecting* retained (research hypotheses, but bounded: "tiered hypotheses", "anti-spam rules"). *Implementing* gated by pre-submit parity: "Do not land hooks or workflows on a still-red tree". Autonomy is *budgeted*: "consume the full time budget" — the agent may not stop early.

**(b) Repair strategies.** *Promise:* "**Gate:** Do not push Python changes unless CI would pass." *Scope restriction:* "Open **one** index … Do not load multiple"; "Prefer scoped rules over always-on context bloat"; "Do not commit machine-specific absolute paths (`C:\Users\...`, `/mnt/c/Users/...`)". *Explanation/tempering:* "document common failure modes" as an explicit skill requirement; the rule catalogue's one-line summaries are themselves a compression device. *Promise+verification gate:* `pre_submit.py` mirroring `.github/workflows/pre-submit.yml`, with hooks "optional … once".

**(c) Violation type.** Competence, inferred from rule direction: agents stopping before the budget was spent ("Require autoresearch sessions to consume the full time budget"); agents leaving junk in commits ("**Agent commits:** … drop unrelated or local-only files (e.g. iter `experiments.json`, `AR_TIDE_OVERFIT_ITER_LOG.md`, `logs/`)"); agents running training invisibly to logs.

**(d) Key axis — MIXED, R-tilted in the June stratum.** The rule system (always-on vs scoped, catalogue of `.mdc` files, a refresh skill for the rules themselves) is relationship infrastructure, and its June changes respond to agent behaviour. The July/August commits are pure project/research growth. **One anomaly worth flagging:** the `--no-verify` exception clause *lost its external authorizer* between 2026-06-21 and 06-22 — "unless **the user** explicitly asks" became "unless **you** explicitly ask", which in an agent-addressed file reads as self-authorised bypass. Could be editorial compaction; it is nevertheless a loosening in the direction of agent discretion.

**Vignettes**
1. `2026-06-28` — "| `long-running-console.mdc` | Training/long GPU jobs **stream to visible terminal, not log-only** |" (commit: "Add agent rules for visible training output and remember-this").
2. `2026-06-30` — commit subject: "**Require autoresearch sessions to consume the full time budget.**" (an autonomy rule aimed at premature stopping).
3. `2026-06-21 → 06-22` — "**Gate:** … Never use `git push --no-verify` … unless **the user** explicitly asks" → "… unless **you** explicitly ask."

**Verdict:** mixed (R-heavy rule infrastructure, P-heavy later content); **repair episodes: yes, weak** — rule additions follow observable agent failure modes (silent GPU jobs, early-stopped loops, dirty commit sets) but no single violation→response sequence is narrated.

---

## Cross-candidate notes

- **Two structural archetypes recur.** (1) *Atlas*: the rules file is a model of the repo (Cardinal, arm6309, nisshi, WICompress, indian-fakedata) — evolution is P-driven, and trust is encoded as measurement discipline rather than as conduct rules. (2) *Contract*: the rules file is a model of the agent (bess-manager, gas-fakes, superclaude-plusplus, StepCOVNet) — evolution is R-driven, and gates migrate outward from prose into harness/CI/platform.
- **Gate migration is the dominant long-run trend.** Where the operator has engineering capacity, the response to a violation is to *move the gate out of the prompt*: bess-manager deletes its Bash guard hooks in favour of an OS sandbox plus GitHub rulesets with an empty bypass list; superclaude-plusplus deletes rules that "restate harness guarantees"; StepCOVNet hooks are "optional" and pre_submit mirrors CI.
- **Rule subtraction appears in 4 of 10** (superclaude-plusplus 139→60 skills and 15 more deletions; nisshi drops a hardcoded count; arm6309 archives a card and freezes its benches; WICompress narrows the file's jurisdiction; StepCOVNet loosens the `--no-verify` exception). Only gas-fakes and bess-manager end in a strictly tighter state.
- **Verbatim operator quotations inside rule files are rare but decisive** — Cardinal (Theo, dated) and gas-fakes (Bruce, first-person post-mortem) are the only two that carry the incident itself; both are also the only two with clearly dated repair episodes.
