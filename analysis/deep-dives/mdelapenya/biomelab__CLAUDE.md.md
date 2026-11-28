## 31. mdelapenya/biomelab — `CLAUDE.md` — 24 commits, 2026-03-17 → 2026-10-08

**Metadata.** Corpus rank 31 · 24 commits · 2026-03-17 → 2026-10-08 · triage class M · replacement candidate · English rules text · raw sources used: history.patch, commits.tsv

**1. Introduction.** Biomelab, initially gwaim, is a Go TUI and later a Fyne desktop GUI for managing git worktrees for AI coding agents; the history tracks multi-repo, sandbox, provider, terminal, and audit-trail features as they arrive. All 24 commits have the top-level author label Author 1 [e2a13e]; five carry visible AI co-authorship or implementation-assistance trailers, but full agent authorship is not established. The file explicitly supplies project context to Claude and other coding agents through setup and test instructions, architecture and state-machine descriptions, implementation pitfalls, and pointers to product and Fyne guidance.

**2. Phase timeline.**
- **2ec5356 (2026-03-17):** Initial commit creates an 88-line project briefing: build commands, package layout, architectural choices, TUI states, test patterns, a race-test requirement, and pitfalls including bounds checks and authenticated CLI access.
- **a58e9f1 (2026-03-20) and 6792a18 (2026-03-21):** Documentation sync records repair worktrees, editor support, and two-step deletion; the following build fix adds an explicit prohibition on pinning go-git with a replace directive.
- **00c54b9 (2026-03-27) and 65912e5 (2026-04-01):** Multi-repo documentation adds stale-message routing, resize and bounds hazards, and panel rules; deletion confirmation then becomes a centered modal popup because viewport-bottom messages can scroll away.
- **ed8c017 (2026-04-07) and 5972a2a (2026-04-09):** IDE detection initially includes automatic SIGTERM/SIGKILL cleanup before worktree deletion; two days later the fix removes that discretion and assigns IDE closure to the user.
- **8a9e6e3, 0f80fe6, and 310cd3a (2026-04-15):** Sandbox mode becomes the recommended enrollment path, gwaim is renamed biomelab, and the long architecture briefing is compressed into a shorter guide invoking product-owner expertise.
- **1e36628 (2026-04-16) and 0981a00 (2026-04-28):** The TUI briefing is replaced by Fyne GUI dependencies, packaging, package layout, and framework pitfalls; a subsequent Windows build fix adds per-OS C-toolchain prerequisites.
- **f0752d8 (2026-05-18):** re_gent integration adds rgt and new packages, plus operational rules for its working directory, TTY-dependent hook installer, Fyne accordion behavior, and reuse of one log window.
- **278b82a (2026-09-15), dbef845 (2026-09-18), f0170cd (2026-09-27), and 41c4416 (2026-10-08):** Late maintenance tracks sbx command changes, redirects agents to user guides and skill files, refreshes the package map, corrects Windows-to-container path handling, and adds Wayland packages after Linux CI failures.

**3. Functional allocation (Endsley & Kaber, 1999).** Monitoring is delegated to the coding agent as a standing test obligation: "Always run `go test -race ./...`." (1e36628, 2026-04-16). Test design is also specified rather than left wholly to the agent, as in "Mock `process.Lister` interface with canned `process.Info` slices." (1e36628, 2026-04-16); this is a monitoring requirement, not an explicit completion-evidence gate. Generating is shared between the agent and named guidance: "For product features and decision rationale, invoke the `/product-owner` skill." (310cd3a, 2026-04-15), later supplemented by "For user-facing behavior, start with the [user guides](README.md#user-guides)." (dbef845, 2026-09-18). Selecting is constrained by those product references and by predetermined implementation choices, rather than granting the agent open discretion. Implementing remains with the agent but is scoped by rules such as "go-git v6 is a pseudo-version. Do NOT use a `replace` directive -- that blocks `go install ...@latest`." (310cd3a, 2026-04-15) and the Fyne prohibition "No Focusable widgets in the content tree" (1e36628, 2026-04-16). At the product level, the agent must also preserve the deliberate withdrawal of destructive automation: "IDE processes are intentionally NOT killed on worktree deletion — the user is responsible for closing IDEs before or after removal." (5972a2a, 2026-04-09).

**4. Repair strategies (de Visser et al., 2018).** Explanation is the most frequent move: the replace-directive rule states that it "blocks `go install ...@latest`" (6792a18, 2026-03-21), while the Windows build, container-path, and Wayland edits document technical causes and required procedures. Scope restriction appears in the replace prohibition, the required ContainerPath route, and especially "IDE processes are intentionally NOT killed on worktree deletion" (5972a2a, 2026-04-09). A verification gate appears when deletion requires a modal confirmation and "All navigation (Tab, arrows, mouse) is blocked while the popup is active." (65912e5, 2026-04-01). The initial race-test rule is a forward-looking behavioral commitment and monitoring requirement, but no preceding failure is shown, so it is not itself a repair episode. No agent-focused tempering is shown; warnings about dependencies concern the software rather than expectations of the agent. No gate removal or loosening is confirmed as a repair move: withdrawing automatic IDE killing restricts product discretion but does not weaken an evidence or approval check.

**5. Violation types (Kim et al., 2004).** The narrated violations are competence-type technical failures at project level: a build fix associated with a replace directive (6792a18, 2026-03-21), Windows installation failure caused by GOROOT and path handling (0981a00, 2026-04-28), a Windows sandbox session using an invalid host-style working directory (f0170cd, 2026-09-27), and Linux lint/test jobs missing a Wayland header (41c4416, 2026-10-08). The IDE reversal and popup change concern unsafe or ineffective product behavior, not a narrated coding-agent integrity breach. No integrity violation is narrated: the history shows no hidden failure, bypassed check, or success claim without evidence, and it does not establish that the technical failures were committed by the coding agent rather than arising in application or dependency behavior.

**6. Axis and driver.** M-lean: the file mixes project-heavy architecture and feature synchronization with genuine conduct controls over testing, implementation techniques, tool invocation, and preservation of user responsibility. All six repair episodes are project-driven responses to build, interaction, process-management, or platform failures; no relationship-driven response to a coding agent's conduct is shown.

**7. Repair episodes.**
1. **E1: Replace directive prohibited after build fix**
   - Trigger: 6792a18 (2026-03-21) supplies title-only narration of a build problem through its fix subject; no body explains the precipitating incident.
   - Response: 6792a18 (2026-03-21) — "fix(build): remove replace directive"
   - Rule text: "go-git v6 is a pseudo-version (`v6.0.0-20260320111621-ea91339c5263`). It may have breaking changes. Do NOT use a `replace` directive to pin it — that blocks `go install ...@latest`."
   - First-pass coding: scope restriction + explanation · competence · project-driven · reason recorded: title only · purpose stated: yes
2. **E2: Off-screen deletion messages replaced by a modal gate**
   - Trigger: not narrated (inferred). The added rule identifies viewport-bottom confirmation messages scrolling off-screen; no concrete user incident is reported before 65912e5 (2026-04-01).
   - Response: 65912e5 (2026-04-01) — "feat: use a pop-up for deletion confirmation (#27)"
   - Rule text: "not status messages appended to the viewport bottom (which scroll off-screen)." and "All navigation (Tab, arrows, mouse) is blocked while the popup is active."
   - First-pass coding: verification gate · competence · project-driven · reason recorded: partly · purpose stated: yes
3. **E3: Automatic IDE killing withdrawn**
   - Trigger: 5972a2a (2026-04-09) gives title-only narration of the undesired behavior; it follows ed8c017 (2026-04-07), which had encoded automatic IDE termination before deletion.
   - Response: 5972a2a (2026-04-09) — "fix(ide): do not kill IDE on worktree removal (#30)"
   - Rule text: "IDE processes are intentionally NOT killed on worktree deletion — the user is responsible for closing IDEs before or after removal."
   - First-pass coding: scope restriction · competence · project-driven · reason recorded: title only · purpose stated: no
4. **E4: Windows installation failure answered with platform prerequisites**
   - Trigger: 0981a00 (2026-04-28) narrates that task installation failed on Windows because gvm emitted backslash paths and its subshell pattern did not propagate GOROOT.
   - Response: 0981a00 (2026-04-28) — "fix(build): support Windows for `task install` via gvm GOROOT resolution (#56)"
   - Rule text: "# Prerequisites — install a C toolchain" and "#   Windows:  scoop install gcc    (or MSYS2: pacman -S mingw-w64-ucrt-x86_64-gcc)"
   - First-pass coding: explanation · competence · project-driven · reason recorded: yes · purpose stated: yes
5. **E5: Windows host paths routed through container translation**
   - Trigger: f0170cd (2026-09-27) narrates a linked sandbox card passing a host path on Windows, causing the agent session's working-directory change and startup to fail; live-sandbox verification followed the correction.
   - Response: f0170cd (2026-09-27) — "feat(terminal): support native Windows terminal launches (#90)"
   - Rule text: "mounted at `/c/a/b`, so host paths must go through `sandbox.ContainerPath`"
   - First-pass coding: scope restriction + explanation · competence · project-driven · reason recorded: yes · purpose stated: yes
6. **E6: Missing Wayland headers added after Linux CI failures**
   - Trigger: 41c4416 (2026-10-08) narrates that Fyne 2.8 builds GLFW with Wayland support and that lint and Ubuntu tests failed on the missing wayland-client-core header.
   - Response: 41c4416 (2026-10-08) — "feat(gui): integrate card terminals with Windows ConPTY support (#95)"
   - Rule text: "#   Linux:    sudo apt install gcc libgl1-mesa-dev xorg-dev libwayland-dev libxkbcommon-dev wayland-protocols"
   - First-pass coding: explanation · competence · project-driven · reason recorded: yes · purpose stated: yes

**8. Verdict.** M-lean. Repair episodes: 6 (explanation, scope restriction, verification gate).

**9. Self-verification.** 17 unique commits cited / 17 verified against commits.tsv; 24 quoted strings checked / 24 verified verbatim against history.patch; all 6 episode-response commits present. Whole patch read sequentially, lines 1–2231; commits.tsv read fully first.
