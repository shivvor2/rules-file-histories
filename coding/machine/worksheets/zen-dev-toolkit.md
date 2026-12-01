# Machine worksheet — dilee/zen-dev-toolkit/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 7256bdd (2025-08-10) | "1. Create a new SwiftUI View in ContentView.swift or a separate file" | YES (both hold) | NO | NA |
| R2 | 7256bdd (2025-08-10) | "2. Add a new case to the Picker in ContentView" | YES (both hold) | NO | NA |
| R3 | 7256bdd (2025-08-10) | "3. Add the corresponding case in the switch statement" | YES (both hold) | NO | NA |
| R4 | 7256bdd (2025-08-10) | "4. Implement the tool's functionality following the JSONFormatterView pattern" | YES (both hold) | NO | NA |
| R5 | 7256bdd (2025-08-10) | "- Use `.buttonStyle(.borderedProminent)` for primary actions" | NO (EC2 fails) | NO | NA |
| R6 | 7256bdd (2025-08-10) | "- Use `.buttonStyle(.bordered)` for secondary actions" | NO (EC2 fails) | NO | YES |
| R7 | 7256bdd (2025-08-10) | "- Include copy/paste buttons for user convenience" | YES (both hold) | YES | YES |
| R8 | 7256bdd (2025-08-10) | "- Show validation feedback with visual indicators (checkmarks, error messages)" | YES (both hold) | NO | NA |
| R9 | 5697e9c (2025-08-10) | "- NEVER include any mentions of Claude, AI, or automated generation in commit messages" | NO (EC1 fails) | NO | NA |
| R10 | 5697e9c (2025-08-10) | "- Write commit messages as if they were written by a human developer" | NO (EC2 fails) | NO | NA |
| R11 | 5697e9c (2025-08-10) | "- Keep commit messages professional and focused solely on the changes made" | NO (EC2 fails) | NO | NA |
| R12 | 5697e9c (2025-08-10) | "- Use conventional commit format (feat:, fix:, docs:, etc.) when appropriate" | NO (EC2 fails) | NO | NA |
| R13 | 670f637 (2025-08-11) | "1. Go to https://appleid.apple.com/ (sign in with [email])" | YES (both hold) | NO | NA |
| R14 | 670f637 (2025-08-11) | "2. Navigate to Security section" | YES (both hold) | NO | NA |
| R15 | 670f637 (2025-08-11) | "3. Generate app-specific password for "ZenDevToolkit Notarization"" | NO (EC2 fails) | NO | NA |
| R16 | 670f637 (2025-08-11) | "4. Use this password as `APPLE_APP_PASSWORD`" | NO (EC2 fails) | NO | NA |
| R17 | 8d5a810 (2025-08-12) | "- `ZenDevToolkit/Info.plist`: Update both `CFBundleShortVersionString` (e.g., "1.0.1") and `CFBundleVersion` (e.g., "101")" | NO (EC2 fails) | NO | NA |
| R18 | 8d5a810 (2025-08-12) | "- `ZenDevToolkit.xcodeproj/project.pbxproj`: Update `MARKETING_VERSION` (this overrides Info.plist!)" | NO (EC2 fails) | YES | NA |
| R19 | 8d5a810 (2025-08-12) | "- Search for `MARKETING_VERSION = "x.x.x";` and update ALL occurrences (usually 6)" | NO (EC2 fails) | NO | NA |
| R20 | 8d5a810 (2025-08-12) | "- `README.md`: Update the version badge" | NO (EC2 fails) | NO | NA |
| R21 | 8d5a810 (2025-08-12) | "- `CHANGELOG.md`: Add new version section with release notes" | YES (both hold) | NO | NA |
| R22 | 8d5a810 (2025-08-12) | "- Move items from `[Unreleased]` to the new version section" | YES (both hold) | NO | NA |
| R23 | 8d5a810 (2025-08-12) | "- Update the comparison links at the bottom" | YES (both hold) | NO | NA |
| R24 | 8d5a810 (2025-08-12) | "3. **Commit Changes**:" | YES (both hold) | NO | NA |
| R25 | 8d5a810 (2025-08-12) | "4. **Create and Push Tag**:" | YES (both hold) | NO | NA |
| R26 | 8d5a810 (2025-08-12) | "- Only create the tag after all version updates are committed" | NO (EC2 fails) | NO | NA |
| R27 | 8d5a810 (2025-08-12) | "- Use semantic versioning (MAJOR.MINOR.PATCH)" | NO (EC2 fails) | NO | NA |
| R28 | 6128491 (2025-08-12) | "- Use `.github/RELEASE_TEMPLATE.md` as a guide" | YES (both hold) | NO | NA |
| R29 | 6128491 (2025-08-12) | "- Include both installation AND upgrade instructions" | YES (both hold) | NO | NA |
| R30 | 6128491 (2025-08-12) | "- Add checksums from the built artifacts" | YES (both hold) | NO | NA |
| R31 | 6128491 (2025-08-12) | "- Link to the full changelog" | YES (both hold) | NO | NA |
| R32 | 6128491 (2025-08-12) | "- Always include upgrade instructions for both Homebrew and direct download users" | YES (both hold) | NO | NA |
| R33 | 7d18fd6 (2025-08-16) | "- **App Store builds**: Auto-updater disabled (use Debug-AppStore or add DISABLE_AUTO_UPDATE flag)" | NO (EC2 fails) | YES | NA |
| R34 | 7d18fd6 (2025-08-16) | "- For regular development: Use the default `ZenDevToolkit` scheme (auto-updater enabled)" | NO (EC2 fails) | NO | NA |
| R35 | 7d18fd6 (2025-08-16) | "- For App Store testing: Use the `ZenDevToolkit` scheme with `Debug-AppStore` configuration" | NO (EC2 fails) | NO | NA |
| R36 | 2fab8f1 (2026-07-22) | "never edit project.pbxproj by hand" | NO (EC1 fails) | YES | NA |
| R37 | 2fab8f1 (2026-07-22) | "2. Add a `CompactToolButton` to the header row in ContentView and a case to its switch statement" | YES (both hold) | YES | NA |
| R38 | 2fab8f1 (2026-07-22) | "3. Append the tool's tag to `AppState.toolTags` in the same position as its header button (this drives the ⌘1–⌘9 shortcuts and tooltips)" | NO (EC2 fails) | YES | NA |
| R39 | 2fab8f1 (2026-07-22) | "The design language (exemplar: Base64View.swift — read it before styling anything):" | YES (both hold) | NO | NA |
| R40 | 2fab8f1 (2026-07-22) | "- The panel sits on a translucent `NSVisualEffectView` material (`VisualEffectBackground`); tool views must NOT set an opaque root background" | NO (EC1 fails) | YES | NA |
| R41 | 2fab8f1 (2026-07-22) | "- Mode/tab choices are native segmented `Picker`s (`.pickerStyle(.segmented)`, `.labelsHidden()`, `.fixedSize()` when compact); boolean options are small native checkboxes (`.toggleStyle(.checkbox)`, `.controlSize(.small)`, no icons in labels)" | NO (EC2 fails) | NO | NA |
| R42 | 2fab8f1 (2026-07-22) | "- Prefer live processing on input change over explicit action buttons; keep buttons only for genuine transformations (Format, Generate) as native `.borderedProminent`/`.bordered` — never full-width custom shapes" | NO (EC2 fails) | NO | NA |
| R43 | 2fab8f1 (2026-07-22) | "- Section labels: 11pt medium `.secondary`; utility actions (Paste/File/Clear/Save/Swap) are icon-only 12pt secondary buttons with `.help()` tooltips; at most ONE accent action per header row (usually Copy, icon + 11pt text)" | NO (EC2 fails) | NO | NA |
| R44 | 2fab8f1 (2026-07-22) | "- Content containers: `RoundedRectangle(cornerRadius: 8)` filled `Color.primary.opacity(0.04)` with a `Color.secondary.opacity(0.15)` hairline border; red border only for errors; success is a green checkmark icon in the header, never a green border" | NO (EC2 fails) | NO | NA |
| R45 | 2fab8f1 (2026-07-22) | "- Placeholders: system font 12 (monospace is for content only), `secondary.opacity(0.5)`, top-leading, no trailing "..."" | NO (EC2 fails) | NO | NA |
| R46 | 2fab8f1 (2026-07-22) | "- Rhythm: 16pt horizontal padding, section VStacks spacing 8, header rows `HStack(spacing: 10)`, top controls row `.padding(.top, 14).padding(.bottom, 10)`" | NO (EC2 fails) | NO | NA |
| R47 | 13a586d (2026-07-22) | "- `ZenDevToolkit.xcodeproj/project.pbxproj`: Update `CURRENT_PROJECT_VERSION` (this overrides Info.plist's `CFBundleVersion`! App Store validation rejects uploads whose build number doesn't increase)" | NO (EC2 fails) | YES | NA |
| R48 | 13a586d (2026-07-22) | "- Search for `CURRENT_PROJECT_VERSION = n;` and update ALL occurrences" | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: App Store validation rejected the 1.1.0 upload because the b | 13a586d (2026-07-22) | acting: held by the agent (new rule) | Promise (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 2fab8f1 (2026-07-22) | 11 | 346 |
| R2 | Reversion | 2fab8f1 (2026-07-22) | 11 | 346 |
| R3 | None (censored) | 13a586d (2026-07-22) | 12 | 346 |
| R4 | Revision | 2fab8f1 (2026-07-22) | 11 | 346 |
| R5 | Revision | 2fab8f1 (2026-07-22) | 11 | 346 |
| R6 | Reversion | 2fab8f1 (2026-07-22) | 11 | 346 |
| R7 | Reversion | 2fab8f1 (2026-07-22) | 11 | 346 |
| R8 | Revision | 2fab8f1 (2026-07-22) | 11 | 346 |
| R9 | None (censored) | 13a586d (2026-07-22) | 11 | 346 |
| R10 | None (censored) | 13a586d (2026-07-22) | 11 | 346 |
| R11 | None (censored) | 13a586d (2026-07-22) | 11 | 346 |
| R12 | None (censored) | 13a586d (2026-07-22) | 11 | 346 |
| R13 | None (censored) | 13a586d (2026-07-22) | 10 | 345 |
| R14 | None (censored) | 13a586d (2026-07-22) | 10 | 345 |
| R15 | None (censored) | 13a586d (2026-07-22) | 10 | 345 |
| R16 | None (censored) | 13a586d (2026-07-22) | 10 | 345 |
| R17 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R18 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R19 | Revision | 13a586d (2026-07-22) | 4 | 344 |
| R20 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R21 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R22 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R23 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R24 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R25 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R26 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R27 | None (censored) | 13a586d (2026-07-22) | 4 | 344 |
| R28 | None (censored) | 13a586d (2026-07-22) | 3 | 344 |
| R29 | None (censored) | 13a586d (2026-07-22) | 3 | 344 |
| R30 | None (censored) | 13a586d (2026-07-22) | 3 | 344 |
| R31 | None (censored) | 13a586d (2026-07-22) | 3 | 344 |
| R32 | None (censored) | 13a586d (2026-07-22) | 3 | 344 |
| R33 | None (censored) | 13a586d (2026-07-22) | 2 | 340 |
| R34 | None (censored) | 13a586d (2026-07-22) | 2 | 340 |
| R35 | None (censored) | 13a586d (2026-07-22) | 2 | 340 |
| R36 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R37 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R38 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R39 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R40 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R41 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R42 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R43 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R44 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R45 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R46 | None (censored) | 13a586d (2026-07-22) | 1 | 0 |
| R47 | None (censored) | 13a586d (2026-07-22) | 0 | 0 |
| R48 | None (censored) | 13a586d (2026-07-22) | 0 | 0 |
