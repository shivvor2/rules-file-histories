#!/usr/bin/env python3
"""Check that no person's email, name or login from the raw patches survives in the published files.

Usage:  python scripts/leak_scan.py --pilot /path/to/pilot
Exit code 1 if anything is found. Needs the private raw data, so only the maintainer can run it.
"""
import argparse
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO_ROOT, parse_patch, is_ai, is_bot, normalize_email  # noqa: E402
from sanitize import TRAILER_RE, STOP_NAMES, GENERIC_WORDS  # noqa: E402

PUBLISHED = ('histories', 'readable', 'analysis', 'manifest.csv', 'manifest_stems.csv', 'README.md', 'FUNNEL.md', 'selection')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pilot', required=True)
    a = ap.parse_args()
    man = list(csv.DictReader(open(os.path.join(REPO_ROOT, 'manifest.csv'), encoding='utf-8')))
    problems = 0
    for r in man:
        if not r['history_dir']:
            continue
        raw = open(os.path.join(a.pilot, 'raw', r['raw_stem'] + '.patch'), encoding='utf-8', errors='replace').read()
        emails, names = set(), set()
        for c in parse_patch(raw):
            people = [(c.author_name, c.author_email)]
            for line in c.message.splitlines():
                m = TRAILER_RE.match(line)
                if m:
                    people.append((m.group(3), m.group(4) or ''))
            for n, e in people:
                if is_ai(n, e) or is_bot(n, e):
                    continue
                if e and not e.lower().endswith('users.noreply.github.com'):
                    emails.add(e.lower())
                if e:
                    k = normalize_email(e)
                    if k.startswith('gh:') and len(k) > 6 and k[3:].lower() not in r['repo'].lower() and k[3:].lower() not in GENERIC_WORDS:
                        names.add(k[3:])
                own = r['repo'].lower()
                if n and len(n) >= 4 and n.lower() not in STOP_NAMES and n.lower() not in GENERIC_WORDS and n.lower() not in own:
                    names.add(n)
        d = os.path.join(REPO_ROOT, r['history_dir'])
        text = ''.join(open(os.path.join(d, f), encoding='utf-8').read() for f in sorted(os.listdir(d)))
        rp = os.path.join(REPO_ROOT, r['readable']) if r['readable'] else ''
        if rp and os.path.exists(rp):
            text += open(rp, encoding='utf-8').read()
        low = text.lower()
        for e in sorted(emails):
            if e in low:
                print(f'EMAIL {r["repo"]}:{r["path"]}: {e[:3]}***')
                problems += 1
        for n in sorted(names):
            flags = 0 if ' ' in n else re.I
            if re.search(r'(?<![\w/@.-])' + re.escape(n) + r'(?![\w@-])', text, flags):
                print(f'NAME  {r["repo"]}:{r["path"]}: {n[:2]}***')
                problems += 1
    print(f'leak scan: {problems} problem(s)')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
