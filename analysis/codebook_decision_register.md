# Codebook v1 — decision register for Mark's ratification
Godolphin-bot · Nov 28, 2026 · resolves all gray areas and open questions in the v1 sketch

Status: **RATIFIED by Mark (Nov 28)** — all of section A, all gray areas (no additions), all proposals as written, including the refined A4 boundary. Verification: every worked example in the sketch independently re-verified (Claude's `verify_examples.py`: **0 failures on all 108 checks**). The two P7 mis-citations in the published dives are corrected and re-gated. Below: the resolution for every open item. The codebook is not frozen until the clean v1 is produced and Mark extends it.

## A. The five decisions that shape the instrument

**A1. Empty compliance: adopt Option A (criterion-based).** EC1 (an act or artifact satisfies the rule) + EC2 (no condition on the result). It is mechanical, machine-appliable, and avoids Option B's circularity with prediction E2 (purpose-stated rules being less often met in letter only). Option B is rejected.

**A2. Unchecked loosening: adopt Variant B (broad).** YES unless the history up to the loosening shows (i) evidence of the agent's improved reliability, (ii) a verified migration to another named running check, or (iii) a stated audit/measurement showing the guarded failure does not or cannot occur. Variant S would flag nearly every loosening and carry no information. The "never counts" list stands: cost alone, owner preference, unverified harness claims, agent promises, co-author lines.

**A3. P6 (truncated input): accepted, non-negotiable.** Both flags are coded from the history cut at the first-appearance commit; the outcome window is coded separately. This is what keeps the test non-circular. Record the input hash per run.

**A4. P1 (episode boundary): accepted in refined form (v2, after Mark's question).** The boundary is the response's FUNCTION, not its grammatical form. An episode requires (1) a trigger tied to the agent's work (narrated or inferable from the history) and (2) a response plausibly directed at preventing recurrence. The response may be an instruction/constraint **or information** (a directory map, a command table, a "where things live" note added because the agent failed for lack of that knowledge). A product-behavior-only change with no agent-failure link is a project update, not an episode. When the trigger is not stated, default conservative: count only if the response contains an instruction/constraint, or the response content itself names the failure it addresses (diary-style rules). Rationale: information given to the agent changes what it can be relied on to do (Lee and See's process/purpose transparency), so informational responses belong in the repair frame when they follow a failure; excluding them would be a form-based artifact, not a construct-based boundary. Consequence: the recount applies this rule uniformly — indian-fakedata's product-library fixes remain exposed, while information-as-repair cases in project-leaning files are examined rather than auto-dropped. Replacements, if any file falls to zero: sequencer, then ALAS-NieRMHY.

**A5. P2 (purpose-stated field): accepted.** A rule-level yes/no field coded at first appearance, presented next to the flags, not as a sixth code. Required for prediction E2.

## B. Gray-area register (G1–G19)

**Code-number map (the sketch numbers its code sections, so Code N = sketch §N):**
- **Code 1** = §1 "Who does what" (function allocation)
- **Code 2** = §2 "Repair move"
- **Code 3** = §3 "Trigger"
- **Code 4** = §4 "Driver"
- **Code 5** = §5 "Reason recorded"
- The two flags live in §6; "6.2" = empty compliance, "6.3" = unchecked loosening, "6.4" = outcome window/revision/reversion.

| ID | Where (sketch section → rule title) | Resolution |
|---|---|---|
| G1 | Code 1 → Exclusion rules → 2 (product behavior at run time) | Pure product behavior is not an allocation. Code 1 applies only to instructions directed at the coding agent (biomelab 5972a2a: excluded from Code 1, noted as project content). |
| G2 | Code 1 → Decision notes → 5 (self-applied threshold) | A threshold the agent applies to itself is "held by the agent (conditional)", not "gated". A gate needs a mechanism outside the agent's own judgment. |
| G3 | Code 1 → Decision notes → 7 (shared checking) | No fourth holder. Shared checking is recorded "gated (automatic: mechanism, then human review)". Value set stays small. |
| G4 | Code 2 → Subtype decisions → Tempering (G4 breadth) | Tempering adopted in the wide sense (evidence, tools, capabilities, metrics, enforcement status), provided the rule explicitly lowers reliance. |
| G5 | Code 2 → Exclusion rules → 3 (move to another file) | Named-destination relocations are not loosening, even when the destination's content is not visible in this history. Record "relocated (destination not visible)" as an outcome type, not as unchecked loosening. |
| G6 | Code 2 → Decision notes → 2 (choosing the primary move) | Precedence order accepted (loosening first so the flag never misses one; explanation last). |
| G7 | Code 2 → Decision notes → 4 (approval versus evidence) | Approvals are Scope limit with Code 1 "gated (approval)"; "gate" means evidence only. Accepted. |
| G8 | Code 2 → Decision notes → 5 ("never" rules) | "Never" rules split by object: area of action → Scope limit; way of working → Promise. Combined records allowed. |
| G9 | Code 3 → Decision notes → 1 (false success reports) + Integrity worked example | False clean reports: code by the stated mechanism. A broken instrument producing a false green is Competence (tool) — arm6309 8b764c1 is Competence (tool). Integrity requires a stated pre-existing norm and an act against it; a commit message stating the prohibition counts (no need for a visible earlier rule in the file). |
| G10 | Code 4 → Decision notes → 1 (project trigger, conduct-shaped response) | Driver is trigger-first, response second. Accepted. Divergence from some first-pass reading codes is expected and documented at re-coding, not treated as error. |
| G11 | Code 5 → Exclusion rules → 1 (K4 hidden reason) | K4 test accepted: if the commit subject does not mention the rule or its problem, a reason buried inside counts as "No (note)". K4 identified in the pilot docx: kraftbj "A loosening hidden inside another commit" (ban → explained hazard). |
| G12 | Code 2 → Inclusion rules → 7 (what counts as loosening) | A changed authorizer counts as loosening (user → agent reduces external control). No gated example required for the definition to stand. |
| G13 | §6.2 → Gray areas (approval conditions) | Approval conditions are outside empty compliance: "explicit approval" is a property of the result, so EC2 fails and the rule is not flagged. |
| G14 | §6.2 → Gray areas (stated observable purpose) | A stated observable purpose does not count as a result condition unless the rule also requires checking that outcome. |
| G15 | §6.3 → Points for Mark's decision (project-driven loosenings) | The unchecked-loosening flag covers only rules governing the agent's own work. Project-only loosenings (crawl queues, removed build tools) are recorded but excluded from the main-test flag analysis. |
| G16 | §6.3 + Code 2 → Exclusion 3 (relocations) | Same as G5: named-destination relocations are not unchecked loosening. |
| G17 | §6.4 → Gray areas (translation) | Translation is a revision only when it changes operative meaning; a pure language swap is cosmetic. Outcome coding may use later commits (P6 truncation applies to flags, not outcomes). |
| G18 | §6.4 → Gray areas (relocated outcome) | "Relocated (named destination)" added as an outcome type; the main test is reported with and without relocations. |
| G19 | §6.4 → Gray areas (outcome of a loosened version) | For unchecked-loosening versions, the outcome is any subsequent substantive revision (tightening, further loosening, or removal). For empty-compliance rules, the outcome is revision or reversion as written in the paper. |

## C. Proposals (P1–P7)

- **P1:** accepted in the refined A4 form (function, not form: instruction OR information linked to an agent failure), with the recount and any resulting replacements.
- **P2:** accepted (see A5).
- **P3:** keep owner choice as the qualifier "Not stated (owner preference stated)". Do not add a sixth trigger value.
- **P4:** formalize "(automatic: mechanism)" and "(approval: who)" as qualifiers on "gated". No new holder values.
- **P5:** accepted as episode-level qualifiers: approval generalized, authorizer drift, relocated, fleet.
- **P6:** accepted (see A3).
- **P7:** accepted. The gate is now: quoted response rule text must be added (or deleted) in the cited commit. The two known violations in published dives are fixed in this commit (cardinal E5: line predates the response, added in 3606fea; bess-manager E1: line added earlier the same day in 8143a9d, not in 38921f5).

## D. Sketch notes (M1–M12)

- **M1 (H3):** use the draft's prediction tags [E1]/[E2]. The "matters for H3" sentence in section 0 is reworded to "matters for the co-author analysis noted in Limitations" or deleted at freeze. Confirmed: draft v2 has no H3.
- **M2:** covered by P2 (A5).
- **M3:** resolved. 30 episode-bearing members (29 originals + biomelab), rl-agent-for-fun retained as contrast. The paper's wording becomes "29 of the 30 most-revised conduct and mixed files plus the next file in rank order (24–256 commits)".
- **M4:** Tempering adopted. Code 2 has six values; the number of codes stays five. Appendix D.2 examples need no change.
- **M5 (blindness, final wording, first person, parallel):** "I code the assigned histories in the seeded order without seeing the machine coding of those histories. Machine coding runs in parallel; I do not see any machine output for a file until my coding of that file is complete. I have read the discovery readings and the codebook's worked examples, which quote derivation files. No one, human or model, has read the test files."
- **M6:** keep rl-agent-for-fun in the recode frame. Derivation membership and coding eligibility are different things; coding a zero-episode file is still informative. No redraw.
- **M7:** O2 = OpenGGF 6ecd859 and B2 = bess-manager 0579ffb confirmed by the commit content. K2 = kraftbj 9473c57 accepted. K4 confirmed from the pilot docx (see G11).
- **M8:** canonical terms are the codebook's: "scope limit" (not scope restriction), "gate removed or narrowed" (not gate removal/loosening), Code 5 separates message from rule text. First-pass reading codes are not copied into Code 5.
- **M9:** claude-toolkit has **55 commits** (verified: 55 commit blocks; the reading is correct, the manifest's triage-era 57 is stale). Raw counts are authoritative wherever they differ. `selection.yaml`'s `nisshi-io_nisshi` typo corrected to `nisshi-io/nisshi` (no output change; the alias was already normalized).
- **M10:** both P7 corrections applied and re-gated (see C/P7).
- **M11:** Appendix A defers to the codebook as canonical: five codes + purpose field next to the flags (not a sixth category); repair-move names unified to the codebook's; five trigger values (not two); both units named (repair episode for the five codes, rule-at-first-appearance for the flags).
- **M12:** the retired-pilot `--no-verify` example stays removed from the codebook body (Claude already excised it). G12 stands without an example unless one is found in a gated reading or a raw patch read recorded as such. "Never trust-validated" remains context, not an example.

## F. Writing plan additions (Nov 28)

- The sketch stays in the repo as the master copy. The submitted Appendix A is a clean, table-forward codebook produced by Claude after this register is ratified (no sketch record, no gray register, no M-notes).
- Add an **Implications** section: what the codebook enables users to do (audit their own rules, catch ineffective rules before relying on them, make loosening decisions on evidence rather than friction, keep each rule's reason next to the rule), plus tool-design implications (reason fields, revision-history views) and research implications (a reusable instrument for human-agent trust at scale).
- **Solution-forward framing (Erin's requirement):** the report must say explicitly what the codebook solves, not only what it describes. Candidate line for the introduction and conclusion: "The codebook gives developers a way to audit their own rule revisions: it flags rules that can be satisfied in wording but not in purpose, and loosenings made without evidence that the risk is handled, so ineffective rules can be caught before they are relied on."

## E. After ratification

1. Produce the clean codebook v1 (strip the sketch record, gray register, M-notes, and template meta-notes; keep the filled instrument). The sketch and this register stay in the repo as process artifacts.
2. Run the P1 recount; apply any new derivation replacements with full reads + gates.
3. Freeze v1, then open coding: Mark's blind coding (seeded order) in parallel with machine runs (P6-truncated inputs), agreement computed after both tracks complete.
