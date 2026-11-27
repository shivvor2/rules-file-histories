## 10. clockless-org/html-anything — `SKILL.md` — 57 commits, 2026-05-09 → 2026-05-13

**Metadata.** Corpus rank 10 · 57 commits · 2026-05-09 01:28:00 -0700 → 2026-05-13 01:04:23 -0700 · triage class M · original top-30 · English (with isolated Chinese source names) · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** html-anything is a Claude Code skill, with prompts shared by a CLI mode, for turning ideas, files, folders, URLs, and exported datasets into polished HTML artifacts. Commits are labeled Author 1 [55dad3] and Author 2 [14c975]; many Author 1 messages carry Claude Opus 4.7 or Paperclip co-author trailers, but the history does not establish an overall agent-authored share. `SKILL.md` is the agent-facing entry point: it routes sources to prompts, allocates design and implementation work, and encodes privacy, style, verification, and handoff requirements.

**2. Phase timeline.**

- `be77620` (2026-05-09) created `skill/SKILL.md`: identify a file or URL, read a sample, select a source prompt, design a content-specific page, inline the full data, and write self-contained HTML.
- `bf7b348` (2026-05-09) pivoted from attractive document viewing to analysis-first infographics; `368507d` (2026-05-09) then made a shared Clockless design system mandatory and extended analysis-first guidance across source prompts.
- `d93e338` through `49d6f5` (2026-05-09) rapidly added document, transcript, email, chat, developer, finance, knowledge-base, geo, research, and sensitive-record packs. `4210b37` (2026-05-09) also put export onboarding before conversion and reframed output around re-experiencing personal data.
- `694d60c` (2026-05-10) substantially rewrote the skill from a file/URL infographic converter into a broader idea/file/folder/URL artifact skill, adding automatic style selection, browser verification, privacy defaults, and optional asset folders.
- `abf72c0` (2026-05-10) defined styles as structural systems rather than skins; `72697d8` (2026-05-10) consolidated overlapping styles after fuzzy outputs, and `32bb2a1` (2026-05-11) made style fidelity and final HTML compliance non-negotiable with a handoff checklist.
- `6563896` (2026-05-11) added contrast, focus, keyboard, touch, chart-fallback, and overflow checks; `1dbe38a` (2026-05-11) made the style catalog a compact preflight checklist alongside the full style prompt.
- `a83ca53` (2026-05-11) broadened activation to rich deliverables that would otherwise become long Markdown answers, while retaining exclusions for quick answers and code edits. `2ebd517` (2026-05-12) made checked-in examples canonical parity targets rather than loose inspiration.
- `205a88b` (2026-05-12) required loading packaged reference HTML and assets before generation and added reference matching to the final checklist; `325bf9e` (2026-05-13) scoped reference packs and asset copying by style.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — agent, with handoff gated on evidence.** The agent inspects sources and must test the rendered artifact, not merely write it (`694d60c`, 2026-05-10):

  > For frontend artifacts, open the HTML via local file or local HTTP.

  `32bb2a1` (2026-05-11) later makes the final check explicit:

  > Before final handoff, the HTML must pass this internal checklist:

- **Generating — agent.** For brief-only requests, the agent generates the content plan as well as the page (`694d60c`, 2026-05-10):

  > For ideas/briefs, create a structured content plan yourself.

- **Selecting — agent by default, user when explicitly requesting options.** Automatic style routing is retained by the agent rather than turned into a mandatory user choice (`694d60c`, 2026-05-10):

  > Pick the page style internally. Do not ask the user to choose unless
  > they explicitly want style options.

- **Implementing — agent end to end, but gated on input availability and privacy ambiguity.** The broad allocation is explicit (`694d60c`, 2026-05-10):

  > Everything else is your responsibility: source understanding, export
  > guidance, style choice, page design, asset generation, implementation,
  > browser verification, and final handoff.

  Implementation pauses when the user still needs to export the source:

  > Stop after the export guidance unless the file is already available.

  The user is brought back into selection when ambiguity or unexpected exposure matters:

  > Ask a question only when the target is genuinely ambiguous or the next
  > step could expose private data unexpectedly.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise and scope restriction.** `32bb2a1` (2026-05-11) introduces forward-looking, non-negotiable conduct constraints, including a prohibition on delivering a generic recolored report:

  > Two constraints are non-negotiable:

- **Explanation.** The commit message for `72697d8` (2026-05-10) documents why routing was consolidated:

  > Three structural overlaps were producing fuzzier outputs and confusing
  > the style catalog:

- **Tempering and scope restriction.** Privacy and professional-advice limits narrow what the agent may be trusted to infer or disclose. These are proactive domain constraints, not narrated responses to an incident (`694d60c`, 2026-05-10):

  > For medical, legal, tax, accounting, immigration, insurance, or
  > investment-adjacent sources, stay observational and include caveats.
  > Do not provide professional advice.

  > For intimate chats, do not include a raw-message appendix by default.

- **Verification gates.** `32bb2a1` (2026-05-11) requires revision after a failed checklist; `6563896` (2026-05-11) adds accessibility and overflow evidence; and `1dbe38a` (2026-05-11) adds catalog preflight:

  > If the page fails, revise the HTML before presenting it.

  > Text contrast, focus states, keyboard access, and touch targets meet the UI
  > quality gate.

  > Use the catalog entry for the chosen style as the compact preflight checklist: system name, example, required primitives, and avoid rules.

- **Gate removal/loosening.** `694d60c` (2026-05-10) removes the unconditional single-file rule and replaces it with optional asset folders plus a conditional, qualified single-file requirement. This is a reverse repair move that expands implementation discretion; no failure motivating the loosening is narrated.

  Removed:

  > - **Single file out.** No multi-file SPAs. Email-attachable.

  Added:

  > - If the user asks for "single-file", inline CSS, JS, data, and assets into
  >   one HTML file where practical.

**5. Violation types (Kim et al., 2004).** Competence violations dominate. `bf7b348` (2026-05-09) narrates output that was a more attractive viewer but did not meet the learning goal; `72697d8` (2026-05-10) narrates fuzzy outputs and catalog confusion; and `8ea5f97` (2026-05-12) narrates registry validators rejecting an overlong description. The style-fidelity failure behind `32bb2a1` (2026-05-11) is inferred from the new prohibitions and checklist, not narrated as a concrete incident. No integrity violation is narrated: the history does not say that the agent hid failure, bypassed a check, or claimed success without evidence. Other messages mention parser misrouting and unavailable API keys, but those commits only register new source guidance in `SKILL.md`; they do not encode a corresponding repair rule here.

**6. Axis and driver.** **M-lean.** Most edits are project-driven: new source packs, installation and registry metadata, routing taxonomies, visual design systems, reference assets, and output contracts. A smaller but substantial relationship-driven layer calibrates agent conduct through privacy restrictions, no-advice limits, ambiguity questions, browser evidence, style-fidelity gates, and the temporary tightening of what counts as an acceptable deliverable. The history therefore mixes product maintenance with reliance calibration rather than becoming primarily a conduct charter.

**7. Repair episodes.**

1. **E1: Viewer-shaped output missed the analysis goal**
   - Trigger: Narrated in `bf7b348` (2026-05-09): the preceding framing produced a more handsome viewer, whereas the actual goal was for the user to learn something new from the raw file. This is a competence failure of output design, not an integrity violation.
   - Response: `bf7b348` (2026-05-09) — **pivot: infographic > viewer — README + SKILL + whatsapp rewritten**
   - Rule text:

     > You are turning a file or URL into a **single self-contained HTML page
     > that surfaces the insights in the content**, not a faithful re-render of
     > the source. Think infographic + analysis dashboard, not document viewer.

     > The output should make the user say *"I learned something I didn't know
     > from the raw file"* — patterns, timelines, distributions, outliers,
     > themes — visualized as the headline.

   - First-pass coding: promise + scope restriction · competence, narrated · project-driven · reason recorded: yes · purpose stated: yes.

2. **E2: Overlapping style systems produced fuzzy routing and output**
   - Trigger: Narrated in `72697d8` (2026-05-10): structural overlaps were producing fuzzier outputs and confusing the style catalog. The message identifies three overlapping style pairs and their actual consumers.
   - Response: `72697d8` (2026-05-10) — **styles: consolidate 12 → 9 (merge editorial+paper → document, drop personal-atlas + interactive-studio)**
   - Rule text:

     > | `teaching` | Tutorials, lessons, "teach me", interactive explainers, course-like pages, **object/system/spec exploration** (anatomy, architecture, scientific topics, product specs) | **Lesson Lab**: visual stage (or object stage), step rail / entity selector, try-it controls, live inspector or check-yourself, recap or comparison |
     > | `document` | Essays, articles, reading lists, bookmarks, research collections, PDFs, DOCX, legal/medical/lab/academic records | **Document Review**: cover, reading rail, body sheet, evidence margin, drill-down. Tone shifts narrative ↔ formal based on source. |

   - First-pass coding: explanation + scope restriction of routing discretion · competence, narrated · project-driven · reason recorded: yes · purpose stated: yes.

3. **E3: Generic recolored reports triggered a style-fidelity gate**
   - Trigger: Not narrated (inferred). `abf72c0` (2026-05-10) had already prohibited a generic recolored report; `32bb2a1` (2026-05-11) then added non-negotiable constraints, structural invariants, and a pass/fail handoff checklist. The concrete incident, if any, is not shown.
   - Response: `32bb2a1` (2026-05-11) — **Enforce style fidelity in skill**
   - Rule text:

     > 1. **Style fidelity**: if a style is based on a reference design, reproduce
     >    the reference's layout system, first viewport, component vocabulary,
     >    typography roles, color/surface language, and motion grammar. Do not merely
     >    borrow the mood.
     > 2. **Final HTML compliance**: the delivered HTML must visibly and structurally
     >    follow the selected style, not a generic html-anything report with different
     >    colors.

     > If the page fails, revise the HTML before presenting it.

   - First-pass coding: promise + scope restriction + verification gate · competence, inferred · relationship-driven · reason recorded: title only · purpose stated: yes.

4. **E4: Registry validation rejected the overlong skill description**
   - Trigger: Narrated in `8ea5f97` (2026-05-12): agentskills.io and third-party registries imposed a 200-character limit, and the previous 313-character description was tripping submission validators.
   - Response: `8ea5f97` (2026-05-12) — **skill: trim description to <200 chars**
   - Rule text:

     > description: Turn rich agent answers and any file, folder, URL, or export into a polished single-file HTML page. Auto-picks one of 16 design systems (teaching, dashboard, atlas, timeline-story, document, …).

   - First-pass coding: scope restriction + verification gate imposed by registry validation · competence, narrated · project-driven · reason recorded: yes · purpose stated: yes.

**8. Verdict.** M-lean. Repair episodes: 4 (promise, explanation, scope restriction, verification gate); one additional gate loosening appears outside a failure-response episode.

**9. Self-verification.** 17/17 unique cited commits verified against `commits.tsv`; all response hashes and full subjects checked. 22/22 quoted evidence blocks checked verbatim against `history.patch`. Coverage: the complete 4,099-line patch was read sequentially in three chunks (lines 1–1323, 1324–2610, and 2611–4099), after reading all 57 rows of `commits.tsv`.
