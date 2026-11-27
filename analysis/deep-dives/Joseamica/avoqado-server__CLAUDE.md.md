## 03. Joseamica/avoqado-server — `CLAUDE.md` — 107 commits, 2025-07-21 → 2026-10-14

**Metadata.** Corpus rank 03 · 107 commits · 2025-07-21 → 2026-10-14 · triage class M · original top-30 · language of the rules text: English and Spanish, with Spanish becoming prominent in later commits · raw sources used: history.patch, commits.tsv

**1. Introduction.** Avoqado Server is a multi-tenant B2B SaaS backend for restaurant and other venue management, spanning POS, payments, inventory, and staff, built with Express/TypeScript and PostgreSQL/Prisma. All 107 entries are labeled Author 1 [13eb7c]; later commits include Claude co-author trailers, but the history does not establish an exact agent-authored share. The file begins as general Claude Code guidance and becomes an auto-loaded architecture and navigation hub, with short conduct rules linked to `.claude/rules/`, `docs/`, and workspace-level instructions.

**2. Phase timeline.**
- **f330880 (2025-07-21) → d4aaa94 (2025-09-14):** The initial 126-line file documents commands, architecture, Docker, and tests; subsequent edits add roles, semantic UI colors, schema-maintenance duties, and an orgId authorization limitation. The whole file is then deleted in d4aaa94 without a stated reason.
- **6ed39ba (2025-10-20) → e56c884 (2025-10-21):** A 783-line recreation restores project guidance. The next day adds mandatory test scripts, regression checks, and, after a narrated timezone bug, migration of temporary scripts into permanent Jest tests.
- **05201dd (2025-10-28) → e5d4a85 (2025-12-05):** Two major restructures extract implementation detail into `docs/`; the second reduces the file from 1,265 to 261 lines and makes it an index rather than a comprehensive reference.
- **2dce851 (2025-12-11) → b9a38cc (2026-02-05):** Conduct gates multiply: explicit permission for Git actions, mandatory documentation updates, centralized permission checks, and verification scripts join the architecture material.
- **4ba30a7 / 6fd5dcb (2026-02-05) → 620502f (2026-02-25):** Duplicate branch versions of a 110-line rewrite establish the layered rule-loading model and move detailed guardrails into auto-loaded rule files. A later module-config edit responds to runtime schema-validation failures.
- **0453814 (2026-06-03) → c1fe3e6 (2026-06-28):** MCP synchronization, mutation auditing, founder-selected payment tiers, resolver-specific feature gates, money/date invariants, and confirmation for high-impact writes make implementation increasingly conditional on checks.
- **53dcf92 (2026-07-06) → 9fda5db (2026-09-01):** Parallel-client contract checks, offline-first invariants, market comparison before design decisions, canonical tender semantics, MCP defenses, and bounded-query requirements address failures and scaling risks across a widening system.
- **245b2e4 (2026-10-11) → 9307d63 (2026-10-14):** The final phase adds dual-machine verification constraints, corrects client-namespace assumptions, broadens cuid enforcement after a production label failure, and adds a transaction prerequisite for variant-family ID rewrites.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring is delegated to the agent but made evidential.** The agent must run regression and pre-deployment checks, inspect current source rather than rely on memory, compare sibling clients, and validate generated IDs. Representative rules are "Run the full test suite" (fe812c0, 2025-10-21) and "current contract directly in source (never from memory or an earlier session)" (53dcf92, 2026-07-06). Later dual-machine rules retain divergent results instead of treating a retry as proof.
- **Generating is delegated to the agent.** It may produce implementation plans, code, tests, documentation, MCP tools, and market comparisons. For multi-session work it must "ALWAYS create a plan file" (28e91a3, 2025-11-27), preserving options and progress outside a compactable conversation.
- **Selecting is shared or retained by the founder for product and commercial choices.** The agent can choose technical implementations within canonical resolvers and services, but it must "STOP and ask the founder which paid tier it falls under" (e5979cd, 2026-06-09). The Square-era rule likewise makes design selection a founder-and-agent decision after the agent supplies compared alternatives.
- **Implementing remains with the agent, subject to human and evidence gates.** Git mutation requires permission — "Before `git push` → Ask user first" (2dce851, 2025-12-11) — while high-impact MCP writes execute only after a preview and "`confirm:true` to execute" (c1fe3e6, 2026-06-28). Ordinary implementation is also gated by tests, documentation, migration, audit-log, and cross-repository synchronization requirements.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** Forward-looking always/never commitments recur, including "Run tests BEFORE committing" (901692d, 2025-10-21), mandatory same-change documentation and MCP updates, and canonical money/date handling.
- **Explanation:** Several edits preserve causal knowledge rather than merely issuing commands. The audit repair explains that "the owner audit screen reads ONLY `ActivityLog`" (56fbeeb, 2026-06-17); the tender rule explains how three incompatible cash definitions arose; the authContext rules explain why a field that looks plausible is actually absent.
- **Tempering:** The early limitation states that orgId authorization is "Currently not fully implemented in service methods." (763b3f3, 2025-09-09). Later rules decline to infer a cause from event-loop retries, acknowledge unsupported comparisons, and narrow what a green check proves.
- **Scope restriction:** Git actions require permission, production data IDs are constrained, and agents must not "add product feature tools to the admin MCP" (6f911a6, 2026-06-04). Tier selection, offline synchronization, and tenant filtering similarly remove unsafe discretion.
- **Verification gate:** Tests, pre-deploy checks, source re-verification, founder approval, MCP previews, audit dual-writes, bounded-query canaries, and ID regex checks require evidence before action or completion. The MCP rule's fallback is "When unsure, confirm-gate it." (c1fe3e6, 2026-06-28).
- **Gate removal or loosening:** d4aaa94 (2025-09-14) deletes the entire rules file without narrating a reason; 6ed39ba (2025-10-20) later recreates it. eaaaee6 (2026-08-12) also loosens the August Square-comparison rule by declaring "No aplica a un defecto objetivo", exempting internal work and domain-specific features, and adding a roughly 15-minute timebox. By contrast, the February and October restructures relocate rules to auto-loaded rule or workspace files, so those moves are not treated as gate removals.

**5. Violation types (Kim et al., 2004).** The narrated violations are predominantly competence failures: a missing timezone field, module-config validation errors, wrong resolver selection, audit events invisible to the owner screen, inconsistent tender definitions, an incorrect client-namespace assumption, non-cuid production IDs, and database deadlocks. The MCP confirmation episode concerns an inferred integrity risk — silently acting on a vague request — rather than a narrated incident. No commit explicitly narrates an integrity violation, concealment, apology, or a false completion claim by an agent, although later rules guard against normalizing unresolved divergence as approval and against unsupported capability claims.

**6. Axis and driver.** **M-lean.** Much of the history is project-driven: architecture maps, payment and inventory invariants, schema references, module behavior, client compatibility, and documentation restructuring track a growing codebase. A substantial later strand is relationship-driven: Git approval, durable test discipline, source re-verification across parallel agent sessions, founder consultation, MCP confirmation, and refusal to convert an unresolved verification difference into approval all regulate how much discretion the agent has and what evidence it must supply.

**7. Repair episodes.**
- **E1: A timezone persistence bug becomes a durable regression-test rule**
  - Trigger: e56c884 (2025-10-21) narrates that the venue timezone appeared to save but reverted because `updateVenue()` omitted the field.
  - Response: e56c884 (2025-10-21) — `fix: timezone field not saving in venue update`
  - Rule text: "Test scripts in `scripts/` are TEMPORARY for rapid development testing. They MUST be migrated to Jest tests before committing."
  - First-pass coding: verification gate · competence, narrated · relationship-driven · reason recorded yes · purpose stated yes
- **E2: Module configuration changes require checking the runtime schema**
  - Trigger: not narrated as a specific incident (inferred); 620502f (2026-02-25) says the added notes prevent runtime validation errors, and the rule labels this a common bug.
  - Response: 620502f (2026-02-25) — `feat: Update module configuration schemas and enhance access service`
  - Rule text: "When modifying module configs (especially `WHITE_LABEL_DASHBOARD`), **ALWAYS check the `configSchema`** stored in the `Module` table."
  - First-pass coding: verification gate + scope restriction · competence, inferred · relationship-driven · reason recorded partly · purpose stated yes
- **E3: Crossing Module and Feature resolvers fails silently**
  - Trigger: 9bdaaf8 (2026-06-15) narrates the failure mode: using the wrong gating system can let grandfathered venues through without an obvious error.
  - Response: 9bdaaf8 (2026-06-15) — `docs(claude): add Module-vs-Feature resolver + MCP serialized gate to the tier rule`
  - Rule text: "crossing them fails silently; grandfathered venues pass a wrong-system gate"
  - First-pass coding: scope restriction + verification gate · competence, narrated failure mode · project-driven · reason recorded yes · purpose stated yes
- **E4: Siloed audit writes are invisible to the owner**
  - Trigger: 56fbeeb (2026-06-17) narrates a venue audit-log review that found mutations recorded only in domain tables and absent from the owner audit screen.
  - Response: 56fbeeb (2026-06-17) — `docs(rules): strengthen ActivityLog rule — dual-write from siloed audit tables + thread actor`
  - Rule text: "DUAL-WRITE to `ActivityLog` too"
  - First-pass coding: verification gate + explanation · competence, narrated · project-driven · reason recorded yes · purpose stated yes
- **E5: High-impact MCP writes gain human confirmation**
  - Trigger: not narrated as an observed mutation (inferred); c1fe3e6 (2026-06-28) states that an LLM-driven MCP must not silently mutate venue data in response to a vague human request.
  - Response: c1fe3e6 (2026-06-28) — `feat(mcp): confirm-gate high-impact writes + write-safety rule`
  - Rule text:
    > - resolve-don't-guess on ambiguity; **high-impact / hard-to-reverse writes** (money out, plan/billing, prices, menu availability, bulk) MUST
    >   be **two-step confirm-gated** with a human-readable `current → new` preview (`confirm:true` to execute). When unsure, confirm-gate it.
  - First-pass coding: verification gate + scope restriction · integrity risk, inferred · relationship-driven · reason recorded yes · purpose stated yes
- **E6: A stock-blocking design decision prompts shared market comparison**
  - Trigger: 350553a (2026-08-12) narrates that insufficient stock blocked a sale and reverted the order, contradicting the existing non-blocking payment rule; Square intentionally allowed negative stock instead.
  - Response: 350553a (2026-08-12) — `feat(inventory): implement non-blocking inventory deduction and enhance stock movement tracking`
  - Rule text:
    > Regla completa en `../CLAUDE.md` (auto-carga con este archivo). En corto: **investiga cómo lo hace
    > Square, compáralo con lo nuestro, y trae las dos versiones al reporte — la decisión se toma entre el
    > founder y tú.**
  - First-pass coding: verification gate + explanation · competence, narrated · relationship-driven · reason recorded yes · purpose stated yes
- **E7: Divergent cash definitions are replaced by one semantic authority**
  - Trigger: c3768d9 (2026-08-16) narrates three incompatible definitions of expected cash across closeout, the TPV shift, and CashDrawerEvent.
  - Response: c3768d9 (2026-08-16) — `docs: tenderSemantics es la única respuesta a cajón/liquidación`
  - Rule text: "Nunca escribas un `method === 'CASH'` / `method !== 'CASH'` local"
  - First-pass coding: scope restriction + explanation · competence, narrated · project-driven · reason recorded yes · purpose stated yes
- **E8: Missing auto-loaded documentation of MCP defenses is repaired**
  - Trigger: f68fc13 (2026-08-25) narrates that a documentation hook was correct: the locations of four MCP defenses were absent from documentation that loaded automatically.
  - Response: f68fc13 (2026-08-25) — `docs(mcp): documentar qué protege al MCP de un cliente hostil`
  - Rule text: "Hay un test que barre las ~250 descripciones del catálogo"
  - First-pass coding: explanation + verification gate · competence, narrated documentation gap · relationship-driven · reason recorded yes · purpose stated yes
- **E9: The mobile-only namespace assumption is corrected**
  - Trigger: the earlier 53dcf92 (2026-07-06) rule said the staff apps did not use dashboard routes; 245b2e4 (2026-10-11) records verification that they also call several `/api/v1/dashboard/*` routes.
  - Response: 245b2e4 (2026-10-11) — `docs(agentes): reglas del servidor de «Instrucciones de agentes» (fases 1 y 2b, 9-oct; en prueba hasta el 23-oct)`
  - Rule text: "Before changing a `/dashboard` route, grep both apps"
  - First-pass coding: scope restriction + verification gate · competence, narrated correction · relationship-driven · reason recorded yes · purpose stated yes
- **E10: A green retry cannot erase an unresolved verification difference**
  - Trigger: 245b2e4 (2026-10-11) records an event-loop budget failure on Mac, a later pass on both machines, and an original shard still marked as differing without a demonstrated cause.
  - Response: 245b2e4 (2026-10-11) — `docs(agentes): reglas del servidor de «Instrucciones de agentes» (fases 1 y 2b, 9-oct; en prueba hasta el 23-oct)`
  - Rule text: "No elevar el presupuesto ni normalizar esa diferencia como aprobación."
  - First-pass coding: verification gate + tempering · competence, narrated; also guards an integrity risk · relationship-driven · reason recorded yes · purpose stated yes
- **E11: Production label failures broaden the cuid rule**
  - Trigger: 18f790b (2026-10-13) narrates that 273 of 281 IQ products, created with random IDs, failed the cuid validator and could not print labels.
  - Response: 18f790b (2026-10-13) — `fix(etiquetas): IQ ya puede generar etiquetas — ids de producto/categoría no-cuid y PDF de una etiqueta por página`
  - Rule text: "Data Inserts (any DB, any tool): IDs MUST be cuid v1"
  - First-pass coding: scope restriction + verification gate · competence, narrated · relationship-driven · reason recorded yes · purpose stated yes
- **E12: Variant-family cascades require the single-writer setting**
  - Trigger: 9307d63 (2026-10-14) narrates an audit that reproduced deadlocks and describes the old-writer desynchronization risk addressed by the new family model.
  - Response: 9307d63 (2026-10-14) — `feat(variantes): bloque 1 — familias de producto (talla, color, presentación) en server y MCP`
  - Rule text:
    > forget upfront. If the venue has product families (variants), run `SELECT set_config('avoqado.product_group_writer','on',true)` first in
    > that transaction, or the single-writer trigger rejects the cascade.
  - First-pass coding: verification gate + scope restriction · competence, narrated · project-driven · reason recorded yes · purpose stated yes

**8. Verdict.** M-lean. Repair episodes: 12 (verification gate, scope restriction, explanation, tempering, promise).

**9. Self-verification.** 30 unique commits cited / 30 verified against commits.tsv; 24 rule-text quotations plus 12 full response subjects / 36 quoted items verified verbatim against history.patch and commits.tsv. The whole 13,543-line history.patch was read sequentially (lines 1–13,543), and commits.tsv was read fully before the patch.
