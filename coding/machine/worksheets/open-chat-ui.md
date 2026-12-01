# Machine worksheet — floriandotorg/open-chat-ui/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | c2b40f6 (2026-04-04) | "- **Auth guard**: All `/chat`, `/settings`, `/api/*` routes are protected in `hooks.server.ts`. Server load functions and API handlers use `requireUser(locals.user)` (never `locals.user!`)." | NO (EC2 fails) | NO | NA |
| R2 | eb77e87 (2026-04-05) | "Run lint (`bun run lint -- --fix`) and type checking (`bun run check`) after every finished feature." | YES (both hold) | NO | NA |
| R3 | ad768b3 (2026-05-04) | "The dev server running at http://localhost:5179/ (if not, ask the user to start it). The user is [email] and the password is "test"." | YES (both hold) | NO | YES |
| R4 | fddbfbb (2026-05-04) | "| `.tts-glass` (scoped, `TtsPlayer.svelte`) | Always-dark glass for the TTS player which renders white-on-dark in both color schemes. Don't reuse — prefer `.liquid-glass`. |" | NO (EC2 fails) | NO | YES |
| R5 | fddbfbb (2026-05-04) | "All glass variants use `backdrop-filter: blur(40-50px) saturate(1.8)` plus a multi-layer box-shadow stack: a 0.5px outline, a soft drop shadow, an inner top highlight, and an inner bottom shadow. Never override the shadow or `backdrop-filter`; if you need a different look, add a new utility instead of forking values." | NO (EC2 fails) | NO | NA |
| R6 | fddbfbb (2026-05-04) | "**Nesting rule (important).** A `backdrop-filter` parent creates a containing block that weakens any child `backdrop-filter`. If you want inner glass bars (e.g. a sidebar header that the list scrolls behind), the parent must NOT have `backdrop-filter`. That's why the desktop sidebar uses `.sidebar-surface` (solid background) instead of `.liquid-glass` — the inner `.liquid-glass-bar-top` / `.liquid-glass-bar-bottom` need an opaque-ish backdrop to read as proper glass. Mobile sidebar still uses `.liquid-glass` because it overlays chat content; the inner bars there are intentionally subtler." | NO (EC1 fails) | YES | NA |
| R7 | fddbfbb (2026-05-04) | "Never stack `bg-white` / `bg-gray-*` / `dark:bg-neutral-*` on top of `.liquid-glass` — it cancels the blur. Use translucent tints instead:" | NO (EC2 fails) | YES | YES |
| R8 | fddbfbb (2026-05-04) | "- Accent colors are: blue-500/600 (primary action), violet-500/600 (thinking), emerald-500/600 (files, success), red-500/600 (destructive). Avoid introducing new accent hues." | NO (EC1 fails) | NO | YES |
| R9 | 5972c23 (2026-05-04) | "**Prefix order (critical).** Always declare `-webkit-backdrop-filter` *before* the unprefixed `backdrop-filter`. Lightning CSS (Tailwind v4's production minifier) dedupes the pair and keeps the last declaration; if `backdrop-filter` comes first, only `-webkit-backdrop-filter` survives the build, Firefox loses the effect entirely, and the surface degrades to a flat semi-transparent fill in production while still looking correct in dev. Same rule applies to any new `backdrop-filter` declaration you add, including in `<style>` blocks of components." | NO (EC2 fails) | YES | NA |
| R10 | be7ba50 (2026-05-04) | "**iOS PWA standalone gotcha.** When the app runs as an installed PWA on iOS (`display-mode: standalone`), WebKit fails to paint `backdrop-filter` on elements that are `position: absolute|fixed` inside an `overflow: hidden` ancestor — which is every glass bar in this app. The surface degrades to its flat semi-transparent fill while still rendering correctly in mobile Safari and Mac Safari. `layout.css` has a scoped `@supports (-webkit-touch-callout: none) { @media (display-mode: standalone) }` block that adds `will-change: backdrop-filter` to the three glass classes to force layer promotion. Do NOT swap that for `transform: translateZ(0)` — it would clobber the Tailwind translate utilities used for the mobile sidebar slide animation. If you add a new glass utility, include it in that block." | NO (EC2 fails) | YES | NO (stated audit) |
| R11 | bd03953 (2026-05-04) | "**iOS PWA standalone gotcha.** When the app runs as an installed PWA on iOS (`display-mode: standalone`), WebKit fails to paint `backdrop-filter` on elements that are `position: absolute|fixed` inside an `overflow: hidden` ancestor — which is every glass bar in this app. The surface degrades to its flat semi-transparent fill while still rendering correctly in Chrome and Mac Safari. `layout.css` applies `transform: translateZ(0)` to the three glass classes unconditionally to force GPU layer promotion so the filter has a source to sample. This is safe with the Tailwind v4 utilities used for the mobile sidebar slide because Tailwind v4 maps `translate-x-*` to the CSS `translate` property (not `transform`), and `transition-transform` transitions both. Do NOT replace the explicit transform with `will-change: backdrop-filter` — the hint isn't strong enough to fix iOS PWA standalone. If you add a new glass utility, include it in that block." | NO (EC2 fails) | YES | YES |
| R12 | 085b444 (2026-05-04) | "2. *No `overflow: hidden` on glass ancestors.* `backdrop-filter` cannot reach past an `overflow: hidden` parent, so any glass element inside such a chain falls back to a flat gauze on iOS. The chat `<main>` and the inner `flex-1` wrapper around `{children}` are therefore `overflow: visible` with `min-h-0` to let the flex children still shrink. Only the actual scroll viewport (the message container's `overflow-y-auto`) owns clipping. If you wrap glass in a new container, never give that container `overflow: hidden`." | NO (EC1 fails) | YES | NA |
| R13 | ad00570 (2026-07-31) | "Prefer self-documenting names and structure over comments. Don't restate what the code already says; reserve comments for non-obvious cross-system invariants (e.g. the iOS Safari `backdrop-filter` rules documented in `src/routes/layout.css`)." | NO (EC2 fails) | NO | NA |
| R14 | ad00570 (2026-07-31) | "- **Providers**: `LLMProvider` interface in `src/lib/server/providers/types.ts`; each provider is a factory function registered in `providers/index.ts`. Use the provider's official SDK directly (no Vercel AI SDK). `chat` is an `AsyncGenerator<ChatStreamEvent>`; yield `usage` before `done`; catch SDK errors and yield `{ type: 'error', error }` instead of throwing." | NO (EC2 fails) | NO | NA |
| R15 | ad00570 (2026-07-31) | "Runes exclusively (`$state`, `$derived`, `$effect`, `$props`, `$bindable`). Event handlers are `onclick`/`onsubmit` (not `on:click`). Slot content uses `{@render children()}` with `Snippet` typing." | NO (EC2 fails) | NO | NA |
| R16 | ad00570 (2026-07-31) | "Never edit `pb_data/` by hand." | NO (EC1 fails) | NO | NA |
| R17 | ad00570 (2026-07-31) | "Prefer adding fields/indexes — removing or renaming drops data." | NO (EC2 fails) | YES | NA |
| R18 | ad00570 (2026-07-31) | "write `createdAt`/`updatedAt` explicitly (not auto-managed)." | NO (EC2 fails) | NO | NA |
| R19 | 02dd643 (2026-09-28) | "Never hand roll optimistic state or reverts in components." | NO (EC1 fails) | NO | NA |
| R20 | 02dd643 (2026-09-28) | "Reverse proxies must not compress PocketBase's `/api/realtime` (gzip buffers small SSE frames)." | NO (EC1 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: not stated | 721a33a (2026-05-04) | checking: gated (automatic: `bun run lint` and `bun run check`) (held by the agent → gated (automatic: `bun run lint` and `bun run check`)) | Verification gate (standard) | Not stated (inferred) | Relationship | Title only | — |
| E2: Liquid glass styling was broken in production; the added rul | 5972c23 (2026-05-04) | acting: held by the agent (new rule) | Promise | Competence (project code) | Project | Partly | — |
| E3: Liquid glass was broken in an installed iOS PWA; the added r | be7ba50 (2026-05-04) | acting: held by the agent (new rule) | Promise | Competence (project code) | Project | Partly | — |
| E4: The commit title says the iOS PWA fix needed another attempt | bd03953 (2026-05-04) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Partly | — |
| E5: The commit title says the iOS PWA fix needed yet another att | 085b444 (2026-05-04) | acting: held by the agent (new rule) | Promise | Competence (instructions) | Relationship | Partly | — |
| E6: not stated | ad00570 (2026-07-31) | acting: held by the agent (new rule) | Scope limit | Not stated (owner preference stated) | Relationship | Title only | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 02dd643 (2026-09-28) | 17 | 177 |
| R2 | Revision | 329fa49 (2026-04-21) | 2 | 16 |
| R3 | Reversion | ad00570 (2026-07-31) | 8 | 88 |
| R4 | Reversion | ad00570 (2026-07-31) | 6 | 88 |
| R5 | None (censored) | 02dd643 (2026-09-28) | 9 | 147 |
| R6 | Revision | 085b444 (2026-05-04) | 4 | 0 |
| R7 | Reversion | ad00570 (2026-07-31) | 6 | 88 |
| R8 | Reversion | ad00570 (2026-07-31) | 6 | 88 |
| R9 | None (censored) | 02dd643 (2026-09-28) | 8 | 147 |
| R10 | Revision | bd03953 (2026-05-04) | 1 | 0 |
| R11 | Revision | 085b444 (2026-05-04) | 1 | 0 |
| R12 | None (censored) | 02dd643 (2026-09-28) | 5 | 147 |
| R13 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R14 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R15 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R16 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R17 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R18 | None (censored) | 02dd643 (2026-09-28) | 3 | 59 |
| R19 | None (censored) | 02dd643 (2026-09-28) | 0 | 0 |
| R20 | None (censored) | 02dd643 (2026-09-28) | 0 | 0 |
