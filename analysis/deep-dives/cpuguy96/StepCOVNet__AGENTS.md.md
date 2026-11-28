## 19. cpuguy96/StepCOVNet — `AGENTS.md` — 29 commits, 2026-06-13 → 2026-08-19

**Metadata.** Corpus rank 19 · 29 commits · 2026-06-13 → 2026-08-19 · triage class R · original top-30 · English rules text · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** StepCOVNet is a machine-learning research project for onset/event and step-placement models, with a PRE/MODEL/POST/METRICS pipeline, GPU training, and dataset-preparation work shown throughout the routed documentation and experiment commits. All 29 commits carry the author label `Author 1 [c85438]`; one, `9bc821b` (2026-07-03), visibly includes "Co-authored-by: Cursor", while `ef6e7f6` (2026-07-03) repeats the same AGENTS.md diff without that trailer. AGENTS.md is the agent entry router: it limits context to one index, points to always-on or scoped rules and skills, and carries commit/push, path, output, and repository-hygiene instructions.

**2. Phase timeline.**

- **Initial routing, `d11db27` (2026-06-13).** Creates the entry point, a living-doc convention, topic routing, the Cursor rules catalog, a skills/route/read/persist/extend checklist, and the pipeline north star.
- **Routing and portability repair, `26f00e3` (2026-06-21).** Replaces stale links with local skill/research routes, adds pre-submit commands, tightens one-index routing, and introduces portable Windows/WSL paths plus a tracked-file scan.
- **Validation calibration, `dadcd17` (2026-06-21), `354bd87` (2026-06-21), `9cab6f9` (2026-06-22), and `5810ee8` (2026-06-22).** A Ruff/CI failure produces a green-check and no-bypass gate; the slow full pre-push hook is then disabled; a fast Ruff-only path replaces the blanket commit gate while retaining a push gate; and PLC0415 top-level-import checking is added after import-cycle work.
- **Tracked research routing, `40b3b28` (2026-06-22), `584cebc` (2026-06-24), `d9cc47f` (2026-06-27), and `be08a5d` (2026-06-27).** Routing becomes repository-tracked, gains research/current-phase indexes and portable generic Python commands, then adds and updates the AR onset design route as implementation/debugging proceeds.
- **Conduct and context consolidation, `cf43ed5` (2026-06-28), `4225d37` (2026-06-28), `bb959f9` (2026-06-28), and `4ad537d` (2026-06-28).** Visible training output is added, always-on material is replaced by a scoped rules catalog plus steering/refresh skills, refresh-all routing is clarified, and canonical onset metrics are linked.
- **Autoresearch and commit hygiene, `a43e592` (2026-06-29), `7ff1149` (2026-06-29), `b1f4003` (2026-06-29), `56be026` (2026-06-30), and `fdbaa57` (2026-06-30).** Overnight harness and generalized autoresearch routes are added, full-budget work is accompanied by a new clean-commit rule, and the overnight route becomes a gate-PASS/champion status route.
- **Reproducibility and orientation, `9bc821b` (2026-07-03), `ef6e7f6` (2026-07-03), `91dcb88` (2026-07-26), and `cf291da` (2026-08-01).** The duplicate training-data setup edits add recreation routing; the scaling-ladder route responds to invalid comparisons and checkpoint selection; whats-next routing then combines project phase with machine state.
- **Citation and baseline expansion, `80ef012` (2026-08-15), `0e8bcf4` (2026-08-15), `16b28b4` (2026-08-16), `d5ecc24` (2026-08-19), `7790efa` (2026-08-19), and `d9de434` (2026-08-19).** The paper ledger/citation route is followed by DDC, DDCL, and ITGPT configuration/script routes, including mixed-fp16 and 128-epoch configurations; these are project-state updates rather than new conduct gates.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated to the agent, with human visibility retained.** The agent must inspect repository state and evidence before committing: "Clean up the change set before `git commit` — review `git status` / `git diff`" (`56be026`, 2026-06-30). Long jobs must remain observable to the operator: "Training/long GPU jobs stream to visible terminal, not log-only" (`cf43ed5`, 2026-06-28). Pre-submit and CI checks delegate technical monitoring to tooling rather than unsupported agent judgment.
- **Generating — delegated through routed skills and research loops.** The route "**Research autoresearch** (one-prompt goal + budget loop)" (`b1f4003`, 2026-06-29) assigns research iteration to the agent within a human-supplied goal and budget. The initial living-doc rule also delegated documentation generation when conventions changed, but the later file primarily routes generation to specialized documents rather than specifying it inline.
- **Selecting — shared and explicitly bounded.** The agent selects task-relevant context under "Open **one** index below. Do not load multiple." (`40b3b28`, 2026-06-22). Research selection is oriented through current-phase and whats-next routes, while the one-prompt goal plus budget leaves the human in control of the objective and resource envelope; the AGENTS.md text does not grant unrestricted goal selection.
- **Implementing — delegated to the agent but gated.** Code, training, and documentation are executed through linked procedures, but the final gate says "Do not push Python changes unless CI would pass." (`9cab6f9`, 2026-06-22). Commit contents are also gated by status/diff review, lint repair, documentation synchronization, and exclusion of unrelated/local-only files (`56be026`, 2026-06-30); the human retains the explicit exception to the no-bypass rule and control over requested artifacts.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise.** Forward commitments include "Do not commit a messy working tree." (`56be026`, 2026-06-30) and the visible-terminal requirement (`cf43ed5`, 2026-06-28).
- **Explanation.** Commit messages make failures understandable, notably "Prior AR scale-up rungs were each scored on a different val set, so the apparent 10/50/200-song plateau was never a real finding." (`91dcb88`, 2026-07-26). The citation-ledger commit likewise explains the missing-key problem (`80ef012`, 2026-08-15).
- **Tempering.** No clear tempering of the agent's capabilities is stated. Labels such as not implemented, debug notes, and gate PASS describe project status rather than narrowed trust in agent competence.
- **Scope restriction.** One-index routing and the portable-path prohibition restrict discretion over context and machine-specific edits. Commit hygiene further removes unrelated/local-only artifacts from the agent's discretion: "drop unrelated or local-only files" (`56be026`, 2026-06-30).
- **Verification gate.** The strongest gate is "Do not commit or push Python changes unless the same checks CI runs would pass locally." (`dadcd17`, 2026-06-21), later narrowed to pushing. Status/diff review, top-level-import linting, the scaling protocol, and the citation ledger add further evidence requirements.
- **Gate removal/loosening.** The full pre-push hook is explicitly loosened because of cost: "Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed." (`354bd87`, 2026-06-21). The next commit replaces the blanket commit/push rule with a push-only rule and adds Ruff-only fast checks (`9cab6f9`, 2026-06-22).

**5. Violation types (Kim et al., 2004).** Narrated competence failures are technical or research-process failures: repo-wide Ruff PTH violations and failing CI (`dadcd17`, 2026-06-21), an import cycle addressed with top-level-import enforcement (`5810ee8`, 2026-06-22), stale/broken routing (`26f00e3`, 2026-06-21), noncomparable validation sets and poor checkpoint selection (`91dcb88`, 2026-07-26), and research notes without citation keys (`80ef012`, 2026-08-15). The slow pre-push hook is workflow friction, not an agent competence or integrity violation. **Integrity violations: none narrated.** The no-bypass and clean-tree rules guard against integrity risks, but the history does not say that an agent bypassed a hook, concealed a failure, or claimed success without evidence; the visible-output and messy-tree triggers are inferred only.

**6. Axis and driver.** **R-lean**, despite substantial project maintenance. The file's persistent purpose is to regulate agent conduct: context selection, rule/skill routing, visible work, validation, and commit hygiene. Most early failure-response episodes are project-triggered, while the visible-output, scoped-context, and clean-commit changes are relationship-driven; later edits are predominantly project-driven routing for research protocols, citations, configurations, and results. Thus the episode triggers are often project-driven, but the durable allocation of discretion and evidence obligations makes the file conduct-leaning rather than a pure project guide.

**7. Repair episodes.**

1. **E1: Broken routing becomes verified, portable routing**
   - Trigger: Narrated in `26f00e3` (2026-06-21): stale rule links and broken docs/agents references required replacement/removal.
   - Response: `26f00e3` (2026-06-21) — Refresh AGENTS.md routing and portable path conventions.
   - Rule text: "Open **one** index below. Do not load multiple." and "`docs/` and `.cursor/` are gitignored but may exist locally — verify paths with `git ls-files` vs on-disk before linking from **tracked** files."
   - First-pass coding: Scope restriction + verification gate · competence failure in documentation/routing · project-driven · reason recorded yes · purpose stated yes.
2. **E2: Failing Ruff/CI produces a green-check and no-bypass gate**
   - Trigger: Narrated in `dadcd17` (2026-06-21): repo-wide Ruff PTH violations meant CI pre-submit did not pass.
   - Response: `dadcd17` (2026-06-21) — Fix repo-wide Ruff PTH violations so CI pre-submit passes.
   - Rule text: "**Gate:** Do not commit or push Python changes unless the same checks CI runs would pass locally. Never use `git push --no-verify` or `git commit --no-verify` to bypass hooks unless the user explicitly asks." and "**When adding or changing CI/pre-submit tooling**, fix existing violations that tooling enforces *in the same change set* — do not land hooks or workflows on a still-red tree."
   - First-pass coding: Verification gate + promise · competence · project-driven trigger with a conduct response · reason recorded yes · purpose stated yes.
3. **E3: Slow full pre-push hook is removed**
   - Trigger: Narrated in `354bd87` (2026-06-21): the full-suite pre-push hook was too slow.
   - Response: `354bd87` (2026-06-21) — Fix CI test deps and track portable wsl_gpu module.
   - Rule text: "Optional hooks (once): `pre-commit install --install-hooks --hook-type pre-commit` — ruff on commit only. Pre-push full-suite hook is disabled (too slow); run `pre_submit.py` manually before push when needed."
   - First-pass coding: Gate removal/loosening · workflow failure rather than agent violation · project-driven · reason recorded yes · purpose stated yes.
4. **E4: Fast checks replace the blanket commit gate**
   - Trigger: Narrated in `9cab6f9` (2026-06-22): daily checks needed speed; full pre-submit remained manual before push.
   - Response: `9cab6f9` (2026-06-22) — Add fast pre-submit mode and track portable WSL GPU scripts.
   - Rule text: Removed: "**Gate:** Do not commit or push Python changes unless the same checks CI runs would pass locally. Never use `git push --no-verify` or `git commit --no-verify` to bypass hooks unless the user explicitly asks." Added: "**Gate:** Do not push Python changes unless CI would pass. Never use `--no-verify` to bypass hooks unless you explicitly ask." The new table also specifies "`venv\Scripts\python.exe pre_submit.py --fast` (ruff only, ~seconds)".
   - First-pass coding: Gate removal/loosening + retained verification gate · workflow/efficiency failure rather than agent violation · project-driven · reason recorded yes · purpose stated yes.
5. **E5: Import-cycle repair becomes a top-level-import check**
   - Trigger: Narrated in `5810ee8` (2026-06-22): an ssl_features/datasets cycle was broken and lazy imports were moved to module top.
   - Response: `5810ee8` (2026-06-22) — Add final_data training loader (P9) and enforce top-level imports.
   - Rule text: "| `python-style.mdc` | Ruff (`ruff check .`, incl. `PLC0415` top-level imports), pydoclint, pyright |"
   - First-pass coding: Verification gate · competence · project-driven · reason recorded yes · purpose stated yes.
6. **E6: Log-only training is displaced by visible output**
   - Trigger: Not narrated (inferred): the new not-log-only rule implies that long-running output needed operator visibility, but no incident is described.
   - Response: `cf43ed5` (2026-06-28) — Add agent rules for visible training output and remember-this.
   - Rule text: "| `long-running-console.mdc` | Training/long GPU jobs stream to visible terminal, not log-only |"
   - First-pass coding: Promise · inferred monitoring/visibility failure · relationship-driven · reason recorded partly · purpose stated yes.
7. **E7: Always-on context bloat is scoped**
   - Trigger: Narrated in `4225d37` (2026-06-28): always-on context bloat motivated scoped rules and skills.
   - Response: `4225d37` (2026-06-28) — Prefer scoped rules and skills over always-on context bloat.
   - Rule text: "**Rules catalog** (always vs scoped — Cursor loads `alwaysApply` automatically): [docs/agents/agent-brain.md](docs/agents/agent-brain.md)." The inline always-on rule table was removed and steering-correction/agent-brain-refresh routes were added.
   - First-pass coding: Scope restriction + explanation · context-management process failure · relationship-driven · reason recorded yes · purpose stated yes.
8. **E8: Messy agent commits are gated**
   - Trigger: Not narrated (inferred): the new prohibition implies a messy-working-tree risk; the commit says it updates the AGENTS cleanup note but recounts no bad commit.
   - Response: `56be026` (2026-06-30) — Require autoresearch sessions to consume the full time budget.
   - Rule text: "**Agent commits:** Clean up the change set before `git commit` — review `git status` / `git diff`, drop unrelated or local-only files (e.g. iter `experiments.json`, `AR_TIDE_OVERFIT_ITER_LOG.md`, `logs/` unless explicitly requested), fix lint in staged code, keep docs in sync with the harness diff. Do not commit a messy working tree."
   - First-pass coding: Verification gate + scope restriction + promise · inferred failure; integrity risk but no integrity violation established · relationship-driven · reason recorded partly · purpose stated no.
9. **E9: Invalid scaling comparisons are routed to a frozen protocol**
   - Trigger: Narrated in `91dcb88` (2026-07-26): prior rungs used different validation sets, the apparent plateau was not a real finding, and val_loss checkpoint selection performed badly.
   - Response: `91dcb88` (2026-07-26) — docs(research): add AR scaling ladder protocol with R0 and R1 results.
   - Rule text: "| **Scaling AR training** (how to add songs and keep numbers comparable) | [docs/research/AR_SCALING_LADDER.md](docs/research/AR_SCALING_LADDER.md) |"
   - First-pass coding: Explanation + verification gate through the linked frozen-validation/F1-selection protocol · research competence · project-driven · reason recorded yes · purpose stated yes.
10. **E10: Uncited methods are routed to a required paper ledger**
   - Trigger: Narrated in `80ef012` (2026-08-15): research notes named DDC, DDCL, and ITGPT without citation keys.
   - Response: `80ef012` (2026-08-15) — Add a paper ledger and BibTeX catalog for citing prior art
   - Rule text: "| **Paper draft / citations** (related work, BibTeX keys, claim ledger) | [docs/research/PAPER_LEDGER.md](docs/research/PAPER_LEDGER.md) · [paper.bib](docs/research/paper.bib) · [PAPER_OUTLINE.md](docs/research/PAPER_OUTLINE.md) |"
   - First-pass coding: Explanation + verification gate through the required ledger row · citation-process competence · project-driven · reason recorded yes · purpose stated yes.

Other edits add or refresh research, training-data, orientation, metric, model, and configuration routes without a sufficiently clear violation-to-rule pairing; they are not counted as repair episodes.

**8. Verdict.** R-lean. Repair episodes: 10 (verification gates, promises, scope restrictions, explanations, and gate removal/loosening).

**9. Self-verification.** 29 unique commits cited / 29 verified against `commits.tsv`; 10/10 episode response commits present; 25 quoted strings checked / 25 verified verbatim against `history.patch`; all 29 timeline entries checked. Coverage: the entire 877-line `history.patch` was read sequentially in two chunks (lines 1–600 and 601–877), and the full 29-commit `commits.tsv` was read first.
