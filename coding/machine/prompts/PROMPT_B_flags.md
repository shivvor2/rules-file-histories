# Machine coding — Track B: flags on truncated inputs (P6)

You are assigning two flags and one field to rules from a coding-agent rules file, using ONLY truncated evidence. For each rule you receive a patch that ends at that rule's first-appearance commit. You never see later commits. This is what keeps the flags from absorbing the outcomes they are meant to predict.

## Inputs (per rule)

- The frozen codebook at `/home/markl/projects/hse524-rules-file-histories/analysis/codebook.md` (read once, apply exactly: sections A.10 empty compliance, A.11 unchecked loosening, A.12 purpose stated).
- The rule's ID, first-appearance commit, and verbatim rule text (given in the task context).
- The TRUNCATED history patch for that rule (path given in the task context): the history cut at the first-appearance commit. Read it as needed for context (earlier versions of the rule, earlier failures).

## What to produce for each rule

A JSON object appended to the output file named in the task context (one JSON object per line, JSONL):

```json
{
  "rule_id": "R1",
  "empty_compliance": "YES | NO",
  "ec_deciding_part": "EC1 fails | EC2 fails | both hold",
  "purpose_stated": "YES | NO",
  "unchecked_loosening": "YES | NO | NA",
  "ul_evidence_class": "reliability evidence | verified migration | stated audit | cost alone | owner preference | unverified harness claim | promise | co-author line | NA",
  "input_hash": "the truncated patch's commit at which the input ends"
}
```

Rules:
1. **Empty compliance (A.10).** YES only when both EC1 (an act or artifact satisfies the rule) and EC2 (no condition on the result) hold. Approval conditions are a property of the result, so they make EC2 fail (not flagged). A stated observable purpose is not a result condition unless the rule requires checking that outcome. Record the deciding part.
2. **Unchecked loosening (A.11).** Code at every loosening of an agent-governing rule: YES unless the history up to the loosening shows reliability evidence, a verified migration, or a stated audit. Cost alone, owner preference, unverified harness claims, agent promises, and co-author lines never count as evidence. A changed authorizer counts as a loosening. Named-destination relocations are not unchecked loosening. Project-only loosenings are NA.
3. **Purpose stated (A.12).** YES when the rule text itself states what it is for (a goal, reason, or consequence).
4. Use ONLY the truncated input for that rule. Do not use knowledge of other files or of what happens later.
5. Every hash you cite must exist in the truncated input. Every quote must be verbatim from it.
