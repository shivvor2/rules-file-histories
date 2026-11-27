## 14. nisshi-io/nisshi — `CLAUDE.md` — 36 commits, 2026-02-12 → 2026-10-20

**Metadata.** Corpus rank 14 · 36 commits · 2026-02-12 → 2026-10-20 · triage class M · original top-30 derivation candidate · English · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** Nisshi is a stateless, Apache Kafka-compatible broker written in Rust, with pluggable storage backends and schema-backed lake output. Commits come from Author 1 [da1831], Author 2 [2335f9], Author 3 [df0dc4], Author 4 [3622f5], and Author 5 [ebefb6]; 33 of 36 commit messages visibly credit Claude as co-author, while no agent appears in an Author field. The file says "This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository." and operates as an agent-facing reference for builds, architecture, test authoring, worktrees, fuzzing, CI, and releases.

**2. Phase timeline.**

- **2459ad7 (2026-02-12):** the initial 125-line guide establishes project overview, `just` build/test commands, crate and storage architecture, test setup, CI order, key files, and lint policy; it already forbids manual edits to generated protocol code.
- **7bbbb75 (2026-06-27) and b7313b3 (2026-09-03):** the guide follows the Tansu-to-Nisshi rename, then adds rama 0.4.0 migration guidance, `Extensions` lifecycle and cloning rules, a workspace-wide build check, and more complete integration-test recovery instructions.
- **c7542e2 (2026-09-25), e724e43 (2026-09-25), a48b951 (2026-09-28), and 050288b (2026-09-28):** test-file declaration and feature-gating instructions arrive; stale toolchain and CI descriptions are corrected; a redundant CI `check` job is dropped; and hung-test timeouts are documented.
- **ead6cac (2026-09-29) through 65f31b2 (2026-10-02):** Claude Code worktrees gain `.env` handling and strict build isolation, `just seed-target` is added and then repaired after artifact-reuse and interruption failures, rustdoc becomes a warnings-denied CI check, and tests are organized one feature per file. The worktree sequence includes 1476899 (2026-10-02), 36fbee4 (2026-10-02), and df83ba2 (2026-10-02).
- **f204a03 (2026-09-30), a6f33b2 (2026-10-06), 7b5e98c (2026-10-08), 315394a (2026-10-08), and c32355a (2026-10-09):** architecture documentation catches up with the storage split and stops hardcoding crate counts; CI removes duplicate fork and lake work; and merge-queue documentation changes to squash merges with Conventional Commits titles.
- **feeba78 (2026-10-09) through 7e2a753 (2026-10-13):** a real Kafka CLI smoke suite and its feature-specific rules are added, docs-only PRs can skip Rust jobs, shellcheck joins Tier A, fuzzing becomes report-only PR monitoring plus nightly runs, and two commits gate publishing. The other anchors are bf4611b (2026-10-09), 1f3b44e (2026-10-09), 7e2aa32 (2026-10-12), a51e186 (2026-10-13), and 00bdb79 (2026-10-13).
- **cfedcc8 (2026-10-14) through 5ca414a (2026-10-16):** assertion style is documented alongside a fault-injection fix; CI shifts coverage out of redundant paths and schedules Tier C twice daily; smoke helpers and tests are reorganized; the SQLite source-build workaround is removed after the libsql fix; and the schema path follows startup-managed DDL. This phase also includes d0ce87d (2026-10-14), b69738e (2026-10-14), 32d860b (2026-10-14), ba3af2d (2026-10-14), and 12d3b1f (2026-10-15).
- **e074255 (2026-10-19) through 967713a (2026-10-20):** storage-service fuzzing and artifact-replay instructions arrive, fuzz builds drop cross-crate LTO, release-tag validation and the `/cut-release` skill are documented, CI adds non-blocking test and timing reports, and the smoke guide explains colima networking. Intermediate anchors are 436df26 (2026-10-19), 7c3c0ee (2026-10-19), and 524eafa (2026-10-19).

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring is delegated to the agent and CI, with evidence retained in the workflow.** The agent is told to "use this to verify a change builds cleanly workspace-wide";
  declaration monitoring is automated because the "`every_test_file_is_declared` test fails if one is missed".
  Later edits add rustdoc, shellcheck, smoke, fuzz, JUnit, and timing monitoring, but reports are explicitly non-blocking rather than completion evidence by themselves.
- **Generating is delegated narrowly.** The agent may generate implementation and test code within prescribed layouts—"Give each feature its own test file."—but protocol generation remains with the build script:
  "Do not manually edit generated files."
  The release skill may draft release material, while a second subagent checks claims in the process narrated by 7c3c0ee (2026-10-19).
- **Selecting is shared but consequential selection remains with humans and gated automation.** The agent receives rules for choosing `.fork()` versus `.clone()` and for selecting test filters, but the release process states "The skill never merges or queues the release PR."
  Publishing is machine-selected only after evidence: "Only when all three pass does it publish".
- **Implementing is delegated under scope and verification gates.** The agent runs builds, tests, edits, smoke suites, and fuzz replays, but "Don't point worktrees at a shared one (`CARGO_TARGET_DIR`, `build.target-dir`)."
  Bug-fix implementation is gated by the instruction "If you fix a bug found by fuzzing, replay every existing artifact for that target";
  merge and release implementation is gated by CI rather than left to the agent's discretion.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise:** no explicit apology or stand-alone forward-looking promise is narrated. The forward-looking imperatives are better classified as scope restrictions and verification gates.
- **Explanation:** several edits make failure mechanisms intelligible. The rama guidance begins "Two things about `Extensions` are easy to get wrong when touching this code:";
  the worktree rule explains shared artifact names and modification-time reuse; and 967713a (2026-10-20) explains why colima's host network cannot reach the host broker.
- **Tempering:** the assertion-style rule admits "Nothing enforces this yet";
  fuzzing runs "briefly on every PR (report-only, not a required check) and for longer nightly";
  and the reporting rule says "Every report step continues on error, so a report never changes a job's result."
  These limit what the agent or operator should infer from style, fuzz, or report status.
- **Scope restriction:** generated files are excluded from manual editing, worktrees may not share build output, and the seed rule says "Don't bring `target/` into a worktree any other way".
  Publishing is similarly removed from every workflow path except the explicitly gated release paths.
- **Verification gate:** missed test declarations fail a dedicated test; rustdoc warnings become fatal; fuzz fixes require replaying every artifact; and 7c3c0ee (2026-10-19) requires CI, on-main, and release-tag checks before publishing.
- **Gate removal or loosening:** a48b951 (2026-09-28) removes a duplicate compile check; 7b5e98c (2026-10-08), 1f3b44e (2026-10-09), d0ce87d (2026-10-14), and 32d860b (2026-10-14) shift redundant work away from fork, docs-only, or repeated runs. These are principally efficiency and coverage trade-offs, not narrated agent failures; 32d860b explicitly warns "A trimmed push no longer re-validates the merge."
  12d3b1f (2026-10-15) removes the SQLite source-build workaround only after the crashing dependency is fixed.

**5. Violation types (Kim et al., 2004).** The narrated violations are predominantly **competence failures in code, tests, or workflow design**: tests could hang indefinitely, worktree seeds could reuse the wrong artifacts, rustdoc lints never fired, releases could escape before or despite CI, fuzzing exposed product bugs, and colima made every smoke test fail at startup. The clearest agent-specific competence narration is in 7c3c0ee (2026-10-19), whose dry run had a verification subagent correct two wrong claims in the release draft.
**No agent integrity violation is narrated.** Although a51e186 (2026-10-13) and 7e2a753 (2026-10-13) describe release-integrity risks, the messages attribute them to workflow design, not to an agent deliberately bypassing a norm, claiming false success, or hiding a failure.

**6. Axis and driver.** **P-lean.** Most edits synchronize the guide with the codebase: renaming, storage architecture, test layouts, smoke and fuzz infrastructure, CI matrices, release workflows, and environment-specific commands. Relationship-driven change is a real minority current—especially Claude worktree isolation, test-authoring conventions, generated-file scope, fuzz replay, and release-skill discretion—but the history predominantly calibrates project checks and operational knowledge rather than repairing a human-agent relationship. Stale-documentation corrections and routine CI cost reductions are therefore treated as project maintenance, not forced into trust-repair narratives.

**7. Repair episodes.**

1. **E1: Hung tests receive bounded execution**
   - **Trigger:** 050288b (2026-09-28) narrates that no job had `timeout-minutes`, so a hung test could occupy GitHub's six-hour default and consume the merge queue's 240-minute response window.
   - **Response:** `050288b (2026-09-28) — ci: add job timeouts and a nextest ci profile that kills hung tests`
   - **Rule text:** "CI runs nextest with the `ci` profile in `.config/nextest.toml` (`NEXTEST_PROFILE=ci`), which kills a test still running after 5 minutes; local runs use the default profile"
   - **First-pass coding:** verification gate · competence failure (test/CI hang) · project-driven · reason recorded: yes · purpose stated: yes.

2. **E2: Worktree build isolation prevents testing another checkout's code**
   - **Trigger:** **not narrated (inferred)** at ead6cac (2026-09-29): no concrete incident is reported, but the commit explicitly identifies shared-target artifact reuse and execution of another checkout's code as the failure mode.
   - **Response:** `ead6cac (2026-09-29) — chore: copy .env into Claude Code worktrees and document worktree builds`
   - **Rule text:** "Each worktree builds into its own `target/`."
     It also says "Don't point worktrees at a shared one (`CARGO_TARGET_DIR`, `build.target-dir`)."
     The explanation ends with the consequence: "`cargo test` runs the other worktree's code."
   - **First-pass coding:** scope restriction + explanation · competence failure mode (invalid build/test evidence) · relationship-driven · reason recorded: yes · purpose stated: yes.

3. **E3: The worktree seed is tightened after reuse and interruption defects**
   - **Trigger:** 36fbee4 (2026-10-02) narrates that non-development artifacts survived `cargo clean --workspace`, and that a failed or interrupted copy left a `target/` which later runs incorrectly skipped.
   - **Response:** `36fbee4 (2026-10-02) — build: seed only target/debug, and move the seed into place last`
   - **Rule text:** "The recipe seeds no release, profiling or cross-target build, because that clean covers only the dev profile."
     It also states that "an interrupted seed leaves no `target/debug`, so a rerun starts again."
   - **First-pass coding:** scope restriction + explanation · competence failure (incomplete cleaning and non-atomic seeding) · relationship-driven · reason recorded: yes · purpose stated: yes.

4. **E4: Rustdoc lints gain an actual CI execution gate**
   - **Trigger:** df83ba2 (2026-10-02) narrates that the workspace denied two intra-doc-link lints but CI never ran rustdoc, so neither lint fired.
   - **Response:** `df83ba2 (2026-10-02) — ci: fail on a rustdoc warning, also in the docs of private items`
   - **Rule text:** "CI runs `clippy -- -D warnings` (all warnings are errors) and `just doc`, which runs rustdoc with warnings denied."
   - **First-pass coding:** verification gate · competence failure (missing monitoring) · project-driven · reason recorded: yes · purpose stated: yes.

5. **E5: Publishing is withdrawn from ungated workflow paths**
   - **Trigger:** a51e186 (2026-10-13) narrates that the old `package` job pushed on same-repo PRs and queue runs, and that a failed leg could leave a partial release.
   - **Response:** `a51e186 (2026-10-13) — ci: take release and smoke off the test path, publish only after every gate (#927)`
   - **Rule text:** "`publish` needs every job `ci-gate` does, and is not in `ci-gate`."
     It adds: "No run of any other kind pushes anything, and a failed leg can't leave a partial release."
   - **First-pass coding:** verification gate + scope restriction · competence failure in workflow design, with release-integrity risk · project-driven · reason recorded: yes · purpose stated: yes.

6. **E6: Crates.io publishing is made contingent on CI**
   - **Trigger:** 7e2a753 (2026-10-13) narrates that `release.yml` published to crates.io on any `v*` tag without waiting for CI, so a release could publish while its CI run failed.
   - **Response:** `7e2a753 (2026-10-13) — ci: run every release publish from release.yml, after ci passes (#941)`
   - **Rule text:** "Only when both pass does it publish, one job after another"
     and "No run of any other kind pushes anything, and a failed leg can't leave a partial release."
   - **First-pass coding:** verification gate + scope restriction · competence failure in workflow design, with release-integrity risk · project-driven · reason recorded: yes · purpose stated: yes.

7. **E7: Fuzz-discovered bugs produce a replay-everything rule**
   - **Trigger:** e074255 (2026-10-19) narrates multiple panics, internal-error leaks, and protocol-validation defects found by the new storage-service fuzz targets.
   - **Response:** `e074255 (2026-10-19) — feat(fuzz): fuzz storage services via nisshi-sans-io's new arbitrary feature (#807)`
   - **Rule text:** "If you fix a bug found by fuzzing, replay every existing artifact for that target (`cargo +nightly fuzz run <target> fuzz/artifacts/<target>/<crash-file>`) to confirm the fix, not just the one input that was being worked on."
   - **First-pass coding:** verification gate · competence failure (product defects exposed by fuzzing) · project-driven · reason recorded: yes · purpose stated: yes.

8. **E8: Release-tag validation moves ahead of all publishing**
   - **Trigger:** 7c3c0ee (2026-10-19) narrates that a tag/version mismatch previously failed only at `publish-crates`, after the image and GitHub release were already public.
   - **Response:** `7c3c0ee (2026-10-19) — ci(release): add /cut-release skill and check release tags before publishing (#1025)`
   - **Rule text:** the release flow adds "a `release-tag` check (`.github/scripts/check-release-tag.sh`, tested in `workflow-lint.yml`) that the tag's version is the tagged commit's `Cargo.toml` version and that a stable tag has a `CHANGELOG.md` section."
     It then requires "Only when all three pass does it publish".
   - **First-pass coding:** verification gate · competence failure (late validation and partial-release risk) · project-driven · reason recorded: yes · purpose stated: yes.

9. **E9: Colima smoke failures receive an environment-specific explanation**
   - **Trigger:** 967713a (2026-10-20) narrates that colima's `--network=host` refers to the VM, so the Kafka CLI container could not reach the broker on the host's loopback and every test failed at startup.
   - **Response:** `967713a (2026-10-20) — test(smoke): run the Kafka CLI smoke suite under colima (#1040)`
   - **Rule text:** "or, under colima, `NISSHI_SMOKE_DOCKER_HOST_IP=192.168.5.2`, which gives the Kafka CLI container its own network and sends its connections to `127.0.0.1` to this machine."
   - **First-pass coding:** explanation · competence failure (environment/network mismatch) · project-driven · reason recorded: yes · purpose stated: yes.

**8. Verdict.** P-lean. Repair episodes: 9 (explanation, scope restriction, verification gate).

**9. Self-verification.** Commits cited: 36 unique / 36 verified against `commits.tsv`, including hash prefixes and dates; all 9 episode response commits and full subjects also verified. Quotes checked: 30 / 30 verified verbatim against `history.patch`; one cross-line draft quotation was replaced with paraphrase during the check, leaving no unresolved quotations. Coverage: `commits.tsv` was read fully and the entire 2,654-line `history.patch` was read sequentially in three chunks; the supplied patch is newest-first, so chronology was reconstructed against the oldest-first commit list.
