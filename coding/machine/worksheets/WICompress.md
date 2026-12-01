# Machine worksheet — Weixi779/WICompress/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | e4232df (2026-06-22) | "Other agent-specific entry files should point here instead of duplicating the same instructions." | YES (both hold) | NO | YES |
| R2 | e4232df (2026-06-22) | "The core is UIKit-free, so the entire suite runs on `swift test` on macOS, including the real-image fixture tests. This is the fastest daily gate:" | YES (both hold) | YES | NA |
| R3 | e4232df (2026-06-22) | "Keep an iOS Simulator package test as the platform behavior gate before commits that touch the core, fixtures, Package manifest, or public API." | NO (EC2 fails) | YES | NA |
| R4 | e4232df (2026-06-22) | "Do not hardcode simulator names or OS versions; discover devices first and use the UDID:" | YES (both hold) | NO | NA |
| R5 | e4232df (2026-06-22) | "If the scheme changes, inspect it instead of guessing:" | YES (both hold) | NO | NA |
| R6 | e4232df (2026-06-22) | "`CODE_SIGNING_ALLOWED=NO` is required when testing SPM packages directly through `xcodebuild` to avoid CodeSign failures." | YES (both hold) | YES | NA |
| R7 | e4232df (2026-06-22) | "For the example app, use a generic simulator build destination:" | YES (both hold) | NO | NA |
| R8 | e4232df (2026-06-22) | "Load fixtures via `Bundle.module.url(forResource:withExtension:)` in tests." | YES (both hold) | NO | NA |
| R9 | 79c09a3 (2026-06-22) | "Use capitalized names for Swift/package roots (`Sources`, `Tests`, `Example`) and lowercase names for auxiliary repository directories (`docs`, `scripts`)." | YES (both hold) | NO | NA |
| R10 | 79c09a3 (2026-06-22) | "Use CodeGraph for structural questions:" | YES (both hold) | NO | YES (owner preference) |
| R11 | 79c09a3 (2026-06-22) | "Prefer `codegraph_context` first for architecture, feature, or bug-context questions." | YES (both hold) | NO | YES (owner preference) |
| R12 | 79c09a3 (2026-06-22) | "Prefer `codegraph_trace` for flow questions." | YES (both hold) | NO | YES (owner preference) |
| R13 | 79c09a3 (2026-06-22) | "Use `rg` for literal text, comments, log messages, or string contents." | YES (both hold) | NO | YES (owner preference) |
| R14 | 79c09a3 (2026-06-22) | "If CodeGraph reports pending sync for edited files, read those specific files directly before relying on the stale snippets." | YES (both hold) | NO | YES (owner preference) |
| R15 | 79c09a3 (2026-06-22) | "Start Swift source files with the standard repository header:   filename, code scope, `Created by weixi on YYYY/M/D.`, and a one-line   copyright + Apache-2.0 license notice. Skip this header in `Package.swift`,   where `// swift-tools-version` must stay first. Use this shape:" | NO (EC2 fails) | NO | NA |
| R16 | 79c09a3 (2026-06-22) | "Document public API with a single-sentence `///` summary. Skip it when the   signature is already self-explanatory." | NO (EC2 fails) | NO | YES (owner preference) |
| R17 | 79c09a3 (2026-06-22) | "Do not add `- Parameter` / `- Returns` / `- Throws` boilerplate unless it states   something the signature does not." | NO (EC1 fails) | NO | YES (owner preference) |
| R18 | 79c09a3 (2026-06-22) | "Comment the non-obvious *why* (rationale, platform quirks, gotchas), never the   *what*. If a comment just restates the code, delete it or rename the code." | NO (EC2 fails) | NO | NA |
| R19 | 79c09a3 (2026-06-22) | "No decorative ASCII banners, extra dates, or changelog comments in source." | NO (EC1 fails) | NO | NA |
| R20 | 79c09a3 (2026-06-22) | "Prefer a clearer name over a comment." | NO (EC2 fails) | NO | NA |
| R21 | 1946d8b (2026-07-10) | "Run `xcodebuild` from the package root; it resolves SPM packages directly, so no `-workspace` argument is needed (`.swiftpm/` is untracked local state)." | NO (EC2 fails) | YES | NA |
| R22 | 52dc855 (2026-07-31) | "Internal source directories use short lowercase responsibility names and are mapped to their Swift target names explicitly in `Package.swift`:" | NO (EC2 fails) | NO | YES |
| R23 | 52dc855 (2026-07-31) | "Nested organizational directories are also lowercase." | NO (EC2 fails) | NO | NA |
| R24 | 52dc855 (2026-07-31) | "Target names remain the module identity; physical directory names do not repeat the `WI` brand unless the directory is the public umbrella." | NO (EC1 fails) | NO | NA |
| R25 | 3529ff6 (2026-08-01) | "Internal source directories use short responsibility names and are mapped to their Swift target names explicitly in `Package.swift`:" | NO (EC2 fails) | NO | NA |
| R26 | dc04e17 (2026-08-01) | "Keep execution constraints here; keep evolving design rationale and complete architecture documentation under `docs/`." | NO (EC2 fails) | NO | NA |
| R27 | dc04e17 (2026-08-01) | "Prefer immutable public configuration values and construction-time   normalization when invalid numeric states do not need to interrupt execution." | NO (EC2 fails) | NO | NA |
| R28 | dc04e17 (2026-08-01) | "Treat 100 characters as a soft limit and 120 as a hard limit. Long indivisible   strings may exceed it." | NO (EC2 fails) | NO | NA |
| R29 | dc04e17 (2026-08-01) | "Keep a complete declaration, call, or other semantic unit on one line when it   fits and remains readable. Do not wrap merely because it has parameters." | NO (EC2 fails) | NO | NA |
| R30 | dc04e17 (2026-08-01) | "Keep single-argument calls on one line unless the argument is itself multiline   or a closure." | NO (EC2 fails) | NO | NA |
| R31 | dc04e17 (2026-08-01) | "When a declaration or call must wrap, put one parameter or argument per line   and place the closing delimiter consistently on its own line." | NO (EC2 fails) | NO | NA |
| R32 | dc04e17 (2026-08-01) | "Keep short ternary expressions on one line. Prefer Swift `if`/`switch`   expressions when a branch requires multiline formatting." | NO (EC2 fails) | NO | NA |
| R33 | dc04e17 (2026-08-01) | "Break fluent transformations before the leading dot when the chain communicates   distinct steps." | NO (EC2 fails) | NO | NA |
| R34 | dc04e17 (2026-08-01) | "Keep tests with the target they validate and load package fixtures through `Bundle.module`." | NO (EC2 fails) | NO | NA |
| R35 | dc04e17 (2026-08-01) | "Document public API with a concise `///` summary when the signature does not   already explain itself." | NO (EC2 fails) | NO | NA |
| R36 | dc04e17 (2026-08-01) | "Avoid `- Parameter`, `- Returns`, and `- Throws` boilerplate unless it adds   information absent from the signature." | NO (EC1 fails) | NO | NA |
| R37 | dc04e17 (2026-08-01) | "Keep dependencies one-way." | NO (EC2 fails) | NO | NA |
| R38 | dc04e17 (2026-08-01) | "Do not introduce mirrored Core models, global registries, public Pipeline stages, or a second execution owner." | NO (EC1 fails) | NO | NA |
| R39 | dc04e17 (2026-08-01) | "pure helpers receive only the values they need." | NO (EC2 fails) | NO | NA |
| R40 | dc04e17 (2026-08-01) | "Update the relevant decision document when a frozen contract changes." | YES (both hold) | NO | NA |
| R41 | dc04e17 (2026-08-01) | "Do not duplicate complete Process/Target flows or algorithm details in this file; a consolidated architecture document will replace the evolving design set after the refactor is complete." | NO (EC1 fails) | NO | NA |
| R42 | a40da29 (2026-08-02) | "Keep usage in README/DocC, migration in `docs/guides/`, and confirmed future work in `docs/ROADMAP.md`." | NO (EC2 fails) | NO | NA |
| R43 | a40da29 (2026-08-02) | "Refactoring retrospectives belong in a separate article rather than product documentation." | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | dc04e17 (2026-08-01) | 25 | 40 |
| R2 | Revision | dc04e17 (2026-08-01) | 25 | 40 |
| R3 | None (censored) | a40da29 (2026-08-02) | 27 | 41 |
| R4 | Revision | dc04e17 (2026-08-01) | 25 | 40 |
| R5 | None (censored) | a40da29 (2026-08-02) | 27 | 41 |
| R6 | None (censored) | a40da29 (2026-08-02) | 27 | 41 |
| R7 | Revision | dc04e17 (2026-08-01) | 25 | 40 |
| R8 | None (censored) | a40da29 (2026-08-02) | 27 | 41 |
| R9 | None (censored) | a40da29 (2026-08-02) | 26 | 41 |
| R10 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R11 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R12 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R13 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R14 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R15 | None (censored) | a40da29 (2026-08-02) | 26 | 41 |
| R16 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R17 | Reversion | dc04e17 (2026-08-01) | 24 | 40 |
| R18 | None (censored) | a40da29 (2026-08-02) | 26 | 41 |
| R19 | Revision | dc04e17 (2026-08-01) | 24 | 40 |
| R20 | None (censored) | a40da29 (2026-08-02) | 26 | 41 |
| R21 | None (censored) | a40da29 (2026-08-02) | 22 | 23 |
| R22 | Reversion | 3529ff6 (2026-08-01) | 5 | 1 |
| R23 | None (censored) | a40da29 (2026-08-02) | 9 | 2 |
| R24 | None (censored) | a40da29 (2026-08-02) | 9 | 2 |
| R25 | Revision | eeb84c0 (2026-08-01) | 1 | 0 |
| R26 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R27 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R28 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R29 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R30 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R31 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R32 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R33 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R34 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R35 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R36 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R37 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R38 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R39 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R40 | Revision | a40da29 (2026-08-02) | 2 | 1 |
| R41 | None (censored) | a40da29 (2026-08-02) | 2 | 1 |
| R42 | None (censored) | a40da29 (2026-08-02) | 0 | 0 |
| R43 | None (censored) | a40da29 (2026-08-02) | 0 | 0 |
