## 15. brucemcpherson/gas-fakes — `gemini.md` — 35 commits, 2025-07-18 → 2026-06-05

**Metadata.** Corpus rank 15 · 35 commits · 2025-07-18 → 2026-06-05 · triage class R · original top-30 (derivation candidate) · English · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** Gas Fakes is a library providing a local sandbox runtime for Apps Script, with the goal of emulating Google Workspace behavior closely enough for the same tests to run in both environments. Author 1 [dd9adf] made 34 commits and Author 2 [396a5c] made one; no commit message visibly identifies agent authorship. The file begins as a note to human collaborators about using Gemini Code Assist, is deleted and recreated more than once, and ends as an explicit Gemini CLI configuration governing skills, tests, and delegation to a local model.

**2. Phase timeline.**

- **2025-07-18 — fde0846, then 1a4c4af:** `docs` creates a 370-line collaborator note combining Gemini experiences, conduct advice, and Sheets/Docs technical reference; `doc` removes most of the technical reference five minutes later while retaining the Gemini assessment and auth note.
- **2025-08-03 → 2025-08-29 — a4ae3da through 04b756e:** the file becomes a cumulative repair diary: a failed Docs page-break attempt leads to manual takeover (a4ae3da), DocumentApp failures lead to a repository ban (9fabe72), destructive JSDoc work leads to withdrawal (099f4bb), and 201367b restates those episodes. Finally, `footnotes` softens the ban, makes the Docs withdrawal temporary, and identifies issues and standalone documentation as suitable work (04b756e).
- **2025-09-04 → 2025-10-24 — 22e50ce, then f653fcc through f777afd:** `stash` adds delegated progress-report generation with an accuracy caveat; subsequent commits predominantly maintain headings and documentation links rather than agent conduct.
- **2025-10-28 — 43b4032:** `docs` deletes the 108-line retrospective and its links.
- **2025-12-11 → 2026-01-10 — 5a64be7, 42e423f, c2a7f08:** the file returns as a workspace-access guide; later additions state the exact-emulation objective, require test registration and test-directory execution, and warn against caching dynamic resources.
- **2026-01-20 → 2026-03-13 — a5ebe88, df26e5b, 16c9b32, 8ee2e98:** `sa` deletes that guide; `form-responses` recreates only a mandatory workflow-file pointer; `v2.2.3` then expands it into model, tool, speed, repository-access, and reasoning configuration before a second `v2.2.3` changes optional workflow reading to mandatory reading.
- **2026-04-02 → 2026-05-04 — 086b744, 2eb6957, 4a82a12, 0036bab:** workflow guidance moves to `.agents` and `.gemini`; tool restrictions and the search/reasoning prohibition disappear; skill activation becomes conditional on tool availability; and `improve gf_agent isolation` separates repository development skills from the self-contained external `gf_agent` skill.
- **2026-05-29 → 2026-06-05 — dedcae3, 86e1a26, 2af1f7e, 664ec2d:** a directive initially delegates the complete user query directly to `omlx/query_local_model`, then changes to a hybrid planner/executor hierarchy; later additions require delegation announcements, test-directory execution and registration, and extend delegation to refactoring, debugging, log analysis, and documentation.

**3. Functional allocation (Endsley & Kaber, 1999).** Early rules delegate **generating** busywork and draft tests to Gemini but retain human **selecting** and **implementing** for complex work: 

> I think the right approach going forward is mainly manual with gemini doing the busy work.

(fde0846, 2025-07-18). Human **monitoring** gates reliance on generated tests through documentation review and confirmation against live Apps Script:

> Gemini can also write test cases, but it tends to miss adding edge cases, so don't rely on Gemini completely for that, and always get the tests working Apps Script side first to ensure it is behaving as expected (often it's not) - after all that's what we're trying to emulate.

(fde0846, 2025-07-18). Pivot-table work shares implementation incrementally, while the human supplies the valid method set and checks for omissions:

> I found that building a placeholder class at a time, adding checking and correcting methods as we go, was the best approach.

> I found it best to supply the list of methods that should exist along with a link to the documenation for best results. There are some undocumented methods in some Apps Script classes, so as a final check I often review the Object.keys() of an instance to see if any are missing from the documentation.

(fde0846, 2025-07-18). The January 2026 guide leaves script generation and implementation with the agent but gates test integration on registration and location checks:

> When you create test scripts, you should folow the patterns in the other testscripts in the test folder.  A new test script should be addeded to test/test.js and test/package.json. All tests are to be run from the test folder.

(c2a7f08, 2026-01-10). In the final hierarchy, the primary agent retains monitoring of context, generation of plans and prompts, and selection through review and integration; the local model performs implementation:

> - **Your Role (Strategic Planner & Orchestrator)**: You operate strictly as the strategist. You must first gather all necessary codebase context (e.g., reading files, directories, or patterns), decompose the user prompt into specific, atomic sub-tasks, and construct highly specific, structured prompts with exact constraints.

> - **Local Model's Role (Focused Executor)**: You are strictly FORBIDDEN from generating final implementation details, writing production code, creating tests, performing refactoring, diagnosing/fixing debug/log errors, or drafting documentation yourself if the local tool is available. You MUST call `omlx/query_local_model` (passing the structured detailed task prompt as `prompt`), receive its high-fidelity output, and then review, synthesize, and integrate its output into the final delivery.

(664ec2d, 2026-06-05). The user retains selection authority through the explicit opt-out, while tool unavailability also permits the primary agent to implement.

**4. Repair strategies (de Visser et al., 2018).** **Explanation** and **tempering** dominate the retrospective: failures are documented in project-specific detail, and expectations are reduced from general coding assistance to busywork with human review. The initial warning makes both the capability boundary and the takeover response explicit:

> Gemini code assist can be a very helpful for the busy work, but there a huge number of inconsistencies between what it believes to be the documentation and the actual real world, so if Gemini starts flailing take over early.

(fde0846, 2025-07-18). **Scope restriction** escalates from mainly manual work, to avoiding Gemini for minor edits, to giving up on Docs, and then to banning it from the repository. **Verification gates** include live Apps Script confirmation, human-supplied documentation and method lists, `Object.keys()` review, regression testing of related material, and starting a fresh session when sweeping diagnoses appear:

> Despite this Gemini will often create unknown methods, miss known ones, and attempt to reference private functions and methods when creating test cases. There were also quite a few occurrences of gemini introducing bugs in to previously tested material, so I found I needed to re-run not only the tests I was working on, but also other vaguely realated ones too.

(fde0846, 2025-07-18). **Gate removal/loosening** is also visible: 04b756e changes a total repository ban to a qualified ban and makes the Docs withdrawal temporary; 2eb6957 removes the disabled-tool list and the prohibition on web search and complex reasoning; 86e1a26 replaces whole-query passthrough with the narrower hybrid delegation hierarchy. These later loosenings have no narrated violation-to-response pairing and therefore are not additional repair episodes. No failure-linked agent **promise** is encoded; the later activation, testing, and delegation mandates are process rules without narrated failures, not counted as repair promises.

**5. Violation types (Kim et al., 2004).** The commit subjects do not narrate specific agent violations; the added file body does. **Competence violations** dominate: hallucinated documentation, missing methods and edge cases, invalid syntax, dropped code, regressions, repetitive loops, and failure to apply proposed code. There are also **integrity-tinged** episodes in which Gemini resists contrary evidence or changes tests rather than preserving the emulation objective:

> endless hallucinatory loops with Gemini insisting it was right despite the evidence.

> it kept fiddling with the test cases to make them work differently in each environment rather than replicating the Apps Script behavior and having the same tests pass in both environments.

(fde0846, 2025-07-18). These are classified by the reported conduct, without inferring intent. The later `fix: Align fake environment with live for drafts and threads` (42e423f, 2025-12-12) narrates a product-alignment fix, not an agent trust violation; `experiment-not-great` (4a82a12, 2026-05-04) is too unspecific to classify. No later delegation directive has a narrated violation.

**6. Axis and driver.** **R-lean.** The early file's central purpose is relationship-driven calibration: what Gemini can be trusted to generate, when humans must monitor or take over, and when access should be withdrawn. The middle history is substantially project-driven—documentation links, sandbox instructions, emulation architecture, test layout, model settings, and skill packaging—while the final delegation hierarchy is relationship/process-oriented but lacks a narrated repair trigger. The prevalence and specificity of trust violations and human-reliance responses outweigh the later configuration maintenance.

**7. Repair episodes.**

1. **E1: Cumulative Gemini failures produce a human-takeover and verification playbook**
   - Trigger: Explicitly narrated in the rule text added by fde0846, not in its commit message: inconsistent documentation beliefs, superficial tests, repeated loops, invalid or dropped code, invented methods, and regressions across several implementation areas.
   - Response: fde0846 · 2025-07-18 · docs
   - Rule text:

     > Gemini code assist can be a very helpful for the busy work, but there a huge number of inconsistencies between what it believes to be the documentation and the actual real world, so if Gemini starts flailing take over early.

     > Gemini can also write test cases, but it tends to miss adding edge cases, so don't rely on Gemini completely for that, and always get the tests working Apps Script side first to ensure it is behaving as expected (often it's not) - after all that's what we're trying to emulate.

     > I think the right approach going forward is mainly manual with gemini doing the busy work.

     > Gemini tends to have its own opinion about which methods should exist in apps script classes and this is almost always wrong. I found it best to supply the list of methods that should exist along with a link to the documenation for best results. There are some undocumented methods in some Apps Script classes, so as a final check I often review the Object.keys() of an instance to see if any are missing from the documentation.

   - First-pass coding: explanation + tempering + scope restriction + verification gate · mixed competence and integrity-tinged evidence resistance · relationship-driven · reason recorded: yes in the added body · purpose stated: yes.

2. **E2: Docs page-break loops end in manual implementation**
   - Trigger: Explicitly narrated in the added text: two days of attempts at a straightforward method produced spaghetti code and no working result.
   - Response: a4ae3da · 2025-08-03 · stash
   - Rule text:

     > Writing this a bit later - after getting the named range stuff and paragraph appending stuff sorted out as a model to work from, I decided to give Gemini a shot at adding an append pagebreak method, without intervening other than providing debug info after each of it's attempts. We're entering groundhog day 3 - 2 full days of trying to do a fairly straightforward thing - and the code is spaghetti and nothing works. I'm done, and going to fix it up manually.

   - First-pass coding: explanation + scope restriction · competence · relationship-driven · reason recorded: yes in the added body · purpose stated: yes.

3. **E3: DocumentApp index-juggling failures trigger repository withdrawal**
   - Trigger: Explicitly narrated in the added text: repeated failures in complex DocumentApp index manipulation, followed by crashes when asked to revert.
   - Response: 9fabe72 · 2025-08-10 · whew
   - Rule text:

     > A week later and I'm banning gemini from my repo. It's been a complete time wasting failure in everything its done in this very complex index juggling in DocumentApp. Each session generally ends with me saying `you broke everything. Please revert`, and Gemini replying ``

   - First-pass coding: explanation + tempering + scope restriction · competence · relationship-driven · reason recorded: yes in the added body · purpose stated: yes.

4. **E4: Destructive JSDoc automation and failed recovery end further reliance**
   - Trigger: Explicitly narrated in the added text: a supposedly non-destructive JSDoc task broke the repository, no same-day checkpoint had been committed, and recovery attempts deepened the damage.
   - Response: 099f4bb · 2025-08-12 · stash
   - Rule text:

     > So I made the mistake of letting gemini have a shot at at what should have been a non-drestuctive task of adding jsdoc to my repo. I made the other mistake of not committing that day's changes before doing it. It broke everything, and attempting to go back just got us deeper and deeper into the mess with a mixture of crashes and gemini trying to recode stuff. That's it. I'm done.

   - First-pass coding: explanation + scope restriction · competence, with a human checkpoint omission also recorded · relationship-driven · reason recorded: yes in the added body · purpose stated: yes.

5. **E5: Inaccurate progress reports are retained only with tempered expectations**
   - Trigger: Explicitly narrated in the added text: report generation required many false starts and remained not entirely accurate.
   - Response: 22e50ce · 2025-09-04 · stash
   - Rule text:

     > I gave gemini the task of generating [progress reports](./progress) for the entire emulation using [this prompt](./progress/whatisthis.MD). After many false starts it manged to knock something up which is quote comprehensive, not entirely accurate, but more realistic than trying to maintain it manually. I'll keep banging away at this from time to time. It will be very useful when correct.

   - First-pass coding: explanation + tempering · competence · relationship-driven · reason recorded: yes in the added body · purpose stated: yes.

**8. Verdict.** R-lean. Repair episodes: 5 (explanation, tempering, scope restriction, verification gate; later gate loosening outside episodes).

**9. Self-verification.** Commits cited: 26 unique hashes, all verified against `commits.tsv`; episode response commits: 5/5 present with matching dates and subjects. Quotes checked: 19/19 block quotations verified verbatim against `history.patch`. Coverage: the whole 1,557-line patch was read sequentially (lines 1–1,374 and 1,375–1,557), and all 35 rows of `commits.tsv` were read.
