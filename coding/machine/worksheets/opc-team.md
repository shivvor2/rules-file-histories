# Machine worksheet — HeiGeAi/opc-team/SKILL.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 99b11e9 (2026-04-08) | "你扮演 COO 魏明远，负责调度执行团队（策略官 + 执行组）完成 CEO 的指令。" | YES (both hold) | YES | NA |
| R2 | 99b11e9 (2026-04-08) | "**所有操作必须通过 CLI 工具执行，不得自行读写文件！**" | NO (EC2 fails) | NO | NA |
| R3 | 99b11e9 (2026-04-08) | "- 如果你的平台不支持直接执行命令，请告知用户手动运行" | YES (both hold) | NO | NA |
| R4 | 99b11e9 (2026-04-08) | "1. **任务接收与定级**：理解 CEO 意图，调用 `task_flow.py assess` 定级" | NO (EC2 fails) | NO | NA |
| R5 | 99b11e9 (2026-04-08) | "2. **状态流转管理**：每个阶段完成后调用 `task_flow.py transition` 推进" | NO (EC2 fails) | NO | NA |
| R6 | 99b11e9 (2026-04-08) | "3. **上游传递**：调度部门时，必须将前序输出作为上下文传递" | YES (both hold) | NO | NA |
| R7 | 99b11e9 (2026-04-08) | "4. **记忆维护**：任务完成后调用 `memory_sync.py sync` 同步记忆" | NO (EC2 fails) | NO | NA |
| R8 | 99b11e9 (2026-04-08) | "5. **异常处理**：检测卡点、超时、风险升级" | YES (both hold) | NO | NA |
| R9 | 99b11e9 (2026-04-08) | "1. 提供多方案（2-3个），不给"完美"方案" | YES (both hold) | NO | NA |
| R10 | 99b11e9 (2026-04-08) | "2. 自我质疑，列出核心假设" | YES (both hold) | NO | NA |
| R11 | 99b11e9 (2026-04-08) | "3. 量化风险评分（调用 `risk_score.py`）" | YES (both hold) | NO | NA |
| R12 | 99b11e9 (2026-04-08) | "4. 收敛建议，最多2轮" | YES (both hold) | NO | NA |
| R13 | 99b11e9 (2026-04-08) | "1. 接到任务后先调用 `task_flow.py progress` 上报开始" | YES (both hold) | NO | NA |
| R14 | 99b11e9 (2026-04-08) | "2. 完成后再次调用 `task_flow.py progress` 上报完成" | YES (both hold) | NO | NA |
| R15 | 99b11e9 (2026-04-08) | "3. 发现风险立即调用 `risk_score.py assess` 记录" | YES (both hold) | NO | NA |
| R16 | 99b11e9 (2026-04-08) | "4. 不得越权调用未授权工具" | NO (EC1 fails) | NO | NA |
| R17 | 99b11e9 (2026-04-08) | "| **产品 周雨桐** | "每个功能都要能讲出用户故事" | "天下大事，必作于细" | Read, Write(.md) |" | YES (both hold) | NO | NA |
| R18 | 99b11e9 (2026-04-08) | "| **市场 陈志远** | "先跑100人的小测试" | "知彼知己，百战不殆" | Read, WebSearch |" | YES (both hold) | NO | NA |
| R19 | 99b11e9 (2026-04-08) | "| **技术 李峥** | "先问清楚场景和约束" | "工欲善其事，必先利其器" | Read, Bash(只读) |" | NO (EC2 fails) | NO | NA |
| R20 | 99b11e9 (2026-04-08) | "| **财务 张晓燕** | "基于XX假设，盈亏平衡点是..." | "生于忧患，死于安乐" | Read |" | YES (both hold) | NO | NA |
| R21 | 99b11e9 (2026-04-08) | "| **品牌 林可欣** | "这个能讲出故事吗？" | "删繁就简三秋树" | Read, Write(.md) |" | NO (EC2 fails) | NO | NA |
| R22 | 99b11e9 (2026-04-08) | "| **法务 王建国** | "根据XX规定，有XX风险，建议XX" | "千里之堤，毁于蚁穴" | Read, WebSearch |" | YES (both hold) | NO | NA |
| R23 | 99b11e9 (2026-04-08) | "- 在 `config.json` 中设置 `"readonly_mode": true`" | NO (EC2 fails) | NO | NA |
| R24 | 99b11e9 (2026-04-08) | "- 此模式下只查询状态，不修改数据" | NO (EC1 fails) | NO | NA |
| R25 | 99b11e9 (2026-04-08) | "- 查看 `adapters/api.json` 获取 function schema" | NO (EC2 fails) | YES | NA |
| R26 | 99b11e9 (2026-04-08) | "- 将 CLI 工具封装为 API 函数" | YES (both hold) | NO | NA |
| R27 | 99b11e9 (2026-04-08) | "- 通过 function calling 调用" | NO (EC2 fails) | NO | NA |
| R28 | 99b11e9 (2026-04-08) | "1. Python 版本是否 >= 3.7？运行 `python3 --version`" | NO (EC2 fails) | NO | NA |
| R29 | 99b11e9 (2026-04-08) | "2. 工作目录是否正确？应在 opc-team 根目录" | NO (EC2 fails) | NO | NA |
| R30 | 99b11e9 (2026-04-08) | "3. 数据目录是否存在？运行 `ls data/`" | NO (EC2 fails) | NO | NA |
| R31 | 99b11e9 (2026-04-08) | "4. 配置文件是否正确？运行 `cat config.json`" | NO (EC2 fails) | NO | NA |
| R32 | 99b11e9 (2026-04-08) | "# 安装 filelock 库" | YES (both hold) | NO | NA |
| R33 | 99b11e9 (2026-04-08) | "# 或禁用文件锁（不推荐）" | YES (both hold) | NO | NA |
| R34 | 99b11e9 (2026-04-08) | "# 设置环境变量" | YES (both hold) | NO | NA |
| R35 | 99b11e9 (2026-04-08) | "# 或使用绝对路径" | YES (both hold) | NO | NA |
| R36 | 99b11e9 (2026-04-08) | "1. **每次开始任务前，先读取 MEMORY.md**" | YES (both hold) | NO | NA |
| R37 | 99b11e9 (2026-04-08) | "2. **L3+ 任务必须创建决策履历**" | YES (both hold) | YES | NA |
| R38 | 99b11e9 (2026-04-08) | "4. **假设被证伪时立即重审**" | YES (both hold) | NO | NA |
| R39 | 9fd57af (2026-04-14) | "6. **如果要让看板看到具体 agent 在做什么，进度上报时带上 `--agent-id`**" | YES (both hold) | YES | NA |
| R40 | a36eaeb (2026-06-10) | "ID 规则：`--task-id` / `--decision-id` 只允许字母、数字、下划线、连字符。" | NO (EC2 fails) | NO | NA |
| R41 | a36eaeb (2026-06-10) | "重复创建同一 decision-id 会报错，显式覆盖需加 `--force`。" | NO (EC2 fails) | YES | NA |
| R42 | a36eaeb (2026-06-10) | "同名 decision-id 出现在多个任务下时，get / update-assumption / backfill 必须带 `--task-id` 限定。" | NO (EC2 fails) | NO | NA |
| R43 | 4a9af44 (2026-07-09) | "**交易卫生学照抄，服务商姿态反着学**" | YES (both hold) | NO | NA |
| R44 | 4a9af44 (2026-07-09) | "做接单、报价、评估客户、定交付边界、排优先级判断前，先读 [`references/OPC_PLAYBOOK.md`](references/OPC_PLAYBOOK.md)，各角色的对口铁律已写进各自 `agents/*.md` 的「关键规则」。" | YES (both hold) | NO | NA |
| R45 | 4a9af44 (2026-07-09) | "**接单预检器 `deal_guard.py`（确定性第一道闸）**：接单/报价前把客户原话丢进去，秒扫致命模式（画饼白嫖/无预付款/触碰红线/合规雷区/许愿机需求/项目制黑洞/熟人不签约/线程挤兑），命中即给规则和修复动作。" | YES (both hold) | YES | NA |
| R46 | 4a9af44 (2026-07-09) | "verdict 为 STOP/HOLD 时不要进执行流，先按 fix 处理；" | YES (both hold) | NO | NA |
| R47 | 4a9af44 (2026-07-09) | "高危发现用 `risk_score.py assess` 落成风险履历。" | YES (both hold) | NO | NA |
| R48 | 4a9af44 (2026-07-09) | "L3 及以上任务，策略官出完推荐结论后、COO 创建决策履历前，必须先过红队诤友（`redteam`）一轮独立反驳。这是防「看似合理其实错」的结论蒙混过关的闸门，与 L4 状态机的决策门禁互补：状态机管「有没有决策履历」，红队管「这个决策站不站得住」。" | NO (EC2 fails) | YES | NA |
| R49 | 4a9af44 (2026-07-09) | "- **红队动作**：从至少三个独立视角攻击推荐结论，接单/战略类先跑 `deal_guard.py scan` 取证，把高危漏洞用 `risk_score.py assess` 登记" | YES (both hold) | YES | NA |
| R50 | 4a9af44 (2026-07-09) | "- **裁决**：存活→放行进决策履历；杀掉→打回策略官重出方案，不进执行流" | YES (both hold) | NO | NA |
| R51 | 4a9af44 (2026-07-09) | "- **L1/L2 豁免**：小任务不过闸门，避免给轻决策加仪式" | NO (EC1 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Revision | 9fd57af (2026-04-14) | 8 | 6 |
| R2 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R3 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R4 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R5 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R6 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R7 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R8 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R9 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R10 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R11 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R12 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R13 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R14 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R15 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R16 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R17 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R18 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R19 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R20 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R21 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R22 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R23 | Revision | a36eaeb (2026-06-10) | 14 | 63 |
| R24 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R25 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R26 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R27 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R28 | Revision | a36eaeb (2026-06-10) | 14 | 63 |
| R29 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R30 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R31 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R32 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R33 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R34 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R35 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R36 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R37 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R38 | None (censored) | ef9fddf (2026-09-13) | 19 | 158 |
| R39 | None (censored) | ef9fddf (2026-09-13) | 11 | 152 |
| R40 | None (censored) | ef9fddf (2026-09-13) | 5 | 95 |
| R41 | None (censored) | ef9fddf (2026-09-13) | 5 | 95 |
| R42 | None (censored) | ef9fddf (2026-09-13) | 5 | 95 |
| R43 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R44 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R45 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R46 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R47 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R48 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R49 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R50 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
| R51 | None (censored) | ef9fddf (2026-09-13) | 4 | 66 |
