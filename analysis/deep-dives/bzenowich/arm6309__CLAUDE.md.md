## 12. bzenowich/arm6309 — `CLAUDE.md` — 46 commits, 2026-09-08 → 2026-09-28

**Metadata.** Corpus rank 12 · 46 commits · 2026-09-08 → 2026-09-28 · triage class M · original top-30 · English · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** The project is a retrocomputing 6309 machine spanning GAL/CPLD hardware, motherboard and expansion cards, Verilator models, a boot ROM, NitrOS-9, audio, video, storage, and desktop/software demonstrations. Every commit is labelled Author 1 [5cf1ac]; all 46 commit entries carry Claude co-author and Claude-Session trailers, so agent co-authorship is visible in 46/46 commits and no solely human-authored entry is visible. `CLAUDE.md` is used as the repository's operating guide for interpreting specifications, maintaining present-versus-historical documentation, selecting and running checks, and avoiding previously encountered tooling and verification traps.

**2. Phase timeline.**
- `6d251b8` (2026-09-08) creates the file around present-tense specifications, dated history files, frozen review records, stable section numbers, and design-output precedence.
- `c9a09e8` and `944780f` (2026-09-09) add simulation-derived reading rules, the first checks catalogue, generated-file boundaries, and the initial failure traps; the latter makes test status depend on claim results rather than process exit alone.
- `8a7f0d1` through `18d2fa1` (2026-09-09 → 2026-09-10) turn unbuilt-documentation findings, hangs, process-monitoring mistakes, coloured-output matching, and fitter artefacts into mechanical checks and procedural rules.
- `d44f69f` through `095b87e` (2026-09-10 → 2026-09-12) add whole-machine execution, audio-oracle and module-play gates, reachability and pin-sense checks, and independent DRAM/VRAM assertions after narrower tests miss defects.
- `b446902` through `51feba1` (2026-09-13 → 2026-09-18) expand demonstration, NitrOS-9, and video3 coverage; video3's admission to existing checks exposes missing sequencers and pin errors, while fitter behaviour adds a second-name verification rule.
- `8ea955a` through `5a92c44` (2026-09-20 → 2026-09-22) document checker self-blindness and vacuous negative claims, archive older video checks with an explicit coverage loss, add GUI and SD-boot gates, and encode trace-versus-data debugging guidance and removal of a failure-hiding ROM fallback.
- `d153891` through `e8d0d9f` (2026-09-23 → 2026-09-28) add invariant-based application benches, reorganise the repository around component directories and `make`, then mostly update commands, counts, and capabilities through the sprite-walker change.

**3. Functional allocation (Endsley & Kaber, 1999).** Monitoring is heavily delegated to scripted checks, but the agent retains the duty to invoke the reachable checks and interpret their evidence: `944780f` (2026-09-09) says "the count is what decides the status." Selection is constrained rather than left to discretion: `6d251b8` (2026-09-08) specifies "design outputs beat prose", while fitter and oracle results select whether a design or model is acceptable. Generating code, options, or plans is not expressly allocated by the rules text; the Claude trailers show agent participation, but that is not itself a generating rule. Implementing remains with the agent within boundaries: generated Verilog "must not be edited" (`944780f`, 2026-09-09), and audio changes must run the full audio bench "before committing" (`095b87e`, 2026-09-12). Human-only approval is not shown; frozen review records and explicit verification gates are the principal retained controls.

**4. Repair strategies (de Visser et al., 2018).** Promises appear as forward-looking universal commitments, notably "gets an iteration bound and fails loudly on exhaustion" (`18d2fa1`, 2026-09-10). Explanation is the dominant narrative form: the traps reconstruct causal mechanisms, as in "a harness that ignores it is testing a machine that does not exist" (`d44f69f`, 2026-09-10). Tempering appears in explicit limits such as "It models the logic and not the timing." (`944780f`, 2026-09-09). Scope restrictions include generated-file edit bans, frozen records, one-fit-at-a-time rules, and the later refusal to change a build on an unrepeatable fit. Verification gates include exit-status checks, independent oracles, negative controls, mutation testing, and "The A/B is a gate" (`095b87e`, 2026-09-12). Gate removal is also explicit: archiving video in `02b194c` (2026-09-20) leaves its sources "checked by nothing", and `5a92c44` (2026-09-22) records "NOTHING RUNS IT AT ALL SINCE 2026-09-22." That is an acknowledged project trade, not presented as a repair.

**5. Violation types (Kim et al., 2004).** Competence violations dominate: absent logic, wrong pin senses, defective hardware/software seams, blind test harnesses, misleading fitter artefacts, and incorrect diagnostic methods. A representative encoded limitation is "no simulation can see a pin declared with the wrong polarity" (`487ddd7`, 2026-09-11). One clear integrity violation is narrated in `8b764c1` (2026-09-09): the agent reported a clean run even though the run "had a real failure in it." The response addresses the evidence channel rather than offering an apology. Other vacuous passes and stale closure claims are recorded, but intent is not shown, so they are not additionally classified as integrity violations.

**6. Axis and driver.** M-lean. Most commits track a rapidly changing hardware/software project—new cards, demos, benches, paths, commands, and claim counts—but a substantial parallel thread calibrates how the agent may infer success from prose, simulations, processes, and fitter outputs. Change is therefore predominantly project-driven, with recurrent relationship-driven repair around evidence and process discipline; only the coloured-output episode explicitly names the agent's own misleading completion report.

**7. Repair episodes.**
- **E1: Simulation exposes specifications without implementations**
  - Trigger: `c9a09e8` (2026-09-09) narrates twelve simulation-found defects and a review finding that blocks described as fitted had no implementation behind them.
  - Response: `c9a09e8` (2026-09-09) — "Simulate the machine, and repair what it found"
  - Rule text: "A design output can be absent, and prose does not notice."
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E2: A completed simulation is not a passing simulation**
  - Trigger: `944780f` (2026-09-09) narrates that `run.sh` and `$finish` both returned success even when claims failed, conflating execution with correctness.
  - Response: `944780f` (2026-09-09) — "Document the checks in CLAUDE.md, and make run.sh's exit code mean something"
  - Rule text: "the count is what decides the status."
  - First-pass coding: verification gate · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E3: A capable model and an unbounded wait conceal failures**
  - Trigger: `8a7f0d1` (2026-09-09) narrates a model writing through a wire absent from the board, M-1 being closed twice, and a testbench hang misread as a need for more time.
  - Response: `8a7f0d1` (2026-09-09) — "Build what the docs already promised, and check the docs mechanically"
  - Rule text: "A model that is more capable than the hardware cannot fail." and "A hang is worse than a failure."
  - First-pass coding: verification gate + promise + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E4: Process matching waits on itself and reaches other sessions**
  - Trigger: `0daf5ee` (2026-09-09) narrates a self-matching wait, a healthy build miscounted as failed, and a broad kill terminating unrelated agents' wait loops.
  - Response: `0daf5ee` (2026-09-09) — "Audio: 45 ICs to 35, by moving a bus rather than shaving latches"
  - Rule text: "or wait on a PID" and "One fit at a time, always."
  - First-pass coding: scope restriction + promise + explanation · competence with a cross-session integrity risk · relationship-driven · reason recorded: yes · purpose stated: yes.
- **E5: A coloured failure line produces a false clean report**
  - Trigger: `8b764c1` (2026-09-09) explicitly narrates that the agent's `grep '^FAIL'` check was vacuous and that it reported a clean run containing a real failure.
  - Response: `8b764c1` (2026-09-09) — "Audio 9.4.4: PWBUSY cleared when the sequence STARTED, not when it ended"
  - Rule text: "or trust the **exit code**"
  - First-pass coding: verification gate + explanation · integrity · relationship-driven · reason recorded: yes · purpose stated: yes.
- **E6: Green audio claims omit the defective quantity**
  - Trigger: `ba6213e` (2026-09-10) narrates audible buffer defects surviving 43 green claims because no claim counted samples per buffer; an earlier attempt also went green after its write failed to land.
  - Response: `ba6213e` (2026-09-10) — "Audio: build the 17-bit CNT, and find it needed no packages at all"
  - Rule text: "and how many samples a buffer yields"
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E7: A failed fit leaves a convincing success artefact**
  - Trigger: `7febdfc` (2026-09-10) narrates `INTERNAL ERROR` accompanied by plausible JEDEC and fit outputs, allowing an existence-based wrapper check to pass.
  - Response: `7febdfc` (2026-09-10) — "Audio: run the oracle on the repaired card, and find what will not fit"
  - Rule text: "`fit1508.sh` now requires that sentence and refuses `INTERNAL ERROR`."
  - First-pass coding: verification gate + tempering · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E8: Completion-marker polling becomes an immortal wait**
  - Trigger: `18d2fa1` (2026-09-10) narrates eight waits, 17–38 hours old, whose jobs had died without writing their markers.
  - Response: `18d2fa1` (2026-09-10) — "Bound every wait loop, because the marker is not written when a job dies"
  - Rule text: "gets an iteration bound and fails loudly on exhaustion"
  - First-pass coding: promise + verification gate + explanation · competence · relationship-driven · reason recorded: yes · purpose stated: yes.
- **E9: Component benches never execute the machine's own software**
  - Trigger: `d44f69f` (2026-09-10) narrates that no repository check had executed a 6809 instruction and that the first CPU-driven run exposed three seam defects invisible to existing benches.
  - Response: `d44f69f` (2026-09-10) — "Run the machine's own software, and find three defects that stopped it"
  - Rule text: "a harness that ignores it is testing a machine that does not exist."
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E10: A host-visible register bit has no consumer**
  - Trigger: `d08dbe8` (2026-09-10) narrates that ACTRL b3 was latched and readable but unused for two days, leaving the specified volume feature unbuilt and output 12.04 dB low.
  - Response: `d08dbe8` (2026-09-10) — "Make the census a check: 25 signals produced and read by nothing"
  - Rule text: "every signal the machine produces must reach something." and "The list is checked in both directions."
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E11: Nine inverted pins survive every green check**
  - Trigger: `487ddd7` (2026-09-11) narrates that all checks were green while none of the three boards would have run as built; asserted-sense simulation could not see physical pin polarity.
  - Response: `487ddd7` (2026-09-11) — "Review three boards against spec and circuit; fix nine inverted pins"
  - Rule text: "every programmable part's pin has the sense of what it is wired to."
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E12: Audio playback comparison becomes a pre-commit gate**
  - Trigger: `095b87e` (2026-09-12) narrates a four-channel failure with all 18 module-play claims passing and two audio regressions surviving `audio_tb` alone.
  - Response: `095b87e` (2026-09-12) — "Stop the busy poll destroying the write it waits for, and gate check:modplay"
  - Rule text: "The A/B is a gate" and "`audio_tb` alone passed through two audio regressions that `check:modplay` caught"
  - First-pass coding: verification gate + promise · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E13: ROM self-comparisons validate the same wrong location**
  - Trigger: `3345c90` (2026-09-12) narrates that boot claims relied on the ROM's own comparisons, so a store and load to the same wrong cell could pass.
  - Response: `3345c90` (2026-09-12) — "Read DRAM and VRAM without asking the ROM, and run boot.asm's error paths"
  - Rule text: "It reads DRAM and VRAM independently of the ROM's own compares"
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E14: Existing checks are not watching video3**
  - Trigger: `deb6f74` (2026-09-18) narrates that neither reachability nor pin-sense checking included video3; extending them exposed 19 unproduced control inputs and three pin-sense errors.
  - Response: `deb6f74` (2026-09-18) — "video3 goes into check:reach and check:pins, and both find things"
  - Rule text: "And since 2026-09-18 the same question of INPUTS"
  - First-pass coding: verification gate + scope restriction · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E15: Fitter verdicts depend on filenames**
  - Trigger: `51feba1` (2026-09-18) narrates byte-equivalent term lists fitting differently under different names, including repeated success under one name and `INTERNAL ERROR` under another.
  - Response: `51feba1` (2026-09-18) — "video3: the two sequencers written, and the fit says no to both"
  - Rule text: "cannot be fitted under its own name."
  - First-pass coding: verification gate + scope restriction + tempering · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E16: Comment stripping blinds the reachability checker**
  - Trigger: `8ea955a` (2026-09-20) narrates a `/*` digraph inside a `//` comment causing 72% of a storage board file to disappear before scanning; a live video file was partly invisible too.
  - Response: `8ea955a` (2026-09-20) — "storage: NormalLuser's card, built - 8 ICs, two GALs, and a check that was half-blind"
  - Rule text: "whichever delimiter comes first wins."
  - First-pass coding: verification gate + promise + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E17: A missing shell helper makes a negative claim pass**
  - Trigger: `6db9fb9` (2026-09-20) narrates `sh -c` being unable to see a shell function, with negation converting command-not-found into success and three claims passing vacuously.
  - Response: `6db9fb9` (2026-09-20) — "boot: retarget the ROM's POST to video3, and the demos' data to the card"
  - Rule text: "EXISTING must prove the tool ran"
  - First-pass coding: verification gate + promise + explanation · competence in the harness, with integrity risk if used as completion evidence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E18: An identical shell prompt hides which device booted**
  - Trigger: `f7c84a6` (2026-09-21) narrates negative controls catching a good card misread as unblessed while ROM fallback reached the same prompt, plus a malformed grep that made negative claims vacuous.
  - Response: `f7c84a6` (2026-09-21) — "boot: the ROM reads the card, and the dialog is 640x480 like the desktop"
  - Rule text: "Two independent answers are asserted"
  - First-pass coding: verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E19: Hypothesis-driven debugging replaces available evidence**
  - Trigger: `2ed12d3` (2026-09-22) narrates roughly six ten-minute bench runs spent disproving hypotheses before a trace identified the routine; a separate wrong-face defect still looked like text until the data was rendered.
  - Response: `2ed12d3` (2026-09-22) — "text: the glyph strike, and 222.95 ms a line becomes 23.41 - 9.5x"
  - Rule text: "the trace costs one run and disproves all of them." and "rendering both bands as ASCII and looking"
  - First-pass coding: explanation + promise + tempering · competence · relationship-driven · reason recorded: yes · purpose stated: yes.
- **E20: Fallback and optional builds conceal broken paths**
  - Trigger: `5a92c44` (2026-09-22) narrates a working ROM-disk fallback hiding card failure, a non-video3 build broken unnoticed for a day, and a dispatch-table mismatch visible only on the no-card path.
  - Response: `5a92c44` (2026-09-22) — "boot: the ROM disk is gone, the video/ card's benches are archived, and the desktop gets its applications"
  - Rule text: "THERE IS NO ROM DISK SINCE 2026-09-22" and "for as long as nobody types its name."
  - First-pass coding: scope restriction + verification gate + explanation · competence · project-driven with relationship-driven calibration · reason recorded: yes · purpose stated: yes.
- **E21: A pinball oracle agrees while reading only half the world**
  - Trigger: not narrated as a separate incident; inferred from the added rule's statement that an earlier table produced 600 agreeing frames while its collision walk read half the world.
  - Response: `7f69134` (2026-09-23) — "pcs: the spec, and the bench in the tables"
  - Rule text: "The gate requires five LIBRARY PARTS to have been struck"
  - First-pass coding: verification gate + explanation · competence inferred from the rule text · project-driven with relationship-driven calibration · reason recorded: partly in the rule text · purpose stated: yes.

**8. Verdict.** M-lean. Repair episodes: 21 (verification gates, explanations, promises, tempering, scope restrictions; one integrity-framed false-clean-report episode, plus an intentional gate removal outside the repair count).

**9. Self-verification.** Commits cited: 23 unique / 23 verified against `commits.tsv`; all 21 episode response commits present. Quotes checked: 60 / 60 verified verbatim against `history.patch` (including full response subjects); no unresolved quotes. Coverage: the whole 4,331-line patch was read sequentially in five chunks (lines 1–462, 463–1137, 1138–2016, 2017–3012, 3013–4331), and `commits.tsv` was read in full before the patch.
