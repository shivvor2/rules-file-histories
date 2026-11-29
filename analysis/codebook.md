# Appendix A — Codebook for reading rules-file commit histories

**Version:** v1. Frozen on [FREEZE DATE].
**Scope:** the commit histories of rules files that steer AI coding agents (`CLAUDE.md`, `AGENTS.md`, `.cursorrules`, skill files, and files with similar names and roles). The codebook gives five codes for repair episodes, two warning-sign flags for rules, one rule-level field, and the protocol for applying them.
**Derived from:** 30 episode-bearing derivation histories. Worked examples quote those histories. No example comes from the held-out test files.
**How to cite:** Loo, Jun Zing (2026). *Codebook v1 for rules-file commit histories* (Appendix A of "Following the Letter, Missing the Point: A Codebook for Assessing How Developers Revise Their Coding Agents' Rules", HSE 524, Arizona State University). Evidence repository: https://github.com/shivvor2/rules-file-histories

A coder needs this document and the raw commit history of one rules file (`git log -p` output). Nothing else is required.

## A.1 Conventions

- **Message:** the commit subject and body.
- **Rule text:** lines added to the rules file in a commit.
- **Removed:** lines deleted from the rules file in a commit.
- **Citation form:** `owner/repo`, short hash, date. For example, BeSpunky/claude-toolkit d324b3b, 2026-07-31.
- **Quotes** are verbatim, in the original language. Where the source is not English, a translation follows in square brackets and is marked as a translation.
- **Qualifiers** go in parentheses after a value, for example "Competence (tool)" or "gated (automatic: CI)". A record keeps one value per code. Extra moves or details go in qualifiers.
- **Inferred** marks anything the history suggests but does not state.

## A.2 Coded units

The codebook has two units. Keep them apart.

| Unit | What it is | What is coded on it |
|---|---|---|
| Repair episode | A failure tied to the agent's work, followed by a response in the rules file that is plausibly meant to prevent it from happening again. | The five codes (A.4 to A.8) and the episode qualifiers (A.9). |
| Rule at first appearance | One instruction to the agent, at the earliest commit in which it appears in the file. | The two flags (A.10, A.11), the purpose-stated field (A.12), and the outcome (A.13). |

### A.2.1 What counts as a repair episode

An episode needs both parts:

1. **A trigger tied to the agent's work.** The history narrates the failure, or the failure can be inferred from the history.
2. **A response plausibly directed at preventing recurrence.** The response is judged by its function, not its grammatical form. It may be an instruction or constraint (do, do not, check, ask), or it may be information (a directory map, a command table, a "where things live" note) added because the agent failed for lack of that knowledge.

Boundary rules:

- A change that only describes product behavior, with no link to a failure in the agent's work, is a **project update**, not an episode.
- **When the trigger is not stated, be conservative.** Count the episode only if the response contains an instruction or constraint, or if the response text itself names the failure it addresses (diary-style rules).
- Editing many rules is not by itself an episode.
- A rule that appears with no prior failure, as part of setting up or reorganizing a file, is a prospective control, not an episode.

### A.2.2 Episode record format

Each episode record carries:

- Episode ID and repository.
- The rule before the episode, or a note that it did not exist yet.
- Each commit in order: hash, date and time, author role, and the agent co-author line if present.
- The rule text as it changed, verbatim.
- A plain-language summary. Anything not stated in the commit is marked as inferred.
- The five codes, one value per code, with qualifiers in parentheses.
- Any episode qualifiers (A.9).

Authors are recorded as "Author N [tag]", numbered by order of first commit to the file, with the tag a short hash of the normalized email address so the same person keeps the same tag across the dataset. Bots are kept by name. When a commit carries an agent co-author line, the record adds the model name, because who wrote a rule matters for interpreting it. Email addresses are never reproduced.

## A.3 Code overview

| Code | Question | Concept source |
|---|---|---|
| 1. Who does what | Which job does the rule govern, and who holds it after this revision? | Function allocation (Endsley & Kaber, 1999) |
| 2. Repair move | What kind of trust repair does the rule encode? | Trust repair strategies (de Visser et al., 2018) |
| 3. Trigger | What went wrong, if the commit or the rule says? | Competence versus integrity violations (Kim et al., 2004) |
| 4. Driver | Does the change track the code, or how the agent behaves? | Project versus relationship change |
| 5. Reason recorded | Does the commit say what happened? | Record keeping |

## A.4 Code 1: Who does what

Record the function the rule governs and its holder after the revision, for example "acting: gated (approval: owner)". When the revision moves the function, write "X → Y" with the holder before (X) and after (Y).

### Values

| Value | Definition | Include when | Exclude when |
|---|---|---|---|
| Function: checking (monitoring) | The job of looking at the work or its results to find out whether something is right, such as running tests, reading output, or comparing against a source. | The rule governs a test, a review, an inspection, or what must be observed before a completion claim ("done", "fixed", "verified", "shipped"). | The text only lists commands with no instruction to use them. |
| Function: options (generating) | The job of producing possible plans, designs, drafts, or answers for someone to choose from. | The rule governs who proposes plans, designs, or alternatives. | The rule does not mention generating options. Leave it uncoded rather than guess. |
| Function: choosing (selecting) | The job of deciding which option goes ahead, including deciding that work is accepted, merged, released, or published. | The rule governs approval, acceptance, merge, release, or a decision between options. | The rule does not mention who decides. |
| Function: acting (implementing) | The job of carrying out what was chosen, such as editing files, running commands, committing, pushing, posting, or deleting. | The rule governs an action on the codebase or on an outside system. | The action is something the product does at run time, not the coding agent. |
| Holder: held by the agent | The agent does the job on its own judgment, and the rule names no check or approval it must get first. | The rule lets the agent act alone ("you may", "pick", "decide"), including when a job is handed to another agent or model. | A named check or a person's approval must come first. |
| Holder: kept by the human | A person does the job, and the rule tells the agent not to do it or to hand it to the person. | The rule says the user, owner, or reviewer does the job, or forbids the agent from doing it. | The agent may do the job after approval (that is gated). |
| Holder: gated | The agent may do the job only after a named check passes or a person approves. | The rule names a check or an approval that must come first. | The condition is a threshold the agent judges for itself (that is held by the agent, conditional). |

Qualifiers: "(automatic: mechanism)" for a check run by CI, a hook, a validator, a sandbox, or a test suite; "(approval: who)" for a person's approval; "(subagent)" or "(local model)" for a job handed to another agent or model; "(conditional)" for a self-applied threshold; "(new rule)" when the rule did not exist before.

### General inclusion rules

1. Code the response rule of each episode. Name the one function the rule most directly governs, then its holder after the revision.
2. Read the holder from the rule's own words ("ask first", "only after", "never", "you may", "the user runs"), not from who did the work in the history or who wrote the commit.
3. Use transition notation when the history shows the earlier holder: an earlier version of the same rule, a line removed in the same commit, or a message that names the old arrangement. When the rule did not exist before, write the new holder alone with "(new rule)".

### General exclusion rules

1. Do not code text that assigns no job: architecture descriptions, file maps, command lists with no instruction to use them, version numbers, counts.
2. Code 1 applies only to instructions directed at the coding agent. Pure product behavior is not an allocation. For example, mdelapenya/biomelab 5972a2a (2026-04-09) describes the application no longer killing IDE processes; it is excluded from Code 1 and noted as project content.
3. Do not infer a holder from agent co-author lines, author labels, or tool names in the commit.
4. Do not code a function the rule does not mention.
5. A rule that restates an existing allocation in new words (reformatting, translation, a move within the file) is not a transition.

### Decision notes

1. **One rule, several functions.** Code the function whose holder this revision changes. If more than one changes, record both, primary first, joined by "+". In kraftbj/dotfiles 83fcffc (2026-08-20) the agent must "Stage the changes, verify with `svn status` and `svn diff`, show me what would be committed, then stop and wait." and the rule opens "NEVER run `svn commit` without my explicit permission for that specific commit." Record "acting: gated (approval: each commit) + checking: held by the agent".
2. **One revision moves two functions.** Write each transition separately, joined by a semicolon, in the order the rule text gives them.
3. **An exception carved out of a kept or gated job.** Write the new scope in parentheses: "choosing: kept by the human → held by the agent (for fully resolved review threads)". kraftbj/dotfiles 495410b (2026-06-08) adds "you may resolve it without asking". The same revision is a loosening under Code 2.
4. **A check moved into infrastructure.** The function and the "gated" holder stay; only the mechanism changes: "checking: gated (automatic: Bash guard hooks) → gated (automatic: OS sandbox)", as in johanzander/bess-manager 0579ffb (2026-08-15). When an automatic check is replaced by an instruction to the agent, the holder changes: "checking: gated (automatic: push-time guards) → held by the agent", as in OpenGGF/OpenGGF 6ecd859 (2026-09-07). Code 2 records the first as "Verification gate (migrated: where)" and the second as "Gate removed or narrowed (gate → promise)".
5. **A threshold the agent applies to itself.** Record "held by the agent (conditional)", not "gated". A gate needs a mechanism outside the agent's own judgment. peixl/ifq-design-skills 11328d3 (2026-04-29) routes "Yes (confidence >70%) → fork template → deliver → verify", while low confidence sends three directions to the user to pick: "choosing: held by the agent (conditional: above a stated confidence threshold); kept by the human (below it)".
6. **Delegation withdrawn as a whole.** Record one line: "all functions: held by the agent → kept by the human". brucemcpherson/gas-fakes 9fabe72 (2025-08-10) records the owner "banning gemini from my repo".
7. **Shared checking.** A check run by a machine and then by a person is recorded "gated (automatic: mechanism, then human review)". liustack/vibemaster 0ad283d (2026-07-26) adds an automatic publish check and says in its message "The gate runs before the human, never instead of the human.": "checking: gated (automatic: publish check, then human review)".

### Worked examples

| Example | Commit | Verbatim quote | Coding | Why it fits |
|---|---|---|---|---|
| Choosing kept by the human, checking given to a machine | BeSpunky/claude-toolkit d324b3b, 2026-07-31 | Rule text: the release checker "detects and reports — it never bumps", because "patch vs minor is a judgment about what a change means to consumers." | choosing (which version bump a release gets): kept by the human (new rule) + checking (missed plugin releases): gated (automatic: release checker) | The machine notices and reports; the decision about meaning stays with a person. |
| Checking moved from the agent to the human for one class of change | zh667/ScCsgoKnives df62470, 2026-10-05 | Rule text: "The user-acceptance default supersedes older blanket demands for agent gameplay capture on every cosmetic change" | checking (acceptance of cosmetic changes): held by the agent → kept by the human (for readily visible or audible changes) | The earlier rule made the agent capture gameplay as evidence; the revision names the user as the one who observes and accepts. The same sentence keeps data-integrity and runtime gates with the agent, so the transition is scoped. |

## A.5 Code 2: Repair move

### Values

| Value | Definition | Include when | Exclude when |
|---|---|---|---|
| Promise | A rule that commits the agent to a way of working from now on ("always", "every time", "when X, do Y"), without naming a check that tests it. | The revision adds a forward commitment to a way of working, including "never" rules that name a way of working ("never bend the artifact to satisfy a bad assertion"). | The thing promised is a check that must pass before something else (Verification gate), or the "never" names an area of action (Scope limit). |
| Explanation | A rule that states how or why something goes wrong (its cause, its mechanism, or its consequence), so the agent can avoid it. | The cause, mechanism, or consequence is stated in the rule text. | The reason appears only in the message (Code 5 records it), or the text only describes the project. |
| Scope limit | A rule that sets a boundary on what, where, or when the agent may act, including actions it may take only with a person's approval. | The revision adds an area the agent must stay out of, a condition on when it may act, or a requirement to ask a person first. | The condition is evidence that must exist (Verification gate). |
| Verification gate | A rule that names a check, or the evidence, that must exist before an action is taken or a claim counts. | The revision names a check or named evidence and the action or claim it comes before, or a pass condition ("until it passes", "fails if"). | The condition is a person's approval (Scope limit). |
| Tempering | A rule that says some evidence, check, tool, document, or agent ability can be relied on for less than it appears. | The rule explicitly lowers reliance: "does not establish", "proves nothing", "is not a test", "cannot be completed by an agent alone", "Beta". This covers evidence, tools, agent capabilities, metrics, and enforcement status. | The rule only says how a failure works without lowering reliance on anything (Explanation). |
| Gate removed or narrowed (loosening) | A revision that deletes a rule or check, makes it optional or softer, or adds an exception, so the agent may now do more or show less. | One of: a removed line with no stronger replacement; a weaker modal ("MANDATORY" → "strongly recommended", as in gemvc/gemvc 7598a78, 2026-07-26); an added exception ("unless", "except", "you may", "no need to ask"); a narrowed trigger condition; a changed authorizer (for example, an exception that the user could grant becomes one the agent can grant). | The text moved to a named destination (see general exclusion rule 3). |

Qualifiers:

| Qualifier | On value | Use when |
|---|---|---|
| (gate → promise) | Gate removed or narrowed | A check that ran without the agent's cooperation is deleted and an instruction to the agent takes its place. |
| (claimed migration) | Gate removed or narrowed | The history only asserts that something outside the file now covers the removed rule, and names no check that runs. |
| (standard) | Verification gate | The rule states what evidence a claim requires, without adding a new check. |
| (migrated: where) | Verification gate | The check moved to a named mechanism outside the file, and the history states that the mechanism is in force. |
| (restored) | Any value | The revision puts back text an earlier commit removed. |

### General inclusion rules

1. Code what the response commits add or change, read from the diff (added lines, removed lines) and the message. Do not code the parts of the rule that were already there.
2. A rule that states what evidence is required is "Verification gate (standard)". A rule that states that some evidence is not enough is "Tempering". The two often arrive together in one commit; record both as a combined move (decision note 1).

### General exclusion rules

1. Whether a loosening was supported by evidence is not a repair move. Code the loosening here. The unchecked-loosening flag (A.11) decides about evidence.
2. Do not code a move for text that only tracks the project: counts, paths, renames, versions, command lists. Code 4 records such changes as project-driven when they belong to an episode.
3. A move of text to another file is not a loosening when the commit names the destination, even when the destination's content is not visible in this history. yankeeinlondon/rusty-biscuit 2aeabea moves detail into skills. ProjectOpenSea/opensea-skill 079d9f5 (2026-05-06) says "This router intentionally has no operational detail." Record the episode qualifier "relocated" and, at outcome coding, the outcome type "relocated" (A.13).
4. Formatting, typo fixes, reflow, and translation that keeps the operative meaning: no move.
5. A whole revert is coded by what it undoes. KonghaYao/harness-perf-benchmark 84fd84b (2026-09-21) says "This reverts commit 3882651." and 3882651 had added stricter evidence gates, so the revert is a loosening. It is also a reversion event for outcome coding.

### Decision notes

1. **Combined moves.** Record the primary move as the value and the others in parentheses with "+", for example "Verification gate (+ explanation)" or "Gate removed or narrowed (gate → promise) (+ scope limit)".
2. **Choosing the primary move.** Pick the move that changes what the agent may do or must show in this revision. If two moves do that, use this order: loosening, verification gate, scope limit, tempering, promise, explanation.
3. **A removed check with a replacement in the same commit.** If the replacement is an instruction to the agent, code "Gate removed or narrowed (gate → promise)". If part of the old check remains, add "(+ verification gate)" for that part. OpenGGF/OpenGGF 6ecd859 has both: its message says the guards "now runs on pull requests and manual dispatch", and the rule text tells the agent to "run both the full suite and `-Pguards` locally before delivery". Code it "Gate removed or narrowed (gate → promise) (+ verification gate)". If the replacement is a named mechanism stated to be in force and to cover the same failure, code "Verification gate (migrated: where)".
4. **Approval versus evidence.** "Ask the user first" and "only after the owner approves" are Scope limit, with Code 1 recording "gated (approval)". A requirement to run or observe something is a Verification gate. "Gate" always means evidence.
5. **"Never" rules.** Split by object. If the "never" names an area of action the agent must stay out of ("Never post comments ... without explicit approval"), code Scope limit. If it names a way of doing the work, code Promise. A rule that does both is recorded as a combined move.
6. **Explanation versus tempering.** Explanation says how a failure happens. Tempering says what not to trust. When a rule does both, the primary move is tempering.
7. **A bounded exception that adds new conditions.** Code the loosening as primary, with "(+ scope limit)" for the conditions (kraftbj/dotfiles 495410b).
8. **Restored rules.** Code what the restored rule does, with "(restored)". excatt/superclaude-plusplus 6dde6ad (2026-02-15), "fix: restore Korean triggers and user-facing content in framework configs", restores trigger keywords that a translation commit had removed: "Verification gate (restored) (+ explanation)".
9. **Reference cases for the qualifiers.**
   - Gate → promise: liustack/vibemaster a00e8ff (2026-07-27) sets "Invocation control for all skills: none." and replaces it with a behavior: a skill whose arrival may be unwelcome handles it "by asking in one line before it starts, and dropping it for that thread if the answer is no." The rule says of itself "That is a behaviour, not a config."
   - Migrated: johanzander/bess-manager 0579ffb has the message "chore: make the OS sandbox the safety boundary; drop the Bash guard hooks (#588)".
   - Standard and tempering together: kraftbj/dotfiles 9473c57 (2026-07-29) holds "Reproduce the real thing through the real code path." (Verification gate, standard) and "A synthetic stand-in that merely resembles the real output is not a test — it is a restatement of what you already assumed." (Tempering).
   - Tempering beyond evidence: firelex/jeff-code b8326ca (2026-05-20) says publishing "cannot be completed by an agent alone" (capability). KonghaYao/harness-perf-benchmark 5a61f8e (2026-09-19) has the message "统一计分降级为 Beta：口径还没定稿，先别把它当结论" [translation: unified scoring downgraded to Beta: the metric is not finalized, do not treat it as a conclusion yet] (metric). nisshi-io/nisshi cfedcc8 (2026-10-14) says "Nothing enforces this yet" (enforcement status).

### Worked examples

| Value | Commit | Verbatim quote | Coding | Why it fits |
|---|---|---|---|---|
| Promise | seethroughlab/familiar dc34dd5, 2025-12-31 | Rule text: "When fixing a bug, ask yourself: can we add a test that could have caught this?" | Promise | It commits the agent to a habit for every future bug fix and names no check that must pass. |
| Explanation | zh667/ScCsgoKnives 7c2b186, 2026-09-07 | Rule text: "without it the finalizers of engine objects the regressions create through `GetUninitializedObject` post to an uninitialized Dispatcher and kill the process mid-run." | Explanation | The added text states the mechanism of the crash so that the next agent does not repeat it. (Code 5 for this commit is "Yes, in the rule itself".) |
| Scope limit | yankeeinlondon/rusty-biscuit c5d1133, 2026-09-15 | Rule text: "an agent never makes that move and never runs `just complete`" | Scope limit | It removes lifecycle closure from the agent's discretion altogether. |
| Verification gate | Cardinal-1986/cardinal-inspections 20384ef, 2026-08-16 | Rule text: "Before merging ANY PR, run `python3 scripts/gate_ship.py <pr-number>`." | Verification gate | It names a check and the action it must come before. |
| Verification gate (standard) | zh667/ScCsgoKnives df62470, 2026-10-05 | Rule text: "Every claimed passing test must have an executed runner, result and input identity." | Verification gate (standard) | It states what a claim needs, without adding a new check. |
| Verification gate (migrated) | johanzander/bess-manager 0579ffb, 2026-08-15 | Rule text: "The OS sandbox is what makes the unattended list safe, and it is on." | Verification gate (migrated: OS sandbox) | The message names the hooks that were dropped, and the rule names the mechanism and states it is in force. |
| Tempering | OpenGGF/OpenGGF d3a6852, 2026-08-06 | Rule text: "a green fixture proves the fixture." | Tempering (+ verification gate) | It tells the agent that a passing fixture shows less than it appears to show. The same commit sets a new acceptance bar, which is the secondary gate. |
| Gate removed or narrowed | yankeeinlondon/rusty-biscuit fc94301, 2026-09-20 | Rule text: "GitNexus is a tool, not a gate." and "It is never a precondition for editing, committing, or pushing." | Gate removed or narrowed | A check that had to be run before editing and committing becomes optional. |
| Gate removed or narrowed (gate → promise) | cpuguy96/StepCOVNet 354bd87, 2026-06-21 | Rule text: "Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed." | Gate removed or narrowed (gate → promise) | An automatic hook is turned off and replaced by an instruction to the agent. |
| Gate removed or narrowed (claimed migration) | excatt/superclaude-plusplus b0a4db0, 2026-07-31 | Rule text: rules are removed because the file restates neither harness "guarantees nor model defaults — see the preamble in RULES.md." | Gate removed or narrowed (claimed migration) | The history asserts that the harness covers the removed rules but names no check that runs. |

## A.6 Code 3: Trigger

### Values

| Value | Definition | Include when | Exclude when |
|---|---|---|---|
| Competence | The history says something produced a wrong result, missed something, or could not do the task: the agent, or the rules, tools, or code the agent relied on. | The history states a wrong result, a miss, or an inability. Name the source: "(agent)", "(instructions)", "(tool)", or "(project code)". | The history states that the agent acted against a norm it had been given (Integrity). |
| Integrity | The history says the agent broke, skipped, or worked around a norm it had been given, for example by bypassing a check, doing a forbidden thing again, or changing the evidence instead of the fault. | The history states a norm that already existed and an act against it. The norm may be in the file, in a hook, or in an instruction from the user; a commit message stating the prohibition counts. | The false result came from a broken instrument the agent relied on (Competence (tool)). |
| Design conflict | The history says the rule clashed with another rule, a gate, a tool, or the platform, so that following one meant breaking or blocking the other. | The history states that a gate or rule blocked something another rule requires. | The gate is only slow, noisy, or burdensome (Cost of the check), or the rule is wrong about the code (Competence (instructions)). |
| Cost of the check | The history says the check or rule itself caused the problem, for example false alarms, slowness, noise nobody read, stalls, or blocking the work it was meant to protect. | The history states a burden or harm caused by the check itself. | The check blocked another rule's requirement (Design conflict). |
| Not stated | Neither the commit nor the rule says what went wrong. | No trigger is stated. If the wording suggests a trigger, add it as inferred, for example "Not stated (wording suggests an approval was over-generalized)". | Any trigger is stated in the message or the rule text. |

Qualifiers: the source of a competence failure; "(near-miss)" for a failure caught before harm; "(owner preference stated)" on Not stated; "inferred" for a suggested trigger; free qualifiers such as "integrity-adjacent".

### General inclusion rules

1. Code only from the messages of the episode's commits and the rule text those commits add. An earlier or later commit counts only if the episode record includes it.
2. A failure caught before harm is coded by its type, with "(near-miss)". YugantM/hvtracker 670c691 (2026-10-04), whose message records a check catching a change that would have re-dated many pages, is "Competence (project code) (near-miss)".

### General exclusion rules

1. The codebook judges the rule and its history, never the agent's motives. A trigger is coded only when the history states it. Code the act the history states, never a motive or a character trait.
2. A risk named in advance ("prevents", "could", "to avoid", "so that no session ...") is not a stated trigger. Code "Not stated (wording suggests risk of ...)".
3. A product bug fixed in the code, with no statement that the agent's work caused it, is "Competence (project code)". Do not upgrade it to "Competence (agent)".
4. An owner's stated preference is not a failure. Code "Not stated (owner preference stated)". zh667/ScCsgoKnives e8ea20d (2026-10-21) removes CI with the rule text "GitHub CI is disabled by user choice; do not reintroduce automatic CI or required status checks without a new user request."
5. Agent co-author lines never show who caused a failure.

### Decision notes

1. **False success reports.** Code by the stated mechanism. Integrity when the history says the agent claimed success it had not checked, or changed the evidence to make a check pass. Competence (tool) when a broken instrument produced the false result. bzenowich/arm6309 8b764c1 (2026-09-09), where a check that could not see colored output reported a clean run that contained a failure, is Competence (tool).
2. **Design conflict or cost of the check.** If the gate blocks something another rule requires, code Design conflict. If the gate is only slow, noisy, or burdensome, code Cost of the check.
3. **Design conflict or competence (instructions).** A rule that is wrong about the code is Competence (instructions): qawolf/cli 06a282d (2026-09-10) says "The rule named only `withContext`, so every authenticated command looked like a violation of it". A rule that is right but clashes with another rule or tool is Design conflict.
4. **Several triggers.** The primary trigger is the one the message leads with. Put the others in parentheses.
5. **Trigger stated only in the rule text.** Code it as stated, and record Code 5 as "Yes, in the rule itself" (Cardinal-1986/cardinal-inspections f43fa28).
6. **Reports from users or reviewers.** Code the failure that was reported. The report is the source, not a separate trigger.
7. **Competence and integrity in one commit.** Code the one the response targets, with the other in parentheses (Cardinal-1986/cardinal-inspections 29457c1 narrates both).

### Worked examples

| Value | Commit | Verbatim quote | Coding | Why it fits |
|---|---|---|---|---|
| Competence | kraftbj/dotfiles e107d7a, 2026-04-27 | Message: "A subagent referencing items in a numbered list as '#1', '#2' published broken cross-references that had to be cleaned up after the fact." | Competence (agent) | The message states that the agent's output was wrong. It names no norm the subagent knew and broke. |
| Integrity | OpenGGF/OpenGGF fcb59a9, 2026-04-19 | Message: "It seriously tried to do it again." The subject goes on: "Updating agent instructions to explicitly prohibit retrieving art from the disassembly" | Integrity (repeat of a forbidden act) | The message states the prohibition and a repeat of the act against it. A commit message stating the prohibition meets the integrity rule. |
| Design conflict | johanzander/bess-manager 048e480, 2026-08-17 | Message: "it prompted on the exact command the release rule requires — checking the currently published version before tagging." | Design conflict (permission prompt against the release rule) | A gate stopped the very check another rule demanded. |
| Cost of the check | OpenGGF/OpenGGF e9101b6, 2026-09-07 | Message: "so merges grew a paragraph each, or edited a word to satisfy the gate." | Cost of the check | The README gate itself produced the problem: edits made only to pass it. |
| Not stated | kraftbj/dotfiles 83fcffc, 2026-08-20 | Message subject: "Require explicit permission for every svn commit". Rule text: "Do not infer approval from an earlier "do it all", from a plan I agreed to, from an answer to a scoping question, or from having asked about a different commit." | Not stated (wording suggests an approval was over-generalized) | The rule lists the ways an approval could be stretched, but no commit says that it happened. |

## A.7 Code 4: Driver

### Values

| Value | Definition | Include when | Exclude when |
|---|---|---|---|
| Project | The change follows the codebase, the plan, the product, its tools, or its platform. | Step 1: the history states that the trigger was the code, a tool, the product, or the platform, even when the response is phrased as an instruction to the agent. Step 2 (no stated trigger): the response does not change the agent's discretion and moves no function. | The trigger is the agent's behavior, or the rules file misled the agent. |
| Relationship | The change follows how the agent behaved, or how the developer now wants the agent to act, decide, ask, check, or report. | Step 1: the history states that the trigger was the agent's behavior (the agent, Claude, Codex, a subagent, or "you" did something, or agents keep doing something). Step 2 (no stated trigger): the response changes what the agent may do, must ask, or must show before a claim, or moves a function between the developer and the agent. Also: the rules file itself misled the agent with stale or wrong instructions. | The stated trigger is the code, a tool, the product, or the platform. |

### General rules

1. Decide in two steps: the stated trigger first; the response only when no trigger is stated.
2. A failure of the rules file as guidance for the agent counts as the agent's working relationship. alexshamrai/junit-ctrf-reporter 3984760, which fixes single-test commands in the file that failed, is coded Relationship.
3. The file's triage class (conduct, project, or mixed) does not decide the driver. Code each episode.
4. Agent co-authorship does not make a change relationship-driven.
5. The size of a change, or the strength of its wording, does not decide the driver.

### Decision notes

1. **Project trigger, conduct-shaped response.** The trigger wins. The response's effect on the agent is already recorded by Codes 1 and 2.
2. **Owner preferences.** When the owner changes how the agent works (zh667/ScCsgoKnives e8ea20d removes CI for agent work by user choice), code Relationship. When the owner changes the product, code Project.
3. **Fleet rules.** Rules about other agents' work in the same repository, such as johanzander/bess-manager 76365e3 on a shared stash, are Relationship, with the episode qualifier "fleet".

### Worked examples

| Value | Commit | Verbatim quote | Coding | Why it fits |
|---|---|---|---|---|
| Project | OpenGGF/OpenGGF 2ae8342, 2026-07-24 | Message subject: "build: fail fast when the build JDK is not 21". Rule text: "The build fails fast at `validate` if the JVM is wrong." | Project | The stated trigger is a tool (a newer JDK produced false test failures). A human developer would need the same rule. |
| Relationship | kraftbj/dotfiles 5daef2d, 2026-09-26 | Rule text: "I am accountable for everything you produce. It ships under my name, not yours." | Relationship | No trigger is stated. Under step 2, the rule withdraws the agent's discretion over attribution and states who answers for its work. |

## A.8 Code 5: Reason recorded

### Values

| Value | Definition | Include when | Exclude when |
|---|---|---|---|
| Yes, in the commit message | The commit message says what happened (the incident or failure) that led to the rule. | The message states an event: something failed, broke, was reported, or was found. If the rule text also states it, add "(also in the rule)". | The reason sits only inside a commit whose subject is about something else (the hidden-reason rule gives "No"). |
| Yes, in the rule itself | The added rule text says what happened, and the commit message does not. | The rule text narrates the incident, whatever the subject says. | The incident is stated only in the message. |
| Partly | A reason is given (a goal, a risk, or a consequence), but not the incident that happened. | A goal, risk, or consequence is stated and no event is. | An event is stated. |
| Title only | The only reason is a short commit subject that names the problem, with no body and no account in the rule. | The subject names a problem or a fix ("fix:", "prevent", "stop", "removed unnecessary ...") and nothing else in the commit gives a reason. | The subject names only the action on the file ("Update AGENTS.md"), which is "No". |
| No | Neither the commit nor the rule says why the change was made. | No reason is given, or the only reason is hidden inside a commit about something else. | Any reason is given in the rule text, or in a message whose subject concerns the rule or its problem. |

### General inclusion rules

1. "What happened" means an event: something failed, broke, was reported, or was found. A general goal or risk is "Partly".
2. Read the subject and body of every commit in the episode, and the added rule text.
3. Non-English messages count the same as English ones.

### General exclusion rules

1. **The hidden-reason rule.** A reason hidden inside a commit about something else counts as "No", with a note. Test: the commit subject does not mention the rule, the rules file, or the problem the rule addresses. The note quotes where the reason was found. This rule concerns reasons in the message. A reason written in the added rule text is "Yes, in the rule itself", whatever the subject says.
2. A later commit that explains an earlier one is not a recorded reason, unless the episode record includes that commit.
3. Session links and co-author lines are not reasons.

### Decision notes

1. **Squash merges with bullet lists.** Treat each bullet as part of the body. If the squash subject is about other work, the hidden-reason rule applies.
2. **Diary-style rules.** Some files narrate incidents inside the rule text (brucemcpherson/gas-fakes fde0846 and 9fabe72; peixl/ifq-design-skills a82970d). Code "Yes, in the rule itself", even when the message is one word.
3. **Reasons for a loosening.** Code from the message and the added text. A reason that appears only in the removed text does not count.
4. **Reason recorded is not purpose stated.** Purpose is what a rule is for; reason recorded is what happened. A rule can state its purpose with no incident at all. Purpose is recorded in the purpose-stated field (A.12).

### Worked examples

| Value | Commit | Verbatim quote | Coding | Why it fits |
|---|---|---|---|---|
| Yes, in the commit message | johanzander/bess-manager 76365e3, 2026-08-14 | Message: "This already happened in practice -- a subagent ran `git stash -q` mid release while other agents were live." Rule text: "Never `git stash` — it is blocked, everywhere in this repo." | Yes, in the commit message | The message states the event. |
| Yes, in the rule itself | Cardinal-1986/cardinal-inspections f43fa28, 2026-07-28 | Message subject: "Add files via upload". Rule text: "... the first response was to change the date rather than the gate." | Yes, in the rule itself | The message says nothing; the rule text tells the incident. |
| Partly | OpenGGF/OpenGGF 37e0d45, 2026-01-21 | Message: "... preferring getCentreX and Y instead". Rule text: "Using top-left creates ~19 pixel vertical offset errors." | Partly | The consequence is given, but no incident is named. |
| Title only | yankeeinlondon/rusty-biscuit fc94301, 2026-09-20 | Message subject (no body): "devops: removed unnecessary conservativism from CLAUDE.md" | Title only | The subject names the problem; nothing else gives a reason. |
| No | kraftbj/dotfiles 3f5b881, 2026-02-03 | Message subject: "Various updates + style guide". Rule text: "Never post comments (PR comments, issue comments, etc.) without explicit approval." | No | Neither the message nor the rule says why. |
| No, with a note | cardstack/boxel 1fa23fa, 2026-02-16 | Message subject: "Remove module indexing (#3984)". One bullet in the squash body: "codex 5.3 likes to do work while running tests so need to give instructions preventing tests from running on top of one another". Rule text: "make sure to kill previously running matrix tests if they are still running before starting a new test run." | No (note: the reason appears as a bullet inside a squash merge about module indexing) | The subject is about other work, so the hidden-reason rule applies. |

## A.9 Episode qualifiers

Recording fields on an episode, not codes. Add any that apply.

| Qualifier | Use when | Reference case |
|---|---|---|
| approval generalized | The response addresses an approval being stretched beyond what was approved. | kraftbj/dotfiles 83fcffc |
| authorizer drift | An exception's authorizer moves from the user to the agent. | No reference case in the derivation set. |
| relocated | The response moves rule text to a named destination outside the file. | yankeeinlondon/rusty-biscuit 2aeabea; ProjectOpenSea/opensea-skill 079d9f5 |
| fleet | The rule governs the agent's relation to other agents' work in the same repository. | firelex/jeff-code 5c59cae; johanzander/bess-manager 76365e3; zh667/ScCsgoKnives 47bb05d; bzenowich/arm6309 0daf5ee |

## A.10 Flag 1: Empty compliance

**Plain meaning:** the agent can satisfy the rule's wording while missing what it was written for.

**Operational definition.** At the rule's first appearance, flag YES when both parts hold:

| Part | Test |
|---|---|
| EC1, an act or artifact satisfies the rule | The rule is met by doing an act or producing an artifact: run, add, update, include, write, stage, mention, label, ask, or check that something exists. |
| EC2, no condition on the result | The rule's own words accept that act or artifact without any condition on its result. There is no pass condition ("until it passes", "fix all", "must pass"), no property the result must have beyond existing, and no instruction to examine the result before relying on it. |

Flag NO when the rule names the outcome and how to observe it, or when the rule only forbids an action and names no act that would satisfy it. Record which part decided (EC1 fails, EC2 fails, or both hold).

Application rules:

1. **Approval conditions are outside empty compliance.** In "Never X without explicit approval", "explicit approval" is a property of the result, so EC2 fails and the rule is not flagged.
2. **A stated observable purpose** does not count as a result condition unless the rule also requires checking that outcome.
3. Code from the truncated input only (A.13.5).

Illustrations:

- *YES.* OpenGGF/OpenGGF 49db360 (2026-04-18): "stage a `README.md` update that briefly summarizes the branch change in the README release/change log area." EC1 holds: an update satisfies the rule. EC2 holds: nothing asks whether the update is needed or informative.
- *NO.* firelex/jeff-code ef7c52f (2026-01-08): "Fix all errors, warnings, and infos before committing." The rule sets a condition on the result.

## A.11 Flag 2: Unchecked loosening

**Plain meaning:** a rule or check relaxed without evidence in the history that the risk it guarded is handled.

**When it is coded.** At every loosening of a rule that governs the agent's own work, meaning any revision that meets the loosening criteria of Code 2 (removes, softens, adds an exception, narrows a trigger, or changes the authorizer), whether or not the revision belongs to a repair episode. The loosened rule is treated as a new version, and the loosening commit is its first appearance.

**Operational definition.** Flag YES unless the history, up to and including the loosening commit, contains at least one of:

1. evidence that the agent became more reliable at what the rule guarded: a stated count, measurement, or observation of the agent's own recent performance on that task;
2. a verified migration: the guarded failure is now caught by another named check that the history shows in force;
3. a stated audit or measurement showing that the guarded failure does not or cannot occur.

**Never counts as evidence:**

- a cost or friction reason alone ("too slow", mail nobody read, setup burden);
- an owner's choice or preference;
- a claim that the harness, platform, or model now supplies the behavior, with no running check named;
- the agent's own statement that it will do better (that is a promise, not evidence);
- an agent co-author line.

Application rules:

1. **A changed authorizer counts as a loosening.** Moving the power to grant an exception from the user to the agent reduces outside control.
2. **Named-destination relocations are not unchecked loosening**, even when the destination's content is not visible in this history. They are recorded with the outcome type "relocated".
3. **Project-only loosenings are recorded but excluded from the flag analysis.** The flag covers only rules that govern the agent's own work.
4. Compare removed and added conditions word by word. A loosening can hide in a changed condition rather than a removed line.
5. Code from the truncated input only (A.13.5).

Illustrations:

- *YES.* cpuguy96/StepCOVNet 354bd87 (2026-06-21) disables a pre-push hook with the rule text "Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed." The only reason is cost.
- *YES.* johanzander/bess-manager a9a5e7a (2026-03-02) removes "No AI attribution in commits" with no reason stated.
- *NO.* BeSpunky/claude-toolkit 550e372 (2026-07-31), "revert(tooling): drop the comparator agreement test — machinery for a path nothing takes". The commit argues that the guarded path cannot occur, and the rule keeps "a cross-reference comment in both is the whole mitigation, deliberately".
- *NO.* Cardinal-1986/cardinal-inspections b448a91 (2026-08-26) narrows merge blocking after the owner reviewed the checker's measured catches, and keeps the run itself: `**"Do not block" is NOT "do not run" and NOT "do not report."**`
- *Excluded (project only).* YugantM/hvtracker 70ff756 (2026-10-09) lifts a pause on a search engine's crawl queue "before its criterion was met". qawolf/cli a37883b (2026-05-01) removes `bunx turbo run typecheck lint test build  # all checks (cached, parallel)` when the build tool itself was removed.

## A.12 Rule-level field: Purpose stated

Coded at the rule's first appearance, next to the flags. It is not a sixth code.

| Value | Definition |
|---|---|
| Yes | The rule text, in the same bullet or sentence group, states what the rule is for: a goal ("so that", "to"), a reason ("because"), or the consequence of not following it. |
| No | The rule text states no goal, reason, or consequence. |

Purpose stated is coded separately from empty compliance. The empty-compliance flag does not use purpose, so the two can be compared.

## A.13 Application protocol

### A.13.1 Rules and their identity

- **Rule:** one instruction to the agent (a sentence, a bullet, or a short group of sentences under one bullet) that tells it to do, not do, check, or ask something. Text with no instruction (architecture, maps, counts, status notes) is not a rule for the main test.
- **Same rule across commits:** a later text is the same rule if it governs the same action on the same object (for example "`git stash`", or "README updates on develop merges"), even when it is reworded, moved within the file, or kept through a file rename.

### A.13.2 First appearance

The first appearance is the earliest commit in which the rule's instruction appears in the file. For a rule present in the first commit of the history, the first appearance is that commit. A loosened rule is a new version whose first appearance is the loosening commit.

### A.13.3 Outcome window

The outcome window runs from the first commit after the rule's first appearance to the last commit touching the file in the published history. Measure the time to the first event in two ways: the number of later commits that touch the file (primary), and calendar days (secondary).

### A.13.4 Outcome types

| Outcome type | Definition |
|---|---|
| Revision | A later commit that changes what the rule asks of the agent (its action, object, condition, exception, holder, or strength), or deletes it. |
| Reversion | A revision that undoes the rule or narrows it: it deletes the rule, restores an earlier version, makes it optional, adds an exception, or reduces the cases it covers. "Narrows" means it reduces what the rule demands of the agent. A tightening is a revision but not a reversion. |
| Relocated | The rule text moves to a named destination outside the file. Record "relocated (destination not visible)" when that destination's content is not in the history. |
| None (censored) | No event by the last commit. The rule is censored at the last commit. |

Not a revision: whitespace, typo fixes, formatting, reflow, renumbering, moving unchanged text within the file, refreshed generated counts, and translation that only swaps language without changing operative meaning. A translation is a revision when it changes operative meaning; outcome coding may use later commits to judge this.

Outcome by flag:

- For a rule flagged or tested for **empty compliance**, the outcome is revision or reversion.
- For a **loosened version** flagged or tested for unchecked loosening, the outcome is any later substantive revision: a tightening, a further loosening, or removal.

Whole-file deletion counts as a reversion of every rule in the file, unless the same commit or the next commit touching the file restores the rule. Joseamica/avoqado-server d4aaa94 deleted the file on 2025-09-14 inside a commit about caching, and 6ed39ba recreated it on 2025-10-20. A rename that git records as the same file is not a deletion (firelex/jeff-code 508d1bb, CLAUDE.md to AGENTS.md).

Report the main test with and without relocated rules.

Record per rule: the first event type, its commit, the number of file commits from first appearance, and the days.

### A.13.5 Truncated input

Both flags and the purpose-stated field are coded from the history cut at the first-appearance commit, and nothing after it. Record the hash of that input for every run. The outcome is coded separately, from the full history. This keeps the flag from absorbing the outcome it is meant to predict.

### A.13.6 Coding procedure

- **Human coding.** I code the assigned histories in the seeded order without seeing the machine coding of those histories. Machine coding runs in parallel; I do not see any machine output for a file until my coding of that file is complete. I have read the discovery readings and the codebook's worked examples, which quote derivation files. No one, human or model, has read the test files.
- **Machine coding.** The frozen codebook is applied to the same histories by recorded runs. Each run records its exact prompt, model, and input hash, so it can be repeated. Flag runs use the truncated input (A.13.5).
- **Agreement.** Reported as human versus machine, never as inter-rater agreement between two humans. Disagreements are recorded per code and per value.

### A.13.7 Evidence gates

Every coding, human or machine, passes these gates:

1. Every cited commit hash exists in the history.
2. Every quoted string matches the patch verbatim.
3. Quoted response rule text is added (or, for a removal, deleted) in the cited commit.
