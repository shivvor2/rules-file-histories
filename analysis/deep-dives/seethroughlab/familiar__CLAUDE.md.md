## 08. seethroughlab/familiar — `CLAUDE.md` — 66 commits, 2025-12-28 → 2026-10-05

**Metadata.** Rank 08 · 66 commits · 2025-12-28 → 2026-10-05 · triage class M · original top-30 derivation candidate · English · raw sources used: history.patch, commits.tsv

**1. Introduction.** Familiar is an LLM-powered local music player combining library management, audio analysis, and AI-assisted discovery; the history expands from a FastAPI/React/Capacitor application into native Apple clients, a web administration surface, and a standalone server. All 66 commits are labelled Author 1 [591174]; Claude co-authorship is explicit across much of the later history, with Claude Code generation markers also present early on. The file is session-loaded operational memory for coding agents: architecture and file maps, common implementation procedures, test and deployment commands, ADR protocol, decision status, and cautions learned from defects; its leverage is explicit at ebd4aa4 (2026-08-03): "CLAUDE.md loads into context every session".

**2. Phase timeline.**

- **65b404d (2025-12-28):** The initial 99-line file is a project map: stack, directories, key files, common tasks, environment variables, local commands, and conventions. It is predominantly project onboarding rather than conduct regulation.
- **dc34dd5 (2025-12-31) and 6995c37 (2026-01-05):** A missing-columns fix adds the bug-to-test prompt; the recurring process-pool fix coincides with a local-versus-remote workflow and a scope rule against the slow full Docker/GitHub Actions path for iteration.
- **b9865fb (2026-03-03) and 827d5a1 (2026-03-18):** The file follows the pnpm workspace restructure and registration pattern, then the audit backlog: shared migration guards replace copied guard code, while error contracts, boundary checks, and CI hardening expand the verification substrate.
- **d9efaeb (2026-07-26):** ADRs become the required mechanism for architectural direction. Proposal-before-approval, source verification, real alternatives, preserved rejected decisions, and explicit recording of contradicted premises introduce a durable decision-making gate.
- **ebd4aa4 (2026-08-03) through 25bba71 (2026-08-30):** A dense correction phase removes stale shipped/unshipped claims, repairs the null-audio-engine boundary, rewrites false audio-feature and screenshot procedures, and responds to documentation drift with checks against current source and the deployed site.
- **3fd77dd (2026-09-17) through 150dc2f (2026-09-19):** ADR-0122–0130 reorganize clients, backend assembly, documentation, and testing. The file encodes disposable-database enforcement, generated-client and error-code rules, admin-workflow organization, and current-document checks; subsequent commits record which slices actually shipped.
- **766da71 (2026-09-29) through d8c6558 (2026-10-05):** ADR-0131 onward makes the server a separately installed product. Status churn is joined by substantive safety corrections: Seatbelt replaces the failed App Sandbox design, token startup is unified across server forms, library watching is documented, and stale proposed/built states are repeatedly reconciled.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated extensively, but increasingly evidence-gated.** The agent must inspect current source rather than rely on recall: "Verify every metric, file path, and line number cited" (d9efaeb, 2026-07-26). Bug work carries a standing reflective check: "When fixing a bug, ask yourself: can we add a test that could have caught this?" (dc34dd5, 2025-12-31). Later edits move monitoring into CI and executable guards, including disposable-database refusal, generated-client drift checks, boundary lints, and documentation checks.
- **Generating — delegated within established direction.** The agent may draft implementation and architectural options, but must "propose a new one before making a decision they don't cover" (d9efaeb, 2026-07-26). ADRs require genuine rejected alternatives, so generation includes alternatives and reasons rather than only a preferred plan.
- **Selecting — retained behind approval and preserved decisions.** The rule "**New ADRs start `Status: proposed`** and flip to `accepted` only when that specific ADR is approved." gates acceptance (d9efaeb, 2026-07-26). Accepted Decisions cannot be rewritten to conceal a change of mind; supersession is required. Routine implementation choices remain delegated inside an accepted direction.
- **Implementing — delegated with scope limits and verification gates.** The agent receives concrete procedures for migrations, endpoints, screenshots, tests, and deployment. An early workflow rule says "Use `make deploy-dev` instead." (6995c37, 2026-01-05), while later rules require safe test databases and generated-client checks. Pre-PR monitoring is made operational as "`make doctor`; `make check` before a PR" (150dc2f, 2026-09-19). Implementation therefore remains agent-executable, but claims and risky actions are gated by current-source evidence and disposable or generated artifacts.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise:** Forward-looking commitments recur, most compactly "Never write one straight to `accepted`." (d9efaeb, 2026-07-26), and later in rules against handwritten generated code, prose-matched errors, and reintroducing removed platform layers.
- **Explanation:** The file repeatedly preserves why a rule exists and why an earlier premise failed. The ADR convention directs: "If investigation disproved the original rationale, say so, so nobody re-derives it." (d9efaeb, 2026-07-26). Detailed failure explanations accompany the null engine, destructive tests, stale screenshots, and sandbox replacement.
- **Tempering:** Corrections withdraw confidence in apparently usable procedures and assumptions. "There is no `selectBrowser()`" (4979101, 2026-08-23) and the removal of the nonexistent analysis-version instruction narrow what future agents can trust the document or codebase to provide.
- **Scope restriction:** Clear boundaries include "Do NOT use the full Docker build + GitHub Actions workflow for iterative development - that takes ~1 hour per change." (6995c37, 2026-01-05), safe screenshot configuration against servers not owned by the operator, no third embed-bridge message for Listening Ideas, and "Do not re-add the App Sandbox without reading 0140." (308aa4f, 2026-10-01).
- **Verification gate:** Source-citation checks, ADR approval, migration and contract checks, safe screenshot configuration, generated-code CI, and the rule that bare pytest "refuses to run" without a disposable database all require evidence or a precondition before action or acceptance (0e762a3, 2026-09-17).
- **Gate removal/loosening:** A deliberate reverse move appears in token startup: "an existing tokenless server keeps serving and warns" (8ea1015, 2026-10-01), replacing refusal for that class of server while new servers still mint tokens. This trades a uniform security gate for availability plus a warning, not a silent removal.

**5. Violation types (Kim et al., 2004).** Competence violations dominate the narration: false procedural steps (2252b9a, 2026-08-08), a false architectural premise about audio-engine construction (12b7a40, 2026-08-01), tests using the wrong response shape (6db1a2f, 2026-09-18), a routine test command capable of deleting real data (0e762a3, 2026-09-17), and an installation design that failed on first real use (308aa4f, 2026-10-01). Integrity-relevant concerns are narrower and concern evidentiary claims rather than demonstrated intent: 25bba71 (2026-08-30) narrates documents repeating an unmeasured download size and a green source-tree check missing a stale production deployment; ebd4aa4 (2026-08-03) calls stale session-loaded claims wrong instructions. No commit narrates deliberate deception, concealment, or a coding agent knowingly bypassing an explicit check, so an agent integrity violation should not be inferred.

**6. Axis and driver.** **M-lean.** The bulk of the text and churn is project-driven: directory maps, stack changes, ADR status, shipped capabilities, platform direction, and operational commands. The relationship-driven layer is nevertheless substantial and recurrent: proposal-versus-approval boundaries, mandatory source verification, preservation of failed reasoning, regression-test prompting, safe test and screenshot scopes, and explicit prohibitions that steer future agent implementation. The strongest relationship episodes arise when the session-loaded file itself becomes an unreliable influence; the response is not a general exhortation to be careful but a concrete check, refusal, or narrowed domain.

**7. Repair episodes.**

1. **E1: Missing track-error columns produce a standing bug-to-test prompt**
   - Trigger: dc34dd5 (2025-12-31) narrates missing track error columns; no user incident or prior test failure is narrated.
   - Response: dc34dd5 (2025-12-31) — fix: add migration for track error columns
   - Rule text: "When fixing a bug, ask yourself: can we add a test that could have caught this?"
   - First-pass coding: promise · competence · project-driven fix with relationship-driven future conduct · reason recorded partly · purpose stated yes.

2. **E2: An unsupported rewrite rationale becomes an evidence-based ADR gate**
   - Trigger: d9efaeb (2026-07-26) says listening problems prompted a proposed full native rewrite, but investigation did not support the bug rationale.
   - Response: d9efaeb (2026-07-26) — docs(decisions): establish ADR practice and record native-client direction
   - Rule text: "Verify every metric, file path, and line number cited" and "Record contradicted premises in `## Context`."
   - First-pass coding: verification gate + explanation + promise · competence in the earlier diagnosis · relationship-driven decision discipline serving project direction · reason recorded yes · purpose stated yes.

3. **E3: A false audio-engine premise yields a fail-inert embedding boundary**
   - Trigger: 12b7a40 (2026-08-01) narrates that ADR-0016 inferred playback prevention would prevent engine construction, while capability helpers could construct an engine without playing audio.
   - Response: 12b7a40 (2026-08-01) — Propose ADR-0017 — the embedded surface gets a null audio engine (#63)
   - Rule text: "**`ADR-0017` (`proposed`) must land before embedded Discover is built.**" and "The **null audio engine** on its own entry point is what makes a missed intent inert rather than a second engine."
   - First-pass coding: scope restriction + verification gate + explanation + tempering · competence · project-driven architecture with explicit reliance calibration · reason recorded yes · purpose stated yes.

4. **E4: Stale session-loaded claims and dead affordances trigger destination checks**
   - Trigger: ebd4aa4 (2026-08-03) narrates obsolete shipped/unshipped claims being delivered every turn and three silent failures in which an affordance had no mounted destination.
   - Response: ebd4aa4 (2026-08-03) — docs: retire claims that have since shipped (#79)
   - Rule text: "Worth knowing before adding anything to the embedded page: check what the affordance reaches, not just that it renders." and "**The bridge stays at two messages.** Do not add a third for this."
   - First-pass coding: verification gate + scope restriction + explanation · competence · relationship-driven correction of agent guidance, grounded in project defects · reason recorded yes · purpose stated yes.

5. **E5: False audio-feature instructions are replaced by persistence and versioning gates**
   - Trigger: 2252b9a (2026-08-08) says both substantive steps were false: a feature could be computed and silently dropped, and the named version constant no longer existed.
   - Response: 2252b9a (2026-08-08) — docs: correct the audio-feature instructions, which were wrong on both counts (#119)
   - Rule text: "**Add a typed column** to `TrackAnalysis` in `backend/app/db/models/tracks.py`, list it in `ANALYSIS_FEATURE_COLUMNS`, and write an Alembic migration." and "There is **no `ANALYSIS_VERSION`**; the constants are per phase, so bumping features leaves embeddings and melodic data alone"
   - First-pass coding: verification gate + explanation + tempering + promise · competence · project-driven procedure with relationship-driven repair of trusted guidance · reason recorded yes · purpose stated yes.

6. **E6: Stale screenshot automation becomes a scoped, externally safe procedure**
   - Trigger: 4979101 (2026-08-23) narrates screenshot tests targeting deleted views, exclusion from CI, instructions naming a nonexistent helper, and global setup that writes to whichever server is configured.
   - Response: 4979101 (2026-08-23) — The screenshots show the app that exists (#198)
   - Rule text: "Against a server you do not own, run with a config that has no `globalSetup`." and "There is no `selectBrowser()`; the library browsers were unmounted by ADR-0050 and ADR-0057."
   - First-pass coding: scope restriction + verification gate + explanation + tempering · competence · project-driven repair with an explicit operator-safety boundary · reason recorded yes · purpose stated yes.

7. **E7: Documentation drift and a false-green deployment check lead to checking the deployed object**
   - Trigger: 25bba71 (2026-08-30) narrates wrong setup claims, eleven ADRs of drift, and a production site serving an old build for four months while the working-tree check passed.
   - Response: 25bba71 (2026-08-30) — Bring the README and CLAUDE.md up to what shipped (#233)
   - Rule text: "It now fetches the deployed site as well." and "**Both are fixed**, and the shape is the one this project keeps finding: a check whose subject is not the thing anyone uses."
   - First-pass coding: verification gate + explanation · competence, with an integrity-adjacent unsupported-claims concern · project-driven documentation and relationship-driven evidence discipline · reason recorded yes · purpose stated yes.

8. **E8: Destructive test defaults are replaced by disposable-database refusal**
   - Trigger: 0e762a3 (2026-09-17) narrates pytest deleting every row from eighteen tables in whichever database the ordinary URL named, with CI safe only by accident of disposability.
   - Response: 0e762a3 (2026-09-17) — Tests run only against disposable databases (ADR-0128)
   - Rule text: "A bare `uv run pytest` without TEST_DATABASE_URL refuses to run — it would empty DATABASE_URL's database." and "`TEST_DATABASE_URL`, a `_test` suffix with no second marker, CI renamed to `familiar_test`."
   - First-pass coding: scope restriction + verification gate + explanation · competence · project-driven safety mechanism that constrains future agent execution · reason recorded yes · purpose stated yes.

9. **E9: An interceptor that never fired leads to typed errors and generated-client checks**
   - Trigger: 6db1a2f (2026-09-18) narrates the interceptor searching the wrong response field while its suite mocked that field and passed, leaving the browser path untested against reality.
   - Response: 6db1a2f (2026-09-18) — ADR-0129: the web client is generated — first slice, and the interceptor that never fired
   - Rule text: "Clients switch on `code`, never on `message`." and "the web client is generated from `backend/openapi.json` (ADR-0129) and CI fails if either is stale."
   - First-pass coding: promise + scope restriction + verification gate + explanation · competence · project-driven contract repair with relationship-driven limits on implementation discretion · reason recorded yes · purpose stated yes.

10. **E10: First real installation falsifies the App Sandbox design**
    - Trigger: 308aa4f (2026-10-01) narrates the first real install failing because macOS would not register the unsandboxed agent from the sandboxed app and Postgres could not run sandboxed.
    - Response: 308aa4f (2026-10-01) — ADR-0140 accepted and built: zero-touch by a Seatbelt profile, not the App Sandbox
    - Rule text: "Zero-touch is enforced instead by a Seatbelt profile (`sandbox-exec`) on the Python server that denies writing the music folder" and "Do not re-add the App Sandbox without reading 0140."
    - First-pass coding: scope restriction + verification gate + explanation + tempering · competence · project-driven mechanism correction with a future-agent scope rule · reason recorded yes · purpose stated yes.

11. **E11: Token refusal is loosened for existing servers and unified across launch forms**
    - Trigger: not narrated (inferred). The commit says refusal is gone, and the encoded word again implies an earlier startup rule had applied to only one server form, but no dated incident is given.
    - Response: 8ea1015 (2026-10-01) — ADR-0141 built: every new server starts with a token
    - Rule text: "a new server (no token, no tracks) mints a token at first start" and "an existing tokenless server keeps serving and warns" and "Both images start through `python -m app.serve`, so a start-up rule cannot again apply to only one form."
    - First-pass coding: gate removal/loosening for existing tokenless servers + verification gate for new servers + explanation · trigger type not narrated · project-driven · reason recorded partly · purpose stated yes.

**8. Verdict.** M-lean. Repair episodes: 11 (promise, explanation, tempering, scope restriction, verification gate, gate removal/loosening).

**9. Self-verification.** Commits cited: 19 unique in 54 citation instances, 19/19 verified with dates against commits.tsv; all 11 episode response subjects and dates also matched. Quotes checked: 36/36 citation instances (32 unique) verified verbatim against history.patch after whitespace normalization across wrapped diff lines; zero unresolved. Corrections applied during the check: one ADR quotation restored, four quotation delimiters normalized, and five missing citation dates added. Coverage: the whole 4,451-line history.patch was read sequentially in three chunks (lines 1–1353, 1354–2900, 2901–4451), after commits.tsv was read in full.
