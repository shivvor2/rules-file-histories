#!/usr/bin/env python3
"""Copy the pilot deep dives into analysis/deep-dives/ with factual corrections and people's names removed.

Usage:  python scripts/prepare_deep_dives.py --pilot /path/to/pilot

The deep dives are first-pass notes written during the pilot (AI-drafted, checked by the author).
Each correction below was verified against the published histories; the reason is recorded next to it.
Names and emails of committers to the deep-read files are replaced the same way as in histories/.
"""
import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO_ROOT, parse_patch  # noqa: E402
from sanitize import EMAIL_RE, TRAILER_RE, People, ai_or_bot, keep_email  # noqa: E402

CORRECTIONS = {
    'deep_c1.md': [
        # rusty-biscuit 2aeabea: the section left CLAUDE.md for a skill file; it was not dropped.
        ('- 2026-09-11 → 09-12: `## Test Execution Constraints` added, then **dropped** one day later ("duplicated prose that drifted from the source-of-truth").',
         '- 2026-09-11 → 09-12: `## Test Execution Constraints` added, then **moved out of the rules file** one day later (`2aeabea`: the CLAUDE.md copy was "duplicated prose that drifted from the source-of-truth"; the content now lives in a skill file, which the file-scoped history does not show).'),
        # html-anything: 21 of 57 commit messages carry the agent prefix; the commit authors are two people.
        ('An Agent Skill (installable via `npx skills`), built almost entirely by a named autonomous agent (`linus: complete CLO-xx` — 14 of the 57 commits). Five-day sprint.',
         'An Agent Skill (installable via `npx skills`). 21 of the 57 commit messages attribute the work to a named agent (prefix `linus:`; 19 of them read `linus: complete CLO-xx`), although every commit is authored by one of two people. Five-day sprint.'),
        # ScCsgoKnives ccbcfbf: the actual rule reads "Never report partial completion...", not "Do not".
        ('ccbcfbf (2026-10-05): *"Do not fabricate prerequisites, weaken assertions or alter product protections to make tests green."* and *"Do not report partial completion as success or hide failure by swallowing exceptions."*',
         'ccbcfbf (2026-10-05): *"Do not fabricate prerequisites, weaken assertions or alter product protections to make tests green."* and *"Never report partial completion as success or hide failure by swallowing exceptions."*'),
    ],
    'deep_c4_hyperlinux.md': [],
    'deep_c2.md': [
        # bess-manager: the Verification Before Action triplet (incl. "run tests locally") arrived in ce1458b, 2026-05-22.
        ('- **2025-11-07** — `Fix settings update mechanism and add git commit policy`: the `## Verification Before Action` triplet appears.',
         '- **2025-11-07** — `Fix settings update mechanism and add git commit policy`: a git commit policy appears (never commit without explicit approval; no AI attribution).\n'
         '- **2026-05-22** — `Fix Octopus wizard persistence, improve analysis agent, sync agent docs (#104)`: the `## Verification Before Action` triplet appears.'),
        ('- **2025-11-07** — `Fix settings update mechanism and add git commit policy` births the contract: "ALWAYS run tests locally before pushing commits / ALWAYS verify against actual source code/repos / NEVER speculate about file contents or behavior - read the file or run the code first".',
         '- **2025-11-07** — `Fix settings update mechanism and add git commit policy` adds a git commit policy: "Never commit files without explicit user approval"; no AI attribution in commit messages.\n'
         '- **2026-05-22** — `Fix Octopus wizard persistence, improve analysis agent, sync agent docs (#104)` births the contract: "ALWAYS run tests locally before pushing commits / ALWAYS verify against actual source code/repos / NEVER speculate about file contents or behavior - read the file or run the code first".'),
        ('(the 2025-11 line, later hardened by appending the second clause)',
         '(added 2026-05-22, hardened 13 days later by appending the second clause)'),
        ('1. `2025-11-07` adds "- ALWAYS run tests locally before pushing commits"',
         '1. `2026-05-22 (#104)` adds "- ALWAYS run tests locally before pushing commits"'),
        # bess-manager: the "post as the maintainer" passage was added in 5248328 (#645), 2026-08-22.
        ('3. `2026-08-16 (#612)` — "the only way', '3. `2026-08-22 (#645)` — "the only way'),
    ],
    'deep_c3.md': [],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pilot', required=True)
    a = ap.parse_args()
    man = [r for r in csv.DictReader(open(os.path.join(REPO_ROOT, 'manifest.csv'), encoding='utf-8'))
           if r['stage'] == 'deep_read' or r['top30_rank_original']]
    terms = []
    for r in sorted(man, key=lambda r: (r['repo'], r['path'])):
        if not r['raw_stem'] or not r['has_patch'] == '1':
            continue
        raw = open(os.path.join(a.pilot, 'raw', r['raw_stem'] + '.patch'), encoding='utf-8', errors='replace').read()
        owner, name = r['repo'].split('/', 1)
        pp = People(owner, name)
        for c in parse_patch(raw):
            if not ai_or_bot(c.author_name, c.author_email):
                pp.see(c.author_name, c.author_email)
            for line in c.message.splitlines():
                m = TRAILER_RE.match(line)
                if m and not ai_or_bot(m.group(3), m.group(4) or ''):
                    pp.see(m.group(3), m.group(4) or '')
        pp.finalize()
        terms += pp.scrub_terms()
    out_dir = os.path.join(REPO_ROOT, 'analysis', 'deep-dives')
    os.makedirs(out_dir, exist_ok=True)
    for f, fixes in sorted(CORRECTIONS.items()):
        s = open(os.path.join(a.pilot, 'deep', f), encoding='utf-8').read()
        for old, new in fixes:
            if s.count(old) != 1:
                sys.exit(f'{f}: correction anchor not found exactly once: {old[:70]}')
            s = s.replace(old, new)
        s = EMAIL_RE.sub(lambda m: m.group(0) if keep_email(m.group(0)) else '[email]', s)
        for rx, lab in terms:
            s = rx.sub('the author', s)
        with open(os.path.join(out_dir, f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(s)
    print('deep dives written')


if __name__ == '__main__':
    main()
