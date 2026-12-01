# Machine worksheet — YugantM/hvtracker/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 1d8a0ed (2026-05-23) | "State your assumptions explicitly. If uncertain, ask." | YES (both hold) | NO | YES (cost alone) |
| R2 | 1d8a0ed (2026-05-23) | "If multiple interpretations exist, present them - don't pick silently." | YES (both hold) | NO | YES (cost alone) |
| R3 | 1d8a0ed (2026-05-23) | "If a simpler approach exists, say so. Push back when warranted." | YES (both hold) | NO | YES (cost alone) |
| R4 | 1d8a0ed (2026-05-23) | "If something is unclear, stop. Name what's confusing. Ask." | YES (both hold) | NO | YES (cost alone) |
| R5 | 1d8a0ed (2026-05-23) | "No features beyond what was asked." | NO (EC1 fails) | NO | NA |
| R6 | 1d8a0ed (2026-05-23) | "No abstractions for single-use code." | NO (EC1 fails) | NO | NA |
| R7 | 1d8a0ed (2026-05-23) | "No "flexibility" or "configurability" that wasn't requested." | NO (EC1 fails) | NO | YES (cost alone) |
| R8 | 1d8a0ed (2026-05-23) | "No error handling for impossible scenarios." | NO (EC1 fails) | NO | YES (cost alone) |
| R9 | 1d8a0ed (2026-05-23) | "If you write 200 lines and it could be 50, rewrite it." | YES (both hold) | NO | YES (cost alone) |
| R10 | 1d8a0ed (2026-05-23) | "Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify." | YES (both hold) | NO | YES (cost alone) |
| R11 | 1d8a0ed (2026-05-23) | "Don't "improve" adjacent code, comments, or formatting." | NO (EC1 fails) | NO | NA |
| R12 | 1d8a0ed (2026-05-23) | "Don't refactor things that aren't broken." | NO (EC1 fails) | NO | YES (cost alone) |
| R13 | 1d8a0ed (2026-05-23) | "Match existing style, even if you'd do it differently." | NO (EC2 fails) | NO | NA |
| R14 | 1d8a0ed (2026-05-23) | "If you notice unrelated dead code, mention it - don't delete it." | YES (both hold) | NO | NA |
| R15 | 1d8a0ed (2026-05-23) | "Remove imports/variables/functions that YOUR changes made unused." | YES (both hold) | NO | YES (cost alone) |
| R16 | 1d8a0ed (2026-05-23) | "Don't remove pre-existing dead code unless asked." | NO (EC2 fails) | NO | NA |
| R17 | 1d8a0ed (2026-05-23) | "The test: Every changed line should trace directly to the user's request." | NO (EC2 fails) | NO | NA |
| R18 | 1d8a0ed (2026-05-23) | ""Add validation" → "Write tests for invalid inputs, then make them pass"" | NO (EC2 fails) | NO | NA |
| R19 | 1d8a0ed (2026-05-23) | ""Fix the bug" → "Write a test that reproduces it, then make it pass"" | NO (EC2 fails) | NO | NA |
| R20 | 1d8a0ed (2026-05-23) | ""Refactor X" → "Ensure tests pass before and after"" | NO (EC2 fails) | NO | NA |
| R21 | 1d8a0ed (2026-05-23) | "For multi-step tasks, state a brief plan:" | YES (both hold) | NO | YES (cost alone) |
| R22 | 1d8a0ed (2026-05-23) | "**Don't assume. Don't hide confusion. Surface tradeoffs.**" | YES (both hold) | NO | YES (cost alone) |
| R23 | 1d8a0ed (2026-05-23) | "**Minimum code that solves the problem. Nothing speculative.**" | NO (EC2 fails) | NO | NA |
| R24 | 1d8a0ed (2026-05-23) | "**Touch only what you must. Clean up only your own mess.**" | NO (EC1 fails) | NO | YES (cost alone) |
| R25 | 1d8a0ed (2026-05-23) | "**Define success criteria. Loop until verified.**" | NO (EC2 fails) | NO | NA |
| R26 | 1d8a0ed (2026-05-23) | "For trivial tasks, use judgment." | YES (both hold) | NO | NA |
| R27 | f814277 (2026-07-02) | "State assumptions; ask only when interpretations genuinely diverge." | YES (both hold) | NO | NA |
| R28 | f814277 (2026-07-02) | "trust it instead of re-discovering the repo; verify only what you change." | YES (both hold) | YES | NA |
| R29 | f814277 (2026-07-02) | "One task = one branch (`feat/<id>`) = one PR off latest `main`. `main` is   PR-only, squash-merge (linear history), 0 approvals required, CI not a gate." | YES (both hold) | YES | YES (cost alone) |
| R30 | f814277 (2026-07-02) | "**Merging ≠ deploying.** Deploy is manual `railway up` from a clean worktree.   NEVER deploy or run railway commands unless explicitly told." | NO (EC2 fails) | NO | YES (cost alone) |
| R31 | f814277 (2026-07-02) | "Never hand-edit generated output (`agents/`, `ecosystem/`, `org/`, `data/`,   `sitemap.xml`, `index.html`, `blog/`, `compare/*-vs-*/`, `changes/`) — change   the generator + re-render." | NO (EC2 fails) | NO | NA |
| R32 | f814277 (2026-07-02) | "Never change production rank without an evidence gate (Score Lab upset review);" | NO (EC2 fails) | NO | NA |
| R33 | f814277 (2026-07-02) | "scoring changes ship as separate visible slices, never silent reweights." | NO (EC2 fails) | NO | NA |
| R34 | f814277 (2026-07-02) | "Monetization on hold (visa): no billing/paid-tier code." | NO (EC1 fails) | YES | NA |
| R35 | f814277 (2026-07-02) | "`output/history/*.json` daily snapshots are irreplaceable IP — never delete." | NO (EC1 fails) | YES | NA |
| R36 | f814277 (2026-07-02) | "## Gates — every PR, all three green" | NO (EC2 fails) | NO | NA |
| R37 | f814277 (2026-07-02) | "`--render-only` churns generated artifacts; restore before committing:   `git checkout -- data/render_state.json og-v2.png`" | NO (EC2 fails) | YES | NA |
| R38 | f814277 (2026-07-02) | "## Map — grep, don't read wholesale" | NO (EC2 fails) | NO | NA |
| R39 | f814277 (2026-07-02) | "`fetch_and_build.py` (~280KB, ~6k lines) — the generator. NEVER read whole;   grep `def <name>`." | NO (EC2 fails) | NO | YES (cost alone) |
| R40 | f814277 (2026-07-02) | "## Now / next (update as milestones ship)" | YES (both hold) | NO | NA |
| R41 | dd0e4bf (2026-07-23) | "always verify with a `?cb=` query string" | NO (EC2 fails) | YES | NA |
| R42 | dd0e4bf (2026-07-23) | "Roster-batch WIP   sits in `git stash` ("roster-batch WIP") + untracked blog_static drafts/   candidates.json — do NOT commit or deploy those accidentally; deploy only   from a clean worktree (`git worktree add --detach <path> main`, link with   `railway link -p 336fa70c-… -e dfc35ffb-… -s web`, then `railway up   --detach`)." | NO (EC2 fails) | YES | NA |
| R43 | ecf5ef7 (2026-08-09) | "LESSON: the odometer's count-up animation must commit its value BEFORE   animating — `requestAnimationFrame` never fires in a hidden tab, which   silently froze the headline number while the rest of the page updated." | NO (EC2 fails) | YES | NA |
| R44 | 9d02249 (2026-09-23) | "One task = one branch = one PR off latest `main`. `main` is PR-only,   squash-merge (linear history). `main` == production (since #225)." | NO (EC2 fails) | YES | NA |
| R45 | 9d02249 (2026-09-23) | "**Merging ≠ deploying.** Deploy only when the owner says so, only from `main`,   following the runbook below. Never run mutating railway commands otherwise." | NO (EC2 fails) | NO | NA |
| R46 | 9d02249 (2026-09-23) | "No `<title>`/meta-description changes except as a deliberate, measured SEO   batch (the #114 churn lesson)." | NO (EC1 fails) | YES | NA |
| R47 | 9d02249 (2026-09-23) | "A snapshot that must not be compared against goes in   `PARTIAL_SNAPSHOT_DATES` (fetch_and_build.py, mirrored in app.py)." | NO (EC2 fails) | YES | NA |
| R48 | 9d02249 (2026-09-23) | "the render + validate_html smoke runs only on `main` — run it locally for   generator/template changes." | YES (both hold) | YES | NA |
| R49 | 9d02249 (2026-09-23) | "1. `git worktree add --detach ../hvtracker-deploy-<date> origin/main`; `cd` into it    (`railway up <path>` from outside uploads nothing)." | NO (EC2 fails) | YES | NA |
| R50 | 9d02249 (2026-09-23) | "2. `python scripts/predeploy_check.py .` — must print OK (image contents +    roster ≥ live `catalog_agents`)." | NO (EC2 fails) | NO | NA |
| R51 | 9d02249 (2026-09-23) | "3. Check `/healthz` `refresh_in_progress` is false — a deploy kills a running    refresh (that is how 22 Sep went wrong)." | NO (EC2 fails) | YES | NA |
| R52 | 9d02249 (2026-09-23) | "4. `railway up --detach --project 336fa70c-21a7-4524-984b-b6035ea42773    --environment production --service web`; poll `railway deployment list    --service web` until SUCCESS (`--ci` exits 1 on log-stream errors even when fine)." | NO (EC2 fails) | YES | NA |
| R53 | 9d02249 (2026-09-23) | "5. Verify: `/healthz` `scheduler_running: true` with `scheduled_jobs`; boot log    `[startup]` lines; later `/data/build_report.json` `board_invariant_violations: []`." | NO (EC2 fails) | NO | NA |
| R54 | 9d02249 (2026-09-23) | "6. Rollback: GraphQL `deploymentRedeploy(id: "<last good>")` re-runs the old    image; `railway redeploy` only re-runs the latest (possibly failed) one." | NO (EC2 fails) | YES | NA |
| R55 | 9d02249 (2026-09-23) | "`fetch_and_build.py` (~8k lines) — the generator. Grep `def <name>`." | YES (both hold) | NO | NA |
| R56 | 9d02249 (2026-09-23) | "Read the Actions log for exact numbers." | NO (EC2 fails) | YES | NA |
| R57 | 9d02249 (2026-09-23) | "Milestone history lives in `docs/changelog.md` — record new milestones there." | YES (both hold) | NO | NA |
| R58 | 9d5af0d (2026-09-24) | "Dark mode is opt-in per page (`<html class="theme-auto">`); audit contrast   before opting a page in." | NO (EC2 fails) | NO | NA |
| R59 | 9d5af0d (2026-09-24) | "Grade colours are literal hex, never tokens." | NO (EC2 fails) | NO | NA |
| R60 | f876682 (2026-10-02) | "**Listing batches PAUSED (2026-10-02, owner).** Google recrawls only ~27   sitemap URLs/day. A URL Inspection sweep on 2026-10-01 found 143 of 1,893   sitemap URLs never crawled ("URL is unknown" / "Discovered – currently not   indexed"), 22 of them from listing batches 1–2 (#296, #310); new rows only   lengthen that queue. Resume when the batch 1–2 agent pages show as indexed   in GSC URL Inspection and under ~2% of sitemap URLs are uncrawled (sweep:   ~/hv_marketing/data/indexing-2026-10-01/inspect_bulk.py). Roster removals   and fixes are not paused." | NO (EC1 fails) | YES | NA |
| R61 | d9264d7 (2026-10-02) | "A local render reports a board-churn invariant violation by design; check   production's `/data/build_report.json`, not the local one." | NO (EC2 fails) | YES | NA |
| R62 | 6a28773 (2026-10-03) | "Sitemap `<lastmod>` comes from a per-page content fingerprint (#314). Any   edit that changes every page of a type (a template line, sitewide markup)   re-dates all of them unless you also bump `LASTMOD_FP_VERSION`, whose   migration re-keys stored hashes on the first render and keeps the dates.   Wrapping new text in `<!--lastmod:skip-->` is not enough: the change of   surrounding whitespace counts (that re-dated 1,445 profiles on 3 Oct, #322)." | NO (EC2 fails) | YES | NA |
| R63 | 670c691 (2026-10-04) | "Before merging   a template change, run `python scripts/lastmod_diff.py`, which reports how   many pages of each type would get a new date." | YES (both hold) | YES | NA |
| R64 | 70ff756 (2026-10-09) | "**Listing batches: the owner lifted the 2026-10-02 pause for batch 3 on   2026-10-09** (37 rows, docs/research/new-listing-candidates-2026-10-08.md),   before its criterion was met (4 Oct sweep: 0 of 23 batch 1–2 profiles   indexed, 7.3% of sitemap URLs never crawled). Google recrawls only ~27   sitemap URLs/day, so new rows lengthen that queue. The criterion still   guides later batches: batch 1–3 pages indexed in GSC URL Inspection and   under ~2% of sitemap URLs uncrawled (weekly sweep: ~/hv_marketing/   indexing_check.py). Roster removals and fixes were never paused." | NO (EC1 fails) | YES | NA |
| R65 | 928f99d (2026-10-15) | "**and for batch 4 on 2026-10-15** (21 rows from weekly report #364,   docs/research/new-listing-candidates-2026-10-13.md), both before the   criterion was met (last full sweep 4 Oct: 0 of 23 batch 1–2 profiles" | NO (EC1 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: Agent sessions were re-discovering the repository every time | f814277 (2026-07-02) | checking: held by the agent (held by the agent (new rule)) | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: not stated | dd0e4bf (2026-07-23) | checking: held by the agent (held by the agent (new rule)) | Verification gate (standard) | Not stated (inferred) | Relationship | Partly | — |
| E3: The odometer headline silently froze in a hidden tab because | ecf5ef7 (2026-08-09) | acting: held by the agent (held by the agent (new rule)) | Promise | Competence (project code) | Project | Yes in the commit message | — |
| E4: not stated | 9d02249 (2026-09-23) | acting: held by the agent (held by the agent (conditional: deliberate, measured SEO batch; new rule)) | Scope limit | Not stated (inferred) | Relationship | Partly | — |
| E5: The 22 Sep deployment went wrong because a deploy killed a r | 9d02249 (2026-09-23) | checking: held by the agent (held by the agent (new rule)) | Verification gate | Competence (project code) | Project | Yes in the rule itself | — |
| E6: The original gates script skipped restoring files already ed | d9264d7 (2026-10-02) | checking: gated (automatic: pull-request CI) (held by the agent → gated (automatic: pull-request CI)) | Verification gate (migrated: pull-request CI) | Competence (tool) | Project | Yes in the commit message | — |
| E7: A 3 Oct change re-dated 1,445 profiles because surrounding w | 6a28773 (2026-10-03) | acting: held by the agent (held by the agent (new rule)) | Tempering | Competence (project code) | Project | Yes in the rule itself | — |
| E8: lastmod_diff.py caught a Jinja comment line in the same chan | 670c691 (2026-10-04) | checking: held by the agent (held by the agent (new rule)) | Verification gate | Competence (project code) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R2 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R3 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R4 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R5 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R6 | Revision | f814277 (2026-07-02) | 2 | 40 |
| R7 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R8 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R9 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R10 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R11 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R12 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R13 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R14 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R15 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R16 | Revision | f814277 (2026-07-02) | 2 | 40 |
| R17 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R18 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R19 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R20 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R21 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R22 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R23 | None (censored) | 928f99d (2026-10-15) | 25 | 145 |
| R24 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R25 | Revision | f814277 (2026-07-02) | 2 | 40 |
| R26 | Reversion | f814277 (2026-07-02) | 2 | 40 |
| R27 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R28 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R29 | Reversion | 9d02249 (2026-09-23) | 14 | 83 |
| R30 | Reversion | 9d02249 (2026-09-23) | 14 | 83 |
| R31 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R32 | Revision | 3cc3a6d (2026-07-03) | 7 | 0 |
| R33 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R34 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R35 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R36 | Revision | 9d02249 (2026-09-23) | 14 | 83 |
| R37 | Revision | d9264d7 (2026-10-02) | 19 | 91 |
| R38 | None (censored) | 928f99d (2026-10-15) | 23 | 104 |
| R39 | Reversion | 9d02249 (2026-09-23) | 14 | 83 |
| R40 | Revision | 9d02249 (2026-09-23) | 14 | 83 |
| R41 | Relocated | 9d02249 (2026-09-23) | 2 | 62 |
| R42 | Relocated | 9d02249 (2026-09-23) | 2 | 62 |
| R43 | Relocated | 9d02249 (2026-09-23) | 1 | 45 |
| R44 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R45 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R46 | Revision | c157d31 (2026-09-24) | 2 | 0 |
| R47 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R48 | Revision | d9264d7 (2026-10-02) | 5 | 8 |
| R49 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R50 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R51 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R52 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R53 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R54 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R55 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R56 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R57 | None (censored) | 928f99d (2026-10-15) | 9 | 21 |
| R58 | None (censored) | 928f99d (2026-10-15) | 8 | 21 |
| R59 | None (censored) | 928f99d (2026-10-15) | 8 | 21 |
| R60 | Reversion | 70ff756 (2026-10-09) | 4 | 7 |
| R61 | None (censored) | 928f99d (2026-10-15) | 4 | 13 |
| R62 | Revision | 670c691 (2026-10-04) | 1 | 0 |
| R63 | None (censored) | 928f99d (2026-10-15) | 2 | 10 |
| R64 | Reversion | 928f99d (2026-10-15) | 1 | 6 |
| R65 | None (censored) | 928f99d (2026-10-15) | 0 | 0 |
