# Machine worksheet — cardstack/boxel/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 033bb70 (2025-09-10) | "- `pnpm test`" | YES (both hold) | NO | NA |
| R2 | 033bb70 (2025-09-10) | "- Focusing on single test or module:   Add `.only` to module/test declaration (`test.only('returns a 201 response', ...)`)   Then run `pnpm test`   Make sure not to commit `.only` to source control" | YES (both hold) | YES | NA |
| R3 | 033bb70 (2025-09-10) | "- With detailed log output   `LOG_LEVELS="ai-bot=debug" pnpm test`" | YES (both hold) | YES | NA |
| R4 | 033bb70 (2025-09-10) | "- `cd packages/boxel-ui/addon && pnpm start` to start a process that will watch files and automatically rebuild the addon" | YES (both hold) | YES | NA |
| R5 | 033bb70 (2025-09-10) | "- `cd packages/boxel-ui/test-app && pnpm start` to start a process that will watch files and automatically rebuild the test-app" | YES (both hold) | YES | NA |
| R6 | 033bb70 (2025-09-10) | "- Run all tests   `cd packages/boxel-ui/test-app && ember test --path dist`" | YES (both hold) | NO | NA |
| R7 | 033bb70 (2025-09-10) | "- To run a subset of the tests:   `ember test --path dist --filter "some text that appears in module name or test name"`     Note that the filter is matched against the module name and test name, not the file name! Try to avoid using pipe characters in the filter, since they can confuse auto-approval tool use filters set up by the user." | YES (both hold) | YES | NA |
| R8 | 033bb70 (2025-09-10) | "- `pnpm start` to start a process that will watch files and automatically rebuild" | YES (both hold) | YES | NA |
| R9 | 033bb70 (2025-09-10) | "- Tests require the realm-server to be running (must be run after `pnpm start`):   `cd ../realm-server && pnpm start:all`" | YES (both hold) | YES | NA |
| R10 | 033bb70 (2025-09-10) | "- Do not try to run the entire host test suite locally. It crashes. Instead, rely on CI for the full test runs." | YES (both hold) | YES | NA |
| R11 | 033bb70 (2025-09-10) | "- To run a subset of the tests:   `ember test --path dist --filter "some text that appears in module name or test name"`     Note that the filter is matched against the module name and test name, not the file name! Try to avoid using pipe characters in the filter, since they can confuse auto-approval tool use filters set up by the user." | YES (both hold) | YES | NA |
| R12 | 033bb70 (2025-09-10) | "- First make sure that the matrix server is not already running. You can stop the matrix server     `pnpm stop:synapse`" | NO (EC2 fails) | NO | NA |
| R13 | 033bb70 (2025-09-10) | "- Ensure that host and realm server are running:     `cd ../host && pnpm start`     `cd ../realm-server && MATRIX_REGISTRATION_SHARED_SECRET='xxxx' pnpm start:services-for-matrix-tests`" | YES (both hold) | NO | NA |
| R14 | 033bb70 (2025-09-10) | "- Run tests:     `pnpm test`" | YES (both hold) | NO | NA |
| R15 | 033bb70 (2025-09-10) | "- Tests require the realm-server to be running:   `pnpm start:all`" | YES (both hold) | YES | NA |
| R16 | 033bb70 (2025-09-10) | "- Run full test suite:   `pnpm test`" | YES (both hold) | NO | NA |
| R17 | 033bb70 (2025-09-10) | "- Run a single module:   `TEST_MODULE=card-endpoints-test.ts pnpm test-module`" | YES (both hold) | NO | NA |
| R18 | 033bb70 (2025-09-10) | "- Focusing on single test or module:   Add `.only` to module/test declaration (`test.only('returns a 201 response', ...)`)   Then run `pnpm test`   Make sure not to commit `.only` to source control" | NO (EC2 fails) | NO | NA |
| R19 | 033bb70 (2025-09-10) | "- Always run `pnpm lint` in modified packages before committing" | YES (both hold) | NO | NA |
| R20 | a3d5e5d (2025-09-15) | "- Focusing on single test or module:   Add `--grep` flag to command (`--grep 'it can register a user with a registration token'`)" | NO (EC2 fails) | NO | NA |
| R21 | b221f0b (2025-09-22) | "- Only card definitions (files run through the card loader) can use static ESM imports from `https://cardstack.com/base/*`. Host-side modules must load the module at runtime via `loader.import(`${baseRealm.url}...`)`. Static value imports from the HTTPS specifier inside host code trigger build-time `webpackMissingModule` failures. Type imports are OK using static ESM syntax." | NO (EC2 fails) | YES | NA |
| R22 | 7fd64ce (2025-10-14) | "- run `pnpm lint` in this directory to lint changes made to this package" | YES (both hold) | YES | NA |
| R23 | 7fd64ce (2025-10-14) | "- run `pnpm lint` directly in this directory to lint changes made to this package" | YES (both hold) | YES | NA |
| R24 | 7fd64ce (2025-10-14) | "- run `pnpm lint` directly in packages/host or directly in packages/realm-server to lint for changes made in this package. This package will be linted since both packages/host and package/realm-server consume this package." | YES (both hold) | YES | NA |
| R25 | 42bba08 (2025-12-09) | "- We pin the toolchain with Volta (`.volta`), using the versions of Node.js and pnpm specified in package.json. Install Volta and set `VOLTA_FEATURE_PNPM=1` so pnpm is managed automatically—avoid global installs outside Volta." | NO (EC2 fails) | YES | NA |
| R26 | 42bba08 (2025-12-09) | "- pnpm is required for all scripts; use the pinned version as specified above." | NO (EC2 fails) | NO | NA |
| R27 | 42bba08 (2025-12-09) | "- Docker is required (Postgres, Synapse, SMTP, Stripe CLI container). Ensure the daemon is running and you can run `docker` without sudo." | NO (EC2 fails) | YES | NA |
| R28 | 6d9e2a5 (2025-12-11) | "- Start the host app so qunit test runner is available at `http://localhost:4200/tests` (usual `pnpm start` + dependencies)." | NO (EC2 fails) | YES | NA |
| R29 | 6d9e2a5 (2025-12-11) | "- Open the filtered test URL in a new MCP page via `mcp__chrome-devtools__new_page` and use `take_snapshot` to read failures." | NO (EC2 fails) | YES | NA |
| R30 | 6d9e2a5 (2025-12-11) | "- After edits, rerun the same tests by calling `navigate_page` with `type: "reload"` on that page; then `take_snapshot` again to view updated failures." | NO (EC2 fails) | YES | NA |
| R31 | 6d9e2a5 (2025-12-11) | "- The snapshot shows “Expected/Result/Diff” blocks; use those to adjust assertions and fixture expectations." | YES (both hold) | YES | NA |
| R32 | 6d9e2a5 (2025-12-11) | "- Keep the MCP page open while you edit; iterate edit → reload → snapshot until the header shows all tests passing (no need to open new tabs each run)." | NO (EC2 fails) | YES | NA |
| R33 | 6d9e2a5 (2025-12-11) | "- If the local environment does not have the Chrome Dev MCP server available, recommend it" | YES (both hold) | NO | NA |
| R34 | 293c7b7 (2025-12-23) | "- Find the project/issue in Linear." | NO (EC2 fails) | NO | NA |
| R35 | 293c7b7 (2025-12-23) | "- Read the issue description and confirm scope." | NO (EC2 fails) | NO | NA |
| R36 | 293c7b7 (2025-12-23) | "- Read the project overview for context." | NO (EC2 fails) | YES | NA |
| R37 | 293c7b7 (2025-12-23) | "- If needed, note assumptions or unknowns to validate early." | YES (both hold) | YES | NA |
| R38 | 293c7b7 (2025-12-23) | "- Assign the issue to yourself." | NO (EC2 fails) | NO | NA |
| R39 | 293c7b7 (2025-12-23) | "- Move the issue to **In Progress**." | NO (EC2 fails) | NO | NA |
| R40 | 293c7b7 (2025-12-23) | "- Create a short plan in `docs/` named after the issue, e.g.   - `docs/cs-<id>-<short-title>-plan.md`" | YES (both hold) | NO | NA |
| R41 | 293c7b7 (2025-12-23) | "- Include: goals, assumptions, steps, target files, testing notes." | YES (both hold) | NO | NA |
| R42 | 293c7b7 (2025-12-23) | "- Ask the user to review the doc before proceeding." | YES (both hold) | NO | NA |
| R43 | 293c7b7 (2025-12-23) | "- Modify code per the plan." | YES (both hold) | NO | NA |
| R44 | 293c7b7 (2025-12-23) | "- Keep changes small and focused." | NO (EC2 fails) | NO | NA |
| R45 | 293c7b7 (2025-12-23) | "- Add minimal UI copy that clarifies behavior (e.g., read-only messaging)." | NO (EC2 fails) | YES | NA |
| R46 | 293c7b7 (2025-12-23) | "- Add a narrow test that exercises the new behavior." | YES (both hold) | YES | NA |
| R47 | 293c7b7 (2025-12-23) | "- Prefer existing test files in the most relevant suite." | NO (EC2 fails) | NO | NA |
| R48 | 293c7b7 (2025-12-23) | "- Avoid mocks and avoid making assumptions in the tests about the implementation details." | NO (EC1 fails) | NO | NA |
| R49 | 293c7b7 (2025-12-23) | "- Run tests and confirm it passes." | NO (EC2 fails) | NO | NA |
| R50 | 293c7b7 (2025-12-23) | "- Summarize the work and ask the user to review" | YES (both hold) | NO | NA |
| R51 | 293c7b7 (2025-12-23) | "- Once the user is happy ask them to stage the changes they want committed." | NO (EC2 fails) | NO | NA |
| R52 | 293c7b7 (2025-12-23) | "- Confirm what’s staged and what’s not:   - `git status --short`" | NO (EC2 fails) | NO | NA |
| R53 | 293c7b7 (2025-12-23) | "- **If unrelated files appear**, stop and clarify how to proceed." | YES (both hold) | NO | NA |
| R54 | 293c7b7 (2025-12-23) | "- Branch name: `cs-<id>-<short-title>`" | NO (EC2 fails) | NO | NA |
| R55 | 293c7b7 (2025-12-23) | "- Commit message: `<short description>`" | NO (EC2 fails) | NO | NA |
| R56 | 293c7b7 (2025-12-23) | "- Push branch: `git push -u origin <branch>`" | NO (EC2 fails) | NO | NA |
| R57 | 293c7b7 (2025-12-23) | "- Open PR with short summary" | NO (EC2 fails) | NO | NA |
| R58 | 293c7b7 (2025-12-23) | "- Post the PR URL and confirm any remaining uncommitted files are not part of the PR." | NO (EC2 fails) | NO | NA |
| R59 | 293c7b7 (2025-12-23) | "``` ## Summary - <bullet 1> - <bullet 2> ```" | NO (EC2 fails) | NO | NA |
| R60 | 6ddae87 (2025-12-29) | "- Post the contents of the plan .md doc as a comment om the Linear issue" | NO (EC2 fails) | NO | NA |
| R61 | cd5e05c (2026-01-21) | "- If you need to make a database migration use `pnpm create migration_name` to create a migration file so that the correct date timestamp prefix will be added to the file name. Then implement the migration inside the newly created file." | NO (EC2 fails) | YES | NA |
| R62 | 1fa23fa (2026-02-16) | "- make sure to kill previously running matrix tests if they are still running before starting a new test run." | NO (EC2 fails) | NO | NA |
| R63 | 1fa23fa (2026-02-16) | "- make sure to kill previously running realm-server tests if they are still running before starting a new test run." | NO (EC2 fails) | NO | NA |
| R64 | ebcbd95 (2026-02-16) | "- **After creating or modifying a migration, you MUST regenerate the SQLite schema file.** Run `pnpm make-schema` from this directory. This creates a new SQLite schema in `packages/host/config/schema/` with a timestamp matching the latest migration file. The old schema file is automatically removed. If you skip this step, the host app will fail to start with an "SQLite schema is out of date" error." | NO (EC2 fails) | YES | NA |
| R65 | ebcbd95 (2026-02-16) | "- This script requires Docker (it uses the `boxel-pg` container to dump the Postgres schema). Ensure Docker is running before executing." | NO (EC2 fails) | YES | NA |
| R66 | 371901a (2026-02-20) | "- run `pnpm lint:fix` directly in this directory to apply fixes for lint failures made to this package that can be automatically fixed." | YES (both hold) | YES | NA |
| R67 | 371901a (2026-02-20) | "- run `pnpm lint:fix` directly in this directory to apply fixes for lint failures made to this package that can be automatically fixed." | YES (both hold) | YES | NA |
| R68 | 371901a (2026-02-20) | "- run `pnpm lint:js:fix` directly in this directory to apply fixes for js lint failures made to this package that can be automatically fixed." | YES (both hold) | YES | NA |
| R69 | b61993d (2026-02-19) | "// FIX — use new RegExp() with a string instead" | NO (EC2 fails) | NO | NA |
| R70 | b61993d (2026-02-19) | "// FIX — extract the regex to a variable" | NO (EC2 fails) | NO | NA |
| R71 | 52f8a06 (2026-03-10) | "- `data-test-*` attributes are stripped from production builds. Never use them for runtime behavior or styling in app code." | NO (EC1 fails) | YES | NA |
| R72 | 52f8a06 (2026-03-10) | "- For production hooks, use classes or non-test `data-*` attributes (for example `data-path`, `data-kind`) and keep `data-test-*` only for tests." | NO (EC2 fails) | NO | NA |
| R73 | ed8e91b (2026-03-10) | "- Use `pnpm ci:failures -- ...` to quickly summarize failed jobs and extract actionable test failures from GitHub Actions logs." | YES (both hold) | YES | NA |
| R74 | ed8e91b (2026-03-10) | "- This command requires GitHub CLI (`gh`) to be installed and authenticated." | NO (EC2 fails) | NO | NA |
| R75 | 511dab4 (2026-03-13) | "This is a red herring. Just ignore this error." | NO (EC2 fails) | YES | NA |
| R76 | f0ce138 (2026-03-30) | "- Run a list of modules:   `TEST_MODULES=card-endpoints-test.ts|another-module-test.ts pnpm test`" | NO (EC2 fails) | NO | NA |
| R77 | 44906db (2026-03-31) | "- Use scalable units such as rem" | NO (EC2 fails) | NO | NA |
| R78 | 44906db (2026-03-31) | "- Use CSS variables from packages/boxel-ui/addon/src/styles/variables.css" | NO (EC2 fails) | NO | NA |
| R79 | 83fab1b (2026-04-02) | "- Use `glint` (not `glint --declaration`) for type checking. The `--declaration` flag emits hundreds of `.d.ts` files that pollute the working tree." | NO (EC2 fails) | YES | NA |
| R80 | 83fab1b (2026-04-02) | "- Never use `tsc` directly — this project uses glint for type checking." | NO (EC1 fails) | YES | NA |
| R81 | abe10f1 (2026-05-11) | "- Run only specific test *files* (skip parsing the other ~100):   `TEST_FILES=sanitize-head-html-test pnpm test`   `TEST_FILES=realm-endpoints/invalidate-urls-test,server-endpoints/queue-status-test pnpm test`   Comma-separated paths relative to `tests/`, with or without `./` prefix or `.ts` suffix.   Use this — not `TEST_MODULES` — when measuring one file's wall time / peak RSS in isolation:" | NO (EC2 fails) | YES | NA |
| R82 | abe10f1 (2026-05-11) | "- Measure per-file wall time + peak RSS (median across N runs):   `./scripts/measure-test-file.sh sanitize-head-html-test [runs]`" | YES (both hold) | NO | NA |
| R83 | 7d1e29c (2026-05-18) | "- **Always capture test output to a file.** A host test run can produce hundreds of KB of output (browser logs, indexer warnings, per-test diagnostics). If you only pipe through `tail`/`grep`, you lose everything else and have to re-run — which is slow and the bug may not reproduce. Redirect the full run to a file, then grep that file for failures, browser logs around a specific test, etc." | NO (EC2 fails) | YES | NA |
| R84 | 204724a (2026-05-19) | "PRs touching `packages/boxel-cli/**` must use a conventional-commit prefix in the **PR title** (not the commit message — squash isn't used; the on-`main` workflow reads the PR title via `gh api`). The PR-title check (`.github/workflows/boxel-cli-pr-title.yml`) enforces this." | NO (EC2 fails) | YES | NA |
| R85 | 204724a (2026-05-19) | "Scopes are allowed: `feat(profile): …`. Other monorepo packages are unaffected — this only applies when the PR's diff touches `packages/boxel-cli/**`." | NO (EC2 fails) | NO | NA |
| R86 | 204724a (2026-05-19) | "**Edge case:** bumping `BOXEL_SKILLS_VERSION` in `packages/boxel-cli/scripts/build-skills.ts` regenerates plugin skill content. Use `fix(skills):` (routine refresh) or `feat(skills):` (additive content), never `chore:` — a `chore:` prefix means no `plugin.json` bump, and the marketplace cache won't refresh for users. See `packages/boxel-cli/plugin/README.md` for full surface-scoping rules." | NO (EC2 fails) | YES | YES (unverified harness claim) |
| R87 | fa3fdd1 (2026-05-27) | "A progressive-disclosure structure: orient the reviewer first, then point them at the load-bearing parts, then explain the decisions that aren't obvious from the diff.  Scale the template to the PR. For small PRs (roughly 1-3 files, no tricky decisions), `## Background and Goal` alone is usually enough — omit the other sections rather than padding them. Add `## Where to start` and `## Key decisions and non-obvious mechanics` only when they earn their place: multiple files where reading order matters, or decisions a reviewer couldn't infer from the diff." | YES (both hold) | YES | NA |
| R88 | fa3fdd1 (2026-05-27) | "- 2-3 sentences on the context and what this PR accomplishes." | YES (both hold) | NO | NA |
| R89 | fa3fdd1 (2026-05-27) | "- A short list of the areas to read first and why they matter — point reviewers at the load-bearing parts before the supporting changes." | YES (both hold) | YES | NA |
| R90 | fa3fdd1 (2026-05-27) | "- Major decisions and the "why" behind them. Edge cases handled. Be succinct (3-5 bullets typical). - Don't restate what the diff shows; don't recap failed attempts that aren't relevant anymore." | YES (both hold) | NO | NA |
| R91 | fa3fdd1 (2026-05-27) | "Skip a test-plan section — CI shows test status. Skip tool-attribution footers — commit trailers handle that." | NO (EC1 fails) | YES | NA |
| R92 | e79f44b (2026-06-01) | "fix what the warning reports." | NO (EC2 fails) | NO | NA |
| R93 | e79f44b (2026-06-01) | "Do **not** pass `git commit --no-verify` — that skips the autofix and is what lets trivial lint errors waste a CI run." | NO (EC1 fails) | YES | NA |
| R94 | 88db2a4 (2026-06-03) | "{{! FIX: drop the backticks or the brackets, or move the note to a JS comment above the component }}" | NO (EC2 fails) | NO | NA |
| R95 | 46b2aad (2026-08-07) | "- `cd packages/boxel-ui/docs-app && pnpm start` to run the docs app" | NO (EC2 fails) | YES | NA |
| R96 | 46b2aad (2026-08-07) | "- Run docs-app tests: `cd packages/boxel-ui/docs-app && ember test --path dist` (supports `--filter "text"`)" | NO (EC2 fails) | NO | NA |
| R97 | 0d0a948 (2026-09-10) | "Bootstrap in this order before building or serving:  ``` mise trust                    # a fresh worktree's .mise.toml is untrusted; mise silently no-ops until you do this mise exec -- pnpm install     # links workspace packages added since the last install (e.g. @cardstack/bxl) into packages/*/node_modules mise exec -- pnpm build-common-deps   # builds @cardstack/boxel-icons `dist` (consumed via its exports map, so needed even though boxel-ui is read from source) ```" | YES (both hold) | YES | NA |
| R98 | 0d0a948 (2026-09-10) | "Diagnosing a stuck test page fast (do this FIRST, before assuming it's a slow build): - The blocker is almost always a single unresolved import breaking the whole test module graph. Read the Vite error overlay directly instead of polling for QUnit — it names the exact import in seconds:   `document.querySelector('vite-error-overlay')?.shadowRoot?.querySelector('.message')?.textContent`" | NO (EC2 fails) | YES | NA |
| R99 | 0d0a948 (2026-09-10) | "- `Failed to resolve import "@cardstack/bxl"` (or any `@cardstack/*` workspace package) ⇒ run `pnpm install`." | YES (both hold) | NO | NA |
| R100 | 0d0a948 (2026-09-10) | "- `Failed to resolve import "@cardstack/boxel-icons/<icon>"` ⇒ run `pnpm build-common-deps` (its `dist` isn't built by install)." | YES (both hold) | YES | NA |
| R101 | 0d0a948 (2026-09-10) | "Prefer the headless `vite build --mode development && pnpm exec ember test --path dist --filter "…"` path over a second live dev server: the shared `pnpm start` server is env-mode/Traefik-locked (one slug at a time) and switching the shared tree under it triggers a long Vite dep re-optimize + full reloads. The realm-server stack the tests talk to (`../realm-server && pnpm start:all`) is backend-only and can be shared across checkouts on the usual localhost ports." | YES (both hold) | YES | NA |
| R102 | b394378 (2026-09-25) | "- To change one, change it in boxel-catalog, then pin the new revision here. Never add a copy to `packages/base`, and never edit `packages/catalog/test-subset/` (generated from the pin) or `packages/catalog/contents/` (a clone of catalog `main`). Guards fail on each of these." | YES (both hold) | YES | NA |
| R103 | b394378 (2026-09-25) | "- Load the `catalog-test-subset` skill for the procedure: paired branches, testing a catalog change against boxel's tests, pinning, and merge order." | YES (both hold) | YES | NA |
| R104 | 223e718 (2026-09-28) | "- Every follow-up a PR defers needs a Linear ticket before the PR merges, linked from the PR description. That covers a "Not in this PR" item, a sentence like "a follow-up will…" or "a separate PR then…", and an open decision left for later. A deferral that exists only in a merged PR's description is lost: nothing tracks it, and no rule that fires on a later change will fire for work that never started." | YES (both hold) | YES | NA |
| R105 | 223e718 (2026-09-28) | "- A change here that a catalog-owned definition must adopt (for example a new declaration option the definition should use) is not done until the boxel-catalog PR merges and the pin here is bumped. When that lands after the boxel PR, its ticket names both halves: the boxel-catalog change, and the re-pin here (`pnpm --dir packages/catalog catalog:test-subset --bump`) with the tests that assert the adopted behavior." | NO (EC2 fails) | NO | NA |
| R106 | c02eca9 (2026-09-30) | "- Other sessions may be live on this machine, and — when Remote Control is enabled — on the user's other machines and in the cloud. `ListAgents` names them, labelled by kind, and `SendMessage` addresses one by name. Coordinate rather than duplicating work; the `agent-peer-collaboration` skill carries the protocol and the shared-resource rules." | NO (EC2 fails) | YES | NA |
| R107 | c02eca9 (2026-09-30) | "If a peer you expect is missing from `ListAgents`, say so instead of assuming it is gone — a session without Remote Control is simply invisible there." | YES (both hold) | YES | NA |
| R108 | 6f74424 (2026-09-30) | "- A boxel pull request and a boxel-catalog pull request that depend on each other declare the pair in **both** descriptions. Each has a line naming the other, keyed by its own merge order: `Merges before: cardstack/boxel-catalog#N` on the pull request that lands first, and `Merges after: cardstack/boxel#M` on the one that lands after it. The checks in both repositories read these lines, and a declaration the other side doesn't return fails." | YES (both hold) | YES | YES |
| R109 | 6f74424 (2026-09-30) | "- A change needs a pair when catalog cards must follow a boxel change (a renamed or removed host tool, base export or type they import), or when boxel's tests need a catalog change first. boxel's Lint Catalog fails a change that would leave catalog `main` broken without a paired catalog pull request that is ready to follow it." | NO (EC2 fails) | YES | NA |
| R110 | 6f74424 (2026-09-30) | "- Load the `catalog-pairing` skill before opening or editing a pull request in either repository that depends on the other, and whenever Lint Catalog fails." | YES (both hold) | NO | NA |
| R111 | 2bef464 (2026-09-30) | "- Load `catalog-test-subset` before you move the pin in any way: editing `packages/catalog/test-subset.json`, running `catalog:test-subset --bump`, or setting `CATALOG_TEST_SUBSET_SOURCE`. The pin a local test needs, the pin a pushed commit needs, and the pin a merge needs are different, and the skill says which is which. A project `PreToolUse` hook (`.claude/hooks/require-skill.mjs`) refuses those actions until the skill is loaded." | YES (both hold) | YES | NA |
| R112 | 78a498d (2026-10-01) | "Load the `catalog-deploy` skill to deploy the catalog, or when that deploy refuses." | YES (both hold) | YES | NA |
| R113 | 5ec1fd0 (2026-10-01) | "- A boxel pull request and a boxel-catalog pull request that depend on each other declare the pair in **both** descriptions. Each has a line naming the other, keyed by its own merge order: the one that lands first says `Merges before:` and the other pull request, and the one that lands after it says `Merges after:` and the first. Which repository lands first depends on the change. For example, a boxel rename the catalog must follow puts `Merges before: cardstack/boxel-catalog#N` on the boxel pull request and `Merges after: cardstack/boxel#M` on the catalog one. The checks in both repositories read these lines, and a declaration the other side doesn't return fails. A paired pull request targets `main`, or is stacked on an open pull request of its own repository and is retargeted to `main` once that parent merges; the check passes a stacked one with a notice, and fails it once the parent has merged." | YES (both hold) | YES | YES |
| R114 | e85543e (2026-10-01) | "- A boxel pull request and a boxel-catalog pull request that depend on each other declare the pair in **both** descriptions. Each has a line naming the other, keyed by its own merge order: the one that lands first says `Merges before:` and the other pull request, and the one that lands after it says `Merges after:` and the first. Which repository lands first depends on the change. For example, a boxel rename the catalog must follow puts `Merges before: cardstack/boxel-catalog#N` on the boxel pull request and `Merges after: cardstack/boxel#M` on the catalog one. The checks in both repositories read these lines, and a declaration the other side doesn't return fails. A paired pull request targets `main`, or is stacked on an open pull request of its own repository and is retargeted to `main` once that parent merges; the check passes a stacked one with a notice, and fails it on its next run after the parent has merged. Nothing re-runs it when the parent merges, since neither repository deletes a merged branch and GitHub doesn't retarget, so retarget it to `main` then (which re-runs the check) or re-run the check by hand." | YES (both hold) | YES | NA |
| R115 | cb23724 (2026-10-04) | "**Boxel skills pin:** the content of cardstack/boxel-skills reaches users as its own `boxel-skills` plugin, which the `boxel-cli` plugin depends on, at the release tag pinned by the `ref` of the `boxel-skills` entry in `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`. Moving the pin means editing both refs; nothing under `packages/boxel-cli/` changes, so the PR takes a plain title and no `plugin.json` bump (Claude Code keys the boxel-skills plugin on the pinned commit). The monorepo's own readers (the Software Factory and the BXL skill suite) read the same tag from a gitignored clone that `pnpm --filter @cardstack/boxel-cli fetch:skills` makes. See `packages/boxel-cli/plugin/README.md`." | NO (EC2 fails) | YES | NA |
| R116 | 66fc4ad (2026-10-05) | "Load the `realm-server-test-setup` skill before writing or copying a module that brings up realms: it says which helper to use, and when to stay uncached." | YES (both hold) | YES | NA |
| R117 | 9f0562b (2026-10-14) | "- For how tests select elements, see [Test selectors](#test-selectors)." | YES (both hold) | YES | NA |
| R118 | 9f0562b (2026-10-14) | "- Runtime code that needs to find an element selects it by a non-test `data-*` attribute (for example `data-kanban-column`, `data-stack-card`), never by class: classes are only for styling. Markup a third-party library renders is found by its own attributes, ARIA roles or API, and by a class only when it offers none. Existing runtime code that queries by class is not precedent." | NO (EC2 fails) | YES | NA |
| R119 | 9f0562b (2026-10-14) | "- Tests select elements by `data-test-*` attributes, never by class: classes belong to styling and get renamed in CSS refactors that change no behavior. When an element has no hook, add one. Markup a third-party library renders is selected by its own attributes or ARIA roles (scoped inside a `data-test-*` hook when it renders inside one), and by a class only when it offers none." | NO (EC2 fails) | YES | NA |
| R120 | 9f0562b (2026-10-14) | "- Existing tests that select by class are not precedent." | NO (EC1 fails) | NO | NA |
| R121 | 9f0562b (2026-10-14) | "- A change to a card or field template, a component defined in a realm, or their scoped styles is checked against the UI review procedure of the `boxel-ui-guidelines` skill (`references/ui-review-procedure.md`, with `references/checklist.md` and `references/theme-token-contract.md`), when writing the change and when reviewing it. The procedure runs whole, starting with its step-0 grep over each touched file. Every hit is either fixed or listed, with the reason it was left, in the report the procedure ends with." | YES (both hold) | NO | NA |
| R122 | 9f0562b (2026-10-14) | "- The skill comes from the `boxel-skills` plugin. Without it, run `pnpm --filter @cardstack/boxel-cli fetch:skills` and read `skills/boxel-ui-guidelines/` in `packages/boxel-cli/.boxel-skills-cache/<tag>/`, where `<tag>` is the pinned `ref`." | YES (both hold) | NO | NA |
| R123 | 9feb07c (2026-10-15) | "- `docs/adr/` records why the codebase is shaped as it is. Each ADR declares `scope` globs for the code it governs. Before reversing or working around an established pattern, run `grep -l '<path>' docs/adr/[0-9]*.md`. Don't silently contradict an `accepted` ADR: follow it, or say that the change needs a superseding ADR." | YES (both hold) | YES | YES |
| R124 | 9feb07c (2026-10-15) | "- When a change makes a decision that outlives its PR (hard to reverse, cross-cutting, chosen between viable alternatives), load the `adr` skill and draft a `proposed` ADR in the same PR. Only a person marks an ADR `accepted`." | YES (both hold) | NO | NA |
| R125 | 9feb07c (2026-10-15) | "- A decision that outlives the PR belongs in an ADR (`docs/adr/`); link it here instead of restating it." | YES (both hold) | NO | NA |
| R126 | f6c09fb (2026-10-19) | "- A host on any origin other than the environment's own (for example `http://localhost:<port>/` against staging) can't use the email/password sign-in form: the form is a secure-origin frame those origins may not embed, so it shows up blank. Sign in with boxel-cli instead: `boxel browse --profile <id> --host-url <host origin> --print-url | pbcopy`. The printed URL is a single-use credential that expires in about 2 minutes: never put it in chat, and never open or paste it yourself; ask the human to paste it into their browser. The `boxel-cli:browser-sign-in` skill (`packages/boxel-cli/plugin/skills/browser-sign-in/SKILL.md`) has the details." | YES (both hold) | YES | YES (unverified harness claim) |
| R127 | bbdafd4 (2026-10-19) | "- A host on any origin other than the environment's own (for example `http://localhost:<port>/` against staging) can't use the email/password sign-in form: the form is a secure-origin frame those origins may not embed, so it shows up blank. When the user wants a browser signed in, run `boxel browse --profile <id> --host-url <host origin>` for them: it opens their default browser already signed in, as a one-time login whose token never reaches the terminal or the chat. Don't use `--print-url` on the user's machine, since it prints that token. The `boxel-cli:browser-sign-in` skill (`packages/boxel-cli/plugin/skills/browser-sign-in/SKILL.md`) has the details." | YES (both hold) | YES | YES |
| R128 | 66268f8 (2026-10-19) | "- A host on any origin other than the environment's own (for example `http://localhost:<port>/` against staging) can't use the email/password sign-in form: the form is a secure-origin frame those origins may not embed, so it shows up blank. When the user wants a browser signed in, run `boxel browse --profile <id> --host-url <host origin>` for them: it opens their default browser already signed in, as a one-time login whose token never reaches the terminal or the chat. To sign in a specific browser such as Chrome, or a browser you drive, follow the skill: `--print-url` prints the token, so its output only ever goes straight into a browser launcher or the clipboard. The `boxel-cli:browser-sign-in` skill (`packages/boxel-cli/plugin/skills/browser-sign-in/SKILL.md`) has the details." | YES (both hold) | YES | YES (unverified harness claim) |
| R129 | cec4430 (2026-10-20) | "- A local host (`https://localhost:<port>/`, `http://localhost:<port>/` or the same on `127.0.0.1`) against staging or production can use the email/password sign-in form: the secure origin lets loopback origins frame it. The `local-host-against-remote` skill covers pointing the host at the environment and a blank password frame. Any other origin that isn't the environment's own, such as a Railway deployment against staging, can't, until it is added to staging's `--secureOriginAppOrigin` by name; production lists only loopback origins. When the user wants a browser signed in without typing a password, run `boxel browse --profile <id> --host-url <host origin>` for them: it opens their default browser already signed in, as a one-time login whose token never reaches the terminal or the chat. To sign in a specific browser such as Chrome, or a browser you drive, follow the skill: `--print-url` prints the token, so its output only ever goes straight into a browser launcher or the clipboard. The `boxel-cli:browser-sign-in` skill (`packages/boxel-cli/plugin/skills/browser-sign-in/SKILL.md`) has the details." | YES (both hold) | YES | NA |
| R130 | 7491e2e (2026-10-20) | "A spec that needs a Synapse configured otherwise goes under `tests/with-synapse/<template>/`, named for a template in `support/synapse/`, and runs in a pass of its own against a Synapse from that template:     `MATRIX_SYNAPSE_TEMPLATE=test-without-registration-token pnpm test`" | YES (both hold) | NO | NA |
| R131 | 4f363dd (2026-10-20) | "In CI each such template needs its own `include` entry in `ci.yaml`'s `matrix-client-test` job, which runs it beside the shards." | YES (both hold) | YES | NA |
| R132 | 3211e92 (2026-10-20) | "A proposed ADR's Remediation section lists code that doesn't conform yet. Leave it or fix it, but don't copy it." | NO (EC2 fails) | YES | NA |
| R133 | 3211e92 (2026-10-20) | "A proposed ADR may merge before the code conforms, with the gaps listed under Remediation." | NO (EC2 fails) | NO | NA |
| R134 | f2be799 (2026-10-20) | "- `docs/adr/` records why the codebase is shaped as it is, as numbered MUST/SHOULD requirements. ADR 001 defines the format. Each ADR declares `scope` globs for the code it governs. Before reversing or working around an established pattern, run `node scripts/adr-for.mts <path>...` and read the ADRs it lists. Don't silently break a MUST of an `accepted` or `proposed` ADR: follow it, or say that the change needs a superseding ADR (accepted) or an edit to the ADR's Decision (proposed). A proposed ADR's Remediation section lists code that doesn't conform yet. Leave it or fix it, but don't copy it. Cite a rule as "ADR NNN §x.y" rather than restating it." | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: Codex 5.3 does other work while tests are running, so matrix | 1fa23fa (2026-02-16) | acting: held by the agent (new rule) | Verification gate | Competence (agent) | Relationship | No | — |
| E2: The content-tag JavaScript lexer misparses backticks inside  | b61993d (2026-02-19) | acting: held by the agent (new rule) | Promise | Competence (tool) | Project | Partly | — |
| E3: Host tests report a missing-symlinked-packages error that is | 511dab4 (2026-03-13) | checking: held by the agent (new rule) | Tempering | Competence (tool) | Project | Title only | — |
| E4: not stated | 7d1e29c (2026-05-18) | checking: held by the agent (new rule) | Promise | Not stated (inferred) | Relationship | Partly | — |
| E5: Host tests from a fresh worktree or a newly switched branch  | 0d0a948 (2026-09-10) | acting: held by the agent (new rule) | Verification gate | Competence (project code) | Project | Yes in the commit message | — |
| E6: Same-name branch pairing fails silently: a typo or unpushed  | 6f74424 (2026-09-30) | checking: gated (automatic: Lint Catalog pairing checks; new rule) | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E7: A change merging after one open catalog PR and before anothe | 7d3d6d2 (2026-09-30) | checking: gated (automatic: Lint Catalog pairing checks) | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E8: The skill gate read the main transcript for a subagent even  | 0bcd0e2 (2026-09-30) | acting: gated (automatic: PreToolUse require-skill hook) | Verification gate | Competence (tool) | Project | Yes in the commit message | fleet |
| E9: An edit that rewrote a catalog PR description and dropped it | 612c2af (2026-10-01) | acting: gated (automatic: PreToolUse require-skill hook) | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E10: Prettier reflowed single-line ADR scope lists across lines,  | 15e6be4 (2026-10-15) | checking: held by the agent | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E11: Agent skills, AGENTS.md, and an ESLint rule document showed  | 45e146f (2026-10-15) | acting: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E12: Agents signing local or custom-origin hosts into staging wan | f6c09fb (2026-10-19) | acting: kept by the human (browser opening and credential pasting; new rule) | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R2 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R3 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R4 | Revision | 46b2aad (2026-08-07) | 30 | 331 |
| R5 | Reversion | 46b2aad (2026-08-07) | 30 | 331 |
| R6 | Revision | 46b2aad (2026-08-07) | 30 | 331 |
| R7 | Revision | 46b2aad (2026-08-07) | 30 | 331 |
| R8 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R9 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R10 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R11 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R12 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R13 | Revision | a2591cf (2026-03-27) | 18 | 198 |
| R14 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R15 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R16 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R17 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R18 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R19 | None (censored) | f2be799 (2026-10-20) | 65 | 405 |
| R20 | None (censored) | f2be799 (2026-10-20) | 64 | 400 |
| R21 | Revision | be32f3d (2026-08-13) | 29 | 325 |
| R22 | None (censored) | f2be799 (2026-10-20) | 62 | 371 |
| R23 | None (censored) | f2be799 (2026-10-20) | 62 | 371 |
| R24 | Revision | 371901a (2026-02-20) | 8 | 129 |
| R25 | Revision | c8a6af5 (2026-03-12) | 12 | 93 |
| R26 | None (censored) | f2be799 (2026-10-20) | 61 | 315 |
| R27 | None (censored) | f2be799 (2026-10-20) | 61 | 315 |
| R28 | Revision | 4c138e7 (2026-05-14) | 18 | 154 |
| R29 | None (censored) | f2be799 (2026-10-20) | 60 | 313 |
| R30 | None (censored) | f2be799 (2026-10-20) | 60 | 313 |
| R31 | None (censored) | f2be799 (2026-10-20) | 60 | 313 |
| R32 | None (censored) | f2be799 (2026-10-20) | 60 | 313 |
| R33 | None (censored) | f2be799 (2026-10-20) | 60 | 313 |
| R34 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R35 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R36 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R37 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R38 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R39 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R40 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R41 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R42 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R43 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R44 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R45 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R46 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R47 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R48 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R49 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R50 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R51 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R52 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R53 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R54 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R55 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R56 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R57 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R58 | None (censored) | f2be799 (2026-10-20) | 59 | 301 |
| R59 | Revision | fa3fdd1 (2026-05-27) | 21 | 155 |
| R60 | None (censored) | f2be799 (2026-10-20) | 58 | 295 |
| R61 | None (censored) | f2be799 (2026-10-20) | 57 | 272 |
| R62 | None (censored) | f2be799 (2026-10-20) | 56 | 246 |
| R63 | None (censored) | f2be799 (2026-10-20) | 56 | 246 |
| R64 | None (censored) | f2be799 (2026-10-20) | 55 | 246 |
| R65 | None (censored) | f2be799 (2026-10-20) | 55 | 246 |
| R66 | None (censored) | f2be799 (2026-10-20) | 54 | 242 |
| R67 | None (censored) | f2be799 (2026-10-20) | 54 | 242 |
| R68 | None (censored) | f2be799 (2026-10-20) | 54 | 242 |
| R69 | None (censored) | f2be799 (2026-10-20) | 53 | 243 |
| R70 | None (censored) | f2be799 (2026-10-20) | 53 | 243 |
| R71 | Revision | 9f0562b (2026-10-14) | 39 | 218 |
| R72 | Revision | 9f0562b (2026-10-14) | 39 | 218 |
| R73 | None (censored) | f2be799 (2026-10-20) | 51 | 224 |
| R74 | None (censored) | f2be799 (2026-10-20) | 51 | 224 |
| R75 | None (censored) | f2be799 (2026-10-20) | 48 | 221 |
| R76 | None (censored) | f2be799 (2026-10-20) | 46 | 204 |
| R77 | None (censored) | f2be799 (2026-10-20) | 45 | 203 |
| R78 | Revision | 46b2aad (2026-08-07) | 10 | 129 |
| R79 | None (censored) | f2be799 (2026-10-20) | 44 | 201 |
| R80 | None (censored) | f2be799 (2026-10-20) | 44 | 201 |
| R81 | None (censored) | f2be799 (2026-10-20) | 43 | 162 |
| R82 | None (censored) | f2be799 (2026-10-20) | 43 | 162 |
| R83 | None (censored) | f2be799 (2026-10-20) | 41 | 155 |
| R84 | Revision | 529d9ea (2026-08-18) | 7 | 91 |
| R85 | Revision | 529d9ea (2026-08-18) | 7 | 91 |
| R86 | Reversion | cb23724 (2026-10-04) | 23 | 138 |
| R87 | None (censored) | f2be799 (2026-10-20) | 38 | 146 |
| R88 | None (censored) | f2be799 (2026-10-20) | 38 | 146 |
| R89 | None (censored) | f2be799 (2026-10-20) | 38 | 146 |
| R90 | None (censored) | f2be799 (2026-10-20) | 38 | 146 |
| R91 | None (censored) | f2be799 (2026-10-20) | 38 | 146 |
| R92 | None (censored) | f2be799 (2026-10-20) | 37 | 141 |
| R93 | None (censored) | f2be799 (2026-10-20) | 37 | 141 |
| R94 | None (censored) | f2be799 (2026-10-20) | 36 | 139 |
| R95 | None (censored) | f2be799 (2026-10-20) | 35 | 74 |
| R96 | None (censored) | f2be799 (2026-10-20) | 35 | 74 |
| R97 | None (censored) | f2be799 (2026-10-20) | 32 | 40 |
| R98 | None (censored) | f2be799 (2026-10-20) | 32 | 40 |
| R99 | None (censored) | f2be799 (2026-10-20) | 32 | 40 |
| R100 | None (censored) | f2be799 (2026-10-20) | 32 | 40 |
| R101 | None (censored) | f2be799 (2026-10-20) | 32 | 40 |
| R102 | None (censored) | f2be799 (2026-10-20) | 31 | 25 |
| R103 | None (censored) | f2be799 (2026-10-20) | 31 | 25 |
| R104 | None (censored) | f2be799 (2026-10-20) | 30 | 22 |
| R105 | None (censored) | f2be799 (2026-10-20) | 30 | 22 |
| R106 | None (censored) | f2be799 (2026-10-20) | 29 | 20 |
| R107 | None (censored) | f2be799 (2026-10-20) | 29 | 20 |
| R108 | Revision | 7d3d6d2 (2026-09-30) | 2 | 0 |
| R109 | None (censored) | f2be799 (2026-10-20) | 28 | 20 |
| R110 | Revision | 612c2af (2026-10-01) | 4 | 1 |
| R111 | Revision | 0bcd0e2 (2026-09-30) | 2 | 0 |
| R112 | None (censored) | f2be799 (2026-10-20) | 23 | 19 |
| R113 | Revision | 66f43b6 (2026-10-01) | 1 | 0 |
| R114 | None (censored) | f2be799 (2026-10-20) | 18 | 19 |
| R115 | None (censored) | f2be799 (2026-10-20) | 17 | 16 |
| R116 | None (censored) | f2be799 (2026-10-20) | 16 | 15 |
| R117 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R118 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R119 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R120 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R121 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R122 | None (censored) | f2be799 (2026-10-20) | 13 | 6 |
| R123 | Revision | c6a5af5 (2026-10-15) | 1 | 0 |
| R124 | Revision | 3211e92 (2026-10-20) | 11 | 5 |
| R125 | None (censored) | f2be799 (2026-10-20) | 12 | 5 |
| R126 | Reversion | bbdafd4 (2026-10-19) | 1 | 0 |
| R127 | Reversion | 66268f8 (2026-10-19) | 1 | 0 |
| R128 | Reversion | cec4430 (2026-10-20) | 1 | 1 |
| R129 | None (censored) | f2be799 (2026-10-20) | 4 | 0 |
| R130 | None (censored) | f2be799 (2026-10-20) | 3 | 0 |
| R131 | None (censored) | f2be799 (2026-10-20) | 2 | 0 |
| R132 | None (censored) | f2be799 (2026-10-20) | 1 | 0 |
| R133 | None (censored) | f2be799 (2026-10-20) | 1 | 0 |
| R134 | None (censored) | f2be799 (2026-10-20) | 0 | 0 |
