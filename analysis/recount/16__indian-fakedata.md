# Re-adjudication: Abhay557/indian-fakedata — `SKILL.md`

## Boundary applied

An episode requires both (1) a trigger tied to the coding agent's work, narrated or inferable from the history, and (2) a response plausibly directed at preventing recurrence. The response may be an instruction/constraint or information supplied because the agent failed for lack of it. A product-behavior-only change without an agent-failure link is a project update. If the trigger is unstated, the response must contain an instruction/constraint or itself name the failure addressed.

## Per-episode adjudication

| Episode | Classification | Evidence |
|---|---|---|
| E1 — Python enrichment rejected string seeds | **PROJECT-UPDATE** | `e5a3e2c` says the Python library raised a `TypeError` for string seeds and now accepts number and string seeds; this is a library crash fix, with no coding-agent failure or agent-facing recurrence response. |
| E2 — Biased RNG and DOB/age drift | **PROJECT-UPDATE** | `fd7145d` documents corrected Python RNG and calendar-age behavior; both triggers are generated-data defects, not failures in the coding agent's work. |
| E3 — Employment histories disagreed with occupations | **PROJECT-UPDATE** | `2653a61` fixes occupation/title mismatches, and `c8e2f56` says the docs still described old behavior; neither source links the documentation update to an agent error caused by missing information. |
| E4 — Compiled CLI preserved old timeline-key order | **PROJECT-UPDATE** | `b6e6e03` says the key move was done and “this just writes it down where people will look,” while also rebuilding a stale CLI; these are documentation/build corrections, not a response to a coding-agent failure. |
| E5 — Job titles ignored field of study | **PROJECT-UPDATE** | `adc9631` narrates a BTech graduate receiving a medical-teacher title and changes title selection by degree; the trigger and response concern product output only. |
| E6 — Occupation generation ignored schooling | **PROJECT-UPDATE** | `bb1fcea` says occupation weights ignored schooling and now use education; this changes generator behavior, with no agent-failure link or new agent-work constraint. |
| E7 — Stored festivals did not affect personas or chats | **PROJECT-UPDATE** | `4466f5` says the festivals block was “doing nothing” and wires it into persona memories and chats; this repairs an inert product feature, not the coding agent's work. |
| E8 — Stored festivals added noise | **PROJECT-UPDATE** | `86ab994` removes a noisy profile field in favor of on-demand derivation; “never stored on the profile” is a product-schema constraint, not an instruction prompted by an agent failure. |

## File-level verdict

**0 of 8 episodes survive.** All eight are **PROJECT-UPDATE** classifications under the refined boundary. Although several commits explicitly name and fix real software defects, none supplies the required link to a coding agent's failure and a recurrence-preventing agent-facing response. **The file does not keep at least one episode.**
