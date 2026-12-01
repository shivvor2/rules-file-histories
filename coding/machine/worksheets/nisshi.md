# Machine worksheet — nisshi-io/nisshi/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 2459ad7 (2026-02-12) | "`unsafe_code` is forbidden workspace-wide" | NO (EC1 fails) | NO | NA |
| R2 | 2459ad7 (2026-02-12) | "Run a single test with nextest:" | YES (both hold) | NO | NA |
| R3 | 2459ad7 (2026-02-12) | "Note: when running tansu directly (not via docker compose), set `AWS_ENDPOINT="http://localhost:9000"` in `.env`." | YES (both hold) | NO | NA |
| R4 | 2459ad7 (2026-02-12) | "**Do not manually edit generated files.**" | NO (EC1 fails) | NO | NA |
| R5 | 2459ad7 (2026-02-12) | "Tests use `cargo-nextest` (not `cargo test` for workspace tests)" | NO (EC2 fails) | NO | NA |
| R6 | 2459ad7 (2026-02-12) | "Test logs go to `logs/<crate-name>/` (one file per test thread, dirs must exist)" | YES (both hold) | NO | NA |
| R7 | 2459ad7 (2026-02-12) | "Integration tests require external services started via `just ci`" | YES (both hold) | NO | NA |
| R8 | 2459ad7 (2026-02-12) | "Tests with specific feature requirements use `required-features` in their `Cargo.toml`" | NO (EC2 fails) | NO | YES |
| R9 | b7313b3 (2026-09-03) | "just build-all       # build every target (bins, examples, tests, benches) with all features - use this to verify a change builds cleanly workspace-wide" | NO (EC2 fails) | YES | NA |
| R10 | b7313b3 (2026-09-03) | "just test            # nextest + doc tests - use this to rerun the full test suite after a change" | YES (both hold) | NO | NA |
| R11 | b7313b3 (2026-09-03) | "Code that inserts something once (e.g. `AuthenticationExtension` in `BytesFrameService`) must check `extensions.contains::<T>()` before inserting, since on the 2nd+ request on the same connection it will already be there. Don't assert it's absent — that's a real invariant violation waiting to break multi-round-trip flows like SCRAM." | NO (EC2 fails) | YES | NA |
| R12 | b7313b3 (2026-09-03) | "Use `.fork()` when issuing an internal/side request that should see the caller's extensions but not mutate them (e.g. `nisshi-proxy`'s internal `DescribeConfigsRequest` lookup)." | NO (EC2 fails) | YES | NA |
| R13 | b7313b3 (2026-09-03) | "Use `.clone()` (sharing the same store) when the request is part of the same logical session and should accumulate/observe state alongside sibling requests (e.g. `ConsumerGroupService`'s per-session `Extensions` field)." | NO (EC2 fails) | YES | NA |
| R14 | b7313b3 (2026-09-03) | "`RequestChannelService`'s `Storage` trait impl (`nisshi-storage/src/service.rs`) sends a `Request` over a channel and extracts the matching `Response` variant; every method does this via the `serve_and_extract!(self, request_expr, ResponseVariant)` macro rather than repeating the match/unwrap boilerplate - add new methods the same way." | NO (EC2 fails) | YES | NA |
| R15 | c7542e2 (2026-09-25) | "Single-file test targets with specific feature requirements (e.g. `nisshi-schema`'s `berg`) use `required-features` in their `Cargo.toml`" | NO (EC2 fails) | NO | NA |
| R16 | c7542e2 (2026-09-25) | "To add a test file, create `tests/it/<name>.rs` and declare it with `pub mod <name>;` in `tests/it/main.rs`" | NO (EC2 fails) | YES | NA |
| R17 | c7542e2 (2026-09-25) | "Gate backend-specific tests with `#[cfg(feature = "...")]` on a module, not `required-features`." | NO (EC2 fails) | NO | NA |
| R18 | c7542e2 (2026-09-25) | "Run one file's tests with a name filter, e.g. `cargo nextest run -p nisshi-broker --all-features -E 'test(/^fetch::/)'`" | YES (both hold) | NO | NA |
| R19 | ead6cac (2026-09-29) | "**Build output stays per worktree.** Each worktree builds into its own `target/`. Don't point worktrees at a shared one (`CARGO_TARGET_DIR`, `build.target-dir`). Cargo gives a workspace crate the same artifact names in every checkout and decides whether to rebuild by comparing file modification times, so a checkout whose sources are older than another checkout's last build reuses that build, and `cargo test` runs the other worktree's code." | NO (EC2 fails) | YES | NA |
| R20 | ead6cac (2026-09-29) | "For a worktree created any other way, copy `.env` yourself." | NO (EC2 fails) | NO | NA |
| R21 | 1476899 (2026-10-02) | "**Seed a new worktree with `just seed-target` before its first build.** The recipe clones the main checkout's `target/` copy-on-write, so the clone takes no extra disk until cargo rewrites a file. It then runs `cargo clean --workspace`, so only dependency artifacts carry over and the workspace crates rebuild from this worktree's sources. The recipe does nothing when `target/` already exists. Don't run it while the main checkout builds. Don't bring `target/` into a worktree any other way (`.worktreeinclude`, `worktree.symlinkDirectories`, a plain copy): those carry workspace-crate artifacts over, and cargo then reuses another checkout's code as the previous bullet describes." | NO (EC2 fails) | YES | NA |
| R22 | 65f31b2 (2026-10-02) | "Give each feature its own test file. Put the tests of one feature or one Kafka API in one file under `tests/it/`, named after it. Tests for a new feature go in a new file, not at the end of a file about another subject. A reader then finds them by name, and a name filter on the module selects them." | NO (EC2 fails) | YES | NA |
| R23 | c32355a (2026-10-09) | "the PR title must follow Conventional Commits; see `CONTRIBUTING.md`" | NO (EC2 fails) | NO | NA |
| R24 | feeba78 (2026-10-09) | "`nisshi-smoke-test` runs the real Kafka CLI tools (in a `$KAFKA_IMAGE` container) against a broker, and stays out of `just test`; run it with `just smoke <engine>`." | YES (both hold) | NO | NA |
| R25 | feeba78 (2026-10-09) | "Its containers use the host network, so on macOS it needs Docker Desktop with host networking turned on." | NO (EC2 fails) | YES | NO (stated audit) |
| R26 | feeba78 (2026-10-09) | "Its tests talk to the shared broker through `Broker::shared()`, or start their own with `Broker::isolated()`, and each uses its own topic and group names (`nisshi_smoke_test::unique_name`)." | NO (EC2 fails) | NO | NA |
| R27 | feeba78 (2026-10-09) | "A test that fails because of an open bug is marked `#[ignore = "<what is broken>"]`, or `#[cfg_attr(feature = "<engine>", ignore = "...")]` when it fails only on some engines. CI skips it, local runs still run it (`run.sh` passes `--run-ignored all` outside CI), and the change that fixes the bug removes the attribute" | NO (EC2 fails) | YES | NA |
| R28 | bf4611b (2026-10-09) | "A test that applies only to some engines is gated with `#[cfg(feature = "<engine>")]` or `#[cfg(any(...))]` on the engines' features, never with `cfg(not(...))`, because `just clippy` turns every feature on and would never compile it." | NO (EC2 fails) | YES | NA |
| R29 | 00bdb79 (2026-10-13) | "Run the PR set locally with `just fuzz-ci pr`." | YES (both hold) | NO | NA |
| R30 | 32d860b (2026-10-14) | "Every other job carries `github.ref != 'refs/heads/main'`, and `ci-gate` names the jobs that may skip there, so a new job must run on main until someone adds it to that list." | NO (EC2 fails) | YES | NA |
| R31 | cfedcc8 (2026-10-14) | "Assert a pattern with `assert_matches!(value, pattern)` from std (`use std::assert_matches;`, stable since Rust 1.96, no crate needed), not `assert!(matches!(value, pattern))` or the `assert_matches` crate. On failure it prints the value, and it reads as one assertion. Nothing enforces this yet, and some older tests still use `assert!(matches!(..))`; leave those alone unless you're already editing them." | NO (EC2 fails) | YES | NA |
| R32 | e074255 (2026-10-19) | "**`generate_seeds`** (plain `fn main`, not a fuzz target) — writes hand-built binary seed files into `fuzz/corpus/<target>/`; rerun it after adding a new seed case." | NO (EC2 fails) | NO | NA |
| R33 | e074255 (2026-10-19) | "If you fix a bug found by fuzzing, replay every existing artifact for that target (`cargo +nightly fuzz run <target> fuzz/artifacts/<target>/<crash-file>`) to confirm the fix, not just the one input that was being worked on." | NO (EC2 fails) | YES | NA |
| R34 | 967713a (2026-10-20) | "Its containers use the host network, so on macOS it needs Docker Desktop with host networking turned on, or, under colima, `NISSHI_SMOKE_DOCKER_HOST_IP=192.168.5.2`, which gives the Kafka CLI container its own network and sends its connections to `127.0.0.1` to this machine." | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: The prior seed recipe cloned release, profiling and cross-ta | 36fbee4 (2026-10-02) | acting: held by the agent | Explanation | Competence (project code) | Project | Yes in the commit message | — |
| E2: not stated | cfedcc8 (2026-10-14) | acting: held by the agent (held by the agent (new rule)) | Tempering | Not stated (inferred) | Relationship | Partly | — |
| E3: Cross-crate LTO made each fuzz target link its whole depende | 436df26 (2026-10-19) | checking: held by the agent | Verification gate | Cost of the check (tool) | Project | Yes in the commit message | — |
| E4: Under colima, --network=host referred to the colima VM, so t | 967713a (2026-10-20) | checking: held by the agent | Gate removed or narrowed | Competence (tool) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R2 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R3 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R4 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R5 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R6 | None (censored) | 967713a (2026-10-20) | 35 | 250 |
| R7 | Revision | b7313b3 (2026-09-03) | 2 | 203 |
| R8 | Reversion | c7542e2 (2026-09-25) | 3 | 225 |
| R9 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R10 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R11 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R12 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R13 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R14 | None (censored) | 967713a (2026-10-20) | 33 | 47 |
| R15 | None (censored) | 967713a (2026-10-20) | 32 | 25 |
| R16 | None (censored) | 967713a (2026-10-20) | 32 | 25 |
| R17 | None (censored) | 967713a (2026-10-20) | 32 | 25 |
| R18 | None (censored) | 967713a (2026-10-20) | 32 | 25 |
| R19 | None (censored) | 967713a (2026-10-20) | 28 | 21 |
| R20 | None (censored) | 967713a (2026-10-20) | 28 | 21 |
| R21 | Revision | 36fbee4 (2026-10-02) | 1 | 0 |
| R22 | None (censored) | 967713a (2026-10-20) | 24 | 18 |
| R23 | None (censored) | 967713a (2026-10-20) | 19 | 11 |
| R24 | None (censored) | 967713a (2026-10-20) | 18 | 11 |
| R25 | Reversion | 967713a (2026-10-20) | 18 | 11 |
| R26 | None (censored) | 967713a (2026-10-20) | 18 | 11 |
| R27 | None (censored) | 967713a (2026-10-20) | 18 | 11 |
| R28 | None (censored) | 967713a (2026-10-20) | 17 | 11 |
| R29 | None (censored) | 967713a (2026-10-20) | 13 | 7 |
| R30 | None (censored) | 967713a (2026-10-20) | 8 | 6 |
| R31 | None (censored) | 967713a (2026-10-20) | 11 | 6 |
| R32 | None (censored) | 967713a (2026-10-20) | 4 | 1 |
| R33 | Revision | 436df26 (2026-10-19) | 1 | 0 |
| R34 | None (censored) | 967713a (2026-10-20) | 0 | 0 |
