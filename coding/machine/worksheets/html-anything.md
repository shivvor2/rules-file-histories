# Machine worksheet — clockless-org/html-anything/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | be77620 (2026-05-09) | "description: Turn any file or URL into a single self-contained HTML page that is the best reading and interaction experience for THAT specific content. Trigger on "convert to HTML", "render as HTML", "make a webpage from", or when the user provides a file/URL alongside a request to view/share it nicely." | YES (both hold) | YES | YES (owner preference) |
| R2 | be77620 (2026-05-09) | "Your job is to **look at a sample of the input**, decide what UI helps a human read *this thing*, and produce the HTML+CSS+JS that renders it. Then **inline the full data into the HTML**." | YES (both hold) | YES | NO (reliability evidence) |
| R3 | be77620 (2026-05-09) | "1. **Identify the source.**    - File: use extension + content sniff (`Read` the file).    - URL: match against patterns (github.com/owner/repo, medium.com/*,      substack.com/*, etc.) (`WebFetch` the URL)." | NO (EC2 fails) | NO | NA |
| R4 | be77620 (2026-05-09) | "2. **Look up the matching prompt** in `prompts/<source-type>.md`. The    prompt contains source-specific guidance for design decisions and the    data shape you'll work with. If no specific prompt fits, use    `prompts/default.md`." | YES (both hold) | YES | NA |
| R5 | be77620 (2026-05-09) | "3. **Read a sample, not the whole thing.** ~5–15 KB is plenty." | YES (both hold) | YES | YES |
| R6 | be77620 (2026-05-09) | "4. **Design the page**, following the source-specific prompt's guidance." | YES (both hold) | NO | YES |
| R7 | be77620 (2026-05-09) | "- Light + dark mode (via `prefers-color-scheme`)." | NO (EC2 fails) | NO | YES |
| R8 | be77620 (2026-05-09) | "- Mobile-first responsive layout." | NO (EC2 fails) | NO | NA |
| R9 | be77620 (2026-05-09) | "- Search box that filters or highlights matching content." | NO (EC2 fails) | NO | YES |
| R10 | be77620 (2026-05-09) | "- "Copy as Markdown" button where it makes sense." | YES (both hold) | NO | NA |
| R11 | be77620 (2026-05-09) | "- Single self-contained HTML — inline CSS, inline JS, no external      dependencies except a Google Font import if useful." | NO (EC2 fails) | NO | YES |
| R12 | be77620 (2026-05-09) | "5. **Inline the full data.** Embed it as a JSON literal:" | NO (EC2 fails) | NO | YES |
| R13 | be77620 (2026-05-09) | "6. **Write the file** to `<input-stem>.html` next to the input (or    wherever the user asked)." | NO (EC2 fails) | NO | NA |
| R14 | be77620 (2026-05-09) | "**Adding a new source** = drop a new `<source>.md` in `prompts/`, following the same shape as existing ones. No code changes, no registration step. The skill auto-finds it." | NO (EC2 fails) | YES | NA |
| R15 | be77620 (2026-05-09) | "- **Single file out.** No multi-file SPAs. Email-attachable." | NO (EC2 fails) | YES | YES |
| R16 | be77620 (2026-05-09) | "- **Self-contained.** Must work offline by double-clicking." | NO (EC2 fails) | YES | YES |
| R17 | be77620 (2026-05-09) | "- **Don't render data through the LLM.** You see the sample only. The   full data is inlined into the HTML and rendered client-side by JS you   write. This way the same skill handles a 50-row CSV and a 500K-row   CSV the same way." | YES (both hold) | YES | NA |
| R18 | be77620 (2026-05-09) | "- **Don't write a generic template.** Read the sample. Look at the   shape. Pick the layout that fits *this* content. A different sample of   the same source should produce a different design." | NO (EC2 fails) | YES | YES |
| R19 | bf7b348 (2026-05-09) | "description: Turn any file or URL into a single self-contained interactive HTML infographic — analyze the content, extract patterns, visualize them, then inline the original data so users can drill in. when_to_use: User says "convert to HTML", "render as HTML", "make a webpage from", "analyze and visualize", asks for an "interactive" or "browsable" version of a file, or pastes a file path / URL with a request to view, share, understand, or get insights from it." | YES (both hold) | YES | YES |
| R20 | 368507d (2026-05-09) | "2. **Read [`prompts/_design.md`](./prompts/_design.md) first.** It has    the Clockless design tokens (colors, fonts, spacing, radius, shadow    scales, the Google Fonts import line) every output must use. Apply    these regardless of source type. They are non-negotiable so all    html-anything outputs feel like one product line." | NO (EC2 fails) | YES | YES |
| R21 | 368507d (2026-05-09) | "- Search where the content has searchable items." | NO (EC2 fails) | NO | NO (reliability evidence) |
| R22 | d93e338 (2026-05-09) | "New long-document sources should follow the same pattern." | NO (EC2 fails) | NO | NA |
| R23 | a08d08d (2026-05-09) | "**hypothesis discipline** (every inferred cause / risk / call-site is labeled with a visible "Hypothesis" chip; no certainty claims)." | NO (EC2 fails) | NO | NA |
| R24 | a04d16a (2026-05-09) | "Outputs are **analytical only** — never accounting, tax, or legal advice — and the family prompt enforces a footer to that effect." | NO (EC2 fails) | NO | YES |
| R25 | f5f52a2 (2026-05-09) | "Outputs are read-only audits, not editing tools." | NO (EC2 fails) | NO | NA |
| R26 | d36ab68 (2026-05-09) | "- **Geo outputs are tile-free.** GPX / KML / itinerary / location-   history pages render geometry as **inline SVG** only. Do not embed   Leaflet, Mapbox, Google Maps, OpenStreetMap tiles, or any other   basemap provider. The parser pre-projects coordinates into a   cosine-corrected viewBox so polylines + place dots line up; add a   faint graticule rather than a tile background." | NO (EC2 fails) | YES | NA |
| R27 | 55b22c0 (2026-05-09) | "- **Research outputs are fetch-free.** Bookmarks / bibliography /   URL-list / reading-list pages render entirely from the file's   metadata. Never fetch the saved URLs at render or click time — no   favicon services, no OpenGraph unfurls, no link previews, no   dead-link verification calls. Open-original links are plain   `<a href target="_blank" rel="noopener noreferrer">`. Duplicate,   stale, and dead-link flags are heuristic-only hypotheses, not   verdicts." | NO (EC2 fails) | NO | NA |
| R28 | 49d6f5c (2026-05-09) | "outputs are organizational summaries — never medical, legal, immigration, or insurance advice. The page never diagnoses, prognoses, prescribes, recommends a treatment, computes a statute of limitations, opines on a motion, or tells the user what to file / take / pay." | NO (EC2 fails) | NO | NA |
| R29 | 49d6f5c (2026-05-09) | "Out-of-range lab rows are flagged with the canonical phrase *"outside the reference range printed on this row"* — never *"abnormal"*." | NO (EC2 fails) | NO | NA |
| R30 | 49d6f5c (2026-05-09) | "Deadlines are *"dates listed on this document"*." | NO (EC2 fails) | NO | NA |
| R31 | 49d6f5c (2026-05-09) | "`examples/legal-chronology/` are **fully synthetic**; do not commit real records." | NO (EC1 fails) | NO | NA |
| R32 | 309d59e (2026-05-09) | "Keep shareable reports aggregate-first; do not include a raw-message   appendix unless the user explicitly asks for one." | NO (EC2 fails) | NO | NA |
| R33 | c73f44d (2026-05-10) | "**Metadata only — never opens the actual image or video files.**" | NO (EC1 fails) | NO | YES |
| R34 | c786144 (2026-05-10) | "**Photos are recorded as metadata only — never embedded.**" | NO (EC2 fails) | NO | NA |
| R35 | b401e00 (2026-05-10) | "**No outreach copy. URLs are shown but never clickable.**" | NO (EC2 fails) | NO | NA |
| R36 | 694d60c (2026-05-10) | "description: Turn an idea, file, folder, or URL into a polished live HTML page. Use when the user wants a webpage, interactive teaching site, visual report, dashboard, atlas, browsable export, or shareable HTML artifact from a prompt or source. when_to_use: User says "make a webpage", "create a teaching site", "turn this into HTML", "visualize/analyze this", "make a dashboard/report/atlas", gives a file/folder/URL to make browsable, or names a data source they want exported and converted." | NO (EC2 fails) | NO | YES |
| R37 | 694d60c (2026-05-10) | "Your job is to turn **an idea, file, folder, URL, or exported dataset** into a polished live HTML page the user can open, share, or publish." | NO (EC2 fails) | YES | YES |
| R38 | 694d60c (2026-05-10) | "Do not present this as a parser, CLI, or internal pipeline. The user only needs to understand:" | NO (EC1 fails) | NO | NA |
| R39 | 694d60c (2026-05-10) | "Everything else is your responsibility: source understanding, export guidance, style choice, page design, asset generation, implementation, browser verification, and final handoff." | NO (EC2 fails) | NO | NA |
| R40 | 694d60c (2026-05-10) | "Return a working HTML artifact, not a proposal." | NO (EC2 fails) | NO | NA |
| R41 | 694d60c (2026-05-10) | "Handle these input modes automatically:" | YES (both hold) | NO | NA |
| R42 | 694d60c (2026-05-10) | "Do not ask the user to pick a style by default. Use `auto`." | NO (EC2 fails) | NO | NA |
| R43 | 694d60c (2026-05-10) | "Ask a question only when the target is genuinely ambiguous or the next step could expose private data unexpectedly." | NO (EC1 fails) | NO | NA |
| R44 | 694d60c (2026-05-10) | "- If generated images, sprite sheets, thumbnails, or other local media make   the page materially better, create an `assets/` folder next to the HTML." | YES (both hold) | NO | NA |
| R45 | 694d60c (2026-05-10) | "- If the user asks for "single-file", inline CSS, JS, data, and assets into   one HTML file where practical." | NO (EC2 fails) | NO | NA |
| R46 | 694d60c (2026-05-10) | "- Give the path/link to the HTML. - Mention important generated assets if any. - Mention browser verification. - Do not explain the internal pipeline unless the user asks." | YES (both hold) | NO | NA |
| R47 | 694d60c (2026-05-10) | "Pick a style automatically from the user's intent and source. Treat styles as behavior and page shape, not a superficial CSS skin." | YES (both hold) | NO | NA |
| R48 | 694d60c (2026-05-10) | "Honor explicit style direction in natural language:  - "make it a tutorial" / "teach me" → lean `teaching`. - "make it more app-like" → lean `interactive-studio`. - "less academic" → reduce paper/report voice. - "more dashboard-like" → increase density, filters, charts. - "more editorial" → stronger narrative, scroll story, reading rhythm. - "more playful" → richer visuals, while keeping content accurate." | NO (EC2 fails) | NO | NA |
| R49 | 694d60c (2026-05-10) | "If the user names a source but has no file yet, read the matching    prompt in `prompts/<source>.md` and give concise export steps. Stop    after the export guidance unless the file is already available." | YES (both hold) | NO | NA |
| R50 | 694d60c (2026-05-10) | "For ideas/briefs, create a structured content plan yourself. Use      web verification for current or high-stakes facts." | YES (both hold) | NO | NA |
| R51 | 694d60c (2026-05-10) | "If the chosen    style has a prompt in `prompts/styles/<style>.md`, read and follow it." | YES (both hold) | NO | NA |
| R52 | 694d60c (2026-05-10) | "Create the HTML/CSS/JS directly. Keep the page useful, interactive,    mobile-responsive, and content-specific." | NO (EC2 fails) | NO | NA |
| R53 | 694d60c (2026-05-10) | "Use the `imagegen` skill/tool for raster assets such as object models,    cover art, sprites, textures, or preview images. Save project-bound    assets into the output folder. Do not leave referenced assets only in    `$CODEX_HOME/generated_images`." | NO (EC2 fails) | NO | NA |
| R54 | 694d60c (2026-05-10) | "For frontend artifacts, open the HTML via local file or local HTTP.    Check:    - page is nonblank,    - desktop and mobile viewports render cleanly,    - no obvious horizontal overflow,    - primary interactions work,    - generated assets load." | NO (EC2 fails) | NO | NA |
| R55 | 694d60c (2026-05-10) | "- Use generated bitmap assets when the experience needs rich visual   subjects; use SVG/CSS/canvas for deterministic diagrams and UI." | NO (EC2 fails) | NO | NA |
| R56 | 694d60c (2026-05-10) | "- Treat generated HTML as sensitive as the source data because it may   embed source records client-side." | YES (both hold) | YES | NA |
| R57 | 694d60c (2026-05-10) | "- For medical, legal, tax, accounting, immigration, insurance, or   investment-adjacent sources, stay observational and include caveats.   Do not provide professional advice." | NO (EC2 fails) | NO | NA |
| R58 | 694d60c (2026-05-10) | "- For contacts, payments, chats, and personal exports, mask or omit   sensitive identifiers unless the user asks to reveal them." | NO (EC2 fails) | NO | NA |
| R59 | 694d60c (2026-05-10) | "- For Google Photos-style sources, prefer metadata-only analysis unless   the user explicitly asks to inspect actual media." | NO (EC2 fails) | NO | NA |
| R60 | 694d60c (2026-05-10) | "Read enough to understand the source shape without loading huge private exports into the model unnecessarily." | YES (both hold) | YES | NA |
| R61 | 694d60c (2026-05-10) | "Style prompts under [`prompts/styles/`](./prompts/styles/) define reusable page shapes such as `teaching`. They complement source prompts; they do not replace source-specific analysis." | NO (EC1 fails) | NO | NA |
| R62 | 694d60c (2026-05-10) | "- Do not build a generic landing page when the user asked for a tool,   teaching site, dashboard, report, or explorer. Build the actual usable   experience as the first screen." | NO (EC2 fails) | NO | NA |
| R63 | 694d60c (2026-05-10) | "- Light + dark mode when the page is a report/data artifact; for app-like   examples, a polished light-mode Clockless surface is acceptable." | NO (EC2 fails) | NO | NA |
| R64 | 694d60c (2026-05-10) | "- No external JS/CDN dependencies unless the user explicitly allows them." | NO (EC2 fails) | NO | NA |
| R65 | 694d60c (2026-05-10) | "- Inline CSS and JS in the HTML." | NO (EC2 fails) | NO | NA |
| R66 | 694d60c (2026-05-10) | "Include search/filter/copy    where it genuinely helps." | YES (both hold) | YES | NA |
| R67 | 694d60c (2026-05-10) | "Read [`prompts/_design.md`](./prompts/_design.md) for Clockless tokens and apply them by default." | NO (EC2 fails) | YES | NA |
| R68 | 86008b2 (2026-05-10) | "- If nothing fits cleanly → use `default`." | NO (EC2 fails) | NO | NA |
| R69 | abf72c0 (2026-05-10) | "Styles are **underlying systems**. Choose the system first, then design the page inside it. Do not create a generic report and recolor it. The style must change the first viewport, layout scaffold, component vocabulary, interaction model, density, chart grammar, and voice." | NO (EC2 fails) | YES | NA |
| R70 | 32bb2a1 (2026-05-11) | "1. **Style fidelity**: if a style is based on a reference design, reproduce    the reference's layout system, first viewport, component vocabulary,    typography roles, color/surface language, and motion grammar. Do not merely    borrow the mood." | NO (EC2 fails) | NO | NA |
| R71 | 32bb2a1 (2026-05-11) | "2. **Final HTML compliance**: the delivered HTML must visibly and structurally    follow the selected style, not a generic html-anything report with different    colors." | NO (EC2 fails) | NO | NA |
| R72 | 32bb2a1 (2026-05-11) | "Before writing HTML, identify the selected style's 5-8 core invariants:    first viewport geometry, layout scaffold, typography roles, color/surface    language, component vocabulary, primary interaction, motion grammar, and    what must be absent. If the style came from a reference HTML/screenshot,    match those invariants as closely as the new content allows." | NO (EC2 fails) | NO | NA |
| R73 | 32bb2a1 (2026-05-11) | "Put `data-ha-style="<selected-style>"` on the    root `<html>` element and use the style's class/component vocabulary." | YES (both hold) | NO | NA |
| R74 | 32bb2a1 (2026-05-11) | "Before final handoff, the HTML must pass this internal checklist:  - The root `<html>` declares `data-ha-style`. - The first viewport is built from the selected style's scaffold. - At least four style-specific class names/components from the style prompt   appear in the HTML. - The primary interaction is native to the style and works with local data. - Required source modules are present, but shaped in the style's vocabulary. - Motion follows the style's motion grammar and respects   `prefers-reduced-motion`. - The page is complete, offline-capable, and not just a recolored default   report." | NO (EC2 fails) | NO | NA |
| R75 | 32bb2a1 (2026-05-11) | "If the page fails, revise the HTML before presenting it." | YES (both hold) | NO | NA |
| R76 | e2d0a5e (2026-05-11) | "- "make it like this hotel key-card HTML" / "ticket/receipt/hotel folio"   → use `paper-trail` and follow `prompts/styles/paper-trail.md` exactly." | NO (EC2 fails) | NO | NA |
| R77 | e2d0a5e (2026-05-11) | "If a    style prompt contains a reference contract or compliance gate, treat it as a    hard requirement for the final HTML, not a mood board." | NO (EC2 fails) | NO | NA |
| R78 | 6563896 (2026-05-11) | "- WCAG AA contrast for meaningful text, visible focus states, labeled   controls, and 44px primary touch targets where possible." | NO (EC2 fails) | NO | NA |
| R79 | 2ed032b (2026-05-11) | "- "make it an e-guide" / "PDF guide" / "playbook" / "lead magnet"   → use `digital-eguide` and follow `prompts/styles/digital-eguide.md` exactly." | NO (EC2 fails) | NO | NA |
| R80 | 1dbe38a (2026-05-11) | "Use the catalog entry for    the chosen style as the compact preflight checklist: system name, example,    required primitives, and avoid rules." | YES (both hold) | NO | NA |
| R81 | 98fe4b0 (2026-05-11) | "Route every request through one of six user-facing use cases before choosing the style system. Source prompts can be many; use cases should stay stable." | NO (EC2 fails) | YES | NA |
| R82 | 98fe4b0 (2026-05-11) | "Do not expose this as a required choice to the user. Use it internally to make auto-routing predictable." | YES (both hold) | YES | NA |
| R83 | a83ca53 (2026-05-11) | "description: Create polished live HTML artifacts for rich deliverables. Use when the user wants a webpage, interactive teaching site, visual report, dashboard, atlas, browsable export, recap, presentation-like explainer, shareable analysis, or when a long/structured/visual answer would be easier to read as HTML." | NO (EC2 fails) | YES | NA |
| R84 | a83ca53 (2026-05-11) | "Your job is to turn **an idea, file, folder, URL, exported dataset, or rich deliverable request** into a polished live HTML page the user can open, share, or publish." | NO (EC2 fails) | YES | NA |
| R85 | a83ca53 (2026-05-11) | "When the final answer would be long, visual, structured, comparative, educational, report-like, recap-like, or meant to be shared, prefer creating a polished HTML artifact over writing a long Markdown answer." | NO (EC2 fails) | NO | NA |
| R86 | a83ca53 (2026-05-11) | "Use HTML by default when the user asks to:  - teach or explain a topic as a learning experience, - present research, analysis, or a decision brief, - compare options, timelines, entities, places, people, or files, - recap personal/work data, - audit a dataset, transcript, chat, repo, folder, or export, - make something easier to read, beautiful, browsable, interactive, or   shareable." | NO (EC2 fails) | YES | NA |
| R87 | a83ca53 (2026-05-11) | "Do **not** use HTML when the user wants:  - a quick factual answer, - a small code edit or debugging explanation, - a short command, snippet, or config change, - a normal conversational answer, - Markdown/text only, - a change inside an existing app where the correct deliverable is source code,   not a standalone HTML artifact." | NO (EC1 fails) | YES | NA |
| R88 | a83ca53 (2026-05-11) | "If the user asks for "a page", "site", "visual", "report", "dashboard", "explainer", "recap", "atlas", "gallery", "timeline", "teaching site", or "shareable output", create the HTML artifact unless there is a clear reason not to." | NO (EC2 fails) | NO | NA |
| R89 | 7ca4205 (2026-05-11) | "- "make it terminal/CLI/mainframe" / "like a shell" / "hacker console"   → use `terminal-cli` and follow `prompts/styles/terminal-cli.md` exactly." | NO (EC2 fails) | NO | NA |
| R90 | 5ce29f0 (2026-05-11) | "- "make it like this Mars architectural HTML" / "split-screen editorial" /   "architectural spread" → use `architectural-spread` and follow   `prompts/styles/architectural-spread.md` exactly." | NO (EC2 fails) | NO | NA |
| R91 | 2ebd517 (2026-05-12) | "The checked-in examples are the quality bar for installed users. Treat them as canonical usage patterns, not as loose inspiration." | YES (both hold) | YES | NA |
| R92 | 2ebd517 (2026-05-12) | "When a user asks for something similar to an official example, route to the same source family and style system, then produce a page with comparable structure, interaction depth, visual specificity, and browser-verified polish." | NO (EC2 fails) | NO | NA |
| R93 | 2ebd517 (2026-05-12) | "Do not answer those requests with Markdown summaries or generic reports. Build the live HTML artifact." | NO (EC2 fails) | NO | NA |
| R94 | 205a88b (2026-05-12) | "When the selected catalog style has `referenceHtml`, read that file before writing new HTML. It lives under `prompts/styles/references/` so installed skill users get the same visual target as the repo examples. If `referenceHtml` is absent, fall back to `examples/<example>/output.html` when available." | YES (both hold) | YES | NA |
| R95 | 205a88b (2026-05-12) | "For exact topic or usage matches, such as another solar-system teaching studio, use the reference HTML as the structural target: first viewport geometry, CSS token overrides, surface treatment, component classes, interaction wiring, and asset references should be adapted, not reinvented." | NO (EC2 fails) | NO | NA |
| R96 | 205a88b (2026-05-12) | "Also inspect `referenceAssets` and any `examples/<example>/assets/` folder when they exist. Reuse or copy matching local assets before generating substitutes." | YES (both hold) | NO | NA |
| R97 | 205a88b (2026-05-12) | "If a style skin or token override appears in the reference HTML, fold the useful variables and background treatment into the new output, but do not copy visible demo-only labels such as style badges unless the user asks for them." | YES (both hold) | NO | NA |
| R98 | 205a88b (2026-05-12) | "For non-exact matches, still read the example and extract only the reusable style invariants. The generated page can change content, but it should remain recognizably in the same design system." | NO (EC2 fails) | NO | NA |
| R99 | 205a88b (2026-05-12) | "The reference HTML is the binding    visual contract when prose and the checked-in demo differ." | NO (EC2 fails) | NO | NA |
| R100 | 205a88b (2026-05-12) | "- If the selected style has a catalog `referenceHtml`, the generated first   viewport visibly matches that reference's scaffold, token system, surface   language, and interaction grammar unless the user explicitly requested a   different style." | NO (EC2 fails) | NO | NA |
| R101 | 325bf9e (2026-05-13) | "Reference packs should be style-scoped:  - `prompts/styles/references/<style>/<name>.html` - `prompts/styles/references/<style>/assets/...`" | NO (EC2 fails) | NO | NA |
| R102 | 325bf9e (2026-05-13) | "When a `referenceAssets` path contains `/assets/`, copy that subtree into the output folder's `assets/` directory preserving the path after `/assets/`." | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: Three structural overlaps were producing fuzzier outputs and | 72697d8 (2026-05-10) | choosing: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: not stated | 32bb2a1 (2026-05-11) | checking: held by the agent | Verification gate | Not stated (inferred) | Relationship | Title only | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 20eef91 (2026-05-09) | 2 | 0 |
| R2 | Revision | bf7b348 (2026-05-09) | 3 | 0 |
| R3 | Revision | 55b22c0 (2026-05-09) | 14 | 0 |
| R4 | Revision | 4630c06 (2026-05-10) | 33 | 1 |
| R5 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R6 | Revision | 368507d (2026-05-09) | 4 | 0 |
| R7 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R8 | None (censored) | 325bf9e (2026-05-13) | 56 | 4 |
| R9 | Reversion | 368507d (2026-05-09) | 4 | 0 |
| R10 | None (censored) | 325bf9e (2026-05-13) | 56 | 4 |
| R11 | Revision | 368507d (2026-05-09) | 4 | 0 |
| R12 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R13 | Revision | 694d60c (2026-05-10) | 26 | 1 |
| R14 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R15 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R16 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R17 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R18 | Reversion | 694d60c (2026-05-10) | 26 | 1 |
| R19 | Reversion | 694d60c (2026-05-10) | 23 | 1 |
| R20 | Reversion | 694d60c (2026-05-10) | 22 | 1 |
| R21 | Reversion | 694d60c (2026-05-10) | 22 | 1 |
| R22 | Reversion | 694d60c (2026-05-10) | 21 | 1 |
| R23 | Reversion | 694d60c (2026-05-10) | 17 | 1 |
| R24 | Revision | 694d60c (2026-05-10) | 15 | 1 |
| R25 | Reversion | 694d60c (2026-05-10) | 14 | 1 |
| R26 | Reversion | 694d60c (2026-05-10) | 13 | 1 |
| R27 | Reversion | 694d60c (2026-05-10) | 12 | 1 |
| R28 | Revision | 694d60c (2026-05-10) | 10 | 1 |
| R29 | Reversion | 694d60c (2026-05-10) | 10 | 1 |
| R30 | Reversion | 694d60c (2026-05-10) | 10 | 1 |
| R31 | Reversion | 694d60c (2026-05-10) | 10 | 1 |
| R32 | Revision | 694d60c (2026-05-10) | 9 | 1 |
| R33 | Reversion | 694d60c (2026-05-10) | 3 | 0 |
| R34 | Reversion | 694d60c (2026-05-10) | 2 | 0 |
| R35 | Reversion | 694d60c (2026-05-10) | 1 | 0 |
| R36 | Reversion | a83ca53 (2026-05-11) | 18 | 1 |
| R37 | Reversion | a83ca53 (2026-05-11) | 18 | 1 |
| R38 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R39 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R40 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R41 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R42 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R43 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R44 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R45 | Revision | 8ea5f97 (2026-05-12) | 26 | 2 |
| R46 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R47 | Revision | abf72c0 (2026-05-10) | 3 | 0 |
| R48 | Revision | 7b287ae (2026-05-10) | 5 | 0 |
| R49 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R50 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R51 | Revision | e2d0a5e (2026-05-11) | 9 | 1 |
| R52 | Revision | 32bb2a1 (2026-05-11) | 8 | 1 |
| R53 | Revision | 205a88b (2026-05-12) | 29 | 2 |
| R54 | Revision | 32bb2a1 (2026-05-11) | 8 | 1 |
| R55 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R56 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R57 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R58 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R59 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R60 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R61 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R62 | Revision | abf72c0 (2026-05-10) | 3 | 0 |
| R63 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R64 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R65 | Revision | 32bb2a1 (2026-05-11) | 8 | 1 |
| R66 | None (censored) | 325bf9e (2026-05-13) | 30 | 3 |
| R67 | Revision | 4630c06 (2026-05-10) | 7 | 0 |
| R68 | Revision | abf72c0 (2026-05-10) | 2 | 0 |
| R69 | Revision | 7b287ae (2026-05-10) | 2 | 0 |
| R70 | Revision | 205a88b (2026-05-12) | 21 | 1 |
| R71 | Revision | 205a88b (2026-05-12) | 21 | 1 |
| R72 | Revision | 1dbe38a (2026-05-11) | 6 | 0 |
| R73 | None (censored) | 325bf9e (2026-05-13) | 22 | 2 |
| R74 | Revision | 6563896 (2026-05-11) | 4 | 0 |
| R75 | None (censored) | 325bf9e (2026-05-13) | 22 | 2 |
| R76 | Reversion | ed62a32 (2026-05-12) | 15 | 1 |
| R77 | Revision | 205a88b (2026-05-12) | 20 | 1 |
| R78 | None (censored) | 325bf9e (2026-05-13) | 18 | 2 |
| R79 | None (censored) | 325bf9e (2026-05-13) | 17 | 2 |
| R80 | None (censored) | 325bf9e (2026-05-13) | 16 | 2 |
| R81 | Revision | fb4a1ae (2026-05-11) | 2 | 0 |
| R82 | None (censored) | 325bf9e (2026-05-13) | 15 | 2 |
| R83 | Revision | 8ea5f97 (2026-05-12) | 8 | 1 |
| R84 | None (censored) | 325bf9e (2026-05-13) | 12 | 2 |
| R85 | None (censored) | 325bf9e (2026-05-13) | 12 | 2 |
| R86 | None (censored) | 325bf9e (2026-05-13) | 12 | 2 |
| R87 | None (censored) | 325bf9e (2026-05-13) | 12 | 2 |
| R88 | None (censored) | 325bf9e (2026-05-13) | 12 | 2 |
| R89 | None (censored) | 325bf9e (2026-05-13) | 11 | 2 |
| R90 | Revision | b1378d8 (2026-05-12) | 4 | 1 |
| R91 | None (censored) | 325bf9e (2026-05-13) | 3 | 1 |
| R92 | None (censored) | 325bf9e (2026-05-13) | 3 | 1 |
| R93 | None (censored) | 325bf9e (2026-05-13) | 3 | 1 |
| R94 | Revision | 325bf9e (2026-05-13) | 1 | 1 |
| R95 | None (censored) | 325bf9e (2026-05-13) | 1 | 1 |
| R96 | Revision | 325bf9e (2026-05-13) | 1 | 1 |
| R97 | None (censored) | 325bf9e (2026-05-13) | 1 | 1 |
| R98 | None (censored) | 325bf9e (2026-05-13) | 1 | 1 |
| R99 | None (censored) | 325bf9e (2026-05-13) | 1 | 1 |
| R100 | None (censored) | 325bf9e (2026-05-13) | 1 | 1 |
| R101 | None (censored) | 325bf9e (2026-05-13) | 0 | 0 |
| R102 | None (censored) | 325bf9e (2026-05-13) | 0 | 0 |
