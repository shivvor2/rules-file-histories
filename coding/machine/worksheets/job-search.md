# Machine worksheet — zaheer037/job-search/.agents/skills/interview/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 75fbfc5 (2026-07-08) | "The bridge between them is consistency: the interviewer has read the submitted CV and cover letter, so everything prepared here must match what those documents claim." | NO (EC2 fails) | YES | NA |
| R2 | 75fbfc5 (2026-07-08) | "Follow these steps **in order**." | NO (EC2 fails) | NO | NA |
| R3 | 75fbfc5 (2026-07-08) | "- **With an argument:** match against `job_search_tracker.csv` rows (case-insensitive on company, then role). One match → proceed. Several → list and ask. None → this application isn't tracked; suggest `/outcome <company>` to register it first, or accept the posting and role details directly if the user wants to prep anyway." | YES (both hold) | YES | NA |
| R4 | 75fbfc5 (2026-07-08) | "- **Without an argument:** list tracker rows whose status suggests a live process (`interview`, `offer`, or recently `applied`) and ask which one. If the tracker is empty, ask for the company, role, and posting." | YES (both hold) | NO | NA |
| R5 | 75fbfc5 (2026-07-08) | "v1 preps for a **specific application**. Generic no-target practice is out of scope - if asked, prep against a real tracked application instead." | NO (EC2 fails) | NO | NA |
| R6 | 75fbfc5 (2026-07-08) | "Feedback from stage N is the highest-value input for stage N+1 prep." | NO (EC1 fails) | YES | NA |
| R7 | 75fbfc5 (2026-07-08) | "2. **Fallbacks** (the application may predate `/outcome`): posting via WebFetch on the tracker row's `source` URL, or ask the user to paste it; CV via `cv/main_<company>.tex` and cover letter via `cover_letters/cover_<company>_*.tex`. State plainly which context is missing rather than guessing - and suggest `/outcome <company>` to build the archive for next time." | YES (both hold) | YES | YES |
| R8 | 75fbfc5 (2026-07-08) | "3. **Ask the user what this interview is** (skip anything `outcome.md` already records): stage (phone screen / technical / case / final round), date, format (phone, video, onsite), and who is interviewing (names and titles, if known)." | YES (both hold) | NO | NA |
| R9 | 75fbfc5 (2026-07-08) | "4. **Read the frameworks once** - do not re-read them in later steps:" | NO (EC2 fails) | NO | NA |
| R10 | 75fbfc5 (2026-07-08) | "Execute the Company Research Checklist that `04-job-evaluation.md` defines: company website (mission, values, recent news), review sites, LinkedIn (team size, recent hires), and media coverage (growth, restructuring, workplace issues)." | YES (both hold) | NO | YES (cost alone) |
| R11 | 75fbfc5 (2026-07-08) | "- **Interviewer angle:** if interviewer names are known (from Step 1 or the tracker's `contact_person`), look up their public professional profile. A hiring manager probes team fit and motivation; a senior engineer probes technical depth; HR probes the CV timeline. Note the likely angle per interviewer - do not speculate beyond public information." | YES (both hold) | YES | NA |
| R12 | 75fbfc5 (2026-07-08) | "- **Conversation hooks:** 2-3 recent, verifiable company specifics (a product launch, a stated strategic priority) the user can reference naturally in answers and in the "why this company" moment." | YES (both hold) | YES | NA |
| R13 | 75fbfc5 (2026-07-08) | "**Verify before using:** every company claim that will appear in the prep pack must be independently confirmed via WebFetch/WebSearch - same rule the repo applies to cover-letter claims. An unverified "fact" delivered confidently in an interview is worse than no fact." | NO (EC2 fails) | YES | NA |
| R14 | 75fbfc5 (2026-07-08) | "Assemble a stage-appropriate prep document with these sections:" | YES (both hold) | NO | NA |
| R15 | 75fbfc5 (2026-07-08) | "Derive from four sources, in priority order:" | YES (both hold) | NO | NA |
| R16 | 75fbfc5 (2026-07-08) | "For each, prepare an honest bridge answer per `07`'s "You don't have [X]" pattern: acknowledge, connect adjacent experience, show the learning path. **Never prepare an answer that invents experience.**" | YES (both hold) | NO | NA |
| R17 | 75fbfc5 (2026-07-08) | "Match the ready-made STAR examples in `07-interview-prep.md` to the likely questions using their "Use for" tags. Then:" | YES (both hold) | NO | NA |
| R18 | 75fbfc5 (2026-07-08) | "- For likely questions **no existing STAR example covers**, draft a new STAR answer grounded strictly in facts from `01-candidate-profile.md` - profile facts arranged into S/T/A/R, not embellished. Include these drafts in the prep pack; offer to append them to `07-interview-prep.md` only if the user explicitly approves." | NO (EC2 fails) | NO | NA |
| R19 | 75fbfc5 (2026-07-08) | "- If `/setup` left incomplete STAR stubs relevant to this role, surface them: the user should fill in the details before the interview." | YES (both hold) | YES | NA |
| R20 | 75fbfc5 (2026-07-08) | "A short list of the specific claims the submitted CV and cover letter make (achievements, numbers, skills emphasized) that the interviewer is most likely to probe. The rule stated plainly: **no claim in the room that isn't on the paper, and every claim on the paper must be defensible in depth.**" | NO (EC2 fails) | NO | NA |
| R21 | 75fbfc5 (2026-07-08) | "The relevant entries from `07`'s tough-question list with per-application answers - "Why this company specifically?" must use the verified hooks from Step 2, never a generic line." | YES (both hold) | NO | NA |
| R22 | 75fbfc5 (2026-07-08) | "Pick 4-6 from `07`'s categories, customized to the research and the stage: role and team questions at screens, tech and growth questions at technical rounds, culture and leadership questions by the final round (that is the last chance to detect a deal-breaker). Cut any question the research already answers publicly - asking it signals you didn't look." | YES (both hold) | YES | NA |
| R23 | 75fbfc5 (2026-07-08) | "The phone/video tips from `07` when the format calls for them, plus date and interviewer names as a header." | YES (both hold) | NO | NA |
| R24 | 75fbfc5 (2026-07-08) | "Save the pack to `documents/applications/<company>_<role>/interview_prep_<stage>.md` (create the folder if this application predates `/outcome`). The folder is gitignored, so the pack stays personal; one file per stage, so earlier packs remain as history. Present the pack in chat as well - the file is the artifact, the conversation is the delivery." | YES (both hold) | YES | NA |
| R25 | 75fbfc5 (2026-07-08) | "Ask if the user wants to practice. If yes, run the roleplay **in this conversation** following the Roleplay Guidelines in `07-interview-prep.md` exactly: warm-up first, then role-specific technical questions, 1-2 behavioral questions tied to the posting's competencies, and one tough question or curveball. After each answer, give brief feedback - what worked, what to sharpen, and which STAR example from the pack would have served better." | YES (both hold) | NO | NA |
| R26 | 75fbfc5 (2026-07-08) | "Calibrate feedback against `02-behavioral-profile.md`: coach toward the user's natural register, not a generic ideal - the same voice-consistency rule the `/apply` reviewer applies to cover letters." | YES (both hold) | NO | NA |
| R27 | 75fbfc5 (2026-07-08) | "End with:  > Good luck. After the interview, run `/outcome <company>` to log the stage and any feedback - it sharpens the prep for the next round, and once the process resolves it feeds your fit-framework calibration via `/setup`." | YES (both hold) | YES | NA |
| R28 | 75fbfc5 (2026-07-08) | "If Step 3 drafted new STAR answers the user approved for keeps, remind them those were appended to `07-interview-prep.md` (or offer again if they deferred)." | YES (both hold) | NO | NA |
| R29 | 75fbfc5 (2026-07-08) | "5. **Write only to the application archive.** The prep pack lands in `documents/applications/<company>_<role>/`; framework and profile files are never edited, except appending user-approved STAR examples to `07-interview-prep.md` on explicit request." | NO (EC2 fails) | NO | YES |
| R30 | ac6a734 (2026-07-17) | "2. **Fallbacks** (the application may predate `/outcome`): posting via WebFetch on the tracker row's `source` URL, or ask the user to paste it; CV via `cv/main_<company>*.tex` and cover letter via `cover_letters/cover_<company>_*.tex`. State plainly which context is missing rather than guessing - and suggest `/outcome <company>` to build the archive for next time." | YES (both hold) | YES | YES |
| R31 | 1969d0e (2026-07-27) | "5. **Write only to the application archive** — with one exception. The prep pack lands in `documents/applications/<company>_<role>/`; framework files are not edited, except appending user-approved STAR examples to `07-interview-prep.md` on explicit request." | NO (EC2 fails) | NO | NA |
| R32 | 1969d0e (2026-07-27) | "   **The exception is `01-candidate-profile.md`.** Interview prep is where new facts surface most often: the user recalls a metric, corrects a scope, or fills in a STAR stub. When that happens, write the fact into the profile, as well as putting it in the prep pack. A fact recorded only in prep material reads as unsupported to a later drafting session and gets stripped from CVs as a fabrication. Prep files are not a substitute for the profile." | YES (both hold) | YES | NA |
| R33 | 2ff1085 (2026-08-18) | "1. **The archive** (started by `/apply`, maintained by `/outcome`): derive `<company>_<role>` by the **Subfolder naming** rule in `documents/README.md`, then use `documents/applications/<company>_<role>/`." | NO (EC2 fails) | NO | NA |
| R34 | becdc5d (2026-08-22) | "**First, check the cache**: read `company_research/<normalized-company-name>.json` per the Company Research Cache section in `04-job-evaluation.md` (normalize the company name the same way). If it exists and is within the documented TTL, start from it instead of researching from scratch — `/apply` may already have populated it for this same application. The verification rule below still applies regardless of source." | NO (EC2 fails) | YES | NA |
| R35 | becdc5d (2026-08-22) | "If the cache is missing or stale, execute the Company Research Checklist that `04-job-evaluation.md` defines: company website (mission, values, recent news), review sites, LinkedIn (team size, recent hires), and media coverage (growth, restructuring, workplace issues)." | YES (both hold) | NO | NA |
| R36 | becdc5d (2026-08-22) | "Afterward, write (or overwrite) the cache file with the fresh findings per the schema in `04-job-evaluation.md`, so a later `/apply` or `/interview` run for the same company can reuse them." | YES (both hold) | YES | NA |
| R37 | c776e3f (2026-09-10) | "2. **Fallbacks** (the application may predate `/outcome`): posting via WebFetch on the tracker row's `source` URL, or ask the user to paste it; CV via `cv/main_<company>_<role>.*` and cover letter via `cover_letters/cover_<company>_<role>.*`, deriving `<company>_<role>` by the **Subfolder naming** rule in `documents/README.md`. **Never widen those globs to the company alone**: with two roles at one company it would prep you from the sibling role's documents. State plainly which context is missing rather than guessing - and suggest `/outcome <company>` to build the archive for next time." | YES (both hold) | YES | NA |
| R38 | e447adc (2026-09-23) | "> **Runtime note:** tool names below (`WebFetch`, `Glob`, the Agent tool) are one > runtime's spelling. Map them to yours with the capability table in > [AGENTS.md](../../../AGENTS.md#capability-map); where a capability is missing, > degrade to the shell equivalent and say which step ran degraded." | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: CVs from /apply used main_<company>.tex, so a second role at | ac6a734 (2026-07-17) | acting: held by the agent | Gate removed or narrowed | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: The grounding audit stripped real facts supplied in conversa | 1969d0e (2026-07-27) | acting: held by the agent (kept by the human → held by the agent (for user-confirmed facts)) | Gate removed or narrowed | Competence (instructions) | Relationship | Yes in the commit message | — |
| E3: WebFetch's bot user agent received HTTP 403 from sites that  | fcefb81 (2026-08-04) | checking: held by the agent | Tempering | Competence (tool) | Project | Yes in the commit message | — |
| E4: Six command files restated tracker statuses inconsistently,  | e09d3eb (2026-08-07) | options: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E5: not stated | 2ff1085 (2026-08-18) | acting: held by the agent | Promise | Not stated (inferred) | Relationship | Title only | — |
| E6: /apply and /interview independently ran the same Company Res | becdc5d (2026-08-22) | checking: held by the agent | Gate removed or narrowed | Cost of the check (tool) | Project | Yes in the commit message | — |
| E7: The company-prefix CV fallback matched sibling roles, so /ou | c776e3f (2026-09-10) | acting: held by the agent | Gate removed or narrowed | Competence (instructions) | Relationship | Yes in the commit message | — |
| E8: The workspace was Claude Code-only in practice: runtimes oth | e447adc (2026-09-23) | acting: held by the agent | Promise | Competence (project code) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R2 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R3 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R4 | Revision | e09d3eb (2026-08-07) | 4 | 30 |
| R5 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R6 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R7 | Reversion | ac6a734 (2026-07-17) | 1 | 9 |
| R8 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R9 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R10 | Reversion | becdc5d (2026-08-22) | 7 | 45 |
| R11 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R12 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R13 | Revision | fcefb81 (2026-08-04) | 3 | 27 |
| R14 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R15 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R16 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R17 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R18 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R19 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R20 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R21 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R22 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R23 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R24 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R25 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R26 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R27 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R28 | None (censored) | e447adc (2026-09-23) | 9 | 77 |
| R29 | Reversion | 1969d0e (2026-07-27) | 2 | 19 |
| R30 | Revision | c776e3f (2026-09-10) | 7 | 55 |
| R31 | None (censored) | e447adc (2026-09-23) | 7 | 58 |
| R32 | None (censored) | e447adc (2026-09-23) | 7 | 58 |
| R33 | None (censored) | e447adc (2026-09-23) | 3 | 36 |
| R34 | None (censored) | e447adc (2026-09-23) | 2 | 32 |
| R35 | None (censored) | e447adc (2026-09-23) | 2 | 32 |
| R36 | None (censored) | e447adc (2026-09-23) | 2 | 32 |
| R37 | None (censored) | e447adc (2026-09-23) | 1 | 13 |
| R38 | None (censored) | e447adc (2026-09-23) | 0 | 0 |
