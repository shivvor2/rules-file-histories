# Machine worksheet — qawolf/cli/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 4ca59fd (2026-04-07) | "bunx turbo run typecheck lint build  # all checks (cached, parallel)" | YES (both hold) | NO | NA |
| R2 | 4ca59fd (2026-04-07) | "Run a single test file with `bun run test <path>`." | YES (both hold) | NO | NA |
| R3 | 4ca59fd (2026-04-07) | "Place test files next to the code they test, named `*.test.ts`." | YES (both hold) | NO | NA |
| R4 | 4ca59fd (2026-04-07) | "`verbatimModuleSyntax` — use `import type` for type-only imports" | YES (both hold) | NO | NO (verified migration) |
| R5 | 4ca59fd (2026-04-07) | "Prefer string unions over enums" | YES (both hold) | NO | NA |
| R6 | 4ca59fd (2026-04-07) | "Prefer `undefined` over `null`" | YES (both hold) | NO | NO (verified migration) |
| R7 | 4ca59fd (2026-04-07) | "Colocate types with their domain (`commands/flows/` exports `FlowListItem`, not a shared types dir)" | YES (both hold) | NO | NA |
| R8 | 4ca59fd (2026-04-07) | "Organize directories by meaning, not by shape" | YES (both hold) | NO | NA |
| R9 | 4ca59fd (2026-04-07) | "Run `bun run lint:fix` and `bun run format` on changed files." | YES (both hold) | NO | NA |
| R10 | 4ca59fd (2026-04-07) | "Do not make cosmetic or stylistic changes to files unrelated to your task." | NO (EC1 fails) | NO | NA |
| R11 | 4ca59fd (2026-04-07) | "Conventional commits: `type(scope): description`" | NO (EC2 fails) | NO | NA |
| R12 | 4ca59fd (2026-04-07) | "**Types:** feat, fix, build, chore, docs, refactor, test" | NO (EC2 fails) | NO | NA |
| R13 | 4ca59fd (2026-04-07) | "**Scopes:** scaffold, auth, flows, runs, diff, pr, config, cli, lib, clients" | NO (EC2 fails) | NO | NA |
| R14 | 4ca59fd (2026-04-07) | "Imperative mood ("add", not "added")." | NO (EC2 fails) | NO | NA |
| R15 | 4ca59fd (2026-04-07) | "Subject line under 72 characters." | NO (EC2 fails) | NO | NA |
| R16 | 4ca59fd (2026-04-07) | "Do not modify `dist/` — it is build output" | NO (EC1 fails) | YES | NA |
| R17 | 4ca59fd (2026-04-07) | "Do not commit `.env` files or API keys" | NO (EC1 fails) | NO | NA |
| R18 | 4ca59fd (2026-04-07) | "Do not add dependencies without justification" | NO (EC2 fails) | NO | NA |
| R19 | 4ca59fd (2026-04-07) | "The CLI is a thin client — business logic belongs in the platform API, not here" | NO (EC2 fails) | YES | NA |
| R20 | 4ca59fd (2026-04-07) | "When adding a hacky workaround, add a `TODO TECH-0000` comment to track it" | YES (both hold) | YES | NA |
| R21 | 5a717dc (2026-04-08) | "File names use camelCase (`resolveAuth.ts`, not `resolve-auth.ts`)" | NO (EC2 fails) | NO | NO (verified migration) |
| R22 | a37883b (2026-05-01) | "bunx turbo run typecheck lint test build  # all checks (cached, parallel)" | YES (both hold) | NO | NA |
| R23 | 15f626c (2026-05-04) | "`verbatimModuleSyntax` — use `import type` for type-only imports" | NO (EC2 fails) | NO | NA |
| R24 | 15f626c (2026-05-04) | "Prefer `undefined` over `null`" | NO (EC2 fails) | NO | NA |
| R25 | 15f626c (2026-05-04) | "File names use camelCase (`resolveAuth.ts`, not `resolve-auth.ts`)" | NO (EC2 fails) | NO | NA |
| R26 | 15f626c (2026-05-04) | "Activate it once per clone with `bun install`." | YES (both hold) | YES | NA |
| R27 | 024c0c9 (2026-05-17) | "**`domains/`** holds bounded-context business logic; each domain may import `core/` and `shell/` but never a sibling domain." | NO (EC1 fails) | NO | NA |
| R28 | 20d59eb (2026-06-12) | "Never both for the same endpoint." | NO (EC1 fails) | NO | NA |
| R29 | 20d59eb (2026-06-12) | "See `.claude/rules/domain-structure.md` ("Adding a command") for the full decision rule." | YES (both hold) | YES | NA |
| R30 | c18ea31 (2026-09-02) | "`runnerSdk/` additionally may not import from `commands/` or from `bun`, since it is published and runs under Node." | NO (EC1 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: AGENTS.md contained stale paths, exports, and structure; its | cde7326 (2026-06-01) | acting: held by the agent | Explanation | Competence (instructions) | Relationship | Title only | — |
| E2: The rule named only `withContext`, so every authenticated co | 06a282d (2026-09-10) | choosing: held by the agent | Explanation | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 6b53d59 (2026-04-11) | 2 | 4 |
| R2 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R3 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R4 | Reversion | 15f626c (2026-05-04) | 4 | 27 |
| R5 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R6 | Reversion | 15f626c (2026-05-04) | 4 | 27 |
| R7 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R8 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R9 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R10 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R11 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R12 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R13 | Revision | cde7326 (2026-06-01) | 14 | 55 |
| R14 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R15 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R16 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R17 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R18 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R19 | None (censored) | daee0fd (2026-10-07) | 28 | 183 |
| R20 | Revision | 872ba5a (2026-05-17) | 10 | 40 |
| R21 | Reversion | 15f626c (2026-05-04) | 3 | 26 |
| R22 | None (censored) | daee0fd (2026-10-07) | 25 | 159 |
| R23 | None (censored) | daee0fd (2026-10-07) | 24 | 156 |
| R24 | None (censored) | daee0fd (2026-10-07) | 24 | 156 |
| R25 | None (censored) | daee0fd (2026-10-07) | 24 | 156 |
| R26 | None (censored) | daee0fd (2026-10-07) | 24 | 156 |
| R27 | None (censored) | daee0fd (2026-10-07) | 19 | 143 |
| R28 | Revision | 8f603dd (2026-07-10) | 1 | 28 |
| R29 | None (censored) | daee0fd (2026-10-07) | 12 | 117 |
| R30 | None (censored) | daee0fd (2026-10-07) | 2 | 35 |
