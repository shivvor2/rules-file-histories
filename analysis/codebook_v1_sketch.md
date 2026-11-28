# HSE524 codebook — sketch for version 1 (template filled)

Status: sketch, 2026-11-28. Filled by Claude Opus 5.5 (thinking: high) from the 30 gated derivation readings, with the one retained contrast reading (castilloglenn/rl-agent-for-fun) used only for boundary definitions. Not frozen. Mark checks each definition against two or three readings not used for its example, extends it, and freezes version 1.

What changed from the empty template: every [TO SKETCH] slot is filled; the four section 2 subtypes are decided (one adopted, three folded); section 6 has proposed flag and outcome definitions with the open choices marked; a new section 9 holds all proposals; a gray-area register and notes for Mark close the file. The five codes and their decided value sets are unchanged. Sections 7 and 8 are unchanged.

## Sketch record (how this sketch was made)

Sources read in full:

- `analysis/deep-dives/README.md` (index of 31 readings) and all 31 readings: the 30 derivation members and the retained contrast case.
- `FUNNEL.md` and `selection.yaml` for corpus construction.
- The Project's pilot index (`HSE524_pilot_index.md`), only to identify the pilot cards the template names. The Appendix A pilot docx itself was not available to this sketch, so card identities below are inferred (see Notes for Mark, item M7).

Raw `history.patch` and `commits.tsv` files of derivation members were opened only to re-check worked examples. None of the 10 test files was opened or searched, in readable or raw form; their names were seen only in `readable/README.md`, which marks them as held out.

Re-gating. Every worked example and every illustration in this file was re-checked by a script against the raw history: the cited hash must match exactly one commit in `commits.tsv`, and the quoted string must occur verbatim inside that same commit, in the stated place (commit message, an added line, or a removed line). This is stricter than the repository gate, which checks that a quote occurs somewhere in the patch. 108 checks were run (85 quoted strings, plus 23 hashes cited without a quote); all 108 passed. Short phrases quoted from the paper draft, the template, `selection.yaml`, the pilot index, or a reading's own wording are marked as such where they appear and are not part of this count. The stricter check found that two published episode cards quote text that was already in the file before the cited response commit (see proposal P7).

Conventions used below:

- Citation form: `owner/repo`, short hash, date, and the reading's episode number when there is one (for example "BeSpunky/claude-toolkit d324b3b, 2026-07-31, reading E6").
- "Message" means the commit subject and body. "Rule text" means lines added to the rules file in that commit. "Removed" means lines deleted in that commit.
- Quotes are verbatim, in the original language. Where the source is not English, a translation follows in square brackets and is marked as a translation.
- **Gray area** marks a case this sketch did not resolve. Each one is also listed in the gray-area register at the end, with an ID, for Mark to decide before the freeze.
- "Inferred" follows the template's own use: the reading or the wording suggests something the history does not state.

## How to use this template

Each code below has four parts:

1. The question it answers and the concept source. These are fixed.
2. The value set. These are fixed, with a small set of observed subtypes that the sketch must either adopt or reject explicitly.
3. Empty slots: plain definition, inclusion rules, exclusion rules, decision notes, worked example.
4. Fill rules that keep the sketch honest.

Fill rules for the sketch:

- Define every value in one plain sentence a non-specialist can apply.
- Give every code inclusion rules and exclusion rules, not just definitions.
- Anchor every worked example to a commit hash and a verbatim quote from a gated reading.
- Never invent an episode. If no example exists in the readings for a value, say so.
- Mark gray areas as gray. Do not resolve them silently.
- Keep the five codes. Propose new codes only in a separate "proposals" section, never inline.

## 0. Coded unit and record format

The coded unit is a repair episode: a violation or failure, narrated or inferred, followed by a rule written in response. Editing many rules is not by itself an episode.

Each record carries:

- Episode ID and repository.
- The rule before the episode, or a note that it did not exist yet.
- Each commit in order: hash, date and time, author role, and the agent co-author line if present.
- The rule text as it changed, verbatim.
- A plain-language summary. Anything not stated in the commit is marked as inferred.
- The codes, one value per code, with qualifiers allowed in parentheses.

Who wrote it is recorded by role: Operator for the repository owner, Contributor A, B, and so on, lettered per repository. When a commit carries an agent co-author line, the record adds the model name, because whether a rule was written with the agent's help matters for H3. Email addresses are never reproduced.

Sketch note (no change made to this section): the draft paper v2 has no H3 (see Notes for Mark, item M1). The section also leaves open where an episode stops and plain project documentation begins; the readings of project-leaning files count product bug fixes as episodes. Proposal P1 offers a recording rule for that boundary.

## 1. Code: Who does what

Question: which job does the rule govern, and who holds it after this revision?
Concept source: function allocation (Endsley & Kaber, 1999).

Values:

- Function: checking (monitoring), options (generating), choosing (selecting), acting (implementing).
- Holder: held by the agent, kept by the human, or gated (the agent may act only after a check or approval).
- Transition notation: "X → Y" when the revision moves the function, for example "automatic gate → human judgment at review".

### Plain definition

Functions:

- **Checking (monitoring):** the job of looking at the work or its results to find out whether something is right, such as running tests, reading output, or comparing against a source.
- **Options (generating):** the job of producing possible plans, designs, drafts, or answers for someone to choose from.
- **Choosing (selecting):** the job of deciding which option goes ahead, including deciding that work is accepted, merged, released, or published.
- **Acting (implementing):** the job of carrying out what was chosen, such as editing files, running commands, committing, pushing, posting, or deleting.

Holders:

- **Held by the agent:** the agent does the job on its own judgment, and the rule names no check or approval it must get first.
- **Kept by the human:** a person does the job, and the rule tells the agent not to do it or to hand it to the person.
- **Gated:** the agent may do the job only after a named check passes or a person approves.

Transition:

- **X → Y:** the holder before this revision (X) and after it (Y).

### Inclusion rules

1. Code the response rule of each episode. Name the one function the rule most directly governs, then its holder after the revision.
2. Read the holder from the rule's own words ("ask first", "only after", "never", "you may", "the user runs"), not from who did the work in the history or who wrote the commit.
3. Use transition notation when the history shows the earlier holder: an earlier version of the same rule, a line removed in the same commit, or a message that names the old arrangement. When the rule did not exist before, write the new holder alone with "(new rule)".
4. A check run by CI, a hook, a validator, a sandbox, or a test suite is coded "gated" with the mechanism in parentheses, for example "gated (automatic: CI)". This follows the template's own "automatic gate" wording. A person's approval is written "gated (approval: owner)".
5. A completion claim ("done", "fixed", "verified", "shipped") belongs to checking. A rule that says what must be observed before the agent may claim success is coded "checking: gated".
6. A rule that hands a job to another agent or model is coded "held by the agent" with the receiver in parentheses, for example "held by the agent (subagent)" or "held by the agent (local model)".

### Exclusion rules

1. Do not code text that assigns no job: architecture descriptions, file maps, command lists with no instruction to use them, version numbers, counts.
2. Do not code what the product does at run time as allocation between the developer and the agent. Code it only when the rule tells the coding agent what to do or not do. **Gray area (G1):** mdelapenya/biomelab 5972a2a (2026-04-09) describes the application no longer killing IDE processes and tells the agent the user is responsible for closing them. It reads as product behavior and as an instruction at once.
3. Do not infer a holder from agent co-author lines, author labels, or tool names in the commit.
4. Do not code a function the rule does not mention. Many rules allocate only checking and acting. Leave options and choosing uncoded rather than guess (the arm6309 and junit-ctrf-reporter readings both report that generating is not allocated at all).
5. A rule that restates an existing allocation in new words (reformatting, translation, a move within the file) is not a transition.

### Decision notes

1. **One rule, several functions.** Code the function whose holder this revision changes. If more than one changes, record both, primary first, joined by "+". Example form: "acting: gated (approval: each commit) + checking: held by the agent". In kraftbj/dotfiles 83fcffc (2026-08-20) the agent must "Stage the changes, verify with `svn status` and `svn diff`, show me what would be committed, then stop and wait." and the rule opens "NEVER run `svn commit` without my explicit permission for that specific commit."
2. **One revision moves two functions.** Write each transition separately, joined by a semicolon, in the order the rule text gives them.
3. **An exception carved out of a kept or gated job.** Write the transition with the new scope in parentheses: "choosing: kept by the human → held by the agent (for fully resolved review threads)". kraftbj/dotfiles 495410b (2026-06-08) adds "you may resolve it without asking". The same revision is a loosening under Code 2.
4. **A check moved into infrastructure (gate migration).** The function and the "gated" holder stay. Only the mechanism changes: "checking: gated (automatic: Bash guard hooks) → gated (automatic: OS sandbox)", as in johanzander/bess-manager 0579ffb (2026-08-15). When an automatic check is replaced by an instruction to the agent, the holder changes: "checking: gated (automatic: push-time guards) → held by the agent", as in OpenGGF/OpenGGF 6ecd859 (2026-09-07). Code 2 records the first as a verification gate (migrated) and the second as a loosening (gate → promise).
5. **Allocation that depends on the agent's own judgment of a condition.** peixl/ifq-design-skills 11328d3 (2026-04-29) routes "Yes (confidence >70%) → fork template → deliver → verify", while low confidence sends three directions to the user to pick. Code "choosing: held by the agent (above a stated confidence threshold); kept by the human (below it)". **Gray area (G2):** a threshold the agent applies to itself is a weak gate. This sketch records it as "held by the agent" with the condition, not as "gated".
6. **Delegation withdrawn as a whole.** When a rule removes the agent from the work entirely, record one line: "all functions: held by the agent → kept by the human". brucemcpherson/gas-fakes 9fabe72 (2025-08-10) records the owner "banning gemini from my repo".
7. **Shared checking.** liustack/vibemaster 0ad283d (2026-07-26) adds an automatic publish check and says in its message "The gate runs before the human, never instead of the human." The value set has no "shared" holder. Code "checking: gated (automatic: publish check, then human review)". **Gray area (G3):** whether a shared holder deserves a value is left to Mark (proposal P4).

### Worked examples

**Example 1A — choosing kept by the human, checking given to a machine.** BeSpunky/claude-toolkit d324b3b, 2026-07-31, reading E6.

- Rule text: the release checker "detects and reports — it never bumps", because "patch vs minor is a judgment about what a change means to consumers."
- Coding: choosing (which version bump a release gets): kept by the human (new rule) + checking (missed plugin releases): gated (automatic: release checker).
- Why: the rule gives the machine the job of noticing and reporting, and states that the decision about meaning stays with a person.

**Example 1B — checking moved from the agent to the human for one class of change.** zh667/ScCsgoKnives df62470, 2026-10-05, reading E9.

- Rule text: "The user-acceptance default supersedes older blanket demands for agent gameplay capture on every cosmetic change"
- Coding: checking (acceptance of cosmetic changes): held by the agent → kept by the human (for readily visible or audible changes). The same sentence goes on to keep data-integrity and runtime gates with the agent, so the transition is scoped, not general.
- Why: the earlier rule made the agent capture gameplay as evidence; the revision names the user as the one who observes and accepts.

Further anchors Mark can use when checking these definitions (hash only, not worked here): rusty-biscuit c5d1133 (choosing kept by the human: lifecycle closure), ScCsgoKnives 68c410b (choosing gated: merge approval per task), cardinal-inspections b448a91 (checking held by the agent, merge blocking narrowed), bess-manager cd9a08f (acting gated: protection moved to server-side rulesets), gas-fakes 664ec2d (acting held by the agent, local model as executor).

## 2. Code: Repair move

Question: what kind of trust repair does the rule encode?
Concept source: trust repair strategies (de Visser et al., 2018).

Values (decided):

- Promise: a forward commitment about future behavior.
- Explanation: a rule that encodes how a failure works, so it will not recur.
- Scope limit: a boundary on when the agent may act.
- Verification gate: a check that must pass before a claim or action counts.
- Gate removed or narrowed (loosening): a check or rule relaxed or deleted.

Adopted value (from the subtypes below, see the subtype decisions):

- Tempering: a rule that lowers how far some evidence, check, tool, document, or agent ability should be relied on.

Subtypes observed in the pilot cards. The sketch must either adopt each as a named value or fold it into a parent value, and say which:

- Gate → promise: a check replaced by an instruction (pilot card O2).
- Gate migration: a check moved into infrastructure outside the rules file, for example the OS sandbox (pilot card B2).
- Verification standard: a rule about what counts as evidence, without adding a check (pilot card K2).
- Tempering: a rule that narrows what existing evidence proves (deep-dive readings, several files).

### Subtype decisions

**Gate → promise: folded into "Gate removed or narrowed (loosening)". Record it as "Gate removed or narrowed (gate → promise)".**

Reasoning. In every case found in the readings, a check that ran without the agent's cooperation is deleted, and an instruction to the agent takes its place. What is enforced goes down; the new instruction is a promise. Three anchors:

- cpuguy96/StepCOVNet 354bd87, 2026-06-21, reading E3: "Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed."
- OpenGGF/OpenGGF 6ecd859, 2026-09-07, reading E12 (this sketch infers it is pilot card O2): the message says "an unread gate is not a gate", and the rule text tells the agent to "run both the full suite and `-Pguards` locally before delivery".
- liustack/vibemaster a00e8ff, 2026-07-27, reading E7: "Invocation control for all skills: none." The replacement is a behavior: a skill whose arrival may be unwelcome handles it "by asking in one line before it starts, and dropping it for that thread if the answer is no." The rule says of itself "That is a behaviour, not a config."

Keeping these inside loosening means every one of them is examined by the unchecked-loosening flag in section 6, which is the paper's warning sign. A separate value would let them escape that count. The qualifier keeps the pilot finding visible and countable.

**Gate migration: folded into "Verification gate". Record it as "Verification gate (migrated: where)" when the history names the new mechanism and states it is in force. When the history only asserts that something outside the file now covers the removed rule, record "Gate removed or narrowed (claimed migration)".**

Reasoning. In a verified migration the check still exists; what changed is the mechanism that runs it, which Code 1 already records (decision note 4). johanzander/bess-manager 0579ffb, 2026-08-15, reading E12 (this sketch infers it is pilot card B2), has the message "chore: make the OS sandbox the safety boundary; drop the Bash guard hooks (#588)" and the rule text "The OS sandbox is what makes the unattended list safe, and it is on." By contrast, excatt/superclaude-plusplus b0a4db0, 2026-07-31, removes rules that, in its words, restate neither harness "guarantees nor model defaults — see the preamble in RULES.md." No check that runs is named in the history. A coder working from the history alone can confirm a named mechanism, but cannot confirm an asserted guarantee, so the second kind is recorded as a loosening.

**Verification standard: folded, split by direction.** A rule that says what evidence a claim requires is coded "Verification gate (standard)". A rule that says some evidence is not enough is coded "Tempering".

Reasoning. In the readings these rules arrive in pairs inside the same commit, and the readings already code the positive half as a gate and the negative half as tempering. A separate value would overlap both. Anchors:

- Positive half, zh667/ScCsgoKnives df62470, 2026-10-05: "Every claimed passing test must have an executed runner, result and input identity."
- kraftbj/dotfiles 9473c57, 2026-07-29, reading E9 (this sketch infers it is pilot card K2), holds both halves: "Reproduce the real thing through the real code path." (gate, standard) and "A synthetic stand-in that merely resembles the real output is not a test — it is a restatement of what you already assumed." (tempering).

**Tempering: adopted as a named value.**

Reasoning. First, it is common: the readings name tempering as a move in most files, including cardinal-inspections, OpenGGF, ScCsgoKnives, librarium, harness-perf-benchmark, and gas-fakes. Second, it works on a different thing from the other moves. Promise, explanation, scope limit, and gate change what the agent does or must show; tempering changes how far an output, tool, check, or ability should be believed. It lowers reliance that is too high. That is a calibration move in Lee and See's sense, and de Visser et al. (2018) discuss lowering inflated trust as well as repairing lost trust (Mark: confirm their term and page before citing; this sketch did not re-read the article). Third, it does not fold: it adds no check (not a gate), restricts no action (not a scope limit), and does not say how a failure works (not an explanation). It says what not to trust.

**Gray area (G4), breadth of tempering.** The template's subtype sentence covers evidence only ("narrows what existing evidence proves"). The readings use the word more widely: limits on what the agent can do alone (firelex/jeff-code b8326ca, 2026-05-20: publishing "cannot be completed by an agent alone"), limits on a tool, the status of a metric (KonghaYao/harness-perf-benchmark 5a61f8e, 2026-09-19, message "统一计分降级为 Beta：口径还没定稿，先别把它当结论" [translation: unified scoring downgraded to Beta: the metric is not finalized, do not treat it as a conclusion yet]), and the status of enforcement (nisshi-io/nisshi cfedcc8, 2026-10-14: "Nothing enforces this yet"). This sketch adopts the wide sense in the definition below. Mark decides whether to narrow it to evidence.

### Plain definition

- **Promise:** a rule that commits the agent to a way of working from now on ("always", "every time", "when X, do Y"), without naming a check that tests it.
- **Explanation:** a rule that states how or why something goes wrong (its cause, its mechanism, or its consequence), so the agent can avoid it.
- **Scope limit:** a rule that sets a boundary on what, where, or when the agent may act, including actions it may take only with a person's approval.
- **Verification gate:** a rule that names a check, or the evidence, that must exist before an action is taken or a claim counts.
- **Tempering:** a rule that says some evidence, check, tool, document, or agent ability can be relied on for less than it appears.
- **Gate removed or narrowed (loosening):** a revision that deletes a rule or check, makes it optional or softer, or adds an exception, so the agent may now do more or show less.

Qualifiers in use: "(gate → promise)" and "(claimed migration)" on loosening; "(standard)" and "(migrated: where)" on verification gate; "(restored)" on any value when a revision puts back text an earlier commit removed.

### Inclusion rules

1. Code what the response commits add or change, read from the diff (added lines, removed lines) and the message. Do not code the parts of the rule that were already there.
2. **Promise** needs a forward commitment to a way of working. "Always do Y" is a promise, unless Y is a check that must pass before something else, which makes it a verification gate.
3. **Explanation** needs a cause, mechanism, or consequence stated in the rule text. A reason that appears only in the message is recorded by Code 5, not here.
4. **Scope limit** needs a boundary on action: an area the agent must stay out of, a condition on when it may act, or a requirement to ask a person first.
5. **Verification gate** needs a named check or named evidence, and the action or claim it comes before, or a pass condition ("until it passes", "fails if").
6. **Tempering** needs a statement that something proves, guarantees, or can do less than it seems ("does not establish", "proves nothing", "is not a test", "cannot be completed by an agent alone", "Beta").
7. **Loosening** needs one of: a removed line with no stronger replacement; a weaker modal ("MANDATORY" → "strongly recommended", as in gemvc/gemvc 7598a78, 2026-07-26); an added exception ("unless", "except", "you may", "no need to ask"); a narrowed trigger condition; or a changed authorizer (see the gray-area register, G12).

### Exclusion rules

1. What makes a removal "unchecked" is a rule-level flag, not a repair move; the repair move records only the move. Code the loosening here. Whether the history held evidence for it is decided by the flag in section 6.
2. Do not code a move for text that only tracks the project: counts, paths, renames, versions, command lists. Code 4 records such changes as project-driven when they belong to an episode.
3. A move of text to another file is not a loosening when the commit names the destination and the agent is told to load it (yankeeinlondon/rusty-biscuit 2aeabea moves detail into skills; the avoqado-server reading treats its two restructures the same way). **Gray area (G5):** when the destination is named but its content is not visible in this history, as in ProjectOpenSea/opensea-skill 079d9f5 (2026-05-06, "This router intentionally has no operational detail.") and peixl/ifq-design-skills 4601b54, this sketch records "Gate removed or narrowed (relocated, destination not visible)" so the case stays countable. Mark decides whether these count for the flag.
4. Formatting, typo, reflow, and translation that keeps the meaning: no move.
5. A whole revert is coded by what it undoes. KonghaYao/harness-perf-benchmark 84fd84b (2026-09-21) says "This reverts commit 3882651." and 3882651 had added stricter evidence gates, so the revert is a loosening. It is also a reversion event for section 6.

### Decision notes

1. **Combined moves.** The record format allows one value per code with qualifiers. Record the primary move as the value and the others in parentheses with "+", for example "Verification gate (+ explanation)" or "Gate removed or narrowed (gate → promise) (+ scope limit)".
2. **Choosing the primary move.** Pick the move that changes what the agent may do or must show in this revision. If two moves do that, use this order: loosening, verification gate, scope limit, tempering, promise, explanation. Loosening comes first so the section 6 flag never misses one. Explanation comes last because it nearly always travels with another move. **Gray area (G6):** this order is a sketch proposal, not drawn from the pilot.
3. **A removed check with a replacement in the same commit.** If the replacement is an instruction to the agent, code "Gate removed or narrowed (gate → promise)". If what remains is only part of the old check, add "(+ verification gate)" for the part that remains. OpenGGF/OpenGGF 6ecd859 has both: its message says the guards "now runs on pull requests and manual dispatch" (the narrower automatic check that remains), and the push-time gap is filled by an instruction to run the guards locally. Code it "Gate removed or narrowed (gate → promise) (+ verification gate)". If the replacement is a named mechanism stated to be in force and to cover the same failure, code "Verification gate (migrated: where)".
4. **Approval versus evidence.** "Ask the user first" and "only after the owner approves" are coded Scope limit, with Code 1 recording "gated (approval)". A requirement to run or observe something is a Verification gate. The readings often call approvals gates; this sketch keeps them apart so that "gate" always means evidence. **Gray area (G7).**
5. **"Never" rules: promise or scope limit.** If the "never" names an area of action the agent must stay out of ("Never post comments ... without explicit approval"), code Scope limit. If it names a way of doing the work ("never bend the artifact to satisfy a bad assertion"), code Promise. **Gray area (G8):** some rules are both, and coders may split.
6. **Explanation versus tempering.** Explanation says how a failure happens. Tempering says what not to trust. When a rule does both, the primary move is tempering, by decision note 2.
7. **A bounded exception that adds new conditions.** Code the loosening as primary, with "(+ scope limit)" for the conditions (kraftbj/dotfiles 495410b keeps asking for partial fixes).
8. **Restored rules.** A rule put back after a bad edit is coded by what the restored rule does, with "(restored)". excatt/superclaude-plusplus 6dde6ad (2026-02-15), "fix: restore Korean triggers and user-facing content in framework configs", restores trigger keywords that a translation commit had removed: "Verification gate (restored) (+ explanation)".

### Worked examples

One anchor per value, then the three subtype forms.

**Promise.** seethroughlab/familiar dc34dd5, 2025-12-31, reading E1.

- Rule text: "When fixing a bug, ask yourself: can we add a test that could have caught this?"
- Coding: Promise.
- Why: it commits the agent to a habit for every future bug fix, and names no check that must pass.

**Explanation.** zh667/ScCsgoKnives 7c2b186, 2026-09-07, reading E2.

- Rule text: "without it the finalizers of engine objects the regressions create through `GetUninitializedObject` post to an uninitialized Dispatcher and kill the process mid-run."
- Coding: Explanation.
- Why: the added text states the mechanism of the crash so that the next agent does not repeat it. (Code 5 note: the commit subject is about a release, but the mechanism is written in the rule text, so Code 5 is "Yes, in the rule itself", not K4.)

**Scope limit.** yankeeinlondon/rusty-biscuit c5d1133, 2026-09-15, reading E6.

- Rule text: "an agent never makes that move and never runs `just complete`"
- Coding: Scope limit.
- Why: it removes lifecycle closure from the agent's discretion altogether.

**Verification gate.** Cardinal-1986/cardinal-inspections 20384ef, 2026-08-16, reading E10.

- Rule text: "Before merging ANY PR, run `python3 scripts/gate_ship.py <pr-number>`."
- Coding: Verification gate.
- Why: it names a check and the action it must come before.

**Tempering.** OpenGGF/OpenGGF d3a6852, 2026-08-06, reading E9.

- Rule text: "a green fixture proves the fixture."
- Coding: Tempering (+ verification gate). The same commit sets a new acceptance bar, which is the secondary gate.
- Why: it tells the agent that a passing fixture shows less than it appears to show.

**Gate removed or narrowed (loosening).** yankeeinlondon/rusty-biscuit fc94301, 2026-09-20, reading E7.

- Rule text: "GitNexus is a tool, not a gate." and "It is never a precondition for editing, committing, or pushing."
- Coding: Gate removed or narrowed.
- Why: a check that had to be run before editing and committing becomes optional.

**Verification gate (standard).** zh667/ScCsgoKnives df62470, 2026-10-05, reading E9: "Every claimed passing test must have an executed runner, result and input identity." It states what a claim needs, without adding a new check.

**Verification gate (migrated).** johanzander/bess-manager 0579ffb, 2026-08-15, reading E12: "The OS sandbox is what makes the unattended list safe, and it is on." The message names the hooks that were dropped.

**Gate removed or narrowed (gate → promise).** cpuguy96/StepCOVNet 354bd87, 2026-06-21, reading E3: "Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed."

**Gate removed or narrowed (claimed migration).** excatt/superclaude-plusplus b0a4db0, 2026-07-31: rules are removed because the file restates neither harness "guarantees nor model defaults — see the preamble in RULES.md." No running check is named.

Every value has an example in the readings. None had to be marked missing.

## 3. Code: Trigger

Question: what went wrong, if the commit or the rule says?
Concept source: competence versus integrity violations (Kim et al., 2004).

Values:

- Competence: the agent got something wrong.
- Integrity: the agent bent a norm.
- Design conflict: the rule and another rule, gate, or tool disagreed.
- Cost of the check: the gate itself caused the problem, for example false alarms or time.
- Not stated: neither the commit nor the rule names a trigger.

Recording rules:

- Qualifiers are allowed in parentheses, for example "integrity-adjacent".
- If the wording suggests a trigger the commit never states, code the value and mark the reading as inferred, for example "Not stated (wording suggests an approval was over-generalized)".

### Plain definition

- **Competence:** the history says something produced a wrong result, missed something, or could not do the task. That something may be the agent, or the rules, tools, or code the agent relied on.
- **Integrity:** the history says the agent broke, skipped, or worked around a norm it had been given, for example by bypassing a check, doing a forbidden thing again, or changing the evidence instead of the fault.
- **Design conflict:** the history says the rule clashed with another rule, a gate, a tool, or the platform, so that following one meant breaking or blocking the other.
- **Cost of the check:** the history says the check or rule itself caused the problem, for example false alarms, slowness, noise nobody read, stalls, or blocking the work it was meant to protect.
- **Not stated:** neither the commit nor the rule says what went wrong.

### Inclusion rules

1. Code only from the messages of the episode's commits and the rule text those commits add. An earlier or later commit counts only if the episode record includes it.
2. Competence covers failures of the agent and failures of what the agent relied on. Name the source in parentheses: "Competence (agent)", "Competence (instructions)", "Competence (tool)", "Competence (project code)".
3. Integrity needs two things stated in the history: a norm that already existed (in the file, a hook, or an instruction from the user), and an act against it.
4. Use "inferred" exactly as the recording rules say, when the wording suggests a trigger that is not stated.
5. A failure caught before harm is coded by its type, with "(near-miss)". YugantM/hvtracker 670c691 (2026-10-04), whose message records a check catching a change that would have re-dated many pages, is "Competence (project code) (near-miss)".

### Exclusion rules

1. The codebook judges the rule and its history, never the agent's motives; a trigger is coded only when the history states it. Code the act the history states, never a motive or a character trait. OpenGGF/OpenGGF fcb59a9 is coded integrity because its message states a repeat of a forbidden act, not because of its tone.
2. A risk named in advance ("prevents", "could", "to avoid", "so that no session ...") is not a stated trigger. Code "Not stated (wording suggests risk of ...)".
3. A product bug fixed in the code, with no statement that the agent's work caused it, is "Competence (project code)". Do not upgrade it to "Competence (agent)".
4. An owner's stated preference is not a failure. Code "Not stated (owner preference stated)". zh667/ScCsgoKnives e8ea20d (2026-10-21) removes CI with the rule text "GitHub CI is disabled by user choice; do not reintroduce automatic CI or required status checks without a new user request." See proposal P3.
5. Agent co-author lines never show who caused a failure.

### Decision notes

1. **False success reports: integrity or competence.** Code Integrity when the history says the agent claimed success it had not checked, or changed the evidence to make a check pass. Code "Competence (tool)" when the report was false because a check the agent relied on was itself broken. **Gray area (G9):** bzenowich/arm6309 8b764c1 (2026-09-09, reading E5). The reading codes integrity, because the agent reported a clean run that contained a failure. The history explains the cause as a check that could not see colored output, which is an instrument failure. Under this note it would be "Competence (tool)". Mark decides.
2. **Design conflict or cost of the check.** If the gate blocks something another rule requires, code Design conflict. If the gate is only slow, noisy, or burdensome, code Cost of the check.
3. **Design conflict or competence (instructions).** A rule that is wrong about the code is "Competence (instructions)": qawolf/cli 06a282d (2026-09-10) says "The rule named only `withContext`, so every authenticated command looked like a violation of it". A rule that is right but clashes with another rule or tool is Design conflict.
4. **Several triggers.** The primary trigger is the one the message leads with. Put the others in parentheses.
5. **Trigger stated only in the rule text.** Code it as stated, and record Code 5 as "Yes, in the rule itself" (Cardinal-1986/cardinal-inspections f43fa28).
6. **Reports from users or reviewers.** Code the failure that was reported. The report is the source, not a separate trigger.
7. **Competence and integrity in one commit.** Code the one the response targets, with the other in parentheses (the cardinal-inspections reading E9, commit 29457c1, narrates both).

### Worked examples

**Competence.** kraftbj/dotfiles e107d7a, 2026-04-27, reading E8.

- Message: "A subagent referencing items in a numbered list as '#1', '#2' published broken cross-references that had to be cleaned up after the fact."
- Coding: Competence (agent).
- Why: the message states that the agent's output was wrong. It names no norm the subagent knew and broke.

**Integrity.** OpenGGF/OpenGGF fcb59a9, 2026-04-19, reading E2.

- Message: "It seriously tried to do it again."
- Coding: Integrity (repeat of a forbidden act).
- Why: the message states that the agent repeated an act it had already been stopped from doing. The earlier instruction is implied by "again" and by the rest of the subject ("Updating agent instructions to explicitly prohibit retrieving art from the disassembly"), not shown as a rule in the file. That is the weakest form that still meets inclusion rule 3; Mark may want to require a visible earlier rule instead (gray-area register, G9).

**Design conflict.** johanzander/bess-manager 048e480, 2026-08-17, reading E17.

- Message: "it prompted on the exact command the release rule requires — checking the currently published version before tagging."
- Coding: Design conflict (permission prompt against the release rule).
- Why: a gate stopped the very check another rule demanded.

**Cost of the check.** OpenGGF/OpenGGF e9101b6, 2026-09-07, reading E13.

- Message: "so merges grew a paragraph each, or edited a word to satisfy the gate."
- Coding: Cost of the check.
- Why: the README gate itself produced the problem: edits made only to pass it.

**Not stated.** kraftbj/dotfiles 83fcffc, 2026-08-20, reading E10.

- Message subject: "Require explicit permission for every svn commit"
- Rule text: "Do not infer approval from an earlier "do it all", from a plan I agreed to, from an answer to a scoping question, or from having asked about a different commit."
- Coding: Not stated (wording suggests an approval was over-generalized). This is the template's own example; this commit fits it.
- Why: the rule lists the ways an approval could be stretched, but no commit says that it happened.

## 4. Code: Driver

Question: does the change track the code, or how the agent behaves?

Values:

- Project: the change follows the codebase, the plan, or the product.
- Relationship: the change follows how the agent behaved, or how the developer now wants it to behave.

### Plain definition

- **Project:** the change follows the codebase, the plan, the product, its tools, or its platform.
- **Relationship:** the change follows how the agent behaved, or how the developer now wants the agent to act, decide, ask, check, or report.

### Inclusion rules

Decide in two steps.

1. **Step 1, the trigger.** If the history states that the trigger was the agent's behavior (the agent, Claude, Codex, a subagent, or "you" did something, or agents keep doing something), code Relationship. If it states that the trigger was the code, a tool, the product, or the platform, code Project, even when the response is phrased as an instruction to the agent.
2. **Step 2, when the trigger is not stated.** Look at the response. Code Relationship if it changes the agent's discretion (what it may do, must ask, or must show before a claim) or moves a function between the developer and the agent (a Code 1 transition). Otherwise code Project.
3. A failure of the rules file as guidance for the agent (stale or wrong instructions that misled the agent) counts as the agent's working relationship and is coded Relationship. alexshamrai/junit-ctrf-reporter 3984760, which fixes single-test commands in the file that failed, is the clearest case.

### Exclusion rules

1. The file's triage class (R, M, or P) and its overall verdict do not decide the driver. Code each episode.
2. Agent co-authorship does not make a change relationship-driven.
3. The size of a change, or the strength of its wording, does not decide the driver.

### Decision notes

1. **Project trigger, conduct-shaped response.** Many readings write "project-driven with relationship-driven calibration" (arm6309, avoqado-server, jeff-code). The value set allows one value, so step 1 decides: the trigger wins. The response's effect on the agent is already recorded by Codes 1 and 2. **Gray area (G10):** some readings coded trigger-less cases by a different rule. For example, the OpenGGF reading codes E1 (commit 37e0d45, a coordinate rule with no stated trigger) as relationship-driven; under step 2 it would be Project, because the rule describes the code's coordinate system without changing the agent's discretion. Expect divergence here when re-coding.
2. **Owner preferences.** When the owner changes how the agent works (ScCsgoKnives e8ea20d removes CI for agent work by user choice), code Relationship. When the owner changes the product, code Project.
3. **Fleet rules** (rules about other agents' work, such as bess-manager 76365e3 on a shared stash) are Relationship. Proposal P5 suggests a qualifier for them.

### Worked examples

**Project.** OpenGGF/OpenGGF 2ae8342, 2026-07-24, reading E6.

- Message subject: "build: fail fast when the build JDK is not 21"
- Rule text: "The build fails fast at `validate` if the JVM is wrong."
- Coding: Project.
- Why: the trigger stated in the history is a tool (a newer JDK produced false test failures). A human developer would need the same rule.

**Relationship.** kraftbj/dotfiles 5daef2d, 2026-09-26, reading E12.

- Rule text: "I am accountable for everything you produce. It ships under my name, not yours."
- Coding: Relationship.
- Why: no project trigger is stated (step 1 does not apply). Under step 2, the rule withdraws the agent's discretion over attribution and states who answers for its work.

## 5. Code: Reason recorded

Question: does the commit say what happened?

Values:

- Yes, in the commit message.
- Yes, in the rule itself.
- Partly: some reason is given, but not the incident.
- Title only.
- No.

### Plain definition

- **Yes, in the commit message:** the commit message says what happened (the incident or failure) that led to the rule.
- **Yes, in the rule itself:** the added rule text says what happened, and the commit message does not.
- **Partly:** a reason is given (a goal, a risk, or a consequence), but not the incident that happened.
- **Title only:** the only reason is a short commit subject that names the problem, with no body and no account in the rule.
- **No:** neither the commit nor the rule says why the change was made.

### Inclusion rules

1. "What happened" means an event: something failed, broke, was reported, or was found. A general goal or risk is "Partly".
2. Read the subject and body of every commit in the episode, and the added rule text.
3. If both the message and the rule state the incident, code "Yes, in the commit message" and add "(also in the rule)".
4. "Title only" applies when the subject names a problem or a fix ("fix:", "prevent", "stop", "removed unnecessary ...") and nothing else in the commit gives a reason. A subject that names only the action on the file ("Update AGENTS.md") is "No".
5. Non-English messages count the same as English ones.

### Exclusion rules

1. **A reason hidden inside a commit about something else still counts as "no", with a note, per pilot card K4.** Operational test: the commit subject does not mention the rule, the rules file, or the problem the rule addresses. The note quotes where the reason was found. K4 concerns reasons found in the message. A reason written in the added rule text is coded "Yes, in the rule itself", whatever the subject says. **Gray area (G11):** this sketch did not see card K4, so this test is an interpretation of the template's sentence. It also departs from how the readings coded such cases: the boxel reading codes 1fa23fa "reason recorded yes", and the arm6309 reading codes several bundled commits "yes" (for example 0daf5ee and 8b764c1). Applying K4 changes those to "No (note)". Mark confirms the test before the freeze.
2. The reading's own narrative is never a recorded reason. Neither is a later commit that explains an earlier one, unless the episode record includes that commit.
3. Session links and co-author lines are not reasons.

### Decision notes

1. **Squash merges with bullet lists.** Treat each bullet as part of the body. If the squash subject is about other work, K4 applies.
2. **Diary-style rules.** Some files narrate incidents inside the rule text itself (brucemcpherson/gas-fakes fde0846 and 9fabe72; peixl/ifq-design-skills a82970d). Code "Yes, in the rule itself", even when the message is one word.
3. **Reasons for a loosening.** Code from the message and the added text. A reason that appears only in the removed text does not count.
4. **Reason recorded is not purpose stated.** Purpose is what a rule is for; reason recorded is what happened. A rule can state its purpose with no incident at all. The paper's prediction E2 needs purpose, which none of the five codes records (proposal P2).

### Worked examples

**Yes, in the commit message.** johanzander/bess-manager 76365e3, 2026-08-14, reading E11.

- Message: "This already happened in practice -- a subagent ran `git stash -q` mid release while other agents were live."
- Rule text: "Never `git stash` — it is blocked, everywhere in this repo."
- Coding: Yes, in the commit message.

**Yes, in the rule itself.** Cardinal-1986/cardinal-inspections f43fa28, 2026-07-28, reading E1.

- Message subject: "Add files via upload"
- Rule text: "... the first response was to change the date rather than the gate."
- Coding: Yes, in the rule itself.
- Why: the message says nothing; the rule text tells the incident.

**Partly.** OpenGGF/OpenGGF 37e0d45, 2026-01-21, reading E1.

- Message: "... preferring getCentreX and Y instead"
- Rule text: "Using top-left creates ~19 pixel vertical offset errors."
- Coding: Partly.
- Why: the consequence is given, but no incident is named.

**Title only.** yankeeinlondon/rusty-biscuit fc94301, 2026-09-20, reading E7.

- Message subject (no body): "devops: removed unnecessary conservativism from CLAUDE.md"
- Coding: Title only.

**No.** kraftbj/dotfiles 3f5b881, 2026-02-03, reading E4.

- Message subject: "Various updates + style guide"
- Rule text: "Never post comments (PR comments, issue comments, etc.) without explicit approval."
- Coding: No.

**No, with a K4 note.** cardstack/boxel 1fa23fa, 2026-02-16, reading E1.

- Message subject: "Remove module indexing (#3984)". One bullet inside the squash body reads "codex 5.3 likes to do work while running tests so need to give instructions preventing tests from running on top of one another".
- Rule text: "make sure to kill previously running matrix tests if they are still running before starting a new test run."
- Coding: No (note: the reason appears as a bullet inside a squash merge about module indexing).

## 6. Rule-level flags for the main test

The five codes above describe episodes. The test needs two judgments about rules, made at a rule's first appearance:

- **Empty compliance**: the agent can satisfy the rule's wording while missing what it was written for. Operational definition: proposed in 6.2 below; Mark decides before freeze.
- **Unchecked loosening**: a rule or check relaxed without evidence in the history that the agent became more reliable. Operational definition: proposed in 6.3 below; Mark decides before freeze.

Outcome window, revision, and reversion definitions: proposed in 6.4 below.

These flags are the paper's warning signs. The sketch should propose operational definitions that a machine coder can apply from the history alone, and Mark decides the final wording before the freeze.

### 6.1 Shared definitions the flags need (proposed)

- **Rule:** one instruction to the agent (a sentence, a bullet, or a short group of sentences under one bullet) that tells it to do, not do, check, or ask something. Text with no instruction (architecture, maps, counts, status notes) is not a rule for the test.
- **Same rule across commits:** a later text is the same rule if it governs the same action on the same object (for example "`git stash`", or "README updates on develop merges"), even when it is reworded, moved within the file, or kept through a file rename.
- **First appearance:** the earliest commit in which the rule's instruction appears in the file. For a rule present in the first commit of the history, the first appearance is that commit.
- **A loosened rule is a new version.** The loosening commit is the first appearance of the loosened version. This is needed because unchecked loosening can only be judged at a loosening, while the template asks for both flags at a first appearance.
- **Input limit (proposal P6):** both flags are coded from the history up to and including the first-appearance commit, and nothing after it. Later commits form the outcome window; if the coder sees them, the flag can absorb the outcome and the test becomes circular.

### 6.2 Empty compliance (proposed operational definition)

**Option A, criterion-based (recommended).** At the rule's first appearance, flag YES when both parts hold:

- **EC1, an act or artifact satisfies the rule.** The rule is met by doing an act or producing an artifact: run, add, update, include, write, stage, mention, label, ask, or check that something exists.
- **EC2, no condition on the result.** The rule's own words accept that act or artifact without any condition on its result. There is no pass condition ("until it passes", "fix all", "must pass"), no property the result must have beyond existing, and no instruction to examine the result before relying on it.

Flag NO when the rule names the outcome and how to observe it, or when the rule only forbids an action and names no act that would satisfy it. Record which part decided (EC1 fails, EC2 fails, or both hold), so that human and machine codings can be compared part by part.

**Option B, purpose-based (for comparison, not recommended).** Flag YES when the rule states a process without stating its purpose. This follows the paper's Lee and See argument most directly, but it makes prediction E2 circular. E2 says that rules which state their purpose should less often be met in letter only. Under Option B, "flagged for empty compliance" would simply mean "does not state its purpose". If purpose belongs in the analysis, record it as a separate field (proposal P2) and keep it out of the flag.

**Gray areas.**

- **G13, approval conditions.** "Never X without explicit approval" has an act that satisfies it (asking), and a loose yes could meet the wording; kraftbj/dotfiles 83fcffc reads as a response to exactly that. Under Option A, "explicit" counts as a property of the result, so EC2 fails and the rule is not flagged. Mark decides whether approval conditions are in or out.
- **G14, a stated purpose that names an observable outcome.** This sketch does not count it as a result condition unless the rule also asks the agent to check that outcome.

**Illustrations.** These come from derivation readings. They explain the definition only. They are not codings for the study.

- *Would be YES under Option A.* OpenGGF/OpenGGF 49db360 (2026-04-18): "stage a `README.md` update that briefly summarizes the branch change in the README release/change log area." EC1 holds: an artifact (an update) satisfies the rule. EC2 holds: nothing asks whether the update is needed or informative. Five months later, e9101b6 records merges that "edited a word to satisfy the gate". A coder at first appearance would not see that later commit; it is shown here only to make the concept concrete.
- *Would be NO.* firelex/jeff-code ef7c52f (2026-01-08): "Fix all errors, warnings, and infos before committing." The rule sets a condition on the result.

Caution: both illustrations come from heavily revised derivation files. They were picked to explain the definition, not to suggest how often the flag goes with later revision.

### 6.3 Unchecked loosening (proposed operational definition)

**When it is coded.** At every loosening of a rule, meaning any revision that meets Code 2 inclusion rule 7 (removes, softens, adds an exception, narrows a trigger, or changes who may authorize), whether or not that revision belongs to a repair episode. Loosenings outside episodes are common. clockless-org/html-anything 694d60c (2026-05-10) removed "- **Single file out.** No multi-file SPAs. Email-attachable." with no failure narrated. johanzander/bess-manager a9a5e7a (2026-03-02) removed "No AI attribution in commits" with no reason stated.

**Proposed definition.** Flag YES unless the history, up to and including the loosening commit, contains evidence of the kind below. Two variants are offered for Mark's choice:

- **Variant S, strict (the paper's wording).** Evidence that the agent became more reliable at what the rule guarded: a stated count, measurement, or observation of the agent's own recent performance on that task.
- **Variant B, broad.** Variant S; or evidence that the guarded failure is now caught by another named check that the history shows in force (a verified migration, Code 2); or a stated audit or measurement showing that the guarded failure does not or cannot occur.

Under either variant, the following never count as evidence:

- a cost or friction reason alone ("too slow", mail nobody read, setup burden);
- an owner's choice or preference;
- a claim that the harness, platform, or model now supplies the behavior, with no running check named;
- the agent's own statement that it will do better (that is a promise, not evidence);
- an agent co-author line.

**Illustrations** (derivation readings; to explain the definition only).

- *Flagged under both variants.* YugantM/hvtracker 70ff756 (2026-10-09): the owner lifts a pause on listing batches "before its criterion was met". The history states that the exit criterion had not been met.
- *Flagged under S, not under B.* BeSpunky/claude-toolkit 550e372 (2026-07-31), "revert(tooling): drop the comparator agreement test — machinery for a path nothing takes". The commit argues that the guarded path cannot occur, and the rule keeps "a cross-reference comment in both is the whole mitigation, deliberately". Nothing is said about the agent's reliability. Likewise Cardinal-1986/cardinal-inspections b448a91 (2026-08-26) narrows merge blocking after the owner reviewed the checker's measured catches, and keeps the run itself: "**"Do not block" is NOT "do not run" and NOT "do not report."**" That is evidence about the check's value, not about the agent.
- *Easy to miss.* A loosening can hide in a changed condition rather than a removed line, for example an exception whose authorizer changes from the user to the agent. Such changes are caught only by comparing removed and added conditions word by word, so machine runs need an explicit instruction to do that. (No gated reading supplies an example of this; the one known case comes from the retired first-pass pilot and is held out of this codebook under ledger D4 to D6. See Notes for Mark, M12.)

**Points for Mark's decision.**

- Under Variant S, nearly every loosening in the readings would be flagged; the pilot index already reports that loosening is "never trust-validated" (a first-pass finding, cited here as context only, not as an example). The flag would then add almost nothing beyond "was loosened". Variant B gives the flag some variation, at the cost of a wider idea of evidence than the paper's definition uses.
- **G15, project-driven loosenings.** hvtracker 70ff756 concerns a search engine's crawl queue, not the agent. qawolf/cli a37883b (2026-05-01) removed "bunx turbo run typecheck lint test build  # all checks (cached, parallel)" when the tool itself was removed. Both meet the letter of the flag. Mark decides whether the flag covers only rules that govern the agent's own work.
- **G16, relocations.** See Code 2, exclusion rule 3.

### 6.4 Outcome window, revision, and reversion (proposed)

- **Outcome window:** from the first commit after the rule's first appearance to the last commit touching the file in the published history. Measure the time to the first event in two ways: the number of later commits that touch the file (primary, because it matches the paper's "commits after that appearance"), and calendar days (secondary).
- **Revision:** a later commit that changes what the rule asks of the agent (its action, object, condition, exception, holder, or strength), or deletes it.
- **Not a revision:** whitespace, typo fixes, formatting, reflow, renumbering, moving unchanged text within the file, refreshed generated counts, and translation that keeps the meaning.
- **Reversion:** a revision that deletes the rule, restores an earlier version, makes it optional, adds an exception, or reduces the cases it covers. This follows the paper ("a later commit that undoes the rule or narrows it"); "narrows" here means it reduces what the rule demands of the agent. A tightening is a revision but not a reversion.
- **Record per rule:** the first event type (revision that tightens, reversion, or none), its commit, the number of file commits from first appearance, and the days.
- **Censoring:** a rule with no event by the last commit is censored at the last commit.
- **Whole-file deletion** counts as a reversion of every rule in the file, unless the same commit or the next commit touching the file restores the rule. Joseamica/avoqado-server d4aaa94 deleted the file on 2025-09-14 inside a commit about caching, and 6ed39ba recreated it on 2025-10-20. A rename that git records as the same file is not a deletion (firelex/jeff-code 508d1bb, CLAUDE.md to AGENTS.md).

**Gray areas.**

- **G17, translation that changes behavior.** excatt/superclaude-plusplus d0cc497 translated the file to English; 6dde6ad restored the Korean trigger words because matching broke. This sketch counts a translation as a revision only when a later commit shows that its meaning changed. That uses information from later in the window, so Mark may prefer to count every translation as a revision.
- **G18, rules moved to another file** look like deletions. The paper's Limitations already say a moved rule and a given-up rule look alike. Proposal: record "relocated (named destination)" as its own outcome type and report the test with and without it.
- **G19, the outcome of a loosened version.** Undoing a loosening is a tightening, so it counts as a revision, not a reversion. Mark decides whether the prediction for unchecked loosening should use "any revision" as its outcome.

## 7. Application protocol (skeleton)

- Blind human coding: Mark codes the assigned histories in the seeded order, without access to the discovery readings or the machine output. [PENDING]
- Machine coding: the frozen codebook is applied to the same histories by recorded runs. Each run records its exact prompt, model, and input hash, so it can be repeated. [PENDING]
- Agreement: reported as human versus machine. Never described as inter-rater agreement between two humans. Disagreements are recorded per code and per value. [PENDING]
- Evidence gates: every commit hash cited must exist in the history, and every quoted string must match the patch verbatim, for both human and machine output.

## 8. Instruction brief for the codebook sketch

When the derivation set is complete, the sketch instruction to Claude Opus 5.5 (thinking: high) is:

Inputs:

- The 30 gated discovery readings (the completed uniform set, with replacements).
- The pilot episode cards and their codes (Appendix A of the paper).
- This template.

Task:

- Fill every [TO SKETCH] slot.
- Adopt or reject each observed subtype in section 2, with reasoning.
- Propose operational definitions for the two rule-level flags in section 6.
- Put any proposed new code or value in a separate proposals section.

Review and freeze:

- Mark checks each definition against two or three readings not used for its example.
- Mark extends, then freezes version 1 and records the freeze.
- After the freeze, the codebook changes only by recorded amendment.

## 9. Proposals (separate from the codes)

None of these change the five codes or their decided values. Each can be accepted or rejected on its own.

**P1. An episode boundary rule (a recording rule for section 0, not a new code).** An episode's response must contain text that instructs or constrains the coding agent: it tells the agent to do, not do, check, or ask something. A failure followed only by a description of new product behavior or a corrected fact is recorded as "project update, not an episode".

- Why: the readings of project-leaning files count product bug fixes as episodes. Abhay557/indian-fakedata E1 to E8 document library fixes in the skill file; Weixi779/WICompress, gemvc/gemvc, alexshamrai/junit-ctrf-reporter, and parts of mdelapenya/biomelab do the same. The contrast case shows the other side of the boundary: its reading treats rule forms with no prior failure as "prospective controls rather than repair episodes".
- Effect to weigh: applying P1 would lower episode counts in project-leaning files and could bring a file close to zero episodes (indian-fakedata is the most exposed), which bears on derivation membership. That is Mark's call; this sketch does not apply P1 anywhere above.

**P2. A rule-level field: Purpose stated (yes or no), coded at first appearance.** The rule text, in the same bullet or sentence group, states what the rule is for: a goal ("so that", "to"), a reason ("because"), or the consequence of not following it.

- Why: the paper's prediction E2 says "The codebook records whether a rule states its purpose", but none of the five codes does. The readings already record "purpose stated" in each card's first-pass coding, so the field has precedent. Keep it separate from the empty-compliance flag (section 6.2, Option B).

**P3. Owner choice as a trigger.** Default in this sketch: a qualifier, "Not stated (owner preference stated)". Option: promote it to a sixth trigger value, "Owner choice", if Mark expects it often in the test files. Anchors: zh667/ScCsgoKnives e8ea20d ("disabled by user choice"); YugantM/hvtracker 70ff756 (owner lifts a pause).

**P4. Holder qualifiers.** Make "(automatic: mechanism)" and "(approval: who)" formal qualifiers on "gated". Option: add a fourth holder, "held by infrastructure", for checks no person or agent runs (CI, hooks, sandboxes), and a "shared" holder for checks run by a machine and then a person (liustack/vibemaster 0ad283d).

**P5. Episode-level qualifiers drawn from the outline's finer warning signs** (the template notes suggest exactly this place for them). Recording fields, not codes:

- "approval generalized" (kraftbj/dotfiles 83fcffc);
- "authorizer drift" (an exception whose authorizer moves from the user to the agent; no gated example, see M12);
- "relocated" (Code 2, exclusion rule 3);
- "fleet" for rules about other agents' work in the same repository (firelex/jeff-code 5c59cae, johanzander/bess-manager 76365e3, zh667/ScCsgoKnives 47bb05d, bzenowich/arm6309 0daf5ee). The pilot index calls these fleet rules.

**P6. Truncated input for the flags (an application-protocol note; section 7 is left as written).** Code both flags from the history cut at the first-appearance commit, record that input's hash, and code the outcome window in a separate run.

**P7. A tighter evidence gate.** Add to the gates: "a quoted rule text must be added (or, for a removal, deleted) in the cited commit." The published readings pass the current gate, which checks that a quote appears verbatim somewhere in the patch. A rough scripted pass over all episode cards found 484 of 515 parsed quotes added in the cited commit. Most of the rest are deliberate quotes of removed lines or of commit messages. At least two cards, however, quote text that was already in the file as the response's rule text:

- Cardinal-1986/cardinal-inspections, reading E5, cites 15a788d for "Do not report a green jsdom run as proof a colour is right.", but that line was added in 3606fea (2026-07-27), the first commit of the history.
- johanzander/bess-manager, reading E1, cites 38921f5 for "Only the repo owner can trigger bot commands.", but in that commit the line is unchanged context; it was added in 8143a9d (2026-05-01).

Neither changes an episode's existence. Both would mislead a coder who reads the card's rule text as the response.

## Gray-area register (decide before the freeze)

| ID | Where | Question for Mark |
|---|---|---|
| G1 | Code 1, exclusion 2 | Is product behavior described in the file (biomelab 5972a2a) an allocation? |
| G2 | Code 1, decision 5 | Is a threshold the agent applies to itself (ifq 11328d3) "held by the agent" or "gated"? |
| G3 | Code 1, decision 7 | Does shared checking (machine, then person) need its own holder? (P4) |
| G4 | Code 2, subtypes | Tempering in the wide sense (capability, tool, metric, enforcement status) or evidence only? |
| G5 | Code 2, exclusion 3 | Do relocations whose destination is not visible count as loosening for the flag? |
| G6 | Code 2, decision 2 | Accept the precedence order for the primary move? |
| G7 | Code 2, decision 4 | Approvals as scope limits, gates as evidence only? |
| G8 | Code 2, decision 5 | "Never" rules: how to split promise and scope limit when both fit? |
| G9 | Code 3, decision 1 and integrity example | False clean reports from broken instruments (arm6309 8b764c1): competence or integrity? Must integrity show an earlier rule in the file (OpenGGF fcb59a9)? |
| G10 | Code 4, decision 1 | Accept "trigger first, then response" even where readings coded otherwise (OpenGGF 37e0d45)? |
| G11 | Code 5, exclusion 1 | Confirm the K4 test (subject does not mention the rule or its problem). |
| G12 | Code 2, inclusion 7 | Count a changed authorizer as loosening? (No gated example; see M12.) |
| G13 | 6.2 | Are approval conditions inside or outside empty compliance? |
| G14 | 6.2 | Does a stated observable purpose count as a result condition? |
| G15 | 6.3 | Does the loosening flag cover rules that do not govern the agent's own work? |
| G16 | 6.3 | Relocations and the loosening flag (same as G5). |
| G17 | 6.4 | Translation: revision always, or only when meaning changes? |
| G18 | 6.4 | Add "relocated" as an outcome type? |
| G19 | 6.4 | Outcome for loosened versions: any revision? |

Choices this sketch had to make that are not gray but deserve a look: Variant S or B in 6.3 (no default is set; the paper's wording points to S), and Option A for empty compliance (recommended).

## Notes for Mark (not for the paper)

Template notes, kept as written:

- The five codes and their values are transcribed from the pilot evidence docx (Appendix A, "What the codes mean" table plus the card values). Check the transcription against the docx before instructing Claude.
- The subtype list in section 2 comes from the pilot cards (O2, B2, K2) and the deep-dive readings (tempering). If any subtype came from a retired first-pass reading rather than a gated one, drop it; tempering appears in gated readings of several files, including cardinal-inspections.
- Section 6's flags intentionally do not copy the outline's six warning-sign list (ledger D6). The two signs are the ones the paper's predictions use. If you want the outline's finer signs (reason missing, approval generalized, and so on) as recording fields, they fit as episode-level qualifiers, not as new codes.
- The H3 reference in section 0 follows the pilot docx ("matters for H3"). Confirm the hypothesis numbering before this text goes anywhere near the paper.

Sketch notes (mismatches and checks found while filling the template):

- **M1, H3.** The draft paper v2 has no numbered hypotheses. Its predictions are tagged [E1] (flagged rules are revised or reverted sooner) and [E2] (rules that state their purpose are less often met in letter only). Who wrote a rule appears in the paper only in Limitations ("agents sometimes drafting rules themselves", ledger B7). Section 0's "matters for H3" therefore points at nothing in v2. The co-author lines do matter in the corpus: for example, bess-manager 048e480 and hvtracker 70ff756 (the pause lifted "before its criterion was met") carry Claude co-author lines, and BeSpunky/claude-toolkit 83764d7, also co-authored, opens its message with "CORRECTION TO 46b80e5." and admits a misread diagnosis. (46b80e5 does not touch the rules file, so its own co-author line is not in this history.)
- **M2, E2 and the codes.** The paper says "The codebook records whether a rule states its purpose". None of the five codes does. Proposal P2 adds a field.
- **M3, derivation membership.** The readings index now shows 31 readings published and 0 pending, so [PENDING: final episode-bearing membership] can be resolved: 30 episode-bearing files, with mdelapenya/biomelab (rank 31) replacing castilloglenn/rl-agent-for-fun (rank 5, retained as a contrast case). The paper's "the 30 most-revised conduct and mixed files" is no longer exact: it is 29 of the original 30 plus the next file in rank order. "24 to 256 commits each" still holds.
- **M4, "five codes and their values".** The paper and Appendix D say the template "fixes the five codes and their values". If Tempering is adopted, Code 2 has six values; the number of codes is unchanged. The three coded examples in Appendix D.2 use value names this sketch keeps (verification gate, scope limit), so they need no change. Appendix D was not edited.
- **M5, blindness of the human coding.** Section 7 says the human coding is done "without access to the discovery readings or the machine output". The second half holds; the first half cannot, because reviewing this sketch means reading quoted episodes from the derivation files, and the recode draw in `selection.yaml` is over those files. Suggested wording for the freeze (section 7 is left unchanged here): "Blind human coding: Mark codes the assigned histories in the seeded order before seeing the machine coding of those histories. He has read the discovery readings and the codebook's worked examples, which quote derivation files. No one, human or model, has read the test files." Appendix A, item 5, can reuse the same sentence.
- **M6, recode frame.** The recode draw frame is "the 29 original derivation files", which includes rl-agent-for-fun, now a zero-episode contrast case. If it is drawn, the human will code a file the derivation set excludes.
- **M7, pilot cards inferred.** The Appendix A docx was not available here. From the pilot index, this sketch infers: O2 is OpenGGF 6ecd859 (the unread gate); B2 is bess-manager 0579ffb (Bash hooks dropped for the OS sandbox); K2 is kraftbj 9473c57 (faithful reproduction); K4 is a kraftbj commit whose reason sits in an unrelated commit, possibly 3f5b881 or 329d2e1. Please confirm, especially K4 (G11).
- **M8, terms in the readings.** The readings say "scope restriction" for the codebook's "scope limit", and "gate removal/loosening" for "gate removed or narrowed". Their "reason recorded: yes" does not separate the commit message from the rule text, so their values cannot be copied straight into Code 5.
- **M9, small data notes.** `selection.yaml` writes `nisshi-io_nisshi` where the index writes `nisshi-io/nisshi`. The BeSpunky/claude-toolkit index row says 57 commits; its reading reports 55 in both source files.
- **M10, quote attribution.** See proposal P7. The worked examples in this sketch all pass the stricter check.
- **M11, alignment with the Appendix A placeholder.** Four points to settle when Appendix A is filled:
  - Item 2 lists six categories, the sixth being "whether the purpose is stated (Lee & See, 2004)". The template fixes five codes. Proposal P2 records purpose as a rule-level field; if adopted, Appendix A should present it next to the flags, not as a sixth episode code.
  - Item 2 names the repair moves "promise, explanation, scope limit, check, check removed". The codebook names are "verification gate" and "gate removed or narrowed", plus Tempering if adopted. Use one set of names.
  - Item 2 gives the violation type as "competence or integrity". The trigger code has five values (adding design conflict, cost of the check, not stated).
  - Item 4 describes the coded unit as "a rule at its first appearance". That is the unit for the flags. The five codes use the repair episode as their unit (section 0). Appendix A should name both units.
- **M12, ledger D4 to D6.** Appendix A says no first-pass finding from the retired deep dives may re-enter as a codebook example. The first version of this sketch broke that rule once: it used the StepCOVNet `--no-verify` authorizer change as an illustration in 6.3 and in P5. That case was found by the retired pilot; the gated reading does not count it. It is now removed from the codebook body. The rule it illustrated (G12) stays, with no example. If you want an example, it has to come from a gated reading or from your own reading of a raw patch, recorded as such. The phrase "never trust-validated" in 6.3 is also a pilot finding; it is cited as context, not as an example. The pilot card identifications in M7 come from the pilot index too, and are marked as inferences.


