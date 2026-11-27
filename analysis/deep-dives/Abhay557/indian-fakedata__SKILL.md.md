## 16. Abhay557/indian-fakedata — `SKILL.md` — 33 commits, 2026-08-07 → 2026-09-25

**Metadata.** Corpus rank 16 · 33 commits · 2026-08-07 → 2026-09-25 · triage class M · original top-30 · English rules text · raw sources used: history.patch and commits.tsv.

**1. Introduction.** The project is a Node.js/TypeScript and Python library for generating realistic, statistically consistent synthetic Indian demographic profiles, families, narratives, and LLM personas. All 33 patch entries identify `Author 1 [e3da12]` (the final TSV author field appears as `+ 1 [e3da12]`); no commit message identifies agent authorship, so an agent-authored share is not visible. `SKILL.md` teaches AI agents how to install and use the library, states seed and truthfulness constraints, supplies verification snippets, and is repeatedly updated as the package's API and behavior change.

**2. Phase timeline.**
- `15aef5f` (2026-08-07) creates the v2.0.2 skill: installation, CLI/API matrices, per-runtime seed semantics, synthetic-data and truthfulness rules, output shapes, verification assertions, and common mistakes.
- `ac701c8` (2026-08-16) documents v2.0.3 enrichment—education timelines, personality traits, movie preferences, and a self-contained persona prompt—and extends the verification snippet.
- `fbef989` and `2d16608` (2026-08-23) respectively expand the v2.0.4 data pools and add an acceptable-use boundary excluding fake IDs/KYC evasion, real-human bot interaction, disinformation, and presentation as real-people data.
- `e5a3e2c`, `33fba79`, and `fd7145d` (2026-08-23) form a rapid correctness/safety sequence: repair Python string-seed crashes, require permanent synthetic provenance markers, and correct Python RNG bias and DOB/age drift.
- `36fb98a` (2026-08-31) adds v2.0.8 appearance data, regional height shifts, physical descriptions in agent personas, and a draw-order compatibility note.
- `ba21b70` through `cd05883` (2026-09-24) build v2.0.9: employment history, skills, new narratives, persona languages, output shaping, schema validation, PII stripping, canonical schema publication, and CLI validation.
- `2653a61`, `c8e2f56`, `b6e6e03`, and `adc9631` (2026-09-25) repair and document employment-timeline occupation alignment, key placement, stale compiled CLI output, and degree-sensitive job titles.
- `de700b3` through `86ab994` (2026-09-25) add native scripts, geography, life events, household economics, festivals, education-sensitive occupations, SFT/QA/evaluation helpers; `0b051bc` adds batch scoring, while `4466f5` and `86ab994` first wire festivals into personas/chats and then remove their stored profile field in favor of shared on-demand derivation.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring:** The agent retains responsibility for running checks, while the library supplies executable monitoring and validation. Completion claims are explicitly gated by evidence (`15aef5f`, 2026-08-07), and strict CLI validation examines complete records before output shaping (`cd05883`, 2026-09-24).

  > ## 7. Verification (run before declaring success)

  > CLI output; `--validate` exits non-zero on invalid profiles. Validation runs
  > on full records before any shaping.

- **Generating:** Generation is delegated to the library through the agent rather than treated as free-form invention; the initial purpose is to teach correct library use (`15aef5f`, 2026-08-07).

  > Teaches AI agents how to correctly use the `indian-fakedata` library to generate
  > realistic, statistically consistent synthetic Indian demographic data.

- **Selecting:** The agent can select runtime, API, CLI flags, and constraints, but explicit user constraints retain priority over generated occupation choices (`bb1fcea`, 2026-09-25). Acceptable-use rules remove prohibited purposes from selection altogether.

  > unschooled toward farm work. Occupation-driven fields resolve differently
  > than 2.0.9 for the same seed; explicit `occupation` constraints still win.

- **Implementing:** The agent implements through documented installation, CLI, and API calls, subject to verification and permanent provenance. No human approval gate for ordinary generation is shown, but removal of fake-data self-labeling is forbidden (`33fba79`, 2026-08-23).

  > self-labels its data as fake — this is intentional and must not be removed.

**4. Repair strategies (de Visser et al., 2018).**
- **Explanation:** Repairs explain both the failure and corrected behavior, as in the Python string-seed crash (`e5a3e2c`, 2026-08-23).

  > v2.0.5 fixes a crash: `generate_enriched` / `generate_enriched_stream`
  > (Python) raised a TypeError with string seeds like `"011"`; they now accept
  > number and string seeds like every other function.

- **Promise:** The correctness release makes a forward-looking behavioral guarantee about age consistency (`fd7145d`, 2026-08-23).

  > - **DOB/age drift fixed** (both runtimes) — dateOfBirth could land after
  >   today's date within the birth year, making the real calendar age off by
  >   one from `age` for ~1/3 of profiles. `age` now always matches exactly.

- **Tempering:** The initial skill limits reliance on demographic realism by distinguishing calibrated approximations from census microdata (`15aef5f`, 2026-08-07). Later commits likewise qualify festival dates and geographic precision rather than promising exactness.

  > - Backed by Census 2011 + NFHS-5 + survey distributions, **hand-calibrated
  >   approximations**, not raw census microdata.

- **Scope restriction:** Acceptable use removes entire application domains (`2d16608`, 2026-08-23); the final festival revision also removes storage on the profile (`86ab994`, 2026-09-25).

  > - **Acceptable use:** testing, research, education, simulation only — never
  >   fake IDs/KYC evasion, bot personas interacting with real humans,
  >   disinformation, or presenting output as real-people data (see Acceptable Use
  >   section in README).

- **Verification gate:** The original completion-claim gate is supplemented by an ordering rule for PII handling (`960fb7c`, 2026-09-24) and full-record validation before shaping (`cd05883`, 2026-09-24).

  > v2.0.9 sharing: `stripPII(profile)` (Python: `strip_pii(profile)`) empties
  > Aadhaar/PAN/voter/phone/email/bank-account/UPI/street-address, keeps shape
  > and provenance, adds `piiStripped: true`. `maskNames: true`
  > (`mask_names=True`) reduces names to initials. Validate before stripping.

- **Gate removal/loosening:** None is shown. Removing the stored festival field narrows data placement; it does not weaken a verification or approval gate.

**5. Violation types (Kim et al., 2004).** Narrated violations are competence failures: a Python TypeError, biased RNG, DOB/age inconsistency, occupation/title mismatches, a stale compiled CLI, education-insensitive occupations, an inert festivals field, and noisy profile design. `3096be1` (2026-09-25) also reports that citation checks caught three real bugs during QA-helper development, without identifying them. No integrity violation is narrated: the truthfulness, acceptable-use, provenance, and completion-verification rules address integrity risks, but no incident of false success claims, hidden failure, or bypassed checks is described.

**6. Axis and driver.** **P-lean.** Most edits track package releases, API capabilities, generated-data correctness, cross-runtime parity, and documentation fidelity. Relationship-driven controls are real but secondary: acceptable use, truthfulness, provenance preservation, cross-runtime claim limits, and verification before success. The repair episodes are likewise project-driven corrections to library behavior and its documentation, not repairs of a human–agent relationship.

**7. Repair episodes.**
- **E1: Python enrichment rejected string seeds**
  - Trigger: `generate_enriched` and `generate_enriched_stream` raised a TypeError for string seeds; narrated in `e5a3e2c` (2026-08-23), with no earlier separate failure commit shown.
  - Response: `e5a3e2c` (2026-08-23) — bump version 2.0.5 (fix found) pushing - 81 test casese passed
  - Rule text:

    > v2.0.5 fixes a crash: `generate_enriched` / `generate_enriched_stream`
    > (Python) raised a TypeError with string seeds like `"011"`; they now accept
    > number and string seeds like every other function.

  - First-pass coding: explanation · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E2: Correctness release fixes biased RNG and age drift**
  - Trigger: Signed shifts prevented Python RNG values at or above 0.5 and skewed weighted choices; DOB could fall after the current date within the birth year and disagree with age. Both are narrated in `fd7145d` (2026-08-23).
  - Response: `fd7145d` (2026-08-23) — version bump 2.0.7 (feedback update)
  - Rule text:

    > v2.0.7 is a correctness release:
    > - **Python RNG bias fixed** — the JS→Python port of mulberry32 used signed
    >   shifts, so `rng.next()` never returned >= 0.5 and every weighted choice in
    >   Python was skewed toward table-head options. Now a proper unsigned port;
    >   all Python distributions (states, religions, castes, scores) are correct.
    >   All seeds produce different output than <= 2.0.6 in Python.
    > - **DOB/age drift fixed** (both runtimes) — dateOfBirth could land after
    >   today's date within the birth year, making the real calendar age off by
    >   one from `age` for ~1/3 of profiles. `age` now always matches exactly.

  - First-pass coding: explanation + promise · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E3: Employment histories disagreed with profile occupations**
  - Trigger: `2653a61` (2026-09-25) narrates cultivators receiving shop-owner titles and other occupation/sector mismatches; `c8e2f56` (2026-09-25) then states that the documentation still described the old behavior.
  - Response: `c8e2f56` (2026-09-25) — Explain the 2.1.0 timeline fix in the docs
  - Rule text:

    > v2.1.0 fixes the employment timeline: stages follow the profile's own
    > `occupation` for titles and labels (a cultivator gets farm titles, never
    > shop titles); only `non_worker` histories use a sampled past sector.
    > `sector` still mirrors `employmentSector`.

  - First-pass coding: explanation · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E4: Compiled CLI preserved the old timeline-key order**
  - Trigger: The documentation commit narrates that the compiled CLI was still serving the old order; this was caught while checking the documented key move in `b6e6e03` (2026-09-25).
  - Response: `b6e6e03` (2026-09-25) — Document the timeline move in every doc
  - Rule text:

    > `sector` still mirrors `employmentSector`. The key sits right below
    > `occupation` in the profile, not at the end.

  - First-pass coding: explanation · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E5: Job titles ignored field of study**
  - Trigger: A BTech graduate could receive a medical-teacher title because titles considered only sector; narrated in `adc9631` (2026-09-25).
  - Response: `adc9631` (2026-09-25) — Make job titles match the degree people actually studied
  - Rule text:

    > `occupation` in the profile, not at the end. Since the same fix, the
    > current job title follows `educationDetails.fieldOfStudy` (engineering
    > graduates get engineer titles, B.Ed graduates teach, doctor titles need a
    > professional degree), and all sector title pools are bigger.

  - First-pass coding: explanation · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E6: Occupation generation ignored schooling**
  - Trigger: Graduates could be assigned cultivator work as readily as unschooled profiles because occupation weights ignored education; narrated in `bb1fcea` (2026-09-25).
  - Response: `bb1fcea` (2026-09-25) — Stop handing graduates farm jobs
  - Rule text:

    > v2.1.0 occupation follows education (breaking): `occupation` weights are
    > conditioned on `education`, so graduates skew white-collar and the
    > unschooled toward farm work. Occupation-driven fields resolve differently
    > than 2.0.9 for the same seed; explicit `occupation` constraints still win.

  - First-pass coding: explanation + tempering · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E7: Stored festivals did not affect personas or chats**
  - Trigger: The festivals block was present but unused, described as a fair complaint in `4466f5` (2026-09-25).
  - Response: `4466f5` (2026-09-25) — Let personas actually celebrate their festivals
  - Rule text:

    > festivals (`festivals`: dated observances by religion and state, feeding
    > persona memory seeds and Hinglish chats).

  - First-pass coding: explanation · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).
- **E8: Stored festivals added noise without earning their place**
  - Trigger: The profile festivals list was noisy and redundant with downstream uses; narrated in `86ab994` (2026-09-25).
  - Response: `86ab994` (2026-09-25) — Take festivals off the profile, keep them everywhere else
  - Rule text:

    > festivals (derived on demand via `profileFestivals(profile)` — never
    > stored on the profile — feeding persona memory seeds and Hinglish chats).

  - First-pass coding: explanation + scope restriction · competence violation · project-driven · reason recorded (yes) · purpose stated (yes).

**8. Verdict.** P-lean. Repair episodes: 8 (explanation, promise, tempering, scope restriction; competence-driven project repairs).

**9. Self-verification.** 49 dated citation instances covering 21 unique commits checked; all hashes, dates, and all 8 episode-response subjects verified against commits.tsv. 18 quoted evidence blocks checked and verified verbatim against history.patch. Whole patch read sequentially, lines 1–1000 and 1001–1212; all 33 commits and all SKILL.md diffs covered. Output file verified present and non-empty (13,929 bytes before this verification-line update).
