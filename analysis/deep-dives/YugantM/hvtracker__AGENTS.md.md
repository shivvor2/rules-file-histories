## 22. YugantM/hvtracker — `AGENTS.md` — 27 commits, 2026-05-15 → 2026-10-15

**Metadata.** Corpus rank 22 · 27 commits · 2026-05-15 → 2026-10-15 · triage class R · original top-30 · English rules text · raw sources used: history.patch, commits.tsv

**1. Introduction.** HVTracker is an AI-agent trust registry producing HVTrust scores and grades, implemented as FastAPI plus a static-site generator and deployed on Railway. Author 1 [1e89f4] authors all 27 commits; later commit trailers visibly credit several Claude models as co-authors, with Author 2 [9beab3] and Author 3 [a537d1] also appearing. Beginning as a title-swapped copy of CLAUDE.md, AGENTS.md becomes a session bootstrap containing conduct rules, verification and deployment gates, a code map, operational facts, and current project state for coding agents.

**2. Phase timeline.**
- 2026-05-23 → 2026-05-24: 1d8a0ed (2026-05-23) installs a generic caution-oriented LLM coding template in CLAUDE.md; a4ef0a5 (2026-05-24) copies it to AGENTS.md with only the title changed.
- 2026-07-02: f814277 (2026-07-02) replaces that template with a dense project bootstrap: PR and deploy rules, generated-output and scoring restrictions, three PR gates, a grep-first code map, compressed working-style rules, and Now/next state.
- 2026-07-02 → 2026-07-03: 2c60e01 (2026-07-02) records the owner-approved runtime-calibrated scoring cutover and its verification; 3cc3a6d (2026-07-03) retires Score Lab and generalizes the rank evidence-gate reference.
- 2026-07-05 → 2026-08-09: f212010 (2026-07-05) and e7b4013 (2026-07-05) document scoring defects, corrections, regression/evidence checks, and owner-visible symptoms; ecf5ef7 (2026-08-09) adds a long verify-feed incident explanation and usage-surface rules.
- 2026-09-23: 9d02249 (2026-09-23) moves milestone history out of the 51 KB bootstrap, mirrors the reduced CLAUDE.md, adds an owner-approved deployment runbook and predeploy checks, and introduces the measured-SEO restriction.
- 2026-09-24 → 2026-10-02: c157d31 (2026-09-24) restricts title/metadata changes to logged CTR batches; f876682 (2026-10-02) pauses listing batches with an indexing exit criterion; d9264d7 (2026-10-02) makes the gates a single script and extends render checking to PRs.
- 2026-10-03 → 2026-10-04: 6a28773 (2026-10-03) records the mass-lastmod incident and fingerprint rule; 670c691 (2026-10-04) adds a named pre-merge lastmod check after the script catches another mass-redating case.
- 2026-10-09 → 2026-10-15: 70ff756 (2026-10-09) and 928f99d (2026-10-15) record owner decisions lifting the listing pause for batches 3 and 4 before the stated criterion was met, while retaining it as guidance for later batches.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring — delegated to the agent, with mandatory evidence.** The bootstrap limits redundant inspection to "verify only what you change" (f814277, 2026-07-02), while completion remains gated by checks: "./scripts/gates.sh" is the one-command gate (d9264d7, 2026-10-02), and the working style requires "the gates before calling anything done" (9d02249, 2026-09-23). Production checks and the lastmod comparison add targeted monitoring rather than unrestricted re-reading.
- **Generating — delegated but bounded.** The agent may draft and implement code, but "Minimum code that solves the problem; no speculative features/abstractions." constrains generation (f814277, 2026-07-02). The earlier template also requires assumptions and alternatives to be surfaced rather than silently selected.
- **Selecting — consequential choices remain with the owner or an evidence procedure.** "Deploy only when the owner says so, only from `main`," reserves deployment selection to the owner (9d02249, 2026-09-23), and "Never change production rank without an evidence gate (upset review);" gates scoring selection on evidence (3cc3a6d, 2026-07-03). Listing exceptions are likewise recorded as owner decisions.
- **Implementing — agent-executed within a narrow PR path.** "One task = one branch = one PR off latest `main`." structures implementation (9d02249, 2026-09-23). Direct editing of generated artifacts is withdrawn with "Never hand-edit generated output" (f814277, 2026-07-02); implementation must go through the generator and re-render, then pass the gates.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** The original conduct template makes forward-looking commitments including "Don't assume. Don't hide confusion. Surface tradeoffs." (1d8a0ed, 2026-05-23); the later hard rules convert several into project-specific never/always obligations.
- **Explanation:** Incident entries preserve causal accounts, notably "root-caused the inflated live board to a COMPOUNDING bug" (e7b4013, 2026-07-05) and the deployment warning "refresh (that is how 22 Sep went wrong)." (9d02249, 2026-09-23).
- **Tempering:** The generic template calibrates autonomy by stating "Strong success criteria let you loop independently." and pairing weak criteria with constant clarification (1d8a0ed, 2026-05-23). No later statement explicitly lowers expectations of the agent's general competence.
- **Scope restriction:** Examples include "Monetization on hold (visa): no billing/paid-tier code." (f814277, 2026-07-02), bans on direct generated-output edits and snapshot deletion, the measured-SEO rule, and the listing pause.
- **Verification gate:** The file adds and strengthens PR tests, rank evidence review, owner-approved predeploy checks, PR render smoke, and finally "run `python scripts/lastmod_diff.py`" before template merges (670c691, 2026-10-04).
- **Gate removal/loosening:** The owner lifts the listing pause for batch 3 "before its criterion was met" (70ff756, 2026-10-09), then does the same for batch 4 (928f99d, 2026-10-15). This is a scoped exception, not complete removal: the criterion continues to guide later batches. The earlier statement that CI was not a gate describes the new PR policy rather than weakening a prior rule in this history.

**5. Violation types (Kim et al., 2004).** The narrated incidents are predominantly **competence violations**: repeated repository rediscovery, scoring formulas that clamp or compound incorrectly, a nightly job using the client-check writer, deployment during a refresh, render churn overwriting prior edits, and template/whitespace changes causing mass redating. The commit messages give technical causes and owner-visible symptoms; they do not establish that a coding agent caused each underlying defect. **No integrity violation is narrated**: prohibitions on silent reweights, unapproved deployment, unsupported completion claims, and exposure of identifying usage data are preventive norms, not accounts of an agent bypassing a check or hiding a failure.

**6. Axis and driver.** **R-lean.** The durable core allocates discretion through hard rules, working style, owner approval, scope bans, and completion gates; these are relationship-driven conduct controls. Much of the commit volume is nevertheless project-driven status bookkeeping and incident history in Now/next, so the file is not purely relational. The clearest relationship-driven repairs concern repository rediscovery, deployment conduct, and preservation of edits; scoring, feed, SEO, and lastmod episodes are primarily project-driven repairs encoded as operational knowledge.

**7. Repair episodes.**
1. **E1: Repeated repository rediscovery prompts a trusted bootstrap**
   - Trigger: f814277, 2026-07-02 — the commit message narrates agent sessions repeatedly re-discovering the repository and names token efficiency as the reason for replacement.
   - Response: f814277, 2026-07-02 — Rewrite CLAUDE.md/AGENTS.md as project bootstrap (token efficiency) (#85)
   - Rule text: "bootstrap: trust it instead of re-discovering the repo; verify only what you change." The same rewrite adds "Map — grep, don't read wholesale" plus hard rules and PR gates.
   - First-pass coding: promise + scope restriction + verification gate · competence/process failure · relationship-driven with project-specific content · reason recorded yes · purpose stated yes.
2. **E2: Clamped 100s and popularity-led ties trigger scoring hardening**
   - Trigger: f212010, 2026-07-05 — the owner report and technical cause are narrated: identical 100s had different ranks, and ties relied on highly fakeable signals.
   - Response: f212010, 2026-07-05 — Scoring v4.1: soft ceiling + evidence-first tie-break (fix "100s look rigged") (#107)
   - Rule text: "Ties break EVIDENCE-FIRST via `_rank_sort_key`" and "Hardening: MCP `declared` bonus +1.0→0"; the recorded comparison reports "0 agents move >10 ranks".
   - First-pass coding: explanation + verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.
3. **E3: Compounding calibration produces a regression lock**
   - Trigger: e7b4013, 2026-07-05 — the owner’s investigation of an excessively different leaderboard is narrated, followed by the finding that each render adjusted the prior calibrated score rather than a fresh base.
   - Response: e7b4013, 2026-07-05 — Fix compounding runtime calibration: re-derive from base each build (v4.2) (#110)
   - Rule text: the added entry says the regression test "locks non-compounding + idempotency." and emphasizes that the "LIVE board was wrong, not the corrected one."
   - First-pass coding: explanation + verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.
4. **E4: Nightly refreshes are separated from genuine user checks**
   - Trigger: ecf5ef7, 2026-08-09 — the commit narrates nightly restamping and incrementing of client-check fields, which made machine refreshes occupy the user-check feed and inflated counts.
   - Response: ecf5ef7, 2026-08-09 — Verify feed: stop the nightly refresh masquerading as user checks; add /live/ (#205)
   - Rule text: the incident entry records "Star data was never wrong (spot-checked vs GitHub)." and excludes "arguments, IPs, or anything identifying" from the new public feed.
   - First-pass coding: explanation + scope restriction · competence violation, not an integrity violation despite the masquerading metaphor · project-driven · reason recorded yes · purpose stated yes.
5. **E5: Title/metadata churn leads to a measured-batch restriction**
   - Trigger: not narrated (inferred) — the rule names a prior #114 churn lesson, but that event and its details are outside this patch.
   - Response: 9d02249, 2026-09-23 — Trim CLAUDE.md to a 5.7 KB bootstrap; history moves to docs/changelog.md (#234)
   - Rule text: "No `<title>`/meta-description changes except as a deliberate, measured SEO" continues as "batch (the #114 churn lesson)."
   - First-pass coding: scope restriction · competence violation inferred, details not narrated · project-driven with a conduct restriction · reason recorded partly · purpose stated yes.
6. **E6: Deployment during a refresh becomes a predeploy health gate**
   - Trigger: 9d02249, 2026-09-23 — the encoded runbook states that a deploy kills a running refresh and identifies this as the 22 Sep failure; the original incident commit is not in this patch.
   - Response: 9d02249, 2026-09-23 — Trim CLAUDE.md to a 5.7 KB bootstrap; history moves to docs/changelog.md (#234)
   - Rule text: "Check `/healthz` `refresh_in_progress` is false — a deploy kills a running" continues as "refresh (that is how 22 Sep went wrong)."
   - First-pass coding: explanation + verification gate · competence/process violation · relationship-driven deployment conduct grounded in a project incident · reason recorded yes · purpose stated yes.
7. **E7: Render churn overwrites prior edits, prompting a safer runnable gate**
   - Trigger: d9264d7, 2026-10-02 — the commit message narrates that the original script skipped restoring already-edited files after the render had overwritten them, losing the edits; it also moves render breakage detection before merge.
   - Response: d9264d7, 2026-10-02 — Make the gates runnable in one command, and render-check PRs (#319)
   - Rule text: "./scripts/gates.sh" replaces the command chain, and "CI runs the same on every PR" now includes render smoke except MCP-only changes.
   - First-pass coding: explanation + verification gate · competence violation · project-driven with protection of agent/human work · reason recorded yes · purpose stated yes.
8. **E8: Whitespace mass-redates 1,445 profiles, producing a lastmod rule**
   - Trigger: 6a28773, 2026-10-03 — the added rule explicitly records the 3 Oct mass-redating incident associated with #322.
   - Response: 6a28773, 2026-10-03 — Docs: record the OWASP/independence deploy (#322) and the lastmod rule it taught (#323)
   - Rule text: "surrounding whitespace counts (that re-dated 1,445 profiles on 3 Oct, #322)." The rule also explains when LASTMOD_FP_VERSION must be bumped and why lastmod-skip wrapping is insufficient.
   - First-pass coding: explanation + scope/process restriction · competence violation · project-driven · reason recorded yes · purpose stated yes.
9. **E9: A caught Jinja-comment redating case adds a pre-merge check**
   - Trigger: 670c691, 2026-10-04 — the commit message narrates that the new comparison script caught a Jinja comment in the same change that would have re-dated 1,723 pages.
   - Response: 670c691, 2026-10-04 — Phase 10 (A2): logged title tests for profiles and categories, and a lastmod check (#325)
   - Rule text: before merging a template change, "run `python scripts/lastmod_diff.py`"; the rule also records that a standalone Jinja comment affects dates.
   - First-pass coding: explanation + verification gate · competence near-miss caught before merge · project-driven · reason recorded yes · purpose stated yes.

**8. Verdict.** R-lean. Repair episodes: 9 (promise/scope restriction, explanation, verification gates).

**9. Self-verification.** Commits cited: 49/49 citation instances verified against commits.tsv, covering 16/16 unique seven-character hashes. Quotes checked: 33/33 quotation instances verified verbatim against history.patch, covering 30/30 unique quoted strings. All 9/9 episode response commits and full subjects verified against commits.tsv. Whole history.patch read sequentially (lines 1–1500 and 1501–1797); commits.tsv read fully. Output file verified present and non-empty.
