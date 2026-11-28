## 24. alexshamrai/junit-ctrf-reporter — `CLAUDE.md` — 26 commits, 2025-11-14 → 2026-10-21

**Metadata.** Corpus rank 24 · 26 commits · 2025-11-14 → 2026-10-21 · triage class M · original top-30 · English rules text · raw sources used: `history.patch`, `commits.tsv`

**1. Introduction.** The project is a Java library for generating CTRF test reports from JUnit; by the final commit it reports through `CtrfListener` for JUnit 5 and 6. All 26 commits carry the label Author 1 [52cdf0], and no agent-authored share is visible in the commit messages. The rules file is operational project guidance for Claude Code—"This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository."—rather than a general code of conduct.

**2. Phase timeline.**
- **5606380 (2025-11-14):** Initial `CLAUDE.md` establishes project facts, Gradle and integration-test commands, architecture, configuration, release steps, testing conventions, and a few conduct constraints.
- **613c67f (2025-11-14) and c6b2650 (2025-11-22):** Environment-health documentation is added, then the architecture guidance tracks the manager's decomposition into focused components.
- **af822eb (2026-10-12) and 56518bd (2026-10-14):** The documented report semantics change from display-name-based flaky detection to JUnit unique IDs, one final entry per test, and explicit retry history.
- **9084a83 (2026-10-14) and 291f21d (2026-10-15):** Run IDs, locked merging, atomic writes, and retry recovery are documented; official-schema validation and same-commit schema/version updates become an explicit rule.
- **059992b and 635b4e6 (both 2026-10-15):** Integration instructions gain JUnit-event-log cross-checks, while release instructions are repaired with pre-push checks, manual publication, and publication-before-merge sequencing.
- **d888754, 037e253, 8f91c54, and 61df632 (2026-10-15), then 6776c2e and 6ff69d5 (2026-10-16):** The file tracks internal configuration and JSON implementations, trace limits, dependency injection and run ownership, the JDK matrix, and golden-JSON change discipline.
- **6083b2f, c793e51, 3984760, 77dce2e, 3fa6e30, and 811cc4a (all 2026-10-16):** Heap, suite, schema, path-fallback, and concurrency details expand; one commit directly repairs failed single-test commands and stale class names.
- **c292639 (2026-10-16), 7a0ff94 (2026-10-19), 82709d4 and b725ddb (2026-10-20), and dc9c799 (2026-10-21):** Architecture moves behind an import, the extension documentation is removed, and the file records JVM-exit recovery, attachment-aware checkstyle, and test-naming semantics.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring — delegated to the agent and automated checks, with sequencing gates.** The initial rule "Always run report generation before validation in integration tests" makes validation part of the agent's workflow. Later guidance requires that "reports must validate against the official CTRF schema" and adds event-log and golden-JSON checks. Ordinary code completion is not gated on human review of test output.
- **Generating — not expressly allocated.** No rule tells the agent to generate alternatives, plans, or drafts; the file supplies facts and procedures for code work without defining a generation/approval loop.
- **Selecting — substantially retained by the human for releases.** The instruction "Merge the PR once the artifact is on Maven Central (15-30 min sync time)" makes the maintainer's merge decision dependent on external publication evidence. Code-level option selection is otherwise not explicitly allocated.
- **Implementing — delegated to the agent within project constraints.** Commands such as "./gradlew clean build" are directly executable instructions. Implementation is constrained by rules including "To change the JSON output on purpose, update the golden JSON and say why in the commit" and the standing warning to "avoid modifying shared state"; no general human pre-approval gate for edits is shown.

**4. Repair strategies (de Visser et al., 2018).** Three narrated failures receive **verification gates**: official-schema validation and same-commit schema/version updates (E1), independent JUnit-event-log validation (E2), and release pre-push/publication sequencing checks (E3). E4 uses **explanation**: its commit message explains why the prior commands failed, while the encoded response supplies working commands and removes stale names. A standing **scope restriction**, "A project uses one of them, never both.", appears during entry-point refactoring but has no narrated violation-to-response pairing and is not counted as a repair episode. Promise and tempering do not appear as repair responses; no gate removal or loosening is a repair response—the later removal of extension instructions tracks product simplification.

**5. Violation types (Kim et al., 2004).** Competence-type failures are narrated in E1–E4: schema mismatches and a validator that missed them, weak integration assertions, a release automation/documentation mismatch, and broken commands with stale identifiers. None is attributed to Claude or another agent, so these are project/process competence failures rather than demonstrated agent violations. No integrity violation is narrated: the history does not describe a success claim without evidence, a deliberately bypassed check, or a hidden failure.

**6. Axis and driver.** **P-lean.** Although the triage class is M because the file mixes agent-facing procedures with project reference material, nearly all edits track implementation, architecture, tooling, report semantics, and test coverage. The dominant driver is project-driven maintenance; relationship-driven change is confined mainly to the reliability of agent instructions in E4 and the procedural calibration in the validation/release rules. Product defects are not recast as agent betrayals.

**7. Repair episodes.**
1. **E1: Missed schema violations produce an official-schema gate**
   - **Trigger:** 291f21d (2026-10-15), narrated: the listener and extension reports had numerous official-schema errors, while the bundled loose schema and draft-04 validator missed them.
   - **Response:** 291f21d (2026-10-15) — `fix: conform reports to the official CTRF 0.2.0 schema (HP-5)`
   - **Rule text:**
     > **Schema:** reports must validate against the official CTRF schema, pinned at `schema/ctrf.schema.json`.

     > To move to a new CTRF version, replace the file and change `CtrfJson.SPEC_VERSION` in the same commit.
   - **First-pass coding:** verification gate · competence-type project/validator failure, not agent-attributed · project-driven · reason recorded: yes · purpose stated: yes

2. **E2: Integration-validator blind spots produce independent cross-checks**
   - **Trigger:** 059992b (2026-10-15), narrated: validation relied on hand-written counts, could pass when a test was missing, and required one exact CI command line.
   - **Response:** 059992b (2026-10-15) — `test: cross-check the integration reports against JUnit's event log (TI-4)`
   - **Rule text:**
     > 2. Validate the report: against the official schema, against JUnit's event log by `testId` (`JunitCrossCheckTest`), and for what JUnit can't know (`CtrfLogicTest`). The validator takes its expectations from the same `-Dthreads`, `-Dctrf.build.*` and `ENV_HEALTHY` as the run; see `INTEGRATION_TESTS.md`
   - **First-pass coding:** verification gate · competence-type test-design failure, not agent-attributed · project-driven · reason recorded: yes · purpose stated: yes

3. **E3: Release automation and documentation mismatch produces release gates**
   - **Trigger:** 635b4e6 (2026-10-15), narrated: the 0.5.0 workflow left the Gradle snippet stale because its match expected a different configuration name, and token-triggering behavior meant publication did not start automatically.
   - **Response:** 635b4e6 (2026-10-15) — `chore: fix the release workflow's README update and the release docs after 0.5.0`
   - **Rule text:**
     > - Updates the Gradle and Maven dependency versions in `README.md`, and fails before pushing if either wasn't updated

     > 2. **Publish**: Run the "Publish to Maven Central" workflow on `release/X.Y.Z` yourself. The release branch is pushed with `GITHUB_TOKEN`, which can't start other workflows, so publishing never starts on its own

     > 3. **Merge**: Merge the PR once the artifact is on Maven Central (15-30 min sync time)
   - **First-pass coding:** verification gate + explanation · competence-type automation/documentation failure, not agent-attributed · project-driven · reason recorded: yes · purpose stated: yes

4. **E4: Failed agent-facing commands are corrected**
   - **Trigger:** 3984760 (2026-10-16), narrated: both documented single-test commands failed, one example named a nonexistent method, and the architecture material contained stale class names.
   - **Response:** 3984760 (2026-10-16) — `docs: fix CLAUDE.md's single-test commands and stale class names (DI-3)`
   - **Rule text:**
     > ./gradlew :test --tests "io.github.alexshamrai.CtrfReportManagerTest"

     > ./gradlew :test --tests "io.github.alexshamrai.CtrfReportManagerTest.onTestSuccess_processesResult"
   - **First-pass coding:** explanation · competence-type guidance failure · relationship-driven repair of agent-instruction reliability, with project-driven stale-name cleanup · reason recorded: yes · purpose stated: yes

**8. Verdict.** P-lean. Repair episodes: 4 (three verification-gate episodes, one explanation episode).

**9. Self-verification.** 26/26 unique cited commit hashes verified against `commits.tsv`; all four episode response commits included. 16/16 evidence quotations checked verbatim against `history.patch` (eight inline and eight block quotations); all four full response subjects checked. Whole patch read sequentially, lines 1–2013; `commits.tsv` read fully (26 commits).
