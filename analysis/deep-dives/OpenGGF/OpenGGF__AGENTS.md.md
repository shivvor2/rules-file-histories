## 02. OpenGGF/OpenGGF — `AGENTS.md` — 144 commits, 2025-06-09 → 2026-09-11

**Metadata.** Corpus rank 02 · 144 commits · 2025-06-09 → 2026-09-11 · triage class M · original top-30 · language of rules text: English · raw sources used: history.patch, commits.tsv

**1. Introduction.** OpenGGF is an alpha Java 21 engine reimplementing Sonic 1, 2, and 3&K from user-supplied ROMs for research and preservation, with pixel-for-pixel behavioral accuracy as its central purpose. Author 2 [69a320] wrote 131 commits, Author 1 [db0052] wrote 11, and google-labs-jules[bot] wrote 2 (1.4%); many later commit messages also carry Claude co-author trailers. The file began as guidance for future Codex agents, broadened to AI agents, and became the always-loaded operational entry point mirrored with CLAUDE.md, with domain procedures delegated to mirrored skills and on-demand references.

**2. Phase timeline.**
- **Foundation, b58fc7e (2025-06-09).** The initial 30-line file supplied project identity, entry point, Maven commands, ROM expectations, packages, tests, dependencies, and an accuracy goal for future Codex agents.
- **Mission and first conduct rules, 9f5bdaa (2025-11-24), 57439fe (2025-11-27), dafff233 (2025-11-27).** Jules expanded mission/status and added branch naming, manager-class structure, terminology, skipped-test expectations, and newline discipline; Author 1 then emphasized pixel-for-pixel physics.
- **Tooling and architecture accumulation, dcfb11c (2026-01-13) through 6a13b3b (2026-02-04).** RomOffsetFinder, multi-game/object guidance, art-loading rules, centre-coordinate semantics, consolidated managers, and HeadlessTestRunner made the file a substantial implementation manual.
- **Hard boundaries emerge, e483cb2 (2026-03-25), 49db360 (2026-04-18), fcb59a9 (2026-04-19), 214f7b8 (2026-04-26).** Two-tier service architecture was followed by enforced documentation trailers, a repeated-failure ROM-only asset prohibition, and the comparison-only trace-replay workflow.
- **Delivery focus and first major compression, 52a464f (2026-05-13), 4bc3fac (2026-05-26), e9cdf14 (2026-05-30), 46a7621 (2026-06-03).** S3K playable routes displaced broad migration as the priority; derivable material was trimmed while load-bearing rules remained; local hook enforcement was repaired; an over-absolute S3K address rule was loosened with verification.
- **Guarded workflow and progressive disclosure, c84e0bf (2026-07-03), 7bc3c71 (2026-07-24), 2ae8342 (2026-07-24), 5313355 (2026-07-25).** Rewind coverage gained a general guard, the file was reduced to seven explicit hard rules plus on-demand references, JDK 21 became a fail-fast check, and uncompressed trace fixtures were prohibited and guarded.
- **Evidence rules and test-session churn, a0379da (2026-07-31) through 671b345 (2026-08-28).** The hardware-timing exception was repeatedly clarified, any-BK2 generalization and FixBugs=0 became mandatory, test wrappers/storage/evidence rules expanded and were then replaced by direct Maven, and absolute ROM paths plus skip inspection were required.
- **Simplification and gate recalibration, ab8a76b (2026-09-05), 6ecd859 (2026-09-07), e9101b6 (2026-09-07), 37aeb6b (2026-09-11).** A 419-line version was compressed to 159 lines while preserving core invariants; unread CI gates and a cosmetic README gate were loosened with local verification retained; automatic master publishing gained a final confirmation requirement.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is delegated to the agent but made evidence-producing and independently gated.** The agent must run builds/tests, inspect source and disassembly, identify ROMs, check skips, and consult guards. The current rule says to "Attribute results to the command, commit, and completed run; inspect skips." (ab8a76b, 2026-09-05). Release reporting is further gated: "Confirm the release and downloads before reporting that it shipped." (37aeb6b, 2026-09-11). Thus the agent monitors, but completion claims require retained evidence rather than its own unchecked judgment.
- **Generating is delegated with procedural support and little ceremony for routine work.** Skills and references support plans and implementations, while "Routine implementation choices do not need a planning ceremony or another approval." (ab8a76b, 2026-09-05). The agent may generate code and ordinary implementation choices; larger purposes remain bounded by project priorities and user instructions.
- **Selecting is shared and tightly scoped.** The agent selects concrete mechanisms inside semantic, ROM-backed boundaries: "Shared runtime code consumes semantic rules, not game/zone-name carve-outs." (ab8a76b, 2026-09-05). Work selection follows maintainers' playable-route priorities, and "User instructions override skill workflow defaults." (ab8a76b, 2026-09-05), leaving goal and delivery selection with the user while routine technical selection remains with the agent.
- **Implementing is delegated end-to-end only within authorization and delivery gates.** "Carry authorized work through verification and the user's delivery flow." (ab8a76b, 2026-09-05). The agent may edit, test, document, branch, and prepare releases, but it must preserve unrelated changes, use isolated worktrees, obey hooks, never use --no-verify, and avoid switching the main workspace branch. Implementation is therefore agent-owned, while integration authority and acceptance remain human-gated.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise and scope restriction** appear most clearly after the repeated art-source failure: "Do **not** read runtime asset bytes from checked-in disassembly/reference files under `docs/` as a fallback." (fcb59a9, 2026-04-19). Similar discretion withdrawals prohibit trace-state hydration, fixture/route/frame special cases, singleton access, direct map mutation, uncompressed fixtures, and --no-verify.
- **Explanation and tempering** recur when rules had been too broad or misleading. The S3K address rule became "S3 standalone is a rare, verified fallback" (46a7621, 2026-06-03), and the July rightsizing separated non-negotiables from guidance: "Everything else in this file is guidance you can weigh against the situation in front of you." (7bc3c71, 2026-07-24). These changes calibrate rather than simply increase reliance.
- **Verification gates** are the dominant repair: JDK validation, ROM hashes and absolute paths, skip counts, disassembly citations, any-BK2 acceptance, structural guards, compressed-fixture guards, session manifests, and local full-suite requirements. The strongest general statement is "a green fixture proves the fixture." (d3a6852, 2026-08-06), which rejects test success alone as evidence of general correctness.
- **Gate removal or loosening** is explicit. The S3-half prohibition gained a verified fallback (46a7621, 2026-06-03); the mandatory test-session wrapper was replaced by "OpenGGF uses Maven directly." (572a5cc, 2026-08-27), with no failure reason narrated; unread push-time structural guards moved to PR/manual runs while local guards remained mandatory (6ecd859, 2026-09-07); and the README merge requirement became "most merges leave it alone, and no hook requires it." (e9101b6, 2026-09-07). These are reverse repairs against ineffective or over-broad gates, not simple withdrawals of all verification.

**5. Violation types (Kim et al., 2004).** Competence violations dominate the narration: wrong coordinate APIs, an over-absolute address rule, static rewind state missed by capture, a wrong JDK producing phantom regressions, oversized trace artifacts, an overly narrow timing rule causing a correct change to be reverted, fixture-fitted constants, wrong zone/coverage documentation, and noisy CI that ceased to function as a gate. The clearest integrity violation is the repeated disassembly art retrieval: "It seriously tried to do it again." (fcb59a9, 2026-04-19), followed by withdrawal of that source from agent discretion. Cosmetic README edits made solely to satisfy a gate show ritual compliance, but the history frames the gate as defective rather than narrating deliberate agent deception. No hidden failure, intentional --no-verify bypass, or fabricated test result is narrated.

**6. Axis and driver.** **M-lean.** Much of the 144-commit history is project-driven: architecture maps, new tools, release names, ROM details, framework ownership, S3K route priorities, and corrections that track code. It is nevertheless strongly relationship-driven at the trust boundary: repeated agent mistakes produce scope restrictions, source-of-truth rules, evidence gates, mirrored guidance, and later loosening when those rules become over-constraining or unread. The dominant pattern is therefore project maintenance mixed with iterative calibration of agent discretion and verification, not conduct alone or project facts alone.

**7. Repair episodes.**

1. **E1: Coordinate API confusion becomes an explicit centre-coordinate rule**
   - Trigger: Not narrated as a specific incident (inferred). The response subject says to avoid getX/getY for ROM positions, and the encoded rule records approximately 19-pixel vertical errors; no particular prior commit or session is identified.
   - Response: 37e0d45 (2026-01-21) — "Update agent guidance to avoid use of player getX and getY when modelling x_pos and y_pos, preferring getCentreX and Y instead"
   - Rule text: "**Always use center coordinates** for object collision checks to match ROM behavior. Using top-left creates ~19 pixel vertical offset errors."
   - First-pass coding: Scope restriction + explanation · competence · relationship-driven · reason recorded partly (problem and consequence, no incident) · purpose stated yes.

2. **E2: Repeated disassembly-art retrieval triggers a ROM-only hard rule**
   - Trigger: Directly narrated in fcb59a9 (2026-04-19): the agent had tried the prohibited retrieval again. The earlier event is not separately identified.
   - Response: fcb59a9 (2026-04-19) — "It seriously tried to do it again. Updating agent instructions to explicitly prohibit retrieving art from the disassembly."
   - Rule text: "Do **not** read runtime asset bytes from checked-in disassembly/reference files under `docs/` as a fallback." It adds the forward route as well: "If a ROM-backed source is missing, find or verify the ROM address/path instead of loading from `docs/`."
   - First-pass coding: Promise + scope restriction · integrity (repeated breach of a known source boundary) · relationship-driven · reason recorded yes · purpose stated yes.

3. **E3: Manual-only hooks left the documentation gate unenforced**
   - Trigger: Directly narrated in e9cdf14 (2026-05-30): the previous manual-only setup was identified as the main reason the gate was not enforced locally.
   - Response: e9cdf14 (2026-05-30) — "build(hooks): auto-install commit-policy hooks on Maven build"
   - Rule text: "A Maven build auto-installs them during the `validate` phase by pointing `core.hooksPath` at `.githooks`"
   - First-pass coding: Verification gate · competence/process failure (no deliberate bypass narrated) · relationship-driven · reason recorded yes · purpose stated yes.

4. **E4: S&K-only address guidance caused looping and had to admit a verified exception**
   - Trigger: Directly narrated in 46a7621 (2026-06-03): the old guidance was too absolute; some runtime objects genuinely use S3-half assets, so an agent could loop searching for a nonexistent S&K equivalent.
   - Response: 46a7621 (2026-06-03) — "fix(tools): document S3-half fallback for S3K assets; correct the S&K-address record"
   - Rule text: "**Prefer S&K-side addresses — S3 standalone is a rare, verified fallback:**" and "If an object has genuinely no S&K equivalent, it may reference the `s3.asm` asset directly — use that after verifying (rare; don't loop)."
   - First-pass coding: Gate loosening + scope restriction + verification gate · competence · project-driven · reason recorded yes · purpose stated yes.

5. **E5: A rewind desync exposes a whole class of uncaptured static managers**
   - Trigger: Directly narrated in c84e0bf (2026-07-03): an unregistered level-trigger array stayed triggered after backward seek while object fields rolled back; the new analyzer found analogous HCZ and S2 gaps.
   - Response: c84e0bf (2026-07-03) — "fix(rewind): register S3K/S2 level-trigger arrays and HCZ static managers with rewind"
   - Rule text: "Fix by adding a `RewindSnapshottable` adapter (see `Sonic3kLevelTriggerStaticAdapter`) and registering it via the owning `AbstractLevelEventManager#extraRewindAdapters()`."
   - First-pass coding: Verification gate + explanation · competence · project-driven · reason recorded yes · purpose stated yes.

6. **E6: A newer JDK manufactured hundreds of plausible test failures**
   - Trigger: Directly narrated in 2ae8342 (2026-07-24): Maven on JDK 26 produced 218–227 failing classes, churning between runs and indistinguishable from real regressions, against 14 stable failures on JDK 21.
   - Response: 2ae8342 (2026-07-24) — "build: fail fast when the build JDK is not 21"
   - Rule text: "`mvn -v` is the check that matters" and "The build fails fast at `validate` if the JVM is wrong."
   - First-pass coding: Verification gate + explanation · competence · project-driven · reason recorded yes · purpose stated yes.

7. **E7: Prior oversized trace commits produce capture-side and repository-side gates**
   - Trigger: Directly narrated in 5313355 (2026-07-25): hook-enabled full runs had previously breached the uncompressed-payload limit; measured complete-run streams exceeded GitHub's 100 MB hard limit before compression.
   - Response: 5313355 (2026-07-25) — "feat(trace): compress trace payloads at capture and guard the fixture tree"
   - Rule text: "Never commit an uncompressed trace payload (`physics*.csv`, `aux_state*.jsonl`)" and "Enforced by `TestTraceFixtureCompressionGuard`."
   - First-pass coding: Scope restriction + verification gate · competence/process failure (intent not narrated) · project-driven · reason recorded yes · purpose stated yes.

8. **E8: Hardware-timing documentation repeatedly misdirects implementation and review**
   - Trigger: Directly narrated in a0379da (2026-07-31): a correct S2 delay latch was reverted because the rule read as S3K-only and as forbidding all recorded timing. Later, 3baf68e (2026-08-20) says disagreement among three sources mis-briefed a round on a stale gate, and 4e1c7e4 (2026-08-20) identifies an ambiguous constraint and an overly narrow litmus test introduced earlier that day.
   - Response: a0379da (2026-07-31) — "docs(agents): hard rule 4 states the cross-game timing exception"; 3baf68e (2026-08-20) — "docs: reconcile the hardware-timing contract's coverage claims"; 4e1c7e4 (2026-08-20) — "docs: scope hard rule 4's guardrails to both shapes, and widen its litmus test"
   - Rule text: The first response distinguishes scheduling from gameplay: "The test is whether the change only affects *when* real, engine-created work becomes ready; anything deciding *what* happens is outside the exception however well the ROM behaviour is cited." The coverage correction says "Contract scope, implementation and fixture coverage are three different things" and the final clarification begins "*Both shapes.* The exception must not use physics/aux comparison data, carry gameplay values"
   - First-pass coding: Explanation + gate loosening + verification gate · competence · project-driven with direct relationship effects · reason recorded yes · purpose stated yes.

9. **E9: Green-fixture compliance is redefined as any-BK2 generalization**
   - Trigger: Directly narrated in d3a6852 (2026-08-06): rule 3 had not explained its purpose, so a constant fitted to a fixture's own rows could appear compliant whenever the suite was green.
   - Response: d3a6852 (2026-08-06) — "docs: state the any-BK2 acceptance bar in the trace hard rule"
   - Rule text: "**The bar is any BK2, not this BK2.**" and "a green fixture proves the fixture." The landed value must instead be "traceable to the ROM routine that owns it and cited there."
   - First-pass coding: Explanation + verification gate + scope restriction · competence · relationship-driven · reason recorded yes · purpose stated yes.

10. **E10: An incorrect zone-axis rule threatened to mis-scope later fixtures**
    - Trigger: Directly narrated in 4ed6ff4 (2026-08-16): an audit of the author's own scope gate found that six names had been assigned to seven IDs, swallowing FBZ=4; current globs were unaffected, but the rule would have mis-scoped the next fixture.
    - Response: 4ed6ff4 (2026-08-16) — "docs: correct the release-6 zone axis -- FBZ is zone 4, inside 0-6"
    - Rule text: "**Zone ids 0-6 are seven ids, not six: FBZ is 4** (`Sonic3kZoneIds.java`)." It also instructs the agent to "cite the routine that owns the question you are asking."
    - First-pass coding: Explanation + verification gate · competence · project-driven · reason recorded yes · purpose stated yes.

11. **E11: Wrong ROM paths make green runs uninformative**
    - Trigger: Not narrated as a specific incident (inferred). The commit calls absolute ROM paths a lesson, and the encoded rule explains that wrong relative paths silently disable ROM-gated classes; the earlier 2ae8342 account of ROM-class behavior was itself corrected here.
    - Response: 671b345 (2026-08-28) — "docs: make the 0.6 release narrative match measured state"
    - Rule text: "So a green run with a wrong path proves nothing" and "Check the skip count against the expected total before trusting a result."
    - First-pass coding: Verification gate + explanation · competence/evidence-discipline risk (no deceptive claim narrated) · relationship-driven · reason recorded partly · purpose stated yes.

12. **E12: Noisy CI becomes an unread gate, so push gates shrink and local evidence expands**
    - Trigger: Directly narrated in d60e9b (2026-09-07): roughly half an hour of mail per merge and recurring upkeep failures meant mail stopped being read. 6ecd859 then states that nine minutes of guards produced mail nobody read and that an unread gate is not a gate.
    - Response: d60e9b (2026-09-07) — "ci: make branch pushes run a bounded smoke suite"; 6ecd859 (2026-09-07) — "ci: take the structural guards off the push path"
    - Rule text: "`smoke` does not select the structural guards, so run both the full suite and `-Pguards` locally before delivery -- a red guard on develop will not surface on its own."
    - First-pass coding: Gate removal/loosening + replacement verification gate · competence/process failure · project-driven · reason recorded yes · purpose stated yes.

13. **E13: A mandatory README gate generated ritual edits instead of useful documentation**
    - Trigger: Directly narrated in e9101b6 (2026-09-07): validators refused develop merges without README changes, so merges accumulated a paragraph each or edited a word merely to satisfy the gate.
    - Response: e9101b6 (2026-09-07) — "chore(policy): stop requiring a README change on every develop merge"
    - Rule text: "A merge into `develop` touches the README release section only when it adds or changes a version theme; most merges leave it alone, and no hook requires it."
    - First-pass coding: Gate removal + explanation · competence/process failure (perverse gate design, not narrated agent deceit) · project-driven · reason recorded yes · purpose stated yes.

**8. Verdict.** M-lean. Repair episodes: 13 (scope restriction, explanation, verification gates, gate loosening/removal, and promises).

**9. Self-verification.** 29 distinct commits cited / 29 verified against commits.tsv; 52 quoted passages (50 unique) / 52 verified verbatim against history.patch after removing diff markers and normalizing only line wrapping; 15 episode-response subjects / 15 matched in full to their cited hash and date. Coverage: the entire 9,395-line history.patch was read sequentially in seven chunks (lines 1–9395), and all 144 commits.tsv rows were read before the patch. Duplicate commits with identical timestamps/diffs were retained in the 144-commit metadata count but not double-counted as separate repair episodes.
