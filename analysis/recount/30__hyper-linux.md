# Re-adjudication: `zw3rk/hyper-linux` — `CLAUDE.md`

## Boundary applied

An episode requires both (1) a trigger tied to the coding agent's work, narrated or inferable, and (2) a response plausibly directed at preventing recurrence. Instructions/constraints and failure-linked information can be responses; a product-behavior-only change without an agent-failure link is a project update. For an unstated trigger, the response must contain an instruction/constraint or itself name the failure addressed.

## Per-episode adjudication

| Episode | Classification | Evidence |
|---|---|---|
| E1 — Full-matrix gate introduced alongside Rosetta correctness work | **COUNTS** | `1456c40` records several correctness fixes and adds the coding-workflow constraint “Always run the full 4-mode test matrix after any code change,” making inadequate verification inferable and supplying a recurrence-preventing agent-facing gate. |
| E2 — AOT validation retreats to stable fields after format drift | **PROJECT-UPDATE** | `2a8bd79` attributes the change to external macOS 26.5.2 header drift and specifies how the product should validate AOT artifacts (“Validate only the stable common prefix” plus cache sidecars), without a narrated or inferable coding-agent failure. |
| E3 — Current matrix evidence required before quoting totals | **COUNTS** | `a01b5d1` removes stale M2 totals from the agent's reference guidance and directly constrains evidence reporting with “Run the matrix before quoting” and “do not reuse the old M2 counts,” preventing recurrence of unsupported stale-total claims. |

## File-level verdict

**2 of 3 episodes survive: E1 and E3. The file keeps at least one episode: YES.** E2 is a project update under the refined boundary.
