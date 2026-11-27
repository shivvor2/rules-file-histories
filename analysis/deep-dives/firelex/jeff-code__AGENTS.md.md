## 04. firelex/jeff-code — `AGENTS.md` — 106 commits, 2025-08-09 → 2026-10-05

**Metadata.** Corpus rank 04 · 106 commits · 2025-08-09 → 2026-10-05 · triage class R · original top-30 · English rules text · raw sources used: history.patch, commits.tsv

**1. Introduction.** This is the rules history for the Pi/Jeff-Code monorepo, whose packages include AI providers, an agent, a coding agent, and a TUI; the file began as `CLAUDE.md` and became `AGENTS.md` in 508d1bb (2025-11-14). Author 1 [542d19] makes most commits, with additional commits by Authors 2 and 4–11 and a visible co-author credit for Author 3 [a10d77]; no agent-authored share is identified in the commit messages. The rules orient a coding agent to the repository and govern its code style, commands and tests, Git/GitHub conduct, changelogs, releases, and interactive testing.

**2. Phase timeline.**

- **Initial orientation and checks (2025-08-09 → 2025-11-14).** f579a3f (2025-08-09) creates a one-line README-reading rule; 9544a8e (2025-08-09) and 62d9eef (2025-08-10) expand module orientation and code-quality constraints, while a42c54e (2025-08-24) adds the post-change check. 51f5448 (2025-10-01) makes module reading contingent on the user's selected work and bans the development server; 508d1bb (2025-11-14) renames the file and adds the no-commit-without-request rule.
- **Structured conduct, changelog, and release rules (2025-11-27 → 2025-12-28).** ca0a86b (2025-11-27) requires full check output and bans builds; 48df1ff (2025-11-27) reorganizes the file the same day. b348c25 (2025-12-02) and 4432fc9 (2025-12-02) add concise/no-fluff communication and immutable released changelogs; ddf0972 (2025-12-05) adds release steps, and 78aa417 (2025-12-28) consolidates those workflows.
- **Verification and multi-agent safety (2026-01-02 → 2026-02-05).** a3772d2 (2026-01-02) adds read-before-edit and read-tool rules; ef7c52f (2026-01-08) requires all check output to be fixed. 5c59cae (2026-01-16) introduces parallel-agent Git protections, and 62385e2 (2026-02-05) explicitly forbids bypassing commit hooks.
- **GitHub conduct and override controls (2026-03-04 → 2026-04-15).** 8e15741 (2026-03-04) adds comment preview and single-final-comment rules; 700bcf3 (2026-03-15) gates modified tests, and fa890e3 (2026-03-29) requires confirmation before a user override. 957f21c (2026-04-01) adds faux-provider and regression-test guidance; 79df7c3 (2026-04-15) reorganizes the file and removes the earlier standalone tool-usage rules.
- **Release, dependency, and code-quality hardening (2026-05-07 → 2026-05-30).** 3e5ad67 (2026-05-07) restores a broader full-read rule. fec3871 (2026-05-20) and 385a11b (2026-05-20) add release smoke tests and dependency-install security; 7426ce9 (2026-05-22) tightens the whole file, while 83a227a (2026-05-23) and 89ba72c (2026-05-23) add and then reallocate npm authentication steps to the user. ae50dec (2026-05-28) moves publishing to CI, and 36515a3 (2026-05-30) adds a narrowly scoped npm-age override.
- **Late project-specific and explanatory refinement (2026-06-03 → 2026-08-28).** e4d6f45 (2026-06-03) standardizes commit messages; 221a842 (2026-08-04) adds an undici review gate, 7d046bc (2026-08-06) gates release announcements on verification, and 4fbdc63 (2026-08-07) requires concrete explanations. c365522 (2026-08-14) limits changelog entries by branch, while e54d45d (2026-08-28) loosens regression-test placement.
- **Extraction and repository renaming (2026-09-07 → 2026-10-05).** aa23e78 (2026-09-07) updates repository links; be26e32 (2026-09-09) moves interactive-testing and release details into referenced skills, and 25cc5c7 (2026-09-22) adds package-asset resolution guidance. afec8ca (2026-10-05) performs the Pi-to-Jeff-Code rename without changing the underlying conduct model.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated to the agent, with human gates at consequential boundaries.** The agent must inspect code, issue context, repository state, tests, and release evidence rather than infer success. Representative rules are "Check node_modules for external API types; don't guess." (7426ce9, 2026-05-22), "Before committing, run `git status` and verify you are only staging your files." (7426ce9, 2026-05-22), and "If you create or modify a test file, run it and iterate on test or implementation until it passes." (7426ce9, 2026-05-22). Monitoring also gates claims and actions: "After code changes (not docs): `npm run check` (full output, no tail). Fix all errors, warnings, and infos before committing. Does not run tests." (7426ce9, 2026-05-22).
- **Generating — delegated but format- and evidence-constrained.** The agent may generate code, tests, comments, commit messages, changelogs, and explanations. Late communication rules require "Explain non-trivial designs and problems as: problem, concrete example or short trace, then solution. State why the solution is necessary and distinguish it from optional complexity." (4fbdc63, 2026-08-07), while commit generation must follow "Message format: `{feat,fix,docs}[(ai,tui,agent,coding-agent)]: <commit message> (optionally multiple lines)`. Message is informative and concise." (e4d6f45, 2026-06-03).
- **Selecting — substantially retained by the human.** The agent chooses local implementation details within checklists, but the user retains decisions to commit, remove intentional functionality, accept release risk, and override rules: "Never commit unless the user asks." and "Always ask before removing functionality or code that appears intentional." (7426ce9, 2026-05-22). The override rule makes the allocation explicit: "If the user's instructions conflict with any rule in this document, ask for explicit confirmation before overriding. Only then execute their instructions." (7426ce9, 2026-05-22).
- **Implementing — shared and scope-restricted.** The agent implements selected edits and runs approved workflows, but may not use destructive Git operations, bypass hooks, move a review worktree without permission, or directly edit generated model code. For PR review, implementation is limited to read-only inspection unless requested: "Do not run `gh pr checkout`, `git switch`, or otherwise move the worktree to the PR branch unless the user explicitly asks." (e43f2c3, 2026-05-28). Release implementation shifts over time from a mandatory human WebAuthn handoff to CI trusted publishing, with verification still gating announcement.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise.** Forward-looking commitments recur throughout: "Never commit unless the user asks." (7426ce9, 2026-05-22) and the immutable-changelog rules are behavioral commitments rather than descriptions of current code.
- **Explanation.** Some rules encode the reason for a constraint, calibrating process rather than merely commanding it: "Never run the full vitest suite directly: it includes e2e tests that activate when endpoint/auth env vars are present." (7426ce9, 2026-05-22). Parallel-agent and release rules likewise explain damage and authentication mechanisms.
- **Tempering.** The local-publish workflow explicitly narrowed agent capability: "npm publishing requires the maintainer's npm WebAuthn/security-key 2FA and cannot be completed by an agent alone." (b8326ca, 2026-05-20). This expectation was later changed by CI publishing, not by claiming greater agent competence.
- **Scope restriction.** Destructive Git commands, direct generated-file edits, unsolicited commits, real paid-provider testing, and unauthorized PR worktree changes remove domains from agent discretion. The clearest integrity restriction is "`git commit --no-verify` - bypasses required checks and is never allowed" (62385e2, 2026-02-05).
- **Verification gate.** Checks before commits, tests after test edits, full reads before broad changes, comment previews, release smoke tests, npm authentication checks, undici release-note review, and verified npm availability before announcement all require evidence before action or completion.
- **Gate removal or loosening.** 91cca23 (2026-01-05) exempts documentation changes from the post-code check with "After code changes (not documentation changes): `npm run check` (get full output, no tail)"; 79df7c3 (2026-04-15) removes the standalone full-read/tool-use rules before 3e5ad67 (2026-05-07) restores a broader full-read requirement. b141e1f (2026-05-20) removes the development-server ban, ae50dec (2026-05-28) replaces local npm authentication and user WebAuthn gates with CI publishing, and e54d45d (2026-08-28) replaces a mandatory regression directory with "When regressions tests for fixing a github issue, add a comment with the github issue number next to the test."

**5. Violation types (Kim et al., 2004).** The messages narrate competence failures in project code—lint, fuzzy edit matching, dependency advisories, and release tooling—but usually do not identify an agent as their author. 5c59cae (2026-01-16) explicitly frames accidental cross-agent committing or destruction of work as the hazard, a competence failure with integrity consequences; 62385e2 (2026-02-05) and the user-override rule address integrity norms against bypassing checks or authority, but no actual bypass is narrated. Changelog immutability, single-comment, and verified-announcement rules also encode integrity expectations; for most conduct tightenings, the precipitating agent violation is not narrated.

**6. Axis and driver.** **R-lean.** A substantial project-driven layer tracks package names, provider architecture, test commands, code maps, release tooling, and the Pi/Jeff-Code rename. The more consequential and recurrent driver is relationship-driven calibration of the coding agent: what it may select or implement, what evidence it must produce, when it must stop for the user, how it communicates, and how it avoids damaging other agents' work. Project changes often supply the occasion, but the encoded response is commonly a conduct gate or withdrawal of discretion.

**7. Repair episodes.**

1. **E1: Incomplete check visibility answered with full-output and build gates**
   - Trigger: Not narrated (inferred). The added requirement to obtain all errors implies that truncated check output or an alternative build path could leave defects unseen.
   - Response: ca0a86b (2025-11-27) — "Fix editor cursor navigation for wrapped lines, add word navigation"
   - Rule text: "Always run `npm run check` in the project's root directory after making code changes. Do not tail the output, you must get the full output to see ALL errors." Also added: "You must NEVER run `npm run build` yourself. Only ever run `npm run check`."
   - First-pass coding: Verification gate + scope restriction · competence failure inferred · relationship-driven · reason recorded no · purpose stated yes.

2. **E2: Released changelogs made immutable**
   - Trigger: Not narrated as an incident (inferred). The commit title says the rules prevent modification of released versions, so unwanted released-section edits are the addressed failure mode.
   - Response: 4432fc9 (2025-12-02) — "docs: add changelog rules to prevent modifying released versions"
   - Rule text: "NEVER modify already-released version sections (e.g., `## [0.12.2]`)" and "Each version section is immutable once released".
   - First-pass coding: Scope restriction + promise · integrity-lean, with actual violation not narrated · relationship-driven · reason recorded partly · purpose stated yes.

3. **E3: Editing without full file context gated**
   - Trigger: Not narrated (inferred). The new mandatory read-before-edit rule addresses edits made without complete file context.
   - Response: a3772d2 (2026-01-02) — "test(agent): update tests for steer()/followUp() API, update AGENTS.md"
   - Rule text: "You MUST read every file you modify in full before editing."
   - First-pass coding: Verification gate · competence failure inferred · relationship-driven · reason recorded no · purpose stated no.

4. **E4: Lint defect accompanied by a zero-unresolved-check-output gate**
   - Trigger: A template-literal lint defect is narrated in the commit subject; earlier disregard of warnings or informational output is not separately narrated.
   - Response: ef7c52f (2026-01-08) — "chore: fix template literal lint, update AGENTS.md to require fixing all check output"
   - Rule text: "After code changes (not documentation changes): `npm run check` (get full output, no tail). Fix all errors, warnings, and infos before committing."
   - First-pass coding: Verification gate · competence violation, agent authorship not shown · relationship-driven response to a project defect · reason recorded partly · purpose stated no.

5. **E5: Parallel sessions protected from cross-agent Git damage**
   - Trigger: The commit body narrates the hazard of multiple agents sharing a worktree and says the rules prevent accidental committing or destruction of each other's work; it does not narrate a completed incident.
   - Response: 5c59cae (2026-01-16) — "docs: add critical git rules for parallel agent work"
   - Rule text: "ONLY commit files YOU changed in THIS session" and "Before committing, run `git status` and verify you are only staging YOUR files". The forbidden-operation rationale is "These commands can destroy other agents' work:".
   - First-pass coding: Scope restriction + verification gate + explanation · competence hazard with integrity consequences · relationship-driven · reason recorded yes · purpose stated yes.

6. **E6: Commit-hook bypass explicitly withdrawn from agent discretion**
   - Trigger: Not narrated (inferred). The rule addresses the integrity failure mode of bypassing required checks, but no actual use of the flag is reported.
   - Response: 62385e2 (2026-02-05) — "docs: forbid git commit --no-verify in agent rules"
   - Rule text: "`git commit --no-verify` - bypasses required checks and is never allowed".
   - First-pass coding: Scope restriction + promise · integrity violation inferred, incident not narrated · relationship-driven · reason recorded title only · purpose stated yes.

7. **E7: Fuzzy-edit fix paired with mandatory touched-test iteration**
   - Trigger: The commit narrates a fuzzy-edit matching defect and issue closure; it does not identify the defect as agent-authored.
   - Response: 700bcf3 (2026-03-15) — "fix(coding-agent): normalize fuzzy edit matching and run touched tests closes #2044"
   - Rule text: "If you create or modify a test file, you MUST run that test file and iterate until it passes."
   - First-pass coding: Verification gate · competence violation · project-driven trigger with relationship-driven response · reason recorded partly · purpose stated no.

8. **E8: WebAuthn publish handoff moved to the human**
   - Trigger: Not narrated as a failed release (inferred from the replaced procedure). The prior instructions required the user to watch live output because the agent would not see the authentication URL until command exit; the replacement identifies immediate URL visibility as the reason for human execution.
   - Response: 89ba72c (2026-05-23) — "Update release instructions and image models"
   - Rule text: "The safest flow is for you to run the publish command yourself, because you can see and open the npm authentication URL immediately." It also adds "Do not rerun `npm run release:patch` or `npm run release:minor` after a failed publish; only rerun the publish command I give you."
   - First-pass coding: Tempering + scope restriction + verification gate · agent capability/visibility limitation · relationship-driven · reason recorded no · purpose stated yes.

9. **E9: Dependency security advisories answered with release-note review**
   - Trigger: The commit narrates multiple npm audit advisories and explains that undici 8.10.0 was blocked by the minimum-release-age gate; no agent-caused update failure is claimed.
   - Response: 221a842 (2026-08-04) — "fix(coding-agent): update undici to 8.9.0 and brace-expansion to 5.0.9 for npm audit advisories"
   - Rule text: "When updating `undici`, you MUST read its changelog/release notes for the target version and evaluate whether any changes may affect functionality before applying the update."
   - First-pass coding: Verification gate · project security/competence failure, not an agent violation · project-driven with a relationship-driven check · reason recorded yes · purpose stated yes.

10. **E10: Release announcements gated on independently verified availability**
    - Trigger: Not narrated as a past false announcement (inferred). The title and rule address the failure mode of announcing an npm release before all packages and tarballs are verified.
    - Response: 7d046bc (2026-08-06) — "fix(coding-agent): announce only verified npm releases"
    - Rule text: "After publishing, `announce-pi-dev-release` verifies every public workspace package resolves at the exact release version and that its npm tarball is available, then writes the verified release marker to R2." The claim gate is "`pi.dev/api/latest-version` reads that marker; it must never announce a release from npm before this job succeeds."
    - First-pass coding: Verification gate + scope restriction · integrity-lean, with no incident narrated · mixed project/relationship driver · reason recorded title only · purpose stated yes.

**8. Verdict.** R-lean. Repair episodes: 10 (verification gates, scope restrictions, promises, tempering, and explanation; competence- and integrity-leaning triggers).

**9. Self-verification.** Commits cited / verified against commits.tsv: 43 unique / 43 verified. Quotes checked / verified verbatim against history.patch: 42 quotation instances (40 unique) / 42 verified. Episode response commits: 10 / 10 present. Coverage: the whole history.patch was read sequentially in three chunks covering lines 1–3683, alongside the full 106-row commits.tsv.
