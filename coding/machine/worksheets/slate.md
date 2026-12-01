# Machine worksheet — tylerbutler/slate/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 18e029c (2026-02-26) | "- Use Result types over exceptions" | NO (EC2 fails) | NO | NA |
| R2 | 18e029c (2026-02-26) | "- Exhaustive pattern matching" | NO (EC2 fails) | NO | NA |
| R3 | 18e029c (2026-02-26) | "- Follow `gleam format` output" | NO (EC2 fails) | NO | NA |
| R4 | 18e029c (2026-02-26) | "- Keep public API minimal" | NO (EC2 fails) | NO | NA |
| R5 | 18e029c (2026-02-26) | "- Document public functions with `///` comments" | YES (both hold) | NO | NA |
| R6 | 18e029c (2026-02-26) | "Use [Conventional Commits](https://www.conventionalcommits.org/):" | NO (EC2 fails) | NO | NA |
| R7 | 18e029c (2026-02-26) | "- **Tables must be closed properly** — use `with_table` for safety" | NO (EC2 fails) | YES | YES (unverified harness claim) |
| R8 | cf751c8 (2026-03-29) | "- **Tables must be closed properly** — `with_table` closes on callback return and attempts cleanup on callback failure, but abrupt process exits can still leave DETS needing repair" | NO (EC2 fails) | YES | NA |
| R9 | a828a14 (2026-07-27) | "Read both before doing any design or content work on `website/`." | YES (both hold) | NO | NA |
| R10 | 30d85d7 (2026-09-08) | "Keep `just` for top-level coordination; its package recipes call Trellis." | NO (EC2 fails) | YES | NA |
| R11 | 30d85d7 (2026-09-08) | "Configure Trellis in `[tools.trellis]` in the root `gleam.toml`." | YES (both hold) | NO | NA |
| R12 | 30d85d7 (2026-09-08) | "Run `just change <kind> "<body>"` to create a Trellis TOML fragment in `.changes/unreleased/` for user-facing changes. Omit entries for contributor-only tooling, CI, and internal documentation changes." | YES (both hold) | NO | NA |
| R13 | 30d85d7 (2026-09-08) | "Keep the existing kind-to-version rules in `gleam.toml`: Breaking is major, Added is minor, and the other kinds are patch." | NO (EC2 fails) | NO | NA |
| R14 | 30d85d7 (2026-09-08) | "Trellis generates `CHANGELOG.md` from `.changes/slate/v<version>.md`; do not edit the generated file to add entries." | NO (EC1 fails) | YES | NA |
| R15 | 358994d (2026-10-11) | "Do not add a root `.tool-versions` file; Cloudflare Workers Builds detects it and can fail before the website build starts." | NO (EC1 fails) | YES | NA |
| R16 | ef63e31 (2026-10-17) | "Use `assert` for boolean checks and `let assert` for pattern matches." | NO (EC2 fails) | NO | NA |
| R17 | ef63e31 (2026-10-17) | "Run one file with `gleam test -- test/set_test.gleam` or one test with `gleam test -- --test set_test.set_insert_lookup_test`." | YES (both hold) | NO | NA |
| R18 | ef63e31 (2026-10-17) | "Use `gleam test -- --seed 123` to repeat the same random order." | YES (both hold) | YES | NA |
| R19 | ef63e31 (2026-10-17) | "Keep the default sequential execution; tests change VM-wide state, so do not use `--workers`." | NO (EC2 fails) | YES | NA |
| R20 | a2a150e (2026-10-20) | "Keep reservations through actual DETS shutdown, including caller death." | NO (EC2 fails) | NO | NA |
| R21 | a2a150e (2026-10-20) | "Service failure blocks new opens until VM restart; do not restart it with empty state." | NO (EC1 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: A documentation audit found that CLAUDE.md listed `gleeunit` | 781b298 (2026-03-09) | acting: held by the agent | Explanation | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: Slate and the dotes example had data-loss risks and incorrec | a2a150e (2026-10-20) | acting: kept by the human (new rule) | Scope limit | Competence (project code) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R2 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R3 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R4 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R5 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R6 | None (censored) | a2a150e (2026-10-20) | 15 | 236 |
| R7 | Reversion | cf751c8 (2026-03-29) | 2 | 31 |
| R8 | None (censored) | a2a150e (2026-10-20) | 13 | 205 |
| R9 | None (censored) | a2a150e (2026-10-20) | 9 | 85 |
| R10 | None (censored) | a2a150e (2026-10-20) | 6 | 42 |
| R11 | None (censored) | a2a150e (2026-10-20) | 6 | 42 |
| R12 | None (censored) | a2a150e (2026-10-20) | 6 | 42 |
| R13 | None (censored) | a2a150e (2026-10-20) | 6 | 42 |
| R14 | None (censored) | a2a150e (2026-10-20) | 6 | 42 |
| R15 | None (censored) | a2a150e (2026-10-20) | 3 | 9 |
| R16 | None (censored) | a2a150e (2026-10-20) | 1 | 3 |
| R17 | None (censored) | a2a150e (2026-10-20) | 1 | 3 |
| R18 | None (censored) | a2a150e (2026-10-20) | 1 | 3 |
| R19 | None (censored) | a2a150e (2026-10-20) | 1 | 3 |
| R20 | None (censored) | a2a150e (2026-10-20) | 0 | 0 |
| R21 | None (censored) | a2a150e (2026-10-20) | 0 | 0 |
