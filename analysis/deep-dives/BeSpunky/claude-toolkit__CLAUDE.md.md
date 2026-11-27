## 09. BeSpunky/claude-toolkit — `CLAUDE.md` — 55 commits, 2026-07-13 → 2026-10-07

**Metadata.** Corpus rank 09 · 55 commits present in both supplied sources (the task label says 57) · 2026-07-13 → 2026-10-07 · triage class R · original top-30 · English · raw sources used: history.patch and commits.tsv.

**1. Introduction.** The project is a Claude Code plugin marketplace whose product is markdown skills, later joined by the executable `house` scaffolding engine and its Nx generators. Every commit is labeled Author 1 [78ed8a]; 53 of the 55 patches visibly carry a Claude co-author trailer, while the remaining two do not. `CLAUDE.md` maps development of the toolkit for Claude Code and also carries a generator-owned pointer that imports always-on house directives, separating those rules from on-demand mechanical documentation.

**2. Phase timeline.**
- **Initial development map — e1a7a00 (2026-07-13).** The file begins with marketplace architecture, skill-trigger design, generator-first editing, version parity, and a small command table; its main conduct rules concern trigger descriptions, progressive disclosure, and not hand-writing generator edits.
- **Consent and credential boundaries — 199c92f (2026-07-14), 5d6f24e (2026-07-23).** A SessionStart hook is limited to detecting and reporting toolkit drift, while npm authentication is assigned to the user in a private terminal rather than to Claude in chat.
- **Layering, migrations, and release gates — 2ace14b (2026-07-27), 5607eb3 (2026-07-29), 207f670 (2026-07-29).** The scaffolder becomes layer-aware and adoption-safe; convergence gives way to versioned migrations, a pre-write probe, ownership classes, a release-migration gate, and cleanup obligations.
- **Rules made effective and checks made non-vacuous — 374c907 (2026-07-30), d324b3b (2026-07-31), 550e372 (2026-07-31), 83764d7 (2026-07-31).** Always-on directives are moved behind an actual `@` import; missed releases become machine-checked; an unnecessary comparator test is removed; and an incorrect account of Nx versioning is corrected rather than erased.
- **Verification harnesses — 1d0fea7 (2026-08-06), f171c25 (2026-08-10).** Shebang executability moves from a mistaken hand sweep to CI and pre-push enforcement, and every migration acquires a same-commit fixture case after shipped defects and a potentially cross-worktree write.
- **Feature growth plus declared human control — 3036d3c (2026-10-01), cdc3aed (2026-10-03), 845057b (2026-10-03).** Layers, presets, tips, voice, brand checks, and generator fixtures expand the project substrate; the branch model becomes declared project data interpreted by one read-only planner; a user report narrows status branding to the glyph.
- **Finish and deletion gates — 163ef9c (2026-10-04), f7b9e3c (2026-10-04).** Provenance and dependency replace ownership guesses during migration deletion, then a four-release container failure produces a pre-release sweep, full-diff review, real-environment observation, and single-release finish gate.
- **Persistence and consumer-real verification — 7d3a8e8 (2026-10-06), 7c1f618 (2026-10-07), 4f97eef (2026-10-07), 9b2b086 (2026-10-07).** Tool state must be audited against rebuilds, migration fixtures must cover historical shapes, payload dogfooding expands to real consumers and every preset, and a real firebase-tools tripwire is required on version bumps.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is shared but increasingly machine-gated.** The agent must inspect actual output and environments rather than infer success: the finish rule requires it to `"read the WHOLE `git diff` the upgrade produced, not just the files you meant to change."` Release automation watches version and migration invariants, while the migration and shebang rules require executable evidence. Monitoring gates completion claims rather than merely advising caution.
- **Generating remains largely with the agent and generators, within declared seams.** The agent writes skills, generators, migrations, and plans, but the branch engine is explicitly `"read-only git by construction; it plans moves, never executes them"`. Generator ownership classes constrain where generated changes belong, so generation does not imply permission to reshape project state.
- **Selecting is retained by the human at consequential judgments.** The release checker `"detects and reports — it never bumps"` because `"patch vs minor is a judgment about what a change means to consumers."` Branch declarations likewise state that `"Nothing writes the file without a human decision"`. The agent may recommend a migration, release, or branch action, but may not silently choose its semantics.
- **Implementing is delegated only after scope and verification gates.** Hooks are barred from executing repairs: `"Detect, don't execute."` Credential implementation is withdrawn from Claude entirely: `"do NOT ask for it in chat or run this script yourself"`. Ordinary implementation remains with the agent, but release follows dogfooding and observation, migrations follow the probe, and owned files—not hand-edited generated artifacts—are the permitted targets.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise.** Forward commitments recur as class rules: `"Every migration gets a fixture case."` and `"DOGFOOD EVERY PAYLOAD RELEASE BEFORE IT SHIPS"` convert particular misses into obligations for later work.
- **Explanation.** Commits and rules repeatedly document why a check exists. The finish gate explains that `"a fixture encodes the author's assumption instead of testing it"`, while the directives-loading repair explains that Claude Code `"does not load a file merely linked from one."`
- **Tempering.** The Nx versioning correction narrows trust in the earlier diagnosis: `"The release system was not buggy; I misread it"`. The release checker also tempers automation by detecting and reporting without selecting a bump.
- **Scope restriction.** Hook execution is removed from automated discretion, npm tokens are removed from chat and agent execution, and migration deletion is bounded by provenance and dependency. The branch rule reserves model changes to human decisions.
- **Verification gate.** Examples include same-commit migration fixtures, shebang checks in CI and pre-push, full-diff dogfooding, container observation before release, historical-shape cases, and consumer dogfooding. The shebang rule further says exemptions must carry reasons and must not be added `"by loosening the rule"`.
- **Gate removal/loosening.** In 550e372 (2026-07-31), the comparator agreement gate is explicitly withdrawn as machinery for an unreachable prerelease path; the replacement is `"a cross-reference comment in both is the whole mitigation, deliberately"`. This is a reasoned reverse repair, not an unrecorded bypass. Separately, 9ef492b (2026-10-07) narrows the no-writes branch rule with a user-approved format-only exception, but no violation is narrated, so it is not counted as a repair episode.

**5. Violation types (Kim et al., 2004).** The narrated failures are predominantly **competence violations**: misunderstanding Nx's zero-major behavior in 83764d7, performing an incomplete manual sweep in 1d0fea7, missing migration and generator edge shapes, relying on fixtures that encode the author's assumptions, and leaving consumer state to disappear on rebuilds. The four-release container episode and missed plugin bumps also concern norms that could have been followed—verify before shipping and bump every changed plugin—but the messages do not narrate concealment, deliberate bypass, or a knowingly false success claim. Accordingly, they have an integrity-relevant process dimension, but no clear agent **integrity violation** is established; the transparent correction in 83764d7 is evidence against hiding the earlier error.

**6. Axis and driver.** **R-lean, with a substantial project-driven substrate.** Much of the text tracks the evolving marketplace, Nx engine, layers, commands, and tests, and those edits should not be forced into trust narratives. The conduct core nevertheless directly calibrates reliance: consent before hook execution, credential privacy, human selection of branch and semver decisions, ownership boundaries, non-vacuous checks, and evidence before release. Its strongest changes are relationship-driven responses to user-found misses, silent failures, incorrect explanations, and automation blind spots.

**7. Repair episodes.**
1. **E1: Toolkit drift is announced without autonomous repair**
   - Trigger: Toolkit updates left scaffolded projects behind without notice; the same commit narrates that repair previously rewrote consumer settings and could delete the hook itself. Narrated in 199c92f (2026-07-14).
   - Response: 199c92f (2026-07-14) — "feat(project-starter): a repair that announces itself when the toolkit moves"
   - Rule text: `"Detect, don't execute."` The hook `"relays a fact"` and never runs the repair; `"A stamp is a repo fact; an install is a machine fact."`
   - First-pass coding: scope restriction + verification gate + explanation · silent drift and destructive-rewrite design failure · relationship-driven · reason recorded yes · purpose stated yes.
2. **E2: npm credentials are withdrawn from agent reach**
   - Trigger: Publish authentication failure is the stated occasion; transcript disclosure is stated as a risk, not as an already-occurring leak. Narrated in 5d6f24e (2026-07-23).
   - Response: 5d6f24e (2026-07-23) — "feat(tools): add set-npm-token for unattended npm auth"
   - Rule text: `"The token stays private from Claude: do NOT ask for it in chat or run this script yourself"`; instead, `"tell the user to run the script in their own terminal"`.
   - First-pass coding: scope restriction + explanation · operational auth failure and credential-exposure risk · relationship-driven · reason recorded yes · purpose stated yes.
3. **E3: Convergence is replaced by a pre-write migration gate**
   - Trigger: Unbounded legacy healing did not scale, and review found command-injection, credential-overwrite, downgrade, and concurrent-stamp hazards around unattended syncs. Narrated in 5607eb3 (2026-07-29).
   - Response: 5607eb3 (2026-07-29) — "feat(project-starter)!: replace sync convergence with versioned Nx migrations"
   - Rule text: `"A one-way change is a MIGRATION, not healing code in a generator."`; `"A PROBE runs first — before anything is written"`; project state `"is created at baseline and thereafter evolved **only by a migration**"`.
   - First-pass coding: verification gate + scope restriction + explanation + promise · competence and unsafe-automation failures · project-driven mechanism with relationship-driven consumer protection · reason recorded yes · purpose stated yes.
4. **E4: The release gate gains its missing forward direction**
   - Trigger: The existing invariant caught a migration without a release but not a release without its migration; an audit also found residue, stale references, and omission damage. Narrated in 207f670 (2026-07-29).
   - Response: 207f670 (2026-07-29) — "docs(project-starter): a release ships its migrations, and a migration cleans up after itself"
   - Rule text: `"NO PAYLOAD RELEASE SHIPS WITHOUT ITS MIGRATIONS."`; a no-migration answer must be `"a **finding you reach deliberately, never a default you fall into**"`; `"A migration CLEANS UP AFTER ITSELF — writing the new state is only half of it."`
   - First-pass coding: verification gate + promise + scope restriction + explanation · incomplete migration and release-process failures · project-driven with relationship-driven accountability · reason recorded yes · purpose stated yes.
5. **E5: Non-negotiable rules are made actually visible**
   - Trigger: For four releases, directives called non-negotiable were absent from model context because they sat behind a markdown link. Narrated in 374c907 (2026-07-30).
   - Response: 374c907 (2026-07-30) — "feat(project-starter)!: make the house directives actually load, and layer-gate the house docs"
   - Rule text: `"Claude Code follows `@` imports but does not load merely-linked files"`; therefore `"which of the two a rule lands in decides whether it is ever actually in context."`
   - First-pass coding: verification gate + scope restriction + explanation · competence failure in rule delivery · relationship-driven · reason recorded yes · purpose stated yes.
6. **E6: Silent missed releases become machine-visible**
   - Trigger: The repository had shipped missed plugin bumps twice, leaving consumers on old marketplace versions with no visible failure. Narrated in d324b3b (2026-07-31).
   - Response: d324b3b (2026-07-31) — "feat(tooling): release plugins with nx release, and guard the invariant that fails silently"
   - Rule text: `"Release a plugin with `nx release` — never by hand."`; the checker `"detects and reports — it never bumps"` because `"patch vs minor is a judgment about what a change means to consumers."`
   - First-pass coding: verification gate + scope restriction + explanation · repeated release-process failure · relationship-driven trust calibration embedded in project tooling · reason recorded yes · purpose stated yes.
7. **E7: An unreachable comparator gate is removed**
   - Trigger: A test added one commit earlier guarded prerelease disagreement that the repository could not produce, while fragilely parsing and evaluating an actively changing shell script. Narrated in 550e372 (2026-07-31).
   - Response: 550e372 (2026-07-31) — "revert(tooling): drop the comparator agreement test — machinery for a path nothing takes"
   - Rule text: The removed text said `"and `agreement.test.cjs` pins the two to order versions identically"`; the replacement retains `"a cross-reference comment in both is the whole mitigation, deliberately"` and states the prerelease limitation.
   - First-pass coding: gate removal/loosening + explanation + tempering · overchecking and verification-design mistake · project-driven · reason recorded yes · purpose stated yes.
8. **E8: A false tooling diagnosis is corrected in the open**
   - Trigger: A Claude-co-authored earlier record blamed release tooling after misreading Nx's deliberate zero-major demotion; this commit corrects the record rather than rewriting it. Narrated in 83764d7 (2026-07-31).
   - Response: 83764d7 (2026-07-31) — "chore(tooling): make `minor` mean minor, and correct the record about why it didn't"
   - Rule text: `"The release system was not buggy; I misread it"`; the encoded convention concludes, `"So the mapping is turned off and the words mean what they say."`
   - First-pass coding: explanation + tempering + scope restriction · competence misdiagnosis and inaccurate public record · relationship-driven · reason recorded yes · purpose stated yes.
9. **E9: A wrong hand sweep becomes a machine check**
   - Trigger: Adversarial review showed that scripts were never directly fired, six files had needed the same fix, and the manual verification table reported two exceptions instead of thirteen. Narrated in 1d0fea7 (2026-08-06).
   - Response: 1d0fea7 (2026-08-06) — "feat(tools): machine-check that every shebang can actually run"
   - Rule text: `"a tracked file declaring `#!` must be executable"`; `"Exemptions are predicates with reasons *inside the checker*, printed on every run; add one there, never by loosening the rule"`.
   - First-pass coding: verification gate + promise + explanation · competence failure in manual verification · relationship-driven · reason recorded yes · purpose stated yes.
10. **E10: Unattended migrations acquire executable fixtures**
    - Trigger: Thirteen fixture cases covered defects that had shipped in review, including a walk that could edit another worktree; the later rule records five defects missed by four reading passes. Narrated in f171c25 (2026-08-10).
    - Response: f171c25 (2026-08-10) — "feat(tools): fixture harness for the nx-tools migrations"
    - Rule text: `"Every migration gets a fixture case."`; `"Add the case in the same commit as the rung."` The harness is deliberately CI rather than pre-push because a silent skip would read as green.
    - First-pass coding: verification gate + promise + explanation · competence failures in one-shot consumer writes · relationship-driven verification embedded in project tooling · reason recorded yes · purpose stated yes.
11. **E11: User-visible brand redundancy narrows the status rule**
    - Trigger: The user reported, `"There's now redundancy in the workflow line. `bespunky-workflow: * bespunky ....`"`; trial plugin names had hidden the duplication. Narrated in 845057b (2026-10-03).
    - Response: 845057b (2026-10-03) — "fix(mod-brand): status entries carry the glyph alone — the engine already names the plugin"
    - Rule text: Status entries and toasts now use the glyph alone because `"Claude Code already titles both with the plugin's name"`.
    - First-pass coding: scope restriction + explanation · user-reported competence/UX defect · relationship-driven · reason recorded yes · purpose stated yes.
12. **E12: Four user-found misses produce a finish gate**
    - Trigger: One container bug took four payload releases, with each miss found by the user rebuilding; fixtures passed because they preserved the author's assumptions. Narrated in f7b9e3c (2026-10-04).
    - Response: f7b9e3c (2026-10-04) — "feat(engineering): the finish gate — the whole job, verified where it runs, before it ships"
    - Rule text: `"DOGFOOD EVERY PAYLOAD RELEASE BEFORE IT SHIPS"`; `"then read the WHOLE `git diff` the upgrade produced, not just the files you meant to change."`; container changes require user rebuild and direct observation `"**before** the release — not after it."`
    - First-pass coding: verification gate + promise + explanation · competence and unverified-completion failure · relationship-driven · reason recorded yes · purpose stated yes.
13. **E13: Rebuild persistence becomes a same-change audit**
    - Trigger: Tools added without a state audit could force every consumer to log in or set up again after each rebuild, unnoticed until users became annoyed enough to ask. Narrated in 7d3a8e8 (2026-10-06).
    - Response: 7d3a8e8 (2026-10-06) — "docs(claude): every tool a layer adds is audited for rebuild-surviving state, in the same change"
    - Rule text: State must be found `"by running it and looking, not by assuming"`; `"And extend `tools/test-layers`' persistence case with whatever was added."`
    - First-pass coding: verification gate + promise + explanation · repeated consumer-state loss by design omission · relationship-driven · reason recorded yes · purpose stated yes.
14. **E14: Idempotence-only testing is declared insufficient**
    - Trigger: A prior release left an older repaired interface half-migrated permanently because idempotence alone could not see historical shipped shapes. Narrated in 7c1f618 (2026-10-07).
    - Response: 7c1f618 (2026-10-07) — "docs(claude): every rung that skips 'already migrated' input lists its historical shapes"
    - Rule text: Historical shapes must be listed from git, and `"the harness asserts each converges to the canonical result or states why not"`; `"idempotence alone never sees them"`.
    - First-pass coding: verification gate + explanation + promise · competence and coverage failure · project-driven mechanism with relationship-driven consumer protection · reason recorded yes · purpose stated yes.
15. **E15: Self-dogfooding expands to real consumer shapes**
    - Trigger: This repository lacks Angular and Firebase layers, so its self-upgrade never exercised those generators; a broken new-project preset reached review when hand dogfooding used only the released toolkit. Narrated in 4f97eef (2026-10-07).
    - Response: 4f97eef (2026-10-07) — "feat(tools): dogfood-consumer — the consumer dogfood in one step"
    - Rule text: `"Run the release the way a consumer receives it — on this repo AND on a consumer."`; `"This repo wears no `angular` or `firebase` layer, so its self-upgrade never runs those generators"`.
    - First-pass coding: verification gate + promise + explanation · competence and test-coverage failure · relationship-driven reliance calibration through project tooling · reason recorded yes · purpose stated yes.

**8. Verdict.** R-lean. Repair episodes: 15 (promise, explanation, tempering, scope restriction, verification gates, and one explicit gate removal).

**9. Self-verification.** 22 distinct commits cited / 22 verified against commits.tsv; 53 dated citations / 53 verified for hash and date, including all 15 episode response commits; all 15 response subjects also matched commits.tsv; 64 quoted strings checked / 64 verified verbatim against history.patch or the displayed commit messages. The whole 2,560-line patch was read sequentially in supplied order, lines 1–2,560, and commits.tsv was read fully first as the chronological map. Source-count limitation: both supplied files contain 55 commits, not the 57 stated in the task label; the reading reports the observed count rather than inventing two missing commits.
