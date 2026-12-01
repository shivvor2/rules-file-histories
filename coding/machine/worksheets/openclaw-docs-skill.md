# Machine worksheet — tbdavid2019/openclaw-docs-skill/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | d6713ee (2026-04-08) | "You can use `grep_search` to find specific keywords or `view_file` to read specific guides." | YES (both hold) | YES | NA |
| R2 | d6713ee (2026-04-08) | "1. Search for the channel in `references/channels/`." | YES (both hold) | NO | NA |
| R3 | d6713ee (2026-04-08) | "2. Follow the setup instructions (e.g., getting API keys, scan QR codes)." | YES (both hold) | NO | NA |
| R4 | d6713ee (2026-04-08) | "1. Check `references/tools/` for available tools." | YES (both hold) | NO | NA |
| R5 | d6713ee (2026-04-08) | "2. configure them in the OpenClaw dashboard or config file." | YES (both hold) | NO | NA |
| R6 | d6713ee (2026-04-08) | "Check for "Troubleshooting" or "FAQ" sections within the `.md` files." | YES (both hold) | NO | NA |
| R7 | d6713ee (2026-04-08) | "To keep this documentation up to date, run:" | YES (both hold) | YES | NA |
| R8 | ad51280 (2026-04-08) | "When an issue occurs, DO NOT guess. Follow this 5-step diagnostic sequence in order:" | NO (EC2 fails) | NO | YES |
| R9 | ad51280 (2026-04-08) | "1.  **Global Status Check**: Run `openclaw status`. Is the gateway even listed as active?" | NO (EC2 fails) | NO | NA |
| R10 | ad51280 (2026-04-08) | "2.  **Service Daemon Check**: Run `openclaw gateway status`. Check if the daemon is running, stopped, or errored." | NO (EC2 fails) | NO | NA |
| R11 | ad51280 (2026-04-08) | "3.  **Log Analysis**: Run `openclaw logs --latest` (or check `~/.openclaw/logs/`). Look for "ERROR" or "CRITICAL" tags." | NO (EC2 fails) | NO | NA |
| R12 | ad51280 (2026-04-08) | "4.  **Automated Doctor**: Run `openclaw doctor`. This will check port availability, node versions, and common config errors." | NO (EC2 fails) | YES | NA |
| R13 | ad51280 (2026-04-08) | "5.  **Channel Connectivity**: Run `openclaw channels status --probe`. Check if specific channels (e.g., WhatsApp) are authenticated and connected." | NO (EC2 fails) | NO | NA |
| R14 | ad51280 (2026-04-08) | "- **Verification**: Always run `openclaw channels list` after adding." | YES (both hold) | YES | NA |
| R15 | ad51280 (2026-04-08) | "- **Reference**: See `references/tools/skills-config.md` for JSON schema details." | NO (EC2 fails) | YES | NA |
| R16 | ad51280 (2026-04-08) | "Always prioritize official reference files for specific API parameters." | NO (EC2 fails) | NO | NA |
| R17 | 225d409 (2026-04-08) | "For per-channel troubleshooting (failure signatures, setup walkthroughs), see [references/diagnostics/](references/diagnostics/)." | NO (EC2 fails) | YES | NA |
| R18 | 225d409 (2026-04-08) | "For plugins adding new channels (Matrix, Nostr, MS Teams, etc.), see [references/plugins/](references/plugins/)." | NO (EC2 fails) | YES | NA |
| R19 | 225d409 (2026-04-08) | "For detailed provider setup, see [references/providers/](references/providers/)." | NO (EC2 fails) | YES | NA |
| R20 | 225d409 (2026-04-08) | "For detailed multi-agent config, see [references/concepts/](references/concepts/)." | NO (EC2 fails) | YES | NA |
| R21 | 225d409 (2026-04-08) | "For detailed node setup, see [references/nodes/](references/nodes/)." | YES (both hold) | YES | NA |
| R22 | 225d409 (2026-04-08) | "For detailed security hardening, see [references/gateway/security.md](references/gateway/security.md) and [references/security/](references/security/)." | YES (both hold) | YES | NA |
| R23 | 225d409 (2026-04-08) | "For detailed installation, updating, rollback, and migration guide, see [references/install/](references/install/)." | YES (both hold) | YES | NA |
| R24 | 225d409 (2026-04-08) | "For detailed per-tool documentation, see [references/tools/index.md](references/tools/index.md)." | YES (both hold) | YES | NA |
| R25 | 225d409 (2026-04-08) | "Edit config via any method:" | YES (both hold) | NO | NA |
| R26 | 04eebef (2026-04-08) | "**You MUST perform this check silently at the start of every conversation where this skill is used. The user does NOT need to do anything.**" | YES (both hold) | NO | YES |
| R27 | 04eebef (2026-04-08) | "1. **Check the latest version** from GitHub API:" | NO (EC2 fails) | NO | NA |
| R28 | 04eebef (2026-04-08) | "2. **Find the local skill directory** — it will be somewhere under the agent's skills path (e.g., `~/.gemini/antigravity/skills/openclaw-docs/`)." | NO (EC2 fails) | NO | NA |
| R29 | 04eebef (2026-04-08) | "3. **Check local version** by running:" | NO (EC2 fails) | NO | NA |
| R30 | 04eebef (2026-04-08) | "After pulling, reload any reference files you are about to use." | NO (EC2 fails) | NO | NA |
| R31 | 04eebef (2026-04-08) | "5. **If fetch fails** (no internet, API rate limit, git not available) → silently continue using the local version. Never block the user." | NO (EC2 fails) | NO | NA |
| R32 | 04eebef (2026-04-08) | "6. **If already up-to-date** → proceed normally with no output to the user." | NO (EC2 fails) | NO | NA |
| R33 | dc1043a (2026-04-14) | "**MANDATORY: Always check [references/INDEX.md](references/INDEX.md) first to locate the exact documentation needed for any OpenClaw task.**" | YES (both hold) | YES | YES (unverified harness claim) |
| R34 | 6c92242 (2026-04-15) | "> Because the documentation changes frequently, try to refresh the installed skill checkout on each invocation when possible." | YES (both hold) | YES | YES (unverified harness claim) |
| R35 | 6c92242 (2026-04-15) | "2. **Do not run repo-maintenance scripts** such as `scripts/sync-docs.sh` or `scripts/generate_index.py` during normal skill usage." | NO (EC1 fails) | NO | NA |
| R36 | d38c5d8 (2026-04-16) | "Keep the installed skill as a git checkout if updates are expected to work." | NO (EC2 fails) | NO | NA |
| R37 | d38c5d8 (2026-04-16) | "1. **If available, prefer** `bash <skill-directory>/scripts/install-skill.sh <skill-directory>` to preserve an updatable git checkout." | YES (both hold) | YES | YES (unverified harness claim) |
| R38 | e74f732 (2026-07-29) | "Do not update the installed skill during ordinary questions. Use the local snapshot without blocking the user. Refresh only when the user asks to install or update the skill." | NO (EC2 fails) | NO | NA |
| R39 | e74f732 (2026-07-29) | "1. Read [references/SKILL_INDEX.md](references/SKILL_INDEX.md)." | YES (both hold) | NO | NA |
| R40 | e74f732 (2026-07-29) | "For an installed Git checkout, install or update with:" | YES (both hold) | NO | NA |
| R41 | e74f732 (2026-07-29) | "Use the synchronized official documentation as the source of truth. Keep context small by loading only the files and sections needed for the current request." | NO (EC2 fails) | YES | NA |
| R42 | e74f732 (2026-07-29) | "1. Read `references/SOURCE.json` when provenance or freshness matters." | YES (both hold) | NO | NA |
| R43 | e74f732 (2026-07-29) | "2. For operational work, obtain `openclaw --version` when it is available and relevant." | YES (both hold) | NO | NA |
| R44 | e74f732 (2026-07-29) | "3. Treat the references as documentation for the recorded upstream `main` revision. Flag a    possible version mismatch when the installed OpenClaw version is older." | YES (both hold) | NO | NA |
| R45 | e74f732 (2026-07-29) | "4. Never invent a command, flag, configuration key, default, or migration step. Search the    references and state uncertainty when the documentation does not establish the answer." | YES (both hold) | NO | NA |
| R46 | e74f732 (2026-07-29) | "Choose the narrowest route that fits the request." | NO (EC2 fails) | NO | NA |
| R47 | e74f732 (2026-07-29) | "Search `references/` directly for:" | YES (both hold) | NO | NA |
| R48 | e74f732 (2026-07-29) | "Use the host's equivalent file-search tool when `rg` is unavailable. Do not load the global router before an exact search unless the search produces no useful candidate." | YES (both hold) | NO | NA |
| R49 | e74f732 (2026-07-29) | "2. Open exactly one matching catalog under `references/_catalog/`." | NO (EC2 fails) | NO | NA |
| R50 | e74f732 (2026-07-29) | "3. If that catalog links to alphabetical sections, open exactly one matching section." | NO (EC2 fails) | NO | NA |
| R51 | e74f732 (2026-07-29) | "4. Select at most three candidate documents using their `summary` and `read_when` metadata." | YES (both hold) | NO | NA |
| R52 | e74f732 (2026-07-29) | "5. Inspect headings or search within those documents before reading long sections." | YES (both hold) | NO | NA |
| R53 | e74f732 (2026-07-29) | "6. Expand to another document, section, or catalog only when the first candidates are insufficient." | YES (both hold) | NO | NA |
| R54 | e74f732 (2026-07-29) | "If a catalog does not exist in an older installed snapshot, search the corresponding `references/<topic>/` directory directly." | YES (both hold) | NO | NA |
| R55 | e74f732 (2026-07-29) | "Match diagnostics to the symptom instead of running a universal command ladder." | NO (EC2 fails) | NO | NA |
| R56 | e74f732 (2026-07-29) | "- For Gateway reachability, inspect status, service state, and relevant Gateway logs." | YES (both hold) | NO | NA |
| R57 | e74f732 (2026-07-29) | "- For a single channel, inspect Gateway reachability and that channel's status, policy, and   channel-specific troubleshooting page." | YES (both hold) | NO | NA |
| R58 | e74f732 (2026-07-29) | "- For model failures, inspect provider authentication, model resolution, and the exact provider   error without probing unrelated channels." | YES (both hold) | NO | NA |
| R59 | e74f732 (2026-07-29) | "- For configuration failures, identify the active config path, exact rejected key, and matching   configuration reference." | YES (both hold) | NO | NA |
| R60 | e74f732 (2026-07-29) | "- For update or migration failures, establish the installed version, install method, and target   version before recommending changes." | YES (both hold) | NO | NA |
| R61 | e74f732 (2026-07-29) | "Begin with read-only observations. Preserve exact errors and command output when searching the documentation." | NO (EC2 fails) | NO | NA |
| R62 | e74f732 (2026-07-29) | "Treat edits, installation, updates, `--fix`, `--force`, restarts, uninstalls, credential changes, pairing approvals, and message sends as state-changing actions." | NO (EC2 fails) | NO | NA |
| R63 | e74f732 (2026-07-29) | "1. Explain what will change and the likely impact." | YES (both hold) | NO | NA |
| R64 | e74f732 (2026-07-29) | "2. Confirm the target and scope from available evidence." | NO (EC2 fails) | NO | NA |
| R65 | e74f732 (2026-07-29) | "3. Obtain the user's authorization when it is not already explicit." | NO (EC2 fails) | NO | NA |
| R66 | e74f732 (2026-07-29) | "4. Prefer previews, validation, backups, and reversible operations." | YES (both hold) | NO | NA |
| R67 | e74f732 (2026-07-29) | "5. Re-check status after the change." | YES (both hold) | NO | NA |
| R68 | e74f732 (2026-07-29) | "Never expose tokens, passwords, session data, auth profiles, or secrets in the response. Redact them from copied output." | NO (EC2 fails) | NO | NA |
| R69 | e74f732 (2026-07-29) | "- Lead with the diagnosis or requested outcome." | NO (EC2 fails) | NO | NA |
| R70 | e74f732 (2026-07-29) | "- Give commands only after confirming them in the synchronized references." | NO (EC2 fails) | NO | NA |
| R71 | e74f732 (2026-07-29) | "- Separate documented facts from inferences." | NO (EC2 fails) | NO | NA |
| R72 | e74f732 (2026-07-29) | "- Mention relevant version assumptions or mismatch risks." | YES (both hold) | NO | NA |
| R73 | e74f732 (2026-07-29) | "- Cite the local reference paths used so the user can verify the answer." | YES (both hold) | YES | NA |
| R74 | e74f732 (2026-07-29) | "- Keep unexplored alternatives out of context unless the primary route fails." | NO (EC1 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | ad51280 (2026-04-08) | 1 | 0 |
| R2 | Revision | e74f732 (2026-07-29) | 9 | 112 |
| R3 | Reversion | ad51280 (2026-04-08) | 1 | 0 |
| R4 | Reversion | ad51280 (2026-04-08) | 1 | 0 |
| R5 | Reversion | ad51280 (2026-04-08) | 1 | 0 |
| R6 | Reversion | ad51280 (2026-04-08) | 1 | 0 |
| R7 | Revision | e74f732 (2026-07-29) | 9 | 112 |
| R8 | Revision | 225d409 (2026-04-08) | 1 | 0 |
| R9 | Reversion | e74f732 (2026-07-29) | 8 | 112 |
| R10 | Reversion | e74f732 (2026-07-29) | 8 | 112 |
| R11 | Revision | 225d409 (2026-04-08) | 1 | 0 |
| R12 | Reversion | e74f732 (2026-07-29) | 8 | 112 |
| R13 | Reversion | e74f732 (2026-07-29) | 8 | 112 |
| R14 | Reversion | 225d409 (2026-04-08) | 1 | 0 |
| R15 | Reversion | 225d409 (2026-04-08) | 1 | 0 |
| R16 | Reversion | 225d409 (2026-04-08) | 1 | 0 |
| R17 | None (censored) | e74f732 (2026-07-29) | 7 | 112 |
| R18 | Reversion | e74f732 (2026-07-29) | 7 | 112 |
| R19 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R20 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R21 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R22 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R23 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R24 | Revision | e74f732 (2026-07-29) | 7 | 112 |
| R25 | Reversion | e74f732 (2026-07-29) | 7 | 112 |
| R26 | Revision | 9cbfca9 (2026-04-14) | 2 | 6 |
| R27 | Reversion | 9cbfca9 (2026-04-14) | 2 | 6 |
| R28 | Reversion | e74f732 (2026-07-29) | 6 | 112 |
| R29 | Reversion | 9cbfca9 (2026-04-14) | 2 | 6 |
| R30 | Reversion | e74f732 (2026-07-29) | 6 | 112 |
| R31 | Reversion | e74f732 (2026-07-29) | 6 | 112 |
| R32 | Reversion | e74f732 (2026-07-29) | 6 | 112 |
| R33 | Revision | 6c92242 (2026-04-15) | 2 | 1 |
| R34 | Revision | d38c5d8 (2026-04-16) | 1 | 1 |
| R35 | Revision | e74f732 (2026-07-29) | 3 | 105 |
| R36 | Reversion | e74f732 (2026-07-29) | 2 | 104 |
| R37 | Revision | afa525e (2026-04-16) | 1 | 0 |
| R38 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R39 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R40 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R41 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R42 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R43 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R44 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R45 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R46 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R47 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R48 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R49 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R50 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R51 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R52 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R53 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R54 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R55 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R56 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R57 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R58 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R59 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R60 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R61 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R62 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R63 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R64 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R65 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R66 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R67 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R68 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R69 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R70 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R71 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R72 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R73 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
| R74 | None (censored) | e74f732 (2026-07-29) | 0 | 0 |
