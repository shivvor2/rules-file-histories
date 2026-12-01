# Machine worksheet — OpenGGF/OpenGGF/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | b58fc7e (2025-06-09) | "* Build with `mvn package`.  Tests can be run with `mvn test` (JUnit 4)." | NO (EC2 fails) | NO | NA |
| R2 | b58fc7e (2025-06-09) | "* A compatible Sonic 2 ROM named `Sonic The Hedgehog 2 (W) (REV01) [!].gen` is expected for level loading.  Without it, level logic may fail at runtime." | NO (EC2 fails) | YES | YES |
| R3 | 9f5bdaa (2025-11-24) | "*   **Focus:** Less concern for now. Focus should be on fixing rendering issues unless physics changes are required to support rendering (e.g., collision mapping)." | YES (both hold) | YES | NA |
| R4 | 57439fe (2025-11-27) | "1.  **Branching:** Always create pull requests from the same branch within a session. Use the following naming convention:     *   `feature/` for new features.     *   `bugfix/` for bug fixes." | NO (EC2 fails) | NO | NA |
| R5 | 57439fe (2025-11-27) | "2.  **Code Structure:** Keep logic within existing or new manager classes. Avoid putting all logic into `Engine.java` to maintain a strong object-oriented design." | NO (EC2 fails) | YES | NA |
| R6 | 57439fe (2025-11-27) | "*   **Run:** `java -jar target/sonic-engine-0.05-BETA-jar-with-dependencies.jar`." | NO (EC2 fails) | NO | NA |
| R7 | 57439fe (2025-11-27) | "*   **File Endings**: Ensure all source code files end with a newline character." | NO (EC2 fails) | NO | NA |
| R8 | bce91cc (2025-12-10) | "*   **Important guidelines:** We strive for accuracy in the audio engine. Wherever possible, we should be implementing features identically to hardware. We should reference the existing libvgm cores, the SMPSPlay source, and the documentation to achieve this. We should not "twiddle knobs" or implement simplified versions of logic, instead preferring to diagnose issues and compare to reference/sources of truth." | NO (EC2 fails) | YES | NA |
| R9 | dcfb11c (2026-01-13) | "If `docs/s2disasm` is present, you can use the **RomOffsetFinder** tool to search for disassembly items and find their ROM offsets. This is useful for locating data in the ROM that is defined in the disassembly." | YES (both hold) | YES | NA |
| R10 | be922e4 (2026-01-13) | "The offset calculator uses known anchor points defined in `RomOffsetCalculator.ANCHOR_OFFSETS`. When you verify a new offset (using `test`), add it to the anchors map to improve calculations for nearby items." | NO (EC2 fails) | YES | NA |
| R11 | 7329c59 (2026-01-15) | "1.  **Audio parity testing** – Compare output against SMPSPlay reference." | NO (EC2 fails) | NO | NA |
| R12 | 7329c59 (2026-01-15) | "2.  **Additional zone support** – Implement scroll handlers for remaining zones." | NO (EC2 fails) | NO | YES |
| R13 | 7329c59 (2026-01-15) | "3.  **Game objects** – Enemies, bosses, zone-specific gimmicks." | NO (EC2 fails) | NO | YES |
| R14 | 7329c59 (2026-01-15) | "4.  **Title screen / menus** – Implement game flow beyond level play." | NO (EC2 fails) | NO | YES |
| R15 | 7329c59 (2026-01-15) | "5.  **Special Stage completion** – Finish special stage mechanics and results screen." | NO (EC2 fails) | NO | YES |
| R16 | 7329c59 (2026-01-15) | "*   **TODO:** Validate against original ROM behavior for accuracy." | YES (both hold) | YES | NA |
| R17 | 2db205f (2026-01-18) | "To add support for a new game (e.g., Sonic 1): 1. Create `GameModule` implementation (`Sonic1GameModule`) 2. Create `RomDetector` to identify the ROM 3. Implement required providers (`ZoneRegistry`, `ObjectRegistry`, audio profile) 4. Register detector in `RomDetectionService.registerBuiltInDetectors()`" | YES (both hold) | YES | NA |
| R18 | 2db205f (2026-01-18) | "1. Add object ID to `Sonic2ObjectIds.java` 2. Create instance class extending `AbstractObjectInstance` (or `AbstractBadnikInstance` for enemies) 3. Register factory in `Sonic2ObjectRegistry.registerDefaultFactories()`" | YES (both hold) | NO | NA |
| R19 | 64e773c (2026-01-21) | "**Important:** Keep `ObjectArtData` game-agnostic. Game-specific art (badniks, zone objects) uses a provider pattern:" | NO (EC2 fails) | NO | NA |
| R20 | 37e0d45 (2026-01-21) | "    *   **Always use center coordinates** for object collision checks to match ROM behavior. Using top-left creates ~19 pixel vertical offset errors." | NO (EC2 fails) | YES | YES |
| R21 | b39521f (2026-01-22) | "Access core singletons through `GameServices` instead of direct `getInstance()` calls:" | NO (EC2 fails) | NO | NA |
| R22 | 6a13b3b (2026-02-04) | "1. **Reset singletons:** `GraphicsManager.resetInstance()`, `Camera.resetInstance()` 2. **Initialize headless graphics:** `GraphicsManager.getInstance().initHeadless()` 3. **Load level:** `LevelManager.getInstance().loadZoneAndAct(zone, act)` 4. **Fix GroundSensor:** `GroundSensor.setLevelManager(LevelManager.getInstance())` (static field becomes stale between tests) 5. **Update camera:** `Camera.getInstance().updatePosition(true)` AFTER level load (bounds set during load)" | NO (EC2 fails) | YES | NA |
| R23 | 1496f5d (2026-02-08) | "S3K-focused tests should pass `-Ds3k.rom.path="Sonic and Knuckles & Sonic 3 (W) [!].gen"` when needed." | NO (EC2 fails) | NO | NA |
| R24 | 1496f5d (2026-02-08) | "- `Sonic3kLevel.loadMap(...)` must decode layout row pointers as interleaved FG/BG words per row:   - FG pointer word at `header + row * 4`   - BG pointer word at `header + 2 + row * 4`   Parsing FG and BG pointers as contiguous tables corrupts terrain rendering and collision lookups." | NO (EC2 fails) | YES | NA |
| R25 | 1496f5d (2026-02-08) | "- Camera clamping must happen after bounds are assigned:   - In `LevelManager.loadCurrentLevel(...)`, call `camera.updatePosition(true)` again after setting `minX/maxX/minY/maxY`.   - Without this, high-Y starts can be evaluated against stale bounds and trigger bad pit/death behavior." | NO (EC2 fails) | YES | NA |
| R26 | 1496f5d (2026-02-08) | "- S3K collision index pointers:   - Use `Sonic3k.decodeCollisionPointer(...)` marker logic (low-bit/high-bit marker + address threshold).   - `Sonic3kLevel.readCollisionIndex(...)` uses stride-2 indexing, matching the original code path for chunk collision references." | NO (EC2 fails) | YES | NA |
| R27 | 1496f5d (2026-02-08) | "- Regression tests to keep:   - `TestS3kAiz1SpawnStability`   - `TestSonic3kLevelLoading`   - `TestSonic3kBootstrapResolver`   - `TestSonic3kDecodingUtils`" | NO (EC2 fails) | NO | NA |
| R28 | 0b2bd11 (2026-02-18) | "**S2 object art:** Prefer `S2SpriteDataLoader.loadMappingFrames(reader, mappingAddr)` to parse S2 mappings from ROM. Object instance files should use `S2SpriteDataLoader` directly instead of inline parser copies." | NO (EC2 fails) | YES | NA |
| R29 | 0b2bd11 (2026-02-18) | "**S1 object art:** Use `Sonic1ObjectArt.buildArtSheet(artAddr, mappings, palette, bankSize)` for Nemesis art with mappings. Use `S1SpriteDataLoader.loadMappingFrames(reader, mappingAddr)` for ROM-parsed S1 mappings. Note: most S1 object mappings are inline assembly macros, so many objects still use hardcoded mappings." | NO (EC2 fails) | YES | NA |
| R30 | 0b2bd11 (2026-02-18) | "**S3K level-art objects:** Prefer `Sonic3kObjectArt.buildLevelArtSheetFromRom(mappingAddr, artTileBase, palette)` to parse S3K mappings from ROM at runtime. Add mapping ROM address to `Sonic3kConstants.java` (use RomOffsetFinder). Extract art_tile base and palette from the object code's `make_art_tile()` call. Only hardcode mapping pieces when the ROM table can't be used directly." | NO (EC2 fails) | YES | NA |
| R31 | 0b2bd11 (2026-02-18) | "**PLC system:** `PlcParser` in `level.resources` provides game-agnostic PLC parsing. See `plc-system` skill for cross-game reference, `s3k-plc-system` for S3K-specific details." | NO (EC2 fails) | YES | NA |
| R32 | 5addb8e (2026-02-18) | "1.  **S3K object implementation** – Implement zone-specific objects, badniks, and bosses for S3K zones." | NO (EC2 fails) | NO | NA |
| R33 | 5addb8e (2026-02-18) | "2.  **S3K scroll handlers** – Add dedicated scroll handlers for remaining S3K zones beyond AIZ and MGZ." | NO (EC2 fails) | NO | NA |
| R34 | 5addb8e (2026-02-18) | "3.  **S2 remaining bosses** – Implement bosses for OOZ, WFZ, SCZ, DEZ (EHZ, CPZ, HTZ, ARZ, CNZ, MCZ done)." | NO (EC2 fails) | NO | NA |
| R35 | 5addb8e (2026-02-18) | "4.  **Level select / save system** – Implement S3K save file system and level select menus." | NO (EC2 fails) | NO | NO (stated audit) |
| R36 | 5addb8e (2026-02-18) | "5.  **Special Stage polish** – S2 special stage is functional; S1 special stage rendering is in progress." | YES (both hold) | NO | NA |
| R37 | 6849457 (2026-03-02) | "*   **Maven output for agents:** `.mvn/extensions.xml` installs Maven Silent Extension (MSE) and `.mvn/maven.config` enables `-Dmse=relaxed` by default for all repo-local Maven commands. Use `-Dmse=off` when full Maven logs are required for debugging." | NO (EC2 fails) | YES | NA |
| R38 | 59c0856 (2026-03-14) | "- **S3K-specific details:** See [AGENTS_S3K.md](AGENTS_S3K.md) for palette animation, zone intricacies, and implementation patterns." | YES (both hold) | NO | NA |
| R39 | 6ec609b (2026-03-20) | "*   **Virtual Pattern IDs:** The engine extends the VDP's 11-bit pattern index (0-2047) with a virtual ID space. `PatternAtlas` uses a tiered lookup: flat array for IDs 0-8191 (level tiles), `HashMap` for sparse high IDs (objects at `0x20000+`, HUD at `0x28000+`, sidekick banks at `0x38000+`, title cards at `0x40000+`). Use `GraphicsManager.renderPatternWithId()` when pattern IDs exceed `0x7FF`. See `KNOWN_DISCREPANCIES.md` for the full range table." | NO (EC2 fails) | YES | NA |
| R40 | 6ec609b (2026-03-20) | "- **`requiresPhysics()`** — strategies that rely on ground speed (Sonic) must return `true` so `SpriteManager` doesn't skip the physics pipeline during APPROACHING." | NO (EC2 fails) | YES | NA |
| R41 | e483cb2 (2026-03-25) | "Use `@ExtendWith(SingletonResetExtension.class)` or the `@FullReset` annotation for automated singleton teardown between tests. These call `resetState()` on all singletons." | NO (EC2 fails) | YES | NA |
| R42 | e483cb2 (2026-03-25) | "All `AbstractObjectInstance` subclasses receive `ObjectServices` via injection at construction time. **Never call `getInstance()` from object code** — use `services()` instead:" | NO (EC2 fails) | YES | NA |
| R43 | e483cb2 (2026-03-25) | "// CORRECT — use spawnChild() helper: ChildObject child = spawnChild(() -> new ChildObject(spawn, params));" | NO (EC2 fails) | NO | NA |
| R44 | 8981f0f (2026-04-09) | "- When porting disassembly that reads or writes `x_pos` / `y_pos`, default to centre-coordinate APIs unless the code is explicitly working with sprite bounds, render extents, or collision box edges." | NO (EC2 fails) | NO | NA |
| R45 | 67997dd (2026-04-14) | "Current architectural priority is to uplift implemented Sonic 1 and Sonic 2 content onto the new runtime-owned frameworks where that removes bespoke code, while continuing incremental S3K bring-up on top of the same shared systems. When choosing new work, prefer reuse of `PaletteOwnershipRegistry`, `AnimatedTileChannelGraph`, `ZoneLayoutMutationPipeline`, `ScrollEffectComposer`, `SpecialRenderEffectRegistry`, and `AdvancedRenderModeController` over introducing new zone-local machinery." | NO (EC2 fails) | YES | NA |
| R46 | 67997dd (2026-04-14) | "When adding new gameplay systems, prefer plugging into these runtime-owned frameworks rather than introducing new zone-local registries or one-off manager state." | NO (EC2 fails) | NO | NA |
| R47 | 67997dd (2026-04-14) | "Do not assume all implemented zones are fully migrated; audit the existing zone before extending it." | YES (both hold) | NO | NA |
| R48 | 7d87164 (2026-04-14) | "4.  **Data select parity** – The S3K data select and save system is implemented with cross-game donation to S1/S2. Remaining work: native selector mapping art, save-slot visual states, and emerald display parity." | NO (EC1 fails) | NO | NA |
| R49 | fa0f95d (2026-04-15) | "*   **Tests:** Live under `src/test/java/com/openggf/tests` and cover ROM loading, decompression, collision, singleton lifecycle, and services migration. New or updated tests must use JUnit 5 / Jupiter only; JUnit 5 / Jupiter only is explicitly barred." | NO (EC2 fails) | NO | NA |
| R50 | 60fb06e (2026-04-17) | "- **Debug overlay caveat:** The in-engine debug HUD `Pos:` line (from `DebugRenderer`) prints `sprite.getX()` / `sprite.getY()` — the **top-left corner**, not the centre. It is NOT the ROM `x_pos` / `y_pos`. Do not quote those numbers directly against disassembly traces; convert to centre coordinates first (or read `getCentreX()` / `getCentreY()` in code)." | NO (EC2 fails) | YES | NA |
| R51 | 49db360 (2026-04-18) | "Git hooks in `.githooks/` and CI enforce the branch policy below. Configure the repo once with `git config core.hooksPath .githooks` so local commits use the tracked hooks." | NO (EC2 fails) | YES | NA |
| R52 | 49db360 (2026-04-18) | "- On any non-`master` branch commit, the commit message must include these trailers and each must start with `updated` or `n/a`:   - `Changelog`   - `Guide`   - `Known-Discrepancies`   - `S3K-Known-Discrepancies`   - `Agent-Docs`   - `Configuration-Docs`   - `Skills`" | YES (both hold) | NO | YES |
| R53 | 49db360 (2026-04-18) | "- `prepare-commit-msg` auto-appends the trailer block on non-merge commits. Do not delete it; fill it in." | YES (both hold) | NO | NA |
| R54 | 49db360 (2026-04-18) | "- Trailer/file mapping:   - `Changelog: updated` requires `CHANGELOG.md` staged.   - `Guide: updated` requires at least one staged change under `docs/guide/`.   - `Known-Discrepancies: updated` requires `docs/KNOWN_DISCREPANCIES.md` staged.   - `S3K-Known-Discrepancies: updated` requires `docs/S3K_KNOWN_DISCREPANCIES.md` staged.   - `Agent-Docs: updated` requires both `AGENTS.md` and `CLAUDE.md` staged together.   - `Configuration-Docs: updated` requires `CONFIGURATION.md` staged.   - `Skills: updated` requires staged changes under both `.agents/skills/` and `.claude/skills/`. - If a matching file is staged, the corresponding trailer must not say `n/a`." | YES (both hold) | NO | NA |
| R55 | 49db360 (2026-04-18) | "  - `Changelog: updated` requires `CHANGELOG.md` staged." | YES (both hold) | NO | NA |
| R56 | 49db360 (2026-04-18) | "  - `Agent-Docs: updated` requires both `AGENTS.md` and `CLAUDE.md` staged together." | YES (both hold) | NO | NA |
| R57 | 49db360 (2026-04-18) | "  - `Skills: updated` requires staged changes under both `.agents/skills/` and `.claude/skills/`." | YES (both hold) | NO | NA |
| R58 | 49db360 (2026-04-18) | "  - `Known-Discrepancies: updated` requires `docs/KNOWN_DISCREPANCIES.md` staged.   - `S3K-Known-Discrepancies: updated` requires `docs/S3K_KNOWN_DISCREPANCIES.md` staged." | YES (both hold) | NO | NA |
| R59 | 49db360 (2026-04-18) | "  - `Guide: updated` requires at least one staged change under `docs/guide/`." | YES (both hold) | NO | NA |
| R60 | 49db360 (2026-04-18) | "  - `Configuration-Docs: updated` requires `CONFIGURATION.md` staged." | YES (both hold) | NO | NA |
| R61 | 49db360 (2026-04-18) | "- When merging a non-`master` branch into `develop`, stage a `README.md` update that briefly summarizes the branch change in the README release/change log area. The hooks and CI block the merge otherwise." | YES (both hold) | YES | YES (cost alone) |
| R62 | 49db360 (2026-04-18) | "Treat the trailers as explicit attestation for the “where relevant” judgment. Do not guess around them" | NO (EC2 fails) | YES | YES (cost alone) |
| R63 | 49db360 (2026-04-18) | "do not use `--no-verify` to bypass the policy." | NO (EC1 fails) | YES | NA |
| R64 | fcb59a9 (2026-04-19) | "**Hard rule: ROM-only runtime assets.** If the engine needs object art, mappings, DPLCs, animation scripts, PLC data, or any other gameplay/runtime asset bytes, they must come from the user-supplied ROM through the engine's ROM-loading pipeline. Do **not** read runtime asset bytes from checked-in disassembly/reference files under `docs/` as a fallback. The disassembly tree is for research, labels, and offset discovery only. If a ROM-backed source is missing, find or verify the ROM address/path instead of loading from `docs/`." | NO (EC2 fails) | NO | NA |
| R65 | 9144930 (2026-04-20) | "*   **Rule:** Per-game behavioral differences must be gated by feature flags (usually on `PhysicsFeatureSet`), **never** by game-name `if/else` chains (e.g. `if (module.getGameId() == GameId.S1)`). When a new ROM-level divergence is discovered, add a flag to `PhysicsFeatureSet`, set the correct value on each game's `SONIC_1` / `SONIC_2` / `SONIC_3K` constant, and branch on the flag at the call site. Always verify values against the disassembly." | NO (EC2 fails) | NO | YES |
| R66 | dd2b456 (2026-04-26) | "3.  **Trace replay tests:** Use the **`trace-replay-bug-fixing`** skill when investigating or fixing failures in any `*TraceReplay` test. It covers the comparison-only invariant (trace data is read-only — engine state must never be hydrated/synced from the trace in committed test code), the recorder/parser/comparator pipeline, the regeneration workflow, and cross-game parity rules." | YES (both hold) | YES | NA |
| R67 | dd2b456 (2026-04-26) | "trace data is read-only — engine state must never be hydrated/synced from the trace in committed test code" | NO (EC1 fails) | NO | YES |
| R68 | a1c37de (2026-05-04) | "`GameRuntime` (`com.openggf.game`) is now a thin coordinator façade over these — it delegates manager getters to the gameplay mode context. New code should prefer `gameplayMode.getX()` directly. Eliminating the façade is deferred follow-up work." | NO (EC2 fails) | YES | NA |
| R69 | 3768653 (2026-05-07) | "For object rewind coverage, prefer central eligibility, codecs, and policy-registry rules; avoid per-object annotations or rewind overrides unless the object has genuinely bespoke state, identity links, or child lifecycle that generic capture cannot represent." | NO (EC2 fails) | NO | NA |
| R70 | 7870ed5 (2026-05-17) | "Keep `docs/TRACE_FRONTIER_LOG.md` current when a trace frontier moves, a trace fix is committed, a previously passing trace regresses, or a full trace sweep is used to choose the next target." | YES (both hold) | NO | NA |
| R71 | dfcee81 (2026-05-20) | "*   **PowerShell Maven args:** Quote Maven `-D...` properties in PowerShell so the shell does not reinterpret dots or punctuation. Prefer `mvn "-Dtest=TestClassName" test` or `mvn "-Dtest=com.openggf.package.TestClassName" test` for focused runs." | NO (EC2 fails) | YES | NA |
| R72 | 2a5870a (2026-05-20) | "- Use `ObjectControlState` for object-control intent instead of raw `setObjectControlled(...)`, `setObjectControlAllowsCpu(...)`, or `setObjectControlSuppressesMovement(...)` combinations. Keep compatibility setters only as migration bridges." | NO (EC2 fails) | NO | NA |
| R73 | 2a5870a (2026-05-20) | "- Use `ObjectPlayerQuery` plus an explicit `ObjectPlayerParticipationPolicy` for object/player selection. Avoid directly grabbing the focused player or the first sidekick unless the code has a native-P1-only or native-P2-only reason documented by test or guard baseline." | NO (EC2 fails) | NO | NA |
| R74 | 2a5870a (2026-05-20) | "- Use `ObjectLifetimeOps` for destruction, offscreen expiry, respawn-latch updates, and slot transfer semantics. Direct `setDestroyed(true)` or remembered-spawn mutation should remain legacy or explicitly justified code." | NO (EC2 fails) | NO | NA |
| R75 | 2a5870a (2026-05-20) | "- Put canonical object behavior profiles under `com.openggf.game.profiles.*`; keep `level.objects` as the execution/compatibility layer that adapts old provider methods to those profiles while migration is partial." | NO (EC2 fails) | NO | NA |
| R76 | 2a5870a (2026-05-20) | "- When adding or tightening source guards, ratchet baselines downward. A baseline may preserve known legacy violations, but new object/boss/badnik work should not grow it." | NO (EC2 fails) | NO | YES (cost alone) |
| R77 | c373c8c (2026-05-22) | "- For playable sprites, route native `x_pos` / `y_pos` writes through `NativePositionOps`; use raw preserve-subpixel setters only in lower-level sprite internals or non-playable/object-local cases." | NO (EC2 fails) | NO | NA |
| R78 | 3539b28 (2026-05-26) | "*   **Rule:** Trace fixes must not add zone/route/frame carve-outs. If a trace diverges in AIZ, CNZ, MGZ, or any other zone, model the ROM state that actually drives the branch: object id/routine, status/control bits, frame-counter visibility, physics profile, event flag, or data-driven object/profile condition. Do not branch on zone id/name, trace route, frame number, or a "known failing trace" exception. "Use ROM-default behaviour except in AIZ" is still a zone-specific carve-out and is not acceptable. Zone/event/object providers may expose ROM state at the owning boundary, but shared physics/sidekick/object code must consume semantic predicates and must not branch solely because `zone == AIZ` or similar." | NO (EC2 fails) | NO | NA |
| R79 | 4bc3fac (2026-05-26) | "- **S&K-side addresses only — never Sonic 3 standalone:** The locked-on ROM has S&K (`< 0x200000`) and S3 (`>= 0x200000`) halves with identical shared bytes. The engine's S3KL runtime only references the S&K half. Always put `sonic3k.asm` offsets in `Sonic3kConstants.java`; never substitute an `s3.asm` address. Run `RomOffsetFinder` with `--game s3k`. See `s3k-disasm-guide`." | NO (EC2 fails) | YES | NO (stated audit) |
| R80 | 4bc3fac (2026-05-26) | "Raw setters and direct `setDestroyed(true)` are legacy compatibility — do not grow guard baselines for new implementations without documenting the exact reason." | NO (EC2 fails) | YES | NA |
| R81 | 4bc3fac (2026-05-26) | "Treat the trailers as explicit attestation for the "where relevant" judgment." | YES (both hold) | NO | NA |
| R82 | 4bc3fac (2026-05-26) | "- **Dual object pointer tables (zone-set system):** S3K uses two pointer tables that remap many IDs by zone. `S3kZoneSet`: `S3KL` (zones 0-6: AIZ-LBZ, 256 entries) and `SKL` (zones 7-13: MHZ-DDZ, 185 entries). Resolve names via `Sonic3kObjectRegistry.getPrimaryName(id, zoneSet)`." | NO (EC2 fails) | YES | NA |
| R83 | 4240fe5 (2026-05-26) | "Set the flag `false` in tests that boot the full `Engine`." | NO (EC2 fails) | NO | NA |
| R84 | c2d210d (2026-05-30) | "- **Changelog justification on engine changes:** A `feat`/`fix`/`perf` commit that touches `src/main/` must either set `Changelog: updated` (and stage `CHANGELOG.md`) or justify the skip with an explicit reason after `n/a`, e.g. `Changelog: n/a: test-only helper`. A bare `Changelog: n/a` on such a commit is rejected by the `commit-msg` hook and CI (`validate_changelog_justification`). The base trailer gate only checks staged↔trailer consistency, so this extra check exists to catch a wrong `n/a` on a changelog-worthy engine change. Commits with other subjects, or that don't touch `src/main/`, are unaffected." | NO (EC2 fails) | YES | NA |
| R85 | c2d210d (2026-05-30) | "- **Camera honors the ROM `Fast_V_scroll_flag`.** The vertical camera-tracking cap is raised when the player rides a platform that sets the ROM `Fast_V_scroll_flag` (e.g. the ICZ path-follow / ridden moving platforms). This is ROM-state-driven, not a zone carve-out — model the flag, not the zone." | NO (EC2 fails) | YES | NA |
| R86 | c2d210d (2026-05-30) | "- **`ZoneRuntimeState.requiresFullWidthBgTilemap()`.** `LevelTilemapManager` consumes this generic `ZoneRuntimeState` default method to decide on a full-width background tilemap, instead of probing `GameStateManager` directly (introduced when the HTZ earthquake overlay migrated into `SpecialRenderEffectRegistry`). Express new such needs as `ZoneRuntimeState` predicates rather than manager lookups." | NO (EC2 fails) | NO | NA |
| R87 | c2d210d (2026-05-30) | "  - **Level-mutation routing rule:** Gameplay-path tile edits (code under `game/sonic1|2|3k`, `level/objects`) must route through `ZoneLayoutMutationPipeline` / a `LevelMutationSurface` — never direct `getMap().setValue(...)`. Enforced by the CI test `TestNoDirectMapMutationsInGameplay`. Editor commands and initial layout decoders (e.g. `Sonic3kLevel`) are exempt." | NO (EC2 fails) | NO | NA |
| R88 | c2d210d (2026-05-30) | "**ENEMY touch responses poll every frame.** `ObjectManager.TouchResponses` callbacks for ENEMY-category contacts fire continuously every frame while the overlap persists (matching the ROM `Touch_Loop`), not only on the first frame of overlap. SPECIAL/monitor contacts remain edge-triggered. New badnik / damaging-object code should not add consumed-once "already hit" latches for the enemy touch path — rely on the per-frame poll." | NO (EC2 fails) | YES | NA |
| R89 | 390b3fc (2026-06-02) | "Five `com.openggf.tools` CLIs reduce context loss when implementing objects/zones/trace fixes: `AgentWorkflowTool` (preflight checklist for an object task), `RomArtIntakeTool` (ROM-backed art/mapping/PLC intake), `ObjectScaffoldTool` (guard-friendly object/badnik + test skeleton), `TraceTriageTool` (first-divergence brief from a trace report), and `ZoneSpecNormalizerTool` (normalizes a zone-analysis spec). See [docs/agent-workflow/README.md](docs/agent-workflow/README.md) for exact PowerShell-quoted invocations, plus the per-task runbooks, CI guard-failure explainer, pitfall index, documentation-obligation checklist, and delegation prompt templates alongside it." | YES (both hold) | YES | NA |
| R90 | 46a7621 (2026-06-03) | "- **Prefer S&K-side addresses — S3 standalone is a rare, verified fallback:** The locked-on ROM has S&K (`< 0x200000`) and S3 (`>= 0x200000`) halves with identical shared bytes. The engine's S3KL/SKL runtime references the S&K half for the vast majority of assets. Put `sonic3k.asm` offsets in `Sonic3kConstants.java` by default and run `RomOffsetFinder` with `--game s3k`; pick the `sonic3k.asm` hit when both halves match. If an object has genuinely no S&K equivalent, it may reference the `s3.asm` asset directly — use that after verifying (rare; don't loop). See `s3k-disasm-guide`." | NO (EC2 fails) | YES | NA |
| R91 | ad7cab3 (2026-06-07) | "- Every non-`master` branch non-merge commit must include these trailers (each starting with `updated` or `n/a`): `Changelog`, `Guide`, `Known-Discrepancies`, `S3K-Known-Discrepancies`, `Agent-Docs`, `Configuration-Docs`, `Skills`." | NO (EC2 fails) | NO | NA |
| R92 | 3c886ae (2026-06-17) | "Phase-1 coverage audit: `RewindCoverageAnalyzer` + the report-only `TestRewindCoverageGuard` (vs `src/test/resources/rewind/coverage-baseline.txt`) flag any spawnable object lacking a recreate path, holding an uncaptured `final` scalar, or holding an object reference not captured as a rewind id; run `RewindFieldInventoryTool --coverage` for the report. A new gap fails the guard — fix coverage or (if intentional) add its gap key to the baseline." | NO (EC2 fails) | YES | NA |
| R93 | 90d817c (2026-07-01) | "- **Physics rule:** Per-game behavioral differences must use the smallest accurate owner: the current `PhysicsFeatureSet` bridge for game-wide shared runtime gates until typed `GameRules` lands in this refactor, or an existing provider/profile/registry for data, art, zone-local, or object-family behavior. Raw game-name branches in shared runtime code are prohibited, and new broad `PhysicsFeatureSet` runtime users should be avoided. See `docs/architecture/per-game-rule-placement.md` before adding a new per-game gate." | NO (EC2 fails) | NO | NA |
| R94 | 266fcc0 (2026-07-02) | "Keep new level-load, render, water, checkpoint, dirty-region, and act-transition logic in the relevant collaborator rather than growing `LevelManager` again." | NO (EC2 fails) | YES | NA |
| R95 | b20f839 (2026-07-12) | "When a task needs a ROM, search the project root for `.gen` files and use the filename that is actually present; identify the appropriate game sensibly from the filename and, when necessary, verify it with the expected hash. Do not assume a fixed filename or rename, copy, delete, or create a symlink for a ROM merely to satisfy an example command." | NO (EC2 fails) | NO | NA |
| R96 | 7bc3c71 (2026-07-24) | "**Accuracy is the point.** The engine must replicate original physics pixel-for-pixel. The disassembly is the source of truth — verify against it rather than tuning values until a test goes green." | NO (EC2 fails) | YES | NA |
| R97 | 7bc3c71 (2026-07-24) | "Skills carry the step-by-step procedures — reach for them rather than reconstructing a workflow. Sources live in `.agents/skills/` (mirrored in `.claude/skills/`)." | YES (both hold) | YES | NA |
| R98 | 7bc3c71 (2026-07-24) | "Write code that reads like the code around it — match its comment density, naming, and idiom." | NO (EC2 fails) | NO | NA |
| R99 | 2ae8342 (2026-07-24) | "- **Build on JDK 21** — what CI and the release workflow use. Surefire forks inherit   *Maven's* JVM, not the `java` on `PATH`, so `mvn -v` is the check that matters; if it   reports anything but 21, `export JAVA_HOME=/path/to/jdk-21` first. A newer JDK makes the   suite report hundreds of phantom failures (Mockito stubbing errors leaking across   classes, ROM fixtures failing to load) that look like real regressions but aren't. The   build fails fast at `validate` if the JVM is wrong." | NO (EC2 fails) | YES | NA |
| R100 | 5313355 (2026-07-25) | "- Never commit an uncompressed trace payload (`physics*.csv`, `aux_state*.jsonl`) under   `src/test/resources/traces/` — they exceed GitHub's per-file limit. Enforced by   `TestTraceFixtureCompressionGuard`." | NO (EC1 fails) | YES | NA |
| R101 | c77fa10 (2026-07-26) | "- **Architecture artifact placement.** Designs, specifications, implementation plans,   research notes, validation reports, and similar agent-generated engineering artifacts   live under the matching `docs/architecture/` subdirectory described in   [docs/architecture/README.md](docs/architecture/README.md). These repository paths   override skill defaults. Never create `docs/superpowers` or recreate the top-level   `docs/plans` directory. Before finishing, stage every relevant artifact created for the   task; do not leave designs or plans untracked." | NO (EC2 fails) | NO | NA |
| R102 | 5c0f547 (2026-07-27) | "4. **Trace data is comparison-only by default.** Engine gameplay state must never be    hydrated or synced from a trace in committed test code. The sole exception is the    dedicated hardware-timing input contract documented in    [docs/architecture/designs/2026-07-27-cross-game-hardware-timing-trace-contract.md](docs/architecture/designs/2026-07-27-cross-game-hardware-timing-trace-contract.md):    it may release only the readiness of a matching, prepared, production-submitted    ROM-backed hardware job after kind, ordinal, stable submission fingerprint, and service    boundary all match. It must not use physics/aux comparison data, carry gameplay values,    call gameplay owners, or create work the engine did not submit. Guard tests must keep    this exception confined to the timing port." | NO (EC2 fails) | YES | NA |
| R103 | 08ad9c5 (2026-08-02) | "**Object clocks.** `ObjectInstance.update(int vIntRunCount, ...)` receives the object-visible ROM `V_int_run_count`, stored by `ObjectManager` as `vblaCounter`. It is not the manager's executed-frame counter or the ROM `Level_frame_counter`; lag frames can de-phase those clocks. When porting a frame gate, name and read the clock the disassembly actually uses instead of treating the update parameter as a generic frame number." | NO (EC2 fails) | YES | NA |
| R104 | 81c3e86 (2026-08-03) | "V5 is the sole live    trace contract: `trace_schema: 5` owns metadata, rows, timing, and run manifests.    `recorder` and `recorder_version` are opaque provenance only;    `lua_script_version` was removed, not renamed, and no provenance field selects    replay behaviour." | NO (EC1 fails) | NO | NA |
| R105 | efce689 (2026-08-07) | "**Always model the `FixBugs = 0` path**, including when it is plainly a bug: the un-fixed path is the accurate one, and taking the fixed branch will desync a trace that compares the affected field." | NO (EC2 fails) | YES | NA |
| R106 | efce689 (2026-08-07) | "When you port code near one of these conditionals, **say so in a comment** — name the flag, state which branch the engine takes and why, and describe what the fixed branch would do." | YES (both hold) | NO | NA |
| R107 | ab60e40 (2026-08-14) | "Agent-owned captures, diagnostic output, downloads, reports, and other durable task artifacts belong in a helper-created directory under `$OGGF_SCRATCH_ROOT/openggf/tasks`, never in `/tmp`. Create one with `tools/agent-scratch new <label>` (or discover the parent with `tools/agent-scratch path tasks`) and pass the printed task path to the producing tool. `/tmp` remains for short-lived operating-system files only. Before a large capture, run `tools/agent-scratch status` to check capacity. Task output is retained for a limited time: use `tools/agent-scratch keep <task-path> --until YYYY-MM-DD` for a bounded extension, or move material that must outlive retention into a normal archive outside the managed root." | NO (EC2 fails) | YES | YES |
| R108 | 4ed6ff4 (2026-08-16) | ""Which half" is   not one question; cite the routine that owns the question you are asking." | YES (both hold) | YES | NA |
| R109 | 69d26cf (2026-08-20) | "| [docs/agent-workflow/briefing-trace-rounds.md](docs/agent-workflow/briefing-trace-rounds.md) | Accumulated trace-round rules, indexed: how to brief a round, the evidence rules, and the **measurement-hazard table** — read that before reporting any suite number, because every hazard in it produces output indistinguishable from a real result |" | YES (both hold) | YES | NA |
| R110 | b39f4ad (2026-08-23) | "The coordinator owns temporary/output paths and prints the session manifest at the start and end of each run; raw Maven lifecycle commands are non-certifying." | NO (EC2 fails) | YES | YES |
| R111 | 16fda38 (2026-08-23) | "For release evidence, run both the ordinary suite and the separate `-Pguards` session; the structural guards are intentionally excluded from the long reused ordinary fork so whole-production graph imports receive a fresh JVM." | YES (both hold) | YES | NA |
| R112 | 16fda38 (2026-08-23) | "The wrapper's `OPENGGF_TEST_RUN_START` and `OPENGGF_TEST_RUN_END` markers, plus the referenced manifest, are part of the evidence. Report the run ID and manifest path; if those markers are absent, the result is non-certifying." | NO (EC2 fails) | YES | NA |
| R113 | 61be15c (2026-08-24) | "- **Release notes:** put concise, user-facing entries for release-worthy 0.6   features, fixes, and performance work in `CHANGELOG.0.6.md`. Do not add new   0.6 release prose only to the root index. Historical   `CHANGELOG.0.x.md` files are immutable except for factual corrections." | NO (EC2 fails) | NO | NA |
| R114 | 61be15c (2026-08-24) | "- **README release section:** update `README.md` when the current release   summary, release status, supported-scope statement, or release links change.   Keep the rest of the README as the stable user and contributor guide; do not   replace it with a release ledger." | YES (both hold) | NO | NA |
| R115 | 61be15c (2026-08-24) | "- **Public release copy:** update   `docs/changelog/v0.6-release-summary.md` when website/GitHub messaging,   validation results, or release blockers change. Update the detailed   `docs/changelog/v0.6-prerelease-detailed.md` ledger for substantial 0.6   investigations, workstreams, and gate decisions." | YES (both hold) | NO | NA |
| R116 | 61be15c (2026-08-24) | "The active release is 0.6. Use this map before staging a change. The detailed trailer rules and exceptions remain authoritative in [docs/agent-workflow/documentation-obligation-checklist.md](docs/agent-workflow/documentation-obligation-checklist.md) and `.githooks/validate-policy.sh` / `.githooks/validate-policy.ps1`." | NO (EC2 fails) | NO | NA |
| R117 | f4b4fbe (2026-08-25) | "Agent runs must keep this default; do not pass `--verbose`, pipe through `tee`, or print the complete log back into context. Diagnose with targeted `rg` searches and bounded `tail`/`sed` reads against the reported log." | YES (both hold) | NO | NA |
| R118 | 750e1d9 (2026-08-26) | "After `tools/agent-scratch` changes, run `tools/agent-scratch install` and `agent-scratch verify`. A configured managed root must verify and return a valid `agent-scratch reserve-test-session --json` allocation in the `MANAGED_CODEX_TEST_SESSIONS` tier; missing, stale, malformed, unsafe, timed-out, or failed managed allocation is a startup error and never project-falls back." | NO (EC2 fails) | YES | NA |
| R119 | 750e1d9 (2026-08-26) | "Before Maven starts, every storage tier must have usable bytes of at least `max(20 GiB, 5% of filesystem capacity)` and pass a live contained inode probe. `OPENGGF_TEST_MIN_FREE_BYTES` may only be an unsigned decimal that raises this floor; blank, whitespace-only, malformed, or lower values fail startup. Capacity and live inode availability are measured again at finalisation." | NO (EC2 fails) | YES | NA |
| R120 | 750e1d9 (2026-08-26) | "Use `--retain-ephemeral` (PowerShell `-RetainEphemeral`) to retain the two reproducible trees for diagnosis without changing expiry." | NO (EC2 fails) | YES | NA |
| R121 | 572a5cc (2026-08-27) | "OpenGGF uses Maven directly. Build and test output belongs below the current worktree's `target/` directory. Do not redirect Maven build/report roots to a shared or durable session directory. Parallel agents still use separate worktrees; repeated runs in one worktree reuse its target tree." | NO (EC2 fails) | NO | NA |
| R122 | 572a5cc (2026-08-27) | "Maven-owned output stays below the current worktree's `target/` directory. Put durable captures or research outputs in an explicit task/archive directory outside the repository, and keep `/tmp` for short-lived operating-system files only. Do not invent a shared Maven output root or copy another worktree's build tree." | NO (EC2 fails) | NO | NA |
| R123 | 671b345 (2026-08-28) | "Alongside faithful emulation of behaviour it aspires to provide modern tooling — an in-engine level editor and an open framework for modding — but neither exists yet beyond an experimental editor overlay; do not describe them as shipped features." | NO (EC1 fails) | YES | NA |
| R124 | 671b345 (2026-08-28) | "**pass absolute ROM paths**, especially from a worktree, because a relative path like `s3k.gen` resolves against the worktree and quietly skips every ROM-gated class. Check the skip count against the expected total before trusting a result." | NO (EC2 fails) | YES | NA |
| R125 | 67ab165 (2026-08-28) | "Disassemblies live under `docs/s1disasm/`, `docs/s2disasm/`, and `docs/skdisasm/` as Git submodules pinned to the canonical Sonic Retro repositories. Clone with `--recurse-submodules` or run `git submodule update --init` after checkout." | NO (EC2 fails) | NO | YES |
| R126 | 36c9fae (2026-08-29) | "optional development references pinned to the canonical Sonic Retro repositories. Builds, tests, and runtime do not require them. Contributors doing disassembly-backed parity research can opt in with `git submodule update --init`." | NO (EC2 fails) | YES | NA |
| R127 | 4667f2c (2026-08-30) | "For trace work, run `git submodule update --init --recursive tools/tracechaser`, then follow TraceChaser's own capture guide. OpenGGF keeps only 0.6 compatibility forwarders at selected old command paths; new guidance must use `tools/tracechaser/...`." | NO (EC2 fails) | YES | NA |
| R128 | 54be207 (2026-08-30) | "- **Lua 5.4 runs the TraceChaser forwarder guard.** Set `LUA_BIN` when the executable is   not named `lua`; CI pins it to `lua5.4` and verifies the version before Maven." | NO (EC2 fails) | YES | NA |
| R129 | ab8a76b (2026-09-05) | "Carry authorized work through verification and the user's delivery flow." | YES (both hold) | NO | NA |
| R130 | ab8a76b (2026-09-05) | "Routine implementation choices do not need a planning ceremony or another approval. User instructions override skill workflow defaults." | NO (EC2 fails) | NO | NA |
| R131 | ab8a76b (2026-09-05) | "- Read [implementation pitfalls](docs/architecture/implementation-pitfalls.md)   for collision, tiles, headless setup, rewind, and audio source references." | YES (both hold) | NO | NA |
| R132 | ab8a76b (2026-09-05) | "Never switch the main workspace branch." | NO (EC1 fails) | NO | NA |
| R133 | ab8a76b (2026-09-05) | "Preserve unrelated changes, including dirty submodules." | NO (EC2 fails) | NO | NA |
| R134 | d60e9b1 (2026-09-07) | "- `-Psmoke` is the default suite minus the `slow-suite`-tagged oracle sweeps.   It is the branch-push gate in CI, not release evidence; the full suite runs   on pull requests, the nightly schedule, and release validation." | NO (EC1 fails) | YES | YES (cost alone) |
| R135 | 4dc73a8 (2026-09-07) | "Nothing runs the full suite unattended, so run it locally before delivery." | YES (both hold) | YES | YES (cost alone) |
| R136 | 6ecd859 (2026-09-07) | "`smoke` does not select the structural guards, so run   both the full suite and `-Pguards` locally before delivery -- a red guard on   develop will not surface on its own." | YES (both hold) | YES | NA |
| R137 | e9101b6 (2026-09-07) | "A merge into `develop` touches the README release section only when it adds or changes a version theme; most merges leave it alone, and no hook requires it." | NO (EC2 fails) | NO | NA |
| R138 | 37aeb6b (2026-09-11) | "The workflow creates the POM-derived version tag at the pushed commit and rejects an existing tag, so do not tag first or reuse a released version for a new release." | NO (EC1 fails) | YES | NA |
| R139 | 37aeb6b (2026-09-11) | "Read [release publishing](docs/project/release-publishing.md) and use the `release-publishing` skill for publication or a skipped release job." | YES (both hold) | NO | NA |
| R140 | 37aeb6b (2026-09-11) | "Confirm the release and downloads before reporting that it shipped." | NO (EC2 fails) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: not stated | 37e0d45 (2026-01-21) | acting: held by the agent | Promise (+ explanation) | Not stated (inferred) | Relationship | Partly | — |
| E2: The commit reports stale package paths, a non-existent Objec | e483cb2 (2026-03-25) | acting: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E3: not stated | 8981f0f (2026-04-09) | acting: held by the agent (held by the agent (unconditional centre-coordinate use) → held by the agent (conditional: centre APIs by default with explicit exceptions)) | Gate removed or narrowed (+ scope limit) | Not stated (inferred) | Relationship | Partly | — |
| E4: The runtime-framework documentation falsely claimed zone con | 700891f (2026-04-14) | acting: held by the agent | Tempering (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E5: not stated | 60fb06e (2026-04-17) | checking: held by the agent | Promise (+ explanation) | Not stated (inferred) | Relationship | Partly | — |
| E6: The maintainer says the agent seriously tried to retrieve ar | fcb59a9 (2026-04-19) | acting: kept by the human | Scope limit | Integrity (agent) | Relationship | Yes in the commit message | — |
| E7: A CNZ trace divergence exposed that the shared SolidContacts | 7036a31 (2026-04-30) | acting: held by the agent | Explanation | Competence (project code) | Project | Yes in the commit message | — |
| E8: An audit by six research agents found 26 inaccuracies across | c8a5a10 (2026-05-09) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E9: A documentation gap audit found 40 missing changelog entries | c2d210d (2026-05-30) | acting: gated (automatic: commit-msg hook and CI changelog justification) | Verification gate | Competence (instructions) | Relationship | Yes in the commit message | — |
| E10: The previous manual-only hook setup was the main reason the  | e9cdf14 (2026-05-30) | acting: gated (automatic: Maven-installed commit-policy hooks) | Verification gate | Competence (tool) | Project | Yes in the commit message | — |
| E11: The S&K-only guidance was too absolute: some objects genuine | 46a7621 (2026-06-03) | acting: held by the agent (kept by the human → held by the agent (conditional: no S&K equivalent exists and the fallback is verified)) | Gate removed or narrowed (+ scope limit) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E12: A backward rewind seek left the unregistered level-trigger a | c84e0bf (2026-07-03) | acting: gated (automatic: TestStaticStateRewindCoverageGuard) | Verification gate (+ explanation) | Competence (project code) | Project | Yes in the commit message | — |
| E13: Running Maven on a newer JDK produced hundreds of phantom te | 2ae8342 (2026-07-24) | checking: gated (automatic: Maven validate-phase JDK check) | Verification gate (+ explanation) | Competence (tool) | Project | Yes in the commit message | — |
| E14: Uncompressed trace payloads had breached GitHub's file-size  | 5313355 (2026-07-25) | acting: gated (automatic: TestTraceFixtureCompressionGuard) | Verification gate | Competence (project code) | Project | Yes in the commit message | — |
| E15: The narrower S3K-only reading of hard rule 4 caused a correc | a0379da (2026-07-31) | acting: held by the agent | Explanation (+ scope limit) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E16: Rule 3 did not explain its purpose, so a constant fitted to  | d3a6852 (2026-08-06) | checking: held by the agent | Tempering (+ verification gate) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E17: The commit identifies an existing contradiction: SwScrlHtz.j | efce689 (2026-08-07) | acting: held by the agent | Promise (+ explanation) | Competence (near-miss) | Project | Yes in the commit message | — |
| E18: An audit of the maintainer's own scope gate found the docume | 4ed6ff4 (2026-08-16) | checking: held by the agent | Verification gate (+ explanation) | Competence (near-miss) | Relationship | Yes in the commit message | — |
| E19: Rule 4 omitted the per-row scheduling admission that the con | 8b56996 (2026-08-20) | acting: held by the agent | Explanation (+ scope limit) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E20: The accumulated trace-round rules had no reader outside thei | 69d26cf (2026-08-20) | checking: held by the agent | Verification gate | Competence (instructions) | Relationship | Yes in the commit message | — |
| E21: Three documentation sources disagreed about admitted hardwar | 3baf68e (2026-08-20) | checking: held by the agent | Tempering (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E22: A wording defect introduced earlier that day glued the whole | 4e1c7e4 (2026-08-20) | acting: held by the agent | Scope limit (+ explanation) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E23: not stated | 16fda38 (2026-08-23) | checking: gated (automatic: isolated test-session wrapper) | Verification gate | Not stated (inferred) | Relationship | Title only | — |
| E24: not stated | f4b4fbe (2026-08-25) | acting: held by the agent | Scope limit | Not stated (inferred) | Relationship | Title only | — |
| E25: not stated | 572a5cc (2026-08-27) | checking: held by the agent (gated (automatic: certifying test-session wrapper) → held by the agent) | Gate removed or narrowed | Not stated (inferred) | Relationship | No | — |
| E26: not stated | 671b345 (2026-08-28) | checking: held by the agent | Tempering (+ verification gate) | Not stated (inferred) | Relationship | Partly | — |
| E27: Every develop merge ran a 26-minute suite plus a 9-minute gu | d60e9b1 (2026-09-07) | checking: gated (automatic: bounded branch-push smoke suite) (gated (automatic: full suite and guards on every develop merge) → gated (automatic: smoke on branch pushes; full suite off the push path)) | Gate removed or narrowed (+ verification gate) | Cost of the check (tool) | Project | Yes in the commit message | — |
| E28: The nightly schedule was removed to trade the unattended net | 4dc73a8 (2026-09-07) | checking: held by the agent (gated (automatic: nightly full suite) → held by the agent) | Gate removed or narrowed | Cost of the check (tool) | Project | Yes in the commit message | — |
| E29: Nine minutes of structural guards on every develop merge pro | 6ecd859 (2026-09-07) | checking: held by the agent (gated (automatic: structural guards on develop pushes) → held by the agent) | Gate removed or narrowed (+ verification gate) | Cost of the check (tool) | Project | Yes in the commit message | — |
| E30: The merge hook and CI required a README change on every non- | e9101b6 (2026-09-07) | acting: held by the agent (gated (automatic: merge hook and CI README check) → held by the agent (review judgement)) | Gate removed or narrowed | Cost of the check (tool) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | e483cb2 (2026-03-25) | 32 | 289 |
| R2 | Revision | 442ee98 (2025-11-28) | 4 | 172 |
| R3 | Reversion | 7329c59 (2026-01-15) | 10 | 52 |
| R4 | Revision | bce91cc (2025-12-10) | 3 | 13 |
| R5 | None (censored) | 37aeb6b (2026-09-11) | 141 | 288 |
| R6 | Revision | 5addb8e (2026-02-18) | 21 | 83 |
| R7 | Reversion | ab8a76b (2026-09-05) | 135 | 282 |
| R8 | Revision | c8a5a10 (2026-05-09) | 63 | 150 |
| R9 | Revision | be922e4 (2026-01-13) | 1 | 0 |
| R10 | Revision | c8828b5 (2026-01-13) | 1 | 0 |
| R11 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R12 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R13 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R14 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R15 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R16 | Reversion | 5addb8e (2026-02-18) | 12 | 34 |
| R17 | Revision | 8bce470 (2026-02-06) | 6 | 19 |
| R18 | Revision | b39521f (2026-01-22) | 3 | 4 |
| R19 | Revision | 4bc3fac (2026-05-26) | 64 | 125 |
| R20 | Reversion | 8981f0f (2026-04-09) | 20 | 78 |
| R21 | Revision | e483cb2 (2026-03-25) | 17 | 62 |
| R22 | Revision | 1496f5d (2026-02-08) | 2 | 4 |
| R23 | Revision | a1c96d0 (2026-07-05) | 76 | 147 |
| R24 | Relocated | 4bc3fac (2026-05-26) | 58 | 107 |
| R25 | Relocated | 4bc3fac (2026-05-26) | 58 | 107 |
| R26 | Relocated | 4bc3fac (2026-05-26) | 58 | 107 |
| R27 | Revision | e483cb2 (2026-03-25) | 13 | 45 |
| R28 | Relocated | 7bc3c71 (2026-07-24) | 76 | 156 |
| R29 | Relocated | 7bc3c71 (2026-07-24) | 76 | 156 |
| R30 | Relocated | 7bc3c71 (2026-07-24) | 76 | 156 |
| R31 | None (censored) | 37aeb6b (2026-09-11) | 121 | 205 |
| R32 | Revision | 52a464f (2026-05-13) | 47 | 84 |
| R33 | Revision | 52a464f (2026-05-13) | 47 | 84 |
| R34 | Reversion | 52a464f (2026-05-13) | 47 | 84 |
| R35 | Reversion | 7d87164 (2026-04-14) | 20 | 55 |
| R36 | Revision | 52a464f (2026-05-13) | 47 | 84 |
| R37 | None (censored) | 37aeb6b (2026-09-11) | 114 | 193 |
| R38 | None (censored) | 37aeb6b (2026-09-11) | 113 | 181 |
| R39 | Revision | 4bc3fac (2026-05-26) | 46 | 67 |
| R40 | Reversion | 4bc3fac (2026-05-26) | 46 | 67 |
| R41 | Relocated | ab8a76b (2026-09-05) | 105 | 164 |
| R42 | None (censored) | 37aeb6b (2026-09-11) | 111 | 170 |
| R43 | Revision | 7acef90 (2026-05-21) | 42 | 57 |
| R44 | Revision | c373c8c (2026-05-22) | 41 | 43 |
| R45 | Revision | 52a464f (2026-05-13) | 31 | 29 |
| R46 | Revision | 700891f (2026-04-14) | 2 | 0 |
| R47 | Reversion | 4bc3fac (2026-05-26) | 38 | 42 |
| R48 | Revision | 52a464f (2026-05-13) | 27 | 29 |
| R49 | Revision | 22912da (2026-04-16) | 2 | 1 |
| R50 | Reversion | ab8a76b (2026-09-05) | 88 | 141 |
| R51 | Revision | e9cdf14 (2026-05-30) | 29 | 42 |
| R52 | Reversion | ad7cab3 (2026-06-07) | 32 | 50 |
| R53 | Reversion | ab8a76b (2026-09-05) | 86 | 140 |
| R54 | None (censored) | 37aeb6b (2026-09-11) | 92 | 146 |
| R55 | Revision | c2d210d (2026-05-30) | 28 | 42 |
| R56 | Revision | 61be15c (2026-08-24) | 71 | 128 |
| R57 | Revision | 61be15c (2026-08-24) | 71 | 128 |
| R58 | Revision | 61be15c (2026-08-24) | 71 | 128 |
| R59 | Revision | 61be15c (2026-08-24) | 71 | 128 |
| R60 | Revision | 61be15c (2026-08-24) | 71 | 128 |
| R61 | Reversion | e9101b6 (2026-09-07) | 91 | 142 |
| R62 | Reversion | 4bc3fac (2026-05-26) | 26 | 38 |
| R63 | None (censored) | 37aeb6b (2026-09-11) | 92 | 146 |
| R64 | None (censored) | 37aeb6b (2026-09-11) | 88 | 145 |
| R65 | Reversion | 90d817c (2026-07-01) | 31 | 72 |
| R66 | None (censored) | 37aeb6b (2026-09-11) | 82 | 138 |
| R67 | Reversion | 5c0f547 (2026-07-27) | 42 | 92 |
| R68 | Revision | fdefb58 (2026-05-05) | 1 | 1 |
| R69 | Relocated | 7bc3c71 (2026-07-24) | 32 | 78 |
| R70 | Revision | bcbc1e8 (2026-07-26) | 31 | 70 |
| R71 | None (censored) | 37aeb6b (2026-09-11) | 71 | 114 |
| R72 | Relocated | 7bc3c71 (2026-07-24) | 25 | 65 |
| R73 | Relocated | 7bc3c71 (2026-07-24) | 25 | 65 |
| R74 | Relocated | 7bc3c71 (2026-07-24) | 25 | 65 |
| R75 | Relocated | 7bc3c71 (2026-07-24) | 25 | 65 |
| R76 | Reversion | 4bc3fac (2026-05-26) | 4 | 6 |
| R77 | None (censored) | 37aeb6b (2026-09-11) | 68 | 112 |
| R78 | Revision | d3a6852 (2026-08-06) | 35 | 72 |
| R79 | Reversion | 46a7621 (2026-06-03) | 5 | 8 |
| R80 | Relocated | 7bc3c71 (2026-07-24) | 21 | 59 |
| R81 | Reversion | 7bc3c71 (2026-07-24) | 21 | 59 |
| R82 | Revision | 4ed6ff4 (2026-08-16) | 38 | 82 |
| R83 | Revision | ad7cab3 (2026-06-07) | 5 | 12 |
| R84 | Revision | 61be15c (2026-08-24) | 43 | 86 |
| R85 | Relocated | 7bc3c71 (2026-07-24) | 19 | 55 |
| R86 | Relocated | 7bc3c71 (2026-07-24) | 19 | 55 |
| R87 | None (censored) | 37aeb6b (2026-09-11) | 64 | 104 |
| R88 | Relocated | ab8a76b (2026-09-05) | 58 | 98 |
| R89 | Relocated | 7bc3c71 (2026-07-24) | 17 | 52 |
| R90 | Revision | 4ed6ff4 (2026-08-16) | 33 | 74 |
| R91 | None (censored) | 37aeb6b (2026-09-11) | 60 | 96 |
| R92 | Revision | c84e0bf (2026-07-03) | 8 | 16 |
| R93 | Revision | 857adde (2026-07-02) | 1 | 1 |
| R94 | Relocated | 7bc3c71 (2026-07-24) | 5 | 22 |
| R95 | Revision | 2ae8342 (2026-07-24) | 2 | 12 |
| R96 | None (censored) | 37aeb6b (2026-09-11) | 45 | 49 |
| R97 | Revision | ab8a76b (2026-09-05) | 39 | 43 |
| R98 | None (censored) | 37aeb6b (2026-09-11) | 45 | 49 |
| R99 | None (censored) | 37aeb6b (2026-09-11) | 44 | 49 |
| R100 | None (censored) | 37aeb6b (2026-09-11) | 43 | 48 |
| R101 | Revision | bcbc1e8 (2026-07-26) | 1 | 0 |
| R102 | Revision | f0d15c4 (2026-07-27) | 1 | 0 |
| R103 | None (censored) | 37aeb6b (2026-09-11) | 35 | 40 |
| R104 | None (censored) | 37aeb6b (2026-09-11) | 33 | 39 |
| R105 | None (censored) | 37aeb6b (2026-09-11) | 31 | 35 |
| R106 | None (censored) | 37aeb6b (2026-09-11) | 31 | 35 |
| R107 | Revision | 98135e1 (2026-08-14) | 1 | 0 |
| R108 | Relocated | ab8a76b (2026-09-05) | 22 | 20 |
| R109 | None (censored) | 37aeb6b (2026-09-11) | 26 | 22 |
| R110 | Revision | 16fda38 (2026-08-23) | 1 | 0 |
| R111 | Reversion | 572a5cc (2026-08-27) | 9 | 4 |
| R112 | Revision | f4b4fbe (2026-08-25) | 2 | 2 |
| R113 | Revision | 88822f3 (2026-09-07) | 16 | 14 |
| R114 | Revision | 88822f3 (2026-09-07) | 16 | 14 |
| R115 | Reversion | ab8a76b (2026-09-05) | 15 | 12 |
| R116 | None (censored) | 37aeb6b (2026-09-11) | 21 | 18 |
| R117 | Reversion | 572a5cc (2026-08-27) | 7 | 2 |
| R118 | Revision | 09b71ea (2026-08-26) | 1 | 0 |
| R119 | Revision | 09b71ea (2026-08-26) | 1 | 0 |
| R120 | Reversion | 572a5cc (2026-08-27) | 6 | 1 |
| R121 | None (censored) | 37aeb6b (2026-09-11) | 13 | 15 |
| R122 | None (censored) | 37aeb6b (2026-09-11) | 13 | 15 |
| R123 | Reversion | ab8a76b (2026-09-05) | 6 | 8 |
| R124 | None (censored) | 37aeb6b (2026-09-11) | 12 | 14 |
| R125 | Reversion | 36c9fae (2026-08-29) | 1 | 1 |
| R126 | None (censored) | 37aeb6b (2026-09-11) | 10 | 13 |
| R127 | None (censored) | 37aeb6b (2026-09-11) | 8 | 12 |
| R128 | None (censored) | 37aeb6b (2026-09-11) | 7 | 12 |
| R129 | None (censored) | 37aeb6b (2026-09-11) | 6 | 6 |
| R130 | None (censored) | 37aeb6b (2026-09-11) | 6 | 6 |
| R131 | None (censored) | 37aeb6b (2026-09-11) | 6 | 6 |
| R132 | None (censored) | 37aeb6b (2026-09-11) | 6 | 6 |
| R133 | None (censored) | 37aeb6b (2026-09-11) | 6 | 6 |
| R134 | Reversion | 4dc73a8 (2026-09-07) | 1 | 0 |
| R135 | Reversion | 6ecd859 (2026-09-07) | 1 | 0 |
| R136 | None (censored) | 37aeb6b (2026-09-11) | 2 | 4 |
| R137 | None (censored) | 37aeb6b (2026-09-11) | 1 | 4 |
| R138 | None (censored) | 37aeb6b (2026-09-11) | 0 | 0 |
| R139 | None (censored) | 37aeb6b (2026-09-11) | 0 | 0 |
| R140 | None (censored) | 37aeb6b (2026-09-11) | 0 | 0 |
