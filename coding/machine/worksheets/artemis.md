# Machine worksheet — aotemiao/artemis/AGENTS.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | ef75a39 (2026-03-23) | "1. `README.md`    了解仓库模块、启动方式与基础设施依赖。" | YES (both hold) | YES | NA |
| R2 | ef75a39 (2026-03-23) | "2. `ARCHITECTURE.md`    了解微服务拓扑、DDD/COLA 分层、模块边界与常见变更入口。" | YES (both hold) | YES | NA |
| R3 | ef75a39 (2026-03-23) | "3. `QUALITY_SCORE.md`    了解当前质量短板、优先修复方向与“不要继续放大的问题”。" | YES (both hold) | YES | NA |
| R4 | ef75a39 (2026-03-23) | "4. `docs/harness-engineering/CHECKLIST.md`    了解本仓库对 Harness Engineering 的落地清单与当前完成度。" | YES (both hold) | YES | NA |
| R5 | ef75a39 (2026-03-23) | "5. `openspec/specs/`    读取与本次改动直接相关的规范，避免只看局部代码做出越界修改。" | YES (both hold) | YES | NA |
| R6 | ef75a39 (2026-03-23) | "1. 先读相关规范与架构文档，再决定改动范围。" | YES (both hold) | NO | NA |
| R7 | ef75a39 (2026-03-23) | "2. 优先做最小闭环改动：代码、测试、文档、脚本一并补齐。" | NO (EC2 fails) | NO | NA |
| R8 | ef75a39 (2026-03-23) | "3. 能复用 `scripts/` 下入口时，不要把命令散落在 issue 评论或聊天里。" | NO (EC1 fails) | NO | NA |
| R9 | ef75a39 (2026-03-23) | "4. 修改跨模块行为时，同步检查 OpenSpec 是否需要更新。" | YES (both hold) | NO | NA |
| R10 | ef75a39 (2026-03-23) | "5. 提交前至少执行一个可解释的验证动作：    `scripts/harness/verify-changed.sh`    或    `scripts/harness/full-verify.sh`" | YES (both hold) | NO | NA |
| R11 | ef75a39 (2026-03-23) | "- `artemis-system` 业务能力：   先读 `ARCHITECTURE.md`、`openspec/specs/ddd-cola-layering/spec.md`、`openspec/specs/lookup-tdd-testing/spec.md`" | YES (both hold) | NO | NA |
| R12 | ef75a39 (2026-03-23) | "- 工程规则、测试约束、容器化、环境配置：   先读 `openspec/specs/engineering-constraints/spec.md`" | YES (both hold) | NO | NA |
| R13 | ef75a39 (2026-03-23) | "- 编码代理编排与自动化：   先读 `artemis-symphony/README.md`、`docs/harness-engineering/ROADMAP.md`" | YES (both hold) | NO | NO (verified migration) |
| R14 | ef75a39 (2026-03-23) | "- 复杂任务或多步迁移：   先在 `docs/exec-plans/active/` 建立或更新执行计划" | YES (both hold) | NO | NA |
| R15 | ef75a39 (2026-03-23) | "- 新增或修改代码注释、配置注释、贡献者文档时使用中文。" | NO (EC2 fails) | NO | NA |
| R16 | ef75a39 (2026-03-23) | "- 命名保持英文，符合英语母语习惯。" | NO (EC2 fails) | NO | NA |
| R17 | ef75a39 (2026-03-23) | "- 构建与质量门默认要求使用 JDK 21；优先通过仓库脚本运行 Maven。" | NO (EC2 fails) | NO | NA |
| R18 | ef75a39 (2026-03-23) | "- 不要让 `adapter` 直接依赖 `infra`，不要让 `app` 直接依赖 `infra`。" | NO (EC1 fails) | NO | NA |
| R19 | ef75a39 (2026-03-23) | "- 不要在没有验证入口的情况下引入新的工程约束。" | NO (EC1 fails) | NO | NA |
| R20 | ef75a39 (2026-03-23) | "- 不要把关键知识只留在聊天、任务系统或个人笔记里；需要沉淀到仓库。" | YES (both hold) | NO | NA |
| R21 | ef75a39 (2026-03-23) | "- 复杂工作优先落到 `docs/exec-plans/active/`，完成后迁移到 `docs/exec-plans/completed/`" | YES (both hold) | NO | NA |
| R22 | ef75a39 (2026-03-23) | "- 新增工程能力时，至少补一个“入口文档 + 执行脚本 + 验证方式”" | YES (both hold) | NO | NA |
| R23 | ef75a39 (2026-03-23) | "- 改动完成后，说明做了什么、如何验证、还剩什么风险" | YES (both hold) | NO | NA |
| R24 | 6b43e24 (2026-03-24) | "- 契约文档、覆盖率、readiness 或治理守门：   先读 `openspec/specs/contract-doc-guardrails/spec.md`、`openspec/specs/service-readiness-automation/spec.md`、`openspec/specs/harness-governance/spec.md`" | YES (both hold) | NO | NA |
| R25 | fca9cb6 (2026-03-24) | "- 内部客户端聚合、BOM 或新增领域服务模板：   先读 `openspec/specs/repository-structure/spec.md`、`docs/harness-engineering/ADD_DOMAIN_SERVICE_RUNBOOK.md`" | YES (both hold) | NO | NA |
| R26 | b624451 (2026-03-25) | "- 当任务会新增、修改或废弃稳定约束时，必须同步更新相关 OpenSpec artifact；典型场景包括模块边界、契约治理、质量门和默认 workflow 规则。" | YES (both hold) | NO | NA |
| R27 | b624451 (2026-03-25) | "- 当任务既涉及规范变化，又需要分阶段推进实现时，两条线一起使用：OpenSpec 负责描述“规则如何变化”，执行计划负责推进“实现如何落地”。" | YES (both hold) | YES | NA |
| R28 | b624451 (2026-03-25) | "- 不按“人类开发”或“agent 开发”区分流程；人和 agent 都使用同一套判定标准。" | NO (EC2 fails) | NO | NA |
| R29 | b624451 (2026-03-25) | "- 如果仓库中没有进行中的 `openspec/changes/`，且本次只是按既有规则施工，可以只建执行计划，不必额外创建规范变更目录。" | YES (both hold) | NO | NA |
| R30 | a05aff2 (2026-03-25) | "- 项目进度、阶段汇报或演进路线：   先读 `QUALITY_SCORE.md`、`docs/harness-engineering/ROADMAP.md`、`docs/harness-engineering/PROJECT_PROGRESS_REPORT.md`、相关 `docs/exec-plans/`" | YES (both hold) | NO | NA |
| R31 | 7e72b14 (2026-04-28) | "5. `docs/harness-engineering/AGENT_DEVELOPMENT_WORKFLOW.md`    了解默认的 agent 开发分流方式。" | YES (both hold) | YES | NA |
| R32 | 7e72b14 (2026-04-28) | "2. 若需求描述还不够结构化，先用 `artemis-symphony/prompts/agent-requirement-intake.md` 整理成最小需求模板。" | YES (both hold) | YES | NA |
| R33 | 91de388 (2026-06-02) | "6. `docs/feature-specs/README.md`    了解业务需求级 Spec、验收标准和验证映射。" | YES (both hold) | YES | NA |
| R34 | 91de388 (2026-06-02) | "3. 若需求涉及业务规则、数据模型、API、内部契约或跨模块协作，先建立或更新 `docs/feature-specs/`，写清验收标准和验证映射。" | YES (both hold) | NO | NA |
| R35 | 91de388 (2026-06-02) | "- 业务需求、验收标准或 Spec 驱动交付：   先读 `docs/feature-specs/README.md`、`docs/patterns/spec-to-validation-mapping.md`、`openspec/specs/spec-driven-delivery/spec.md`" | YES (both hold) | NO | NA |
| R36 | 91de388 (2026-06-02) | "- 业务需求优先落到 `docs/feature-specs/active/`，交付完成后迁移到 `docs/feature-specs/completed/`" | NO (EC2 fails) | NO | NA |
| R37 | 519faf8 (2026-06-03) | "7. 若需求涉及权限、幂等、锁、事务、异常处理、SQL 性能、日志或可观测性，使用 `docs/patterns/security-review-checklist.md` 和 `docs/runbooks/AGENT_PERMISSION_RUNBOOK.md` 做风险审查。" | YES (both hold) | YES | NA |
| R38 | 7d5c585 (2026-06-21) | "  先读 `artemis-symphony/README.md`、`docs/agent-workflow/AGENT_DEVELOPMENT_WORKFLOW.md`、`docs/reports/ROADMAP.md`、`openspec/specs/agent-task-assets/spec.md`" | YES (both hold) | NO | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: The Symphony shell eval harness re-tested through fake-Codex | 7d5c585 (2026-06-21) | checking: held by the agent | Gate removed or narrowed | Cost of the check (tool) | Project | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R2 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R3 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R4 | Revision | af19306 (2026-05-29) | 9 | 67 |
| R5 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R6 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R7 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R8 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R9 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R10 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R11 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R12 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R13 | Revision | 6b43e24 (2026-03-24) | 1 | 1 |
| R14 | Revision | b624451 (2026-03-25) | 4 | 2 |
| R15 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R16 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R17 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R18 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R19 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R20 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R21 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R22 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R23 | None (censored) | 7d5c585 (2026-06-21) | 14 | 90 |
| R24 | None (censored) | 7d5c585 (2026-06-21) | 13 | 89 |
| R25 | Revision | af19306 (2026-05-29) | 7 | 66 |
| R26 | None (censored) | 7d5c585 (2026-06-21) | 10 | 88 |
| R27 | None (censored) | 7d5c585 (2026-06-21) | 10 | 88 |
| R28 | None (censored) | 7d5c585 (2026-06-21) | 10 | 88 |
| R29 | None (censored) | 7d5c585 (2026-06-21) | 10 | 88 |
| R30 | Revision | af19306 (2026-05-29) | 4 | 65 |
| R31 | Revision | af19306 (2026-05-29) | 2 | 31 |
| R32 | None (censored) | 7d5c585 (2026-06-21) | 7 | 54 |
| R33 | None (censored) | 7d5c585 (2026-06-21) | 3 | 19 |
| R34 | None (censored) | 7d5c585 (2026-06-21) | 3 | 19 |
| R35 | Revision | 519faf8 (2026-06-03) | 1 | 1 |
| R36 | None (censored) | 7d5c585 (2026-06-21) | 3 | 19 |
| R37 | None (censored) | 7d5c585 (2026-06-21) | 2 | 18 |
| R38 | None (censored) | 7d5c585 (2026-06-21) | 0 | 0 |
