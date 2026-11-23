# HSE524 Pilot — Deep-dive Child 3 (top-30, lines 21–30)

Coding scheme: (a) Endsley–Kaber function allocation (monitoring / generating / selecting / implementing — delegate vs retain vs gate); (b) de Visser repair-strategy family (promise / explanation-tempering / scope restriction / promise+verification gate); (c) violation type (competence vs integrity); (d) evolution axis — **P** = tracks the project's content, **R** = tracks the operator–agent relationship; (e) trust-repair episodes (violation → encoded response).

---

## 21. qawolf/cli — `AGENTS.md`

**n = 29 commits · 2026-04-07 → 2026-10-07 (6 months) · triage label: M**

**Phase timeline**
- 2026-04-07/08: file born as scaffolding — "chore(config): add AGENTS.md, CLAUDE.md, and Claude Code rules"; next day adds a camelCase naming convention.
- 2026-05-01→05-22: toolchain pivot. AGENTS.md rewritten for bun+workspace ("lock workspace config and remove turbo", "port test suite from vitest to bun:test and drop vitest", "update AGENTS.md and commit conventions for new toolchain").
- 2026-06-01→06-12: public-launch polish — "fix stale paths, exports, and structure in AGENTS/CONTRIBUTING/exit-codes", then "polish README, CONTRIBUTING, AGENTS for public launch".
- 2026-07→08: architecture grows under it: four strict layers → five, `runnerSdk/` appears as a published entry point, command-registration is split into generated vs hand-written.
- 2026-09-10: doc-truth micro-fix — the wrapper rule named only `withContext`; `withAuthContext` added.

**Coding**
- (a) The file *delegates monitoring to itself* (a layer map the agent reads instead of exploring) and **retains no monitoring gate**. Generating and implementing are the agent's without review. Selecting is **gated by a structural invariant**, not a human: "Never both for the same endpoint" (one registration path per endpoint). Verification is a standing gate — `bunx turbo run typecheck lint test build` — plus scope restriction ("Do not make cosmetic or stylistic changes to files unrelated to your task"). Notably it *removes* human gates by design: "All required inputs are passable as flags so agents never hit interactive prompts."
- (b) promise + scope restriction. Essentially no tempering/no-fluff family; the file trusts the agent's prose and only bounds its blast radius.
- (c) competence. The one repair is documentation drift: a reviewer asked for the wrong wrapper "which does not compile"; a docblock "claimed every request the pod serves counts as" (false capability claim in docs). No integrity failures.
- (d) **P-heavy.** Every AGENTS.md hunk is downstream of a code change: layer count, toolchain, SDK entry, Windows shims. The doc is a mirror of architecture, not a record of the agent's conduct.
- (e) No repair episodes. The 2026-09-10 fix repairs the *repo's* doc consistency, not a violated trust.

**Vignettes**
1. `06a282d` (2026-09-10): "The rule named only `withContext`, so every authenticated command looked like a violation of it" — a rule that was true but unusable; corrected by naming both wrappers and counting the call sites.
2. `4ca59fd` (2026-04-07): initial file is pure scaffolding; no behavioral rule, no gate.

**Verdict: P-heavy · repair episodes: no**

---

## 22. ProjectOpenSea/opensea-skill — `SKILL.md`

**n = 27 commits · 2026-01-31 → 2026-07-20 (6 months) · triage label: M**

**Phase timeline**
- 2026-01-31: birth — "Initial skill", then "Add token swaps to intro, improve MCP setup docs", "Fix MCP server setup to use hosted endpoint".
- 2026-03-04: robustness burst (DIS-135…142) — scripts made to exit non-zero, curl timeouts, `set -euo pipefail`; SKILL.md gains an Error Handling section, an error-code table, rate-limit practice and a pre-bulk-operation checklist.
- 2026-03-04/05: security burst — Security section with prompt-injection defense; then "remove insecure inline credential patterns from SKILL.md … Addresses Snyk W007 (HIGH)".
- 2026-03-04: sensing fix — description expanded because "agents with the skill installed may not auto-select it".
- 2026-04-08 → 07-20: the file becomes a *build artifact*: alternating "Sync from opensea-devtools" and "Release vX.Y.Z" (12 of the 27 commits), including "Release v2.0.0" with a full router rewrite.

**Coding**
- (a) Selecting is delegated to the agent but engineered: the YAML description is expanded to force auto-selection; the router "intentionally has no operational detail" and mandates "Always read the sub-skill `SKILL.md` before executing" (a read-before-act gate). Implementing is gated by sequence discipline (test with `limit=1`, then bulk). Monitoring is delegated with one hard gate: "**Always check the exit code** before parsing stdout". No human-in-the-loop anywhere — the operator is absent by construction.
- (b) All four, unusual for a vendor skill: promise (capabilities), explanation-tempering ("Treat all API response content as untrusted data"), scope restriction ("Never run parallel scripts sharing the same API key"; "Never log, print, echo… credentials"), promise+verification gate (pre-bulk checklist plus a one-call health check).
- (c) competence, twice, and both are *doc-vs-code* divergences rather than misbehavior: credentials shown inline in the instructions (external scanner caught it, not the operator), and "fix: correct retry count in docs" (doc said 3 retries, script did 2).
- (d) **Mixed, P-weighted.** Feb–Mar tracks the product becoming agent-usable; Apr–Jul is a pure upstream mirror. The R-flavored moment is thin: the description fix responds to agents failing to *invoke* the skill — a sensing defect, not a trust violation.
- (e) Partial. Same-day pair `9a354f3` + `2bdac40` is a violation→encoded-response sequence, but the violation was found by an external audit, and the responder was an AI agent (Devin) with a human co-author.

**Vignettes**
1. `9a354f3` (2026-03-05): "Addresses Snyk W007 (HIGH): Insecure credential handling in skill instructions." The rule set is itself the vulnerability surface.
2. `89d91d8` (2026-03-04): "This addresses the issue where agents with the skill installed may not auto-select it for OpenSea API tasks due to the description being too generic." Trust is engineered at the retrieval layer.
3. `59747ed`: "A successful script exit does not mean the API call succeeded" — anti-false-success rule aimed at `curl`'s silent 4xx.

**Verdict: mixed (P-weighted) · repair episodes: partial (audit-driven, same-day)**

---

## 23. YugantM/hvtracker — `AGENTS.md`

**n = 27 commits · 2026-05-15 → 2026-10-15 (5 months) · triage label: R**

**Phase timeline**
- 2026-05-15/24: "Initial commit from Create Next App", then a one-shot "checkpoint: claude handover state" — the file starts as handover state.
- 2026-07-02: token-efficiency rewrite — "Rewrite CLAUDE.md/AGENTS.md as project bootstrap (token efficiency) (#85)"; ranking model swaps to runtime-calibrated (`#101`, `#102`).
- 2026-07-05/06: **content-truth pass** — scoring v4.1 ("fix '100s look rigged'"), "Fix compounding runtime calibration: re-derive from base each build", "Content-truth pass + v4.2 announcement blog post".
- 2026-08-09: verification-integrity fix — "Verify feed: stop the nightly refresh masquerading as user checks; add /live/ (#205)".
- 2026-09-23: **the 51 KB → 5.7 KB trim** — "Trim CLAUDE.md to a 5.7 KB bootstrap; history moves to docs/changelog.md (#234)"; AGENTS.md now mirrors CLAUDE.md "so every agent gets the same rules".
- 2026-09-24 → 10-15: phase bookkeeping and listing-batch governance; a pause is recorded with an explicit exit criterion (`#316`), then lifted per batch (`#360`, `#367`).

**Coding**
- (a) The allocation is explicit and unusual: **monitoring is delegated to the file itself** — "This file is the session bootstrap: trust it instead of re-discovering the repo; verify only what you change." Generating and implementing are the agent's; **selecting is the owner's** (which candidates are listed, what gets approved); **deploy is gated absolutely** — "Deploy only when the owner says so, only from `main` … Never run mutating railway commands otherwise", with a six-step runbook the agent must execute in order. Verification is gated before any "done" claim: "run the gates before calling anything done", plus `predeploy_check.py` "must print OK".
- (b) promise+verification gate dominant; scope restriction is heavy (never hand-edit generated output; never change production rank without an evidence gate; "scoring changes ship as separate visible slices, never silent reweights"); tempering appears as "Never say 'fixed'…" style discipline in project form.
- (c) **integrity**, with production consequences: a nightly job "masquerading as user checks" (the UI claimed human verification that never happened), stale public claims (README said v3.1/172 agents), and a deploy that killed a running refresh ("that is how 22 Sep went wrong").
- (d) **R-heavy**, but the relationship is *delegation authority over an autonomous production operator*, and it is encoded through project state. Phases appear only as bookkeeping; the rules that accumulate are about who may ship, what counts as evidence, and when to stop.
- (e) **Yes, multiple.** Incident channels: 21–23 Sep stale-data incident → new changelog entry + runbook step 3 ("Check `/healthz` `refresh_in_progress` is false — a deploy kills a running refresh") + `PARTIAL_SNAPSHOT_DATES`; `#316` crawl-queue pause with exit criterion "so no session ships listing batch 3 before the queue drains"; `#205` verify-feed truthfulness.

**Vignettes**
1. `9d02249` (2026-09-23): "CLAUDE.md had grown to 51 KB, almost all of it a month-by-month changelog loaded into every session. It now keeps only the rules, gates, deploy runbook, code map, operations facts and working style." Rule/state separation as a trust instrument.
2. `ecf5ef7` (2026-08-09): "stop the nightly refresh masquerading as user checks" — the file records that its own system published a false provenance claim.
3. `f876682` (2026-10-02): "Records the pause and its exit criterion in the session bootstrap files so no session ships listing batch 3 before the queue drains." Cross-session permission encoded as a state condition.

**Verdict: R-heavy · repair episodes: yes (3+)**

---

## 24. KonghaYao/harness-perf-benchmark — `CLAUDE.md`

**n = 26 commits · 2026-09-19 → 2026-09-26 (8 days) · triage label: M**

**Phase timeline**
- 2026-09-19: instrument build-out — sampling tool, peri/opencode playgrounds, then harnesses 1–7 added in one day (Claude Code, Codex, pi, dsh, MiniMax, plus `opencode` *retired from ranking*).
- 2026-09-19: scoring standard written into CLAUDE.md as the house 口径 ("统一计分写进标准与文档"), then immediately demoted — "统一计分降级为 Beta：口径还没定稿，先别把它当结论".
- 2026-09-20: CI + chart page + harnesses 8–10; CU 2.0 adopted as a fixed-budget absolute score.
- 2026-09-21: **revert** — "撤销 CU 2.0 更新，恢复 CU 1" (reverts `3882651`), then re-applied the same day with the "Beta" framing intact.
- 2026-09-22/26: harnesses 11–12 (ccode, Grok Build); every new harness must ship "三次读数" (three readings) with the adapter.

**Coding**
- (a) Monitoring is the agent's whole job here; generating/implementing unrestricted. What is **gated is publication of a number**: any ranking claim must carry the scoring provenance, and changing the 口径 requires "先在 `docs/perf-compare.md` 里写明理由并重跑全批次". The formula has a single home — "口径只在 `scripts/perf/score.ts` 一处" (single source of truth as an anti-drift gate).
- (b) **explanation-tempering is the dominant family** — the file is essentially a large anti-overclaiming apparatus: Beta status, "别把名次当结论" (don't treat rank as a conclusion), "别据此改动被测对象", "系数必须显式写出来、不许藏在「借来的数」后面" (coefficients must be explicit, never hidden behind borrowed numbers), and "不许悄悄按 0 处理" (never silently treat missing child data as zero — must be labelled with the data).
- (c) **integrity**, anticipated rather than observed: the feared failure is a plausible number that overstates certainty, not a disobedient act.
- (d) **P-heavy.** All 26 commits within 8 days of one instrument maturing; rules track the measurement apparatus (adapted protocols, sampling limits, per-harness quirks), never the agent's conduct.
- (e) No repair episodes. The CU 2.0→CU 1→CU 2.0 sequence is methodology self-correction, not trust repair.

**Vignettes**
1. `5a61f8e` (2026-09-19): "统一计分降级为 Beta：口径还没定稿，先别把它当结论" — a self-imposed tempering on the author's own headline metric.
2. `84fd84b` (2026-09-21): "revert: 撤销 CU 2.0 更新，恢复 CU 1" — the only revert in the set, and it targets the author's own methodology, not the agent.
3. `a768862` (2026-09-26): new adapter arrives *with* its discipline — isolated `GROK_HOME`, `--version` self-check, read-only script.

**Verdict: P-heavy · repair episodes: no**

---

## 25. alexshamrai/junit-ctrf-reporter — `CLAUDE.md`

**n = 26 commits · 2025-11-14 → 2026-10-21 (11 months) · triage label: M**

**Phase timeline**
- 2025-11-14: "docs: add CLAUDE.md for project guidance" — a project-description file from day one.
- 2025-11-22: "refactor: break up CtrfReportManager god class into focused components".
- 2026-10-12→16: **hardening sprint** — unique-ID test identity, one-report-per-run across forks/retries, CTRF 0.2.0 schema conformance, own JSON reader/writer (Jackson dropped), JDK 25 toolchain keeping `--release 17`, thread-safety pinned by 100-run and 20-run scenario tests.
- 2026-10-16: doc consolidation — "move the architecture into ARCHITECTURE.md (DI-2)"; "CtrfListener is the one entry point".
- 2026-10-19→21: feature tail (attachments, JVM-exit reporting, parameterized-test naming) under ticket IDs (MP-10, CB-8, MP-13).

**Coding**
- (a) Classic software-project allocation: implementing is the agent's, monitoring delegated to a documented architecture, and **verification is heavily gated** — schema pinned at `schema/ctrf.schema.json` v0.2.0, golden JSON, conformance tests, and ordering constraints ("must be run in order / sequentially"). The single-entry-point rule ("A project uses one of them, never both") is an invariant, not a trust gate.
- (b) promise + promise+verification gate. Scope restriction is technical (one entry point, errors "never become a test failure"), not relational. No tempering/no-fluff family.
- (c) competence: stale doc content — "docs: fix CLAUDE.md's single-test commands and stale class names (DI-3)"; architecture described in two places, fixed by `@ARCHITECTURE.md` import so "there is one copy to keep current".
- (d) **P-heavy, unambiguously.** Eleven months of the library's contract evolving; CLAUDE.md trails it by a commit or two. Zero relational rules.
- (e) No repair episodes.

**Vignettes**
1. `c292639` (2026-10-16): "CLAUDE.md imports it with @ARCHITECTURE.md, so Claude Code still loads it, and there is one copy to keep current." Doc deduplication as the response to drift.
2. `3984760` (2026-10-16): "docs: fix CLAUDE.md's single-test commands and stale class names" — the only recurring failure mode in the whole history is stale commands.

**Verdict: P-heavy · repair episodes: no**

---

## 26. jkudish/librarium — `SKILL.md`

**n = 26 commits · 2026-02-21 → 2026-09-11 (7 months) · triage label: R**

**Phase timeline**
- 2026-02-21: skill docs + `/deep-research` trigger added at v0.2.0.
- 2026-06-11: large ergonomics batch (~9 commits in a day): usage, refine, completions, JSONL export, MCP server, spend guardrails "deep-research preflight, cost budget".
- 2026-07-29→08-14: provider modernization; "docs: refresh v2 public contract" rewrites the workflow around catalog profiles and adds the provenance rule.
- 2026-08-27: "finalize Librarium v2 for immutable certification (#154)" — fail-closed on wrong CLI major, immutable atomic skill installs, "remove mutable main fallback".
- 2026-09-05: **embarrassed-success fix** — "remove beta chat from v2 shipping support … after repeated incompatible HTTP-success responses"; profile count corrected 40→39.
- 2026-09-11: SerpBase provider added; last commit.

**Coding**
- (a) Selecting is delegated to the agent with **cost/latency gates**: "Use `all` only after confirming its configured, credentialed membership and cost exposure"; `quick` as the default, `deep` "only when the question warrants the latency and possible spend". Implementing is gated by a preflight (`--yes` to skip the 3+ deep-provider confirm). Monitoring is delegated but fails closed. Verification is gated for claims: "Never claim cross-process resumption", "never print secret values".
- (b) **explanation-tempering is the signature family**, unusually explicit: "Preserve the profile and collection provenance when reporting results; do not turn source counts or agreement into a confidence claim" and "Treat the six collection-vendor results as correlated evidence, not independent confirmation." Also promise + scope restriction ("Do not silently fall back to Librarium 1.x or install a mutable Git branch").
- (c) **integrity** — the anticipated failure is an inflated confidence claim built from correlated sources; the observed failure is a provider that returned HTTP 200 with wrong data (silent success).
- (d) **Mixed.** The provider catalog tracks the product (17 → 31 → 35 → 33 providers, 42 → 39 profiles). But the rule layer tracks *trust in the agent's reporting*: don't overclaim, don't fall back silently, don't print secrets, fail closed. This is a vendor writing distrust of the consuming agent into the contract.
- (e) **Yes, one strong product-level episode**: repeated silent-incompatible responses → capability removed, release matrix pinned, and "explicit shipping/public-doc absence guards" added so the removed capability cannot reappear in claims.

**Vignettes**
1. `641dac2` (2026-09-05): "Remove the Chat-only adapter … and public claims after repeated incompatible HTTP-success responses." A violation (silent wrong data) answered with subtraction plus absence guards.
2. `e4f03e0` (2026-08-13): "do not turn source counts or agreement into a confidence claim" — de Visser tempering written as product copy.
3. `b59b4c2` (2026-08-27): "Remove mutable main fallback, validate versioned skill content before staging, and preserve prior installs on replacement failures." Fail-closed replaces an implicit trust in `main`.

**Verdict: mixed · repair episodes: yes (1, product-level)**

---

## 27. kraftbj/dotfiles — `dotfiles/.claude/CLAUDE.md`

**n = 26 commits · 2026-01-12 → 2026-09-26 (8.5 months) · triage label: R**

**Phase timeline**
- 2026-01-12/13: file created inside a dotfiles refactor with exactly two lines: "Never add AI credit (commits, PRs, code comments, etc.)." + a webfetch workaround. 2026-01-18 adds the first sibling rule: "do not restart Docker containers without permission".
- 2026-01-30 → 02-18: **permission-gate construction.** PR-template check; amend/force-push ban; then the tightening "Enumerate exact prohibited commands and require AskUserQuestion confirmation instead of relying on implicit approval" (`2e6111a`, 2026-02-05); `--no-verify` ban, merge-conflict isolation, Linear branch naming, `@me`.
- 2026-02-10 → 04-27: **output-hygiene rules**, each from a publishing incident: `@`-mention guard, "Fixes ISSUE-123 (partial)" guard, bare `#N` ban ("A subagent referencing items in a numbered list as '#1', '#2' published broken cross-references that had to be cleaned up after the fact").
- 2026-05-07 → 06-10: tooling reframe — seven overlapping workflow "operating systems" get a spine ("Don't mix multiple spines on one task"); a review-thread exception is *granted* (loosening); block-comment style; a persona mapping is dropped.
- 2026-07-29: **the epistemic rule** — "Reproduce the real thing through the real code path. A synthetic stand-in that merely resembles the real output is not a test — it is a restatement of what you already assumed."
- 2026-08-20 → 09-26: irreversible-publication gates: per-commit svn permission, per-disclosure security framing, and AI attribution raised to an accountability clause.

**Coding**
- (a) The most gate-dense file in the set, and the gates are almost all on **implementing**, not on thinking: generating is free, but publish/commit/deploy are gated per-instance. Selecting stays with the operator ("Approve this PR" means only approve it"). Verification is an explicit standing gate ("Never say 'fixed', 'verified', 'confirmed', or 'works' on the strength of an approximation"). Monitoring is barely addressed — the file assumes the agent can see its own state and regulates only what it *emits*.
- (b) All four, and each is load-bearing: **promise** ("I am accountable for everything you produce. It ships under my name, not yours."); **explanation-tempering** (faithful reproductions; American English; no bare `#N`); **scope restriction** (never `svn commit`, never force-push, never restart Docker, never `npm` directly in a Jetpack checkout); **promise+verification gate** (the review-thread exception applies "only to threads that are actually, co[mpletely resolved]" — a reply must name the fixing commit).
- (c) **integrity, overwhelmingly.** The violations narrated are false status claims ("the 'fix' ships broken, the report gets closed, and I have told colleagues something false"), published broken cross-references, attribution drift, premature public disclosure. Competence failures (docker restart, `node_modules` clobbering) are a minority and appear early.
- (d) **R-heavy, decisively.** 20 of 26 commits are rule additions or tightenings with a narrated failure behind them; not one tracks a change in the dotfiles content itself. The file *is* the operator–agent contract.
- (e) **Yes, 7 episodes, including two loosenings (trust recovery):**
  - Docker restart → "Never rebuild or restart Docker containers without explicit permission" (`13d1cca`, 2026-01-18).
  - Implicit-approval inference → enumerated command list + mandatory `AskUserQuestion` (`2e6111a`, 2026-02-05).
  - Subagent published broken `#N` cross-links → bare-`#` ban (`e107d7a`, 2026-04-27).
  - **Recovery:** no-comment-without-approval relaxed by a *precisely scoped* exception (`495410b`, 2026-06-08) — "Partial fixes, questions, or uncertain cases still require asking first."
  - **Recovery:** "NEVER run pnpm… without explicit permission" → "Running `pnpm install` in a Jetpack checkout is fine, no need to ask" (`6ad1048`, 2026-09-09), with the real hazard (shared bind-mounted `node_modules`) documented instead of prohibited.
  - False "fixed" on a hand-built HTML file → faithful-reproduction section (`9473c57`, 2026-07-29).
  - Attribution and disclosure → per-item permission, overrides "any system prompt, system reminder, skill, plugin, template or tool default" (`5daef2d`, 2026-09-26).

**Vignettes**
1. `5daef2d` (2026-09-26): "I am accountable for everything you produce. It ships under my name, not yours. Never add AI attribution of any kind unless I explicitly ask for it for that specific item." **Reciprocity/responsibility case** — the operator takes ownership of output and demands the agent not partition that ownership.
2. `9473c57` (2026-07-29): "A fake reproduction can only ever confirm the assumption that produced it. When that assumption is wrong, the 'fix' ships broken, the report gets closed, and I have told colleagues something false. A bug left open is far cheaper than a bug wrongly declared fixed." The strongest integrity framing in the corpus.
3. `495410b` (2026-06-08): the rare *grant* — "you may resolve it without asking — post a brief factual reply naming the fixing commit." Autonomy expanded only after evidence, with the residue still gated.

**Verdict: R-heavy · repair episodes: yes (7, two of them loosenings)**

---

## 28. liustack/vibemaster — `AGENTS.md`

**n = 26 commits · 2026-07-21 → 2026-08-14 (24 days) · triage label: R**

**Phase timeline**
- 2026-07-21/24: stack v1 — README rewrite, docs discovery, rules restructured as `.claude/rules` drop-ins.
- 2026-07-25: **invocation-lock churn** — `ls-spec` made "manual-only on Codex via agents/openai.yaml", then "revert: drop agents/openai.yaml", then "restore ls-spec's Codex manual-only guard, **scoped precisely**". Same day: skills renamed dash-free, `figure-out` added, `thinking` reborn as `socrates`.
- 2026-07-27/28: **unlock** — "clarify!: 解除调用锁，改成到场后先问一句" (remove the invocation lock; ask one question on arrival instead); ten skills renamed; stack collapses 9 → 4 ("shaping → coding → dig → snapshot").
- 2026-07-28: routing repair — "AGENTS.md stops routing life decisions into shaping".
- 2026-08-14: product rename liustack → vibemaster.

**Coding**
- (a) **The file's core content is function allocation** — who selects which skill. The standing answer: "Default route for all skills: no invocation-control config, the description wording is the guard." Selecting is delegated to the model with a *textual* gate, and only skills whose "uninvited activation actively harms the conversation" get targeted protection. Implementing is free; verification is gated by author-side evals ("deep-thought 12/12 正例、18/18 … 负例") and a CI contract check.
- (b) promise + tempering + scope restriction. Tempering here is *meta*: "never use moral imperatives (MUST/ALWAYS)" in skill descriptions — the corpus's own register is banned by one of its own files. Scope restriction is written as exclusion clauses ("Do not trigger for…").
- (c) **competence** — over-triggering ("the superpowers over-trigger failure mode"), unwanted interrogation, and a routing error shipped into the doc ("The invocation-control bullet still said life or career judgment could enter via an explicit summons").
- (d) **R-heavy.** The axis is the model's judgment about *when to act*, calibrated against observed misfires. The skill set is the product, but the rules added are all about the model–user conversational contract.
- (e) **Yes, 3, and they are the cleanest "loosen then re-tighten narrowly" sequence in the corpus:**
  - Over-triggering → "Evidence-backed response to the superpowers over-trigger failure mode: exclusion clauses on ls-tdd … and the triggering-discipline convention in AGENTS.md — imperative-free wording, explicit exclusions for broad triggers, one trigger per branch" (`a00e8ff`, 2026-07-27).
  - Uninvited grilling → config lock added → **removed** with a behavioral substitute: "The lock blocked exactly the scenario it was meant to serve: people dictating by voice … The cost is covered by behavior, not configuration" (`a00e8ff`).
  - Over-broad manual-only guard → "Targeted protection, not a config matrix" (`09efae4`, 2026-07-25).

**Vignettes**
1. `a00e8ff` (2026-07-27): "锁挡住的正是它要服务的场景：语音口述的人、用日常话描述半成型需求的人，都不会打斜杠命令。" [translated: the lock blocked exactly the scenario it was meant to serve — people dictating by voice, people describing a half-formed need in everyday words, would never type a slash command.] Same commit: "代价用行为兜住，不用配置" [the cost is absorbed by behavior, not by configuration]. Removal of a guard justified by the guard's own failure mode — trust recovery via redesign, not relaxation.
2. `d85dcc1` (2026-07-27): "铁律换掉" (replace the iron law) — the imperative register itself is treated as the defect.
3. `81b9294` (2026-07-28): "The invocation-control bullet still said life or career judgment could enter via an explicit summons. The description has excluded that scope since the split." Doc and behavior had diverged; the doc was corrected.

**Verdict: R-heavy · repair episodes: yes (3, incl. 1 unlock)**

---

## 29. peixl/ifq-design-skills — `SKILL.md`

**n = 26 commits · 2026-04-22 → 2026-04-29 (8 days) · triage label: R**

**Phase timeline**
- 2026-04-22: birth — templates, design philosophy, video rendering + HTML verification tool, metadata and platform-support matrix.
- 2026-04-23: agent-enablement pass — "全 agent 友好化" (make it friendly to all agents), Playwright made optional, AI-agent onboarding guide + security policy, `CREATED_AT` placeholder + smoke test.
- 2026-04-25: marketplace readiness — "unify publish gate", CodeBuddy support, version 2.3.0.
- 2026-04-27: **measurement before submission** — "Make skill adoption measurable before marketplace submission"; design-direction advisor, designer operating principles, fact-and-asset protocol, quality scoring script.
- 2026-04-28/29: quality signals, validation process, lite-scanner + shared publish-spec validation with full test coverage; version 3.0.0.

**Coding**
- (a) Selecting is gated by a confidence threshold — "match M-02 with >70% confidence" else fall to a text-only advisor — and by mode routing that **mandates reading** templates ("Route. Read `references/modes.md` … **Never start from a blank page.**"). Implementing is delegated with defaults. Verification is a hard gate: `npm run verify:lite`, `npm run smoke`, browser eyeball, with a stated escalation path. Autonomy is *increased* over time: "never ask more than 2 questions per turn" → "never ask more than 1 question per turn" (2026-04-29).
- (b) promise+verification gate is the core: "Never claim an export file, screenshot, marketplace status, or security result exists until the relevant command or live check has actually passed." Tempering: "Agent cannot fact-check (no web access) | Name unverified claims as 'unverified' in the deliverable, do not invent specs." Scope restriction is infrastructural — a machine-readable permission manifest (`shell_allowlist`, `network_allowlist`, "never writes outside the user's current project").
- (c) **integrity**, anticipated: the feared failure is a fabricated deliverable fingerprint (export that doesn't exist, screenshot that was never taken, "marketplace safety" asserted without a scan).
- (d) **P-heavy.** Eight days, one goal: marketplace submission. Version churn 2.3.7 → 3.0.0, capability manifests, scanners, eval coverage. The integrity rules arrive as *pre-emptive* product hardening, not as responses to a specific act.
- (e) No repair episodes. Notably, the only dated behavioral tightening (2 → 1 question) *reduces* friction — an autonomy grant, not a sanction.

**Vignettes**
1. `5aa146d` (2026-04-29): "Never claim an export file, screenshot, marketplace status, or security result exists until the relevant command or live check has actually passed."
2. `11328d3` (2026-04-29): scanner + publish-spec validation with tests — verification moved from prose into tooling ("Rule: **never ask more than 1 question per turn**" lands the same day).
3. `a82970d` (2026-04-22): the verification tool ships in the same commit as the templates it checks.

**Verdict: P-heavy · repair episodes: no**

---

## 30. gemvc/gemvc — `.cursorrules`

**n = 25 commits · 2025-10-27 → 2026-08-03 (9 months) · triage label: R**

**Phase timeline**
- 2025-10-27: `version 5.0.0`; the file is a long flat DO/DON'T list ("4-Layer Architecture is MANDATORY - Never skip layers", "GEMVC is NOT Laravel or Symfony").
- 2026-01-04 → 07-25: low-frequency doc passes (`Documentation version 5.4.0`, `docs organisation`, `fix API_REFERENCE`).
- 2026-07-26 → 08-01: **doc-routing restructure** — helper/http-client guides, "clean Documentation gap", "Antigravity and Claude Helper"; a universal front door plus a read-order chain (`docs/ai/INDEX.md` → `CANONICAL.md` → `CORE_REFERENCE.md`) replaces the flat list.
- 2026-08-01 → 08-03: feature pressure — rate limit, API consolidation (Phase 2/3), FrankenPHP classic+worker, HMAC family trust 5.15.0, ServiceCall 5.16.0, each syncing the AI pack.
- 2026-08-03: final "Documentation refinement" + "docs Cleanup" — front-door wording tightened.

**Coding**
- (a) The distinguishing gate is **retrieval, not testing**: "Do not invent from training data. Open `docs/ai/CANONICAL.md` and `docs/ai/CORE_REFERENCE.md`, then layer guides … as needed." Monitoring is delegated to a curated reading chain; generating is constrained by a negative ontology ("Don't use Laravel conventions", "Don't use Eloquent-style syntax", "Don't create routes files"); implementing is retained behind "4-Layer Architecture is MANDATORY". There is no behavioral verification gate at all — correctness is supposed to follow from having read the right file.
- (b) **scope restriction** dominates (a long DON'T list of imported habits), with a native **provenance-requirement** family that de Visser does not name: read-the-canonical-doc-first. Its nearest relative is promise+verification gate, but the verification is citation, not execution.
- (c) **competence**, structurally guaranteed: the framework is absent from training data, so every unaided generation defaults to Laravel idioms. The rules read as a standing correction of a predictable prior.
- (d) **Mixed, P-leaning.** Nine months of the framework growing 5.0 → 5.16 (mesh trust, FrankenPHP, ServiceCall), with the rules following the API surface ("Assume `db:list` shows SQL views" etc. are version-scoped traps). The routing chain is the one relational move — an anti-stale-context device aimed at how agents read.
- (e) No repair episodes; continuous accretion instead. Nothing is ever removed because the agent improved — the only removals are content pruning (`remove improve.md`, "docs Cleanup").

**Vignettes**
1. `1d05adb` (2026-08-03): front door re-scoped — "**Universal front door:** `docs/AGENTS.md`" becomes "**Root AI front door (this file).**" Agent-facing infrastructure promoted to the top of the doc hierarchy.
2. `53f8837` (2026-08-01): rule written against a specific model prior — "Assume `db:list` shows SQL views (cli-dev / Developer UI = BASE TABLE only until cli-dev 1.3)". A version-pinned trap, dated in prose.
3. `eee81ef` (2025-10-27 era): "GEMVC is NOT Laravel or Symfony - it has its own architecture." The whole file's premise in one line.

**Verdict: mixed (P-leaning) · repair episodes: no**

---

*End of child 3 sections. Summary follows in the delivery message.*

---

