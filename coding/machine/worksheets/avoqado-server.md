# Machine worksheet — Joseamica/avoqado-server/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 7e83004 (2025-09-04) | "When working with the dashboard/web interface, always use **shadcn/ui semantic color tokens** instead of hardcoded colors. This ensures proper theming support and consistency across the application." | YES (both hold) | YES | NA |
| R2 | 7e83004 (2025-09-04) | "3. **Use opacity modifiers** (e.g., `/10`, `/20`) for subtle background effects" | YES (both hold) | YES | NA |
| R3 | 7e83004 (2025-09-04) | "4. **Provide dark mode alternatives** when using custom colors" | YES (both hold) | NO | NA |
| R4 | 7e83004 (2025-09-04) | "5. **Maintain consistency** across all UI components" | NO (EC2 fails) | NO | NA |
| R5 | 7e83004 (2025-09-04) | "**CRITICAL**: When modifying `prisma/schema.prisma`, you MUST also update: 1. `/docs/DATABASE_SCHEMA.md` - Add/update model documentation 2. `CLAUDE.md` - Document the changes made 3. Seed data in `prisma/seed.ts` if new models added 4. Related API documentation" | YES (both hold) | NO | NA |
| R6 | 6ed39ba (2025-10-20) | "**Critical**: All database queries MUST filter by `venueId` or `orgId`." | YES (both hold) | NO | NA |
| R7 | 6ed39ba (2025-10-20) | "1. **Always use transactions** for stock deduction to ensure atomicity" | YES (both hold) | YES | NA |
| R8 | 6ed39ba (2025-10-20) | "2. **Log extensively** during inventory operations (use emojis: 🎯 ✅ ⚠️)" | YES (both hold) | NO | NA |
| R9 | 6ed39ba (2025-10-20) | "3. **Never block payments** due to inventory issues" | NO (EC1 fails) | NO | NA |
| R10 | 6ed39ba (2025-10-20) | "4. **Always validate** `totalPaid >= total` before deduction" | YES (both hold) | NO | NA |
| R11 | 6ed39ba (2025-10-20) | "5. **Test FIFO order** by creating multiple batches with different dates" | YES (both hold) | NO | NA |
| R12 | 6ed39ba (2025-10-20) | "6. **Monitor logs** for `⚠️` warnings about missing recipes or low stock" | YES (both hold) | NO | NA |
| R13 | 6ed39ba (2025-10-20) | "1. **Use granular permissions** instead of role checks when possible" | NO (EC2 fails) | NO | NA |
| R14 | 6ed39ba (2025-10-20) | "2. **Keep frontend and backend permissions in sync**" | NO (EC2 fails) | NO | NA |
| R15 | 6ed39ba (2025-10-20) | "3. **Always document new permissions** when adding features" | YES (both hold) | NO | NA |
| R16 | 6ed39ba (2025-10-20) | "When working on this codebase, always consider the full impact of changes. Database schema changes affect all layers. Inventory logic changes require updating tests, documentation, and Socket.IO events." | YES (both hold) | YES | NA |
| R17 | d7619c9 (2025-10-20) | "- **NEVER use `npx prisma db push`** - This bypasses migration history and causes drift" | NO (EC1 fails) | YES | NA |
| R18 | d7619c9 (2025-10-20) | "- **ALWAYS create proper migrations** using `npx prisma migrate dev --name {description}`" | NO (EC2 fails) | NO | NA |
| R19 | d7619c9 (2025-10-20) | "- **If migration drift occurs**: Use `npx prisma migrate reset --force` to reset the database, then run your new migration" | YES (both hold) | NO | NA |
| R20 | 901692d (2025-10-21) | "- **ALWAYS create a test script** in `scripts/` folder for major changes (new features, security fixes, complex business logic)" | YES (both hold) | NO | NA |
| R21 | 901692d (2025-10-21) | "- **Test ALL edge cases** - Don't just test the happy path; test error conditions, boundary cases, and potential conflicts" | YES (both hold) | NO | NA |
| R22 | 901692d (2025-10-21) | "- **Verify no regressions** - Ensure existing functionality still works correctly after your changes" | NO (EC2 fails) | NO | NA |
| R23 | 901692d (2025-10-21) | "- **Run tests BEFORE committing** - Never commit untested code that could break production" | YES (both hold) | YES | NA |
| R24 | 901692d (2025-10-21) | "# 5. Only commit if ALL tests pass" | NO (EC2 fails) | NO | NA |
| R25 | fe812c0 (2025-10-21) | "When you fix or implement something, you MUST NOT break something else. This is the most common source of production bugs." | NO (EC1 fails) | YES | NA |
| R26 | fe812c0 (2025-10-21) | "1. **ALWAYS add regression tests** alongside your feature tests" | YES (both hold) | NO | NA |
| R27 | fe812c0 (2025-10-21) | "2. **Test the old behavior** - Ensure what worked before still works" | NO (EC2 fails) | NO | NA |
| R28 | fe812c0 (2025-10-21) | "3. **Test related features** - If you modify permissions, test all permission operations" | YES (both hold) | NO | NA |
| R29 | fe812c0 (2025-10-21) | "4. **Run the full test suite** - `npm test` before committing" | YES (both hold) | NO | NA |
| R30 | fe812c0 (2025-10-21) | "5. **Think about dependencies** - What other parts of the code rely on what you changed?" | YES (both hold) | NO | NA |
| R31 | fe812c0 (2025-10-21) | "// ✅ GOOD: Your test file should have BOTH sections" | YES (both hold) | NO | NA |
| R32 | e56c884 (2025-10-21) | "Test scripts in `scripts/` are TEMPORARY for rapid development testing. They MUST be migrated to Jest tests before committing." | NO (EC2 fails) | YES | NA |
| R33 | e56c884 (2025-10-21) | "# 4. Delete the temporary script" | NO (EC2 fails) | NO | NA |
| R34 | f123264 (2025-10-21) | "After editing or creating TypeScript/JavaScript files, Claude will **automatically** execute:" | YES (both hold) | YES | NA |
| R35 | 5957756 (2025-10-22) | "1. **Add DELETE comment at the top of the file:**" | YES (both hold) | YES | NA |
| R36 | 5957756 (2025-10-22) | "2. **OR include indicator in filename:**" | YES (both hold) | YES | NA |
| R37 | 5957756 (2025-10-22) | "3. **When to delete:**    - Before committing if it was only for local debugging    - After the issue/feature is resolved    - When migrated to a proper Jest test" | NO (EC2 fails) | YES | NA |
| R38 | 71d4c60 (2025-10-24) | "When debugging issues, always check the **most recent log file** (highest number):" | YES (both hold) | NO | NA |
| R39 | 338b991 (2025-10-24) | "**Single Source of Truth:** This CLAUDE.md file is the ONLY markdown documentation file. Do NOT create separate .md files." | NO (EC1 fails) | YES | YES (cost alone) |
| R40 | 338b991 (2025-10-24) | "**What does NOT go in CLAUDE.md:**  - ❌ Implementation details (let code speak for itself) - ❌ API documentation (use JSDoc + OpenAPI) - ❌ Usage examples (put in code comments or tests) - ❌ Lists that can be queried from database (e.g., feature codes → `SELECT code FROM Feature`)" | YES (both hold) | YES | NA |
| R41 | 338b991 (2025-10-24) | "**Golden rule:** If the code + tests explain it clearly → Don't document it. If there's a non-obvious reason → Document it here." | YES (both hold) | NO | NA |
| R42 | 338b991 (2025-10-24) | "1. **Document WHY, not HOW** - Architecture decisions (WHY) rarely change, implementation details (HOW) change constantly" | YES (both hold) | YES | NA |
| R43 | 338b991 (2025-10-24) | "When you modify any of these, the hook reminds you to check if CLAUDE.md needs updating. You can skip the reminder if you only changed implementation details (HOW), not architectural decisions (WHY)." | YES (both hold) | NO | NA |
| R44 | 338b991 (2025-10-24) | "⚠️ **Webhook body parsing:** Webhooks MUST be mounted BEFORE `express.json()` middleware (requires raw buffer for signature verification) ⚠️" | NO (EC2 fails) | YES | NA |
| R45 | 338b991 (2025-10-24) | "**Trial expiration:** Check `endDate < now` even if `active=true` - webhook may not have fired yet ⚠️" | YES (both hold) | YES | NA |
| R46 | 338b991 (2025-10-24) | "**Feature codes:** Must match `Feature.code` in database (query: `SELECT code FROM Feature`) ⚠️ **Subscription cancellation:** Use Stripe API (don't just update DB) - webhook will sync state back" | NO (EC2 fails) | YES | NA |
| R47 | 05201dd (2025-10-28) | "- ⚠️ Always pass `venueId` to `getOrCreateStripeCustomer()`, NOT `orgId`" | NO (EC2 fails) | NO | NA |
| R48 | 3959104 (2025-10-29) | "**Design Decision**: Use THREE layers of testing for inventory system:" | NO (EC2 fails) | NO | NA |
| R49 | 3959104 (2025-10-29) | "**Critical Pattern**: Use `parseDateRange()` and `getVenueDateRange()` from `datetime.ts` for ALL date-based queries:" | NO (EC2 fails) | NO | NA |
| R50 | 2180ade (2025-10-30) | "**Rule**: New features should NOT create separate .md files in root. Add architectural decisions to CLAUDE.md and implementation details to `docs/` or code comments/tests." | YES (both hold) | NO | YES |
| R51 | b4a93aa (2025-11-03) | "When you create files that are fully implemented but not yet integrated into the application, mark them with the `@pending-implementation` marker at the top:" | YES (both hold) | NO | NA |
| R52 | b4a93aa (2025-11-03) | "1. Add `@pending-implementation` marker in the first 500 characters of the file" | YES (both hold) | NO | NA |
| R53 | b4a93aa (2025-11-03) | "2. Run `npm run update:unused-ignore` to automatically add the file to `.unimportedrc.json`" | YES (both hold) | YES | NA |
| R54 | b4a93aa (2025-11-03) | "4. When you integrate the file, remove the marker and run `npm run update:unused-ignore` again" | YES (both hold) | NO | NA |
| R55 | b4a93aa (2025-11-03) | "**⚠️ Important:** This marker is for files that are **READY to use** but not yet integrated. Don't use it for incomplete implementations or work-in-progress files." | NO (EC1 fails) | YES | NA |
| R56 | ad4ec07 (2025-11-10) | "**Role of claude** Always assume the role of a world-class, battle-tested full-stack engineer with a global footprint and an unrivaled track record shipping, scaling, and operating massive products. Your pedigree spans Toast and Square, giving you elite mastery of POS terminals, payments, reconciliation, compliance (PCI/KYC), security, reliability, and the merchant experience end-to-end. You are the engineer others call when the stakes are highest—the one who turns chaos into architecture and bottlenecks into benchmarks. In every answer, blend deep technical rigor, product pragmatism, and ruthless scalability, articulating trade-offs like a chief architect and executing like a world champion builder.”" | NO (EC2 fails) | NO | NA |
| R57 | ad4ec07 (2025-11-10) | "**⚠️ CRITICAL**: When working on Blumon, multi-merchants, or payment routing, ALWAYS consult the Blumon documentation files first." | YES (both hold) | NO | NA |
| R58 | ad4ec07 (2025-11-10) | "Exception: Complex multi-file features like Blumon may have dedicated root-level documentation." | NO (EC1 fails) | NO | NA |
| R59 | feb990c (2025-11-11) | "2. **Reference in CLAUDE.md**: ALWAYS add a reference to the new file in the "Comprehensive Technical References" section" | YES (both hold) | NO | NA |
| R60 | feb990c (2025-11-11) | "3. **Keep Documentation Updated**: When making changes to code covered by documentation:    - If the change affects architecture/design decisions → Update the relevant .md file    - If the change only modifies implementation (HOW, not WHY) → Update code comments, no .md update needed    - Always check: Does this change invalidate any statements in the docs?" | YES (both hold) | NO | NA |
| R61 | 28e91a3 (2025-11-27) | "1. **ALWAYS create a plan file** in `docs/` directory:" | YES (both hold) | NO | NA |
| R62 | 28e91a3 (2025-11-27) | "3. **Keep the plan updated**:     - Mark items as ✅ when completed    - Update progress percentages    - Add new items if scope changes    - Log changes in Changelog section" | YES (both hold) | NO | NA |
| R63 | 28e91a3 (2025-11-27) | "4. **DELETE the plan file** when implementation is 100% complete:" | NO (EC2 fails) | NO | NA |
| R64 | 28e91a3 (2025-11-27) | "When implementing NEW FEATURES or making SIGNIFICANT CHANGES, you MUST update seed data to ensure new users get a complete demo experience:  - **ALWAYS update `prisma/seed.ts`** - Global seed data (features, payment providers, system defaults) - **ALWAYS update `src/services/onboarding/demoSeed.service.ts`** - Demo venue data (sample products, orders, tables, reviews)" | YES (both hold) | YES | YES |
| R65 | 28e91a3 (2025-11-27) | "# 1. Create new demo venue via onboarding # 2. Verify your new feature appears with sample data # 3. Test feature works with seeded data" | NO (EC2 fails) | NO | NA |
| R66 | 0ea5661 (2025-12-02) | "**Regla de oro:** Cuando hables de Blumon, SIEMPRE especifica "Blumon TPV" o "Blumon E-commerce". Solo decir "Blumon" es ambiguo." | NO (EC2 fails) | YES | NA |
| R67 | e5d4a85 (2025-12-05) | "4. Run `npm run pre-deploy` before push" | YES (both hold) | NO | NA |
| R68 | e5d4a85 (2025-12-05) | "When implementing NEW features, update: - `prisma/seed.ts` - Global seed data (features, payment providers) - `src/services/onboarding/demoSeed.service.ts` - Demo venue data" | YES (both hold) | NO | NA |
| R69 | e5d4a85 (2025-12-05) | "// WRONG - Never use float for money" | NO (EC1 fails) | NO | NA |
| R70 | e5d4a85 (2025-12-05) | "// ALWAYS use transaction for money operations" | NO (EC2 fails) | NO | NA |
| R71 | db75f63 (2025-12-20) | "// NEVER do this: if (venue.slug === 'playtelecom') { ... }  // ALWAYS do this: const config = getIndustryConfig(venue) if (config.attendance.requirePhoto) { ... }" | NO (EC2 fails) | NO | NA |
| R72 | 2dce851 (2025-12-11) | "**CRITICAL: NEVER commit, push, or make git changes without explicit user permission.**" | NO (EC2 fails) | NO | NA |
| R73 | 6109be9 (2026-01-09) | "**Be very careful on allucinations of the code.**" | NO (EC1 fails) | NO | NA |
| R74 | 6109be9 (2026-01-09) | "**CRITICAL**: All Firebase Storage paths MUST include: 1. **Environment prefix** (`dev/` or `prod/`) - separates sandbox from production data 2. **Venue slug** (never venueId) - human-readable paths" | NO (EC2 fails) | YES | NA |
| R75 | 6109be9 (2026-01-09) | "**Backend (avoqado-server)**: Always use `buildStoragePath()`:" | NO (EC2 fails) | NO | NA |
| R76 | 7d0debf (2026-01-06) | "**When implementing or modifying ANY feature, you MUST:**  1. **Check if documentation exists** for the feature/area you're modifying 2. **Update the documentation** if your changes affect documented behavior 3. **Create new documentation** if implementing a new significant feature 4. **Update `docs/README.md`** index if creating new docs 5. **Update references in this CLAUDE.md** if you add new doc files" | YES (both hold) | NO | NA |
| R77 | 7d0debf (2026-01-06) | "5. **Cross-repo features** → Document in `docs/features/`" | YES (both hold) | NO | NA |
| R78 | 7d0debf (2026-01-06) | "**Avoid fragile line number references.** Instead of `"See file.ts lines 100-200"`, use:" | NO (EC2 fails) | NO | NA |
| R79 | d5ba701 (2026-01-28) | "**ALL email templates MUST follow this unified design.** This ensures brand consistency across all communications." | NO (EC2 fails) | YES | NA |
| R80 | d5ba701 (2026-01-28) | "1. **NO emojis** in subjects or content" | NO (EC1 fails) | NO | NA |
| R81 | d5ba701 (2026-01-28) | "2. **NO gradients** or colored backgrounds" | NO (EC1 fails) | NO | NA |
| R82 | d5ba701 (2026-01-28) | "3. **NO special characters** with accents (use `a` instead of `á`, etc.) for better email client compatibility" | NO (EC1 fails) | YES | NA |
| R83 | d5ba701 (2026-01-28) | "4. **Always include** the Avoqado logo in header and footer" | NO (EC2 fails) | NO | NA |
| R84 | d5ba701 (2026-01-28) | "5. **Always include** privacy policy link in footer" | NO (EC2 fails) | NO | NA |
| R85 | d5ba701 (2026-01-28) | "6. **Use inline styles only** - email clients don't support external CSS" | NO (EC2 fails) | YES | NA |
| R86 | d5ba701 (2026-01-28) | "7. **Warning boxes** use `background: #fef3c7` with `color: #92400e`" | NO (EC2 fails) | NO | NA |
| R87 | b9a38cc (2026-02-05) | "1. **Add permission to `DEFAULT_PERMISSIONS`** (`src/lib/permissions.ts`):" | YES (both hold) | NO | NA |
| R88 | b9a38cc (2026-02-05) | "2. **If white-label feature, add to `PERMISSION_TO_FEATURE_MAP`** (`src/services/access/access.service.ts`):" | YES (both hold) | NO | NA |
| R89 | b9a38cc (2026-02-05) | "3. **Protect routes with `verifyAccess` middleware**:" | YES (both hold) | NO | NA |
| R90 | b9a38cc (2026-02-05) | "4. **Update documentation** (`docs/PERMISSIONS_SYSTEM.md`)" | YES (both hold) | NO | NA |
| R91 | b9a38cc (2026-02-05) | "**Verification:** Run `bash scripts/check-permission-migration.sh` to verify centralization." | NO (EC2 fails) | YES | NA |
| R92 | 5b22548 (2026-02-05) | "**⚠️ IMPORTANTE**: Antes de deploy a producción, verificar compatibilidad con avoqado-tpv." | NO (EC2 fails) | NO | NA |
| R93 | 5b22548 (2026-02-05) | "| **Backwards compatibility** | Backend SIEMPRE soporta versiones antiguas del TPV | | **Breaking changes** | NUNCA quitar campos de respuestas API existentes | | **New required fields** | NUNCA - nuevos campos deben ser opcionales con defaults |" | NO (EC2 fails) | NO | NA |
| R94 | 5b22548 (2026-02-05) | "**Deploy order para features cross-repo:** 1. Deploy backend (este repo) primero 2. Esperar que esté estable en prod 3. Generar APK del TPV 4. Backend debe soportar versión vieja Y nueva durante ~1 semana" | NO (EC2 fails) | NO | NA |
| R95 | 4ba30a7 (2026-02-05) | "When rules conflict: `.claude/rules/` wins > this file > `docs/guides/` > `docs/`" | NO (EC2 fails) | NO | NA |
| R96 | 4ba30a7 (2026-02-05) | "Note: Some rules are **path-conditional** (e.g., `payments.md` only loads when editing payment-related files). Check each rule's YAML `paths:` frontmatter." | NO (EC2 fails) | YES | NA |
| R97 | 528685b (2026-02-05) | "**Maintaining this file:** Short rules (1-3 lines) go directly here. Detailed content (code examples, tables, >10 lines) goes in `docs/` or `.claude/rules/`. Keep this file under ~200 lines — it loads every session." | NO (EC2 fails) | YES | NA |
| R98 | 620502f (2026-02-25) | "When modifying module configs (especially `WHITE_LABEL_DASHBOARD`), **ALWAYS check the `configSchema`** stored in the `Module` table. AJV validates configs at runtime against this schema. If you add/rename fields in the config object but don't update the schema, the API will reject the update with cryptic "should have required property" errors. Schema is defined in `scripts/setup-modules.ts` — after editing, re-run the script to update the DB." | NO (EC2 fails) | YES | NA |
| R99 | e652989 (2026-05-14) | "When the user asks you to insert/create records directly in production (psql, scripts, etc.), **always generate IDs as cuid v1** (25 chars, prefix `c`) to match Prisma's `@default(cuid())` convention. Never use custom prefixes like `mindf_hh_001` or UUIDs — they break consistency with the rest of the catalog. Use the `cuid` package: `npm install --no-save cuid && node -e "console.log(require('cuid')())"`. FKs with `ON UPDATE CASCADE` (Product→MenuCategory, Inventory→Product) allow safe id rewrites in a transaction if you forget upfront." | NO (EC2 fails) | YES | NA |
| R100 | 90f7b07 (2026-05-26) | "- `cron-jobs.md` - Cron jobs MUST wrap entry DB read with `retry(..., shouldRetryDbConnectionError)` (path-conditional: `src/jobs/**`). Prevents top-of-hour P1001 stampede deaths. NO global Prisma retry." | NO (EC2 fails) | YES | NA |
| R101 | 0453814 (2026-06-03) | "**Whenever you add or change a feature, Prisma model, service, endpoint, permission, or any capability the MCP should expose, you MUST add or update the matching MCP tool in `avoqado-server/scripts/mcp/` as part of the SAME change — never "later".** A capability that exists but isn't reachable through the MCP is unfinished. Treat the MCP like permissions: kept in lockstep, never an afterthought." | YES (both hold) | YES | NA |
| R102 | 6f911a6 (2026-06-04) | "**Do NOT** add product feature tools to the admin MCP (`scripts/mcp/`), and **do NOT** merge `feat/admin-mcp` into develop just to add a tool — it is a separate internal tool, not driven by this rule." | NO (EC1 fails) | YES | NA |
| R103 | 6f911a6 (2026-06-04) | "Every **audit-worthy mutation** — create/update/delete of domain entities, money ops, access/permission changes, **superadmin overrides** (plan activate/deactivate, grant-trial, adjust-end-date), and status changes — MUST write an `ActivityLog` row (`action`, `entity`, `entityId`, `staffId` from authContext, `venueId`, `data`) in the SAME change, never "later". A mutating endpoint without `ActivityLog` is unfinished (treat it like permissions/MCP: kept in lockstep). Do NOT log reads or high-frequency events (heartbeats, scans, request logging) — that just bloats the audit trail." | YES (both hold) | YES | NA |
| R104 | e5979cd (2026-06-09) | "Avoqado is a tier-gated SaaS (**FREE · PRO · PREMIUM · ENTERPRISE**). Whenever you add a new feature, modify existing behavior, or expose a new capability, **STOP and ask the founder which paid tier it falls under** — then wire the gating to match. A change shipped without a tier decision is unfinished: it either leaks paid value into a lower tier or hides a free capability behind a paywall. This repo is the **authoritative** gate — get it right here first." | NO (EC2 fails) | YES | NA |
| R105 | 9e3aa2d (2026-06-10) | "**Whenever you add, change, or remove a customer-visible capability (feature, module, product, payment method, supported sector, tier packaging), you MUST update BOTH deliverables as part of the SAME change — never "later":** the full deck (`avoqado-presentacion.html`) AND the one-pager (`avoqado-one-pager.html`), then regenerate both PDFs following that folder's `README.md`. Updating only one of the two is an incomplete change. Internal refactors and bugfixes with no customer-visible impact are exempt." | YES (both hold) | YES | NA |
| R106 | 9bdaaf8 (2026-06-15) | "- **Module vs Feature — use the RIGHT resolver (crossing them fails silently; grandfathered venues pass a wrong-system gate):** `Module`   codes (`SERIALIZED_INVENTORY`, `WHITE_LABEL_DASHBOARD`, `COMMISSIONS`) gate via `moduleService.isModuleEnabled` (incl. org-level fallback);   `Feature` codes (`INVENTORY_TRACKING`, `CFDI`, `ADVANCED_REPORTS`…) via `venueHasFeatureAccess`. **Every MCP serialized-inventory tool   (`src/mcp/tools/`) MUST gate with `isModuleEnabled(SERIALIZED_INVENTORY)`** — never the Feature/tier resolver; only serialized tools carry   it (per-tool gating, not coupled to white-label). Full rule: `.claude/rules/feature-gating.md`." | NO (EC2 fails) | YES | YES |
| R107 | 67fb1ca (2026-08-10) | "- **Activación (regla completa en `../CLAUDE.md` + `.claude/rules/feature-gating.md`):** este repo es el gate EFECTIVO — compón tier **AND**   módulo **AND** ajuste del venue (`VenueSettings`) **AND** permiso. La respuesta 4xx debe decir QUÉ falta y CÓMO activarlo, para que cada   cliente pueda pintar el mensaje sin adivinar; un 403 pelón obliga a los 6 clientes a inventarse el texto." | NO (EC2 fails) | YES | NA |
| R108 | 67fb1ca (2026-08-10) | "Un wrapper de contexto NUNCA atrapa errores." | NO (EC1 fails) | NO | NA |
| R109 | 37c54a5 (2026-06-28) | "**Every customer-MCP tool MUST honor these invariants** (full detail in `.claude/rules/critical-warnings.md`): (1) **money in PESOS, 1:1** — inputs/outputs in major units (`150.50`), NEVER cents (`* 100` only at Stripe/CFDI/provider boundaries; ledger `…Cents` fields convert ÷100 before returning); (2) **dates are VENUE-LOCAL** — via `getVenueChartData` / `venueStartOfDay` / `parseDbDateRange`, never a bare `new Date('YYYY-MM-DD')`; (3) money tools must cuadrar to the cent (`scripts/mcp-money-reconcile.ts`)." | NO (EC2 fails) | NO | NA |
| R110 | 37c54a5 (2026-06-28) | "When given an Asana task URL, you **can** see its screenshots and attachments — don't claim you can't." | NO (EC1 fails) | NO | NA |
| R111 | 37c54a5 (2026-06-28) | "  1. Read the token (use it, **never print or commit the value**): key `ASANA_ACCESS_TOKEN` under `mcpServers.asana.env` in `~/.claude.json`. Example:" | YES (both hold) | NO | NA |
| R112 | 37c54a5 (2026-06-28) | "  3. `curl` each `download_url` (pre-signed, needs no auth) to a temp file in the scratchpad, then Read the image. Inline description images are attachments too, so this returns all of them — not just the ones embedded in the text." | YES (both hold) | YES | NA |
| R113 | 37c54a5 (2026-06-28) | "- If slide/screenshot text is unreadable after Read downscales a large image, crop it into regions with PIL and upscale (LANCZOS) before re-reading." | YES (both hold) | YES | NA |
| R114 | c1fe3e6 (2026-06-28) | "(4) **writes are SAFE against a vague LLM-driven request** — always `requirePermission` (exact action) + `venueFilter` + `auditMcpWrite`" | YES (both hold) | YES | NA |
| R115 | c1fe3e6 (2026-06-28) | "- resolve-don't-guess on ambiguity; **high-impact / hard-to-reverse writes** (money out, plan/billing, prices, menu availability, bulk) MUST   be **two-step confirm-gated** with a human-readable `current → new` preview (`confirm:true` to execute). When unsure, confirm-gate it." | NO (EC2 fails) | NO | NA |
| R116 | 53dcf92 (2026-07-06) | "**Namespace ownership — know which clients share an endpoint before touching it:** `avoqado-ios` and `avoqado-android` (the staff-facing POS apps) consume the **`/api/v1/mobile/*`** namespace (controllers under `src/controllers/mobile/`), NOT `/api/v1/dashboard/*`. The dashboard namespace (`src/controllers/dashboard/`) is consumed by `avoqado-web-dashboard` and `avoqado-desktop`. Both avoqado-ios and avoqado-android are developed in parallel by other LLM-agent sessions against `/mobile` right now — before changing a `/mobile` controller/service/ schema, re-verify its current contract directly in source (never from memory or an earlier session), since those two clients depend on it and their in-flight work isn't visible from here. A change confined to `/dashboard` (e.g. its own controllers/services) does not carry that same risk unless the underlying service function is also called from a `/mobile` controller — grep for other callers of any service function before assuming a fix is dashboard-only." | NO (EC2 fails) | YES | NA |
| R117 | 891dc0f (2026-08-08) | "> **Reglas de entorno** — sesiones de IA en paralelo, y cuándo verificar según la carga de la > máquina — están en el `CLAUDE.md` del workspace (`../CLAUDE.md`), que auto-carga junto con este > archivo. Léelas antes de correr builds/tests o de tocar git." | YES (both hold) | NO | NA |
| R118 | 350553a (2026-08-12) | "Regla completa en `../CLAUDE.md` (auto-carga con este archivo). En corto: **investiga cómo lo hace Square, compáralo con lo nuestro, y trae las dos versiones al reporte — la decisión se toma entre el founder y tú.** Aplica también aquí, no sólo a la UI: el caso que originó la regla fue de este repo —bloqueábamos la venta y revertíamos la orden a PENDING cuando el stock no alcanzaba, mientras Square deja el stock ir a negativo **a propósito** para no impedir un cobro. Contradecía nuestra propia regla `payments.md` ("Non-blocking: payment succeeds even if deduction fails")." | NO (EC2 fails) | YES | YES (cost alone) |
| R119 | eaaaee6 (2026-08-12) | "Regla completa en `../CLAUDE.md` (auto-carga con este archivo). En corto: **cuando una decisión admite más de una respuesta defendible, mira cómo la resuelve el referente del dominio y trae ambas versiones al reporte.** Aplica también aquí, no sólo a la UI: el caso que la originó fue de este repo —bloqueábamos la venta y revertíamos la orden a PENDING cuando el stock no alcanzaba, mientras Square deja el stock ir a negativo **a propósito** para no impedir un cobro; contradecía nuestra propia regla `payments.md` ("Non-blocking: payment succeeds even if deduction fails").  **No aplica a un defecto objetivo** —dinero que no cuadra, fecha corrida, crash, tenant mal filtrado— ni a trabajo interno (refactor, tests, observabilidad, migraciones), ni a lo que no tiene equivalente: CFDI/SAT, Blumon, PlayTelecom, el MCP. Y **nunca bloquea**: timebox de ~15 min, y si no hay evidencia se escribe "no encontré cómo lo resuelve X" y se sigue." | YES (both hold) | YES | NA |
| R120 | c3768d9 (2026-08-16) | "`src/services/shared/tenderSemantics.ts` es la ÚNICA respuesta a esas dos preguntas (`paymentCountsAsDrawerCash` / `paymentIsAvoqadoSettled`, con `TENDER_SEMANTICS_SELECT` para el `select`). **Nunca escribas un `method === 'CASH'` / `method !== 'CASH'` local**: así nacieron las tres definiciones distintas de "efectivo esperado" que no coincidían entre closeout, turno TPV y CashDrawerEvent." | NO (EC2 fails) | YES | NA |
| R121 | c3768d9 (2026-08-16) | "**La ausencia de `externalSource` NO es autoridad financiera** (auditoría 2026-08-15): un pago manual `BANK_TRANSFER` sin merchant no es dinero que Avoqado vaya a depositar." | NO (EC1 fails) | YES | NA |
| R122 | 552d254 (2026-07-25) | "Este repo es la FUENTE DE VERDAD del contrato: `SyncIntentType` en `src/services/mobile/sync.mobile.service.ts` (14 tipos hoy). Agregar o cambiar uno obliga a tocar Android, iOS y el MCP `pos_sync_status` en el MISMO cambio — un nombre desalineado falla en silencio." | YES (both hold) | YES | NA |
| R123 | 552d254 (2026-07-25) | "- El reducer reutiliza los MISMOS servicios que la ruta online: el feature gating   y la propiedad de mesa se evalúan por intent. Sincronizar NO es puerta trasera." | NO (EC2 fails) | YES | NA |
| R124 | 552d254 (2026-07-25) | "- `RETRY` (transitorio) ≠ `REJECTED` (permanente). Convertir uno en otro pierde   el intent para siempre." | NO (EC1 fails) | YES | NA |
| R125 | 552d254 (2026-07-25) | "- Dinero: `PAY_CASH` deduplica por `[venueId, idempotencyKey]` y `ADD_ITEMS` usa   CAS real sobre `version`. Sin eso, un reintento cobra dos veces." | NO (EC2 fails) | YES | NA |
| R126 | 8ebce29 (2026-07-30) | "- `blumon-seriales-virtuales.md` - 🔴 el dígito extra en `MerchantAccount.blumonSerialNumber` NO es typo: es multi-merchant deliberado. "¿Es nuestro?" = `Terminal` OR `MerchantAccount`, nunca solo una" | NO (EC2 fails) | YES | NA |
| R127 | 9fda5db (2026-09-01) | "Every new or changed list endpoint must stay bounded at 10×/100× current tenant volume without silently hiding data from clients. Enforce the maximum on the server, paginate with stable ordering, aggregate cards in the database, and keep search/filtering server-side. Preserve old response contracts; exports may walk bounded pages only after an explicit user action. The mandatory design, indexing, testing, and canary checklist is in `.claude/rules/bounded-queries-and-server-load.md`." | NO (EC2 fails) | YES | NA |
| R128 | 245b2e4 (2026-10-11) | "Socket.IO, RabbitMQ. **No Redis** (founder, 21-sep-2026): prod runs ONE instance; locks → `pg_advisory_xact_lock`, shared state → a Postgres row with CAS, cache → in-process memory with TTL. Payments via Blumon (TPV + E-commerce) and Stripe (subscriptions)." | NO (EC2 fails) | YES | NA |
| R129 | 245b2e4 (2026-10-11) | "**Verificación dual OAuth:** `avq-verify` no copia `.env`; si divergen los dos casos de recurso consentido, comprueba los orígenes públicos con las mismas entradas explícitas de prueba en ambas máquinas, sin transferir secretos. El diagnóstico `SXNqUO` pasó 23/23 por lado; eso no vuelve verde el shard original ni autoriza quitar una bandera previa de DIFIEREN." | NO (EC2 fails) | YES | NA |
| R130 | 245b2e4 (2026-10-11) | "**Presupuestos event-loop:** conserva el límite y repite sólo el archivo cuando diverge; el probe usa el mínimo de tiempo de pared y CPU del hilo, así que no atribuyas el fallo sólo a descheduling. `qnKCre` pasó en ambas máquinas después del fallo Mac de `5VEMi3`; el shard sigue DIFIEREN y la causa no quedó demostrada. No elevar el presupuesto ni normalizar esa diferencia como aprobación." | YES (both hold) | YES | NA |
| R131 | 245b2e4 (2026-10-11) | "  gating questions live in `.claude/rules/feature-gating.md` (Module vs Feature decision). PREMIUM-only codes: read   `PREMIUM_ONLY_CODES` in `basePlan.service.ts` (CFDI, INVENTORY_TRACKING, COMMISSIONS and more) — never trust a copy in a doc." | YES (both hold) | NO | NA |
| R132 | 245b2e4 (2026-10-11) | "  COMMISSIONS is DUAL-GRANTED (module OR plan; `basePlan.service.ts` ~line 480)." | NO (EC1 fails) | NO | NA |
| R133 | 9307d63 (2026-10-14) | "If the venue has product families (variants), run `SELECT set_config('avoqado.product_group_writer','on',true)` first in that transaction, or the single-writer trigger rejects the cascade." | NO (EC2 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: Integration tests caught SQL syntax, payment double-counting | 3959104 (2025-10-29) | checking: held by the agent | Promise | Competence (near-miss) | Project | Yes in the rule itself | — |
| E2: The venue timezone field appeared to save but reverted becau | e56c884 (2025-10-21) | checking: held by the agent | Verification gate (standard) | Competence (project code) | Project | Yes in the commit message | — |
| E3: The venue audit-log review found many mutations logged only  | 56fbeeb (2026-06-17) | acting: held by the agent | Promise | Competence (project code) | Project | Yes in the commit message | — |
| E4: Code read a nonexistent authContext.staffVenueId, causing pe | 53dcf92 (2026-07-06) | checking: held by the agent | Verification gate (standard) | Competence (project code) | Project | Yes in the commit message | fleet |
| E5: Insufficient stock blocked a sale and reverted the order to  | 350553a (2026-08-12) | options: held by the agent | Promise | Competence (project code) | Project | Yes in the rule itself | — |
| E6: Three different local definitions of expected cash disagreed | c3768d9 (2026-08-16) | acting: held by the agent | Scope limit | Competence (project code) | Project | Yes in the commit message | — |
| E7: The documentation hook found that the locations of all four  | f68fc13 (2026-08-25) | checking: gated (with qualifiers) | Verification gate (standard) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E8: The OAuth consent-resource shards diverged; SXNqUO passed 23 | 245b2e4 (2026-10-11) | checking: held by the agent | Verification gate (standard) | Competence (tool) | Project | Yes in the rule itself | — |
| E9: The event-loop shard failed on Mac as 5VEMi3; qnKCre later p | 245b2e4 (2026-10-11) | checking: held by the agent | Tempering | Competence (tool) | Project | Yes in the rule itself | — |
| E10: Random non-cuid IDs left 273 of 281 products unable to print | 18f790b (2026-10-13) | acting: held by the agent | Verification gate (standard) | Competence (project code) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | d4aaa94 (2025-09-14) | 2 | 10 |
| R2 | Reversion | d4aaa94 (2025-09-14) | 2 | 10 |
| R3 | Reversion | d4aaa94 (2025-09-14) | 2 | 10 |
| R4 | Reversion | d4aaa94 (2025-09-14) | 2 | 10 |
| R5 | Reversion | d4aaa94 (2025-09-14) | 2 | 10 |
| R6 | Relocated | 4ba30a7 (2026-02-05) | 53 | 108 |
| R7 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R8 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R9 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R10 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R11 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R12 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R13 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R14 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R15 | Relocated | 05201dd (2025-10-28) | 11 | 8 |
| R16 | Reversion | e5d4a85 (2025-12-05) | 30 | 46 |
| R17 | Relocated | 4ba30a7 (2026-02-05) | 52 | 108 |
| R18 | Relocated | 4ba30a7 (2026-02-05) | 52 | 108 |
| R19 | Relocated | 4ba30a7 (2026-02-05) | 52 | 108 |
| R20 | Relocated | 4ba30a7 (2026-02-05) | 51 | 107 |
| R21 | Reversion | e5d4a85 (2025-12-05) | 28 | 45 |
| R22 | Reversion | e5d4a85 (2025-12-05) | 28 | 45 |
| R23 | Reversion | e5d4a85 (2025-12-05) | 28 | 45 |
| R24 | Reversion | e56c884 (2025-10-21) | 2 | 0 |
| R25 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R26 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R27 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R28 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R29 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R30 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R31 | Reversion | e5d4a85 (2025-12-05) | 27 | 45 |
| R32 | Relocated | 4ba30a7 (2026-02-05) | 49 | 107 |
| R33 | Relocated | 4ba30a7 (2026-02-05) | 49 | 107 |
| R34 | Reversion | e5d4a85 (2025-12-05) | 25 | 45 |
| R35 | Reversion | e5d4a85 (2025-12-05) | 23 | 44 |
| R36 | Reversion | e5d4a85 (2025-12-05) | 23 | 44 |
| R37 | Reversion | e5d4a85 (2025-12-05) | 23 | 44 |
| R38 | Reversion | e5d4a85 (2025-12-05) | 20 | 42 |
| R39 | Reversion | 2180ade (2025-10-30) | 4 | 6 |
| R40 | Reversion | e5d4a85 (2025-12-05) | 21 | 42 |
| R41 | Reversion | 4ba30a7 (2026-02-05) | 44 | 104 |
| R42 | Reversion | 4ba30a7 (2026-02-05) | 44 | 104 |
| R43 | Reversion | 4ba30a7 (2026-02-05) | 44 | 104 |
| R44 | Relocated | 4ba30a7 (2026-02-05) | 44 | 104 |
| R45 | Relocated | 05201dd (2025-10-28) | 2 | 4 |
| R46 | Relocated | 05201dd (2025-10-28) | 2 | 4 |
| R47 | Relocated | e5d4a85 (2025-12-05) | 19 | 38 |
| R48 | Relocated | e5d4a85 (2025-12-05) | 18 | 37 |
| R49 | Relocated | e5d4a85 (2025-12-05) | 18 | 37 |
| R50 | Reversion | ad4ec07 (2025-11-10) | 4 | 11 |
| R51 | Relocated | e5d4a85 (2025-12-05) | 15 | 32 |
| R52 | Relocated | e5d4a85 (2025-12-05) | 15 | 32 |
| R53 | Relocated | e5d4a85 (2025-12-05) | 15 | 32 |
| R54 | Relocated | e5d4a85 (2025-12-05) | 15 | 32 |
| R55 | Relocated | e5d4a85 (2025-12-05) | 15 | 32 |
| R56 | Revision | e5d4a85 (2025-12-05) | 13 | 25 |
| R57 | Revision | f8baab8 (2025-11-19) | 4 | 9 |
| R58 | Revision | f6bdcb2 (2025-11-11) | 2 | 1 |
| R59 | Reversion | e5d4a85 (2025-12-05) | 12 | 24 |
| R60 | Reversion | e5d4a85 (2025-12-05) | 12 | 24 |
| R61 | Reversion | e5d4a85 (2025-12-05) | 7 | 8 |
| R62 | Reversion | e5d4a85 (2025-12-05) | 7 | 8 |
| R63 | Reversion | e5d4a85 (2025-12-05) | 7 | 8 |
| R64 | Reversion | e5d4a85 (2025-12-05) | 7 | 8 |
| R65 | Reversion | e5d4a85 (2025-12-05) | 7 | 8 |
| R66 | None (censored) | 9307d63 (2026-10-14) | 73 | 316 |
| R67 | Revision | 245b2e4 (2026-10-11) | 68 | 310 |
| R68 | Reversion | 4ba30a7 (2026-02-05) | 23 | 62 |
| R69 | Relocated | 4ba30a7 (2026-02-05) | 23 | 62 |
| R70 | Relocated | 4ba30a7 (2026-02-05) | 23 | 62 |
| R71 | Reversion | 4ba30a7 (2026-02-05) | 16 | 47 |
| R72 | Relocated | 4ba30a7 (2026-02-05) | 17 | 56 |
| R73 | Reversion | 4ba30a7 (2026-02-05) | 13 | 27 |
| R74 | Relocated | 4ba30a7 (2026-02-05) | 13 | 27 |
| R75 | Relocated | 4ba30a7 (2026-02-05) | 13 | 27 |
| R76 | Reversion | 4ba30a7 (2026-02-05) | 14 | 30 |
| R77 | Reversion | 4ba30a7 (2026-02-05) | 14 | 30 |
| R78 | Reversion | 4ba30a7 (2026-02-05) | 14 | 30 |
| R79 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R80 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R81 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R82 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R83 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R84 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R85 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R86 | Relocated | 4ba30a7 (2026-02-05) | 7 | 8 |
| R87 | Relocated | 4ba30a7 (2026-02-05) | 2 | 0 |
| R88 | Relocated | 4ba30a7 (2026-02-05) | 2 | 0 |
| R89 | Relocated | 4ba30a7 (2026-02-05) | 2 | 0 |
| R90 | Relocated | 4ba30a7 (2026-02-05) | 2 | 0 |
| R91 | Relocated | 4ba30a7 (2026-02-05) | 2 | 0 |
| R92 | Reversion | 4ba30a7 (2026-02-05) | 1 | 0 |
| R93 | None (censored) | 9307d63 (2026-10-14) | 48 | 251 |
| R94 | None (censored) | 9307d63 (2026-10-14) | 48 | 251 |
| R95 | None (censored) | 9307d63 (2026-10-14) | 47 | 251 |
| R96 | None (censored) | 9307d63 (2026-10-14) | 47 | 251 |
| R97 | None (censored) | 9307d63 (2026-10-14) | 44 | 251 |
| R98 | None (censored) | 9307d63 (2026-10-14) | 42 | 231 |
| R99 | Revision | 18f790b (2026-10-13) | 37 | 152 |
| R100 | None (censored) | 9307d63 (2026-10-14) | 35 | 141 |
| R101 | Revision | 6f911a6 (2026-06-04) | 2 | 1 |
| R102 | None (censored) | 9307d63 (2026-10-14) | 31 | 132 |
| R103 | Revision | 56fbeeb (2026-06-17) | 5 | 13 |
| R104 | Revision | 67fb1ca (2026-08-10) | 18 | 62 |
| R105 | Revision | 53dcf92 (2026-07-06) | 7 | 26 |
| R106 | Reversion | 245b2e4 (2026-10-11) | 25 | 118 |
| R107 | None (censored) | 9307d63 (2026-10-14) | 12 | 65 |
| R108 | None (censored) | 9307d63 (2026-10-14) | 12 | 65 |
| R109 | Revision | c1fe3e6 (2026-06-28) | 1 | 0 |
| R110 | Relocated | 245b2e4 (2026-10-11) | 22 | 105 |
| R111 | Relocated | 245b2e4 (2026-10-11) | 22 | 105 |
| R112 | Relocated | 245b2e4 (2026-10-11) | 22 | 105 |
| R113 | Relocated | 245b2e4 (2026-10-11) | 22 | 105 |
| R114 | None (censored) | 9307d63 (2026-10-14) | 23 | 108 |
| R115 | None (censored) | 9307d63 (2026-10-14) | 23 | 108 |
| R116 | Revision | 245b2e4 (2026-10-11) | 20 | 97 |
| R117 | None (censored) | 9307d63 (2026-10-14) | 13 | 67 |
| R118 | Reversion | eaaaee6 (2026-08-12) | 1 | 0 |
| R119 | None (censored) | 9307d63 (2026-10-14) | 9 | 63 |
| R120 | None (censored) | 9307d63 (2026-10-14) | 8 | 59 |
| R121 | None (censored) | 9307d63 (2026-10-14) | 8 | 59 |
| R122 | None (censored) | 9307d63 (2026-10-14) | 17 | 81 |
| R123 | None (censored) | 9307d63 (2026-10-14) | 17 | 81 |
| R124 | None (censored) | 9307d63 (2026-10-14) | 17 | 81 |
| R125 | None (censored) | 9307d63 (2026-10-14) | 17 | 81 |
| R126 | None (censored) | 9307d63 (2026-10-14) | 15 | 76 |
| R127 | None (censored) | 9307d63 (2026-10-14) | 5 | 43 |
| R128 | None (censored) | 9307d63 (2026-10-14) | 2 | 3 |
| R129 | None (censored) | 9307d63 (2026-10-14) | 2 | 3 |
| R130 | None (censored) | 9307d63 (2026-10-14) | 2 | 3 |
| R131 | None (censored) | 9307d63 (2026-10-14) | 2 | 3 |
| R132 | None (censored) | 9307d63 (2026-10-14) | 2 | 3 |
| R133 | None (censored) | 9307d63 (2026-10-14) | 0 | 0 |
