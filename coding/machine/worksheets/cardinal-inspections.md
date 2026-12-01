# Machine worksheet — Cardinal-1986/cardinal-inspections/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 3606fea (2026-07-27) | "Never put credentials in `index.html`, in a commit, or in a chat message. They go in Vercel env vars or GitHub secrets only. A Gemini key and a GitHub PAT have both been exposed in chat on this project — assume that mistake is easy to repeat and refuse to repeat it." | NO (EC2 fails) | YES | NA |
| R2 | 3606fea (2026-07-27) | "**When a gate goes red, first ask whether the test or the app is wrong.** Roughly half of all reds on this project were the test's fault." | YES (both hold) | YES | NA |
| R3 | 672bb57 (2026-07-29) | "**Prefer self-computing assertions** over hardcoded numbers, which are usually read off an already-patched tree:" | NO (EC2 fails) | YES | NA |
| R4 | 15a788d (2026-07-31) | "**Read the neighbours' selectors before adding a rule, and prove an override won in a real browser**" | NO (EC2 fails) | YES | NA |
| R5 | 44e6811 (2026-08-08) | "it must COPY into `oc-colors/<slug>/` rather than reference `photos/studio/*`, which is admin-only while Colors is all-staff." | NO (EC2 fails) | YES | NA |
| R6 | 5f81263 (2026-08-10) | "Ask who else uses the class *before* deciding the fix is small." | YES (both hold) | YES | NA |
| R7 | 5f81263 (2026-08-10) | "Collect every ground an ancestor actually paints — colour **and every gradient   stop** — and score against the **worst**." | NO (EC2 fails) | YES | NA |
| R8 | 29457c1 (2026-08-16) | "Count bare, then read the handful of hits and drop the prose." | NO (EC2 fails) | YES | NA |
| R9 | d7df303 (2026-07-31) | "**do not open that migration.**" | NO (EC1 fails) | YES | NA |
| R10 | 20384ef (2026-08-16) | "⚠ **Before merging ANY PR, run `python3 scripts/gate_ship.py <pr-number>`.**" | YES (both hold) | YES | NA |
| R11 | 20384ef (2026-08-16) | "⚠ **After a merged PR, restart the branch from the REMOTE default branch** —   `git fetch origin main && git checkout -B <branch> origin/main`." | NO (EC2 fails) | YES | NA |
| R12 | 26f17ee (2026-08-26) | "Use `--verbose` and check the exit code." | NO (EC2 fails) | YES | NA |
| R13 | 6ab2999 (2026-08-26) | "Private half → env var; public half → committed" | NO (EC2 fails) | YES | NA |
| R14 | 461a172 (2026-08-26) | "**DECIDED 26 Aug: do not sweep**, 60 MB is not worth 184 irreversible deletes on a never-validated script — revisit past ~500 MB" | NO (EC1 fails) | YES | NA |
| R15 | 3606fea (2026-07-27) | "**Never commit on red. Never hand over with a failing check.**" | NO (EC1 fails) | NO | NO (stated audit) |
| R16 | b448a91 (2026-08-26) | "**Run `sentinel.js` on every build that touches a screen. Hold the merge for it only when the build is ABOUT colour, theme or layout.** Everything else — wiring, notifications, an `/api` route, a doc fix — merges on the other gates when they are green, and anything the sentinel finds is carried into the next build." | NO (EC2 fails) | YES | NA |
| R17 | 672bb57 (2026-07-29) | "use `.maybeSingle()` wherever absence is legal." | NO (EC2 fails) | YES | NO (stated audit) |
| R18 | d7df303 (2026-07-31) | "**Still prefer `.maybeSingle()` in new code where absence is expected**" | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: A Gemini key and a GitHub PAT had both been exposed in chat  | 3606fea (2026-07-27) | acting: kept by the human | Scope limit | Competence (agent) | Relationship | Yes in the rule itself | — |
| E2: The label gate compared dates, so two builds in one day read | f43fa28 (2026-07-28) | checking: held by the agent | Promise | Integrity (agent) | Relationship | Yes in the rule itself | — |
| E3: Build 481 added an unprefixed CSS rule that lost to a neighb | 15a788d (2026-07-31) | checking: gated (automatic: real Chromium browser; new rule) | Verification gate | Competence (project code) | Project | Yes in the commit message | — |
| E4: Theo repeatedly reported light-mode ink left unreadable on t | 5f81263 (2026-08-10) | checking: gated (automatic: contrast.py or a real render) (held by the agent → gated (automatic: contrast.py or a real render)) | Verification gate (standard) | Competence (project code) | Project | Yes in the commit message | — |
| E5: CLAUDE.md wrongly said `.single()` throws on zero rows and i | d7df303 (2026-07-31) | acting: kept by the human (held by the agent → kept by the human) | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E6: Two bugs in the session's own harness produced confident wro | 72649db (2026-08-10) | checking: held by the agent | Promise | Competence (tool) | Project | Yes in the commit message | — |
| E7: The observer-counting pattern recommended by CLAUDE.md under | 29457c1 (2026-08-16) | checking: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E8: Ten `.single()` sites added since the prior audit had not be | 29457c1 (2026-08-16) | checking: held by the agent | Verification gate (standard) | Not stated (inferred) | Relationship | Yes in the commit message | — |
| E9: A PR green tick could belong to a different commit than its  | 20384ef (2026-08-16) | checking: gated (automatic: scripts/gate_ship.py; new rule) | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E10: Git printed `Everything up-to-date` after HTTP 403 refusals; | 26f17ee (2026-08-26) | checking: gated (automatic: Git exit status) | Verification gate (standard) | Competence (tool) | Project | Yes in the commit message | — |
| E11: `api/notify.js` carried a VAPID private key as a literal fal | 6ab2999 (2026-08-26) | acting: kept by the human | Scope limit | Competence (project code) | Project | Yes in the commit message | — |
| E12: The sentinel's full sweeps produced about one useful finding | b448a91 (2026-08-26) | choosing: gated (automatic: sentinel only for colour/theme/layout; other gates otherwise) (gated (automatic: sentinel for every screen build) → gated (automatic: sentinel only for colour/theme/layout; other gates otherwise)) | Gate removed or narrowed | Cost of the check (tool) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 4a86fa5 (2026-07-30) | 5 | 3 |
| R2 | Revision | f43fa28 (2026-07-28) | 1 | 1 |
| R3 | None (censored) | dcbefc9 (2026-09-22) | 51 | 55 |
| R4 | None (censored) | dcbefc9 (2026-09-22) | 41 | 53 |
| R5 | None (censored) | dcbefc9 (2026-09-22) | 33 | 45 |
| R6 | None (censored) | dcbefc9 (2026-09-22) | 25 | 43 |
| R7 | Revision | 72649db (2026-08-10) | 2 | 0 |
| R8 | None (censored) | dcbefc9 (2026-09-22) | 20 | 37 |
| R9 | Revision | 29457c1 (2026-08-16) | 25 | 16 |
| R10 | None (censored) | dcbefc9 (2026-09-22) | 19 | 37 |
| R11 | None (censored) | dcbefc9 (2026-09-22) | 19 | 37 |
| R12 | None (censored) | dcbefc9 (2026-09-22) | 13 | 27 |
| R13 | None (censored) | dcbefc9 (2026-09-22) | 12 | 27 |
| R14 | None (censored) | dcbefc9 (2026-09-22) | 11 | 27 |
| R15 | Reversion | b448a91 (2026-08-26) | 43 | 30 |
| R16 | None (censored) | dcbefc9 (2026-09-22) | 10 | 27 |
| R17 | Reversion | d7df303 (2026-07-31) | 6 | 2 |
| R18 | None (censored) | dcbefc9 (2026-09-22) | 45 | 53 |
