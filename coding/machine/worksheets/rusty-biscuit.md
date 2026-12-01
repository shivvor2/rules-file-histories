# Machine worksheet — yankeeinlondon/rusty-biscuit/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 1481c08 (2025-12-30) | "**Prefer using these local skills** as they contain project-specific research and are optimized for this codebase." | YES (both hold) | YES | YES |
| R2 | 1481c08 (2025-12-30) | "1. **Skill Usage**: Always use the `rig` skill when working with LLM interactions. Evaluate which links to follow within the skill's `SKILL.md` entry point." | YES (both hold) | NO | YES |
| R3 | 1481c08 (2025-12-30) | "   - Working in `tui/`? Use the `ratatui` skill" | YES (both hold) | NO | YES |
| R4 | 1481c08 (2025-12-30) | "   - Working in CLI modules (`research/cli`, etc.)? Use the `clap` skill" | YES (both hold) | NO | YES |
| R5 | 1481c08 (2025-12-30) | "   - Check `docs/dependencies.md` first (primary source)" | YES (both hold) | NO | YES |
| R6 | 1481c08 (2025-12-30) | "   - If missing, check `Cargo.toml` files" | YES (both hold) | NO | YES |
| R7 | 1481c08 (2025-12-30) | "   - Prefer existing dependencies over adding new ones with overlapping functionality" | NO (EC2 fails) | NO | YES |
| R8 | 1481c08 (2025-12-30) | "4. **Report Skills Used**: At the start of work, explicitly state which skills you'll use to answer the request" | YES (both hold) | NO | YES |
| R9 | 1481c08 (2025-12-30) | "- Avoid explicit # Heading (H1) inside /// unless intentionally titling the item" | NO (EC1 fails) | YES | NA |
| R10 | 1481c08 (2025-12-30) | "- Use ## Heading (H2) for primary sections" | NO (EC2 fails) | NO | NA |
| R11 | 1481c08 (2025-12-30) | "- Use ### Heading (H3) only for subsections" | NO (EC2 fails) | NO | YES (cost alone) |
| R12 | 1481c08 (2025-12-30) | "- Recommended section order" | NO (EC2 fails) | NO | NA |
| R13 | 1481c08 (2025-12-30) | "- **Libraries emit, applications configure**: Libraries (`research-lib`, `shared`) only emit events/spans, never install subscribers" | NO (EC2 fails) | NO | NA |
| R14 | 1481c08 (2025-12-30) | "- **Structured fields over messages**: Use machine-readable fields for filtering (e.g., `tool.name`, `tool.duration_ms`)" | NO (EC2 fails) | YES | YES |
| R15 | 1481c08 (2025-12-30) | "- **Spans for context**: Group related events and measure durations with `#[instrument]`" | NO (EC2 fails) | YES | YES |
| R16 | 1481c08 (2025-12-30) | "**Security**: Always skip sensitive data: `#[tracing::instrument(skip(api_key))]`" | NO (EC2 fails) | YES | YES |
| R17 | 1481c08 (2025-12-30) | "**Testing**: Use `tracing-test` crate with `#[traced_test]` attribute for assertions" | NO (EC2 fails) | YES | YES |
| R18 | 1481c08 (2025-12-30) | "- No `unwrap()` or `expect()` in production code paths (only in tests)" | NO (EC1 fails) | NO | YES (cost alone) |
| R19 | 1481c08 (2025-12-30) | "- All public functions return `Result` types" | NO (EC2 fails) | NO | YES |
| R20 | 1481c08 (2025-12-30) | "- The `codegen` module uses AST manipulation (never regex on code)" | NO (EC2 fails) | NO | NA |
| R21 | 1481c08 (2025-12-30) | "- Always validate injection points before modification" | YES (both hold) | NO | YES |
| R22 | 1481c08 (2025-12-30) | "- Use `syn` for parsing, `prettyplease` for formatting" | NO (EC2 fails) | NO | YES |
| R23 | 1481c08 (2025-12-30) | "- Library code uses `thiserror` for error types" | NO (EC2 fails) | NO | YES |
| R24 | 1481c08 (2025-12-30) | "- Environment variable tests use `#[serial_test::serial]` to prevent race conditions" | YES (both hold) | YES | YES |
| R25 | 4c2eaac (2026-01-14) | "> Note: each package should have a `justfile` to provide common devops operations like build, lint, install, etc." | NO (EC2 fails) | YES | YES |
| R26 | 4c2eaac (2026-01-14) | "Always use the `rust` skill." | YES (both hold) | NO | YES |
| R27 | 627027e (2026-01-20) | "1. Every language with type constructs must have type distinction tests" | YES (both hold) | NO | YES |
| R28 | 627027e (2026-01-20) | "2. All typed languages need `types.*` fixture files exercising their type system" | YES (both hold) | NO | YES |
| R29 | 627027e (2026-01-20) | "3. Bug fixes require regression tests that would fail without the fix" | NO (EC2 fails) | NO | YES |
| R30 | 627027e (2026-01-20) | "4. Run `cargo test -p tree-hugger-lib` to verify all language tests pass" | NO (EC2 fails) | YES | YES |
| R31 | 4c02715 (2026-01-23) | "When defining endpoints, choose the correct `ApiResponse`:" | NO (EC2 fails) | NO | NO (verified migration) |
| R32 | 4c02715 (2026-01-23) | "When multiple APIs share one definitions module (e.g., Ollama), you MUST set `module_path`:" | NO (EC2 fails) | NO | YES |
| R33 | 4c02715 (2026-01-23) | "1. Run `cargo test -p schematic-gen`" | YES (both hold) | YES | YES |
| R34 | 4c02715 (2026-01-23) | "2. Run `just -f schematic/justfile generate`" | YES (both hold) | YES | YES |
| R35 | 4c02715 (2026-01-23) | "3. Run `cargo check -p schematic-schema`" | YES (both hold) | YES | YES |
| R36 | 4c02715 (2026-01-23) | "4. **Manually verify** correct methods generated: `grep "request_bytes" schematic/schema/src/*.rs`" | NO (EC2 fails) | YES | NO (verified migration) |
| R37 | 627f511 (2026-01-29) | "- **Libraries emit, applications configure**: Libraries (`research-lib`) only emit events/spans, never install subscribers" | YES (both hold) | NO | YES |
| R38 | efd3d2a (2026-01-30) | "   - Working in `darkmatter/`? Use the `darkmatter` skill" | YES (both hold) | NO | YES |
| R39 | efd3d2a (2026-01-30) | "   - Working in `biscuit-terminal/`? Use the `biscuit-terminal` skill" | YES (both hold) | NO | YES |
| R40 | 9750056 (2026-01-30) | "   - Working in `playa/` or `so-you-say/`? Use the `playa` skill" | YES (both hold) | NO | YES |
| R41 | 9750056 (2026-01-30) | "   - Working in `sniff/`? Use the `sniff` skill" | YES (both hold) | NO | YES |
| R42 | 7b66fbc (2026-01-30) | "   - Working in `biscuit-speaks/` or `so-you-say/`? Use the `biscuit-speaks` skill" | YES (both hold) | NO | YES |
| R43 | 7b66fbc (2026-01-30) | "   - Working in `playa/`? Use the `playa` skill" | YES (both hold) | NO | YES |
| R44 | d84a235 (2026-01-30) | "   - Working in `research/`? Use the `research` skill" | YES (both hold) | NO | YES |
| R45 | 1ddbc5f (2026-01-31) | "   - Working in `so-you-say/`? Use the `so-you-say` skill" | YES (both hold) | NO | NA |
| R46 | 1ddbc5f (2026-01-31) | "   - Working in `biscuit-speaks/`? Use the `biscuit-speaks` skill" | YES (both hold) | NO | NA |
| R47 | 6389804 (2026-02-04) | "   - Working in `unchained-ai/`? Use the `unchained-ai` skill" | YES (both hold) | NO | YES |
| R48 | a6f5140 (2026-02-06) | "   - Working in `claudine/`? Use the `claudine` skill" | YES (both hold) | NO | YES |
| R49 | 2fd37b1 (2026-02-08) | "- **Base README** (package root): Functional goals, links to sub-module READMEs" | NO (EC2 fails) | NO | YES (cost alone) |
| R50 | 2fd37b1 (2026-02-08) | "- **Sub-module READMEs** (lib/, cli/): Technical approach, key crates, lessons learned section" | NO (EC2 fails) | NO | YES (cost alone) |
| R51 | 2fd37b1 (2026-02-08) | "- **`docs/` folder**: `dependencies.md` plus research/design documents" | YES (both hold) | NO | YES (cost alone) |
| R52 | 2fd37b1 (2026-02-08) | "- READMEs when changing public APIs or behavior" | YES (both hold) | YES | YES |
| R53 | 2fd37b1 (2026-02-08) | "- `docs/dependencies.md` when adding or removing crates" | YES (both hold) | YES | NA |
| R54 | 2fd37b1 (2026-02-08) | "- Skill files (`.claude/skills/`) when changing patterns or architecture" | YES (both hold) | YES | YES |
| R55 | 2fd37b1 (2026-02-08) | "- This `CLAUDE.md` when changing workflows or project conventions" | YES (both hold) | YES | YES |
| R56 | 14bdd24 (2026-02-08) | "   - Working in `model-citizen/`? Use the `model-citizen` skill" | YES (both hold) | NO | YES |
| R57 | ab9850e (2026-02-09) | "   - Working in `homelab/`? Use the `homelab` skill" | YES (both hold) | NO | YES |
| R58 | 5a18c1d (2026-02-13) | "   - Working in `biscuit-speaks/`? Use the `biscuit-speaks` and `so-you-say` skills" | YES (both hold) | NO | YES |
| R59 | 47a6fd5 (2026-02-14) | "4. If response handling changed, **manually verify** generated methods: `grep -n "request_bytes\|request_text\|request_empty" schematic/schema/src/*.rs`" | NO (EC2 fails) | YES | NO (verified migration) |
| R60 | ff3652c (2026-02-23) | "You should also use `just` and these **just** commands whenever you need to run tests, lints, builds (unless there is an explicit reason to revert to just the underlying commands which the runner uses)." | YES (both hold) | NO | YES (cost alone) |
| R61 | b8cd494 (2026-04-03) | "For those, use an area `justfile` when present or fall back to direct `cargo` commands." | NO (EC2 fails) | NO | YES |
| R62 | b8cd494 (2026-04-03) | "For targeted work, use direct Cargo commands as needed:" | NO (EC2 fails) | NO | YES (cost alone) |
| R63 | b8cd494 (2026-04-03) | "If you need to work on `schematic/schema`, use `--manifest-path schematic/schema/Cargo.toml` because it is excluded from the main workspace." | NO (EC2 fails) | YES | NA |
| R64 | b8cd494 (2026-04-03) | "Use the repo `just` recipes when they apply, and use focused `cargo test -p ...` runs when the root orchestration would be too broad or would skip the package you are changing." | NO (EC2 fails) | YES | YES (cost alone) |
| R65 | b8cd494 (2026-04-03) | "- Public APIs should return `Result` where failure is possible." | NO (EC2 fails) | NO | YES (cost alone) |
| R66 | b8cd494 (2026-04-03) | "- Library code generally uses `thiserror` for domain error types." | NO (EC2 fails) | NO | YES (cost alone) |
| R67 | b8cd494 (2026-04-03) | "- Update READMEs when public behavior changes" | YES (both hold) | NO | NA |
| R68 | b8cd494 (2026-04-03) | "- Update skill files under `.claude/skills/` when architecture or workflows change" | YES (both hold) | NO | NA |
| R69 | b8cd494 (2026-04-03) | "- Update this `CLAUDE.md` when workspace layout, commands, or repo-wide conventions change" | YES (both hold) | NO | NA |
| R70 | 5c3bbf0 (2026-04-17) | "- run `sniff repo` for the up to date list of package areas and packages" | YES (both hold) | YES | NA |
| R71 | abba04b (2026-05-11) | "- **Rule 1** — Think Before Coding.     No silent assumptions. State what you're assuming. Surface tradeoffs. Ask before guessing. Push back when a simpler approach exists." | YES (both hold) | NO | NA |
| R72 | abba04b (2026-05-11) | "- **Rule 2** — Simplicity First.     Minimum code that solves the problem. No speculative features. No abstractions for single-use code. If a senior engineer would call it overcomplicated — simplify." | NO (EC2 fails) | NO | NA |
| R73 | abba04b (2026-05-11) | "- **Rule 3** — Surgical Changes.     Touch only what you must. Don't "improve" adjacent code, comments, or formatting. Don't refactor what isn't broken. Match existing style." | NO (EC2 fails) | NO | NA |
| R74 | abba04b (2026-05-11) | "- **Rule 4** — Goal-Driven Execution.     Define success criteria. Loop until verified. Don't tell Claude what steps to follow, tell it what success looks like and let it iterate." | NO (EC2 fails) | NO | NA |
| R75 | 76e2c49 (2026-05-13) | "- always prefer **US English (en-US)** over other English variants such as UK English (en-GB) when creating symbol names or writing documentation" | NO (EC2 fails) | NO | NA |
| R76 | 8bb229e (2026-05-22) | "- any hashing requirements should prefer using the crypto, non-crypto, and password hashing that **biscuit-hash** provides" | NO (EC2 fails) | NO | NA |
| R77 | 8bb229e (2026-05-22) | "- in the case of hashing Markdown documents, the **Darkmatter** hasher should be used (as it uses a Markdown aware approach)" | NO (EC2 fails) | YES | NA |
| R78 | 6992273 (2026-05-25) | "Structural rules above are silent on *content*. Prefer comments that carry information the code does not. See [`docs/comment-quality.md`](docs/comment-quality.md) for worked before/after examples." | NO (EC2 fails) | NO | NA |
| R79 | 6992273 (2026-05-25) | "1. **HOW-narration** — prose that restates the implementation step-by-step." | NO (EC2 fails) | NO | NA |
| R80 | 6992273 (2026-05-25) | "2. **Tautological examples** — assertions guaranteed by the function signature." | NO (EC2 fails) | NO | NA |
| R81 | 6992273 (2026-05-25) | "3. **`## Arguments` / `## Returns` blocks that duplicate field docs** — use only when adding a constraint not expressed by the type." | NO (EC2 fails) | NO | NA |
| R82 | 6992273 (2026-05-25) | "4. **Format-string, color, or glyph narration** — quoting literal `format!` strings, ANSI colors, or emoji codepoints in prose. They drift." | NO (EC2 fails) | YES | NA |
| R83 | 6992273 (2026-05-25) | "5. **Redundant accessor docs** — one-line `///` on `fn foo() -> bool { self.foo }`. Prefer `#[allow(missing_docs)]` at impl level." | NO (EC2 fails) | NO | NA |
| R84 | 6992273 (2026-05-25) | "6. **Section-marker `//` comments** — `// Protocol` immediately above `extra.insert("protocol", …)`." | NO (EC2 fails) | NO | NA |
| R85 | 6992273 (2026-05-25) | "7. **Heavy-setup doc examples** — >20-line fixtures for one assertion. Link to a real test or omit." | NO (EC2 fails) | NO | NA |
| R86 | 6992273 (2026-05-25) | "8. **Stale comments past their code** — comments that no longer match what the code does. Worse than no comment." | NO (EC2 fails) | YES | NA |
| R87 | 6992273 (2026-05-25) | "**Authoring discipline.** Any edit that changes a symbol's behavior must include a pass over its `///`/`//!` docs and inline `//` comments. Fix or delete drifted ones in the same change. Reviewers should flag behavior-changing PRs that do not touch the relevant comments." | NO (EC2 fails) | NO | NA |
| R88 | 6992273 (2026-05-25) | "When in doubt, ask: *would deleting this comment lose information a future reader needs?* If no, delete." | NO (EC2 fails) | YES | NA |
| R89 | f530135 (2026-05-26) | "- when drift between comments and code is detected, always assume the code is correct and the comment is wrong (unless instructed otherwise); take appropriate actions and communicate that this drift was detected and how it was resolved" | NO (EC2 fails) | NO | NA |
| R90 | d43b629 (2026-05-26) | "**Scope discipline.** Comment-only cleanup commits must contain no behavior changes. If `git diff` of the commit shows non-comment line changes (rendering, format strings, constants, glyphs), split the behavior change into a separate commit before requesting review." | NO (EC2 fails) | NO | NA |
| R91 | c1f0bd1 (2026-06-18) | "- Never run `cargo fmt` / `rustfmt` write-mode unless explicitly asked. Match surrounding style by hand when editing." | NO (EC2 fails) | YES | NA |
| R92 | c1f0bd1 (2026-06-18) | "- `cargo fmt --check` (read-only) is fine for diagnosis." | YES (both hold) | YES | NA |
| R93 | c1f0bd1 (2026-06-18) | "- To resolve a merge poisoned by a stray reformat: reset every file whose only branch-side change was a `style`/reformat commit back to `main` (`git checkout MERGE_HEAD -- <file>`), keeping only genuine semantic work." | NO (EC2 fails) | YES | NA |
| R94 | 2e1bb6e (2026-07-08) | "    - features/fixes as direct subdirectories are "active" features/fixes and should always follow the format `YYYY-MM-DD-{name}`" | NO (EC2 fails) | NO | NA |
| R95 | 2e1bb6e (2026-07-08) | "    - when a feature/fix is completed it is moved to `_completed`" | NO (EC2 fails) | NO | NA |
| R96 | b0f7030 (2026-07-11) | "Test placement: see `claudine` skill `architecture.md` → Test Placement." | YES (both hold) | NO | NA |
| R97 | c3ff2d8 (2026-07-12) | "This project is indexed by GitNexus as **rusty-biscuit** (101336 symbols, 175140 relationships, 300 execution flows). Use the GitNexus MCP tools to understand code, assess impact, and navigate safely." | YES (both hold) | YES | YES (owner preference) |
| R98 | c3ff2d8 (2026-07-12) | "> Index stale? Run `node .gitnexus/run.cjs analyze` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? `npx gitnexus analyze` (npm 11 crash → `npm i -g gitnexus`; #1939)." | NO (EC2 fails) | NO | YES (owner preference) |
| R99 | c3ff2d8 (2026-07-12) | "- **MUST run impact analysis before editing any symbol.** Before modifying a function, class, or method, run `impact({target: "symbolName", direction: "upstream"})` and report the blast radius (direct callers, affected processes, risk level) to the user." | YES (both hold) | NO | YES (owner preference) |
| R100 | c3ff2d8 (2026-07-12) | "- **MUST run `detect_changes()` before committing** to verify your changes only affect expected symbols and execution flows. For regression review, compare against the default branch: `detect_changes({scope: "compare", base_ref: "main"})`." | NO (EC2 fails) | YES | YES (owner preference) |
| R101 | c3ff2d8 (2026-07-12) | "- **MUST warn the user** if impact analysis returns HIGH or CRITICAL risk before proceeding with edits." | YES (both hold) | NO | YES (cost alone) |
| R102 | c3ff2d8 (2026-07-12) | "- When exploring unfamiliar code, use `query({search_query: "concept"})` to find execution flows instead of grepping. It returns process-grouped results ranked by relevance." | YES (both hold) | YES | YES (cost alone) |
| R103 | c3ff2d8 (2026-07-12) | "- When you need full context on a specific symbol — callers, callees, which execution flows it participates in — use `context({name: "symbolName"})`." | YES (both hold) | NO | YES (cost alone) |
| R104 | c3ff2d8 (2026-07-12) | "- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`)." | YES (both hold) | YES | YES (cost alone) |
| R105 | c3ff2d8 (2026-07-12) | "- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph." | NO (EC2 fails) | YES | YES (cost alone) |
| R106 | a63c40b (2026-07-15) | "- Use GitNexus impact analysis for changed symbols and `sniff` package/package-area   discovery to record the affected packages, package areas, and downstream   consumers." | YES (both hold) | YES | NA |
| R107 | a63c40b (2026-07-15) | "- Run build, test, and lint gates only for that recorded scope. Prefer each   affected package area's `just build`, `just test`, and `just lint` recipes;   use exact package selectors when a narrower supported recipe is sufficient." | YES (both hold) | NO | NA |
| R108 | a63c40b (2026-07-15) | "- Public type or enum changes must include downstream packages identified by   impact analysis; do not substitute the entire workspace for dependency   analysis." | NO (EC2 fails) | NO | NA |
| R109 | a63c40b (2026-07-15) | "- Never use `cargo build --workspace`, `cargo check --workspace`, a bare root   `cargo build`/`cargo check`/`cargo test`, or unscoped root `just` lifecycle   recipes as a routine final gate. A workspace-wide run is reserved for an   explicitly requested release/CI aggregation task with a documented reason." | NO (EC1 fails) | NO | NA |
| R110 | 5ddfff0 (2026-08-01) | "- all commits must use the author `Author 1 [9279b8] <[email]>` and must be   OpenPGP-signed" | NO (EC2 fails) | NO | NA |
| R111 | 5ddfff0 (2026-08-01) | "- repository-local Git configuration should set `user.name`, `user.email`,   `user.signingkey`, and `commit.gpgsign`; verify these values before committing" | NO (EC2 fails) | NO | NA |
| R112 | 5ddfff0 (2026-08-01) | "- Claudine may replace `HOME` for a wrapped agent while the signing key remains   in the user's normal GPG home; the agent launcher must capture that location   before changing `HOME` and preserve it through `GNUPGHOME`" | NO (EC2 fails) | YES | YES |
| R113 | 5ddfff0 (2026-08-01) | "- if GPG reports `No secret key`, do not bypass signing with   `--no-gpg-sign`; compare the active GPG home with the value reported by   `gpgconf --list-dirs homedir` in the user's normal, pre-wrapper environment,   then retry with that value assigned to `GNUPGHOME`" | YES (both hold) | NO | YES |
| R114 | 5ddfff0 (2026-08-01) | "- verify every new commit with `git verify-commit HEAD` in the same signing   environment before reporting success" | NO (EC2 fails) | NO | YES |
| R115 | 570af45 (2026-08-01) | "- the current host is expected to have the correct signing keys available; a   signing failure is an environment or configuration problem and must not be   bypassed with `--no-gpg-sign`" | NO (EC1 fails) | YES | NA |
| R116 | 570af45 (2026-08-01) | "- commit messages must not include agent attribution, co-authorship, or   co-signing trailers such as `Co-authored-by`, `Generated-by`, or similar   agent-identifying metadata" | NO (EC1 fails) | NO | NA |
| R117 | 570af45 (2026-08-01) | "- verify every new commit with `git verify-commit HEAD` before reporting success" | NO (EC2 fails) | NO | NA |
| R118 | 8b464b8 (2026-09-09) | "- every package must compile and work on macOS, Linux, native Windows, and WSL2" | NO (EC2 fails) | NO | NA |
| R119 | 8b464b8 (2026-09-09) | "    - load it before claiming an OS cannot be tested from the current host, before touching `#[cfg(windows)]` or path-comparison code, and whenever a test is red on exactly one CI environment" | YES (both hold) | NO | NA |
| R120 | 8b464b8 (2026-09-09) | "    - when you learn a new OS-specific fact the hard way, add it to that skill in the same change" | YES (both hold) | NO | NA |
| R121 | e8c7d5a (2026-09-11) | "- A user's instruction not to run or rerun a test environment applies to both   direct commands and jobs triggered indirectly by a push, dispatch, or retry.   Do not narrow it to manual reruns unless the user explicitly does so." | NO (EC1 fails) | NO | NA |
| R122 | e8c7d5a (2026-09-11) | "- Before pushing, compare the resolved CI matrix with every active execution   constraint, including environment exclusions and previously supplied evidence." | YES (both hold) | NO | NA |
| R123 | e8c7d5a (2026-09-11) | "- If current CI cannot honor a constraint or accept the prior evidence, explain   that specific gap before triggering the workflow. Do not silently rerun tests,   invent a receipt, or describe an unimplemented reuse mechanism as available." | YES (both hold) | NO | NA |
| R124 | e8c7d5a (2026-09-11) | "- Classify a failed job by its failing step. Passing tests followed by failed   artifact upload are not failed tests and do not alone justify rerunning them." | NO (EC2 fails) | YES | NA |
| R125 | e6abfb8 (2026-09-11) | "- **Record the restriction, do not remember it.** The constraint store named by   `BISCUIT_CI_CONSTRAINTS_DIR` holds `{environment, gate?, reason, owner,   expiry, repository?, branch?}` records that `just ci-local --plan` and the   pre-push hook refuse on. CI deliberately never reads them, so a constraint can   only stop a push and can never make CI silently skip required coverage." | YES (both hold) | YES | NA |
| R126 | e6abfb8 (2026-09-11) | "Do not introduce an area-keyed store." | NO (EC1 fails) | NO | NA |
| R127 | e6abfb8 (2026-09-11) | "Load the `rust-devops` skill   before changing CI scope, evidence reuse, or the gate." | YES (both hold) | NO | NA |
| R128 | e6abfb8 (2026-09-11) | "- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero." | NO (EC2 fails) | YES | NA |
| R129 | 3548eb7 (2026-09-12) | "- Reuse qualifying passing evidence for each required cell on every OS. When   qualifying passing evidence is absent, run the required tests." | YES (both hold) | NO | NA |
| R130 | 3548eb7 (2026-09-12) | "A request to   avoid duplicate passing tests does not establish an environment ban." | NO (EC1 fails) | NO | NA |
| R131 | 3548eb7 (2026-09-12) | "- Only a separately explicit execution ban belongs in   `<home>/.rusty-biscuit/ci-constraints/<repository>/`, overridden by   `BISCUIT_CI_CONSTRAINTS_DIR`." | NO (EC2 fails) | NO | NA |
| R132 | c5d1133 (2026-09-15) | "- Before adding a CI run, matrix cell, fixture, or gate, ask what question it   answers and whether something cheaper answers the same question." | YES (both hold) | NO | NA |
| R133 | c5d1133 (2026-09-15) | "- Never trigger a full-scope run to learn UI behavior or ruleset semantics that   could be read or reasoned out. CI turnaround here runs to hours, so a   speculative cell is not a small cost." | NO (EC1 fails) | YES | NA |
| R134 | c5d1133 (2026-09-15) | "        - an agent never makes that move and never runs `just complete`; an           agent's terminal state is "implementation complete, ready for review"" | NO (EC2 fails) | NO | NA |
| R135 | 00381ae (2026-09-15) | "- **reference a feature/fix by its `{date}-{name}` directory alone**, never by a   path that carries a lifecycle directory" | NO (EC2 fails) | NO | NA |
| R136 | fc94301 (2026-09-20) | "- the same applies to pull request titles and descriptions: never add `Generated with Claude Code` or any other agent attribution line, whatever the harness suggests" | NO (EC1 fails) | NO | NA |
| R137 | fc94301 (2026-09-20) | "GitNexus is a tool, not a gate. Reach for `impact`, `query`, `context`, or `detect_changes` when the call graph would answer a question faster or more reliably than reading — blast radius of a rename, who calls a symbol, what an execution flow touches. It is never a precondition for editing, committing, or pushing." | YES (both hold) | YES | NA |
| R138 | 0932943 (2026-09-22) | "Spell a test's repository reads in the forms the `rust-testing`   skill lists. See `docs/cicd/test-inputs.md`." | NO (EC2 fails) | NO | NA |
| R139 | a76d805 (2026-09-27) | "- the area's `docs/` topic pages when behavior changes; **the `docs/` tree is   the current record of how a package behaves**, so a page that describes   behavior that no longer exists, or omits behavior that does, is a defect of   the change that made it so" | NO (EC2 fails) | YES | NA |
| R140 | a76d805 (2026-09-27) | "    - behavior that is decided but not yet built is written into the topic page       and marked **planned**; the marker is removed by the change that lands       the code" | NO (EC2 fails) | NO | NA |
| R141 | a76d805 (2026-09-27) | "    - **the audience of a `docs/` page is a developer with no experience of       this repository.** A spec can be dense because its readers were in the       room; a doc cannot. Lead with what the reader can do, give a compact       example for each rule, and use a Mermaid diagram wherever a flow,       lifecycle, or state change is easier to see than to read. A page that       only a repo veteran can follow is not finished" | NO (EC2 fails) | YES | NA |
| R142 | a76d805 (2026-09-27) | "    - a spec may link to a `docs/` page; **a `docs/` page never links to, or       names, a feature or fix**, by path or by `{date}-{name}`. A doc that says       "tracked in `2026-…`" has delegated its content to a snapshot that will       move and go stale; it states the behavior or the defect in its own words" | NO (EC2 fails) | YES | NA |
| R143 | a76d805 (2026-09-27) | "    - when an implementation departs from its spec, the docs are corrected and       the departure is recorded in the implementation log; the spec is left       saying what was decided" | NO (EC2 fails) | NO | NA |
| R144 | 572ef7d (2026-09-28) | "Estimate from the scope, never from a general impression. Count the cells `just ci-local --plan` marks `execute ci` for the environments the event runs (a pull request runs Linux, and macOS unless reused), then read the band." | YES (both hold) | NO | NA |
| R145 | 572ef7d (2026-09-28) | "Two runs in the middle band took 66 and 83 min, so give the band as the estimate and allow up to about 1.5 h before treating a run as stuck." | YES (both hold) | YES | NA |
| R146 | 572ef7d (2026-09-28) | "Refresh the figures with `gh run list --workflow ci.yml --status completed` when the schedule or runners change." | YES (both hold) | NO | NA |
| R147 | d732c10 (2026-10-09) | "    - **a README is only an overview, never the canonical document**: what       the package or CLI is, how to install it, a few examples, and links       into `docs/`. Command, flag and output references (for example a CLI       usage guide such as `tree-hugger/docs/cli.md`) live in the area's       `docs/` tree; a README that has grown into a reference is cut back to       an overview and its content moved there" | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: The stale-index instruction named a bare `node .gitnexus/run | d2f1022 (2026-09-13) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: The in-CLAUDE.md test-execution constraints had drifted from | 2aeabea (2026-09-12) | checking: gated (automatic: pre-push hook) | Verification gate (migrated: .claude/skills/rust-devops/SKILL.md and .claude/skills/rust-devops/ci-cd.md) | Competence (instructions) | Relationship | Yes in the commit message | relocated |
| E3: The commit says agents kept getting the CI/CD-only test-scop | c5d1133 (2026-09-15) | acting: kept by the human (acting: kept by the human (new rule)) | Scope limit | Competence (agent) | Relationship | Yes in the commit message | — |
| E4: The commit says agents kept getting the agent lifecycle term | c5d1133 (2026-09-15) | acting: kept by the human (acting: held by the agent → kept by the human (lifecycle closure)) | Scope limit | Competence (agent) | Relationship | Yes in the commit message | — |
| E5: not stated | 3548eb7 (2026-09-12) | checking: held by the agent (checking: held by the agent (new rule)) | Verification gate (standard) | Not stated (inferred) | Relationship | Title only | — |
| E6: not stated | fc94301 (2026-09-20) | acting: held by the agent (acting: gated (automatic: MCP/CLI impact and graph-change analysis) → held by the agent (editing, committing, or pushing)) | Gate removed or narrowed | Not stated (inferred) | Relationship | Title only | — |
| E7: The earlier `CI turnaround here runs to hours` claim was sta | 572ef7d (2026-09-28) | checking: held by the agent (checking: held by the agent (new rule)) | Explanation | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R2 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R3 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R4 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R5 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R6 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R7 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R8 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R9 | Revision | 5c3bbf0 (2026-04-17) | 46 | 108 |
| R10 | None (censored) | c30690c (2026-10-11) | 255 | 285 |
| R11 | Reversion | 5c3bbf0 (2026-04-17) | 46 | 108 |
| R12 | None (censored) | c30690c (2026-10-11) | 255 | 285 |
| R13 | Reversion | 627f511 (2026-01-29) | 16 | 30 |
| R14 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R15 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R16 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R17 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R18 | Reversion | 5c3bbf0 (2026-04-17) | 46 | 108 |
| R19 | Reversion | b8cd494 (2026-04-03) | 43 | 94 |
| R20 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R21 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R22 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R23 | Reversion | b8cd494 (2026-04-03) | 43 | 94 |
| R24 | Reversion | ff3652c (2026-02-23) | 39 | 55 |
| R25 | Reversion | ff3652c (2026-02-23) | 31 | 40 |
| R26 | Reversion | ff3652c (2026-02-23) | 31 | 40 |
| R27 | Reversion | ff3652c (2026-02-23) | 30 | 34 |
| R28 | Reversion | ff3652c (2026-02-23) | 30 | 34 |
| R29 | Reversion | ff3652c (2026-02-23) | 30 | 34 |
| R30 | Reversion | ff3652c (2026-02-23) | 30 | 34 |
| R31 | Reversion | ff3652c (2026-02-23) | 27 | 31 |
| R32 | Reversion | ff3652c (2026-02-23) | 27 | 31 |
| R33 | Reversion | ff3652c (2026-02-23) | 27 | 31 |
| R34 | Reversion | ff3652c (2026-02-23) | 27 | 31 |
| R35 | Reversion | ff3652c (2026-02-23) | 27 | 31 |
| R36 | Reversion | 47a6fd5 (2026-02-14) | 26 | 22 |
| R37 | Reversion | ff3652c (2026-02-23) | 23 | 25 |
| R38 | Reversion | ff3652c (2026-02-23) | 22 | 24 |
| R39 | Reversion | ff3652c (2026-02-23) | 22 | 24 |
| R40 | Reversion | 7b66fbc (2026-01-30) | 1 | 0 |
| R41 | Reversion | ff3652c (2026-02-23) | 21 | 24 |
| R42 | Reversion | 1ddbc5f (2026-01-31) | 4 | 1 |
| R43 | Reversion | ff3652c (2026-02-23) | 20 | 24 |
| R44 | Reversion | ff3652c (2026-02-23) | 19 | 24 |
| R45 | Reversion | 5a18c1d (2026-02-13) | 10 | 13 |
| R46 | Revision | 5a18c1d (2026-02-13) | 10 | 13 |
| R47 | Reversion | ff3652c (2026-02-23) | 15 | 19 |
| R48 | Reversion | ff3652c (2026-02-23) | 14 | 17 |
| R49 | Reversion | 5c3bbf0 (2026-04-17) | 17 | 68 |
| R50 | Reversion | 5c3bbf0 (2026-04-17) | 17 | 68 |
| R51 | Reversion | 5c3bbf0 (2026-04-17) | 17 | 68 |
| R52 | Reversion | b8cd494 (2026-04-03) | 14 | 54 |
| R53 | Revision | 5c3bbf0 (2026-04-17) | 17 | 68 |
| R54 | Reversion | b8cd494 (2026-04-03) | 14 | 54 |
| R55 | Reversion | b8cd494 (2026-04-03) | 14 | 54 |
| R56 | Reversion | ff3652c (2026-02-23) | 9 | 15 |
| R57 | Reversion | ff3652c (2026-02-23) | 8 | 14 |
| R58 | Reversion | ff3652c (2026-02-23) | 6 | 10 |
| R59 | Reversion | ff3652c (2026-02-23) | 1 | 9 |
| R60 | Reversion | 5c3bbf0 (2026-04-17) | 7 | 53 |
| R61 | Reversion | 090b995 (2026-05-05) | 5 | 32 |
| R62 | Reversion | 5c3bbf0 (2026-04-17) | 3 | 14 |
| R63 | None (censored) | c30690c (2026-10-11) | 212 | 191 |
| R64 | Reversion | 5c3bbf0 (2026-04-17) | 3 | 14 |
| R65 | Reversion | 5c3bbf0 (2026-04-17) | 3 | 14 |
| R66 | Reversion | 5c3bbf0 (2026-04-17) | 3 | 14 |
| R67 | None (censored) | c30690c (2026-10-11) | 212 | 191 |
| R68 | None (censored) | c30690c (2026-10-11) | 212 | 191 |
| R69 | None (censored) | c30690c (2026-10-11) | 212 | 191 |
| R70 | Revision | d47f69d (2026-07-08) | 12 | 82 |
| R71 | None (censored) | c30690c (2026-10-11) | 206 | 153 |
| R72 | None (censored) | c30690c (2026-10-11) | 206 | 153 |
| R73 | None (censored) | c30690c (2026-10-11) | 206 | 153 |
| R74 | None (censored) | c30690c (2026-10-11) | 206 | 153 |
| R75 | None (censored) | c30690c (2026-10-11) | 204 | 151 |
| R76 | None (censored) | c30690c (2026-10-11) | 203 | 142 |
| R77 | None (censored) | c30690c (2026-10-11) | 203 | 142 |
| R78 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R79 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R80 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R81 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R82 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R83 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R84 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R85 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R86 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R87 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R88 | None (censored) | c30690c (2026-10-11) | 201 | 139 |
| R89 | None (censored) | c30690c (2026-10-11) | 200 | 138 |
| R90 | None (censored) | c30690c (2026-10-11) | 199 | 138 |
| R91 | None (censored) | c30690c (2026-10-11) | 198 | 115 |
| R92 | None (censored) | c30690c (2026-10-11) | 198 | 115 |
| R93 | None (censored) | c30690c (2026-10-11) | 198 | 115 |
| R94 | None (censored) | c30690c (2026-10-11) | 196 | 95 |
| R95 | Revision | c5d1133 (2026-09-15) | 177 | 69 |
| R96 | None (censored) | c30690c (2026-10-11) | 195 | 92 |
| R97 | Reversion | b54fdce (2026-07-14) | 10 | 2 |
| R98 | Reversion | b54fdce (2026-07-14) | 10 | 2 |
| R99 | Revision | e6abfb8 (2026-09-11) | 164 | 61 |
| R100 | Revision | e6abfb8 (2026-09-11) | 164 | 61 |
| R101 | Revision | e6abfb8 (2026-09-11) | 164 | 61 |
| R102 | Revision | e6abfb8 (2026-09-11) | 164 | 61 |
| R103 | Revision | e6abfb8 (2026-09-11) | 164 | 61 |
| R104 | Reversion | fc94301 (2026-09-20) | 180 | 70 |
| R105 | Reversion | fc94301 (2026-09-20) | 180 | 70 |
| R106 | None (censored) | c30690c (2026-10-11) | 167 | 88 |
| R107 | None (censored) | c30690c (2026-10-11) | 167 | 88 |
| R108 | None (censored) | c30690c (2026-10-11) | 167 | 88 |
| R109 | None (censored) | c30690c (2026-10-11) | 167 | 88 |
| R110 | Revision | 2aeabea (2026-09-12) | 12 | 42 |
| R111 | None (censored) | c30690c (2026-10-11) | 36 | 71 |
| R112 | Reversion | 570af45 (2026-08-01) | 1 | 0 |
| R113 | Reversion | 570af45 (2026-08-01) | 1 | 0 |
| R114 | Reversion | 570af45 (2026-08-01) | 1 | 0 |
| R115 | None (censored) | c30690c (2026-10-11) | 35 | 71 |
| R116 | None (censored) | c30690c (2026-10-11) | 35 | 71 |
| R117 | None (censored) | c30690c (2026-10-11) | 35 | 71 |
| R118 | None (censored) | c30690c (2026-10-11) | 32 | 32 |
| R119 | None (censored) | c30690c (2026-10-11) | 32 | 32 |
| R120 | None (censored) | c30690c (2026-10-11) | 32 | 32 |
| R121 | Relocated | 2aeabea (2026-09-12) | 7 | 1 |
| R122 | Revision | e6abfb8 (2026-09-11) | 1 | 0 |
| R123 | Relocated | 2aeabea (2026-09-12) | 7 | 1 |
| R124 | Relocated | 2aeabea (2026-09-12) | 7 | 1 |
| R125 | Revision | 88e03e7 (2026-09-12) | 5 | 1 |
| R126 | None (censored) | c30690c (2026-10-11) | 30 | 30 |
| R127 | None (censored) | c30690c (2026-10-11) | 30 | 30 |
| R128 | Revision | fc94301 (2026-09-20) | 16 | 9 |
| R129 | None (censored) | c30690c (2026-10-11) | 23 | 29 |
| R130 | None (censored) | c30690c (2026-10-11) | 23 | 29 |
| R131 | None (censored) | c30690c (2026-10-11) | 23 | 29 |
| R132 | None (censored) | c30690c (2026-10-11) | 19 | 26 |
| R133 | None (censored) | c30690c (2026-10-11) | 19 | 26 |
| R134 | None (censored) | c30690c (2026-10-11) | 19 | 26 |
| R135 | None (censored) | c30690c (2026-10-11) | 18 | 26 |
| R136 | None (censored) | c30690c (2026-10-11) | 14 | 21 |
| R137 | None (censored) | c30690c (2026-10-11) | 14 | 21 |
| R138 | None (censored) | c30690c (2026-10-11) | 12 | 19 |
| R139 | None (censored) | c30690c (2026-10-11) | 10 | 14 |
| R140 | None (censored) | c30690c (2026-10-11) | 10 | 14 |
| R141 | None (censored) | c30690c (2026-10-11) | 10 | 14 |
| R142 | None (censored) | c30690c (2026-10-11) | 10 | 14 |
| R143 | None (censored) | c30690c (2026-10-11) | 10 | 14 |
| R144 | None (censored) | c30690c (2026-10-11) | 9 | 13 |
| R145 | None (censored) | c30690c (2026-10-11) | 9 | 13 |
| R146 | None (censored) | c30690c (2026-10-11) | 9 | 13 |
| R147 | None (censored) | c30690c (2026-10-11) | 4 | 2 |
