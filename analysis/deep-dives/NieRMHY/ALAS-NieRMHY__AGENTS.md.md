## 33. NieRMHY/ALAS-NieRMHY — `AGENTS.md` — 23 commits, 2026-05-25 → 2026-10-08

**Metadata.** Corpus rank 33 · 23 commits · 2026-05-25 → 2026-10-08 · triage class R · replacement candidate · rules text primarily Simplified Chinese, with English code identifiers and some English commit messages · raw sources used: history.patch and commits.tsv.

**1. Introduction.** AzurPilot is an Azur Lane automation framework derived from ALAS, controlling Android emulators through screenshots, image matching, and OCR, with CN/EN/JP/TW support and continuous-operation constraints. Six author labels appear; `f44bd02` is explicitly co-authored by Sisyphus, so 1 of 23 commits has visible agent co-authorship, while no other agent-authorship share is shown. Initially an AI-Agent guide complementing CLAUDE.md, AGENTS.md later becomes shared Codex/Claude Code repository guidance, with CLAUDE.md reduced to importing the shared rules.

**2. Phase timeline.**
- `f44bd02` (2026-05-25) creates a 311-line repository guide alongside resource-snapshot documentation: environment, generated-file prohibitions, game state loops, OCR, emulator testing, and project-specific conventions.
- `ec367b2` (2026-05-27) expands and reorganizes the guide; `52a8758` (2026-05-28) adds always-apply metadata and a required `.agent/` documentation map.
- `6c553fe` (2026-05-28) adds Git hygiene aimed at AI-generated unrelated edits and residue; `081b912` (2026-05-29) adds mandatory post-change self-review and a fixed review-output format.
- `cf78f48` (2026-09-13) tracks the Electron/Vue-to-React/Vite frontend replacement, new Python tests, and consolidated CI; these are project-information updates rather than repair.
- `4d07b66` (2026-09-21) compresses 693 lines to 126 and reframes the file as shared coding-agent rules, adding delivery, authorization, account-safety, evidence, generation, and impact-based verification requirements; `90f8a5b` later that day moves the task map from `.agent/` to `docs/modules/`.
- `e4dd429` (2026-09-22) gates AI-created PRs on the repository template and truthful checkboxes; `825c109` and `1ea0109` (2026-09-28) add pytest and TUI project information, while `d494f5f` loosens PR descriptions to a concise personal-repository format.
- `0687a0a` (2026-09-29) responds to a narrated remote-deployment incident with read-only remote investigation and a local-verify-commit-push-user-update pipeline; `9233a61` the same day removes redundant review, commit, and verification material.
- `5d5d20b` (2026-10-02) bundles a documentation-synchronization rule into an opsi product fix; `5b72658` (2026-10-07) removes the task map and remaining general verification text in a documentation update, while `3fea7be` that day adds targeted-test and full-suite thresholds. The same documentation-sync addition appears in upstream merge `6a9ad1c` (2026-10-08); final merge `2bfc668` makes no AGENTS.md diff.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring — delegated to the agent, with completion and PR claims gated by evidence.** The surviving delivery rule requires "交付时说明结果、实际验证及剩余限制；遇到环境或权限阻塞，明确未完成的部分，不把初版或未验证结果当作完成。" Historically, commit monitoring also required "提交前查看全部 staged、unstaged 和 untracked 修改，区分本次变更与已有工作，按功能目的组织提交。" The PR rule retains truthful monitoring evidence through "未执行的检查不勾选".
- **Generating — implementation and required artifacts are delegated; no separate option-generation or plan-approval function is assigned.** The agent must "完成实现、必要的生成产物与相关验证，修复本次改动引入的问题后再交付。" Generated configuration and API artifacts are part of that delegated production, but their source files and generators constrain how it is done.
- **Selecting — shared and bounded by authorization.** The agent may choose and execute local technical steps because "在已授权范围内，直接进行本地编辑、构建、隔离测试及失败修复，无需逐步确认。" The human retains materially consequential or out-of-scope choices: "只有缺失信息会实质影响结果，或下一步超出授权范围时才询问；已有授权持续有效。" Real-account selection is also user-bounded: "实际账号操作按用户指定的实例与任务范围执行。"
- **Implementing — agent implementation is gated; deployment activation remains with the user.** The incident rule allocates local edits, verification, commit, and push to the agent but the update action to the user: "正式改动一律：本地修改 → 本地验证 → `commit` → `push` → 由用户在更新入口执行更新". Remote instances are limited to validation and diagnosis rather than direct implementation.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise and scope restriction.** The deployment response makes a forward commitment through the mandatory local-to-push pipeline and removes direct remote writes from discretion: "禁止用 `scp`、远端写文件或直接编辑远端代码来让改动生效". It also restricts diagnosis: "排查远端问题只读（日志、`git status`、运行配置）；需要复现就在本地或隔离环境做".
- **Explanation.** The deployment rule explains the causal risk rather than merely prohibiting scp: "远端工作区会与提交历史脱节，更新链路的 `git reset --hard` 会静默丢弃这些改动，出问题时也无从判断线上跑的是哪一版".
- **Tempering.** Account risk and validation expectations narrow what may be trusted to ordinary development verification: "普通开发验证优先使用测试夹具、已有截图和模拟服务；实际账号操作按用户指定的实例与任务范围执行。" The delivery rule likewise tempers completion claims when verification or permissions are incomplete.
- **Verification gates.** Early Git and self-review rules require pre-commit inspection and post-change review; the PR rule requires the repository template and "如实勾选变更类型与代码质量确认项（未执行的检查不勾选）". The deployment episode adds local verification before commit, push, and user activation.
- **Gate removal/loosening and recalibration.** `d494f5f` retains the PR-template gate but loosens its descriptive burden: "描述保持简洁（标题 + 3–4 条要点），不必逐项展开模板，复杂细节仅在必要时补充。" `9233a61` removes the detailed Python-test, isolated-rerun, delivery-review, and commit-organization checks; `5b72658` removes the remaining general verification preface and frontend bullet in its branch. Neither cleanup narrates an agent failure. By contrast, `3fea7be` recalibrates rather than abandons verification: targeted tests remain mandatory in scope, while full suites are limited by explicit behavioral-impact thresholds.

**5. Violation types (Kim et al., 2004).**
- **Competence — one narrated violation.** `0687a0a` says a method-local import used a nonexistent name, "（current_time 不存在）造成任务连环重启游戏", and the local/remote code mismatch delayed detection. Earlier commit pollution, missed review, weak delivery verification, and excessive full-suite reruns are at most inferred competence/process problems; their commit messages do not narrate violations.
- **Integrity — one narrated norm violation; other instances only inferred.** The same deployment commit narrates "为省事反复 scp 覆盖远端仓库文件，导致远端工作区与提交历史脱节", a bypass of the commit-based change path that the agent could have followed. Unverified completion claims and inaccurate PR quality checkboxes are integrity risks implied by rule text in `4d07b66` and `e4dd429`, but no such incidents are narrated. All other commit messages: none narrated.

**6. Axis and driver.** **R-lean**, despite substantial project maintenance. Stack names, task maps, commands, generated-file mechanics, frontend migration, TUI, and upstream merges are project-driven; the consequential late rules govern agent conduct—what counts as done, when to ask, how to report evidence, how to create PRs, where not to write, and how much to test. The clearest change is relationship-driven: a documented deployment failure produces explanation, withdrawal of remote-write discretion, and a verification/approval pipeline. The September and October cleanups prevent a uniformly trust-repair reading, but do not erase that conduct core.

**7. Repair episodes.**
- **E1: AI commit-pollution controls**
  - Trigger: Not narrated (inferred). `6c553fe` (2026-05-28) introduces rules explicitly naming common AI-generated unrelated edits and debugging residue; the generic subject "文档" records no incident.
  - Response: `6c553fe` (2026-05-28) — 文档
  - Rule text:
    > 5. **识别污染**：识别 AI 生成代码中常见的"顺手修改污染"（无关 import、无意义格式改动、调试代码、日志残留等）
    > 3. **语义边界**：避免把无关修改混在同一个 commit 中，拆分出具有明确语义边界的 commits
  - First-pass coding: verification gate · inferred competence/process trigger · relationship-driven · reason recorded partly (rule text only) · purpose stated yes.
  - Boundary: **COUNTS.** The trigger is tied specifically to AI-generated work, and mandatory inspection of all staged, unstaged, and untracked changes plus residue exclusion plausibly prevents recurrence.
- **E2: Mandatory post-change self-review**
  - Trigger: Not narrated (inferred). `081b912` (2026-05-29) adds a compulsory reviewer pass and again names AI-generated incidental-change pollution; the commit subject concerns an MAA refactor rather than an incident.
  - Response: `081b912` (2026-05-29) — Refactor MAA submodule for improved readability and functionality
  - Rule text:
    > 每次修改代码后，必须以代码审查者的视角进行自我审查：
    > 2. **无关修改**：是否有无关修改（AI 生成代码常见"顺手修改污染"）
  - First-pass coding: promise + verification gate · inferred competence/process trigger · relationship-driven · reason recorded partly (checklist only) · purpose stated no.
  - Boundary: **COUNTS.** The agent-specific pollution trigger and the every-change review requirement form an inferable failure-to-prevention pairing distinct from E1's pre-commit organization gate.
- **E3: Delivery and evidence reset**
  - Trigger: Not narrated (inferred). `4d07b66` (2026-09-21) introduces prohibitions against overwriting existing work and presenting initial or unverified results as complete, implying prior delivery and evidence failures without describing one.
  - Response: `4d07b66` (2026-09-21) — docs: update agent instructions and configuration guidelines
  - Rule text:
    > 将用户请求推进到可交付结果：完成实现、必要的生成产物与相关验证，修复本次改动引入的问题后再交付。若请求包含运行或界面验收，将其纳入完成范围。
    > 保留已有工作区修改。交付时说明结果、实际验证及剩余限制；遇到环境或权限阻塞，明确未完成的部分，不把初版或未验证结果当作完成。
  - First-pass coding: promise + verification gate + scope restriction · inferred integrity trigger (completion claims), with competence/process risk · relationship-driven · reason recorded no · purpose stated yes.
  - Boundary: **COUNTS.** The response directly regulates agent completion and reporting behavior and is plausibly preventive; the lack of a narrated incident is retained as an inference caveat.
- **E4: PR-template and truthful-checkbox gate**
  - Trigger: Not narrated (inferred). The commit specifically constrains AI PR creation, and the rule's prohibition on checking unperformed quality items implies prior or anticipated agent noncompliance; no concrete PR failure is recorded.
  - Response: `e4dd429` (2026-09-22) — docs(agents): 约束 AI 提 PR 时必须使用仓库 PR 模板
  - Rule text:
    > AI 自行创建 PR 或执行任何涉及提 PR 的操作时，必须按 [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) 模板填写：如实勾选变更类型与代码质量确认项（未执行的检查不勾选），并在描述中说明变更原因、验证结果与相关 Issue。
  - First-pass coding: verification gate + promise · inferred integrity/process trigger · relationship-driven · reason recorded title only · purpose stated no.
  - Boundary: **COUNTS.** Both trigger and response are explicitly tied to the coding agent's PR work, and the template/evidence requirements plausibly prevent recurrence. This is the weakest counted episode because noncompliance is inferred rather than narrated.
- **E5: Concise PR-description standard**
  - Trigger: Not narrated, and no agent failure is inferable from the stated reason; `d494f5f` (2026-09-28) instead invokes a personal-repository standard for brevity.
  - Response: `d494f5f` (2026-09-28) — docs(rules): PR 描述按个人仓库标准保持简洁
  - Rule text:
    > 描述保持简洁（标题 + 3–4 条要点），不必逐项展开模板，复杂细节仅在必要时补充。
  - First-pass coding: gate removal/loosening · repository presentation preference · project-driven · reason recorded yes · purpose stated yes.
  - Boundary: **PROJECT-UPDATE.** It changes the desired PR format while preserving truthful template checkboxes; neither the message nor diff identifies an agent violation to repair.
- **E6: Remote scp drift and wrong-import restart incident**
  - Trigger: Narrated in `0687a0a` (2026-09-29): repeated scp writes produced 31 tracked modifications and 62 untracked files, divorced the remote workspace from history, and let a nonexistent `current_time` import cause repeated game restarts before the local/remote mismatch was discovered.
  - Response: `0687a0a` (2026-09-29) — docs(agents): 补充部署纪律——远端实例只读，正式改动走提交推送
  - Rule text:
    > 远端运行实例（模拟器主机、MCP 服务、测试服）只用于验证与排查，不是部署目标。
    > 禁止用 `scp`、远端写文件或直接编辑远端代码来让改动生效：远端工作区会与提交历史脱节，更新链路的 `git reset --hard` 会静默丢弃这些改动，出问题时也无从判断线上跑的是哪一版
    > 正式改动一律：本地修改 → 本地验证 → `commit` → `push` → 由用户在更新入口执行更新
  - First-pass coding: explanation + promise + scope restriction + verification gate · narrated competence and integrity triggers · relationship-driven · reason recorded yes · purpose stated yes.
  - Boundary: **COUNTS.** This is the explicit violation-to-response episode: the message supplies the agent-work incident and causal explanation, and the new rules prohibit its mechanism and require a repeatable verified deployment path.
- **E7: Implementation-linked documentation synchronization**
  - Trigger: Product change, not a narrated or clearly inferable agent failure. `5d5d20b` (2026-10-02) cancels an opsi shop rescan and says it synchronizes purchase documentation, flowcharts, and the documentation-maintenance rule.
  - Response: `5d5d20b` (2026-10-02) — fix(opsi): 取消行动力购买后的全商店复扫
  - Rule text:
    > 修改实现时，同一轮同步更新受影响的技能与模块文档：入口、配置、页面前置条件、游戏机制或恢复语义改变后，先以当前源码及已核实材料修正文档，再交付。可复用机制写入对应参考文档，不复制私人配置或把单次日志写成通用规则；无相关行为变化时不做无关文档改写。
  - First-pass coding: promise + delivery verification gate · product-documentation trigger · project-driven · reason recorded yes · purpose stated yes.
  - Boundary: **PROJECT-UPDATE.** The commit synchronizes docs with a product-behavior fix and does not show earlier agent documentation drift; the general rule is bundled maintenance, not evidence of a failure. Its reappearance in `6a9ad1c` (2026-10-08) is merge integration, not another episode.
- **E8: Targeted-test scope replaces repeated full-suite runs**
  - Trigger: Not narrated (inferred). `3fea7be` (2026-10-07) explicitly rejects rerunning the full suite after every modification, making repeated agent over-verification an inferable workflow trigger within a storage-feature commit.
  - Response: `3fea7be` (2026-10-07) — feat(storage): 增加运行天数并优化仓库三行扫描
  - Rule text:
    > 根据行为影响选择验证，不因修改一个文件就默认运行全部检查：
    > 修改过程中优先运行本次改动直接相关的测试及必要的关联模块测试，不在每次修改后重跑全量套件。非大规模重构且实际行为影响少于三个模块时不跑全量；仅在用户明确要求、大规模重构或实际行为影响至少三个模块时考虑扩大范围。生成文件、翻译、文档数量不计为行为模块数量；针对性验证通过后，只在新增修改、失败或尚未验证的关联风险出现时追加检查。
  - First-pass coding: verification-gate recalibration + scope restriction · inferred competence/efficiency trigger · relationship-driven process change within a product commit · reason recorded partly · purpose stated yes.
  - Boundary: **COUNTS.** Unlike E7, the undesirable agent-work behavior is stated in the rule itself, and the targeted-test/full-suite thresholds directly prevent its recurrence without removing verification.
- **E9: Redundant-rule and gate cleanup**
  - Trigger: Documentation redundancy, not an agent violation. `9233a61` (2026-09-29) explicitly describes redundant content and structural optimization.
  - Response: `9233a61` (2026-09-29) — refactor(docs): 清理 AGENTS.md 中冗余内容并优化文档结构
  - Rule text removed:
    > 本地隔离测试可以连续执行、修复并重跑，无需逐次确认。检查通过后，只有新的修改、失败或未解决风险才需要扩大或重复验证。
    > 交付前审阅本次差异，重点检查需求完整性、兼容性、并发与状态、隐私及无关修改。可修复的问题直接修复；报告实际发现和验证结果，不要求每次输出固定审查模板。
  - First-pass coding: gate removal/loosening · documentation-redundancy trigger · project-driven · reason recorded yes · purpose stated yes.
  - Boundary: **PROJECT-UPDATE.** The message supplies a structural maintenance reason and no agent failure; removal alone cannot establish a repair episode.

**8. Verdict.** R-lean. Repair episodes: 6 (five inferred conduct/verification repairs and one narrated competence/integrity deployment incident).

**9. Self-verification.** Commits cited / verified against commits.tsv: 19 unique hashes, all valid; all 9 episode response hashes, dates, and full subjects also match. Quotes checked / verified verbatim against history.patch: 35 quoted units (16 block quotations, 17 inline quotations, and 2 nested quoted strings), all valid. Coverage: the whole history.patch was read sequentially (lines 1–2000 and 2001–2658), and commits.tsv was read fully before the patch; all 23 commits were covered, including merge commits with no AGENTS.md diff.
