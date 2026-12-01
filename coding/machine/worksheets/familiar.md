# Machine worksheet — seethroughlab/familiar/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 65b404d (2025-12-28) | "1. Add extraction logic to `analysis.py` in `extract_features()`" | YES (both hold) | NO | NA |
| R2 | 65b404d (2025-12-28) | "3. Bump `ANALYSIS_VERSION` in `config.py` to re-analyze existing tracks" | YES (both hold) | YES | NA |
| R3 | 65b404d (2025-12-28) | "1. Define tool schema in `MUSIC_PLAYER_TOOLS` list in `llm.py`" | YES (both hold) | NO | NA |
| R4 | 65b404d (2025-12-28) | "2. Implement handler in `ToolExecutor` class" | YES (both hold) | NO | NA |
| R5 | 65b404d (2025-12-28) | "1. Create route in `backend/app/api/routes/`" | YES (both hold) | NO | NA |
| R6 | 65b404d (2025-12-28) | "2. Register router in `main.py`" | NO (EC2 fails) | NO | NA |
| R7 | 65b404d (2025-12-28) | "3. Use dependency injection from `deps.py` for DB/auth" | NO (EC2 fails) | NO | NA |
| R8 | 65b404d (2025-12-28) | "1. Add component in `frontend/src/components/Settings/`" | YES (both hold) | NO | NA |
| R9 | 65b404d (2025-12-28) | "2. Export from `Settings/index.tsx`" | NO (EC2 fails) | NO | YES |
| R10 | 65b404d (2025-12-28) | "3. Add to settings tabs in main Settings component" | NO (EC2 fails) | NO | NA |
| R11 | dc34dd5 (2025-12-31) | "- When fixing a bug, ask yourself: can we add a test that could have caught this?" | YES (both hold) | YES | NA |
| R12 | 4d4e3f1 (2026-01-02) | "1. Ensure backend is running: `cd backend && make run`" | NO (EC2 fails) | NO | NA |
| R13 | 4d4e3f1 (2026-01-02) | "2. Start frontend dev server: `cd frontend && npm run dev`" | NO (EC2 fails) | NO | NA |
| R14 | 4d4e3f1 (2026-01-02) | "3. Run screenshot script: `cd frontend && BASE_URL=http://localhost:5173 npm run screenshots`" | YES (both hold) | NO | NA |
| R15 | 4d4e3f1 (2026-01-02) | "1. Add a new test case to `screenshots.spec.ts`" | YES (both hold) | NO | NA |
| R16 | 4d4e3f1 (2026-01-02) | "2. Use the `selectBrowser()` helper to switch library views" | YES (both hold) | YES | NA |
| R17 | 4d4e3f1 (2026-01-02) | "3. Use `navigateToTab()` helper to switch between Library/Playlists/Settings/Visualizer" | YES (both hold) | YES | NA |
| R18 | 4d4e3f1 (2026-01-02) | "4. Update README.md to include the new screenshot" | YES (both hold) | NO | NA |
| R19 | 6995c37 (2026-01-05) | "**IMPORTANT:** Do NOT use the full Docker build + GitHub Actions workflow for iterative development - that takes ~1 hour per change. Use `make deploy-dev` instead." | YES (both hold) | YES | NA |
| R20 | 55017a0 (2026-02-06) | "1. Create file in `backend/migrations/versions/` named `YYYYMMDD_slug.py`" | NO (EC2 fails) | NO | NA |
| R21 | 55017a0 (2026-02-06) | "2. **Revision ID must be ≤32 characters** (alembic_version column limit)" | NO (EC2 fails) | YES | NA |
| R22 | 55017a0 (2026-02-06) | "3. Always use the `_column_exists()` guard pattern for idempotent migrations:" | YES (both hold) | YES | NA |
| R23 | 55017a0 (2026-02-06) | "4. Add corresponding field to the SQLAlchemy model in `models.py`" | YES (both hold) | NO | NA |
| R24 | 55017a0 (2026-02-06) | "- iOS Safari flexbox: nested `flex-1` inside `flex-col` needs explicit `min-h-0` for `overflow-y-auto` to work - add at every level of the flex chain" | YES (both hold) | YES | NA |
| R25 | b9865fb (2026-03-03) | "- Platform-specific code uses registration pattern — never import `@capacitor` packages in `@familiar/frontend`" | NO (EC1 fails) | NO | NA |
| R26 | d9efaeb (2026-07-26) | "**Architectural changes are made through ADRs in `docs/decisions/`. Read the relevant ones before changing anything they govern, and propose a new one before making a decision they don't cover.**" | YES (both hold) | NO | NA |
| R27 | d9efaeb (2026-07-26) | "- Filename `ADR-NNNN-kebab-case-title.md`; heading `# ADR-NNNN: Title Case`." | NO (EC2 fails) | NO | NA |
| R28 | d9efaeb (2026-07-26) | "- `Status:` (`proposed` → `accepted`; also `superseded by ADR-NNNN` / `rejected`) and `Date:` lines." | NO (EC2 fails) | NO | NA |
| R29 | d9efaeb (2026-07-26) | "- Sections in order: `## Context`, `## Decision` (numbered points once non-trivial),   `## Alternatives Considered`, `## Consequences` (bulleted, tagged **Positive** / **Tradeoff** /   **Follow-up**)." | NO (EC2 fails) | NO | NA |
| R30 | d9efaeb (2026-07-26) | "- The directory holds only ADRs — no README, no template file." | NO (EC1 fails) | NO | NA |
| R31 | d9efaeb (2026-07-26) | "1. **One decision per ADR**, decomposed so each can be planned, approved, and executed on its own.    Propose the set together; note the execution order, which often differs from the numbering." | NO (EC2 fails) | YES | NA |
| R32 | d9efaeb (2026-07-26) | "2. **New ADRs start `Status: proposed`** and flip to `accepted` only when that specific ADR is    approved. Never write one straight to `accepted`." | NO (EC2 fails) | NO | NA |
| R33 | d9efaeb (2026-07-26) | "3. **`## Alternatives Considered` must contain real rejected options with real reasons.** Strawmen    make the record worthless." | NO (EC2 fails) | YES | NA |
| R34 | d9efaeb (2026-07-26) | "4. **Verify every metric, file path, and line number cited** against the repo at write time. ADRs    are read months later as fact." | NO (EC2 fails) | YES | NA |
| R35 | d9efaeb (2026-07-26) | "5. **Record contradicted premises in `## Context`.** If investigation disproved the original    rationale, say so, so nobody re-derives it. See `ADR-0001` for an example." | YES (both hold) | YES | NA |
| R36 | d9efaeb (2026-07-26) | "6. **Never edit an accepted ADR's Decision to reflect a change of mind** — supersede it with a new    ADR and update the old one's `Status:`." | YES (both hold) | NO | NA |
| R37 | d9efaeb (2026-07-26) | "| 3 | `0007` | Must land before Swift consumes the API; the schema hardening is a prerequisite, not a cleanup. |" | NO (EC2 fails) | YES | NA |
| R38 | d9efaeb (2026-07-26) | "The ordering principle: **server-side work that every client inherits comes before client work**, and anything that accumulates data over time starts as early as possible." | NO (EC2 fails) | YES | NA |
| R39 | 5dc9564 (2026-08-01) | "Within `0016`, **Music Map comes before embedded Discover**: the two halves are independent, and the map is one self-contained screen against endpoints that already generate, while the embedding half carries point 4's rule that an embedded page must never construct a second audio engine." | NO (EC2 fails) | YES | NO (stated audit) |
| R40 | 12b7a40 (2026-08-01) | "**`ADR-0017` (`proposed`) must land before embedded Discover is built.** It extends `0016`. It began by recording that point 4's conclusion — forbid playback, and no second engine is constructed — did not hold, because seven capability helpers constructed one without playing anything. That cause has since been fixed, and the ADR records both that and why it still stands: **Discover itself plays music** (`DiscoverTrackList` drives `playerStore`), so an embedded copy has real construction paths, and the bridge has to catch every one. The **null audio engine** on its own entry point is what makes a missed intent inert rather than a second engine." | NO (EC2 fails) | YES | NO (stated audit) |
| R41 | ebd4aa4 (2026-08-03) | "Worth knowing before adding anything to the embedded page: check what the affordance reaches, not just that it renders. The ADR's own record carries the detail." | NO (EC2 fails) | NO | NA |
| R42 | ebd4aa4 (2026-08-03) | "**The bridge stays at two messages.** Do not add a third for this." | NO (EC1 fails) | NO | NA |
| R43 | 2252b9a (2026-08-08) | "2. **Add a typed column** to `TrackAnalysis` in `backend/app/db/models/tracks.py`, list it in    `ANALYSIS_FEATURE_COLUMNS`, and write an Alembic migration. Features were promoted out of JSONB    into typed columns — a new feature that skips this is computed and then silently dropped" | YES (both hold) | YES | NA |
| R44 | 2252b9a (2026-08-08) | "4. Re-analysis only happens during a **library sync** — nothing is scheduled. Budget for it: one    worker, a fresh interpreter per track, and an 8-hour cap on the features phase, so a large    library takes several consecutive syncs. See `VERSIONING.md`" | YES (both hold) | YES | NA |
| R45 | 4979101 (2026-08-23) | "**Against a server you do not own, run with a config that has no `globalSetup`.** The repo config's `e2e/global-setup.ts` POSTs `/api/v1/library/sync` — fine against CI fixtures, a write against anyone else's server." | NO (EC2 fails) | YES | NA |
| R46 | 4979101 (2026-08-23) | "3. Use the file's `takeScreenshot()`, which waits for spinners and "Loading…" to clear. **Do not use    `waitForContentReady({ images: true })`** — it does not honour the timeout it is given while a    page is re-rendering (asked for 8s, measured at 27s)." | NO (EC2 fails) | YES | NA |
| R47 | 8866991 (2026-08-26) | "**Read both ADRs' own record of what drifted under them before working from their line numbers.**" | NO (EC2 fails) | NO | NA |
| R48 | 8866991 (2026-08-26) | "**do not write a range parser** — `app/api/streaming.py`'s `stream_file` exists and its docstring records the incident the hand-rolled one caused" | NO (EC1 fails) | YES | NA |
| R49 | 8866991 (2026-08-26) | "**do not add `videos` to the generator's `tags:`** — the filter keys are a union, so the tag re-admits the stream the ADR deliberately leaves hand-written (name the five JSON operations instead, per ADR-0031)" | NO (EC2 fails) | YES | NA |
| R50 | 58d05ec (2026-09-14) | "If you find yourself adding a `shutil.move` for downloads, read 0117's Alternatives first." | NO (EC2 fails) | NO | NA |
| R51 | 6db1a2f (2026-09-18) | "4. `cd backend && make openapi && make contract-lock`, then `pnpm generate:api` from the root — the    web client is generated from `backend/openapi.json` (ADR-0129) and CI fails if either is stale." | NO (EC2 fails) | YES | NA |
| R52 | 6db1a2f (2026-09-18) | "Wrap the generated operation in a feature adapter under `packages/frontend/src/api/`; nothing    under `components/`, `panels/`, `screens/` or `app/` may import `@familiar/api-client`    (`check:boundaries` enforces it)." | NO (EC2 fails) | YES | NA |
| R53 | 6db1a2f (2026-09-18) | "5. If a client must *act* on a new error — not just show it — give the exception an `ErrorCode`    (`app/api/exceptions.py`) and document it in `docs/ERROR-CONTRACTS.md`. Clients switch on    `code`, never on `message`." | YES (both hold) | NO | NA |
| R54 | d0202fe (2026-09-19) | "1. Decide the unit it belongs to: the collection → Library, the pipeline → Analysis, the    installation → Server. A provider is one card under Server → Providers, never a new section." | NO (EC2 fails) | NO | NA |
| R55 | d0202fe (2026-09-19) | "2. Add the section to `SECTIONS` in `packages/frontend/src/app/routes.ts` — its path is its route." | NO (EC2 fails) | NO | NA |
| R56 | d0202fe (2026-09-19) | "3. Mount it in `app/App.tsx` under that destination's `<SectionLayout>`, with an **absolute** path    (`navigationIntegrity.test.ts` reads `path="/…"` from that file and checks every rail link)." | NO (EC2 fails) | YES | NA |
| R57 | d0202fe (2026-09-19) | "4. The component uses `SectionPage` from `screens/AdminPage.tsx`; the layout owns the `<h2>`." | NO (EC2 fails) | NO | NA |
| R58 | 150dc2f (2026-09-19) | "| Is this machine set up? | `make doctor`; `make check` before a PR |" | YES (both hold) | YES | NA |
| R59 | 766da71 (2026-09-29) | "Two earlier drafts, a server inside the player, were reversed; 0131's Context says why, so do not rebuild them." | NO (EC1 fails) | YES | NA |
| R60 | 308aa4f (2026-10-01) | "Do not re-add the App Sandbox without reading 0140." | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: The tracks table was missing the analysis_error, analysis_fa | dc34dd5 (2025-12-31) | checking: held by the agent (new rule) | Promise | Competence (project code) | Project | Yes in the commit message | — |
| E2: ADR-0016 point 4 falsely assumed that forbidding playback pr | 12b7a40 (2026-08-01) | acting: gated (approval: ADR-0017, new rule) | Scope limit (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E3: Three embedded-surface defects were affordances whose destin | ebd4aa4 (2026-08-03) | checking: held by the agent (new rule) | Verification gate | Competence (project code) | Project | Yes in the commit message | — |
| E4: Both substantive audio-feature steps were false: features no | 2252b9a (2026-08-08) | acting: held by the agent | Promise (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E5: The screenshot instructions named a nonexistent selectBrowse | 4979101 (2026-08-23) | checking: held by the agent | Verification gate (+ scope limit + explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E6: ADR-0085/0086 were drafted against files since deleted and c | 8866991 (2026-08-26) | checking: held by the agent (new rule) | Verification gate (+ scope limit + explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E7: ADR-0116's proposed post-download move-and-sync conflicted w | 58d05ec (2026-09-14) | acting: gated (read ADR-0117 Alternatives, new rule) | Verification gate (+ scope limit) | Design conflict (instructions) | Project | Yes in the commit message | — |
| E8: Pytest used the development database by default while async_ | 0e762a3 (2026-09-17) | checking: gated (automatic: rootdir conftest.py TEST_DATABASE_URL/_test validation) (held by the agent → gated (automatic: rootdir conftest.py TEST_DATABASE_URL/_test validation)) | Verification gate (migrated: rootdir conftest.py TEST_DATABASE_URL/_test validation) | Competence (project code) | Project | Yes in the commit message | — |
| E9: The profile-invalidation interceptor searched detail althoug | 6db1a2f (2026-09-18) | checking: gated (automatic: CI generated-client/contract checks and check:boundaries, new rule) | Verification gate (+ scope limit + explanation) | Competence (tool) | Project | Yes in the commit message | — |
| E10: scripts/check_docs.py found six wrong claims in START-HERE.m | 150dc2f (2026-09-19) | checking: held by the agent (new rule) | Verification gate | Competence (instructions) | Relationship | Yes in the commit message | — |
| E11: The first real install failed because macOS would not let a  | 308aa4f (2026-10-01) | acting: gated (read ADR-0140, new rule) | Verification gate (+ scope limit + explanation) | Design conflict (tool) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 2252b9a (2026-08-08) | 24 | 223 |
| R2 | Revision | 2252b9a (2026-08-08) | 24 | 223 |
| R3 | Revision | 55017a0 (2026-02-06) | 6 | 40 |
| R4 | Revision | 55017a0 (2026-02-06) | 6 | 40 |
| R5 | None (censored) | d8c6558 (2026-10-05) | 65 | 281 |
| R6 | None (censored) | d8c6558 (2026-10-05) | 65 | 281 |
| R7 | None (censored) | d8c6558 (2026-10-05) | 65 | 281 |
| R8 | Revision | b9865fb (2026-03-03) | 8 | 65 |
| R9 | Reversion | d0202fe (2026-09-19) | 45 | 265 |
| R10 | Revision | d0202fe (2026-09-19) | 45 | 265 |
| R11 | None (censored) | d8c6558 (2026-10-05) | 63 | 278 |
| R12 | Revision | 4979101 (2026-08-23) | 24 | 233 |
| R13 | Revision | b9865fb (2026-03-03) | 4 | 60 |
| R14 | Revision | 12701bc (2026-02-16) | 3 | 45 |
| R15 | Revision | 4979101 (2026-08-23) | 24 | 233 |
| R16 | Revision | 4979101 (2026-08-23) | 24 | 233 |
| R17 | Revision | 859a71f (2026-04-20) | 7 | 108 |
| R18 | None (censored) | d8c6558 (2026-10-05) | 61 | 276 |
| R19 | None (censored) | d8c6558 (2026-10-05) | 60 | 273 |
| R20 | None (censored) | d8c6558 (2026-10-05) | 59 | 241 |
| R21 | None (censored) | d8c6558 (2026-10-05) | 59 | 241 |
| R22 | Revision | 827d5a1 (2026-03-18) | 3 | 40 |
| R23 | Revision | d9efaeb (2026-07-26) | 6 | 170 |
| R24 | None (censored) | d8c6558 (2026-10-05) | 59 | 241 |
| R25 | Revision | 3e7e41f (2026-08-16) | 19 | 166 |
| R26 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R27 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R28 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R29 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R30 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R31 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R32 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R33 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R34 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R35 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R36 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R37 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R38 | None (censored) | d8c6558 (2026-10-05) | 53 | 71 |
| R39 | Reversion | ebd4aa4 (2026-08-03) | 7 | 2 |
| R40 | Reversion | 059ef92 (2026-08-01) | 1 | 0 |
| R41 | None (censored) | d8c6558 (2026-10-05) | 44 | 63 |
| R42 | None (censored) | d8c6558 (2026-10-05) | 44 | 63 |
| R43 | None (censored) | d8c6558 (2026-10-05) | 41 | 58 |
| R44 | None (censored) | d8c6558 (2026-10-05) | 41 | 58 |
| R45 | None (censored) | d8c6558 (2026-10-05) | 37 | 43 |
| R46 | None (censored) | d8c6558 (2026-10-05) | 37 | 43 |
| R47 | None (censored) | d8c6558 (2026-10-05) | 36 | 40 |
| R48 | None (censored) | d8c6558 (2026-10-05) | 36 | 40 |
| R49 | None (censored) | d8c6558 (2026-10-05) | 36 | 40 |
| R50 | None (censored) | d8c6558 (2026-10-05) | 34 | 21 |
| R51 | None (censored) | d8c6558 (2026-10-05) | 21 | 17 |
| R52 | None (censored) | d8c6558 (2026-10-05) | 21 | 17 |
| R53 | None (censored) | d8c6558 (2026-10-05) | 21 | 17 |
| R54 | None (censored) | d8c6558 (2026-10-05) | 20 | 16 |
| R55 | None (censored) | d8c6558 (2026-10-05) | 20 | 16 |
| R56 | None (censored) | d8c6558 (2026-10-05) | 20 | 16 |
| R57 | None (censored) | d8c6558 (2026-10-05) | 20 | 16 |
| R58 | None (censored) | d8c6558 (2026-10-05) | 18 | 16 |
| R59 | None (censored) | d8c6558 (2026-10-05) | 16 | 6 |
| R60 | None (censored) | d8c6558 (2026-10-05) | 4 | 4 |
