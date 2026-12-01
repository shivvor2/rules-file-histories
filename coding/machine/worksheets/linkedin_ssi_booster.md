# Machine worksheet — samjd-zz/linkedin_ssi_booster/.clinerules
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 169c9a4 (2026-03-14) | "- Always import services via `from services.X import Y` — never from root" | NO (EC2 fails) | NO | YES |
| R2 | 169c9a4 (2026-03-14) | "- Run all scripts from the **project root** so `services/` is on sys.path" | NO (EC2 fails) | YES | NA |
| R3 | 169c9a4 (2026-03-14) | "- Python 3.11+ syntax preferred" | NO (EC2 fails) | NO | NA |
| R4 | 169c9a4 (2026-03-14) | "- Type hints on all function signatures" | NO (EC2 fails) | NO | NA |
| R5 | 169c9a4 (2026-03-14) | "- Use `logging` (not `print`) for diagnostics — logger names match module name" | NO (EC2 fails) | YES | NA |
| R6 | 169c9a4 (2026-03-14) | "- No bare `except:` — always catch specific exception types" | NO (EC2 fails) | NO | NA |
| R7 | 169c9a4 (2026-03-14) | "- Constants in UPPER_SNAKE_CASE at module top" | NO (EC2 fails) | NO | NA |
| R8 | 169c9a4 (2026-03-14) | "- All secrets loaded via `python-dotenv` from `.env` (never hardcode keys)" | NO (EC2 fails) | NO | NA |
| R9 | 169c9a4 (2026-03-14) | "- `.env` is gitignored — use `.env.example` as template" | YES (both hold) | YES | NA |
| R10 | 169c9a4 (2026-03-14) | "- **Buffer**: GraphQL API at `https://api.buffer.com` — all calls through `BufferService._query()`" | NO (EC2 fails) | NO | YES |
| R11 | 169c9a4 (2026-03-14) | "- **Anthropic**: Use `ClaudeService` wrapper; default model is `claude-opus-4-5` unless cost-optimisation needed" | NO (EC2 fails) | NO | YES |
| R12 | 169c9a4 (2026-03-14) | "- Always handle API errors explicitly; surface meaningful messages to the logger" | NO (EC2 fails) | NO | NA |
| R13 | 169c9a4 (2026-03-14) | "- Prefer `--dry-run` flag pattern for destructive operations (no API calls)" | NO (EC2 fails) | NO | NA |
| R14 | 169c9a4 (2026-03-14) | "- Unit tests go in `tests/` (create if missing); name files `test_<module>.py`" | NO (EC2 fails) | NO | NA |
| R15 | 169c9a4 (2026-03-14) | "- Mock external API calls — never hit live Anthropic/Buffer in tests" | NO (EC2 fails) | NO | YES |
| R16 | 169c9a4 (2026-03-14) | "- Do not add `sys.path` hacks in source files — fix the package structure instead" | NO (EC2 fails) | NO | NA |
| R17 | 169c9a4 (2026-03-14) | "- Do not commit `.env` or any file containing API keys" | NO (EC1 fails) | NO | NA |
| R18 | 169c9a4 (2026-03-14) | "- Do not generate mock LinkedIn SSI data without a `# NOTE: mock data` comment" | NO (EC2 fails) | NO | NA |
| R19 | 55c78f6 (2026-03-14) | "- Always run `python -m py_compile <changed_files>` immediately after editing any `.py` file" | YES (both hold) | NO | NA |
| R20 | 55c78f6 (2026-03-14) | "- Fix all syntax errors before considering a task complete" | NO (EC2 fails) | NO | NA |
| R21 | b9db3b8 (2026-03-15) | "- Update `README.md` whenever you change how the tool is configured, how a feature works, or what env vars are required — keep the docs in sync with the code" | YES (both hold) | YES | NA |
| R22 | 4a36d3e (2026-05-02) | "- Always use absolute imports from the project root: `from services.X import Y`" | NO (EC2 fails) | NO | NA |
| R23 | 4a36d3e (2026-05-02) | "- **Buffer**: GraphQL API at `https://api.buffer.com` — all calls through `services/buffer_service.py`" | NO (EC2 fails) | NO | NA |
| R24 | 4a36d3e (2026-05-02) | "- Mock external API calls — never hit live Buffer/Ollama in tests" | NO (EC2 fails) | NO | NA |
| R25 | 4a36d3e (2026-05-02) | "- Use `pytest` for all tests; all new modules/functions require tests" | YES (both hold) | NO | NA |
| R26 | 4a36d3e (2026-05-02) | "- Update `docs/testing-and-dev.md` whenever the test count changes or new behaviour is covered" | YES (both hold) | NO | NA |
| R27 | c0d1d7d (2026-05-17) | "- Update relevant feature docs in `docs/features/` when implementing new subsystems" | YES (both hold) | NO | NA |
| R28 | c0d1d7d (2026-05-17) | "- Use `bash run.sh --profile core up -d` for standard operations (Ollama + Piper TTS + app)" | NO (EC2 fails) | NO | NA |
| R29 | c0d1d7d (2026-05-17) | "- Use `bash run.sh --profile full up -d` to include FLUX image generation (requires RTX 3060 12GB+)" | YES (both hold) | YES | NA |
| R30 | c0d1d7d (2026-05-17) | "- Database integration is optional — set `DATABASE_ENABLED=true` in `.env` to enable dual-write mode" | YES (both hold) | YES | NA |
| R31 | c0d1d7d (2026-05-17) | "- Set `DATABASE_ENABLED=false` in `.env` to revert to file-based storage (non-breaking rollback)" | YES (both hold) | YES | NA |
| R32 | c0d1d7d (2026-05-17) | "- Do not modify `docker-compose.yml` `OLLAMA_BASE_URL` override — it must be `http://ollama:11434` for Docker" | NO (EC1 fails) | YES | NA |
| R33 | c0d1d7d (2026-05-17) | "- Do not bypass the dual-write safety — PostgreSQL integration is opt-in via `DATABASE_ENABLED`" | NO (EC1 fails) | YES | NA |
| R34 | 6d68326 (2026-05-23) | "**Maximum file size: 300-500 lines per `.py` file**" | NO (EC2 fails) | NO | NA |
| R35 | 6d68326 (2026-05-23) | "- Any service module exceeding 500 lines MUST be refactored into a package structure" | NO (EC2 fails) | NO | NA |
| R36 | 6d68326 (2026-05-23) | "- Use package-based architecture with private modules (underscore prefix) + public API via `__init__.py`" | NO (EC2 fails) | NO | NA |
| R37 | 6d68326 (2026-05-23) | "- Each module should have a single, focused responsibility" | NO (EC2 fails) | NO | NA |
| R38 | 6d68326 (2026-05-23) | "- If a module approaches 500 lines, break it down further by extracting helpers, utilities, or sub-pipelines" | NO (EC2 fails) | NO | NA |
| R39 | 6d68326 (2026-05-23) | "- **No monolithic files** — maintainability and testability are top priorities" | NO (EC1 fails) | YES | NA |
| R40 | 6d68326 (2026-05-23) | "- When refactoring, maintain backward compatibility via re-exports in `__init__.py`" | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | 4a36d3e (2026-05-02) | 3 | 49 |
| R2 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R3 | Revision | 4a36d3e (2026-05-02) | 3 | 49 |
| R4 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R5 | Revision | 4a36d3e (2026-05-02) | 3 | 49 |
| R6 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R7 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R8 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R9 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R10 | Reversion | 4a36d3e (2026-05-02) | 3 | 49 |
| R11 | Reversion | 4a36d3e (2026-05-02) | 3 | 49 |
| R12 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R13 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R14 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R15 | Reversion | 4a36d3e (2026-05-02) | 3 | 49 |
| R16 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R17 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R18 | None (censored) | c96826c (2026-09-16) | 10 | 186 |
| R19 | None (censored) | c96826c (2026-09-16) | 9 | 186 |
| R20 | None (censored) | c96826c (2026-09-16) | 9 | 186 |
| R21 | None (censored) | c96826c (2026-09-16) | 8 | 185 |
| R22 | None (censored) | c96826c (2026-09-16) | 7 | 137 |
| R23 | None (censored) | c96826c (2026-09-16) | 7 | 137 |
| R24 | Revision | c0d1d7d (2026-05-17) | 1 | 15 |
| R25 | None (censored) | c96826c (2026-09-16) | 7 | 137 |
| R26 | None (censored) | c96826c (2026-09-16) | 7 | 137 |
| R27 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R28 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R29 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R30 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R31 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R32 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R33 | None (censored) | c96826c (2026-09-16) | 6 | 122 |
| R34 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R35 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R36 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R37 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R38 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R39 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
| R40 | None (censored) | c96826c (2026-09-16) | 5 | 116 |
