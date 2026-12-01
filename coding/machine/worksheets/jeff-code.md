# Machine worksheet — firelex/jeff-code/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | f579a3f (2025-08-09) | "You MUST read README.md in full" | YES (both hold) | NO | NA |
| R2 | 9544a8e (2025-08-09) | "When receiving the first user message, you MUST read the following files in full, in parallel:" | YES (both hold) | NO | YES |
| R3 | 62d9eef (2025-08-10) | "We must NEVER have type any anywhere, unless absolutely, positively necessary." | NO (EC1 fails) | NO | NA |
| R4 | 62d9eef (2025-08-10) | "If you are working with an external API, check node_modules for the type definitions as needed instead of assuming things." | NO (EC2 fails) | NO | NA |
| R5 | a42c54e (2025-08-24) | "Always run `npm run check` in the project's root directory after making code changes." | YES (both hold) | NO | YES |
| R6 | 51f5448 (2025-10-01) | "When receiving the first user message, ask the user which module(s) they want to work on. Then you MUST read the corresponding README.md files in full, in parallel:" | YES (both hold) | NO | YES |
| R7 | 51f5448 (2025-10-01) | "You must NEVER run `npm run dev` yourself. Doing is means you failed the user hard." | NO (EC1 fails) | YES | YES |
| R8 | 508d1bb (2025-11-14) | "Do NOT commit unless asked to by the user" | NO (EC2 fails) | NO | NA |
| R9 | a686f61 (2025-11-14) | "Keep you answers short and concise and to the point." | NO (EC2 fails) | NO | NA |
| R10 | cc88095 (2025-11-20) | "Do NOT use inline imports ala `await import("./theme/theme.js");`" | NO (EC1 fails) | NO | NA |
| R11 | 18db1fd (2025-11-24) | "Read `~/agent-tools/browser-tools/README.md` if you need to run an interact with a browser" | YES (both hold) | NO | YES |
| R12 | 18db1fd (2025-11-24) | "Use GitHub CLI to interact with GitHub issues and pull requests" | YES (both hold) | YES | YES |
| R13 | 68ca834 (2025-11-24) | "Use `tmux` (installed globally) if you need to interact with a TUI app" | YES (both hold) | NO | YES |
| R14 | ca0a86b (2025-11-27) | "You must NEVER run `npm run build` yourself. Only ever run `npm run check`." | YES (both hold) | NO | YES (owner preference) |
| R15 | 48df1ff (2025-11-27) | "Read README.md, then ask which module(s) to work on. Read those README.md files in parallel:" | YES (both hold) | NO | YES |
| R16 | 48df1ff (2025-11-27) | "Add package labels to issues/PRs: pkg:agent, pkg:ai, pkg:coding-agent, pkg:mom, pkg:pods, pkg:proxy, pkg:tui, pkg:web-ui" | YES (both hold) | NO | NA |
| R17 | 66517b7 (2025-11-29) | "If the user did not give you a concrete task in their first message, read README.md, then ask which module(s) to work on. Based on the answer, read the relevant README.md files in parallel." | YES (both hold) | NO | YES |
| R18 | d2b60f1 (2025-12-01) | "Add `pkg:*` labels to indicate which package(s) the issue affects" | YES (both hold) | YES | NA |
| R19 | d2b60f1 (2025-12-01) | "If an issue spans multiple packages, add all relevant labels" | YES (both hold) | NO | NA |
| R20 | b348c25 (2025-12-02) | "No emojis in commits, issues, PR comments, or code" | NO (EC1 fails) | NO | NA |
| R21 | b348c25 (2025-12-02) | "No fluff or cheerful filler text" | NO (EC1 fails) | NO | NA |
| R22 | b348c25 (2025-12-02) | "Technical prose only, be kind but direct (e.g., "Thanks @user" not "Thanks so much @user! 🎉")" | NO (EC2 fails) | NO | YES |
| R23 | 4432fc9 (2025-12-02) | "New entries ALWAYS go under `## [Unreleased]` section" | NO (EC2 fails) | NO | NA |
| R24 | 4432fc9 (2025-12-02) | "NEVER modify already-released version sections (e.g., `## [0.12.2]`)" | NO (EC1 fails) | NO | NA |
| R25 | 4432fc9 (2025-12-02) | "When releasing: rename `[Unreleased]` to the new version, then add a fresh empty `[Unreleased]` section" | NO (EC2 fails) | NO | NA |
| R26 | eb5cd9d (2025-12-02) | "Include `fixes #<number>` or `closes #<number>` in the commit message" | YES (both hold) | YES | NA |
| R27 | ddf0972 (2025-12-05) | "1. **Bump version** (all packages use lockstep versioning):" | YES (both hold) | NO | YES (unverified harness claim) |
| R28 | ddf0972 (2025-12-05) | "3. **Commit and tag**:" | YES (both hold) | NO | YES (unverified harness claim) |
| R29 | ddf0972 (2025-12-05) | "4. **Publish to npm**:" | YES (both hold) | NO | YES (unverified harness claim) |
| R30 | 3559a43 (2025-12-09) | "Always read all comments on the issue" | YES (both hold) | NO | NA |
| R31 | 38119ff (2025-12-13) | "**Internal changes (from issues)**: Reference issue only" | NO (EC2 fails) | NO | NA |
| R32 | 38119ff (2025-12-13) | "**External contributions (PRs from others)**: Reference PR and credit the contributor" | NO (EC2 fails) | NO | NA |
| R33 | 38119ff (2025-12-13) | "If a PR addresses an issue, reference both: `([#123](...issues/123), [#456](...pull/456) by [@user](...))` or just the PR if the issue context is clear from the description" | NO (EC2 fails) | NO | YES |
| R34 | 82dceb2 (2025-12-15) | "NEVER run: `npm run dev`, `npm run build`, `npm test`" | NO (EC1 fails) | NO | YES |
| R35 | 82dceb2 (2025-12-15) | "Only run specific tests if user instructs: `npm test -- test/specific.test.ts`" | NO (EC2 fails) | NO | YES |
| R36 | 1a944f5 (2025-12-18) | "NEVER remove or downgrade code to fix type errors from outdated dependencies; upgrade the dependency instead" | YES (both hold) | YES | NA |
| R37 | 1a944f5 (2025-12-18) | "Always ask before removing functionality or code that appears to be intentional" | YES (both hold) | NO | NA |
| R38 | bab5cdd (2025-12-19) | "Location: `packages/coding-agent/CHANGELOG.md`, `packages/ai/CHANGELOG.md`, `packages/tui/CHANGELOG.md`, pick the one relevant to the changes or ask user." | NO (EC2 fails) | NO | YES |
| R39 | ba11622 (2025-12-26) | "**CTRICIAL**: NEVER use sed/cat to read a file or a range of a file. Always use the read tool (use offset + limit for ranged reads)." | NO (EC2 fails) | NO | YES |
| R40 | 78aa417 (2025-12-28) | "Use these sections under `## [Unreleased]`:" | NO (EC2 fails) | NO | NA |
| R41 | 78aa417 (2025-12-28) | "1. **Update CHANGELOGs**: Ensure all changes since last release are documented in the `[Unreleased]` section of each affected package's CHANGELOG.md" | NO (EC2 fails) | NO | YES |
| R42 | 78aa417 (2025-12-28) | "2. **Run release script**:" | YES (both hold) | NO | NA |
| R43 | a3772d2 (2026-01-02) | "You MUST read every file you modify in full before editing." | YES (both hold) | NO | YES |
| R44 | c6f4964 (2026-01-03) | "Before adding entries, read the full `[Unreleased]` section to see which subsections already exist" | YES (both hold) | YES | NA |
| R45 | c6f4964 (2026-01-03) | "Append to existing subsections (e.g., `### Fixed`), do not create duplicates" | NO (EC2 fails) | NO | NA |
| R46 | 91cca23 (2026-01-05) | "After code changes (not documentation changes): `npm run check` (get full output, no tail)" | YES (both hold) | NO | NA |
| R47 | dbd82df (2026-01-09) | "Analyze PRs without pulling locally first" | YES (both hold) | NO | YES |
| R48 | dbd82df (2026-01-09) | "If the user approves: create a feature branch, rebase on main, apply adjustments, commit, merge into main, push, close PR, and leave a comment in the user's tone" | NO (EC2 fails) | NO | NA |
| R49 | dbd82df (2026-01-09) | "Do not open a new PR for changelog-only adjustments unless explicitly requested" | NO (EC1 fails) | NO | NA |
| R50 | fd26847 (2026-01-13) | "Add API identifier to `Api` type union (e.g., `"bedrock-converse-stream"`)" | NO (EC2 fails) | NO | NA |
| R51 | fd26847 (2026-01-13) | "Create options interface extending `StreamOptions`" | NO (EC2 fails) | NO | NA |
| R52 | fd26847 (2026-01-13) | "Add mapping to `ApiOptionsMap`" | NO (EC2 fails) | NO | NA |
| R53 | fd26847 (2026-01-13) | "Add provider name to `KnownProvider` type union" | NO (EC2 fails) | NO | NA |
| R54 | fd26847 (2026-01-13) | "`stream<Provider>()` function returning `AssistantMessageEventStream`" | NO (EC2 fails) | NO | NA |
| R55 | fd26847 (2026-01-13) | "Message/tool conversion functions" | NO (EC2 fails) | NO | NA |
| R56 | fd26847 (2026-01-13) | "Response parsing emitting standardized events (`text`, `tool_call`, `thinking`, `usage`, `stop`)" | NO (EC2 fails) | NO | NA |
| R57 | fd26847 (2026-01-13) | "Import provider's stream function and options type" | NO (EC2 fails) | NO | YES (cost alone) |
| R58 | fd26847 (2026-01-13) | "Add credential detection in `getEnvApiKey()`" | NO (EC2 fails) | NO | NA |
| R59 | fd26847 (2026-01-13) | "Add case in `mapOptionsForApi()` for `SimpleStreamOptions` mapping" | NO (EC2 fails) | NO | YES (cost alone) |
| R60 | fd26847 (2026-01-13) | "Add provider to `streamFunctions` map" | NO (EC2 fails) | NO | YES (cost alone) |
| R61 | fd26847 (2026-01-13) | "Add logic to fetch/parse models from provider source" | NO (EC2 fails) | NO | NA |
| R62 | fd26847 (2026-01-13) | "Map to standardized `Model` interface" | NO (EC2 fails) | NO | NA |
| R63 | fd26847 (2026-01-13) | "Add provider to: `stream.test.ts`, `tokens.test.ts`, `abort.test.ts`, `empty.test.ts`, `context-overflow.test.ts`, `image-limits.test.ts`, `unicode-surrogate.test.ts`, `tool-call-without-result.test.ts`, `image-tool-result.test.ts`, `total-tokens.test.ts`" | NO (EC2 fails) | NO | YES |
| R64 | fd26847 (2026-01-13) | "For non-standard auth, create utility (e.g., `bedrock-utils.ts`) with credential detection." | NO (EC2 fails) | NO | NA |
| R65 | fd26847 (2026-01-13) | "`src/core/model-resolver.ts`: Add default model ID to `DEFAULT_MODELS`" | NO (EC2 fails) | NO | NA |
| R66 | fd26847 (2026-01-13) | "`src/cli/args.ts`: Add env var documentation" | NO (EC2 fails) | NO | NA |
| R67 | fd26847 (2026-01-13) | "`README.md`: Add provider setup instructions" | NO (EC2 fails) | NO | NA |
| R68 | fd26847 (2026-01-13) | "`packages/ai/README.md`: Add to providers table, document options/auth, add env vars" | NO (EC2 fails) | NO | NA |
| R69 | fd26847 (2026-01-13) | "`packages/ai/CHANGELOG.md`: Add entry under `## [Unreleased]`" | NO (EC2 fails) | NO | NA |
| R70 | d30f646 (2026-01-16) | "See pi-tmux-test skill if you need to test pi interactive mode" | YES (both hold) | YES | YES |
| R71 | 5c59cae (2026-01-16) | "**ONLY commit files YOU changed in THIS session**" | NO (EC2 fails) | NO | YES |
| R72 | 5c59cae (2026-01-16) | "NEVER use `git add -A` or `git add .` - these sweep up changes from other agents" | NO (EC1 fails) | YES | NA |
| R73 | 5c59cae (2026-01-16) | "ALWAYS use `git add <specific-file-paths>` listing only files you modified" | NO (EC2 fails) | NO | NA |
| R74 | 5c59cae (2026-01-16) | "Before committing, run `git status` and verify you are only staging YOUR files" | NO (EC2 fails) | NO | NA |
| R75 | 5c59cae (2026-01-16) | "Track which files you created/modified/deleted during the session" | YES (both hold) | NO | YES |
| R76 | 5c59cae (2026-01-16) | "`git reset --hard` - destroys uncommitted changes" | NO (EC1 fails) | YES | NA |
| R77 | 5c59cae (2026-01-16) | "`git checkout .` - destroys uncommitted changes" | NO (EC1 fails) | YES | NA |
| R78 | 5c59cae (2026-01-16) | "`git clean -fd` - deletes untracked files" | NO (EC1 fails) | YES | NA |
| R79 | 5c59cae (2026-01-16) | "`git stash` - stashes ALL changes including other agents' work" | NO (EC1 fails) | YES | NA |
| R80 | 5c59cae (2026-01-16) | "git pull --rebase && git push" | YES (both hold) | NO | YES |
| R81 | 5c59cae (2026-01-16) | "Resolve conflicts in YOUR files only" | NO (EC2 fails) | NO | NA |
| R82 | 5c59cae (2026-01-16) | "If conflict is in a file you didn't modify, abort and ask the user" | YES (both hold) | NO | NA |
| R83 | 5c59cae (2026-01-16) | "NEVER force push" | NO (EC1 fails) | NO | NA |
| R84 | c8db8e6 (2026-01-19) | "For `cross-provider-handoff.test.ts`, add at least one provider/model pair. If the provider exposes multiple model families (for example GPT and Claude), add at least one pair per family." | YES (both hold) | NO | NA |
| R85 | 62209c4 (2026-01-25) | "tmux new-session -d -s pi-test -x 80 -y 24" | NO (EC2 fails) | NO | NA |
| R86 | b1b0fd8 (2026-01-26) | "Never hardcode key checks with, eg. `matchesKey(keyData, "ctrl+x")`. All keybindings must be configurable. Add default to matching object (`DEFAULT_EDITOR_KEYBINDINGS` or `DEFAULT_APP_KEYBINDINGS`)" | NO (EC2 fails) | NO | NA |
| R87 | 098f396 (2026-01-30) | "When writing tests, run them, identify issues in either the test or implementation, and iterate until fixed." | NO (EC2 fails) | NO | NA |
| R88 | d0679dc (2026-02-04) | "Run tests from the package root, not the repo root." | NO (EC2 fails) | NO | NA |
| R89 | 62385e2 (2026-02-05) | "`git commit --no-verify` - bypasses required checks and is never allowed" | NO (EC1 fails) | YES | NA |
| R90 | 8e15741 (2026-03-04) | "Write the full comment to a temp file and use `gh issue comment --body-file` or `gh pr comment --body-file`" | YES (both hold) | NO | NA |
| R91 | 8e15741 (2026-03-04) | "Never pass multi-line markdown directly via `--body` in shell commands" | NO (EC1 fails) | NO | NA |
| R92 | 8e15741 (2026-03-04) | "Preview the exact comment text before posting" | YES (both hold) | NO | YES |
| R93 | 8e15741 (2026-03-04) | "Post exactly one final comment unless the user explicitly asks for multiple comments" | NO (EC2 fails) | NO | YES |
| R94 | 8e15741 (2026-03-04) | "If a comment is malformed, delete it immediately, then post one corrected comment" | NO (EC2 fails) | NO | YES |
| R95 | 8e15741 (2026-03-04) | "Keep comments concise, technical, and in the user's tone" | NO (EC2 fails) | NO | NA |
| R96 | 8f97389 (2026-03-14) | "If the user says `enable OSS weekend mode until X`, run `node scripts/oss-weekend.mjs --mode=close --end-date=YYYY-MM-DD --git` with the requested end date" | NO (EC2 fails) | NO | NA |
| R97 | 8f97389 (2026-03-14) | "If the user says `end OSS weekend mode`, run `node scripts/oss-weekend.mjs --mode=open --git`" | NO (EC2 fails) | NO | NA |
| R98 | a7559f0 (2026-03-17) | "`streamSimple<Provider>()` for `SimpleStreamOptions` mapping" | YES (both hold) | YES | NA |
| R99 | a7559f0 (2026-03-17) | "Provider-specific options interface" | YES (both hold) | NO | NA |
| R100 | a7559f0 (2026-03-17) | "Add a package subpath export in `packages/ai/package.json` pointing at `./dist/providers/<provider>.js`" | NO (EC2 fails) | NO | NA |
| R101 | a7559f0 (2026-03-17) | "Add `export type` re-exports in `packages/ai/src/index.ts` for provider option types that should remain available from the root entry" | NO (EC2 fails) | YES | NA |
| R102 | a7559f0 (2026-03-17) | "Register the provider in `packages/ai/src/providers/register-builtins.ts` via lazy loader wrappers, do not statically import provider implementation modules there" | NO (EC2 fails) | NO | NA |
| R103 | 7a786d8 (2026-03-27) | "Do not preserve backward compatibility unless the user explicitly asks for it" | NO (EC2 fails) | NO | NA |
| R104 | fa890e3 (2026-03-29) | "If the user instructions conflict with rules set out here, ask for confirmation that they want to override the rules. Only then execute their instructions." | NO (EC2 fails) | NO | NA |
| R105 | 957f21c (2026-04-01) | "For `packages/coding-agent/test/suite/`, use `test/suite/harness.ts` plus the faux provider. Do not use real provider APIs, real API keys, or paid tokens." | NO (EC2 fails) | NO | NA |
| R106 | 957f21c (2026-04-01) | "Put issue-specific regressions under `packages/coding-agent/test/suite/regressions/` and name them `<issue-number>-<short-slug>.test.ts`." | NO (EC2 fails) | NO | YES |
| R107 | 2926f7e (2026-04-24) | "It is always fine to include `packages/ai/src/models.generated.ts` in a commit alongside the actual files you want to commit" | NO (EC2 fails) | NO | YES |
| R108 | 1e33492 (2026-04-24) | "`src/modes/interactive/interactive-mode.ts`: Add API-key login display name to `API_KEY_LOGIN_PROVIDERS` so `/login` shows the provider for built-in API-key auth." | YES (both hold) | YES | NA |
| R109 | 1e33492 (2026-04-24) | "`docs/providers.md`: Add setup instructions, env var, and `auth.json` key" | YES (both hold) | NO | NA |
| R110 | 1e33492 (2026-04-24) | "Add the provider to the broader provider matrix where applicable: `tokens.test.ts`, `abort.test.ts`, `empty.test.ts`, `context-overflow.test.ts`, `image-limits.test.ts`, `unicode-surrogate.test.ts`, `tool-call-without-result.test.ts`, `image-tool-result.test.ts`, `total-tokens.test.ts`, `cross-provider-handoff.test.ts`." | YES (both hold) | NO | YES |
| R111 | c0e0469 (2026-05-02) | "NEVER modify `packages/ai/src/models.generated.ts` directly. Update `packages/ai/scripts/generate-models.ts` instead." | YES (both hold) | NO | NA |
| R112 | 9fcf924 (2026-05-14) | "Single-line helper functions with a single call site are forbidden; inline them instead." | NO (EC2 fails) | NO | NA |
| R113 | 4f40f62 (2026-05-16) | "When the user asks a question, answer it first before making edits or running implementation commands." | YES (both hold) | NO | NA |
| R114 | 6a21a52 (2026-05-18) | "For ad-hoc scripts, write the script to a temporary file (for example under `/tmp`) using `write`, run that file, edit it if needed, and remove it when it is no longer needed. Do not embed multi-line scripts directly in `bash` commands." | YES (both hold) | NO | NA |
| R115 | 06c6c32 (2026-05-19) | "In core source packages (`packages/ai/src`, `packages/agent/src`, `packages/coding-agent/src`), use only erasable TypeScript syntax compatible with Node strip-only mode. Do not use constructor parameter properties, `enum`, `namespace`/`module`, `import =`, `export =`, or other TypeScript constructs that require JavaScript emit. Use explicit fields and constructor assignments instead of parameter properties." | NO (EC2 fails) | YES | NA |
| R116 | fec3871 (2026-05-20) | "2. **Soft gate: local release smoke test**: Before running the real release script, build an unpublished local release and manually smoke test it from outside the repository so it cannot accidentally resolve workspace files:" | YES (both hold) | YES | NA |
| R117 | b8326ca (2026-05-20) | "npm publishing requires the maintainer's npm WebAuthn/security-key 2FA and cannot be completed by an agent alone. If the release script stops at `npm publish` with an npm browser authentication URL, the maintainer must run or approve `npm run publish` locally. Do not rerun the version bump." | NO (EC2 fails) | YES | NA |
| R118 | b8326ca (2026-05-20) | "4. **After publish succeeds, finish release bookkeeping**:" | YES (both hold) | NO | NO (verified migration) |
| R119 | 385a11b (2026-05-20) | "Treat npm dependency and lockfile changes as reviewed code changes. Direct external dependencies must stay pinned to exact versions." | NO (EC2 fails) | NO | NA |
| R120 | 385a11b (2026-05-20) | "Use `npm install --ignore-scripts` to hydrate/update `node_modules` locally. Use `npm ci --ignore-scripts` for clean installs/CI-style verification. Do not run lifecycle scripts unless the user explicitly asks." | NO (EC2 fails) | YES | NA |
| R121 | 385a11b (2026-05-20) | "If dependency metadata changes, run `npm install --package-lock-only --ignore-scripts` to update `package-lock.json` without installing or running scripts." | YES (both hold) | YES | NA |
| R122 | 385a11b (2026-05-20) | "If `packages/coding-agent/npm-shrinkwrap.json` needs regeneration, run `node scripts/generate-coding-agent-shrinkwrap.mjs`; verify with `node scripts/generate-coding-agent-shrinkwrap.mjs --check` or `npm run check`." | NO (EC2 fails) | NO | NA |
| R123 | 385a11b (2026-05-20) | "Pre-commit blocks accidental lockfile commits unless `PI_ALLOW_LOCKFILE_CHANGE=1` is set. Do not bypass it unless the user explicitly wants the lockfile change committed." | NO (EC2 fails) | YES | YES (cost alone) |
| R124 | 385a11b (2026-05-20) | "New dependencies with lifecycle scripts require review and an explicit allowlist entry in `scripts/generate-coding-agent-shrinkwrap.mjs`; do not add one silently." | YES (both hold) | NO | NA |
| R125 | 7426ce9 (2026-05-22) | "Technical prose only, be direct" | NO (EC2 fails) | NO | NA |
| R126 | 7426ce9 (2026-05-22) | "1. **Update CHANGELOGs**: ask the user whether they ran the `/cl` prompt on the latest commit on `main`. If not, they must run `/cl` first to audit and update each package's `[Unreleased]` section before releasing." | YES (both hold) | YES | NA |
| R127 | 7426ce9 (2026-05-22) | "Never run `npm run build` or `npm test` unless requested by the user." | NO (EC2 fails) | NO | NA |
| R128 | 7426ce9 (2026-05-22) | "Never run `npm run build` or `npm test` unless requested by the user." | NO (EC2 fails) | NO | NA |
| R129 | 7426ce9 (2026-05-22) | "Never run the full vitest suite directly: it includes e2e tests that activate when endpoint/auth env vars are present. For all non-e2e tests, run `./test.sh` from the repo root. Otherwise run specific tests from the package root: `node ../../node_modules/vitest/dist/cli.js --run test/specific.test.ts`." | NO (EC2 fails) | YES | NA |
| R130 | 7426ce9 (2026-05-22) | "End every AI-posted comment with the AI-generated disclaimer line specified by the originating prompt (e.g. `This comment is AI-generated by `/wr``)." | NO (EC2 fails) | NO | NA |
| R131 | 7426ce9 (2026-05-22) | "Do not pass a `timeout` to the bash tool for this call. If publish fails partway, stop and report to the user what happened (which package failed, the error output) along with possible solutions. Never rerun the version bump on your own." | YES (both hold) | NO | NA |
| R132 | c841a6c (2026-05-22) | "When responding to user feedback or an analysis, explicitly say whether you agree or disagree before saying what you changed." | YES (both hold) | NO | NA |
| R133 | 83a227a (2026-05-23) | "3. **Verify npm authentication**: run `npm whoami` before starting the release script. If it fails, stop and tell the user to run `npm login` manually first, then retry after they confirm `npm whoami` succeeds." | NO (EC2 fails) | NO | NO (verified migration) |
| R134 | e43f2c3 (2026-05-28) | "Do not run `gh pr checkout`, `git switch`, or otherwise move the worktree to the PR branch unless the user explicitly asks." | NO (EC2 fails) | NO | NA |
| R135 | e43f2c3 (2026-05-28) | "Use `gh pr view`, `gh pr diff`, `gh api`, and local `git show`/`git diff` against fetched refs to inspect PR metadata, commits, and patches without changing branches." | YES (both hold) | YES | NA |
| R136 | e43f2c3 (2026-05-28) | "If you need PR file contents, fetch/read them into temporary files or use `git show <ref>:<path>` without switching branches." | YES (both hold) | NO | NA |
| R137 | 458a7bc (2026-05-28) | "Never modify `packages/ai/src/models.generated.ts` directly; update `packages/ai/scripts/generate-models.ts` instead, then regenerate. Including the resulting `models.generated.ts` diff is always OK, even if regeneration includes unrelated upstream model metadata changes." | YES (both hold) | NO | NA |
| R138 | ae50dec (2026-05-28) | "Do not rerun the release script after a tag was pushed." | NO (EC1 fails) | NO | NA |
| R139 | ae50dec (2026-05-28) | "5. **If CI publish fails**: inspect the failed `publish-npm` job. The publish helper is idempotent and skips package versions already present on npm, so rerun the tag workflow after fixing CI or transient npm issues. Do not rerun `npm run release:patch` or `npm run release:minor` for the same version." | NO (EC2 fails) | YES | NA |
| R140 | 36515a3 (2026-05-30) | "Use `npm_config_min_release_age=0` only for the release command. The repo's normal npm age gate can otherwise block the release lockfile refresh when the current workspace package version was published recently. Review any lockfile or shrinkwrap diffs the release creates before push." | NO (EC2 fails) | YES | NA |
| R141 | e4d6f45 (2026-06-03) | "Message format: `{feat,fix,docs}[(ai,tui,agent,coding-agent)]: <commit message> (optionally multiple lines)`. Message is informative and concise." | NO (EC2 fails) | NO | NA |
| R142 | 221a842 (2026-08-04) | "When updating `undici`, you MUST read its changelog/release notes for the target version and evaluate whether any changes may affect functionality before applying the update." | NO (EC2 fails) | NO | NA |
| R143 | 4fbdc63 (2026-08-07) | "Use concise, clear, simple language. Define unavoidable jargon before using it." | NO (EC2 fails) | NO | NA |
| R144 | 4fbdc63 (2026-08-07) | "Explain non-trivial designs and problems as: problem, concrete example or short trace, then solution. State why the solution is necessary and distinguish it from optional complexity." | NO (EC2 fails) | NO | NA |
| R145 | 4fbdc63 (2026-08-07) | "Prefer concrete behavior and small illustrations over abstract summaries, dense terminology, or unexplained lists of changes." | NO (EC2 fails) | NO | NA |
| R146 | c365522 (2026-08-14) | "Do not create changelog entries when working on a branch other than `main` or pull request" | NO (EC1 fails) | NO | NA |
| R147 | e54d45d (2026-08-28) | "When regressions tests for fixing a github issue, add a comment with the github issue number next to the test." | YES (both hold) | NO | NA |
| R148 | 25cc5c7 (2026-09-22) | "In `packages/coding-agent`, resolve package assets through helpers in `src/config.ts`. Do not use `__dirname` directly; the helpers account for source checkouts, npm installations, and standalone binaries." | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: not stated; the subject says the rules prevent modification  | 4432fc9 (2025-12-02) | acting: kept by the human | Scope limit | Not stated (inferred) | Relationship | Partly | — |
| E2: not stated; the added read-first and no-duplicate rules sugg | c6f4964 (2026-01-03) | checking: held by the agent | Verification gate | Not stated (inferred) | Relationship | No | — |
| E3: not stated; requiring all check output to be fixed suggests  | ef7c52f (2026-01-08) | checking: gated (automatic: npm run check) | Verification gate (standard) | Not stated (inferred) | Relationship | No | — |
| E4: The commit title states that the Vitest-via-tsx test command | 961d3aa (2026-02-06) | checking: held by the agent | Promise | Competence (instructions) | Relationship | Title only | — |
| E5: not stated as an incident; the message says the rules preven | 5c59cae (2026-01-16) | acting: held by the agent | Scope limit | Not stated (inferred) | Relationship | Partly | fleet |
| E6: not stated; the new prohibition implies a risk that an agent | 62385e2 (2026-02-05) | acting: kept by the human | Scope limit | Not stated (inferred) | Relationship | No | — |
| E7: The message says the prior npx tsx test command was stale an | 7426ce9 (2026-05-22) | checking: held by the agent | Scope limit | Competence (instructions) | Relationship | Partly | — |
| E8: not stated; the new pre-release smoke test implies a risk of | fec3871 (2026-05-20) | checking: gated (automatic: local release smoke test; risk acceptance: user) | Verification gate | Not stated (inferred) | Relationship | No | — |
| E9: not stated as an incident; the rule states that npm WebAuthn | b8326ca (2026-05-20) | acting: gated (approval: maintainer) | Tempering | Not stated (inferred) | Relationship | Partly | — |
| E10: The commit message says the prior TUI runner guidance needed | 79f72fc (2026-08-07) | checking: held by the agent | Promise | Competence (instructions) | Relationship | Title only | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 9544a8e (2025-08-09) | 1 | 0 |
| R2 | Revision | 51f5448 (2025-10-01) | 4 | 53 |
| R3 | None (censored) | afec8ca (2026-10-05) | 103 | 421 |
| R4 | None (censored) | afec8ca (2026-10-05) | 103 | 421 |
| R5 | Revision | ca0a86b (2025-11-27) | 11 | 95 |
| R6 | Reversion | 48df1ff (2025-11-27) | 10 | 57 |
| R7 | Reversion | b141e1f (2026-05-20) | 76 | 231 |
| R8 | None (censored) | afec8ca (2026-10-05) | 98 | 325 |
| R9 | None (censored) | afec8ca (2026-10-05) | 97 | 325 |
| R10 | Revision | c53b22d (2025-12-25) | 22 | 35 |
| R11 | Reversion | 48df1ff (2025-11-27) | 4 | 3 |
| R12 | Reversion | 48df1ff (2025-11-27) | 4 | 3 |
| R13 | Reversion | d30f646 (2026-01-16) | 36 | 53 |
| R14 | Reversion | 7426ce9 (2026-05-22) | 72 | 176 |
| R15 | Reversion | 66517b7 (2025-11-29) | 1 | 2 |
| R16 | Revision | 0f98dec (2025-12-28) | 20 | 31 |
| R17 | Reversion | 79df7c3 (2026-04-15) | 53 | 137 |
| R18 | None (censored) | afec8ca (2026-10-05) | 88 | 308 |
| R19 | None (censored) | afec8ca (2026-10-05) | 88 | 308 |
| R20 | None (censored) | afec8ca (2026-10-05) | 87 | 307 |
| R21 | None (censored) | afec8ca (2026-10-05) | 87 | 307 |
| R22 | Reversion | 7426ce9 (2026-05-22) | 68 | 171 |
| R23 | None (censored) | afec8ca (2026-10-05) | 86 | 307 |
| R24 | None (censored) | afec8ca (2026-10-05) | 86 | 307 |
| R25 | Revision | ddf0972 (2025-12-05) | 2 | 3 |
| R26 | Revision | 2b197c7 (2026-02-03) | 36 | 63 |
| R27 | Revision | 78aa417 (2025-12-28) | 15 | 23 |
| R28 | Revision | 78aa417 (2025-12-28) | 15 | 23 |
| R29 | Revision | 78aa417 (2025-12-28) | 15 | 23 |
| R30 | Revision | c08801e (2026-01-16) | 24 | 38 |
| R31 | Revision | 78aa417 (2025-12-28) | 10 | 15 |
| R32 | Revision | 78aa417 (2025-12-28) | 10 | 15 |
| R33 | Reversion | 78aa417 (2025-12-28) | 10 | 15 |
| R34 | Reversion | 7426ce9 (2026-05-22) | 59 | 158 |
| R35 | Revision | b050c58 (2026-02-06) | 32 | 53 |
| R36 | None (censored) | afec8ca (2026-10-05) | 76 | 291 |
| R37 | None (censored) | afec8ca (2026-10-05) | 76 | 291 |
| R38 | Reversion | 78aa417 (2025-12-28) | 5 | 9 |
| R39 | Reversion | 79df7c3 (2026-04-15) | 35 | 110 |
| R40 | None (censored) | afec8ca (2026-10-05) | 69 | 281 |
| R41 | Revision | 7426ce9 (2026-05-22) | 50 | 145 |
| R42 | Revision | cf922b0 (2026-01-10) | 8 | 13 |
| R43 | Reversion | 79df7c3 (2026-04-15) | 31 | 103 |
| R44 | None (censored) | afec8ca (2026-10-05) | 66 | 275 |
| R45 | None (censored) | afec8ca (2026-10-05) | 66 | 275 |
| R46 | Revision | ef7c52f (2026-01-08) | 1 | 3 |
| R47 | Reversion | 7426ce9 (2026-05-22) | 44 | 133 |
| R48 | Revision | 498958a (2026-01-09) | 1 | 0 |
| R49 | Revision | 498958a (2026-01-09) | 1 | 0 |
| R50 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R51 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R52 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R53 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R54 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R55 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R56 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R57 | Revision | a7559f0 (2026-03-17) | 18 | 63 |
| R58 | Revision | a7559f0 (2026-03-17) | 18 | 63 |
| R59 | Revision | a7559f0 (2026-03-17) | 18 | 63 |
| R60 | Revision | a7559f0 (2026-03-17) | 18 | 63 |
| R61 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R62 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R63 | Revision | c8db8e6 (2026-01-19) | 4 | 6 |
| R64 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R65 | Revision | 1e33492 (2026-04-24) | 25 | 101 |
| R66 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R67 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R68 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R69 | Relocated | 7426ce9 (2026-05-22) | 40 | 129 |
| R70 | Reversion | 0faba29 (2026-01-25) | 3 | 9 |
| R71 | Reversion | 2926f7e (2026-04-24) | 21 | 98 |
| R72 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R73 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R74 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R75 | Reversion | 7426ce9 (2026-05-22) | 37 | 126 |
| R76 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R77 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R78 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R79 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R80 | Reversion | 7426ce9 (2026-05-22) | 37 | 126 |
| R81 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R82 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R83 | None (censored) | afec8ca (2026-10-05) | 56 | 262 |
| R84 | Relocated | 7426ce9 (2026-05-22) | 36 | 123 |
| R85 | Revision | 7426ce9 (2026-05-22) | 34 | 117 |
| R86 | None (censored) | afec8ca (2026-10-05) | 52 | 252 |
| R87 | Revision | 700bcf3 (2026-03-15) | 9 | 44 |
| R88 | None (censored) | afec8ca (2026-10-05) | 48 | 243 |
| R89 | None (censored) | afec8ca (2026-10-05) | 47 | 242 |
| R90 | None (censored) | afec8ca (2026-10-05) | 44 | 215 |
| R91 | None (censored) | afec8ca (2026-10-05) | 44 | 215 |
| R92 | Reversion | 7426ce9 (2026-05-22) | 25 | 79 |
| R93 | Revision | 7426ce9 (2026-05-22) | 25 | 79 |
| R94 | Reversion | 7426ce9 (2026-05-22) | 25 | 79 |
| R95 | None (censored) | afec8ca (2026-10-05) | 44 | 215 |
| R96 | Revision | d62d221 (2026-04-14) | 6 | 31 |
| R97 | Revision | d62d221 (2026-04-14) | 6 | 31 |
| R98 | Relocated | 7426ce9 (2026-05-22) | 22 | 66 |
| R99 | Relocated | 7426ce9 (2026-05-22) | 22 | 66 |
| R100 | Relocated | 7426ce9 (2026-05-22) | 22 | 66 |
| R101 | Relocated | 7426ce9 (2026-05-22) | 22 | 66 |
| R102 | Relocated | 7426ce9 (2026-05-22) | 22 | 66 |
| R103 | None (censored) | afec8ca (2026-10-05) | 40 | 192 |
| R104 | None (censored) | afec8ca (2026-10-05) | 39 | 190 |
| R105 | None (censored) | afec8ca (2026-10-05) | 38 | 187 |
| R106 | Revision | e54d45d (2026-08-28) | 34 | 149 |
| R107 | Revision | 458a7bc (2026-05-28) | 22 | 34 |
| R108 | Revision | cf5ec23 (2026-04-30) | 1 | 6 |
| R109 | Relocated | 7426ce9 (2026-05-22) | 15 | 28 |
| R110 | Reversion | 7adb8e7 (2026-05-08) | 5 | 14 |
| R111 | Revision | 458a7bc (2026-05-28) | 18 | 26 |
| R112 | None (censored) | afec8ca (2026-10-05) | 28 | 144 |
| R113 | None (censored) | afec8ca (2026-10-05) | 27 | 142 |
| R114 | None (censored) | afec8ca (2026-10-05) | 26 | 140 |
| R115 | Revision | b141e1f (2026-05-20) | 1 | 1 |
| R116 | Revision | beefa6a (2026-05-20) | 1 | 0 |
| R117 | Revision | 7426ce9 (2026-05-22) | 2 | 2 |
| R118 | Revision | ae50dec (2026-05-28) | 9 | 8 |
| R119 | None (censored) | afec8ca (2026-10-05) | 20 | 138 |
| R120 | None (censored) | afec8ca (2026-10-05) | 20 | 138 |
| R121 | None (censored) | afec8ca (2026-10-05) | 20 | 138 |
| R122 | None (censored) | afec8ca (2026-10-05) | 20 | 138 |
| R123 | Revision | 36515a3 (2026-05-30) | 9 | 10 |
| R124 | None (censored) | afec8ca (2026-10-05) | 20 | 138 |
| R125 | None (censored) | afec8ca (2026-10-05) | 19 | 136 |
| R126 | Relocated | be26e32 (2026-09-09) | 17 | 110 |
| R127 | None (censored) | afec8ca (2026-10-05) | 19 | 136 |
| R128 | None (censored) | afec8ca (2026-10-05) | 19 | 136 |
| R129 | Revision | 79f72fc (2026-08-07) | 12 | 77 |
| R130 | None (censored) | afec8ca (2026-10-05) | 19 | 136 |
| R131 | Revision | 89ba72c (2026-05-23) | 4 | 1 |
| R132 | None (censored) | afec8ca (2026-10-05) | 18 | 136 |
| R133 | Revision | ae50dec (2026-05-28) | 4 | 5 |
| R134 | None (censored) | afec8ca (2026-10-05) | 14 | 130 |
| R135 | None (censored) | afec8ca (2026-10-05) | 14 | 130 |
| R136 | None (censored) | afec8ca (2026-10-05) | 14 | 130 |
| R137 | None (censored) | afec8ca (2026-10-05) | 13 | 130 |
| R138 | Relocated | be26e32 (2026-09-09) | 10 | 104 |
| R139 | Revision | 7d046bc (2026-08-06) | 4 | 70 |
| R140 | Relocated | be26e32 (2026-09-09) | 9 | 102 |
| R141 | None (censored) | afec8ca (2026-10-05) | 10 | 124 |
| R142 | None (censored) | afec8ca (2026-10-05) | 9 | 62 |
| R143 | None (censored) | afec8ca (2026-10-05) | 6 | 59 |
| R144 | None (censored) | afec8ca (2026-10-05) | 6 | 59 |
| R145 | None (censored) | afec8ca (2026-10-05) | 6 | 59 |
| R146 | None (censored) | afec8ca (2026-10-05) | 5 | 52 |
| R147 | None (censored) | afec8ca (2026-10-05) | 4 | 38 |
| R148 | None (censored) | afec8ca (2026-10-05) | 1 | 13 |
