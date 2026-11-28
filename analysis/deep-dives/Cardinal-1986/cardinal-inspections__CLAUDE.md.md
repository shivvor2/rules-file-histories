## 11. Cardinal-1986/cardinal-inspections — `CLAUDE.md` — 54 commits, 2026-07-27 → 2026-09-22

**Metadata.** Corpus rank 11 · 54 commits · 2026-07-27 → 2026-09-22 · triage class R · original top-30 derivation candidate · English rules text · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** The project is Cardinal Roofing & Renovations' single-file progressive web app, later documented as several HTML artifacts plus a separate Exterior Visualizer, with Supabase, serverless APIs, and Vercel deployment. The author labels are Author 1 [2e94f5] and Claude; Claude co-author and session trailers also appear under Author 1 commits, so agent involvement is substantial but the messages do not provide one clean agent-authored share. `CLAUDE.md` is the read-first operational doctrine for coding agents: it points to the build skill and project record, allocates review and approval to Theo, and encodes editing, verification, security, and handoff conduct.

**2. Phase timeline.**
- **3606fea, 2026-07-27:** the initial 127-line file establishes direct surgery on `index.html`, exact-match edits, mechanical and jsdom gates, human merge review, visual previews, and the credentials boundary.
- **f43fa28, 2026-07-28; 672bb57 and 3f88317, 2026-07-29:** source-of-truth warnings and a build-427 refresh give way to explicit anti-staleness, measurement, and honest-reporting rules; the label-gate commit repairs a demonstrated false green by anchoring on the app stamp.
- **d7df303, 634a906, and 15a788d, 2026-07-31:** an audit removes a fictitious 43-site migration, documentation stops claiming to be current, and a CSS failure that passed every mechanical gate adds a real-browser verification rule.
- **fd53e41, 2026-08-02; 231288d, 2026-08-07:** repaint-loop and navigation failures become concrete guard and registration doctrine; the build-594 pass expands the file from one app to the Vision suite, Studio, Spark, and Pop-Up Roof.
- **5f81263, 2026-08-10; 29457c1, 2026-08-16:** Theo's repeated readability reports produce a contrast drill and no-gradient rule, followed by unusually direct relationship repair about scope creep, experiments, false-green tests, and multi-artifact gate limits.
- **20384ef, 2026-08-16; bc18312, b448a91, and 6ab2999, 2026-08-26:** a pre-merge gate targets wrong-head CI and duplicate builds; a preservation branch is fenced after a mistaken deletion recommendation; sentinel blocking is narrowed using measured value while running remains mandatory; a production signing-key fallback is prohibited.
- **886e71a, 6e82f7c, 203c349, and b0d2b14, 2026-08-30:** accessibility joins the ratcheted gates, all stale counts are re-measured, the broken scroll-lock-writer invariant gains an audited roster, and the embedded-logo deletion failure produces a reference-discovery gate.
- **a4edb3d, 2026-09-10; dcbefc9, 2026-09-22:** the tap-target audit becomes a hit-area ratchet after measurement disproves the original finding, and the final maintenance pass retires stale Vision-hub guidance while preserving live consumers.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is shared and heavily gated.** The agent must inspect, count, render, and test rather than infer: **“Every edit is exact-match**: `assert src.count(old) == 1` before replacing. A failed assert aborts before the write.” Later rules require negative controls, computed contrast, real Chromium, production-shaped data, and self-tests that can fail. Human monitoring remains where the instrument cannot establish meaning: the Walk requires **“a person confirms, then”** before the client sees AI findings, and the book's audio remains **“unverified by ear” — Theo's ears are that gate.**
- **Generating is delegated to the agent, with options rather than unilateral design.** The initial rule is **“Preview visual changes** before shipping — labelled options, then build the pick.” After the Visualizer scope-creep episode this becomes still more explicit: **“Bring options before building** — his stated preference all session.”
- **Selecting is retained by Theo or shared through explicit approval.** **“Theo reviews and merges; Vercel deploys from `main`.”** Brand work likewise says **“the approval gate is Theo's to pass”**, and the Walk makes person confirmation part of selection before presentation. The agent may recommend, but settled decisions are not to be re-litigated.
- **Implementing is delegated to the agent but bounded by sequence and release gates.** **“All work is direct surgery on the shipped `index.html`.”** SQL must run before the dependent HTML change, while **“Never commit on red. Never hand over with a failing check.”** gates completion; Theo retains merge and deployment selection.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** forward commitments recur after narrated failures, notably **“Fix the test when the test is wrong; never bend the artifact to satisfy a bad assertion”** and **“Do not reintroduce a secret fallback for any key.”**
- **Explanation:** postmortems make silent failure mechanisms visible—for example, the logo rule explains that five consumers recovered an embedded image by regex, so deleting the blob **“silently broke five things”** while mechanical gates stayed green.
- **Tempering:** the file repeatedly narrows what evidence proves: **“Do not report a green jsdom run as proof a colour is right.”** Documentation is stamped as written at a build rather than current; unmeasured sites and unverified device behaviour are labelled rather than asserted.
- **Scope restriction:** discretion is withdrawn for secrets, client records, GPS, altered evidence, deletion of the preservation branch, new scroll-lock writers, and live Spark dependencies. The strongest explicit boundary is **“Never put credentials in `index.html`, in a commit, or in a chat message.”**
- **Verification gate:** negative controls, real-browser renders, pre-merge `gate_ship.py`, ratcheted standing gates, and approval checks require evidence before implementation or claims. The shipping rule **“Before merging ANY PR, run `python3 scripts/gate_ship.py <pr-number>`.”** is the clearest new gate.
- **Gate removal or loosening:** the false `.single()` migration is cancelled after all 43 sites are found guarded; sentinel merge blocking is narrowed to colour/theme/layout while running and reporting remain mandatory. Separately, ec685f0, 2026-07-31 loosens the Library fence only **“on Theo's explicit instruction”**, while preserving the rule that **“The model never receives photo data”**; this is approved project scope change, not counted as a repair episode.

**5. Violation types (Kim et al., 2004).** Competence violations dominate the technical record: wrong regexes and counts, selectors that never win, guards that cannot settle, tests that crash or cannot fail, mistaken schema assumptions, and deletion based on incomplete reference discovery. Integrity violations are also narrated where a followable norm was missed: bending the artifact to satisfy a gate, repeating stale claims without reading the source, scope creep described as not listening, carrying a private-key fallback despite the secrets rule, and sentinel running becoming optional despite the old every-screen rule. The history is unusually confessional about these failures—naming the agent's own regressions and wrong recommendations—but the responses are predominantly explanation, monitoring, gates, and narrowed discretion rather than apologies.

**6. Axis and driver.** **R-lean.** Many commits are P-shaped project maintenance—feature maps, build counts, new artifacts, and settled product decisions—but the durable doctrinal changes repeatedly regulate agent conduct: reproduce before claiming, report regressions, do not bypass checks, seek approval, and preserve evidence. The drivers are mixed: ordinary feature growth drives the bulk of the file, while the most consequential repair episodes are relationship-driven by Theo's reports, requests, approvals, and direct criticism of the agent's working relationship.

**7. Repair episodes.**
1. **E1: A red gate was answered by changing the artifact**
   - Trigger: narrated in the added rule text, not the commit message (f43fa28, 2026-07-28): a date-comparing label gate failed two builds on one day, and the first response was to change the date.
   - Response: f43fa28, 2026-07-28 — Add files via upload
   - Rule text: **“When a gate goes red, first ask whether the test or the app is wrong.** Roughly half of all reds on this project were the test's fault. Fix the test when the test is wrong; never bend the artifact to satisfy a bad assertion — the label gate compared dates, so two builds in one day read as un-bumped, and the first response was to change the date rather than the gate.”
   - First-pass coding: promise + verification gate · integrity violation, narrated in rule text · relationship-driven · reason recorded yes · purpose stated yes
2. **E2: The label gate could go green on the wrong stamp**
   - Trigger: 3f88317, 2026-07-29 narrates that changing any plugin footer satisfied a set-comparison gate while the app stamp stayed stale—a false green.
   - Response: 3f88317, 2026-07-29 — fix(gates): anchor the label gate on the app stamp; correct the version-string count (#39)
   - Rule text: the gate must anchor on **“the app stamp, not to the set.”**
   - First-pass coding: verification gate + explanation · competence violation in the measuring instrument, narrated · relationship-driven · reason recorded yes · purpose stated yes
3. **E3: Audit removed a fictitious migration backlog**
   - Trigger: d7df303, 2026-07-31 says the old `.single()` rule implied 43 pending fixes; source inspection and reading all 43 call sites showed that the premise and the backlog were wrong.
   - Response: d7df303, 2026-07-31 — docs: the .single() migration backlog does not exist — audited, 43/43 guard
   - Rule text: **“Zero raw dereferences.** Converting them is churn with real regression risk and no correctness gain — **do not open that migration.”**
   - First-pass coding: gate removal/loosening + tempering + explanation · competence violation in the prior rule, narrated · project-driven · reason recorded yes · purpose stated yes
4. **E4: Documentation stopped claiming to be current**
   - Trigger: 634a906, 2026-07-31 narrates repeated drift and a stale claim about staleness after the agent repeated a build number before reading the file.
   - Response: 634a906, 2026-07-31 — docs: stop the doc set claiming to be current, and fix a stale claim about staleness
   - Rule text: **“No doc in the set claims to be current any more.** Each one states the build it was *written* at, which stays true forever, and points here.”
   - First-pass coding: tempering + verification gate + explanation · integrity violation in state reporting, narrated · relationship-driven · reason recorded yes · purpose stated yes
5. **E5: A syntactically valid CSS rule never applied**
   - Trigger: 15a788d, 2026-07-31 narrates that build 481's ghost-button rule lost to a neighbouring ID-scoped selector while every mechanical gate stayed green.
   - Response: 15a788d, 2026-07-31 — Docs — record 477–482, and the CSS class that no gate could see
   - Rule text: **“prove an override won in a real browser”**. The related warning **“Do not report a green jsdom run as proof a colour is right.”** was already in the file (added in 3606fea, 2026-07-27), not added in this response.
   - First-pass coding: verification gate + tempering + explanation · competence violation, narrated · project-driven · reason recorded yes · purpose stated yes
6. **E6: Repaint guards and navigation close paths did not work**
   - Trigger: fd53e41, 2026-08-02 narrates two functions repainting forever despite guards, six screens missed by navigation registration, and close methods that could silently no-op.
   - Response: fd53e41, 2026-08-02 — Docs — bring the doc set forward to build 573
   - Rule text: **“Full-screen views must be registered in `hideAllViews()` — and the lever must match”**; for a module close that can no-op without throwing, **“Confirm the result”** rather than relying on `catch`.
   - First-pass coding: verification gate + scope restriction + explanation · competence violations, narrated · project-driven · reason recorded yes · purpose stated yes
7. **E7: Incorrect brand claims gained an approval and reading gate**
   - Trigger: a9e9cab, 2026-08-07 narrates that earlier descriptions wrongly denied contractor access to the Pink Panther and permitted reversing out the logo.
   - Response: a9e9cab, 2026-08-07 — Builds 622–623 — the Cardinal complete-system claim, and OC Colors in Owens Corning's own pink, white and black (#151)
   - Rule text: **“Before putting any Owens Corning or Pink Panther mark on a screen** — the approval gate is Theo's to pass, and the Panther IS available to contractors (a claim to the contrary shipped at 615–623 and was wrong)”.
   - First-pass coding: verification gate + scope restriction + explanation · competence violation in domain claims, narrated · relationship-driven · reason recorded yes · purpose stated yes
8. **E8: Recurring unreadable themes became a mandatory contrast drill**
   - Trigger: 5f81263, 2026-08-10 records Theo's request to preserve the fix because the same light-ink defect had been reported across seven build spans, while mechanical gates could not see it.
   - Response: 5f81263, 2026-08-10 — Docs: record the recurring readability class and the no-gradient rule (#194)
   - Rule text: **“Measure BOTH themes.** Half of these bugs are a dark fix that broke light.” The same section says **“Never re-introduce gradient text to "match the old look."”**
   - First-pass coding: promise + verification gate + scope restriction + explanation · recurring competence/process violation, narrated · relationship-driven · reason recorded yes · purpose stated yes
9. **E9: The Visualizer arc repaired scope creep and false-green tests**
   - Trigger: 29457c1, 2026-08-16 quotes Theo: **“Can you please audit this project and make this work as intended instead of doing experiments.”** The commit records builds fixing the agent's own errors, unrequested plane detection, assertions failing correct code, and checks losing coverage while staying green.
   - Response: 29457c1, 2026-08-16 — Docs: CLAUDE.md forward to build 836 — re-measured, not re-asserted (#350)
   - Rule text: **“Bring options before building** — his stated preference all session.” It warns that a check that **“cannot fail is worse than no check.”**
   - First-pass coding: promise + verification gate + tempering + explanation · integrity and competence violations, narrated · relationship-driven · reason recorded yes · purpose stated yes
10. **E10: Shipping gained a gate for wrong-head CI and duplicate builds**
    - Trigger: 20384ef, 2026-08-16 identifies two failures: a PR's green tick can belong to another commit, and resetting a branch after a squash merge can reapply the last build.
    - Response: 20384ef, 2026-08-16 — Docs: BUG_CLASSES 48 + 49, and a pre-merge gate that catches both (#355)
    - Rule text: **“Before merging ANY PR, run `python3 scripts/gate_ship.py <pr-number>`.”** It separately requires: **“After a merged PR, restart the branch from the REMOTE default branch”**.
    - First-pass coding: verification gate + promise + explanation · competence/process violations, narrated · relationship-driven · reason recorded yes · purpose stated yes
11. **E11: A mistaken deletion recommendation became a preservation fence**
    - Trigger: bc18312, 2026-08-26 says the agent recommended deleting the branch carrying the pre-squash lineage and was wrong; mergeability signals made the irreplaceable history look disposable.
    - Response: bc18312, 2026-08-26 — Docs: the 1083 sentinel result, the CI outage, BUG_CLASSES 72 and 73 (#505)
    - Rule text: **“It exists to be read, not landed.”** Until preservation tags exist, **“the branch is the preservation mechanism — do not delete it.”**
    - First-pass coding: scope restriction + verification gate + explanation · competence violation in repository assessment, narrated · relationship-driven · reason recorded yes · purpose stated yes
12. **E12: Sentinel blocking was loosened without abandoning monitoring**
    - Trigger: b448a91, 2026-08-26 records that only 12 of 29 recent entries mentioned the sentinel despite the old every-screen rule; Theo reviewed four measured catches and chose narrower merge blocking.
    - Response: b448a91, 2026-08-26 — Builds 1088–1089 — one PWA head, the Insurance header goes dark, and the sentinel's merge rule is settled (#511)
    - Rule text: **“Run `sentinel.js` on every build that touches a screen.”** It holds the merge only when **“the build is ABOUT colour, theme or layout.”** It emphasizes: **"Do not block" is NOT "do not run" and NOT "do not report."**
    - First-pass coding: gate removal/loosening + verification gate + tempering · apparent integrity/process non-adherence and over-gating, narrated · relationship-driven · reason recorded yes · purpose stated yes
13. **E13: A production private-key fallback was prohibited**
    - Trigger: 6ab2999, 2026-08-26 narrates that `api/notify.js` carried a VAPID private key as a literal fallback and used it to sign production pushes when the environment variable was unset.
    - Response: 6ab2999, 2026-08-26 — Build 1084 — push gets a new key, and the old one leaves the source (#507)
    - Rule text: **“Do not reintroduce a secret fallback for any key.** A fallback is not resilience — it guarantees the value is in the repo, and it hides its own absence, so nobody learns the env var was never set.”
    - First-pass coding: scope restriction + promise + explanation · integrity violation of the existing secrets rule, narrated · relationship-driven · reason recorded yes · purpose stated yes
14. **E14: The scroll-lock invariant had silently acquired four more writers**
    - Trigger: 6e82f7c, 2026-08-30 finds 17 writers against the stated 13; 203c349, 2026-08-30 then audits them and distinguishes a broken written rule from actual lock leaks.
    - Response: 203c349, 2026-08-30 — Build 1179 — the Community home is one list of what needs you (+ the scroll-lock audit) (#573)
    - Rule text: the roster is recorded and the audit goes red on a new name, so **“the next writer is caught by a script rather than by a frozen phone.”**
    - First-pass coding: verification gate + tempering + explanation · integrity violation of the written invariant, with no leak demonstrated, narrated · project-driven · reason recorded yes · purpose stated yes
15. **E15: Embedded-asset deletion broke five consumers behind green gates**
    - Trigger: b0d2b14, 2026-08-30 narrates that deleting the duplicated logo blob silently broke five consumers because they extracted the data URI by regex rather than naming the asset.
    - Response: b0d2b14, 2026-08-30 — Builds 1182–1183 — the report logo becomes a file, and the hammer finally appears (#575)
    - Rule text: **“before deleting any embedded asset”**, search not only for its name but for a regex that reads it from its host constant; `gate_1182` then checks that extraction does not return.
    - First-pass coding: verification gate + promise + explanation · competence violation in reference discovery, narrated · project-driven · reason recorded yes · purpose stated yes
16. **E16: The tap-target audit measured the box instead of the hit area**
    - Trigger: a4edb3d, 2026-09-10 says several audit findings did not survive measurement; a nominal 15×15 control had a deliberate 45×45 `::after` hit area.
    - Response: a4edb3d, 2026-09-10 — Builds 1200–1208 — the sales-workflow audit, worked down by option number (#595)
    - Rule text: **“`gate_1206` (10 Sep) is the fourth**: the 44px tap-target floor, measured across all 32 sentinel states at 390px.” It warns: **“It measures the HIT AREA, not the box”**.
    - First-pass coding: verification gate + tempering + explanation · competence violation in the audit instrument, narrated · project-driven · reason recorded yes · purpose stated yes

**8. Verdict.** R-lean. Repair episodes: 16 (promise, explanation, tempering, scope restriction, verification gate, gate removal/loosening).

**9. Self-verification.** Commits cited: 23/23 unique hashes verified against `commits.tsv`; episode response commits: 16/16 present with exact subjects. Quotes checked: 46/46 quoted strings verified verbatim against `history.patch`. Coverage: the entire 6,340-line `history.patch` was read sequentially in seven chunks after reading all of `commits.tsv`; no sections were skipped.
