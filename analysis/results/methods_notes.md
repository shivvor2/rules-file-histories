# Methods and limitations — working notes for the final report

## Machine coding protocol
- Model: moonshotai/kimi-k3.1-pro (OpenRouter), two tracks per file.
- Track A (discovery): rules at first appearance, episodes with five codes, outcomes; script-assisted candidate extraction for non-recode files.
- Track B (flags): P6 truncated input — history up to each rule's first appearance; UL evaluated at a separate cut at the loosening commit. Recode set used full truncated patches; remaining files used compact inputs (commit-subject list + first-appearance diff) for EC/purpose, full truncated patch for UL.
- Format sensitivity check: 12-rule sample, compact vs full input; 6/12 exact on EC + deciding part + purpose; differences ran toward the calibrated reading (self-constituting → N), no systematic shift.
- Reproducibility is procedural (codebook + raw histories + verbatim prompts + model id + run record), not bit-deterministic.

## Human blind protocol
- Seeded order; no machine output for a file until the human coding of that file is complete; machine output globally quarantined until the last file.
- Calibration from the frozen codebook's worked examples (derivation files only) was permitted.
- Human targets: recode draw + test draw; jeff-code re-code dropped for size.

## Calibration assistance (must disclose)
- Early files involved interactive Q&A with the assistant on boundary cases (EC definitions, episode boundary, Code 1–5 assignment). These answers were derived from the codebook and raw histories, not from machine coding, but they constitute second-coder influence on the affected rows.
- arm6309 was heavily coached (episode-by-episode verdicts). It is excluded from the human set and from all agreement statistics. Treat as calibration only.

## Agreement computation
- Rules matched by first-appearance commit + normalized rule text, never by rule ID. Elided human quotes matched fragment-wise.
- Machine segmentation is finer than human segmentation on several files (e.g. boxel: 13 human rules vs 134 machine rules; hvtracker: 18 vs 65). 1:N matches are recorded; agreement is computed on matched pairs only; machine-only and human-only rules are reported separately, not counted as disagreements.
- Episodes matched by response commit; multiple episodes per commit matched in order.
- Cohen's kappa reported per field where defined; single-category fields and very small n are marked n/a. With small n, kappa is unstable; raw agreement and per-field n should be read first.

## Sample limitations
- 3 of 10 drawn test repos had no published history.patch (mutable-state-inc_siliconswarm-at-ensue-plugin, openworkload_swm-core, monasprox_openclaw-memory); test set = 7 codable files, of which 3 were human-coded.
- Human episode n is small; episode-level agreement is indicative, not a reliability estimate.
- Human coding of the recode set is partial (WICompress, hvtracker, qawolf/cli, boxel completed; others machine-only).
