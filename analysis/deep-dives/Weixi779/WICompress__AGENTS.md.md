## 18. Weixi779/WICompress — `AGENTS.md` — 29 commits, 2026-04-28 → 2026-08-02

**Metadata.** Corpus rank 18 · 29 commits · 2026-04-28 → 2026-08-02 · triage class M · original top-30 selection · rules text in English · raw sources used: history.patch and commits.tsv.

**1. Introduction.** WICompress is a Swift ImageIO-based image processing and compression package; the history follows its movement from an iOS compression library to a cross-platform, modular 2.0 architecture. All 29 commits are by Author 1 [c8dd9b], and no agent-authored share is visible in the commit messages. Created for Codex guidance, the file became the `"single source of truth for coding-agent guidance"`, combining repository architecture and style with build, test, and documentation obligations.

**2. Phase timeline.**
- **Initial Codex orientation — 631ba2b, 2026-04-28.** The 53-line file supplied basic commands, a three-component iOS architecture, implementation facts, and the Swift Testing convention.
- **V1 guidance and operating discipline — e4232df and 79c09a3, 2026-06-22.** The Data-first release rewrite made the file canonical, documented the UIKit-free ImageIO pipeline and typed errors, corrected the Luban guidance, and added macOS/iOS test gates; the release-preparation commit then added repository layout, CodeGraph use, and minimalist comment rules.
- **Output and target-compression expansion — c2d297d, 2026-06-22; 4f6a008 and 5a5ef3d, 2026-06-28.** Explicit format conversion gained passthrough safeguards, a rounding-boundary crash prompted algorithm-test documentation, and target compression added validation, search, and a hard byte-limit check.
- **Platform and CI broadening — 1946d8b, 2026-07-10.** The guidance added supported Apple platforms, GitHub Actions build/test coverage, and package-root `xcodebuild` invocation without a workspace argument.
- **2.0 Process/Target migration — a59f95e, ce9e5a6, 8747422, and 5622a5e, 2026-07-30.** The file tracked the new Process pipeline, shared output and sizing models, and removal of the legacy policy pipeline.
- **Modular execution ownership — c80b5e6, b55266b, 4870174, 18bb89c, b0aa830, and fc1c1d7, 2026-07-30 → 2026-07-31.** Successive revisions replaced Core duplication with Domain/Execution boundaries, centralized source and decisions in a request-scoped `ImagePipeline`, and moved request invariants to construction.
- **Domain and ImageIO consolidation — a2e7227, f32db9b, and eeb84c0, 2026-08-01.** The guidance separated compression from shared image vocabulary, published typed ImageIO reader/frame APIs, and realigned source paths with package ownership.
- **Focused final guidance — dc04e17, 2026-08-01; 9122a3f and a40da29, 2026-08-02.** A large condensation removed CodeGraph and detailed flow/test inventories, retained architecture boundaries, added line-wrapping rules, strengthened the daily test command with warnings-as-errors, then updated Rendering and the architecture-document ownership model.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring — delegated to the agent, with CI as an independent check.** The agent must run `"swift test -Xswiftc -warnings-as-errors"` and, for designated changes, `"discover an available simulator and run the package gate by UDID"`. Earlier guidance also assigned structural inspection to CodeGraph while requiring direct reads when its index was stale.
- **Generating — delegated but style-constrained.** The agent may produce code and documentation, but must `"Comment the non-obvious reason, platform quirk, or invariant."` and prefer clearer names over restatement. Line-wrapping and public-configuration rules further constrain generated code.
- **Selecting — agent discretion is bounded by architecture and tool-selection rules.** The final boundary `"Keep dependencies one-way."` limits design choices; historically, `"Prefer `codegraph_trace` for flow questions."` allocated tool selection for a defined task. No human approval gate for design selection is shown.
- **Implementing — delegated and evidence-gated.** The agent implements code and contract changes, updates the relevant architecture documentation, and runs the daily, simulator, and conditional example-build checks. CI supplies an additional check, but the file shows no autonomous merge or release authority.

**4. Repair strategies (de Visser et al., 2018).** **Explanation** appears in the corrected Luban rule quoted in E1, which records both the right branch and why the wrong branch fails. **Verification gates** appear in the algorithm-test addition in E2 and the later warnings-as-errors command. **Tempering** limited reliance on CodeGraph:

> Prefer `codegraph_context` first for architecture, feature, or bug-context
> questions. Prefer `codegraph_trace` for flow questions. Use `rg` for literal
> text, comments, log messages, or string contents. If CodeGraph reports pending
> sync for edited files, read those specific files directly before relying on the
> stale snippets.

**Scope restriction** includes `"Do not hardcode simulator names, OS versions, or UDIDs."` and the prohibition on mirrored models and second execution owners. No apology or explicit post-violation promise is shown. **Gate removal/loosening** also appears: dc04e17 removed the CodeGraph stale-index safeguard and detailed test inventory while condensing the file, although it simultaneously strengthened the retained daily test gate; no violation is paired with that removal, so it is not a separate repair episode.

**5. Violation types (Kim et al., 2004).** Two **competence violations** in library behavior are narrated: e4232df says it will `"correct the Luban long-image ratio branch"`, and 4f6a008 documents the rounding-boundary crash quoted in E2. Neither is narrated as a coding-agent error. **No integrity violation is narrated**: there is no account of an agent claiming success without evidence, bypassing a check, or hiding failure.

**6. Axis and driver.** **P-lean.** Although the file contains durable conduct rules and two repairable defect accounts, the dominant activity is synchronization with API releases, target/package boundaries, pipeline ownership, source paths, platform support, and documentation structure. The changes are therefore overwhelmingly **project-driven**; even the two repair episodes encode technical defect knowledge rather than a broader human–agent relationship correction.

**7. Repair episodes.**
1. **E1: Correcting the Luban long-image branch**
   - **Trigger:** e4232df, 2026-06-22; explicitly narrated as `"correct the Luban long-image ratio branch"` in the commit body.
   - **Response:** e4232df, 2026-06-22 — `"feat: prepare v1 data API release"`.
   - **Rule text:**
     > - **Luban resize**: ratio is computed from EXIF-oriented display dimensions. The
     >   default long-image branch constrains the short side (`ceil(shortSide / 1280)`),
     >   matching original Luban. Dividing the long side over-shrinks panoramas and
     >   long screenshots.
   - **First-pass coding:** explanation, with broader test gates added in the same rewrite · competence violation · project-driven · reason recorded: yes · purpose stated: yes.
2. **E2: Adding regression coverage after a rounding-boundary crash**
   - **Trigger:** 4f6a008, 2026-06-28; explicitly narrated in the commit body:
     > Add isolated unit tests for the extracted math (.algorithm tag), and fix a
     > crash where a WISize at the Double(Int.max) rounding boundary passed
     > validation and trapped in WIPixelSize.init; it now validates via Int(exactly:).
   - **Response:** 4f6a008, 2026-06-28 — `"refactor: extract target-search algorithm and split target resolver"`.
   - **Rule text:**
     > | `.algorithm` | Pure target-search math (`WICompressionSizeEstimation`, `WICompressionRanking`) |
   - **First-pass coding:** verification gate · competence violation · project-driven · reason recorded: yes · purpose stated: yes.

**8. Verdict.** P-lean. Repair episodes: 2 (explanation, verification gate).

**9. Self-verification.** Commits cited / verified against commits.tsv: 23/23 unique hashes. Quotes checked / verified verbatim against history.patch: 15/15 (11 inline quotations and 4 block quotations); both episode response commits were also matched to their dates and full subjects. Coverage: the entire 2,397-line history.patch was read sequentially, covering all 29 commits; commits.tsv was read in full first.
