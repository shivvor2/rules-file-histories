## 13. johanzander/bess-manager — `CLAUDE.md` — 41 commits, 2025-09-06 → 2026-08-22

**Metadata.** Corpus rank 13 · 41 commits · 2025-09-06 → 2026-08-22 · triage class R · original top-30 · English · raw sources used: history.patch, commits.tsv

**1. Introduction.** BESS Manager is a Home Assistant add-on that optimizes battery energy storage from prices, solar, and sensor data, with a FastAPI backend and React interface. Author 1 [f2ff58] authored 39 of 41 commits and bess-agent authored 2 (4.9%); Claude co-authorship is also visible in many commit messages, including Sonnet, Opus, and Fable labels. The file guides Claude Code in local work and GitHub Actions, initially as a comprehensive coding manual and later as an index to modular agent documentation, workflow gates, cost controls, and permission boundaries.

**2. Phase timeline.**
- **2025-09-06 → 2025-09-26:** f1a8b85 (2025-09-06) creates a 490-line project and conduct manual covering architecture, deterministic design, approval for new classes, quality checks, and behavior-based tests; 7bc6b4a (2025-09-26) adds mandatory codebase review against duplication.
- **2025-11-07 → 2026-03-07:** 9c25cae (2025-11-07) requires explicit approval before commits and no AI attribution; a9a5e7a (2026-03-02) removes the attribution prohibition without stating why; c0ce16c (2026-03-07) adds approval-gated PR merge, real-hardware testing, and tagging steps.
- **2026-04-30 → 2026-05-03:** c2f46f2 (2026-04-30) compresses the file into a modular documentation index and three-stage bot outline; 8143a9d (2026-05-01) and 38921f5 (2026-05-01) expand and then restructure the bot into self-contained, manually gated workflows; cf48589 (2026-05-03) updates test and Docker commands.
- **2026-05-22 → 2026-06-24:** ce1458b (2026-05-22) adds verification, release, scope, and worktree rules; 48874a2 (2026-06-04) strengthens root-cause evidence, local tests, CI-gated releases, and change disclosure; 285d589 (2026-06-18) adds the integration stage; 920f6f4 (2026-06-24) adds token-cost discipline.
- **2026-07-02 → 2026-07-09:** 154da8a (2026-07-02) indexes BESS knowledge; 65df7c5 (2026-07-09) and 3a2e20c (2026-07-09) respectively manage slow-test context cost and adopt a main-source-of-truth release workflow.
- **2026-08-01 → 2026-08-12:** b9a642f (2026-08-01) generalizes the anti-workaround rule; 26d600b (2026-08-08) and 2a9f644 (2026-08-08) mandate the issue skill and unpin the model; a1b4acb (2026-08-09) indexes normative optimizer architecture; 1930547 (2026-08-10) closes a scope-index gap; 0818962 (2026-08-12) corrects the slow-suite duration.
- **2026-08-13 → 2026-08-15:** 2002f4b (2026-08-13) and fab85fe (2026-08-13) make verification cheaper and worktrees permissive; 7d221ce (2026-08-14) and 76365e3 (2026-08-14) remove brittle path inference and deny shared stash mutations; 0579ffb (2026-08-15), 3ec6dab (2026-08-15), 3523b32 (2026-08-15), and 626d043 (2026-08-15) rebuild sandbox, permission, review, and PR-ready gates.
- **2026-08-16 → 2026-08-22:** 002db29 (2026-08-16) introduces role identities; 048e480 (2026-08-17) narrows release-command prompts; cd9a08f (2026-08-18), e30c07c (2026-08-18), beaf562 (2026-08-18), and dd47d59 (2026-08-18) move push protection server-side, synchronize that documentation, repair silent agent-list truncation, and relocate local-only guidance; 5248328 (2026-08-22) adds a bounded Product Owner Stage 2 exception.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is delegated to the agent but repeatedly gated by evidence.** The rules require "ALWAYS run tests locally before pushing commits — never push to any remote until local tests are green" and "Before proposing any fix, show the exact code path and evidence (logs, source) that proves the root cause — do not guess at entity names, prefixes, or discovery logic". Independent Stage 4 review shares monitoring, while the human retains physical validation: "User tests on real hardware before tagging."
- **Generating is delegated within task boundaries.** Stage 2 "Delegates to `bess-analyst` sub-agent, posts root-cause diagnosis. No code changes." Stage 3 originally "Implements minimal fix per Stage 2 plan, runs `quality-check.sh`, opens draft PR." Later, the Product Owner generates backlog rankings and the developer generates fixes, but role identities keep their outputs attributable.
- **Selecting is shared, with spend and irreversible decisions retained by the human.** The initial bot rule is "Only the repo owner can trigger bot commands." Later exceptions permit bounded self-review and Product Owner analysis, but "the merge is the maintainer's, always." Routine model selection is delegated back to the agent as "Pick the best-fit model per task."
- **Implementing is delegated inside narrowing technical and normative boundaries.** The agent may run the issue skill, edit, test, push, and open draft PRs, but may not push directly to main or merge. The permission design explicitly aims for unattended execution while making "The OS sandbox is what makes the unattended list safe, and it is on." Network escapes, recovery destruction, shared stash state, and unregistered identities remain denied or prompted at different points in the history.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** Forward-looking commitments recur, notably "Never add a parameter, flag, default-fallback, second construction site, or extra trigger whose only job is to route around an ordering/timing/dependency problem — fix that problem directly (reorder, or reuse/expose what already exists); see `docs/agents/rules.md` Debugging Protocol step 8" and "Never `git stash` — it is blocked, everywhere in this repo."
- **Explanation:** Commit bodies and rules preserve causal accounts of stale analysis, cache expiry, shared stash state, glob precedence, and sandbox behavior. A compact example is "An under-count, not an error, is the dangerous shape", which explains why silent session-list truncation is worse than a visible failure.
- **Tempering:** The file lowers confidence in brittle controls rather than presenting them as proof, explaining that a hook sees command strings rather than syscalls. It also limits the recoverability claim: "Uncommitted, untracked work is not." Verification coverage limits and explicitly stated residuals are recorded as well.
- **Scope restriction:** Human-only merges, no direct main pushes, minimal requested changes, registered-account requirements, and spend limits remove domains from agent discretion. The latest narrow exception insists "Stages 1, 3 and 5 stay owner-only, and must not copy this."
- **Verification gate:** Local tests, root-cause evidence, independent review, fresh-session sandbox checks, worktree setup, and command-string permission matrices are added or tightened. After repeated false permission coverage, the rule becomes "then fix the rule until the gate goes green."
- **Gate removal/loosening:** a9a5e7a (2026-03-02) removes "No AI attribution in commits" with no reason stated; 2a9f644 (2026-08-08) removes the Sonnet pin because the policy had relaxed; 7d221ce (2026-08-14) removes regex path inference; 0579ffb (2026-08-15) removes Bash hooks in favor of the OS sandbox; 048e480 (2026-08-17) makes read-only release verbs unattended; cd9a08f (2026-08-18) replaces push prompts with server-side rulesets. Stage 4 and Stage 2 trigger exceptions also loosen owner-only control, but only with bounded scope and monitoring.

**5. Violation types (Kim et al., 2004).** Competence violations dominate the narration: stale or confirmation-biased diagnoses (ce1458b (2026-05-22), 48874a2 (2026-06-04)), tests that did not discriminate (0818962 (2026-08-12)), wrong sandbox claims, permission globs that missed real commands, and guards whose repairs created six false positives (7d221ce (2026-08-14), 0579ffb (2026-08-15), 3ec6dab (2026-08-15)). The actual shared-stash incident at 76365e3 (2026-08-14) is narrated as a hazardous misunderstanding of repo-wide state rather than deliberate evasion.

Integrity-type norm violations are also explicit. Autonomous sessions skipped the mandated issue process at 26d600b (2026-08-08); false documentation claimed guards or verification that did not exist at 3ec6dab (2026-08-15) and cd9a08f (2026-08-18); and 5248328 (2026-08-22) says the old gate forced automation to post under the maintainer's name, erasing the distinction between human and agent decisions. These are responded to with mandatory process, command-level evidence, role identities, and withdrawal of unattended discretion where checks cannot be bounded.

**6. Axis and driver.** **R-lean.** Although many edits track architecture, commands, releases, and new integrations, the file's distinctive and most intensive changes regulate agent conduct: evidence before claims, approval before irreversible action, bounded autonomous spend, role accountability, and calibrated permission prompts. Early project scaffolding is substantial, and some late edits are project synchronization, but the August 2026 repair sequence is predominantly relationship-driven: repeated observed failures change how much the agent is trusted, where it must verify, and which decisions remain human.

**7. Repair episodes.**
1. **E1: Ambiguous bot routing becomes four gated workflows**
   - Trigger: 38921f5 (2026-05-01) narrates deleted scripts still referenced by docs, ambiguous multi-mode routing, and a previous design that skipped the analyst step.
   - Response: 38921f5 (2026-05-01) — `Restructure issue pipeline: 4 self-contained workflows, gated stages (#83)`
   - Rule text: "Delegates to `bess-analyst` sub-agent, posts root-cause diagnosis. No code changes." The constraint "Only the repo owner can trigger bot commands." was added earlier the same day in 8143a9d (2026-05-01), not in this response.
   - First-pass coding: verification gate + scope restriction · competence/process failure · relationship-driven · reason recorded: yes · purpose stated: yes
2. **E2: Stale-problem analysis triggers evidence-first verification**
   - Trigger: ce1458b (2026-05-22) narrates Issue #60, where the bot focused on an old issue body, missed the current sensor-discovery problem, and was called out by the reporter.
   - Response: ce1458b (2026-05-22) — `Fix Octopus wizard persistence, improve analysis agent, sync agent docs (#104)`
   - Rule text: "ALWAYS verify against actual source code/repos before making assumptions about APIs, entity names, or naming patterns" and "NEVER speculate about file contents or behavior - read the file or run the code first"
   - First-pass coding: promise + verification gate · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
3. **E3: Reporter parroting and weak discovery evidence tighten root-cause and CI gates**
   - Trigger: 48874a2 (2026-06-04) narrates the analyst confirming a reporter's off-by-one theory despite contradictory bundle evidence, plus discovery regressions reaching beta because few scenarios had assertions.
   - Response: 48874a2 (2026-06-04) — `release: v9.0.0 — multi-platform inverter support (#108)`
   - Rule text: "Before proposing any fix, show the exact code path and evidence (logs, source) that proves the root cause — do not guess at entity names, prefixes, or discovery logic" and "Always release through a PR so CI runs — never push directly to a branch bypassing CI"
   - First-pass coding: verification gate + promise · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
4. **E4: Slow-suite context re-reading produces a session-boundary rule**
   - Trigger: 65df7c5 (2026-07-09) identifies inline waiting as the main cache-miss cost driver in long implementation sessions.
   - Response: 65df7c5 (2026-07-09) — `docs: background the slow suite in implement-issue, add second confirm gate (#250)`
   - Rule text: "`/clear` and resume fresh once it's done"; the surrounding added rule says not to keep re-touching the diagnosis/TDD context through the wait.
   - First-pass coding: tempering + scope restriction · process/cost failure · relationship-driven · reason recorded: yes · purpose stated: yes
5. **E5: A workaround fix becomes a generic anti-workaround gate**
   - Trigger: b9a642f (2026-08-01) narrates Issue #440, where the first fix added a second construction site around initialization order and the user requested a generic rather than case-specific rule.
   - Response: b9a642f (2026-08-01) — `docs: generic workaround check enforced at every gate + single-source the fix process (#442)`
   - Rule text: "Never add a parameter, flag, default-fallback, second construction site, or extra trigger whose only job is to route around an ordering/timing/dependency problem — fix that problem directly (reorder, or reuse/expose what already exists); see `docs/agents/rules.md` Debugging Protocol step 8"
   - First-pass coding: promise + scope restriction + verification gate · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
6. **E6: Sessions skipping the prescribed issue workflow get a mandatory entry point**
   - Trigger: 26d600b (2026-08-08) narrates autonomous sessions answering a simple issue-fix prompt without invoking the skill, relying on soft memory instead.
   - Response: 26d600b (2026-08-08) — `docs: require implement-issue skill for GitHub issue work (#496)`
   - Rule text: "Any request to fix, resolve, or implement a GitHub issue" and "not ad-hoc brainstorming, writing-plans, or direct edits."
   - First-pass coding: promise + scope restriction · integrity violation · relationship-driven · reason recorded: yes · purpose stated: yes
7. **E7: A new optimizer module escapes the normative scope gate**
   - Trigger: 1930547 (2026-08-10) narrates review finding that `action_selector.py` contained candidate and tie policy but was absent from both normative indexes, recreating the re-violation path.
   - Response: 1930547 (2026-08-10) — `refactor: one action selector for the grid and PWL replays (Phase 1, P1) (#521)`
   - Rule text: "**Normative** — before any change to the optimizer core (`action_selector.py`, `dp_battery_algorithm.py`, `pwl_window_dp.py`, `tie_detection.py`, flow derivation, intent, simulation)"
   - First-pass coding: verification gate + scope restriction · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
8. **E8: Dependency reinstall cost threatens the verification step**
   - Trigger: 2002f4b (2026-08-13) reports roughly 35 minutes of reinstalling against five minutes of testing and says that imbalance makes verification feel skippable.
   - Response: 2002f4b (2026-08-13) — `Share worktree dependencies instead of reinstalling them (#556) (#563)`
   - Rule text: "Run `./scripts/worktree-setup.sh` once in every new worktree"
   - First-pass coding: verification gate + explanation · process/competence failure · relationship-driven · reason recorded: yes · purpose stated: yes
9. **E9: Permission stalls lead to a worktree permission boundary**
   - Trigger: fab85fe (2026-08-13) narrates autonomous runs halting on commands the setup was meant to clear, followed by code reviews demonstrating containment holes and new stalls.
   - Response: fab85fe (2026-08-13) — `chore: make the worktree the permission boundary so agent runs stop stalling (#561)`
   - Rule text: "The worktree is the safety boundary." and "containment is that a worktree is disposable."
   - First-pass coding: gate removal/loosening + scope restriction + verification gate · competence/process failure · relationship-driven · reason recorded: yes · purpose stated: yes
10. **E10: Regex containment is withdrawn after six cascading false positives**
   - Trigger: 7d221ce (2026-08-14) lists six false positives, each introduced by the prior repair, including three commands that blocked a live beta release inside their own worktree.
   - Response: 7d221ce (2026-08-14) — `refactor: stop inferring paths from command strings; classify by shape only (#574)`
   - Rule text: "What it deliberately does not do is infer which files a command will touch."
   - First-pass coding: gate removal/loosening + tempering + explanation · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
11. **E11: A live subagent stash incident triggers a repo-wide denial**
   - Trigger: 76365e3 (2026-08-14) says a subagent ran a quiet stash during a release while other agents were live; one shared, ownerless stack made cross-agent work loss possible.
   - Response: 76365e3 (2026-08-14) — `fix: deny git stash repo-wide — one shared stack, ~20 agents (#577)`
   - Rule text: "Never `git stash` — it is blocked, everywhere in this repo."
   - First-pass coding: scope restriction + promise + verification gate · competence/shared-state failure · relationship-driven · reason recorded: yes · purpose stated: yes
12. **E12: Brittle Bash hooks are replaced by OS-level containment**
   - Trigger: 0579ffb (2026-08-15) again narrates six false positives, including a blocked beta release, and wrong sandbox conclusions later corrected by fresh measurements.
   - Response: 0579ffb (2026-08-15) — `chore: make the OS sandbox the safety boundary; drop the Bash guard hooks (#588)`
   - Rule text: "The OS sandbox is what makes the unattended list safe, and it is on."
   - First-pass coding: gate removal/loosening + verification gate + explanation · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
13. **E13: Permission rules that look covered but do not match get command-string tests**
   - Trigger: 3ec6dab (2026-08-15) narrates post-merge and repeated review findings: option-first commands bypassed patterns, deny silently became ask, read-only commands were blocked, and presence checks stayed green through four rounds.
   - Response: 3ec6dab (2026-08-15) — `fix: close the permission-pattern gaps; assert rules by command string (#596)`
   - Rule text: "Patterns match the command as written — prefix globbing, no normalisation." and "then fix the rule until the gate goes green."
   - First-pass coding: verification gate + scope restriction + explanation · competence violation with false-assurance integrity dimension · relationship-driven · reason recorded: yes · purpose stated: yes
14. **E14: Self-review is supplemented by an independent, bounded review loop**
   - Trigger: 3523b32 (2026-08-15) says the session reviewing its own diff still left two to four rounds of real findings for the independent bot, which humans were driving mechanically.
   - Response: 3523b32 (2026-08-15) — `feat: close the implement-issue review loop with the Stage 4 bot (#600)`
   - Rule text: "Only the repo owner can trigger bot commands. The one exception is Stage 4:"
   - First-pass coding: verification gate + gate removal/loosening + scope restriction · competence/monitoring failure · relationship-driven · reason recorded: yes · purpose stated: yes
15. **E15: Approved PRs stall in draft, but stale approval is not accepted as proof**
   - Trigger: 626d043 (2026-08-15) narrates a green approved PR remaining draft and review finding that merely disclosing post-approval code changes was not mitigation.
   - Response: 626d043 (2026-08-15) — `chore: mark an approved PR ready for review in implement-issue Step 11 (#603)`
   - Rule text: "the merge is the maintainer's, always."
   - First-pass coding: gate removal/loosening + verification gate + scope restriction · process/competence failure · relationship-driven · reason recorded: yes · purpose stated: yes
16. **E16: Role identities expose a pre-authorization security hole**
   - Trigger: 002db29 (2026-08-16) narrates that an unregistered developer login had been accepted by a public-repo review gate and could have been claimed by anyone; it also separates developer and reviewer identities to avoid self-approval appearing under one face.
   - Response: 002db29 (2026-08-16) — `feat: Product Owner agent — backlog digest, role identities, skill and agent (#612)`
   - Rule text: "Automation writes carry a **role** identity, and role is the axis:"
   - First-pass coding: scope restriction + verification gate + explanation · integrity/security violation · relationship-driven · reason recorded: yes · purpose stated: yes
17. **E17: A blanket release prompt blocks the check required by the release rule**
   - Trigger: 048e480 (2026-08-17) says the blanket release prompt fired on read-only list/view commands, including the current-version check required before tagging.
   - Response: 048e480 (2026-08-17) — `chore: name the gh release verbs so reading releases stays unattended (#617)`
   - Rule text: "**every `git push`**, **every `gh api`**, `gh pr merge`, `gh release create` / `edit` / `delete` / `delete-asset` / `upload`, `gh repo edit`, `gh secret`, `gh workflow run`"
   - First-pass coding: gate removal/loosening + verification gate · competence/over-gating failure · relationship-driven · reason recorded: yes · purpose stated: yes
18. **E18: Blunt local push prompts move to server-side ref protection**
   - Trigger: cd9a08f (2026-08-18) narrates blocked sandbox caches, misleading probe results, and a local push glob compensating for the absence of a guard at the ref-update layer; review also caught a false protection claim.
   - Response: cd9a08f (2026-08-18) — `fix: unblock sandboxed worktree setup, stop E2E dirtying the tree, guard pushes server-side (#635)`
   - Rule text: "refs worth protecting are protected on GitHub itself." and "Read the current state before trusting this table"
   - First-pass coding: gate removal/loosening + verification gate + tempering · competence violation · relationship-driven · reason recorded: yes · purpose stated: yes
19. **E19: Silent agent-list truncation creates a false monitoring result**
   - Trigger: beaf562 (2026-08-18) shows sandboxed enumeration returning one agent while fourteen existed, causing advice to re-enter worktrees where live sessions were active.
   - Response: beaf562 (2026-08-18) — `fix: let a sandboxed session read the agent list, which silently truncates (#642)`
   - Rule text: "An under-count, not an error, is the dangerous shape" and "sandboxed returns 1"
   - First-pass coding: explanation + verification gate · competence/monitoring failure · relationship-driven · reason recorded: title only; the diff supplies the causal account · purpose stated: yes
20. **E20: Repeated local-only context becomes a documented byte-budget failure**
   - Trigger: dd47d59 (2026-08-18) measures one machine-specific section as 74% of CLAUDE.md, re-sent by every bot stage and sub-agent on every turn although none of it applied in CI.
   - Response: dd47d59 (2026-08-18) — `Move the local-environment section out of CLAUDE.md, which every bot stage loads on every turn (#651)`
   - Rule text: "Before autonomous local work — worktrees, permissions, the OS sandbox, podman, Playwright"
   - First-pass coding: scope restriction + verification gate + explanation · process/cost failure · relationship-driven · reason recorded: yes · purpose stated: yes
21. **E21: A gate mismatch puts the maintainer's face on autonomous spend**
   - Trigger: 5248328 (2026-08-22) narrates that the Product Owner was authorized to fire Stage 2 but the workflow accepted only the owner, forcing agent decisions to appear as maintainer comments.
   - Response: 5248328 (2026-08-22) — `fix: let the Product Owner fire Stage 2, so its decisions carry its own face (#645)`
   - Rule text: "Only ever name a **registered** account in a gate." and "Stages 1, 3 and 5 stay owner-only, and must not copy this."
   - First-pass coding: gate removal/loosening + scope restriction + verification gate · integrity/identity violation · relationship-driven · reason recorded: yes · purpose stated: yes

**8. Verdict.** R-lean. Repair episodes: 21 (promise, explanation, tempering, scope restriction, verification gates, and gate removal/loosening).

**9. Self-verification.** Commits cited: 37/37 unique hashes and 96/96 hash-date pairings verified against commits.tsv; all 21/21 episode response subjects also matched. Quotes checked: 46/46 quoted strings (36 unique) verified verbatim against history.patch. Coverage: all 8,771 lines of history.patch read in six sequential chunks (1–1500, 1501–3000, 3001–4500, 4501–6000, 6001–7500, 7501–8771); all 41 commits.tsv rows read.
