## 25. jkudish/librarium — `SKILL.md` — 26 commits, 2026-02-21 → 2026-09-11

**Metadata.** Corpus rank 25 · 26 commits · 2026-02-21 → 2026-09-11 · triage class R · original top-30 · English rules text · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** Librarium is a multi-provider research CLI whose skill file gives an agent a seven-phase workflow for choosing providers, dispatching queries, monitoring and retrieving results, and synthesizing an answer. Author 1 [8ac2b6] made 23 commits, Author 2 [7c6345] made two early provider commits, and Author 3 [190df4] made one provider-migration commit; four commit messages include `Co-authored-by: Amp`. The file is used as a triggered research skill and, from 7762c5b (2026-06-11), also documents direct agent integration through MCP.

**2. Phase timeline.**
- 6922c68 (2026-02-21) created the 92-line skill with prerequisites, a seven-phase research workflow, provider tiers, commands, output structure, and a citation-frequency confidence heuristic; 32cb5f9 (2026-02-21) added `/deep-research` as a trigger.
- f555d3a and b44ac19 (both 2026-02-23) renamed Perplexity presets and added raw Perplexity Search; b1bcca3 (2026-03-20) expanded the documented catalog to 17 providers. These were project-tracking edits.
- On 2026-06-11, 47b44ff through f9ea307 added report and export commands, cleanup, display-name selection, MCP integration, grounded answer synthesis, an explicitly ungrounded LLM tier, and spend guardrails; 7762c5b (2026-06-11) made agent use possible without shelling out, while f9ea307 (2026-06-11) added budget and preflight controls.
- 31c387a and 1c2bd4f (2026-07-29 and 2026-07-30) modernized providers and made LLM web search the default; 72c07df (2026-08-07) added answer-engine visibility plus correlated-evidence and zero-retention boundaries.
- e4f03e0 (2026-08-13) refreshed the v2 public contract and removed the citation-count confidence heuristic; c7ca30e, 2489709, and 417613e (2026-08-14 to 2026-08-23) migrated Perplexity, added Parallel Turbo, and excluded Tavily Research while updating catalog counts.
- b59b4c2 (2026-08-27) made v2 installation immutable and fail-closed in the skill; 641dac2 (2026-09-05) removed Parallel Chat after narrated incompatible responses and reduced the profile count.
- 2766cd1 and 0d683ee (both 2026-09-05) made `doctor` offline by default and removed custom-provider loading from offline checks; 11d15df (2026-09-11) added SerpBase counts and a specific logging/retention warning.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is delegated but bounded.** The agent must "Read the output files:" (6922c68, 2026-02-21), and retrieval is gated on observed completion: "Once the provider is observed complete, retrieve the terminal result:" (e4f03e0, 2026-08-13). Offline `doctor` and `ls` checks monitor configuration rather than proving connectivity.
- **Generating is delegated.** The agent synthesizes across providers, but the later rule constrains the inference it may generate: "Combine findings from multiple providers into a coherent answer. Record source
overlap and provenance, but do not convert a higher citation count into a
confidence score: shared collectors and repeated sources can make that evidence
correlated." (e4f03e0, 2026-08-13).
- **Selecting is shared.** The skill says "Select providers based on query type:" (6922c68, 2026-02-21) and supplies selection heuristics, while users can author groups: "`custom:<name>` for a user-authored group." (e4f03e0, 2026-08-13). Later rules require cost/credential confirmation before selecting `all` and justify durable profiles by latency and spend.
- **Implementing is delegated through CLI or MCP.** "Instead of shelling out to the CLI, agents can drive librarium over the Model Context Protocol with `librarium mcp` (stdio transport)." (7762c5b, 2026-06-11). The agent dispatches, waits, retrieves, exports, and synthesizes within the encoded cost and provider boundaries.
- **Human approval and environment gates retain control over risky implementation.** The agent must check "Before the first query in an orb, run `librarium --version` and require major
version 2." (b59b4c2, 2026-08-27). Live connectivity testing is conditional on explicit user intent: "`librarium doctor --live` only when the user explicitly wants live connectivity
tests; it makes provider network requests and may incur charges." (2766cd1, 2026-09-05).

**4. Repair strategies (de Visser et al., 2018).**
- **Promise and scope restriction.** b59b4c2 (2026-08-27) commits the agent to fail closed rather than substitute an older or mutable implementation: "Do not silently fall back to Librarium 1.x or install a mutable Git branch. If
npm has no v2 release yet, report that distribution blocker instead." The same release change adds a version-verification gate; 641dac2 (2026-09-05) separately removes a provider/profile scope after incompatibility.
- **Explanation and tempering.** The visibility rules explain why agreement is weak evidence: "Treat agreement among them as correlated visibility
evidence, not independent corroboration or parity with a particular logged-in
user." (72c07df, 2026-08-07). E1 tempers citation-count confidence; E3 explains the provider removal; 11d15df (2026-09-11) further tempers privacy expectations for SerpBase.
- **Verification gates.** The zero-retention rule initially requires fail-closed handling: "`options.zeroRetention`; a rejected retention request fails closed and is never
retried without the option." (72c07df, 2026-08-07). Spend controls require the dispatcher to "Stop launching providers once API-reported cost crosses the budget" (f9ea307, 2026-06-11), and E4/E5 gate live checks on explicit user intent. The spend and initial visibility controls are proactive calibration, not separate repair episodes, because no prior violation is narrated or clearly inferable.
- **Gate removal/loosening.** c7ca30e (2026-08-14) removes "Do not claim cross-process resumption" when the Perplexity migration moves those profiles into the durable tier. This is a capability-driven removal of a former claim restriction, not a trust-repair episode; no other clear loosening of a conduct gate is shown.

**5. Violation types (Kim et al., 2004).** No commit message narrates the coding agent violating a conduct rule. The one explicit failure is provider-level competence: 641dac2 (2026-09-05) cites "after repeated incompatible HTTP-success responses". E1 is an inferred competence/calibration problem because the original rule licensed an unsupported confidence inference, not a narrated integrity breach. E2 anticipates an integrity-type silent-fallback norm violation, while E4/E5 address inferred unrequested side effects and unsafe loading; the history does not say that an agent actually performed those acts.

**6. Axis and driver.** **M-lean.** The artifact is agent-facing conduct guidance, but most commits track providers, commands, catalog counts, output formats, and CLI capabilities rather than repairing a human–agent relationship. Relationship-driven calibration and safety changes become prominent from 72c07df (2026-08-07) onward, especially in E1–E5; the dominant earlier driver is project maintenance and feature growth.

**7. Repair episodes.**
1. **E1: Citation frequency stopped being a confidence proxy**
   - Trigger: not narrated (inferred). 6922c68 (2026-02-21) encoded citation frequency as confidence; e4f03e0 (2026-08-13) reversed that rule, making the earlier calibration failure inferable but not narrating an incident.
   - Response: e4f03e0 (2026-08-13) — docs: refresh v2 public contract
   - Rule text: Removed: "Combine findings from multiple providers into a coherent answer. Cross-reference sources that appear across multiple providers (higher citation count = higher confidence)." Added: "Combine findings from multiple providers into a coherent answer. Record source
overlap and provenance, but do not convert a higher citation count into a
confidence score: shared collectors and repeated sources can make that evidence
correlated."
   - First-pass coding: tempering + explanation · inferred competence/calibration violation · relationship-driven · reason recorded: title only · purpose stated: yes.
2. **E2: Silent CLI fallback was prohibited**
   - Trigger: not narrated as a prior agent incident (inferred). b59b4c2 (2026-08-27) narrates fail-closed setup on the wrong CLI major and immutable installation; the new agent-facing prohibition makes silent fallback the inferred integrity risk.
   - Response: b59b4c2 (2026-08-27) — feat: finalize Librarium v2 for immutable certification (#154)
   - Rule text: "Before the first query in an orb, run `librarium --version` and require major
version 2." and "Do not silently fall back to Librarium 1.x or install a mutable Git branch. If
npm has no v2 release yet, report that distribution blocker instead."
   - First-pass coding: promise + scope restriction + verification gate · inferred integrity violation · mixed project-driven release hardening and relationship-driven agent control · reason recorded: yes · purpose stated: yes.
3. **E3: Incompatible Parallel Chat support was withdrawn**
   - Trigger: narrated by 641dac2 (2026-09-05): "Remove the Chat-only adapter, options, catalog and binding declarations, pricing, benchmark targets, and public claims after repeated incompatible HTTP-success responses."
   - Response: 641dac2 (2026-09-05) — fix(parallel): remove beta chat from v2 shipping support
   - Rule text: The catalog contract changed from "There are 33 built-in providers and 40 implemented profiles." to "There are 33 built-in providers and 39 implemented profiles." The commit message supplies the broader removal; the skill diff itself changes the implemented-profile count.
   - First-pass coding: scope restriction + explanation · narrated provider-competence violation · project-driven with a trust-calibration effect · reason recorded: yes · purpose stated: yes.
4. **E4: Doctor was made offline unless live testing was explicitly wanted**
   - Trigger: not narrated as an observed incident (inferred). 2766cd1 (2026-09-05) identifies live-by-default behavior in its title; the response text identifies network requests and possible charges as the relevant side effects.
   - Response: 2766cd1 (2026-09-05) — fix(cli): make doctor offline by default
   - Rule text: "| `librarium doctor` | Check provider configuration and credential presence offline |" and "`librarium doctor --live` only when the user explicitly wants live connectivity
tests; it makes provider network requests and may incur charges."
   - First-pass coding: scope restriction + verification gate + tempering · inferred integrity/safety-boundary violation · relationship-driven · reason recorded: title only · purpose stated: yes.
5. **E5: Offline doctor stopped loading custom provider code**
   - Trigger: not narrated as an observed incident (inferred). 0d683ee (2026-09-05) identifies provider loading during offline doctor in its title; the rule response distinguishes offline configuration inspection from live loading of trusted custom providers.
   - Response: 0d683ee (2026-09-05) — fix(cli): avoid provider loading in offline doctor
   - Rule text: "configuration and credential presence, not authentication or connectivity, and
does not load configured custom provider code. Use `librarium doctor --live`
only when the user explicitly wants live connectivity tests; it loads trusted
custom providers, makes provider network requests, and may incur charges."
   - First-pass coding: scope restriction + explanation + tempering · inferred competence/safety-boundary violation · relationship-driven · reason recorded: title only · purpose stated: yes.

**8. Verdict.** M-lean. Repair episodes: 5 (tempering, explanation, promise, scope restriction, verification gate).

**9. Self-verification.** Commits cited: 20 unique (50 hash mentions), all verified against `commits.tsv`; all 28 hash–date pairs matched. Quotes checked: 24 occurrences (20 distinct), all verified verbatim against `history.patch`. Coverage: all 1,220 lines of `history.patch` read in two sequential chunks after reading all 26 rows of `commits.tsv`; all five episode response commits and their full subjects checked against the commit map. Output file confirmed non-empty.
