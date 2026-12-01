# Machine coding — Track A: discovery (rules, loosenings, episodes, outcomes)

You are coding ONE rules-file commit history against the frozen codebook at `/home/markl/projects/hse524-rules-file-histories/analysis/codebook.md`. Read the codebook first and apply it exactly. This is Track A: rule discovery, episode coding, and outcome coding. You do NOT assign the empty-compliance or unchecked-loosening flags or purpose-stated; another track does that on truncated inputs.

## Inputs

- The codebook: `/home/markl/projects/hse524-rules-file-histories/analysis/codebook.md`
- The rules file's `history.patch` and `commits.tsv` (paths given in the task context).
- Read commits.tsv fully, then the ENTIRE patch in sequential chunks.

## What to produce

Write a JSON file to the output path in the task context, with this structure:

```json
{
  "source_id": "owner/repo/path",
  "coder": {"kind": "machine", "id": "moonshotai/kimi-k3.1-pro", "track": "A-discovery"},
  "codebook_version": "v1",
  "rules": [
    {
      "rule_id": "R1",
      "first_appearance": {"hash": "abc1234", "date": "2026-01-01"},
      "text": "verbatim rule text",
      "is_agent_governing": true,
      "loosening_events": [
        {"hash": "def5678", "date": "2026-02-01", "what_changed": "one-line description of the relaxation"}
      ]
    }
  ],
  "episodes": [
    {
      "episode_id": "E1",
      "trigger": {"hash": "abc1234", "date": "2026-01-01", "stated": "what the history says happened, or 'not stated'"},
      "response": {"hash": "def5678", "date": "2026-02-01", "subject": "full commit subject"},
      "rule_text": "verbatim added or removed rule text",
      "code1_function": "checking | options | choosing | acting",
      "code1_holder": "held by the agent | kept by the human | gated (with qualifiers)",
      "code1_transition": "optional X → Y form",
      "code2_repair_move": "Promise | Explanation | Scope limit | Verification gate | Tempering | Gate removed or narrowed",
      "code2_qualifiers": ["standard", "migrated: where", "gate → promise", "claimed migration", "restored"],
      "code3_trigger": "Competence | Integrity | Design conflict | Cost of the check | Not stated",
      "code3_source": "agent | instructions | tool | project code | near-miss | owner preference stated | inferred",
      "code4_driver": "Project | Relationship",
      "code5_reason": "Yes in the commit message | Yes in the rule itself | Partly | Title only | No",
      "code5_note": "hidden-reason note if applicable",
      "episode_qualifiers": ["approval generalized", "authorizer drift", "relocated", "fleet"]
    }
  ],
  "outcomes": [
    {
      "rule_id": "R1",
      "type": "Revision | Reversion | Relocated | None (censored)",
      "commit": {"hash": "def5678", "date": "2026-02-01"},
      "commits_to_event": 5,
      "days_to_event": 42
    }
  ]
}
```

## Rules

1. **Rule discovery (chronological).** Walk the history oldest first. A rule is one instruction to the agent (a sentence, bullet, or short sentence group) that tells it to do, not do, check, or ask something. Text with no instruction (architecture, maps, counts) is not a rule. Record each rule at its FIRST appearance with verbatim text. For loosened versions, record the loosening as a new version with the loosening commit as its first appearance (in `loosening_events` of the earlier version).
2. **Same rule across commits:** later text is the same rule if it governs the same action on the same object, even when reworded or moved.
3. **Episodes (five codes).** Only episodes that meet the codebook's boundary (A.2.1): a trigger tied to the agent's work plus a response directed at preventing recurrence, by instruction OR by information. Product-only changes with no agent-failure link are project updates, not episodes. Record the five codes and qualifiers per episode.
4. **Outcomes.** For every rule, record the first outcome event (Revision / Reversion / Relocated / None) with its commit, commits-to-event (count from commits.tsv order), and days-to-event (date difference). For loosened versions, the outcome is any later substantive revision.
5. Every hash must exist in commits.tsv. Every quote must be verbatim from the patch.
6. Output valid JSON only (no Markdown fence), then a short summary: counts of rules, episodes, loosenings, and any uncertainty.
