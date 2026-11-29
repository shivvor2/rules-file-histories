# Re-adjudication: `mdelapenya/biomelab` — `CLAUDE.md`

Boundary applied: an episode requires a trigger tied to the coding agent's work (narrated or inferable) and a recurrence-preventing response. Agent-facing instructions/constraints and information supplied after an agent failure can qualify; product-behavior-only changes without an agent-failure link do not. For an unstated trigger, the response must contain an instruction/constraint or itself name the failure addressed.

## Per-episode adjudication

| Episode | Classification | Evidence |
|---|---|---|
| E1 — Replace directive prohibited after build fix | **COUNTS** | `6792a18` is an inferable dependency/build-work failure, and the response explicitly constrains future coding work—“Do NOT use a `replace` directive to pin it”—while naming the recurrence it prevents: blocked `go install ...@latest`. |
| E2 — Off-screen deletion messages replaced by a modal gate | **PROJECT-UPDATE** | `65912e5` addresses viewport-bottom UI messages scrolling off-screen by changing deletion-confirmation behavior; neither the trigger nor the modal/navigation response is linked to a coding-agent failure. |
| E3 — Automatic IDE killing withdrawn | **PROJECT-UPDATE** | `5972a2a` reverses product process-management behavior and assigns IDE closure to the user, with no narrated or inferable coding-agent failure behind the change. |
| E4 — Windows installation failure answered with platform prerequisites | **COUNTS** | `0981a00` is explicitly co-authored by Claude and narrates `task install` failing on Windows; adding per-OS C-toolchain commands to `CLAUDE.md` supplies the missing setup information needed to avoid the same build failure. |
| E5 — Windows host paths routed through container translation | **COUNTS** | `f0170cd` directly narrates an agent session failing to start because a Windows host path produced an invalid container working directory; the added rule requires host paths to pass through `sandbox.ContainerPath`, preventing recurrence. |
| E6 — Missing Wayland headers added after Linux CI failures | **COUNTS** | In the Claude-assisted `41c4416` work, Fyne 2.8 caused lint and Ubuntu tests to fail on `wayland-client-core.h`; adding the required Wayland packages to the documented Linux setup prevents that environment failure from recurring. |

## File-level verdict

**4 of 6 episodes survive: E1, E4, E5, and E6.** E2 and E3 are **PROJECT-UPDATE** classifications because they repair product behavior without the required agent-failure link. **The file keeps at least one episode: YES.**
