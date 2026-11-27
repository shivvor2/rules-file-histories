## 07. cardstack/boxel — `AGENTS.md` — 66 commits, 2025-09-10 → 2026-10-20

**Metadata.** Corpus rank 07 · 66 commits · 2025-09-10 → 2026-10-20 · triage class M · original top-30 · English rules text · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** Boxel is a card/realm web-application monorepo whose history covers host, realm-server, Matrix, UI, Postgres, runtime, and CLI packages. Commits carry anonymized Author 1 through Author 9 labels; numerous later messages have Claude co-author trailers, but the history does not establish a precise agent-authored share. `AGENTS.md` instructs AI coding agents on environment setup, testing, ticket and PR work, code conventions, skills, and enforced hooks; Codex in Linear and Claude Code are explicitly visible in the history.

**2. Phase timeline.**
- `033bb70` (2025-09-10) and `b221f0b` (2025-09-22): the file begins with package-specific test commands, focused-test cautions, mandatory lint, and the base-realm import boundary.
- `42bba08` (2025-12-09) through `6ddae87` (2025-12-29): toolchain prerequisites, Chrome MCP test iteration, and a reusable Linear workflow add plan review, focused tests, user review, staging checks, and PR reporting.
- `1fa23fa` (2026-02-16) through `7d1e29c` (2026-05-18): operational safeguards accumulate around overlapping tests, migration schemas, lint autofix, parser hazards, selectors, CI-failure triage, and preservation of test logs.
- `e79f44b` (2026-06-01) through `529d9ea` (2026-08-18): a pre-commit hook and publishing-title contracts add PR gates while package-layout and base-reference edits keep the instructions aligned with the code.
- `0d0a948` (2026-09-10) through `c02eca9` (2026-09-30): fresh-worktree diagnosis, catalog ownership, tracked follow-ups, and parallel-session coordination broaden the file from commands to collaborative conduct.
- `6f74424` (2026-09-30) through `e85543e` (2026-10-01): paired boxel/catalog PRs and deployment rules undergo rapid gate construction, hole closing, and a bounded loosening for stacked PRs.
- `9f0562b` (2026-10-14) through `f2be799` (2026-10-20): UI review, ADRs, import-prefix correction, browser sign-in, Synapse-template tests, and remediation tracking consolidate review and decision procedures.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring — delegated to the agent, shared with CI and reviewers.** The agent must preserve and inspect test evidence, run lint, read browser/test diagnostics, and perform UI and ADR checks; CI and PR checks remain independent gates. The log rule states, “Always capture test output to a file.” (`7d1e29c`, 2026-05-18). The later UI procedure likewise requires every finding to be fixed or reported rather than leaving monitoring implicit.
- **Generating — delegated to the agent with a human review gate.** The Linear workflow has the agent generate a plan, implementation, focused tests, and PR text, but says, “Ask the user to review the doc before proceeding.” (`293c7b7`, 2025-12-23). ADR generation is also agent-delegated, while acceptance remains human.
- **Selecting — substantially retained by humans.** The agent chooses implementation details within the reviewed plan, but the user selects what enters the commit: “Once the user is happy ask them to stage the changes they want committed.” (`293c7b7`, 2025-12-23). Architectural acceptance is explicitly reserved: “Only a person marks an ADR `accepted`, once those gaps are closed (ADR 001 §1.6).” (`3211e92`, 2026-10-20).
- **Implementing — delegated to the agent under procedural gates.** The agent is told, “Modify code per the plan.” and “Run tests and confirm it passes.” (`293c7b7`, 2025-12-23). It may also open PRs, deploy through named workflows, and sign in a browser for the user. Discretion is gated where a skill is mandatory: “A project `PreToolUse` hook (`.claude/hooks/require-skill.mjs`) refuses those actions until the skill is loaded.” (`2bef464`, 2026-09-30).

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** standing commitments include “Always run `pnpm lint` in modified packages before committing” and the later always-capture-log rule.
- **Explanation:** several edits explain a failure and its diagnosis rather than merely issuing a command. The fresh-worktree episode explains why an unresolved import masquerades as an endless build (`0d0a948`, 2026-09-10), and the import-prefix episode explains why old examples led agents to copy an alias (`45e146f`, 2026-10-15).
- **Tempering:** the initial file narrows what local execution can be trusted to do: “Do not try to run the entire host test suite locally. It crashes. Instead, rely on CI for the full test runs.”
- **Scope restriction:** examples include “Never use `tsc` directly — this project uses glint for type checking.” (`83fab1b`, 2026-04-02), bans on editing generated catalog content, and credential-handling limits.
- **Verification gate:** lint, tests, reciprocal PR declarations, skill-loading hooks, UI review, and human ADR acceptance require evidence before action or completion. The catalog-pin hook is the clearest withdrawal of discretion until the session has loaded the required skill (`2bef464`, 2026-09-30).
- **Gate removal or loosening:** `5ec1fd0` (2026-10-01) permits a paired PR to be stacked on an open parent, but requires retargeting and later failure after the parent merges. `3211e92` (2026-10-20) states, “A proposed ADR may merge before the code conforms, with the gaps listed under Remediation.” `66268f8` (2026-10-19) also loosens the earlier browser restriction for Chrome or an agent-driven browser while confining printed credentials to a launcher or clipboard: “To sign in a specific browser such as Chrome, or a browser you drive, follow the skill: `--print-url` prints the token, so its output only ever goes straight into a browser launcher or the clipboard.”

**5. Violation types (Kim et al., 2004).** Competence violations are explicitly narrated: Codex working while tests ran created overlapping runs (`1fa23fa`, 2026-02-16); agents copied an outdated import alias (`45e146f`, 2026-10-15); and missing sign-in guidance left agents wandering through workarounds (`f6c09fb`, 2026-10-19). Lost test output and misread fresh-worktree failures are also ability/diagnostic failures rather than norm violations. Integrity-type conduct appears where checks or commitments could be bypassed: the pre-commit rule addresses `--no-verify` and wasted CI (`e79f44b`, 2026-06-01), the follow-up rule addresses commitments lost in merged PR descriptions (`223e718`, 2026-09-28), and `612c2af` (2026-10-01) narrates an edit that dropped a pairing line and went through. These are norm classifications, not claims of deliberate deception; no deception, apology, or denial is narrated. Many other edits have no violation narrated and track ordinary project change.

**6. Axis and driver.** **M-lean.** The dominant mass is project-driven: package test commands, tool migrations, release plumbing, parser hazards, directory moves, and new application capabilities. A substantial relationship-driven strand nevertheless changes how much discretion agents have—human plan/staging/ADR gates, mandatory evidence preservation, credential restrictions, peer coordination, and hooks that refuse actions until skills are loaded. It is not P-lean because those conduct rules repeatedly repair monitoring and bypass failures; it is not R-lean because most edits still track the codebase and its tooling.

**7. Repair episodes.**
1. **E1: Overlapping test runs require a clean precondition**
   - Trigger: Narrated in `1fa23fa` (2026-02-16): Codex 5.3 worked while tests were running, so instructions were needed to prevent tests from running on top of one another.
   - Response: `1fa23fa` (2026-02-16) — Remove module indexing (#3984)
   - Rule text:
     > make sure to kill previously running matrix tests if they are still running before starting a new test run.
     > make sure to kill previously running realm-server tests if they are still running before starting a new test run.
   - First-pass coding: verification gate · competence violation · relationship-driven · reason recorded yes · purpose stated yes.

2. **E2: Migration work must regenerate the host schema**
   - Trigger: The commit message at `ebcbd95` (2026-02-16) narrates the failure mode: without this step, the host app fails to start; no particular incident is identified.
   - Response: `ebcbd95` (2026-02-16) — Document make-schema requirement after Postgres migrations
   - Rule text:
     > **After creating or modifying a migration, you MUST regenerate the SQLite schema file.** Run `pnpm make-schema` from this directory.
   - First-pass coding: verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.

3. **E3: Filtering away test output destroys failure evidence**
   - Trigger: Narrated in `7d1e29c` (2026-05-18): piping only through tail/grep loses output, re-running is slow, and the original failure may not reproduce.
   - Response: `7d1e29c` (2026-05-18) — AGENTS.md: capture host test output to a file
   - Rule text:
     > **Always capture test output to a file.**
     > Redirect the full run to a file, then grep that file for failures, browser logs around a specific test, etc.
   - First-pass coding: promise + verification gate · competence violation · relationship-driven · reason recorded yes · purpose stated yes.

4. **E4: Pre-commit autofix must not be bypassed**
   - Trigger: Partly narrated in the rule text at `e79f44b` (2026-06-01): bypassing the hook lets trivial lint errors waste a CI run; the commit message itself only names the new hook.
   - Response: `e79f44b` (2026-06-01) — Add git hook for pre-commit linting (#5043)
   - Rule text:
     > fix what the warning reports. Do **not** pass `git commit --no-verify` — that
     > skips the autofix and is what lets trivial lint errors waste a CI run.
   - First-pass coding: scope restriction + verification gate · integrity violation · relationship-driven · reason recorded partly · purpose stated yes.

5. **E5: A fresh worktree’s unresolved import is not a slow build**
   - Trigger: Narrated in `0d0a948` (2026-09-10): tests from a fresh worktree or a newly switched branch fail with a cryptic unresolved import and a QUnit page that never boots, resembling an endless build.
   - Response: `0d0a948` (2026-09-10) — Document host-test bootstrap for fresh worktrees and branch switches
   - Rule text:
     > Diagnosing a stuck test page fast (do this FIRST, before assuming it's a slow build):
     > - The blocker is almost always a single unresolved import breaking the whole test module graph. Read the Vite error overlay directly instead of polling for QUnit — it names the exact import in seconds:
   - First-pass coding: explanation + verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.

6. **E6: Deferred PR work must become tracked work**
   - Trigger: Not narrated as a specific incident; inferred from the rule text at `223e718` (2026-09-28), which says a deferral existing only in a merged PR description is lost and nothing tracks it.
   - Response: `223e718` (2026-09-28) — Require a ticket for every follow-up a PR defers, and name the re-pin half of catalog-adopted changes
   - Rule text:
     > Every follow-up a PR defers needs a Linear ticket before the PR merges, linked from the PR description.
     > A deferral that exists only in a merged PR's description is lost: nothing tracks it, and no rule that fires on a later change will fire for work that never started.
   - First-pass coding: verification gate · integrity violation · relationship-driven · reason recorded partly · purpose stated yes.

7. **E7: Same-name branches cannot establish a cross-repository pair**
   - Trigger: Narrated in `6f74424` (2026-09-30): same-name branch pairing failed silently in both directions—typos or unpushed branches unpaired, while stale branches could pair unrelated changes.
   - Response: `6f74424` (2026-09-30) — Pair boxel and catalog pull requests by a declaration in each description
   - Rule text:
     > A boxel pull request and a boxel-catalog pull request that depend on each other declare the pair in **both** descriptions.
     > The checks in both repositories read these lines, and a declaration the other side doesn't return fails.
   - First-pass coding: verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.

8. **E8: Pairing checks accepted contradictory or prematurely passing states**
   - Trigger: Narrated in `7d3d6d2` (2026-09-30): a change could pass while the pair it merged after remained open, and same-key or dual-key declarations previously received advice that left them contradictory.
   - Response: `7d3d6d2` (2026-09-30) — Wait on a pair that lands first, and refuse pairings that contradict themselves
   - Rule text:
     > Which repository lands first depends on the change.
     > The checks in both repositories read these lines, and a declaration the other side doesn't return fails.
   - First-pass coding: verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.

9. **E9: The catalog-pin skill gate could not see subagent loads or all shell paths**
   - Trigger: Narrated in `0bcd0e2` (2026-09-30): skill loads lived in a subagent’s own transcript while hook calls carried the main transcript path; interpreter one-liners and continued shell lines also needed coverage.
   - Response: `0bcd0e2` (2026-09-30) — Read a subagent's own transcript in the skill gate, and gate every shell command on the pin
   - Rule text:
     > Load `catalog-test-subset` before you move the pin in any way: editing `packages/catalog/test-subset.json`, running the sync (`catalog:test-subset`, with or without `--bump`), or setting `CATALOG_TEST_SUBSET_SOURCE`.
     > A project `PreToolUse` hook (`.claude/hooks/require-skill.mjs`) refuses an edit to the manifest, and any shell command that names it, the sync or the variable, until the session or subagent making the call has loaded the skill.
   - First-pass coding: verification gate + scope restriction · competence violation in monitoring, with an integrity-risk bypass path · relationship-driven · reason recorded yes · purpose stated yes.

10. **E10: Editing a catalog PR bypassed the creation-only skill gate**
    - Trigger: Narrated in `612c2af` (2026-10-01): an edit rewrote a catalog PR description, dropped a pairing line, and went through because only creation had been refused.
    - Response: `612c2af` (2026-10-01) — Gate edits of catalog pull requests too, and see every way of naming the catalog
    - Rule text:
      > The `PreToolUse` hook (`.claude/hooks/require-skill.mjs`) refuses a `gh pr create`/`edit` or GitHub MCP pull request call that opens or edits a boxel-catalog pull request, or writes a `Merges before:`/`Merges after:` line, until the session has loaded the skill.
    - First-pass coding: verification gate + scope restriction · integrity violation · relationship-driven · reason recorded yes · purpose stated yes.

11. **E11: Agents kept copying an outdated base-realm alias**
    - Trigger: Narrated in `45e146f` (2026-10-15): agent skills, documentation, and an ESLint-rule document showed old forms, so agents kept copying the alias into new code.
    - Response: `45e146f` (2026-10-15) — Teach @cardstack/<realm>/ prefixes in agent skills and docs
    - Rule text:
      > Only card definitions (files run through the card loader) can use static ESM imports from `@cardstack/base/*`. Host-side modules must load the module at runtime via `loader.import<typeof X>('@cardstack/base/<module>')`. Static value imports from the `@cardstack/base/` specifier inside host code trigger build-time `webpackMissingModule` failures. Type imports are OK using static ESM syntax.
    - First-pass coding: explanation + scope restriction · competence violation · relationship-driven · reason recorded yes · purpose stated yes.

12. **E12: Missing sign-in guidance caused credential workarounds**
    - Trigger: Narrated in `f6c09fb` (2026-10-19): agents signing a local or custom-origin host into staging wandered through workarounds because nothing told them about `boxel browse`.
    - Response: `f6c09fb` (2026-10-19) — Add browser-sign-in skill documenting boxel browse
    - Rule text:
      > Sign in with boxel-cli instead: `boxel browse --profile <id> --host-url <host origin> --print-url | pbcopy`.
      > The printed URL is a single-use credential that expires in about 2 minutes: never put it in chat, and never open or paste it yourself; ask the human to paste it into their browser.
    - First-pass coding: explanation + scope restriction · competence violation · relationship-driven · reason recorded yes · purpose stated yes.

13. **E13: The agent launches sign-in directly instead of exposing the one-time URL**
    - Trigger: Not narrated as an observed breach; inferred at `bbdafd4` (2026-10-19) from the immediately preceding workflow, which printed a single-use credential to the clipboard and asked the human to paste it.
    - Response: `bbdafd4` (2026-10-19) — Have agents run boxel browse on the user's behalf
    - Rule text:
      > When the user wants a browser signed in, run `boxel browse --profile <id> --host-url <host origin>` for them: it opens their default browser already signed in, as a one-time login whose token never reaches the terminal or the chat.
      > Don't use `--print-url` on the user's machine, since it prints that token.
    - First-pass coding: gate removal/loosening + scope restriction · integrity-risk credential exposure, no breach narrated · relationship-driven · reason recorded yes · purpose stated yes.

14. **E14: Open-registration testing must use a real open Synapse**
    - Trigger: Narrated in `7491e2e` (2026-10-20): the previous test simulated production by completing the invite stage behind the page’s back and stripping it from responses.
    - Response: `7491e2e` (2026-10-20) — Run the open-registration test against a Synapse that asks for no invite code
    - Rule text:
      > `pnpm test` starts Synapse from the `test` template, which asks for an invite code at registration. A spec that needs a Synapse configured otherwise goes under `tests/with-synapse/<template>/`, named for a template in `support/synapse/`, and runs in a pass of its own against a Synapse from that template:
    - First-pass coding: explanation + verification gate · competence violation · project-driven · reason recorded yes · purpose stated yes.

**8. Verdict.** M-lean. Repair episodes: 14 (verification gates, scope restrictions, explanations, promises, and credential-handling gate loosening).

**9. Self-verification.** Commits cited: 29 unique / 29 verified against `commits.tsv`, including 14/14 episode response hashes, dates, and full subjects. Quotes checked: 36/36 verbatim against `history.patch` (12 inline quotations + 24 blockquote lines). Coverage: the entire 2,420-line `history.patch` was read sequentially in two chunks (lines 1–1213 and 1214–2420), after reading all 66 data rows of `commits.tsv`.
