## 01. yankeeinlondon/rusty-biscuit — `CLAUDE.md` — 256 commits, 2025-12-30 → 2026-10-11

**Metadata.** Corpus rank 01 · 256 commits · 2025-12-30 → 2026-10-11 · triage class R · original top-30 · English rules text · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** Rusty Biscuit is a Rust monorepo that began in this history as Dockhand, an AI-powered research and automation workspace, and expands into agent tooling, Markdown/terminal utilities, system discovery, and other package areas. Every commit is labeled Author 1 [9279b8]; eight commits carry visible agent co-author trailers (seven Claude, one opencode/zai-coding-plan/glm-5.3), which is not enough to infer the actual agent-authored share. CLAUDE.md is explicitly guidance to Claude Code, later also exposed through an AGENTS.md symlink, combining repository navigation with mandatory skills, implementation conventions, verification, commit identity, and review/lifecycle rules.

**2. Phase timeline.**

- **1481c08 (2025-12-30):** the initial 378-line Dockhand file documents architecture, local skills, mandatory skill/reporting workflows, commands, testing, tracing, and documentation conventions.
- **ff3652c (2026-02-23) → 5c3bbf0 (2026-04-17):** the Rusty Biscuit rewrite condenses the file and removes the earlier mandatory-workflow catalog without a stated trust rationale; April expansion is followed by another condensation to reduce maintenance burden and drift.
- **abba04b (2026-05-11) → c1f0bd1 (2026-06-18):** four general conduct rules appear, followed by comment-quality policy and a formatting prohibition whose explanation identifies rustfmt drift and merge poisoning.
- **7c3245c (2026-07-12) → a63c40b (2026-07-15):** GitNexus impact/commit-analysis mandates arrive, accompanied by frequent generated count refreshes and merge-debris cleanup; routine workspace-wide Cargo gates are then replaced by impact-scoped verification.
- **e362403 (2026-07-27), 5ddfff0 and 570af45 (2026-08-01):** a narrated shadow-workspace failure produces a no-nested-workspace rule and CI validator; signed human identity, signature verification, no signing bypass, and no agent attribution follow.
- **e8c7d5a and e6abfb8 (2026-09-11) → d2f1022 (2026-09-13) and c5d1133 (2026-09-15):** CI execution constraints, evidence, and area gates are elaborated; 3548eb7 and 7658203 refine constraint and outcome truthfulness on 2026-09-12, then index-refresh and repeated-agent-error lessons are encoded.
- **fc94301 (2026-09-20) → 0932943 (2026-09-22):** mandatory GitNexus pre-edit/pre-commit gates are explicitly loosened, while the test-input blind spot receives a narrowed scheduling rule and a bounded cross-host evidence exception.
- **7f8bc84 (2026-10-10) → c30690c (2026-10-11):** native Windows moves to scoped nightlies, `just ci-seed` supplies reusable per-cell proof in 8899d17 (2026-10-11), and the final commit tightens cadence consistency and strict input loading.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated to the agent and tools, with evidence retained for review.** Tests, GitNexus, Cargo metadata, CI receipts, and Git verification supply observations, but the agent must inspect them rather than infer success. The completion claim is explicitly gated: "verify every new commit with `git verify-commit HEAD` before reporting success".
- **Generating — delegated within human-set goals.** The agent may generate implementations, documents, plans, and iterations; the human supplies intent and success criteria rather than a step script: "Don't tell Claude what steps to follow, tell it what success looks like and let it iterate." Rule 1 also requires assumptions, trade-offs, questions, and pushback to be surfaced, keeping generation open to human correction.
- **Selecting — shared and, at lifecycle boundaries, human-retained.** The agent selects verification scope because "Verification scope must be established before running gates:", using impact and package discovery rather than defaulting to the workspace. In contrast, "the **author** moves a feature/fix into `_completed`, and only after the review cycle closes", so the agent cannot select its own reviewed/complete terminal state.
- **Implementing — delegated but scoped and intermittently gated.** The agent edits, runs recipes, and commits under surgical-change, formatting, identity, and evidence constraints; for example, "Never run `cargo fmt` / `rustfmt` write-mode unless explicitly asked." The later GitNexus revision removes a universal implementation gate: "It is never a precondition for editing, committing, or pushing."

**4. Repair strategies (de Visser et al., 2018).**

- **Promise:** forward commitments cover thinking before coding, surgical edits, verification, and signing; one later form is "all commits must be signed (look for OpenPGP signing key; should be present and not needing Github CLI authentication)".
- **Explanation:** several responses document mechanisms rather than merely prohibiting behavior. The index-refresh repair states "That command regenerates CLAUDE.md and AGENTS.md", while the formatting and shadow-workspace episodes explain version drift, divergent lockfiles, and configuration discovery.
- **Tempering:** applicability and expected tool authority are narrowed. The CI cost rule says "This is a CI/CD rule. It does not extend to local testing", and GitNexus is subsequently reframed as advisory rather than universally mandatory.
- **Scope restriction:** discretion is withdrawn for lifecycle closure, formatting, nested workspaces, signing bypasses, attribution, and prompt-folder CI. The clearest human boundary is "an agent never makes that move and never runs `just complete`".
- **Verification gate:** evidence is required before edits, commits, completion claims, CI suppression, or workspace-wide runs in different phases. The scoped policy says "Run build, test, and lint gates only for that recorded scope." Signed commits, exact-tree receipts, producer reports, and the test-input scheduler add further checks.
- **Gate removal/loosening:** fc94301 replaces mandatory GitNexus analysis with "GitNexus is a tool, not a gate." a63c40b likewise replaces routine workspace-wide Cargo gates with scoped verification. The February rewrite removes older mandatory skill/reporting text without a narrated repair trigger; 2aeabea moves duplicated constraint detail into skills rather than demonstrably weakening it.

**5. Violation types (Kim et al., 2004).** Competence violations are narrated at project level: shadow workspaces caused `profile 'ci' not found` and divergent dependency resolutions; the documented GitNexus command produced tracked diff noise; and the test-input blind spot left tests reading non-source files outside selection. c5d1133 explicitly names "three rules agents keep getting wrong", but does not detail the incidents; its lifecycle and CI-scope responses are competence-leaning, not proof of integrity violations. No concrete agent integrity violation is narrated; integrity-oriented prohibitions on silently rerunning tests, inventing receipts, signing bypasses, and agent attribution are preventive in the available history.

**6. Axis and driver.** **R-lean, with a substantial project-documentation substrate.** The durable conduct layer allocates judgment, verification, commit identity, implementation scope, and lifecycle authority, while many commits only track packages, commands, generated GitNexus counts, or CI architecture. Change is predominantly **project-driven** by volume, but the clearest relationship-driven cluster is the September calibration of agent scope, human review, tool discretion, and truthful evidence; routine generated refreshes and project migrations are not treated as trust repair.

**7. Repair episodes.**

1. **E1: Stray formatting is contained after merge-poisoning risk is documented**
   - Trigger: not narrated (inferred). c1f0bd1 (2026-06-18) explains unstable-rustfmt drift and gives a recovery for a reformat-poisoned merge, but identifies no particular agent or incident.
   - Response: c1f0bd1 (2026-06-18) — docs: add formatting conventions section to root CLAUDE.md
   - Rule text: "Never run `cargo fmt` / `rustfmt` write-mode unless explicitly asked. Match surrounding style by hand when editing." The same addition explains that ad-hoc formatting drifts from `main` and can silently mis-merge old code.
   - First-pass coding: scope restriction + explanation · competence/tooling failure (inferred) · project-driven · reason recorded: yes · purpose stated: yes.

2. **E2: Shadow workspaces break configuration and dependency fidelity**
   - Trigger: narrated in e362403 (2026-07-27): nested workspace roots caused four CI jobs to miss the nextest profile, duplicated build artifacts, and tested dependency versions different from those shipped at root.
   - Response: e362403 (2026-07-27) — fix(workspace): remove the three shadow workspaces
   - Rule text: "No nested `[workspace]` over a root member." The rule also states "`affected_scope.py`'s `validate_no_shadow_workspaces` fails CI if one returns."
   - First-pass coding: scope restriction + verification gate + explanation · competence violation · project-driven · reason recorded: yes · purpose stated: yes.

3. **E3: Duplicate-test avoidance is separated from an execution ban**
   - Trigger: not narrated (inferred); the 3548eb7 title identifies a distinction failure, but no concrete user request or agent action is described.
   - Response: 3548eb7 (2026-09-12) — fix(ci): distinguish evidence reuse from explicit execution bans
   - Rule text: "Reuse qualifying passing evidence for each required cell on every OS. When qualifying passing evidence is absent, run the required tests. A request to avoid duplicate passing tests does not establish an environment ban." It adds that "The hook enforces those bans; CI does not read the store and cannot silently skip required coverage because of a local constraint."
   - First-pass coding: verification gate + scope restriction · competence/constraint-interpretation failure (inferred) · project-driven · reason recorded: title only · purpose stated: yes.

4. **E4: CI outcome accounting is made explicit**
   - Trigger: not narrated (inferred); 7658203 says outcomes were to be made truthful but supplies no incident or prior erroneous run.
   - Response: 7658203 (2026-09-12) — fix(ci): make evidence reuse and gate outcomes truthful
   - Rule text: "Producer failures reach the gate directly and do not create a second red audit check." The merge-gate rule also says "`MISSING` is each area's coverage audit to catch."
   - First-pass coding: verification gate + explanation · competence/outcome-classification failure (inferred) · project-driven · reason recorded: title only · purpose stated: yes.

5. **E5: The documented index-refresh command creates instruction-file diff noise**
   - Trigger: narrated in d2f1022 (2026-09-13): following the old instruction regenerated CLAUDE.md and AGENTS.md, turning an index refresh into tracked changes in the instruction files themselves.
   - Response: d2f1022 (2026-09-13) — docs(gitnexus): always refresh the index with `just gitnexus`
   - Rule text: "Index stale? Run **`just gitnexus`** from anywhere in the repo — always this recipe, never a bare `gitnexus analyze`." The new text says "it passes `--skip-agents-md` so refreshing the index cannot rewrite this file or `AGENTS.md` into tracked diff noise."
   - First-pass coding: scope restriction + explanation · competence violation · project-driven · reason recorded: yes · purpose stated: yes.

6. **E6: Repeated agent mistakes produce CI tempering and a human-only lifecycle boundary**
   - Trigger: narrated at category level in c5d1133 (2026-09-15): the message says agents kept getting fail-fast environment policy, CI/CD-only test scope, and lifecycle terminal state wrong; individual incidents are not shown.
   - Response: c5d1133 (2026-09-15) — fix(repo): implement 2026-09-14-cicd-improvements fail-fast, CI scope, and lifecycle rules
   - Rule text: "an agent never makes that move and never runs `just complete`"; the CI rule begins "This is a CI/CD rule. It does not extend to local testing".
   - First-pass coding: scope restriction + tempering · competence violation (integrity not established) · relationship-driven · reason recorded: yes · purpose stated: yes.

7. **E7: Universal GitNexus mandates are withdrawn as over-conservative**
   - Trigger: the fc94301 (2026-09-20) subject calls the prior policy unnecessarily conservative; no concrete failure is narrated, so the trigger is over-restriction inferred from the title and the removed mandates.
   - Response: fc94301 (2026-09-20) — devops: removed unnecessary conservativism from CLAUDE.md
   - Rule text: "GitNexus is a tool, not a gate." The replacement states "It is never a precondition for editing, committing, or pushing."
   - First-pass coding: gate removal/loosening + tempering · over-restrictive calibration (inferred) · relationship-driven · reason recorded: title only · purpose stated: yes.

8. **E8: A CI blind spot misses tests that read changed non-source files**
   - Trigger: narrated in 0932943 (2026-09-22), which names the test-input blind spot and explains that source-based planning did not schedule tests reading non-source files; production scheduling had already been fixed and the guidance was the discoverability response.
   - Response: 0932943 (2026-09-22) — docs(repo): add the home doc and cross-reference pointers for the test-input rule
   - Rule text: "A changed file schedules the code that reads it, and nothing more." The bounded exception says "A receipt counts only for its own environment, with one exception: a narrowed test-input cell is satisfied by an exact-tree run carrying the same filter from any host (`docs/cicd/test-inputs.md`)."
   - First-pass coding: verification gate + explanation · competence violation · project-driven · reason recorded: yes · purpose stated: yes.

**8. Verdict.** R-lean. Repair episodes: 8 (scope restriction, explanation, tempering, verification gates, and gate removal/loosening).

**9. Self-verification.** Commits cited / verified against commits.tsv: 22/22 unique hashes, covering 41/41 citation instances. Quotes checked / verified verbatim against history.patch: 28/28; no unresolved quotations. Coverage: the whole 10,714-line patch was read sequentially in seven chunks (lines 1–1552, 1553–3213, 3214–4990, 4991–6664, 6665–8664, 8665–10664, 10665–10714) after reading all 256 rows of commits.tsv; no part was skipped.
