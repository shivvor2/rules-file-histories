# Machine worksheet — XeroAPI/xero-command-line/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 20eb046 (2026-03-23) | "You have access to the `xero` CLI — a command-line tool for the Xero accounting API using PKCE OAuth. Use it to read and write accounting data in the user's Xero organisation." | YES (both hold) | YES | NA |
| R2 | 20eb046 (2026-03-23) | "Most create/update commands need Xero GUIDs. Always list first to find IDs:" | YES (both hold) | YES | NA |
| R3 | 20eb046 (2026-03-23) | "Use this for multi-line-item resources." | NO (EC2 fails) | NO | NA |
| R4 | 20eb046 (2026-03-23) | "Manual journals require at least two journal lines (debit + credit). Always use `--file`." | NO (EC2 fails) | NO | NA |
| R5 | 20eb046 (2026-03-23) | "- Use `--json` and pipe to `jq` when you need to extract specific fields programmatically." | YES (both hold) | YES | YES (cost alone) |
| R6 | 20eb046 (2026-03-23) | "- Only draft invoices, quotes, and credit notes can be updated." | NO (EC1 fails) | NO | NA |
| R7 | 20eb046 (2026-03-23) | "- For multi-line-item creates, always use `--file` with a JSON payload." | NO (EC2 fails) | NO | NA |
| R8 | 20eb046 (2026-03-23) | "- Tax types vary by region. Run `xero tax-rates list` to see what's available." | YES (both hold) | YES | NA |
| R9 | 20eb046 (2026-03-23) | "- Account codes are needed for line items. Run `xero accounts list` to find them." | YES (both hold) | YES | NA |
| R10 | 308ec56 (2026-03-24) | "> **Note:** Xero's API requires `contact` and `date` on quote updates even though the CLI allows them to be omitted. If you get a validation error, ensure your update payload includes both fields." | NO (EC2 fails) | YES | NA |
| R11 | 70b527a (2026-03-26) | "**Note for Agent:** If the user is not logged in, you must instruct them to run `xero login` in their terminal manually, as it requires a browser-based OAuth flow that you cannot complete." | YES (both hold) | YES | NA |
| R12 | 67f464b (2026-05-18) | "By default, `xero login` requests broad read/write scopes. Override with `--scope` (space-separated API scopes) or `XERO_SCOPES` when the user's Xero wants to grant a narrower set — e.g. read-only dashboards." | YES (both hold) | YES | NA |
| R13 | 8b501ec (2026-04-14) | "- To attach a file: `xero <topic> attachments upload --<resource>-id <ID> --file <path>`. Run `list` first to get the resource ID, then `attachments list` to get attachment IDs for download." | NO (EC2 fails) | YES | NA |
| R14 | 376c196 (2026-05-11) | "1. **Confirm the active profile and organisation.** Run `xero org details` and show the user which organisation will be affected. Never assume the correct org is active." | NO (EC2 fails) | NO | NA |
| R15 | 376c196 (2026-05-11) | "2. **Use read-only commands first** to verify IDs and details (e.g. list contacts, invoices, accounts) before referencing them in a write." | NO (EC2 fails) | YES | NA |
| R16 | 376c196 (2026-05-11) | "3. **Show the user a summary** of what will be written — include the resource type, key fields, and target organisation — then **wait for explicit user approval** before executing the write command." | NO (EC2 fails) | NO | NA |
| R17 | 376c196 (2026-05-11) | "4. **Do not proceed** with the write unless the user confirms. A simple "yes" or "go ahead" is sufficient, but silence or ambiguity is not approval." | NO (EC1 fails) | NO | NA |
| R18 | 411f63a (2026-05-11) | "1. **Always run `xero org details` at the start of a session** and display the organisation name to the user before executing any other commands. Do not proceed until the user confirms this is the correct org." | NO (EC2 fails) | NO | NA |
| R19 | 411f63a (2026-05-11) | "2. **Use `-p <profile>` explicitly** when the user has specified or confirmed which profile/org to use. Do not silently rely on the default profile or environment variables without confirmation." | NO (EC2 fails) | NO | NA |
| R20 | 411f63a (2026-05-11) | "3. **Warn the user if `XERO_PROFILE` or `XERO_CLIENT_ID` environment variables are set**, as these silently override the default profile and may connect to an unintended organisation. Check with `echo $XERO_PROFILE $XERO_CLIENT_ID` if in doubt." | YES (both hold) | YES | NA |
| R21 | 411f63a (2026-05-11) | "4. **Never switch profiles or call `xero profile set-default`** without explicit user instruction. Changing the default profile affects all subsequent commands and other tools sharing the same config." | NO (EC1 fails) | YES | NA |
| R22 | 8def54f (2026-05-22) | "1. Prefer fixing the keychain: `sudo apt install gnome-keyring libsecret-tools dbus-x11`, start `gnome-keyring-daemon`, then `xero login` again." | YES (both hold) | NO | YES |
| R23 | 8def54f (2026-05-22) | "2. Or suggest `export XERO_KEY_STORAGE=file` before `xero login` (file key at `~/.config/xero-command-line/.encryption-key`, mode 0600)." | YES (both hold) | NO | YES |
| R24 | 8def54f (2026-05-22) | "3. For a **stronger** file-based option: `export XERO_TOKEN_PASSPHRASE='…'` (same value every session) before `xero login` — key is scrypt-derived, not stored in plaintext." | YES (both hold) | YES | YES |
| R25 | 8def54f (2026-05-22) | "Warn if `XERO_PROFILE`, `XERO_CLIENT_ID`, `XERO_KEY_STORAGE`, or `XERO_TOKEN_PASSPHRASE` are set — they change which profile or storage backend is used. Check with `echo $XERO_PROFILE $XERO_CLIENT_ID $XERO_KEY_STORAGE`." | YES (both hold) | YES | NA |
| R26 | 8def54f (2026-05-22) | "The CLI does **not** wipe `tokens.json` when decryption fails; instruct re-login only after the user confirms." | NO (EC2 fails) | NO | NA |
| R27 | 883c0e5 (2026-05-25) | "1. **Prefer fixing the keychain:** `sudo apt install gnome-keyring libsecret-tools dbus-x11`, start `gnome-keyring-daemon`, then `xero login` again." | YES (both hold) | NO | NA |
| R28 | 883c0e5 (2026-05-25) | "2. **Flaky keychain** (login OK, next command fails): `export XERO_KEYRING_FILE_BACKUP=1` before `xero login` — mirrors the key to `~/.config/xero-command-line/.encryption-key` (0600) for later reads. Opt-in; weaker than keychain-only." | YES (both hold) | YES | NA |
| R29 | 883c0e5 (2026-05-25) | "3. **No keychain:** `export XERO_KEY_STORAGE=file` before `xero login`." | YES (both hold) | NO | NA |
| R30 | 883c0e5 (2026-05-25) | "4. **Stronger file-based option:** `export XERO_TOKEN_PASSPHRASE='…'` (same value every session) — scrypt-derived key, not stored in plaintext." | YES (both hold) | YES | NA |
| R31 | 685d35d (2026-05-25) | "When you run **read/list commands** and need to parse the results yourself, prefer **`--toon`** over the default table, `--json`, or `--csv`. TOON (Token Oriented Object Notation) is a compact, LLM-friendly encoding — typically far fewer tokens than JSON — so it uses the context window and processing budget more efficiently." | YES (both hold) | YES | NA |
| R32 | 685d35d (2026-05-25) | "Use `--json` only when the user explicitly needs JSON (e.g. piping to `jq`) or a tool requires it." | NO (EC1 fails) | NO | NA |
| R33 | 685d35d (2026-05-25) | "Use the default table when presenting human-readable output to the user in chat." | NO (EC2 fails) | NO | NA |
| R34 | e9ac48c (2026-09-01) | "`invoices pdf` downloads the rendered invoice from Xero. It requires an explicit `--output <path>`; use `--output -` only when redirecting or piping binary stdout." | YES (both hold) | NO | NA |
| R35 | 9fecfbb (2026-09-17) | "If a command fails with an error saying the token cache is **corrupted** (`TokenCacheError`), that is not token expiry. Stop and tell the user: a backup exists at `~/.config/xero-command-line/tokens.json.bak` and can be restored over `tokens.json`. Do not run `xero login` or delete files unless the user asks." | YES (both hold) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: not stated | 376c196 (2026-05-11) | acting: gated (approval: explicit user) (held by the agent → gated (approval: explicit user)) | Scope limit | Not stated (inferred) | Relationship | Partly | — |
| E2: not stated | 411f63a (2026-05-11) | checking: gated (approval: user confirms correct org) (gated (approval: user confirms correct org) (new rule)) | Verification gate | Not stated (inferred) | Relationship | Partly | — |
| E3: Keyring read failures could leave WSL/SSH sessions unable to | 8def54f (2026-05-22) | acting: gated (approval: user) (gated (approval: user) (new rule)) | Scope limit | Competence (project code) | Project | Yes in the commit message | — |
| E4: Concurrent CLI processes could corrupt or overwrite the toke | 9fecfbb (2026-09-17) | acting: gated (approval: user) (gated (approval: user) (new rule)) | Scope limit | Competence (project code) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R2 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R3 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R4 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R5 | Revision | 685d35d (2026-05-25) | 12 | 63 |
| R6 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R7 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R8 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R9 | None (censored) | 9fecfbb (2026-09-17) | 14 | 178 |
| R10 | None (censored) | 9fecfbb (2026-09-17) | 13 | 177 |
| R11 | Revision | 67f464b (2026-05-18) | 6 | 53 |
| R12 | None (censored) | 9fecfbb (2026-09-17) | 5 | 122 |
| R13 | None (censored) | 9fecfbb (2026-09-17) | 9 | 156 |
| R14 | None (censored) | 9fecfbb (2026-09-17) | 8 | 129 |
| R15 | None (censored) | 9fecfbb (2026-09-17) | 8 | 129 |
| R16 | None (censored) | 9fecfbb (2026-09-17) | 8 | 129 |
| R17 | None (censored) | 9fecfbb (2026-09-17) | 8 | 129 |
| R18 | None (censored) | 9fecfbb (2026-09-17) | 7 | 129 |
| R19 | None (censored) | 9fecfbb (2026-09-17) | 7 | 129 |
| R20 | None (censored) | 9fecfbb (2026-09-17) | 7 | 129 |
| R21 | None (censored) | 9fecfbb (2026-09-17) | 7 | 129 |
| R22 | Reversion | 883c0e5 (2026-05-25) | 1 | 3 |
| R23 | Revision | 883c0e5 (2026-05-25) | 1 | 3 |
| R24 | Reversion | 883c0e5 (2026-05-25) | 1 | 3 |
| R25 | Revision | 883c0e5 (2026-05-25) | 1 | 3 |
| R26 | None (censored) | 9fecfbb (2026-09-17) | 4 | 118 |
| R27 | None (censored) | 9fecfbb (2026-09-17) | 3 | 115 |
| R28 | None (censored) | 9fecfbb (2026-09-17) | 3 | 115 |
| R29 | None (censored) | 9fecfbb (2026-09-17) | 3 | 115 |
| R30 | None (censored) | 9fecfbb (2026-09-17) | 3 | 115 |
| R31 | None (censored) | 9fecfbb (2026-09-17) | 2 | 115 |
| R32 | None (censored) | 9fecfbb (2026-09-17) | 2 | 115 |
| R33 | None (censored) | 9fecfbb (2026-09-17) | 2 | 115 |
| R34 | None (censored) | 9fecfbb (2026-09-17) | 1 | 16 |
| R35 | None (censored) | 9fecfbb (2026-09-17) | 0 | 0 |
