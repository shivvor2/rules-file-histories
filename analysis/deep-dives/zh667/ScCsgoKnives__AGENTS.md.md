## 06. zh667/ScCsgoKnives — `AGENTS.md` — 82 commits, 2026-09-06 → 2026-10-21

**Metadata.** Corpus rank 06 · 82 commits · 2026-09-06 → 2026-10-21 · triage class R · original top-30 · English, with isolated Chinese interface labels · raw sources used: history.patch, commits.tsv

**1. Introduction.** ScCsgoKnives is a Survivalcraft mod line adding CS2 weapons, knives, skins, tactical actors and Full/Lite/Mini package variants, with substantial save-compatibility and release tooling. Every commit is labeled Author 1 [7eb69f]; six commits explicitly carry Claude co-author trailers, while the remaining messages do not establish agent authorship. The file began as project conventions and a running release/override log, then became one shared instruction source for Codex and Claude Code covering cross-host allocation, acceptance evidence, implementation limits and Git approval.

**2. Phase timeline.**

- `dbbe734` (2026-09-06) created the file with CS2-hand, stable-ID, asset-removal, packaging and evidence-reporting conventions; `79e54df` (2026-09-06) and `64ada76` (2026-09-06) added no-durability and Full/Lite rules.
- `d59dbba` (2026-09-06) established a Syncthing/Git handoff between Windows Codex and VPS Claude. `5235e09` (2026-09-07) and `7c2b186` (2026-09-07) added durable technical lessons for texture threading and headless checks.
- `0910397` (2026-09-08) paused non-M4 milestones; `2e03167` (2026-09-08) and `cf39f60` (2026-09-08) then expanded authorized migration and added save-conversion, unknown-format and fixture gates. `47bb05d` (2026-09-08) replaced the reset-based peer handoff with preservation-oriented Git rules.
- From `a85809f` (2026-09-09) through `a6316e6` (2026-09-27), the file accumulated prepended, user-directed feature and release instructions: growth, input, tactical additions, compatibility revisions, mobile optimization and package splitting.
- `9426484` (2026-09-25) and `04e8a94` (2026-09-25) encoded responses to missing gun records and a reported 1.2.0 migration failure. Immediately after the snapshot audit in `6aade7b` (2026-09-25), `0a510c1` (2026-09-25) removed the automatic-backup requirement while retaining detached validation and state conservation.
- `ea083f0` (2026-09-28) replaced the 599-line accumulated override log with a 48-line current-truth file, moving task status and detail into task, specialist and release documents.
- `df62470` (2026-10-05) and `ccbcfbf` (2026-10-05) added requirement-preservation, scenario-acceptance, platform-specific verification, user-observation defaults and architecture/test-integrity safeguards.
- `68c410b` (2026-10-06) and `a186cc1` (2026-10-06) gated direct work and merges and tightened Git operations for the synced tree. `bbff00f` (2026-10-21) added required GitHub checks, then `e8ea20d` (2026-10-21) removed automated CI and required checks later that day by user choice.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated to the agent, with user observation retained where appropriate.** The agent must establish a baseline, reproduce defects, inspect affected paths and preserve evidence; the reporting rule states: "Report packaged-DLL checks separately from actual game testing; an offline render is not an in-game screenshot." Completion claims are gated by execution evidence: "Every claimed passing test must have an executed runner, result and input identity." Readily visible/audible acceptance is assigned to the user, while hidden correctness remains the agent's responsibility.
- **Generating — shared but bounded.** The host split explicitly allocates planning and review to the desktop agent and causal verification plus implementation to the VPS agent: "Windows desktop agent handles user media, planning and review; readily visible/audible changes default to user acceptance under the verification rules below. VPS agent verifies causes against code and implements scoped changes." The agent may generate proposals and briefs, but "Do not turn optional ideas into unrequested systems."
- **Selecting — requirements and consequential approvals remain with the user; technical selection is delegated only inside them.** The rules forbid substituting the agent's preferred result: "Do not silently replace a requirement with a supposedly better alternative or a similar outcome." Release selection is separately gated: "Merge into `main` only after the user explicitly approves merging that specific task's changes."
- **Implementing — delegated and verification-gated, with installation and destructive actions excluded unless authorized.** The normal implementation endpoint is: "After completing the scoped changes and applicable verification, commit and push the task branch to its corresponding remote branch." The human retains authorization over effects outside the source task: "Do not install packages into the user's Mods/device, modify original worlds, patch third-party providers or delete source assets/backups without task-specific authorization."

**4. Repair strategies (de Visser et al., 2018).**

- **Promise:** Forward commitments recur around data and work preservation, including "never reset, restore, stash or commit someone else's work as routine cleanup."
- **Explanation:** Failures are converted into causal guidance, as in "`Engine.Graphics.Texture2D.Load` creates the GL object on the calling thread with no dispatch and no check," followed by the required main-thread initialization sequence.
- **Tempering:** The file repeatedly limits what evidence establishes, for example "Native Windows fixtures do not establish Android acceptance."
- **Scope restriction:** Planning does not authorize implementation; third-party mods, installed packages and original worlds are protected; and "Merge into `main` only after the user explicitly approves merging that specific task's changes."
- **Verification gate:** Save migrations require detached validation, fixtures and reload/failure checks; releases require change-appropriate checks; and "Every claimed passing test must have an executed runner, result and input identity."
- **Gate removal or loosening:** `0a510c1` (2026-09-25) removes automatic backups after their world-size cost is audited; `df62470` (2026-10-05) replaces blanket cosmetic gameplay capture with user observation plus targeted probes; `e8ea20d` (2026-10-21) states "GitHub CI is disabled by user choice; do not reintroduce automatic CI or required status checks without a new user request." Earlier, `59f94be` (2026-10-06) loosens the Windows-only Git restriction before `a186cc1` (2026-10-06) reimposes host limits on tree-rewriting operations.

**5. Violation types (Kim et al., 2004).** Narrated failures are predominantly competence/product failures: the worker-thread texture initialization and black rendering in `5235e09` (2026-09-07), the headless-check crash in `7c2b186` (2026-09-07), the native XML rejection in `928280d` (2026-09-24), and the reported migration failure in `04e8a94` (2026-09-25). The World7 record loss in `9426484` (2026-09-25) is a data-integrity failure, but the history expressly says its source was not verified, so it does not establish agent responsibility. No completed agent integrity violation is explicitly narrated; later integrity-oriented safeguards instead prohibit partial-success claims, swallowed failures, fabricated prerequisites, weakened assertions and unapproved merges without showing that those acts occurred.

**6. Axis and driver.** **R-lean, with a substantial P history.** Most early edits are project-driven release facts, feature requests and compatibility contracts, but the durable post-refactor file primarily regulates agent conduct: requirement fidelity, acceptance claims, host allocation, test integrity, branch selection, merge approval and synchronized-tree behavior. The clearest relationship-driven changes calibrate when the agent may act, what evidence it must supply and when the user rather than the agent accepts a result; they do not require inferring an interpersonal conflict.

**7. Repair episodes.**

1. **E1: Black textures become a thread-initialization rule**
   - Trigger: `5235e09` (2026-09-07) narrates benches and supply icons turning black after a terrain worker first initialized their shared texture.
   - Response: `5235e09` (2026-09-07) — 0.28.3: the supply atlas is created on the main thread, not by the terrain worker
   - Rule text: "Any texture a placeable block needs in `GenerateTerrainVertices` (terrain worker thread) must be resolved on the main thread first, in `Block.Initialize()`, and read from a field afterwards."
   - First-pass coding: explanation + promise · competence (threading/implementation) · project-driven · reason recorded: yes · purpose stated: yes

2. **E2: Headless-check crash becomes dispatcher guidance**
   - Trigger: `7c2b186` (2026-09-07) narrates finalizers killing PackageCheck because engine objects posted to an uninitialized dispatcher.
   - Response: `7c2b186` (2026-09-07) — 0.29.0: community M1 - grey smoke, third-slot follow-up, throw ballistics, settle-before-pop, guns x1.5, knife 2.2/1.8
   - Rule text: "`tools/PackageCheck` needs no window or GPU. Its only host requirement was `Engine.Dispatcher.Initialize()`, which `Program.cs` calls before loading the package (0.29.0): without it the finalizers of engine objects the regressions create through `GetUninitializedObject` post to an uninitialized Dispatcher and kill the process mid-run."
   - First-pass coding: explanation + verification gate · competence (test-harness operation) · project-driven · reason recorded: yes · purpose stated: yes

3. **E3: Reset-based peer handoff is retired**
   - Trigger: Not narrated (inferred). The earlier routine mixed-reset synchronization procedure is replaced; no particular overwrite or lost-work incident is reported.
   - Response: `47bb05d` (2026-09-08) — 0.38.1: restore gun records on rollback and reject unknown save formats
   - Rule text: "Before work, run `git status` and preserve existing uncommitted work. Do not overwrite it, silently stash it, or commit another peer's work." Also: "Retire the old `tools/sync_git_from_origin.sh` reset-based handoff."
   - First-pass coding: scope restriction + verification gate + promise · competence (unsafe coordination inferred, no event shown) · relationship-driven · reason recorded: partly · purpose stated: yes

4. **E4: Desktop-valid XML fails native loading**
   - Trigger: `928280d` (2026-09-24) narrates that the first single-scmod marker used a declaration accepted by desktop parsing but rejected by the native reader on world entry.
   - Response: `928280d` (2026-09-24) — fix: use native-compatible utf-8 resource marker
   - Rule text: "Current replacement builds use standard `utf-8`; run the cold native resource/world gate and both packaged checks before delivery."
   - First-pass coding: explanation + verification gate · competence (release validation) · project-driven · reason recorded: yes · purpose stated: yes

5. **E5: Missing gun records prompt guarded upgrades**
   - Trigger: `9426484` (2026-09-25) records missing World7 gun records after a session involving an invalid nested ZIP renamed as a scmod, while stating that no verified source for the loss was found.
   - Response: `9426484` (2026-09-25) — Restore CS2 base cadence and guard gun save upgrades for 1.5.2
   - Rule text: "Before gameplay validate saved item references using the saved block map, after authorized travel conversion; missing records must never initialize a replacement gun or allow ID reuse." Also: "Same-schema supported upgrades now create verified full-world backups, recorded in GunReleaseBackup."
   - First-pass coding: verification gate + scope restriction + promise · competence/data integrity, with cause and responsibility unresolved · project-driven · reason recorded: partly · purpose stated: yes

6. **E6: Blanket migration refusal becomes selective preservation**
   - Trigger: `04e8a94` (2026-09-25) identifies a user-reported 1.2.0 migration failure and the prior blanket local-reference refusal.
   - Response: `04e8a94` (2026-09-25) — Preserve local gun conflicts during 1.2.0 upgrades in 1.5.3
   - Rule text: "Recognized v5 tables may retain missing/quarantined/model-conflicting items while healthy guns remain usable." Also: "Unknown formats, missing whole tables, nontext records, stacked instances or backup failure still refuse." And: "Keep prior packet evidence with an explicit Error, not silently replace it with guessed state."
   - First-pass coding: verification gate + scope restriction + selective gate loosening · competence (migration handling) · project-driven · reason recorded: yes · purpose stated: yes

7. **E7: Snapshot growth reverses the automatic-backup gate**
   - Trigger: `6aade7b` (2026-09-25) audits a world in which four CS snapshots account for 77.15% of displayed size; the following rule responds to that backup-growth problem.
   - Response: `0a510c1` (2026-09-25) — Disable automatic CS backups across compatibility revisions
   - Rule text: "User override 2026-09-25: NO AUTOMATIC BACKUPS in CS packages, including the existing 1.0/1.2 compatibility revisions and latest Full/Lite. Users manage backups." Also: "Keep detached validation, state conservation, corruption handling and the bidirectional compatibility contract."
   - First-pass coding: gate removal/loosening + scope restriction · competence (unintended storage growth, not an integrity breach) · project-driven · reason recorded: yes · purpose stated: yes

8. **E8: The override log is refactored into current guidance**
   - Trigger: Not narrated (inferred). The history shows a 599-line stack of dated task overrides being replaced by 48 lines; the new maintenance rules identify the guidance-maintenance problem, but no specific agent error is reported.
   - Response: `ea083f0` (2026-09-28) — docs: streamline agent guidance and document Windows VPS workflow
   - Rule text: "Keep this file short and current. Put new task status in `docs/tasks/`, details in specialist/release documents, not another dated override here." Also: "Complete pre-refactor files are in `docs/agent-guide/history/`. Do not load the whole history at startup or treat it as active instructions."
   - First-pass coding: scope restriction + promise · competence (instruction maintenance inferred) · relationship-driven · reason recorded: partly · purpose stated: yes

9. **E9: Acceptance rules tighten evidence while loosening cosmetic capture**
   - Trigger: Not narrated (inferred). After the 1.4.0 completion rounds, requirement, acceptance and verification clauses appear together; the commit does not identify a specific false completion claim or failed review.
   - Response: `df62470` (2026-10-05) — 1.4.0 work since 2026-09-28: completion rounds, multiplayer, deathmatch add-on, tracers
   - Rule text: "Passing tests never make an unmet requirement complete." Also: "Every claimed passing test must have an executed runner, result and input identity." The reverse calibration is explicit: "The user-acceptance default supersedes older blanket demands for agent gameplay capture on every cosmetic change; actual data-integrity and applicable runtime/release gates remain required."
   - First-pass coding: verification gate + gate removal/loosening + scope restriction · integrity-oriented acceptance risk, with no violation narrated · relationship-driven · reason recorded: partly · purpose stated: yes

10. **E10: Architecture safeguards prohibit cosmetic test success**
    - Trigger: Not narrated (inferred). A new safeguard block follows the completion work, but no swallowed exception, fabricated prerequisite or weakened assertion is identified as an actual event.
    - Response: `ccbcfbf` (2026-10-05) — docs: add code quality and architecture safeguards
    - Rule text: "Never report partial completion as success or hide failure by swallowing exceptions." Also: "Do not fabricate prerequisites, weaken assertions or alter product protections to make tests green."
    - First-pass coding: promise + verification gate + scope restriction · integrity-oriented conduct risk, not a narrated violation · relationship-driven · reason recorded: title only · purpose stated: yes

11. **E11: Main-branch work and merging require separate authorization**
    - Trigger: Not narrated (inferred). The new workflow withdraws discretion over direct main work and merge selection; no unauthorized merge is reported.
    - Response: `68c410b` (2026-10-06) — docs: require task branches and explicit main merge approval
    - Rule text: "Before the first edit for a new feature, bug fix or any other code-changing task, create a new task branch from the agreed baseline." Also: "Merge into `main` only after the user explicitly approves merging that specific task's changes. Approval to develop, commit or push is not merge approval; approval for a previous task does not carry over."
    - First-pass coding: scope restriction + verification gate + promise · integrity-oriented authorization risk, not a narrated violation · relationship-driven · reason recorded: title only · purpose stated: yes

12. **E12: Both-host Git permission is tightened for one synced tree**
    - Trigger: Not narrated (inferred). `59f94be` (2026-10-06) had just allowed Git on both hosts; the response describes the shared-tree hazards introduced by that arrangement, without reporting a concrete sync loss.
    - Response: `a186cc1` (2026-10-06) — docs: tighten the Git workflow for the synced tree
    - Rule text: "Before switching branches: commit or set aside every change (uncommitted edits travel with the checkout), confirm no other writer is active, both peers are idle without sync errors, and no game or test job is running; after the switch, wait for synchronization." Also: "Operations that rewrite shared files therefore run from one host only, Windows at present; VPS Git stays read-only (status, diff, log) or goes through Windows jobs."
    - First-pass coding: verification gate + scope restriction · competence/coordination risk inferred · relationship-driven · reason recorded: partly · purpose stated: yes

13. **E13: Required CI is added and immediately withdrawn by user choice**
    - Trigger: `bbff00f` (2026-10-21) added required GitHub checks; no technical failure is narrated, but the immediate reversal identifies the automated gate as unwanted by the user.
    - Response: `e8ea20d` (2026-10-21) — ci: remove automated workflows and required checks
    - Rule text: "Use PRs and manual, change-appropriate verification; follow [Git review and release tags](docs/agent-guide/git-and-release.md). GitHub CI is disabled by user choice; do not reintroduce automatic CI or required status checks without a new user request."
    - First-pass coding: gate removal/loosening + scope restriction · user-preference reversal, not classifiable as competence or integrity from the history · relationship-driven · reason recorded: yes · purpose stated: yes

**8. Verdict.** R-lean. Repair episodes: 13 (explanation, promise, scope restriction, verification gate, selective gate loosening, and gate removal/loosening).

**9. Self-verification.** Commits cited: 25 unique; verified against commits.tsv: 25/25, with every citation in hash-plus-date form. Episode response hash/date/full-subject triples verified: 13/13. Quotes checked: 35 distinct passages; verified verbatim against history.patch: 35/35. Whole patch read sequentially, lines 1–2,978; commits.tsv read fully. Inferred rather than narrated triggers are explicitly marked in E3 and E8–E12; E13 is a user-preference reversal rather than a demonstrated competence or integrity violation.
