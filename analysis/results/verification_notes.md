# Human worksheet verification — 2026-12-01

## Mechanical QC
- All rule/episode/outcome commit hashes exist in the corresponding commits.tsv. No missing EC deciding parts, no UL-Y missing evidence class.
- Censored outcomes added: artemis R4/R6/R7; boxel R3/R6/R8/R10. All other rules already had outcome rows.
- artemis E1/E2 summaries were empty; filled and marked open for review.

## OPC #16 (4a9af446, v4.8.0)
Not an episode — Mark's call confirmed. The commit is a feature release (deal_guard.py pre-checker, redteam role, survival rules distilled from a practitioner's long-form piece). No failure is narrated. The red-team gate's rationale "防「看似合理其实错」的结论蒙混过关" is a risk named in advance, which the codebook excludes from stated triggers. R21 in the final file is this new survival-rules addition, not the old 默认拓扑 duplicate; R1 correctly carries the 默认拓扑 revision outcome at 9fd57af.

## Artemis episode corrections (applied, marked open)
- **E1 (b624451a, exec-plan vs OpenSpec split):** trigger changed to Not stated (inferred) — the commit only clarifies the division of labor, no event. Code 5 changed to Partly (goal only). Relationship and Verification gate (+ scope limit) kept.
- **E2 (91de3883, feature-spec requirement):** trigger changed to Not stated (inferred; "agent" dropped). Code 4 changed Project → Relationship (step 2: the response changes what the agent must do). Code 2 changed from Promise to Verification gate primary (automatic: check-feature-specs.sh, check-spec-driven-delivery-chain.sh) + scope limit. Code 5 = No kept (subject names a feature, not a problem).

## Agreement (post-correction)
- 98 matched rule pairs across 7 files (124 human rules, 477 machine rules in scope; 26 human-only, 380 machine-only).
- Overall: EC 0.622, deciding part 0.541, purpose 0.806, UL 0.806, UL evidence class 0.847.
- Episodes: 3 human vs 35 machine; only boxel E1 matched. Episode-level agreement is not reportable as a reliability estimate; machine-only episodes are a descriptive asymmetry to discuss, not errors to import.
