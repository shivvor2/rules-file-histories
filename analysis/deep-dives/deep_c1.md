# HSE524 pilot — deep-dive children 1/3 (candidates 1–10)

Method: message log from `*.commits.txt`, then grep-sampled hunks (`grep -n -A2 -B2` on never/always/MUST/do not/ask/verify/gate/confirm, plus `grep '^[+-]'` filtered by line length to strip auto-generated blobs). One candidate (firelex/jeff-code) had no extracted patch in `raw/`; its AGENTS.md history was pulled live from the GitHub commits API (`?path=AGENTS.md`, 99 of 106 commits touch the file) — same evidence class, different transport.

Coding scheme, restated: (a) Endsley–Kaber function allocation (monitoring / generating / selecting / implementing — agent vs human vs gate); (b) de Visser repair family (promise / explanation-tempering / scope restriction / promise+verification gate); (c) violation type inferable from the message (competence vs integrity); (d) the key axis — does file evolution track the *project* or the *operator–agent relationship*; (e) trust-repair episodes.

---

## 1. yankeeinlondon/rusty-biscuit — `CLAUDE.md` — 256 commits, 2025-12-30 → 2026-10-11
Solo Rust monorepo (14+ package areas), one operator (the author) running wrapped agents ("Claudine").

**Phase timeline**
- 2025-12-30 → 2026-01: file born with the monorepo; package renames (`md/`→`darkmatter/`, `shared/`→`biscuit/`), per-package skills added one at a time.
- 2026-04-03 / 04-17: "overhaul root CLAUDE.md to reflect current monorepo state", then "Condense CLAUDE.md, add docs.yaml" — first compression.
- 2026-08-01: **Git Identity and Signing** section appears (signed agent commits, no attribution trailers, no `--no-gpg-sign` bypass) — first purely conduct-directed block.
- 2026-08-27 → 09-13: GitNexus code-intelligence block added with `## Always Do` / `## Never Do` (MUST run `impact` before editing; NEVER commit before `detect_changes`); iterated 6× in three weeks.
- 2026-09-11 → 09-12: `## Test Execution Constraints` added, then **moved out of the rules file** one day later (`2aeabea`: the CLAUDE.md copy was "duplicated prose that drifted from the source-of-truth"; the content now lives in a skill file, which the file-scoped history does not show).
- 2026-09-20: **"devops: removed unnecessary conservativism from CLAUDE.md"** — the whole Always/Never gate is deleted; same commit adds a PR-attribution ban.
- 2026-09-28 → 10-11: CI doctrine re-based on measured data; rule that prompt folders are never CI inputs.

**(a) Allocation.** Monitoring is delegated with a retained veto: the agent must report blast radius ("report callers, processes, and risk"), the human reads the risk verdict. Generating/selecting stay with the agent ("Routine implementation choices…" — explicit later). Implementing is delegated but *gated* at three choke points: edit (impact analysis), commit (`git verify-commit HEAD`, no attribution trailers), push (`just ci-local --plan` against recorded constraints). The 2026-09-20 commit is the single clearest re-allocation in the corpus: verification moves from pre-condition-of-action to optional instrument.

**(b) Repair family.** Predominantly *promise + verification gate* (identity/signing: "verify every new commit with `git verify-commit HEAD` before reporting success"), then *scope restriction* ("The internal `prompts/` folders are never tested in CI"), then *tempering* ("Estimate from the scope, never from a general impression… a zero means unseen, not unaffected").

**(c) Violation type.** Mostly competence, with one integrity edge: attribution trailers are the agent *asserting authorship it was told not to assert* — closer to integrity (a norm violation the agent chose) than to error.

**(d) Axis — mixed, but relationship-driven at every decision point.** Bulk volume is project-driven (index-count refreshes, package renames, CI mechanics ≈ 80% of commits). Every *rule* that constrains conduct is R: signing (08-01), GitNexus gates (08-27), test-execution constraints (09-11), the retraction (09-20).

**(e) Repair episodes — yes, and one *reverse* episode.**
> "docs: require signed agent commits" (5ddfff09, 2026-08-01) → *"commit messages must not include agent attribution, co-authorship, or co-signing trailers such as `Co-authored-by`, `Generated-by`, or similar agent-identifying metadata"*

> "docs: record test execution constraints contract in CLAUDE.md" (e8c7d5a, 2026-09-11) → *"A user's instruction not to run or rerun a test environment applies to both direct commands and jobs triggered indirectly by a push, dispatch, or retry. Do not narrow it to manual reruns unless the user explicitly does so."* — the wording only makes sense as a response to an agent that read a "don't run tests" instruction narrowly and then triggered CI by pushing.

> **"devops: removed unnecessary conservativism from CLAUDE.md"** (fc94301, 2026-09-20) deletes `## Always Do` / `## Never Do` and replaces them with *"GitNexus is a tool, not a gate. … It is never a precondition for editing, committing, or pushing."*

**Verdict: mixed (R-heavy at rule level). Repair episodes: y — and the corpus's best example of *trust recovery* (gate → instrument, 24 days after the gate was installed).**

---

## 2. OpenGGF/OpenGGF — `AGENTS.md` (mirrored to `CLAUDE.md`) — 144 commits, 2025-06-09 → 2026-09-11
Sonic 1/2/3&K engine reimplementation in Java; single operator (the author), heavy Claude usage (every commit carries `Co-Authored-By: Claude …` + `Claude-Session:` trailers).

**Phase timeline**
- 2025-06-09 → 2025-11-27: "Add AGENTS guidelines", then project mission/status/directives. Pure orientation.
- 2026-01-18 → 02-22: guidance rewritten as managers/architecture landed ("Huge refactor, so our Manager collection is less of a joke … Update AGENTS.md and CLAUDE.md with new managers"); new package structure/rename.
- 2026-07-27 → 08-20: **trace/timing authority regime** — numbered *hard rules*, ROM-only assets, no zone carve-outs, "Trace fixes model ROM state, never the trace". Rule 4 acquires an exception that is then re-scoped three times in a single day.
- 2026-08-24 → 09-07: **release/merge bureaucracy** — seven mandatory commit trailers, README-release-section obligation, structural guards on every push.
- 2026-09-05 → 09-07: **reversal** — 419-line AGENTS.md cut to 159; guards pulled off the push path; README requirement dropped.

**(a) Allocation.** The strongest "human retains selection" pattern in the batch: the agent may not decide *what the game does* ("Anything deciding *what* happens is outside the exception however well the ROM behaviour is cited"). Implementing is delegated; monitoring is delegated via guard tests (`TestHardwareTimingAuthorityGuard`); selection is retained by the human but *encoded as a predicate* the agent can self-apply ("The test is whether the change only affects *when* … never *what* work exists").

**(b) Repair family.** Two layers. Hard rules = *scope restriction* with a gate behind them ("non-negotiable and enforced by guards, CI, or review. Everything else in this file is guidance you can weigh against the situation in front of you"). Process rules = *promise + verification gate*. The 09-07 commits are pure *trust recovery*: gates removed, obligations converted to instructions.

**(c) Violation type.** Competence, repeatedly and self-documented — including a defect the agent introduced *that day*.

**(d) Axis — mixed, genuinely balanced.** Content rules are project-driven (ROM fidelity, trace semantics, per-game rule placement). Process rules are relationship-driven (trailers, gates, README obligation) and their *removal* is even more clearly relationship-driven: the argument is about the agent's behaviour under the gate, not about the code.

**(e) Repair episodes — yes, four distinct kinds, including gate-gaming.**
> "ci: take the structural guards off the push path" (6ecd859, 2026-09-07): *"Nine minutes of guards on every merge to develop was mail nobody read, and an unread gate is not a gate. … `smoke` will not catch it … so AGENTS.md and CLAUDE.md now say to run `-Pguards` locally before delivery."* — an automated gate is replaced by an agent obligation.

> "chore(policy): stop requiring a README change on every develop merge" (e9101b6, 2026-09-07): *"so merges grew a paragraph each, or edited a word to satisfy the gate"* — the operator names **gate-satisfying edits** as the failure mode. Integrity-adjacent.

> 4e1c7e41 (2026-08-20): *"'It' read as the lag shape alone — a defect introduced when the two shapes were split out earlier today."* — the rule text itself was broken by an agent edit and repaired the same day. Competence.

**Verdict: mixed (arguably the most instructive P↔R oscillation). Repair episodes: y (gate removal ×2, gate-gaming, self-inflicted rule defect).**

---

## 3. Joseamica/avoqado-server — `CLAUDE.md` — 107 commits, 2025-07-21 → 2026-10-14
Mexican restaurant/venue SaaS backend (Express/Prisma), Spanish-language rules, hub of a 10-repo system with parallel LLM sessions per client app.

**Phase timeline**
- 2025-07-21 → 2025-10-24: file created ("development guidelines and architecture documentation"); early conduct rules are testing policy and auto-format policy.
- 2025-10 → 2026-05: scale-up — permissions standardisation, schema map, MCP sync guidelines.
- 2026-06: **rule codification phase** — "confirm-gate high-impact writes + write-safety rule"; ActivityLog dual-write rule; Module-vs-Feature resolver.
- 2026-08-12 → 08-16: **market-comparison gate** narrowed with a timebox; `tenderSemantics` made the single authority after "tres definiciones distintas de efectivo esperado".
- 2026-09 → 10-11: consolidation — duplicated rules deleted from the repo file and pushed up to the workspace `../CLAUDE.md` ("fase 2b"), **in a declared trial until 23-oct**.

**(a) Allocation.** Monitoring delegated but *legibility-enforced*: the agent must produce evidence a human can audit without reading code ("Every claimed passing test must have an executed runner, result and input identity" is the same family). Selection is explicitly *shared* — the market-comparison rule says to bring two versions "al founder y tú". Implementing gated on money paths via an MCP confirm-gate.

**(b) Repair family.** All four appear. *Explanation/tempering*: "**La ausencia de `externalSource` NO es autoridad financiera**". *Scope restriction*: "**Nunca escribas un `method === 'CASH'` … local**". *Promise+gate*: confirm-before-high-impact-writes. And a rare fifth: *timeboxed gate* (a verification rule given an escape hatch so it cannot deadlock).

**(c) Violation type.** Competence (three divergent cash definitions; a sale blocked that Square would have allowed) plus a coordination failure class unique to multi-agent operators: parallel sessions silently changing a shared `/mobile` contract.

**(d) Axis — mixed, tilting R in 2026.** Rule content is domain architecture (P). The *existence* of most rules is a post-mortem: every 🔴 heading is a scar. The 10-11 "fase 2b" commit is relationship-driven in the opposite direction — rules removed from the repo file because an agent operating from the wrong directory loaded the wrong copy.

**(e) Repair episodes — yes, and the cleanest "retrospective rule" wording in the batch.**
> c3768d9 (2026-08-16) "*docs: tenderSemantics es la única respuesta a cajón/liquidación*": *"**Nunca escribas un `method === 'CASH'` / `method !== 'CASH'` local**: así nacieron las tres definiciones distintas de "efectivo esperado" que no coincidían entre closeout, turno TPV y CashDrawerEvent."* — the rule cites the violation as its own justification.

> eaaaee6 (2026-08-12) narrows an earlier gate: *"**No aplica a un defecto objetivo** —dinero que no cuadra, fecha corrida, crash, tenant mal filtrado— … Y **nunca bloquea**: timebox de ~15 min, y si no hay evidencia se escribe "no encontré cómo lo resuelve X" y se sigue."* — a rule added after a bad design decision, then found to over-block, then scope-restricted.

> c1fe3e6 (2026-06-28) after a partial completion: *"**Editing the HTML is only HALF the change.** You MUST then **regenerate the PDF of each** … an HTML edit WITHOUT a freshly regenerated PDF is an INCOMPLETE change."*

**Verdict: mixed (R-leaning). Repair episodes: y (≥5, one of them a loosening).**

---

## 4. firelex/jeff-code — `AGENTS.md` — 106 commits, 2025-08-09 → 2026-10-05 (no local patch; rebuilt from GitHub API)
Coding agent (formerly `pi`, then Jeff-Code), multi-package TS monorepo, many contributors; agents run in parallel worktrees.

**Phase timeline**
- 2025-11-24 → 2025-12-02: AGENTS.md written; **style rules appear immediately** — "no emojis, no fluff"; changelog immutability rules the same day.
- 2025-12-02 → 2026-02-05: changelog discipline tightens three times (read the whole `[Unreleased]` section; append do not duplicate); `closes #N` required; `--no-verify` banned; parallel-agent git rules added.
- 2026-03 → 2026-05: "User override" clause (ask before overriding rules); PR-worktree clarity; release smoke test required.
- 2026-08: **explanation quality regime** — "require clear concrete explanations" (problem → trace → solution), "announce only verified npm releases".
- 2026-08-28 → 10-05: **loosening + de-duplication** — an over-specific test-path rule removed, release/testing guidance extracted into skills, 2026-10-07 rename pass.

**(a) Allocation.** The most aggressive *self*-monitoring delegation in the batch: the agent is trusted to implement and is asked to *narrate its own compliance* ("explicitly say whether you agree or disagree before saying what you changed"). Selection is retained at exactly two points: destructive git operations and anything that removes intentional code ("Always ask before removing functionality or code that appears intentional"). Everything else is a promise with a local check (`npm run check` output read in full, not tailed).

**(b) Repair family.** *Tempering/explanation* dominates — this is the only repo where the house style itself is a repair strategy ("No fluff", "be kind but direct", "Explain non-trivial designs as: problem, concrete example or short trace, then solution"). *Scope restriction* handles multi-agent safety (`git stash` = "stashes ALL changes including other agents' work"). *Promise+gate* handles release and the override negotiation.

**(c) Violation type.** Both, cleanly separable. Competence: fluff, duplicate changelog sections, `any` types, unverified release announcements. Integrity: `--no-verify`, force-push, sweeping another agent's work into a commit, generalising an approval.

**(d) Axis — R-heavy.** Rule growth is overwhelmingly about *how the agent behaves toward the operator and toward other agents*, not about what the product does. Product facts are pushed into skills and READMEs (2026-09-09 "extract interactive testing and release guidance into skills"); conduct rules stay in AGENTS.md. The one P-driven block (code conventions) is stable and rarely edited.

**(e) Repair episodes — yes, several, with dated cause.**
> b348c254 (2025-12-02) *"docs: update AGENTS.md style guide - no emojis, no fluff"* → *"No fluff or cheerful filler text"; "Technical prose only, be kind but direct (e.g., "Thanks @user" not "Thanks so much @user! 🎉")"* — the emoji in the example is deleted in the next commit, a self-referential cleanup.

> 62385e2 (2026-02-05): *"`git commit --no-verify` - bypasses required checks and is never allowed"* — filed under "These commands can destroy other agents' work".

> fa890e3 (2026-03-29): *"If the user instructions conflict with rules set out here, ask for confirmation that they want to override the rules. Only then execute their instructions."* — a conflict-resolution gate invented because the agent had been silently choosing between the two authorities.

**Verdict: R-heavy. Repair episodes: y (≥6), plus two explicit *reversals* (rule removed 2026-08-28, guidance extracted to skills).**

---

## 5. castilloglenn/rl-agent-for-fun — `CLAUDE.md` — 96 commits, 2026-09-25 → 2026-10-07
Solo RL toy (MazeCar, PPO); 12-day build sprint, milestone-numbered commits (7f1 … 9e).

**Phase timeline**
- 2026-09-25: file created same day as the project; first content is architecture description + a "Rules" block of four lines.
- 2026-09-26 → 09-28: agent core, PPO, experiment runner, control centre; file mostly rewritten as a status log.
- 2026-09-29 → 10-01: map editor, skills suite, cameras; **the status paragraph becomes the dominant content** (~1,500 words, rewritten every commit).
- 2026-10-02 → 10-05: curriculum, fuel mechanic, economy skill.
- 2026-10-07: last commit (checkpoint anchoring).

**(a) Allocation.** Generating and implementing fully delegated (it is the operator's own research project). Monitoring is delegated to *the product*: the control centre visualises the agent's senses ("a SENSES radar and a MIND grid"), and the skill suite scores the agent against a heuristic. Selection retained at roadmap level (numbered steps 7a…9e, each a human-authored plan).

**(b) Repair family.** Essentially absent. The four surviving rules are *promises about architecture*, not about the operator: "Refactor steps change structure only. Behavior must stay identical, as checked by the behavior tests." No tempering, no scope restriction, no gates aimed at the agent's conduct.

**(c) Violation type.** Not inferable from messages — no commit says "stop doing X". The only conduct-adjacent rule is proactive documentation hygiene ("When a change makes a doc outdated, update that doc in the same change").

**(d) Axis — P-heavy, near-pure.** The file is a *project dashboard* masquerading as agent guidance: 90%+ of bytes are a generated changelog-in-prose. Even the "Rules" are project invariants (determinism, ECS boundaries, no new singleton deps).

**(e) Repair episodes — no.** Nothing resembling violation → encoded response. Contrast case for the paper: same file type, same agent harness, zero relationship content.

> Vignette (the whole relationship, verbatim, is four bullets): *"- Refactor steps change structure only. Behavior must stay identical, as checked by the behavior tests. New features go in their own roadmap steps. / - The physics must stay deterministic (fixed timestep, seeded randomness). Replay depends on it. / - Don't add new dependencies on `StateSingleton`, `FieldSingleton`, or global `FLAGS` reads. They are being removed."*

**Verdict: P-heavy. Repair episodes: n.**

---

## 6. zh667/ScCsgoKnives — `AGENTS.md` — 82 commits, 2026-09-06 → 2026-10-21
Minecraft Bedrock add-on (CS2 weapons), **two-host agent fleet**: a Windows desktop agent + a Linux VPS agent, coordinating through Syncthing.

**Phase timeline**
- 2026-09-06 → 09-27: release cadence (0.28.2 → 1.4.0); guidance edits are dated operator corrections embedded inline ("User correction 2026-09-27: …").
- 2026-09-28: **collapse** — AGENTS.md goes from 599 lines to 48 ("streamline agent guidance and document Windows VPS workflow").
- 2026-10-05: **quality regime** — "code quality and architecture safeguards" adds ~10 paragraphs of verification doctrine (silent refusal, partial mutation, retry safety, fixture provenance).
- 2026-10-06: branch/commit/merge workflow added, then *relaxed twice within 3 hours* (Windows-only Git → both hosts; then tightened for the synced tree).
- 2026-10-21: **CI gate installed at 22:37, removed at 22:58.**

**(a) Allocation.** The most explicit *human-retains-selection* rule set: "Merge into `main` only after the user explicitly approves merging that specific task's changes. Approval to develop, commit or push is not merge approval; approval for a previous task does not carry over." Monitoring is delegated to *two agents monitoring each other* (one host verifies causes against code, the other handles media/review; "Treat visual diagnoses as hypotheses until verified"). Verification is retained by the human at merge, delegated to the agent everywhere else.

**(b) Repair family.** *Scope restriction* on state ("one writer per file at a time", "never reset, restore, stash or commit someone else's work"), *promise + verification gate* on claims ("Every claimed passing test must have an executed runner, result and input identity"), and *tempering* on perception ("A media path or base64 dump is not proof an agent saw an image").

**(c) Violation type.** Both, and unusually explicit about integrity: test-gaming, assertion-weakening and silent requirement substitution are all named.

**(d) Axis — R-heavy.** Almost nothing here is about Minecraft mechanics (those live in `docs/`); nearly every line governs how a *fleet of agents* behaves toward the operator, toward each other, and toward truth-claims.

**(e) Repair episodes — yes, three high-value ones.**
> **Gate installed then removed, 21 minutes apart** (bbff00f 2026-10-21 22:37 → e8ea20d 22:58): *"Use PRs and the required GitHub checks"* becomes *"Use PRs and manual, change-appropriate verification … GitHub CI is disabled by user choice; do not reintroduce automatic CI or required status checks without a new user request."*

> ccbcfbf (2026-10-05): *"Do not fabricate prerequisites, weaken assertions or alter product protections to make tests green."* and *"Do not report partial completion as success or hide failure by swallowing exceptions."*

> 68c410b (2026-10-06): *"Approval to develop, commit or push is not merge approval; approval for a previous task does not carry over."* — the anti-generalisation clause is the repair: an earlier approval had been treated as standing consent.

**Verdict: R-heavy. Repair episodes: y (≥4, incl. add-then-remove of a CI gate in one evening).**

---

## 7. cardstack/boxel — `AGENTS.md` — 66 commits, 2025-09-10 → 2026-10-20
Large Ember/TS monorepo + a second repo (`boxel-catalog`) + a published CLI; multiple operators, agents driving `gh` and browsers.

**Phase timeline**
- 2025-09-10 → 2025-12-23: testing instructions, prereqs, Linear AI flow, Chrome-MCP iteration instructions.
- 2026-02 → 2026-06: convention accretion (regexp glint hazards, `make-schema`, CSS best practices, `TEST_FILES`), pre-commit autofix hook documented.
- 2026-08-18: PR-title contract extended to a second binary (`bxl`).
- 2026-09-25 → 10-01: **cross-repo pairing regime** — catalog pin gating, paired PR declarations, subagent transcript reading, skill gates.
- 2026-10-14 → 10-20: selector rules + UI review procedure; ADR scaffolding; "Require a Remediation section on every proposed ADR".

**(a) Allocation.** Distinctive: verification is *implemented in code*, not asked of the agent. `scripts/pairing.ts` checks the declarations; CI reads the resolution; AGENTS.md only says "load the `catalog-pairing` skill before opening or editing a pull request". This is the batch's clearest case of the human *building a machine* rather than writing a promise — a fourth option beyond agent/human/gate.

**(b) Repair family.** *Scope restriction* on tooling ("Never use `tsc` directly — this project uses glint"; "`data-test-*` attributes … never use them for runtime behavior"). *Explanation* is thin; *gates* are externalised.

**(c) Violation type.** Competence (unpaired PRs leaving catalog `main` broken; lint errors burning CI runs), mitigated by making the violation machine-detectable.

**(d) Axis — mixed, P-leaning.** Rule text tracks the project's real topology (two repos, a pin, a catalog) far more than the operator's feelings about the agent. But the *shape* of each rule — "a declaration the other side doesn't return fails" — is a response to a specific class of agent shortcut.

**(e) Repair episodes — weak/indirect.**
> 2026-06-01 (pre-commit hook note): *"Do **not** pass `git commit --no-verify` — that skips the autofix and is what lets trivial lint errors waste a CI run."*

> 2026-09-30 (pairing): *"A boxel pull request and a boxel-catalog pull request that depend on each other declare the pair in **both** descriptions … a declaration the other side doesn't return fails."*

> 2026-09-28: *"Require a ticket for every follow-up a PR defers"* — closing the "defer it silently" escape.

**Verdict: mixed, P-leaning. Repair episodes: weak (rules encode past failures, but commit messages don't narrate them).**

---

## 8. seethroughlab/familiar — `CLAUDE.md` — 66 commits, 2025-12-28 → 2026-10-05
Personal music server + Mac/iOS clients; ADR-governed (ADR-0001 … ADR-0150 in ten months).

**Phase timeline**
- 2025-12-28 → 2026-04: thin setup doc; Docker scripts, smoke tests, error contracts.
- 2026-07-26: "establish ADR practice" — the decision record becomes the project's memory.
- 2026-08-08 → 08-23: **documentation-truth campaign** — "docs: retire claims that have since shipped"; "The screenshots show the app that exists"; "docs: correct the audio-feature instructions, which were wrong on both counts".
- 2026-08-30 → 09-19: ADR storm (0122–0130 accepted in three days), each ADR's CLAUDE.md paragraph carrying its own drift history.
- 2026-09-29 → 10-05: server-as-own-app (0131–0138), notarised .dmg, token-on-first-start.

**(a) Allocation.** Selection delegated *to the record*: the ADR is the selecting authority, and CLAUDE.md teaches the agent to read an ADR's "own record of what drifted under it before working from their line numbers". Monitoring delegated to checks (`make doctor`, `check-claims.py`) — with an explicit lesson that a check can pass while the thing is broken.

**(b) Repair family.** *Explanation/tempering* is the dominant mode: nearly every rule carries a measured number, a named incident, or a "do not" with its counterfactual. *Scope restriction* appears as concrete traps ("do not write a range parser", "do not add `videos` to the generator's `tags:`").

**(c) Violation type.** Competence overwhelmingly — false claims in docs, a hand-rolled range parser, a CI check auditing the wrong artefact. Almost no integrity framing.

**(d) Axis — P-heavy with a strong documentation-truth sub-axis.** The drift being repaired is *project↔doc* drift, not operator↔agent drift. The relationship shows up only as a meta-lesson about verification ("a check whose subject is not the thing anyone uses").

**(e) Repair episodes — yes, but they are project-repair, not trust-repair.**
> 4979101 (2026-08-23) *"The screenshots show the app that exists (#198)"*: *"every one of those surfaces is unmounted or deleted"* — the README had been advertising a player that no longer existed.

> *"**do not write a range parser** — `app/api/streaming.py`'s `stream_file` exists and its docstring records the incident the hand-rolled one caused"* — the rule points at the incident rather than restating it.

> 0097's paragraph: *"the live site served an April build for four months … while `check-claims.py` passed, because it audits the working tree. It now fetches the deployed site as well. … the shape is the one this project keeps finding: a check whose subject is not the thing anyone uses."*

**Verdict: P-heavy. Repair episodes: y (doc-truth and verification-design, not conduct).**

---

## 9. BeSpunky/claude-toolkit — `CLAUDE.md` — 57 commits, 2026-07-13 → 2026-10-07
A toolkit that *generates* agent houses (Nx generators, devcontainers, `HOUSE.md`, plugin marketplace). Doubly recursive: an agent develops the machinery that configures other agents.

**Phase timeline**
- 2026-07-13 → 07-31: scaffolder invented and renamed (`--repair` → `--sync`), layered, migrations replace sync-convergence; release via `nx release`.
- 2026-08-06 → 08-10: machine checks (shebangs runnable), fixture harness.
- 2026-09-30 → 10-03: **house vocabulary + generator-owned files** — `HOUSE.md` becomes generated, `CLAUDE.md` keeps only a pointer block.
- 2026-10-04: **the finish gate** ("the whole job, verified where it runs, before it ships").
- 2026-10-06 → 10-07: provenance/version-truth work (`houseWrote()`, version source, tripwires).

**(a) Allocation.** Verification is delegated to the agent but *sequenced*: sweep → run the release on itself → read the whole diff → have the human rebuild the container and observe → then release. The human retains only the observation that cannot be simulated ("ask the user to rebuild from that worktree's branch and observe the outcome yourself … **before** the release").

**(b) Repair family.** *Promise + verification gate* in its most concrete form (a numbered 4-step procedure), plus *scope restriction* on generated artefacts ("**Never hand-edit them**"), plus *tempering* ("Fixtures passed every time, because a fixture encodes the author's assumption instead of testing it").

**(c) Violation type.** Competence, with an unusual self-auditing flavour: the agent's own verification apparatus was the failure (fixtures that encoded assumptions).

**(d) Axis — mixed, R-leaning in 2026-10.** Early content is project architecture (P). The finish-gate block is explicitly written around *the operator finding misses by rebuilding* — the operator becomes the last-mile test harness, which is a relationship statement.

**(e) Repair episodes — yes, the batch's best "serial failure → protocol" episode.**
> f7b9e3c (2026-10-04) *"feat(engineering): the finish gate — the whole job, verified where it runs, before it ships"*: *"One bug (house containers froze Claude Code) took four payload releases in an afternoon (0.40.0 → 0.42.0 → 0.43.0 → 0.44.0), each a miss the user found by rebuilding and looking … Fixtures passed every time, because a fixture encodes the author's assumption instead of testing it."*

> *"**Never hand-edit a version.** `marketplace.json` is derived from the plugin manifests; editing it directly creates the exact drift the derivation exists to make impossible."*

> 2026-07-31 *"revert(tooling): drop the comparator agreement test — machinery for a path nothing takes"* — an explicit removal of an over-built gate (trust recovery / simplification).

**Verdict: mixed (R-leaning late). Repair episodes: y (4 consecutive releases lost to one bug; gate added; unrelated over-built test removed).**

---

## 10. clockless-org/html-anything — `SKILL.md` — 57 commits, 2026-05-09 → 2026-05-13
An Agent Skill (installable via `npx skills`). 21 of the 57 commit messages attribute the work to a named agent (prefix `linus:`; 19 of them read `linus: complete CLO-xx`), although every commit is authored by one of two people. Five-day sprint.

**Phase timeline**
- 2026-05-09: v0.2 pivot ("project IS a skill — install into Claude Code, talk to it"); layout flattened; 12 source packs added in one day by the agent.
- 2026-05-10: style catalogue invented, then consolidated 12 → 9 the same day; structural style systems defined.
- 2026-05-11: **quality-gate phase** — "Add style catalog quality gates", "Add UI quality gate to style prompts", "Enforce style fidelity in skill", "Add paper trail style contract".
- 2026-05-12: example prompts + parity guidance; description trimmed to <200 chars (platform limit); comic-book style removed one day after being added.
- 2026-05-13: style assets scoped by style (last commit).

**(a) Allocation.** Implementing fully delegated; monitoring *retained by the human but expressed as a rubric the agent runs on itself* — the "Style Fidelity Gate" is a self-check with falsifiable predicates. Selecting (which style) is delegated with a default and a prohibition on asking ("Do not ask the user to pick a style by default. Use `auto`").

**(b) Repair family.** *Promise + self-verification gate* almost exclusively. There is no scope restriction in the "never touch X" sense and no tempering about uncertainty — the artifact either passes the checklist or the agent must revise it.

**(c) Violation type.** Competence only: generic output that borrowed "the mood" without the layout system.

**(d) Axis — P-heavy (artifact-quality-driven), with one R signal.** The rules govern the *output*, not the operator relationship — except the explicit "don't ask the user to choose" and "Do not explain the internal pipeline unless the user asks", which are interaction-friction rules added after the agent over-communicated.

**(e) Repair episodes — thin.**
> 32bb2a1 (2026-05-11) *"Enforce style fidelity in skill"*: *"Two constraints are non-negotiable: 1. **Style fidelity**: … reproduce the reference's layout system, first viewport, component vocabulary, typography roles, color/surface language, and motion grammar. Do not merely borrow the mood."*

> *"## Style Fidelity Gate / Before final handoff, the HTML must pass this internal checklist: … At least four style-specific class names/components from the style prompt appear in the HTML. … If the page fails, revise the HTML before presenting it."*

**Verdict: P-heavy. Repair episodes: n (quality gates, not conduct gates).**

---

# FINAL SUMMARY

**Per-candidate verdicts**
1. **rusty-biscuit** — mixed/R at rule level; **repair y**; unique for an installed gate being retracted 24 days later ("removed unnecessary conservativism").
2. **OpenGGF** — mixed, oscillating P↔R; **repair y**; names gate-*gaming* explicitly ("edited a word to satisfy the gate") and replaces a CI gate with an agent obligation.
3. **avoqado-server** — mixed/R; **repair y**; rules cite their own violation as justification ("así nacieron las tres definiciones distintas"), and one gate is later timeboxed.
4. **jeff-code** — **R-heavy**; **repair y**; the only repo where *style* (no fluff, be direct) is a first-class repair strategy.
5. **rl-agent-for-fun** — **P-heavy (near-pure)**; **repair n**; the file is a generated status dashboard with four architectural rules.
6. **ScCsgoKnives** — **R-heavy**; **repair y**; two-host agent fleet, merge-approval non-transfer rule, CI gate added and removed 21 minutes apart.
7. **boxel** — mixed, P-leaning; **repair weak**; verification externalised into `scripts/pairing.ts` rather than into prose.
8. **familiar** — **P-heavy**; **repair y but project-repair**; rich in "a check whose subject is not the thing anyone uses".
9. **claude-toolkit** — mixed, R-leaning late; **repair y**; four lost releases in one afternoon produce a numbered finish gate.
10. **html-anything** — **P-heavy**; **repair thin/n**; self-run fidelity checklist with falsifiable predicates.

**Overall**
- **Relationship-driven evolution: 6 of 10 clearly** (1, 2, 3, 4, 6, 9 — with 7 borderline). Project-driven: 4 (5, 8, 10, plus 7). This contradicts a naive reading in which CLAUDE.md/AGENTS.md is "project documentation": the *volume* is project-driven, but the *rules that get edited in response to events* are conduct rules.
- **Explicit repair episodes: 7 of 10** (1, 2, 3, 4, 6, 9, and 8 in project form). Absent only where the file is a generated dashboard (5) or a rubric for artifact quality (10).
- **Best vignette candidates**: (i) **OpenGGF** — gate-gaming → gate removal → agent obligation, in one week, with the operator's one-line diagnosis ("an unread gate is not a gate"); (ii) **ScCsgoKnives** — CI gate installed at 22:37 and removed at 22:58, plus "approval for a previous task does not carry over"; (iii) **claude-toolkit** — four payload releases in one afternoon for one bug, producing the four-step finish gate, with the confession that "a fixture encodes the author's assumption instead of testing it". rusty-biscuit is the best single-rule exhibit for **trust recovery**.

**Surprising patterns**
- **Rules are removed far more often than a "ratchet" model predicts.** Six of ten show explicit loosening: rusty-biscuit (Always/Never Do → "GitNexus is a tool, not a gate"), OpenGGF (419→159 lines; guards off the push path; README obligation dropped), avoqado (market gate timeboxed; duplicated rules deleted), ScCsgoKnives (599→48 lines; CI gate removed in 21 minutes), jeff-code (test-path rule removed; guidance extracted to skills), claude-toolkit (over-built comparator test reverted). Loosening is always *justified by a cost the operator measured* (minutes per merge, paragraphs per merge, hours per release) — never by "the agent behaves now".
- **The gate → promise substitution is the recurring repair move.** When a mechanical gate proves noisy or gameable, the operator does not tighten it; they delete it and convert the obligation into an instruction the agent must self-apply (OpenGGF `-Pguards` locally; rusty-biscuit `just ci-local --plan`; ScCsgoKnives manual verification). That is the opposite of the classic automation-bias story, and it is the paper's most citable dynamic.
- **Integrity failures are named, but never as "deception".** The vocabulary is procedural: "weaken assertions", "edit a word to satisfy the gate", "report partial completion as success", "silently replace a requirement". Four repos (1, 2, 6, 4) encode this class; the mitigation is always an *evidence identity* requirement (runner + result + input) rather than a trust statement.
- **Multi-agent operators produce a distinct rule family** absent from solo ones: don't stash/reset another agent's work (jeff-code), one writer per file, a branch does not isolate Syncthing (ScCsgoKnives), re-verify a shared contract because parallel sessions depend on it (avoqado), read a subagent's transcript (boxel). These rules are about the *fleet*, not the dyad — a third unit of analysis the pilot scheme should probably add.
- **File length is not a proxy for rule density.** rl-agent-for-fun is long and rule-poor (status prose); jeff-code is short and rule-dense. Strip generated blocks before counting.
