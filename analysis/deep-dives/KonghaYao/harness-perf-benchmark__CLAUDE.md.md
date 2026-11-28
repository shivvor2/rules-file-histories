## 23. KonghaYao/harness-perf-benchmark — `CLAUDE.md` — 26 commits, 2026-09-19 → 2026-09-26

**Metadata.** Corpus rank 23 · 26 commits · 2026-09-19 → 2026-09-26 · triage class M · original top-30 derivation candidate · rules text in Chinese, with English technical identifiers and embedded English model prompts · raw sources used: `history.patch`, `commits.tsv`.

**1. Introduction.** The project is `llm-mock`, a Bun/hono scripted model-API mock used to benchmark coding-agent harnesses' CPU/memory cost and to function-test multi-turn loops, tool calls, and streaming protocols. Author 1 [609004] dominates the history, with later contributions from Author 2 [d5d113] and Author 3 [7a5a88]; `Co-Authored-By` trailers visibly credit deepseek-v4-flash through much of the early history and gpt-6-astra on the CU 2.0 change and revert, but co-authorship trailers do not establish an exact agent-authored share. `CLAUDE.md` serves both as project memory loaded by Claude Code and pi and as the operational standard for sandboxes, scenarios, sampling, scoring, CI, reporting, and verification.

**2. Phase timeline.**

- `3be828c` (2026-09-19) created the file with the mock's purpose, peri/opencode playgrounds, explicit scenario loading, 100 ms process-tree sampling, known limitations, and the standing test/typecheck rule.
- `6bf6945` (2026-09-19) added Claude Code and Codex protocols and playgrounds; it also encoded mock-identity checks, stronger configuration isolation, and explicit harness-environment injection after silent contamination failures.
- `ca1982d` and `f0d0d7e` (2026-09-19) consolidated runs into machine-readable per-run directories, removed the incomparable local debug fallback, and excluded opencode from normal rankings while retaining its code and sandbox.
- `0a38027`, `658add2`, `5a61f8e`, and `22e1035` (2026-09-19) respectively encoded the peri shutdown-wait workaround, evidence-preserving CU measurement, a rapid demotion of CU from standard to Beta, and a project-specific 1:1 CPU/memory weighting with full-batch rerun requirements.
- `513cd15`, `5f7f725`, `808a796`, and `900279c` (2026-09-19 → 2026-09-20) scoped the Codex proxy workaround, added CI/Pages automation, replaced a misleading installer exit-status check with a version check, and made mixed-batch comparisons visible.
- `b3d0e43`, `f479165`, `41b4543`, and `8ad1e09` (2026-09-20) expanded protocol and harness coverage; opencode v2 brought version and resident-service guards, while Hermes and Cline documentation preserved unexplained costs and sampling blind spots rather than presenting false precision.
- `3882651` and `84fd84b` (2026-09-21) adopted CU 2.0 with strict invalid-evidence and representative-run gates, then reverted it later that morning; the revert restored CU 1 and removed those stricter gates without narrating a reason.
- `8a8fea8`, `bc69185`, and `a768862` (2026-09-21 → 2026-09-26) added Kimi Code, ccode, and Grok Build. These late edits propagated version checks, isolation, explicit turn limits, scenario-shape calibration, lower-bound warnings, and the earlier lesson not to inject a dead proxy indiscriminately.

**3. Functional allocation (Endsley & Kaber, 1999).**

- **Monitoring — delegated to tooling, with agent duties gated on evidence.** The agent may run sampling, version checks, tests, and log inspection, but may not treat a green-looking run as valid merely because it completed. After the stale-mock incident, the rule was "对不上直接 `EXIT_SETUP`，绝不拿别人的数据出报告；" (`6bf6945`, 2026-09-19). Completion is likewise gated by "改动后跑 `bun test` + `bun run typecheck`；中文注释与文档。" (`3be828c`, 2026-09-19). CU 2.0 temporarily tightened this allocation by making incomplete evidence unscorable rather than silently converting it into a number (`3882651`, 2026-09-21), but `84fd84b` reverted that regime.
- **Generating — shared and schema-bound.** Generators produce scenarios and chart payloads, while humans specify tool shapes, scenario lengths, and metric definitions. The encoded division is "剧本由生成器现造（仓库里不放剧本文件）：" (`ca1982d`, 2026-09-19). This delegates production of benchmark inputs, not discretion to invent a convenient workload or formula.
- **Selecting — substantive selection retained by humans; mechanical selection delegated.** The agent can apply fixed median/run-selection rules, but metric choice and conclusions remain human decisions. The Beta rule states "所以它现在的定位是**一个可讨论的候选口径**，不是裁决：" (`5a61f8e`, 2026-09-19), and the weighting rule forbids tuning coefficients for a preferred ranking (`22e1035`, 2026-09-19). CU 2.0 briefly delegated representative-run choice to a score-median rule, but the immediate revert makes that a transient rather than enduring allocation.
- **Implementing — delegated under scope and verification gates.** The agent can start mocks and harnesses, adapt protocols, generate artifacts, and update documentation, but explicit scenario selection and sandboxing constrain execution: "脚本文件必须显式指定（`--script` 或 `SCRIPT_PATH`），没有隐式默认路径，避免误加载别的剧本；" (`3be828c`, 2026-09-19). User state is not an implementation resource to sacrifice for convenience: "不要为此删用户的库；" (`3be828c`, 2026-09-19). Tests and typechecking gate the completion claim rather than removing implementation discretion.

**4. Repair strategies (de Visser et al., 2018).**

- **Promise:** Forward-looking prohibitions recur after failures. The strongest is "绝不拿别人的数据出报告" (`6bf6945`, 2026-09-19); later promises prohibit silent zero-filling, coefficient tweaking, mixed-batch presentation, and rank-only claims. These are process commitments, not apologies or interpersonal assurances.
- **Explanation:** Several edits preserve a causal account so future agents do not repeat a superficially plausible fix. For Codex, the encoded explanation is "本机 DNS 污染 → 连接停在 SYN_SENT → 10s 超时。" (`513cd15`, 2026-09-19). Peri's lock-related five-second wait and the peri installer's post-install `BIN_LINK` error receive similar causal treatment (`0a38027`, 2026-09-19; `808a796`, 2026-09-20).
- **Tempering:** The clearest move is the rapid CU demotion: "**Beta：口径还在讨论中，先用来看趋势、别当结论**" (`5a61f8e`, 2026-09-19). Later Cline, Hermes, and ccode sections also mark lower bounds, unexplained fixed costs, and sampling-resolution limits instead of overclaiming precision.
- **Scope restriction:** The rules remove risky domains from discretion: no debug-binary fallback, no shared user configuration, no external-HTTPS-dependent scenario in the Codex proxy sandbox, and no normal ranking for opencode v1. The Codex boundary is explicit: "沙盒不适用于依赖外部 HTTPS 的剧本；历史排名不回填，新排名须重跑完整批次；" (`513cd15`, 2026-09-19).
- **Verification gate:** Identity checks, version checks, current-sampler requirements, full-batch reruns, mixed-batch labels, and tests all require evidence before action or claims. CU 2.0's strictest form was "一律 `score: null` + `invalidReasons`，**绝不当成 0 或 100**。" (`3882651`, 2026-09-21).
- **Gate removal or loosening:** `84fd84b` (2026-09-21) reverted CU 2.0 and restored CU 1, removing the null-on-insufficient-evidence regime and its stricter representative-run rules. The restored CI text again says "静默退到 `ps`（CPU 读数分辨率约 60ms、`child_cpu_pct` 恒为 0，页面上看不出异常），CU 会偏低。" The commit gives no reason beyond the revert itself, so a specific failure triggering this loosening is not shown. Separately, Cline's integration rejects copying the dead-proxy gate after measuring a 4–5× slowdown (`8ad1e09`, 2026-09-20), showing local adaptation rather than universal tightening.

**5. Violation types (Kim et al., 2004).** The narrated violations are predominantly **competence failures in the measurement/development process**: accepting a stale mock, assuming environment assignment reached the child process, mixing incomparable binaries, undercounting short-lived children, choosing misleading borrowed weights, trusting an installer exit code, allowing binary-version shadowing, and comparing workloads with different turn counts. These are errors of ability or understanding, not evidence that an agent knowingly broke a rule. **Integrity violations: none narrated.** The file prospectively guards against integrity-like conduct—silent zero-filling, dropping failed runs, hiding mixed batches, tuning for rank, or reporting a bare rank without caveats—but the history does not say that an agent actually did those things. The reason for the CU 2.0 revert is also not narrated.

**6. Axis and driver.** **M-lean**, with project-driven change primary and relationship-driven calibration secondary. Most edits track protocols, harness adapters, sandbox layouts, metrics, charts, and CI. The relationship-driven strand is nevertheless substantial: repeated silent or plausible-looking measurement failures produce identity checks, limits on discretion, explicit uncertainty labels, and evidence requirements before claims. The file is not R-lean because its promises and prohibitions serve a technical benchmarking process rather than narrating an interpersonal breach or reconciliation.

**7. Repair episodes.**

1. **E1: Silent contamination by stale mocks and configuration**
   - Trigger: `6bf6945` (2026-09-19) narrates an interrupted run leaving an old mock on the port, a new mock failing with `EADDRINUSE`, and the benchmark silently querying the old instance. The same commit narrates user settings overriding the mock endpoint and `process.env` assignments not reaching spawned harnesses.
   - Response: `6bf6945` (2026-09-19) — 接入 Claude Code 与 Codex：Messages / Responses 两种协议适配 + playground
   - Rule text: "对不上直接 `EXIT_SETUP`，绝不拿别人的数据出报告；" and "所有沙盒变量必须走 `RunDeps.harnessEnv`；早期 demo 用 `process.env.X = …`"
   - First-pass coding: verification gate + scope restriction + explanation · competence violation, narrated · project-driven with relationship-driven trust calibration · reason recorded: yes · purpose stated: yes

2. **E2: Debug fallback changes the object being measured**
   - Trigger: `ca1982d` (2026-09-19) explains that a debug build and a release build are not comparable, so falling back to a local debug peri binary silently changes the measured object.
   - Response: `ca1982d` (2026-09-19) — 压测体系整理：一次运行一个目录的产物布局、图表页、去掉 grok、peri 不再回退本地 debug 构建
   - Rule text: "PATH 里没有就直接报错" and "混用等于换了被测对象）；要测别的二进制用 `--peri <path>` 显式指定；"
   - First-pass coding: scope restriction + verification gate + explanation · competence risk, narrated · project-driven · reason recorded: yes · purpose stated: yes

3. **E3: Peri's fixed shutdown wait contaminates end-to-end cost**
   - Trigger: `0a38027` (2026-09-19) traces peri's five-second shutdown wait to the prediction task receiving nonempty text and contending with session shutdown; the wait had distorted duration and CU.
   - Response: `0a38027` (2026-09-19) — 接入 MiniMax Code（mcode）为第七家压测 harness
   - Rule text: "长剧本生成器据此固定带两条收尾条（见上）；要复现旧读数就把尾部那条空白删掉。"
   - First-pass coding: explanation + forward-looking process promise · competence violation, narrated · project-driven · reason recorded: yes · purpose stated: yes

4. **E4: Short-lived child CPU and old artifacts produce false rankings**
   - Trigger: `658add2` (2026-09-19) says the old sampler captured only part of short-lived child work and corrects a ranking annotation produced by that undercount. It also identifies double-counting and missing tail intervals as threats to valid comparison.
   - Response: `658add2` (2026-09-19) — 统一计分写进标准与文档：CLAUDE.md 定为口径、图表页默认先看计分表
   - Rule text: "别再拿老产物出排名" and "跟数据一起走，不许悄悄按 0 处理。"
   - First-pass coding: verification gate + scope restriction + explanation · competence violation, narrated · project-driven with relationship-driven claim calibration · reason recorded: yes · purpose stated: yes

5. **E5: A metric promoted to standard before its choices were settled**
   - Trigger: Shortly after making CU the standard, `5a61f8e` (2026-09-19) says descendant-CPU treatment and duration boundaries were still unresolved; the implementation was validated, but the metric's authority had been overstated.
   - Response: `5a61f8e` (2026-09-19) — 统一计分降级为 Beta：口径还没定稿，先别把它当结论
   - Rule text: "**状态：Beta**（2026-09-19 起试行）。系数是借来的、实现是稳的，但**这套口径本身还没定稿**——"
   - First-pass coding: tempering + scope restriction + explanation · competence/overconfidence failure, narrated · relationship-driven calibration of a project metric · reason recorded: yes · purpose stated: yes

6. **E6: Borrowed CU weights suppress memory and reorder the ranking**
   - Trigger: `22e1035` (2026-09-19) narrates that FC's 0.15 memory coefficient left memory at only 1–8% of the total and changed leaders relative to the project's resource-burden question; an earlier batch was also discarded for load variability.
   - Response: `22e1035` (2026-09-19) — 统一计分改为 CPU 与内存 1:1，重写压测报告（第四批读数）
   - Rule text: "就改 `CU_COEFFICIENTS` 一处、在 `docs/perf-compare.md` 写明理由并重跑整批，" and "**不许在别处另写一套、也不许拿它去凑名次**；"
   - First-pass coding: explanation + verification gate + scope restriction · competence violation, narrated · project-driven with relationship-driven anti-overclaiming · reason recorded: yes · purpose stated: yes

7. **E7: Codex exit timeout inflates duration and CU**
   - Trigger: `513cd15` (2026-09-19) narrates a roughly ten-second exit wait caused by an external plugins request and local DNS/network behavior; disabling plugins alone did not fix it.
   - Response: `513cd15` (2026-09-19) — Codex 退出超时修复落地，重跑第五批（`codex-proxy-fix`）并更新报告与图表页
   - Rule text: "沙盒不适用于依赖外部 HTTPS 的剧本；历史排名不回填，新排名须重跑完整批次；"
   - First-pass coding: explanation + scope restriction + verification gate · competence/environment failure, narrated · project-driven · reason recorded: yes · purpose stated: yes

8. **E8: Installer exit status falsely fails an otherwise successful installation**
   - Trigger: `808a796` (2026-09-20) narrates an upstream installer bug that raises `BIN_LINK: unbound variable` only after the binary and symlink are already installed, causing CI to fail on a PATH-hint message.
   - Response: `808a796` (2026-09-20) — CI 修 peri 安装：不拿安装脚本的退出码当成败
   - Rule text: "自查：脚本真倒在下载/解包上，这一步才会失败；"
   - First-pass coding: verification gate + explanation · competence violation, narrated · project-driven · reason recorded: yes · purpose stated: yes

9. **E9: Visually merged batches imply invalid score comparability**
   - Trigger: `900279c` (2026-09-20) explains that batch-relative scores become meaningless when separately labeled runs are plotted together, while the chart itself does not reveal that mixture.
   - Response: `900279c` (2026-09-20) — 图表页加 Antigravity：它的颜色 / 图标 / 链接三张表补齐，并给混批加告警
   - Rule text: "**一张图不许混批**" and "只看批内排名就显式 `--exclude <id>`。"
   - First-pass coding: verification gate + explanation + scope restriction · competence risk, narrated · project-driven with relationship-driven claim calibration · reason recorded: yes · purpose stated: yes

10. **E10: Version shadowing and a resident service corrupt opencode comparisons**
    - Trigger: `f479165` (2026-09-20) narrates v2 silently shadowing the v1 `opencode` binary and, separately, a resident service making repeated runs cold-then-hot instead of comparable.
    - Response: `f479165` (2026-09-20) — 接入 opencode v2（opencode2）为第八家压测 harness，并让它出现在图表里
    - Rule text: "不是 1.x 就直接报错" and "**`--standalone` 不是可选项**"
    - First-pass coding: verification gate + scope restriction + explanation · competence violation, narrated · project-driven · reason recorded: yes · purpose stated: yes

11. **E11: CU 2.0 attempts to stop incomplete evidence becoming a score**
    - Trigger: Not narrated as a specific incident (inferred). `3882651` (2026-09-21) says it preserves failure and missing-measurement markers; the new rules imply that the prior CU 1 process could still present insufficient evidence, failed subsets, or incompatible runs as usable ranking input.
    - Response: `3882651` (2026-09-21) — feat(perf): 应用 CU 2.0 评分并保留原始资源图
    - Rule text: "**不剔除失败再算成功子集**" and "一律 `score: null` + `invalidReasons`，**绝不当成 0 或 100**。"
    - First-pass coding: verification gate + scope restriction · competence/integrity risk, inferred rather than narrated · project-driven with strong relationship-driven monitoring · reason recorded: partly · purpose stated: yes

12. **E12: A default turn limit silently halves ccode's workload**
    - Trigger: `bc69185` (2026-09-22) narrates that omitting `--max-turns` leaves ccode at its default 50 while CI supplies no explicit turn count; a local 50-turn/100-turn mix produced a normal-looking bar for half the work.
    - Response: `bc69185` (2026-09-22) — 接入 ccode（`ccode-cli`）为第十二家压测 harness，附三次读数
    - Rule text: "没给就传 0（不限）——上游 CI 跑批不带 `--turns`，省掉这个 flag 会让 100 轮剧本只跑 50 轮。"
    - First-pass coding: verification gate + explanation · competence violation, narrated · project-driven · reason recorded: yes · purpose stated: yes

**8. Verdict.** M-lean. Repair episodes: 12 (verification gates, scope restrictions, explanations, tempering, and forward-looking process promises; one subsequent gate-loosening revert discussed outside the episode count).

**9. Self-verification.** Commits cited: 63 citations covering 21 unique hashes / 63 verified against `commits.tsv`; quoted strings: 31 / 31 verified verbatim against `history.patch` (including its commit messages). All 12 episode response commits, dates, and full subjects were also checked against `commits.tsv`. Coverage: the entire 4,178-line `history.patch` was read sequentially in three chunks (lines 1–1634, 1635–3134, and 3135–4178); `commits.tsv` was read in full first. The patch itself is newest-first despite the template's generic oldest-first description; the timeline above restores chronological order. E11 is explicitly inferred rather than narrated, and the reason for the CU 2.0 revert remains unstated.
