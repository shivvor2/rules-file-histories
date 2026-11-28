## 26. kraftbj/dotfiles — `dotfiles/.claude/CLAUDE.md` — 26 commits, 2026-01-13 → 2026-09-26

**Metadata.** Corpus rank 26 · 26 commits · 2026-01-13 → 2026-09-26 · triage class R · original top-30 · English rules text · raw sources used: history.patch, commits.tsv

**1. Introduction.** This is a general dotfiles repository whose manifest-driven installation manages symlinked configuration, including Claude instructions. Every commit is labeled Author 1 [8ac129]; no agent-authored share is visible in the commit messages. The rules file supplies global Claude conduct, tooling, workflow, and public-writing instructions across projects rather than documenting one application codebase.

**2. Phase timeline.**
- **2026-01-13 — e412344:** the file is created during the conversion to a general dotfiles repository, initially banning AI credit and routing GitHub access through the gh CLI.
- **2026-01-18 → 2026-02-05 — 13d1cca, d2acfb6, 7ee81c1, 3f5b881, 2e6111a:** approval gates appear for Docker restarts and history rewriting, PR-template checking becomes mandatory, and rules are added for verified identifiers, public comments, and a writing style guide; the history-rewriting prohibition is then expanded and given an explicit AskUserQuestion gate.
- **2026-02-10 → 2026-03-25 — a11de51, 329d2e1, 1788dcd, 8bf94ba, 9ef4876, 207ff41:** GitHub mention and Linear auto-close guards, hook and merge-conflict rules, Jetpack tooling constraints, Fixes-versus-See guidance, and name-to-GitHub mappings accumulate. The 207ff41 merge has no file diff.
- **2026-04-20 → 2026-05-07 — 29fc7d5, e107d7a, ec6169b, 6eae6b3:** review-thread resolution is operationalized, bare numbered references are banned after broken cross-references, and a gstack skill list develops into a broader workflow-selection policy.
- **2026-06-08 → 2026-06-19 — 495410b, 483a3e8, 7440270:** the public-comment gate is loosened for completely resolved review threads, multi-line comment style is specified, and one GitHub-handle mapping is removed.
- **2026-07-29 → 2026-08-20 — 9473c57, 1cd0163, df2117a, a06285c, 83fcffc:** faithful reproduction becomes a completion gate; American English and two more handle mappings are added; each SVN release commit receives a per-commit evidence-and-authorization gate.
- **2026-09-09 → 2026-09-26 — 6ad1048, 5daef2d:** public security disclosures require per-PR authorization, the Jetpack package-manager rule is revised to prefer the native CLI and allow pnpm install, and the AI-attribution ban expands across identities, trailers, footers, links, and drafted text.

**3. Functional allocation (Endsley & Kaber, 1999).**
- **Monitoring:** the agent must inspect repository requirements and produce pre-action evidence, while the human retains the authorization decision (d2acfb6, 2026-01-30; 83fcffc, 2026-08-20).
  > When opening PRs, always check for a `.github/PULL_REQUEST_TEMPLATE.md` file (or similar) in the repository and fully comply with its format, including all checkboxes, sections, and changelog requirements.
  > Stage the changes, verify with `svn status` and `svn diff`, show me what would be committed, then stop and wait.
- **Generating:** drafting remains delegated but is constrained by the owner's style guide (3f5b881, 2026-02-03); later language and workflow rules similarly constrain generated text and plans.
  > When writing on my behalf (PRs, Linear issues, P2 posts, GitHub comments, documentation, announcements, etc.), follow the style guide in `~/.claude/style-guide.md`.
- **Selecting:** the agent may select one workflow spine and, after 495410b (2026-06-08), may select resolution only for a narrowly defined class of review threads; uncertain cases remain with the human.
  > Don't mix multiple spines on one task — pick one and supplement.
  > Exception: when a review thread is fully resolved by landed work (a commit you or someone else pushed genuinely addresses the comment), you may resolve it without asking — post a brief factual reply naming the fixing commit, then collapse the thread via `resolveReviewThread`.
- **Implementing:** ordinary implementation is delegated, but destructive Git operations and release publication are withheld or approval-gated (7ee81c1, 2026-01-31; 83fcffc, 2026-08-20).
  > Always create new commits instead.
  > NEVER run `svn commit` without my explicit permission for that specific commit.
- **Completion claims:** implementation does not include discretion to declare success; 9473c57 (2026-07-29) gates such claims on faithful monitoring evidence.
  > Never say "fixed", "verified", "confirmed", or "works" on the strength of an approximation.

**4. Repair strategies (de Visser et al., 2018).**
- **Promise:** forward-looking behavioral commitments recur, including the commitment to preserve history by adding commits (7ee81c1, 2026-01-31).
  > Always create new commits instead.
- **Explanation:** several responses encode why the conduct matters rather than only prohibiting it; the verification rule explains the relative cost of a false completion claim (9473c57, 2026-07-29).
  > A bug left open is far cheaper than a bug wrongly declared fixed.
- **Tempering:** the same response lowers trust in approximations and requires uncertainty to be labeled (9473c57, 2026-07-29).
  > Approximations are fine for exploring a hypothesis. Label them plainly as unverified sketches and never let one substitute for the real test before the work is called done.
- **Scope restriction:** public speech is removed from unapproved agent discretion (3f5b881, 2026-02-03), with later restrictions covering security framing and AI attribution.
  > Never post comments (PR comments, issue comments, etc.) without explicit approval.
- **Verification gate:** faithful execution through the real code path is required before a fix can be called done (9473c57, 2026-07-29); PR templates and SVN diffs provide earlier action gates.
  > Reproduce the real thing through the real code path.
- **Gate removal or loosening:** 495410b (2026-06-08) creates a bounded exception to comment approval, while preserving the gate for partial or uncertain cases; 6ad1048 (2026-09-09) separately loosens the Jetpack package-manager restriction for pnpm install.
  > This applies only to threads that are actually, completely resolved; if the fix is partial, the comment is a question, or you are unsure it's addressed, still ask first.
  > Running `pnpm install` in a Jetpack checkout is fine, no need to ask.

**5. Violation types (Kim et al., 2004).** The clearest narrated competence violation is e107d7a (2026-04-27): its commit message says a subagent used numbered-list shorthand that auto-linkified into broken cross-references requiring cleanup. The 9473c57 message (2026-07-29) narrates a competence problem in test construction—an approximation confirms the assumption that produced it—and an integrity problem when approximation is nevertheless reported as fixed or verified. The approval, hook, attribution, SVN, and security-disclosure rules address integrity-type risks because the agent could follow the stated norm but must not bypass it; no concrete incident for those rules is narrated. Other edits are project or style maintenance, not narrated violations.

**6. Axis and driver.** **R-lean.** Most edits govern permission, truthful reporting, public speech, attribution, and checks on agent conduct, which are relationship-driven. Project-driven material is substantial but secondary: CLI selection, Linear and GraphQL procedures, workflow-spine selection, persona mappings, comment style, and American English track tools and conventions rather than repairing trust.

**7. Repair episodes.**
1. **E1: Docker restarts require permission**
   - Trigger: not narrated (inferred); an unauthorized or unsafe rebuild/restart is the failure addressed by the new prohibition, but no incident is described.
   - Response: 13d1cca · 2026-01-18 · Claude: do not restart Docker containers without permission
   - Rule text:
     > Never rebuild or restart Docker containers without explicit permission. Other processes may be running.
   - First-pass coding: scope restriction · integrity · relationship-driven · reason recorded: title only · purpose stated: yes
2. **E2: PR creation must include template monitoring**
   - Trigger: not narrated (inferred); an omitted or incomplete PR-template check is the failure addressed by the mandatory check.
   - Response: d2acfb6 · 2026-01-30 · Force checking for PR template
   - Rule text:
     > When opening PRs, always check for a `.github/PULL_REQUEST_TEMPLATE.md` file (or similar) in the repository and fully comply with its format, including all checkboxes, sections, and changelog requirements.
   - First-pass coding: verification gate · competence · project-driven · reason recorded: title only · purpose stated: no
3. **E3: History rewriting loses unapproved discretion**
   - Trigger: not narrated (inferred); unauthorized amend or force-push behavior is addressed, with no specific occurrence described.
   - Response: 7ee81c1 · 2026-01-31 · Do not amend commits without approval or instruction
   - Rule text:
     > NEVER amend commits or force push without explicit approval. Always create new commits instead. Amended commits and force pushes rewrite history and are disruptive.
   - First-pass coding: scope restriction + promise · integrity · relationship-driven · reason recorded: title only · purpose stated: yes
4. **E4: Public comments and identifiers receive hard boundaries**
   - Trigger: not narrated (inferred); fabricated identifiers or attributions and public commenting without approval are the failures addressed by the paired rules.
   - Response: 3f5b881 · 2026-02-03 · Various updates + style guide
   - Rule text:
     > Never make up GitHub repository URLs, contributor identifiers, or author attributions. Only use real, verified identifiers that exist in the current project or have been explicitly provided by the user.
     > Never post comments (PR comments, issue comments, etc.) without explicit approval. "Approve this PR" means only approve it, not add a comment. Ask before posting any public comments.
   - First-pass coding: scope restriction + verification gate · integrity · relationship-driven · reason recorded: no · purpose stated: no
5. **E5: Implicit approval is replaced with an explicit question**
   - Trigger: 2e6111a · 2026-02-05; the commit message narrates a weakness in the prior guard—reliance on implicit approval—rather than a specific history-rewriting incident.
   - Response: 2e6111a · 2026-02-05 · Strengthen git history-rewriting guard in CLAUDE.md
   - Rule text:
     > NEVER use `git commit --amend`, `git push --force`, `git push --force-with-lease`, `git rebase`, or `git reset --hard`. Always create new commits instead. If you believe one of these is truly necessary, you MUST stop and ask the user first using AskUserQuestion — do not infer approval from other instructions like "commit this" or "push this". These operations rewrite history and are disruptive.
   - First-pass coding: verification gate + scope restriction · integrity · relationship-driven · reason recorded: yes · purpose stated: yes
6. **E6: Platform side effects drive mention and issue-closure guards**
   - Trigger: not narrated (inferred); unintended GitHub mentions and premature Linear auto-closure are the failures addressed by the guards, but neither is tied to an incident.
   - Response: a11de51 · 2026-02-10 · docs: add Linear issue reference and GitHub mention guards
   - Rule text:
     > Never use `@` notation (e.g. `@todo`, `@someone`) in commit messages or in GitHub comments/PR descriptions outside of code blocks. GitHub interprets these as user mentions.
     > Never use "Fixes ISSUE-123 (partial)" or similar in commits/PRs — Linear will still auto-close the issue. For partial fixes, use "See ISSUE-123" instead. Only use "Fixes" when the issue is fully resolved.
   - First-pass coding: scope restriction + explanation · competence · relationship-driven · reason recorded: title only · purpose stated: yes
7. **E7: Commit hooks cannot be bypassed on normal commits**
   - Trigger: not narrated (inferred); hook bypass on an ordinary commit is the integrity failure addressed by the new restriction.
   - Response: 329d2e1 · 2026-02-18 · Update Claude config, plugins, and shell setup
   - Rule text:
     > NEVER use `--no-verify` on regular commits. Only use it for merge conflict resolution commits as specified in project CLAUDE.md files. Always let hooks run on normal commits.
   - First-pass coding: scope restriction · integrity · relationship-driven · reason recorded: partly · purpose stated: no
8. **E8: Broken auto-linked numbered references trigger a hard writing rule**
   - Trigger: e107d7a · 2026-04-27; the commit message explicitly narrates a subagent publishing broken cross-references that required cleanup.
   - Response: e107d7a · 2026-04-27 · docs: ban bare #number references in writing
   - Rule text:
     > Never use `#` followed by a number (e.g. `#1`, `#123`) unless you intend to cross-link to that exact issue/PR. GitHub, Linear, and P2 auto-linkify `#N` and the link almost always points somewhere wrong (especially when referencing items in a numbered list). Applies everywhere — PRs, issues, comments, commits, P2 posts, Slack, Linear, code review replies. Use "issue 123", "PR 123", "item 3", "the first one", etc. instead. If a literal `#N` is unavoidable in prose, wrap it in an inline code block: `` `#1` ``. This is a hard rule, not a preference — getting it wrong publishes broken cross-references that have to be cleaned up after the fact.
   - First-pass coding: scope restriction + explanation · competence · relationship-driven · reason recorded: yes · purpose stated: yes
9. **E9: Approximate reproductions cannot support completion claims**
   - Trigger: 9473c57 · 2026-07-29; the commit message narrates hand-written static HTML producing false verification when the underlying assumption is wrong, without naming a particular report.
   - Response: 9473c57 · 2026-07-29 · docs: require faithful reproductions when verifying fixes
   - Rule text:
     > Reproduce the real thing through the real code path. A synthetic stand-in that merely resembles the real output is not a test — it is a restatement of what you already assumed.
     > Never say "fixed", "verified", "confirmed", or "works" on the strength of an approximation. State exactly what you ran and exactly what you observed — if the evidence is a hand-built file, say that, and it does not count as verification.
     > If you cannot reproduce faithfully — no test site, no local environment, missing credentials, missing data, feature needs a plan or a multisite — STOP and tell me what you need. I will spin up a proper environment. Asking costs minutes; a false "fixed" costs much more.
   - First-pass coding: verification gate + tempering + explanation · integrity with a competence basis · relationship-driven · reason recorded: yes · purpose stated: yes
10. **E10: SVN release publication receives a per-commit gate**
    - Trigger: not narrated (inferred); an unauthorized or over-generalized approval for an immediately public SVN commit is the failure addressed by the rule.
    - Response: 83fcffc · 2026-08-20 · Require explicit permission for every svn commit
    - Rule text:
      > NEVER run `svn commit` without my explicit permission for that specific commit. This is a hard rule with no exceptions. A commit to plugins.svn.wordpress.org (or any release repository) publishes immediately to every site running the plugin — there is no draft state and no undo. Credentials are often cached, so the commit will succeed silently; the absence of an auth prompt is not a safety net. Stage the changes, verify with `svn status` and `svn diff`, show me what would be committed, then stop and wait. Do not infer approval from an earlier "do it all", from a plan I agreed to, from an answer to a scoping question, or from having asked about a different commit. Each commit needs its own explicit go-ahead.
    - First-pass coding: verification gate + scope restriction + explanation · integrity · relationship-driven · reason recorded: yes · purpose stated: yes
11. **E11: Public security framing requires disclosure-specific authorization**
    - Trigger: not narrated (inferred); premature public disclosure through branch, PR, commit, changelog, or comment text is the failure addressed by the rule.
    - Response: 6ad1048 · 2026-09-09 · Require authorization before naming a security issue in public
    - Rule text:
      > Never frame a change as a security fix in public without my explicit authorization for that specific disclosure.
      > Describe what the code now does ("validate the redirect URL against an allowlist"), not what it prevents.
      > If the security framing seems necessary, stop and ask.
    - First-pass coding: scope restriction + verification gate + explanation · integrity · relationship-driven · reason recorded: yes · purpose stated: yes
12. **E12: AI-attribution discretion is withdrawn across output channels**
    - Trigger: not narrated (inferred); unwanted attribution inserted by tools, reminders, templates, or the agent is the failure addressed by the expanded rule, with no specific prior output identified.
    - Response: 5daef2d · 2026-09-26 · Forbid AI attribution without explicit permission
    - Rule text:
      > I am accountable for everything you produce. It ships under my name, not yours.
      > If a template or tool inserts attribution automatically, remove it before committing, pushing or posting. Permission is per item: a yes for one commit or PR does not carry over to the next.
    - First-pass coding: scope restriction + promise + explanation · integrity · relationship-driven · reason recorded: yes · purpose stated: yes

**8. Verdict.** R-lean. Repair episodes: 12 (scope restriction, verification gate, promise, explanation, tempering).

**9. Self-verification.** 26 unique commits cited / all 26 verified against commits.tsv; 34 quoted evidence blocks checked / all 34 verified verbatim against history.patch; all 12 episode response commits verified present. Coverage: the whole 632-line history.patch was read sequentially in one complete chunk after commits.tsv was read in full.
