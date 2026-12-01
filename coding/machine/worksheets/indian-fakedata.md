# Machine worksheet — Abhay557/indian-fakedata/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 15aef5f (2026-08-07) | "Do not claim cross-runtime equivalence." | NO (EC1 fails) | YES | NA |
| R2 | 15aef5f (2026-08-07) | "## 7. Verification (run before declaring success)" | YES (both hold) | NO | NA |
| R3 | 15aef5f (2026-08-07) | "- ❌ Using `seed` as a float (`7.5`) — use ints or strings." | NO (EC2 fails) | NO | NA |
| R4 | 15aef5f (2026-08-07) | "- ❌ Expecting identical output between TS and Python for the same seed." | NO (EC1 fails) | NO | NA |
| R5 | 15aef5f (2026-08-07) | "- ❌ Assuming the package reads Excel/CSV at runtime — it does not." | NO (EC1 fails) | NO | NA |
| R6 | 15aef5f (2026-08-07) | "- ❌ Passing `--family` with `-f csv` — rejected; use json/jsonl." | NO (EC2 fails) | YES | NA |
| R7 | 15aef5f (2026-08-07) | "- ❌ Forgetting `include_probability_metrics=False` when compact output is wanted." | NO (EC2 fails) | YES | NA |
| R8 | 2d16608 (2026-08-23) | "- **Acceptable use:** testing, research, education, simulation only — never   fake IDs/KYC evasion, bot personas interacting with real humans,   disinformation, or presenting output as real-people data (see Acceptable Use   section in README)." | NO (EC1 fails) | NO | NA |
| R9 | 33fba79 (2026-08-23) | "Every export (JSON, JSONL, CSV) self-labels its data as fake — this is intentional and must not be removed." | NO (EC1 fails) | NO | NA |
| R10 | 960fb7c (2026-09-24) | "Validate before stripping." | YES (both hold) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R2 | Revision | ac701c8 (2026-08-16) | 1 | 9 |
| R3 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R4 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R5 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R6 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R7 | None (censored) | 86ab994 (2026-09-25) | 32 | 49 |
| R8 | None (censored) | 86ab994 (2026-09-25) | 29 | 33 |
| R9 | None (censored) | 86ab994 (2026-09-25) | 27 | 33 |
| R10 | None (censored) | 86ab994 (2026-09-25) | 18 | 1 |
