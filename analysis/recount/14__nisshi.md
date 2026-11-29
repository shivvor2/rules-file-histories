# Re-adjudication: nisshi-io/nisshi — `CLAUDE.md`

## Boundary applied

An episode requires both (1) a trigger tied to the coding agent's work, narrated or inferable from the history, and (2) a response plausibly directed at preventing recurrence. The response may be an instruction/constraint or information supplied because the agent failed for lack of it. A product-behavior-only change without an agent-failure link is a project update. If the trigger is unstated, the response must contain an instruction/constraint or itself name the failure addressed.

## Per-episode adjudication

| Episode | Classification | Evidence |
|---|---|---|
| E1 — Hung tests receive bounded execution | **PROJECT-UPDATE** | `050288b` identifies missing CI/test timeouts and adds job and nextest limits; the hung-test risk and CI documentation concern project infrastructure, with no narrated or inferable coding-agent failure. |
| E2 — Worktree build isolation prevents testing another checkout's code | **COUNTS** | `ead6cac` explicitly addresses Claude Code/subagent worktrees and adds the constraints that each worktree use its own `target/` and not share `CARGO_TARGET_DIR`/`build.target-dir`, preventing reused artifacts from producing invalid agent test evidence. |
| E3 — The worktree seed is tightened after reuse and interruption defects | **COUNTS** | `36fbee4` names stale-artifact reuse and interrupted-seed defects in the worktree workflow and tightens the agent-facing seeding instructions to clone only `target/debug`, move it into place last, and rerun after interruption. |
| E4 — Rustdoc lints gain an actual CI execution gate | **PROJECT-UPDATE** | `df83ba2` says CI never ran rustdoc so configured lints did not fire; adding `just doc` to CI repairs project monitoring, with no link to a coding-agent failure. |
| E5 — Publishing is withdrawn from ungated workflow paths | **PROJECT-UPDATE** | `a51e186` fixes a workflow design that pushed images on PR/queue runs and could leave partial releases; the trigger and publishing constraints concern project release integrity, not the coding agent's work. |
| E6 — Crates.io publishing is made contingent on CI | **PROJECT-UPDATE** | `7e2a753` says tag releases could publish while CI failed and makes publishing sequential and CI-dependent; this is another project release-process correction without an agent-failure link. |
| E7 — Fuzz-discovered bugs produce a replay-everything rule | **COUNTS** | `e074255` adds the direct agent-work constraint “If you fix a bug found by fuzzing, replay every existing artifact … not just the one input that was being worked on,” tying the fuzz-found defects to incomplete bug-fix verification and supplying a recurrence-preventing response. |
| E8 — Release-tag validation moves ahead of all publishing | **COUNTS** | Beyond the generic tag risk, `7c3c0ee` narrates a `/cut-release` dry run in which a verification subagent corrected two wrong claims in the agent's draft and exposed command gaps; the added verification and release checks address recurrence of those agent-work failures. |
| E9 — Colima smoke failures receive an environment-specific explanation | **PROJECT-UPDATE** | `967713a` fixes colima networking and documents `NISSHI_SMOKE_DOCKER_HOST_IP` after smoke tests failed at startup; neither the commit nor the added fact attributes the failure to the coding agent's work or missing agent knowledge. |

## File-level verdict

**4 of 9 episodes survive: E2, E3, E7, and E8.** E1, E4, E5, E6, and E9 are **PROJECT-UPDATE** classifications under the refined boundary. **The file keeps at least one episode: YES.**
