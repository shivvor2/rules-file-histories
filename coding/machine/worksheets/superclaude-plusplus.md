# Machine worksheet — excatt/superclaude-plusplus/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | aa09772 (2026-01-28) | "- **ALWAYS respond in Korean (한글)**" | NO (EC2 fails) | NO | NA |
| R2 | aa09772 (2026-01-28) | "- Code comments/variables: English" | NO (EC2 fails) | NO | NA |
| R3 | aa09772 (2026-01-28) | "- Technical terms: English when common (WebSocket, API, etc.)" | NO (EC2 fails) | NO | NA |
| R4 | aa09772 (2026-01-28) | "**Skills are 0-token when idle. Suggest proactively when context matches.**" | YES (both hold) | YES | NA |
| R5 | aa09772 (2026-01-28) | "| 구현 전 | `/confidence-check` | 구현, 만들어, implement |" | YES (both hold) | NO | YES (cost alone) |
| R6 | aa09772 (2026-01-28) | "| 완료 후 | `/verify` | 완료, done, PR |" | YES (both hold) | NO | YES (cost alone) |
| R7 | aa09772 (2026-01-28) | "| 빌드 에러 | `/build-fix` | error TS, Build failed |" | YES (both hold) | NO | NA |
| R8 | aa09772 (2026-01-28) | "| React 리뷰 | `/react-best-practices` | .tsx + 리뷰 |" | YES (both hold) | NO | YES (cost alone) |
| R9 | aa09772 (2026-01-28) | "| Python 리뷰 | `/python-best-practices` | .py + 리뷰 |" | YES (both hold) | NO | YES (cost alone) |
| R10 | aa09772 (2026-01-28) | "| 위험 작업 | `/checkpoint` | 리팩토링, 삭제 |" | YES (both hold) | NO | YES (cost alone) |
| R11 | aa09772 (2026-01-28) | "- **Analysis**: `/think`, `/debug`, `/code-review`, `/code-smell`" | YES (both hold) | NO | NA |
| R12 | aa09772 (2026-01-28) | "- **Architecture**: `/architecture`, `/api-design`, `/db-design`, `/design-patterns`" | YES (both hold) | NO | NA |
| R13 | aa09772 (2026-01-28) | "- **Security**: `/security-audit`, `/auth`, `/error-handling`" | YES (both hold) | NO | NA |
| R14 | aa09772 (2026-01-28) | "- **Performance**: `/perf-optimize`, `/caching`, `/scaling`" | YES (both hold) | NO | NA |
| R15 | aa09772 (2026-01-28) | "- **Frontend**: `/react-best-practices`, `/responsive`, `/a11y`, `/state`, `/seo`" | YES (both hold) | NO | NA |
| R16 | aa09772 (2026-01-28) | "- **Backend**: `/graphql`, `/websocket`, `/queue`, `/pagination`, `/rate-limit`" | YES (both hold) | NO | NA |
| R17 | aa09772 (2026-01-28) | "- **Python**: `/python-best-practices`, `/pytest-runner`, `/poetry-package`, `/fastapi`" | YES (both hold) | NO | NA |
| R18 | aa09772 (2026-01-28) | "- **DevOps**: `/docker`, `/cicd`, `/monitoring`, `/env`" | YES (both hold) | NO | NA |
| R19 | aa09772 (2026-01-28) | "- **Git**: `/git-workflow`, `/commit-msg`, `/versioning`" | YES (both hold) | NO | NA |
| R20 | aa09772 (2026-01-28) | "- **Quality**: `/clean-code`, `/refactoring`, `/testing`" | YES (both hold) | NO | NA |
| R21 | aa09772 (2026-01-28) | "- **Pre-Implementation**: `/confidence-check` → ≥90% proceed" | NO (EC2 fails) | NO | YES |
| R22 | aa09772 (2026-01-28) | "- **Planning**: `/feature-planner` → `/architecture`" | YES (both hold) | NO | YES (unverified harness claim) |
| R23 | aa09772 (2026-01-28) | "- **Implementation**: Domain-specific skills" | YES (both hold) | NO | NA |
| R24 | aa09772 (2026-01-28) | "- **Review**: `/code-review`, `/security-audit`" | YES (both hold) | NO | NA |
| R25 | aa09772 (2026-01-28) | "- **Deployment**: `/docker`, `/cicd`, `/monitoring`" | YES (both hold) | NO | NA |
| R26 | aa09772 (2026-01-28) | "- **Post-Implementation**: `/verify`, `/learn`" | YES (both hold) | NO | NA |
| R27 | ae55d36 (2026-01-31) | "| UI 리뷰 | `/web-design-guidelines` | UI 리뷰, 접근성, a11y |" | YES (both hold) | NO | YES (cost alone) |
| R28 | 774e0cb (2026-02-06) | "| 복잡한 함수 | `/code-review`, `/code-smell` | 50줄+ 함수 |" | YES (both hold) | NO | YES (cost alone) |
| R29 | 774e0cb (2026-02-06) | "| API 설계 | `/api-design`, `backend-architect` | endpoint, REST |" | YES (both hold) | NO | NA |
| R30 | 774e0cb (2026-02-06) | "| 성능 이슈 | `performance-engineer` | 느림, slow, optimize |" | YES (both hold) | NO | YES (cost alone) |
| R31 | 774e0cb (2026-02-06) | "| 보안 관련 | `security-engineer`, `/auth` | 로그인, JWT, 보안 |" | YES (both hold) | NO | YES (cost alone) |
| R32 | 774e0cb (2026-02-06) | "| 프레임워크 | **Context7** MCP | React, Next.js, Vue |" | YES (both hold) | NO | NA |
| R33 | 774e0cb (2026-02-06) | "| UI 컴포넌트 | **Magic** MCP | button, form, modal |" | YES (both hold) | NO | NA |
| R34 | 774e0cb (2026-02-06) | "| 복잡한 분석 | **Sequential** MCP | 디버깅 3회+, 설계 |" | YES (both hold) | NO | YES (cost alone) |
| R35 | 774e0cb (2026-02-06) | "| 프론트엔드 | `frontend-architect` |" | YES (both hold) | NO | NA |
| R36 | 774e0cb (2026-02-06) | "| 백엔드/API | `backend-architect` |" | YES (both hold) | NO | NA |
| R37 | 774e0cb (2026-02-06) | "| 시스템 설계 | `system-architect` |" | YES (both hold) | NO | NA |
| R38 | 774e0cb (2026-02-06) | "| Python 작업 | `python-expert` |" | YES (both hold) | NO | NA |
| R39 | 774e0cb (2026-02-06) | "| 테스트/QA | `quality-engineer` |" | YES (both hold) | NO | NA |
| R40 | 774e0cb (2026-02-06) | "| 보안 검토 | `security-engineer` |" | YES (both hold) | NO | NA |
| R41 | 774e0cb (2026-02-06) | "| 성능 최적화 | `performance-engineer` |" | YES (both hold) | NO | NA |
| R42 | 774e0cb (2026-02-06) | "| 문서 작성 | `technical-writer` |" | YES (both hold) | NO | NA |
| R43 | 774e0cb (2026-02-06) | "| 문제 분석 | `root-cause-analyst` |" | YES (both hold) | NO | NA |
| R44 | 774e0cb (2026-02-06) | "| 리팩토링 | `refactoring-expert` |" | YES (both hold) | NO | NA |
| R45 | 0948bca (2026-02-06) | "| 세션 시작 | `.claude/context.md` 로드, 이전 세션 요약 표시 |" | YES (both hold) | NO | NA |
| R46 | 0948bca (2026-02-06) | "| 작업 중 | 의사결정 자동 기록, 에러 해결 패턴 추출 |" | YES (both hold) | NO | NA |
| R47 | 0948bca (2026-02-06) | "| 세션 종료 | Session Summary 생성, TODO 이관 |" | YES (both hold) | NO | NA |
| R48 | 0948bca (2026-02-06) | "- **Session Start**: Auto-restore context → `/context-show`" | YES (both hold) | NO | NA |
| R49 | 0948bca (2026-02-06) | "- **Session End**: `/session-end` → Auto-summary → Pattern extraction" | YES (both hold) | NO | NA |
| R50 | 7f2ed8f (2026-02-09) | "| **커밋/PR** | **Two-Stage Review** | commit, PR, 머지, 리뷰해줘 |" | YES (both hold) | NO | YES (cost alone) |
| R51 | 7f2ed8f (2026-02-09) | "| **완료 주장** | **Verification Gate** | 됐어, 작동해, fixed, 통과 |" | YES (both hold) | NO | YES (cost alone) |
| R52 | 7f2ed8f (2026-02-09) | "| **수정 3회 실패** | **Architecture Alert** | (자동 감지) |" | YES (both hold) | NO | NA |
| R53 | 7f2ed8f (2026-02-09) | "| **에이전트 스폰** | **Worker Template** | Task tool 사용 시 |" | YES (both hold) | NO | NA |
| R54 | 7f2ed8f (2026-02-09) | "| 테스트 실패 | `/debug` | pytest FAILED, test failed |" | YES (both hold) | NO | NA |
| R55 | 7f2ed8f (2026-02-09) | "| 복잡한 함수 | `/code-smell` | 50줄+ 함수 생성 |" | YES (both hold) | NO | YES (cost alone) |
| R56 | 7f2ed8f (2026-02-09) | "| 에러 핸들링 누락 | `/error-handling` | async/await + no try-catch |" | YES (both hold) | NO | NA |
| R57 | 7f2ed8f (2026-02-09) | "| Next.js 작업 | `/nextjs` | page.tsx, layout.tsx, route.ts |" | YES (both hold) | NO | NA |
| R58 | 7f2ed8f (2026-02-09) | "| FastAPI 작업 | `/fastapi` | @router, APIRouter |" | YES (both hold) | NO | NA |
| R59 | 7f2ed8f (2026-02-09) | "| 세션 시작 | **Context Restore** | 새 세션 시작 |" | YES (both hold) | NO | NA |
| R60 | 7f2ed8f (2026-02-09) | "| 세션 종료 | **Session Summary** | 끝, 오늘은 여기까지 |" | YES (both hold) | NO | NA |
| R61 | 7f2ed8f (2026-02-09) | "| 대규모 변경 | `/checkpoint` | 10+ 파일 수정 예정 |" | YES (both hold) | NO | NA |
| R62 | 712c056 (2026-02-14) | "| 프로젝트 규칙 검증 | `/audit` | commit, PR + `.claude/audit-rules/` 존재 시 |" | YES (both hold) | NO | NA |
| R63 | 712c056 (2026-02-14) | "| 새 패턴 도입 | `/audit manage` | 새 컨벤션, 아키텍처 패턴 정립 |" | YES (both hold) | NO | YES (cost alone) |
| R64 | 712c056 (2026-02-14) | "- **Verification**: `/verify` → `/audit` (project rules)" | YES (both hold) | NO | NA |
| R65 | d0cc497 (2026-02-15) | "| Before implementation | `/confidence-check` | implement, create, build |" | YES (both hold) | NO | NA |
| R66 | d0cc497 (2026-02-15) | "| After completion | `/verify` | done, finished, PR |" | YES (both hold) | NO | NA |
| R67 | d0cc497 (2026-02-15) | "| React review | `/react-best-practices` | .tsx + review |" | YES (both hold) | NO | NA |
| R68 | d0cc497 (2026-02-15) | "| Python review | `/python-best-practices` | .py + review |" | YES (both hold) | NO | NA |
| R69 | d0cc497 (2026-02-15) | "| Risky operation | `/checkpoint` | refactor, delete |" | YES (both hold) | NO | NA |
| R70 | d0cc497 (2026-02-15) | "| UI review | `/web-design-guidelines` | UI review, accessibility, a11y |" | YES (both hold) | NO | NA |
| R71 | d0cc497 (2026-02-15) | "| Complex function | `/code-review`, `/code-smell` | 50+ line function |" | YES (both hold) | NO | NA |
| R72 | d0cc497 (2026-02-15) | "| Performance issue | `performance-engineer` | slow, optimize |" | YES (both hold) | NO | NA |
| R73 | d0cc497 (2026-02-15) | "| Security related | `security-engineer`, `/auth` | login, JWT, security |" | YES (both hold) | NO | NA |
| R74 | d0cc497 (2026-02-15) | "| Complex analysis | **Sequential** MCP | 3+ debug attempts, design |" | YES (both hold) | NO | NA |
| R75 | d0cc497 (2026-02-15) | "| **Commit/PR** | **Two-Stage Review** | commit, PR, merge, review |" | YES (both hold) | NO | NA |
| R76 | d0cc497 (2026-02-15) | "| **Completion claim** | **Verification Gate** | fixed, works, passes |" | YES (both hold) | NO | NA |
| R77 | d0cc497 (2026-02-15) | "| Complex function | `/code-smell` | 50+ line function created |" | YES (both hold) | NO | NA |
| R78 | d0cc497 (2026-02-15) | "| New pattern adoption | `/audit manage` | new convention, architecture pattern |" | YES (both hold) | NO | NA |
| R79 | 27e1443 (2026-02-24) | "| Harness 세션 종료 | `codebase-gc` (제안) | `--harness` 모드 세션 완료 시 |" | YES (both hold) | NO | NA |
| R80 | 27e1443 (2026-02-24) | "| 코드베이스 정리 | `codebase-gc` |" | YES (both hold) | NO | NA |
| R81 | 38b6f4a (2026-03-06) | "| UI/UX 디자인 | `/ui-ux-pro-max` | landing page, 디자인 시스템, 스타일 |" | YES (both hold) | NO | NA |
| R82 | 38b6f4a (2026-03-06) | "- **Design**: `/ui-ux-pro-max` → `/frontend-design` → `/web-design-guidelines`" | YES (both hold) | NO | NA |
| R83 | 14e45d5 (2026-03-17) | "- **Pre-Implementation**: `/confidence-check` → ≥90% proceed (Medium+)" | NO (EC2 fails) | NO | NA |
| R84 | 6efc7dc (2026-04-02) | "| TDD 요청 | `/tdd` | TDD, test first, test-driven, 테스트 먼저 |" | YES (both hold) | NO | YES (owner preference) |
| R85 | 4e24003 (2026-04-02) | "| TDD 적합 작업 | `/tdd` (제안) | 버그 수정, 새 기능 + 테스트 존재, fix, 고쳐, 수정해 + tests/ 존재 |" | YES (both hold) | NO | NA |
| R86 | ee48986 (2026-04-08) | "- **Manual**: Direct invocation via `/skill-name`" | YES (both hold) | NO | NA |
| R87 | c1296fb (2026-04-14) | "- **Install brand design**: `npx getdesign@latest add {brand}` (66 brands: vercel, stripe, linear.app, etc.)" | YES (both hold) | NO | NA |
| R88 | c1296fb (2026-04-14) | "- **Generate custom**: `/ui-ux-pro-max --design-system --persist`" | YES (both hold) | NO | NA |
| R89 | 8ae5a90 (2026-05-14) | "- **Goal Lock (autonomous mode)**: When Strong success criteria exist and work spans multiple turns → `/goal "<verifiable condition>"` (Claude Code 2.1.139+). See `optional/GOAL_PATTERNS.md` for safe condition patterns." | NO (EC2 fails) | NO | NA |
| R90 | 8805b2a (2026-07-31) | "Agents enforce `model`, `tools`, `maxTurns`, `effort` via AGENT.md frontmatter." | NO (EC2 fails) | NO | NA |
| R91 | b0a4db0 (2026-07-31) | "Always-resident context is limited to the four files above. Everything else loads on demand from `optional/` or as skills." | NO (EC2 fails) | NO | NA |
| R92 | b0a4db0 (2026-07-31) | "Rules restate neither harness guarantees nor model defaults — see the preamble in RULES.md." | NO (EC1 fails) | NO | NA |
| R93 | b0a4db0 (2026-07-31) | "- **Planning**: `/feature-planner` → `/architecture`" | YES (both hold) | NO | YES (unverified harness claim) |
| R94 | 32ec529 (2026-07-31) | "- **Planning**: `/feature-planner`" | YES (both hold) | NO | NA |
| R95 | a647263 (2026-08-20) | "- Korean fluency (조사/어미 보존, 번역투 방지): `fluent-korean` output style" | YES (both hold) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: The translation commit replaced Korean trigger keywords and  | 6dde6ad (2026-02-15) | checking: held by the agent | Verification gate (restored) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: not stated | 4e24003 (2026-04-02) | acting: gated (approval: user) (held by the agent → gated (approval: user)) | Gate removed or narrowed | Not stated (inferred) | Relationship | Title only | — |
| E3: The harness-aware slimming change targets duplicated harness | b0a4db0 (2026-07-31) | acting: held by the agent | Gate removed or narrowed (claimed migration) | Cost of the check (instructions) | Relationship | Partly | — |
| E4: A full verification battery found that CLAUDE.md contained a | 8d10e9c (2026-07-31) | None: None | None | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | Reversion | f024aee (2026-10-06) | 31 | 251 |
| R2 | None (censored) | f024aee (2026-10-06) | 31 | 251 |
| R3 | None (censored) | f024aee (2026-10-06) | 31 | 251 |
| R4 | Revision | 774e0cb (2026-02-06) | 3 | 9 |
| R5 | Reversion | d0cc497 (2026-02-15) | 9 | 18 |
| R6 | Reversion | d0cc497 (2026-02-15) | 9 | 18 |
| R7 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R8 | Reversion | d0cc497 (2026-02-15) | 9 | 18 |
| R9 | Reversion | d0cc497 (2026-02-15) | 9 | 18 |
| R10 | Reversion | d0cc497 (2026-02-15) | 9 | 18 |
| R11 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R12 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R13 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R14 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R15 | Revision | ae55d36 (2026-01-31) | 2 | 3 |
| R16 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R17 | Revision | 73c264b (2026-02-13) | 7 | 16 |
| R18 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R19 | Reversion | ee48986 (2026-04-08) | 17 | 70 |
| R20 | Revision | 712c056 (2026-02-14) | 8 | 17 |
| R21 | Reversion | 14e45d5 (2026-03-17) | 13 | 48 |
| R22 | Revision | 14e45d5 (2026-03-17) | 13 | 48 |
| R23 | Revision | 14e45d5 (2026-03-17) | 13 | 48 |
| R24 | Revision | ae55d36 (2026-01-31) | 2 | 3 |
| R25 | Reversion | b0a4db0 (2026-07-31) | 25 | 184 |
| R26 | Revision | 712c056 (2026-02-14) | 8 | 17 |
| R27 | Reversion | d0cc497 (2026-02-15) | 7 | 15 |
| R28 | Reversion | d0cc497 (2026-02-15) | 6 | 9 |
| R29 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R30 | Reversion | d0cc497 (2026-02-15) | 6 | 9 |
| R31 | Reversion | d0cc497 (2026-02-15) | 6 | 9 |
| R32 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R33 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R34 | Reversion | d0cc497 (2026-02-15) | 6 | 9 |
| R35 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R36 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R37 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R38 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R39 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R40 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R41 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R42 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R43 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R44 | Reversion | ee48986 (2026-04-08) | 14 | 61 |
| R45 | Reversion | 7127269 (2026-02-09) | 2 | 3 |
| R46 | Reversion | 7127269 (2026-02-09) | 2 | 3 |
| R47 | Reversion | 7127269 (2026-02-09) | 2 | 3 |
| R48 | Reversion | 7127269 (2026-02-09) | 2 | 3 |
| R49 | Reversion | 7127269 (2026-02-09) | 2 | 3 |
| R50 | Reversion | d0cc497 (2026-02-15) | 4 | 6 |
| R51 | Reversion | d0cc497 (2026-02-15) | 4 | 6 |
| R52 | Revision | 27e1443 (2026-02-24) | 6 | 15 |
| R53 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R54 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R55 | Reversion | d0cc497 (2026-02-15) | 4 | 6 |
| R56 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R57 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R58 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R59 | Reversion | 7127269 (2026-02-09) | 1 | 0 |
| R60 | Reversion | 7127269 (2026-02-09) | 1 | 0 |
| R61 | Reversion | ee48986 (2026-04-08) | 12 | 58 |
| R62 | Reversion | ee48986 (2026-04-08) | 9 | 53 |
| R63 | Reversion | d0cc497 (2026-02-15) | 1 | 1 |
| R64 | None (censored) | f024aee (2026-10-06) | 23 | 234 |
| R65 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R66 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R67 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R68 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R69 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R70 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R71 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R72 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R73 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R74 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R75 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R76 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R77 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R78 | Revision | 6dde6ad (2026-02-15) | 1 | 0 |
| R79 | Reversion | ee48986 (2026-04-08) | 6 | 43 |
| R80 | Reversion | ee48986 (2026-04-08) | 6 | 43 |
| R81 | Reversion | ee48986 (2026-04-08) | 5 | 33 |
| R82 | Revision | c1296fb (2026-04-14) | 8 | 39 |
| R83 | None (censored) | f024aee (2026-10-06) | 18 | 203 |
| R84 | Reversion | 4e24003 (2026-04-02) | 1 | 0 |
| R85 | Reversion | ee48986 (2026-04-08) | 1 | 6 |
| R86 | None (censored) | f024aee (2026-10-06) | 14 | 181 |
| R87 | None (censored) | f024aee (2026-10-06) | 11 | 175 |
| R88 | None (censored) | f024aee (2026-10-06) | 11 | 175 |
| R89 | None (censored) | f024aee (2026-10-06) | 9 | 145 |
| R90 | None (censored) | f024aee (2026-10-06) | 7 | 67 |
| R91 | None (censored) | f024aee (2026-10-06) | 6 | 67 |
| R92 | None (censored) | f024aee (2026-10-06) | 6 | 67 |
| R93 | Reversion | 32ec529 (2026-07-31) | 1 | 0 |
| R94 | None (censored) | f024aee (2026-10-06) | 5 | 67 |
| R95 | None (censored) | f024aee (2026-10-06) | 2 | 47 |
