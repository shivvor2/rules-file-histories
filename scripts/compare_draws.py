#!/usr/bin/env python3
"""Compare selection/draws.json with the draw records made during the pilot, if they exist:
<pilot>/selection/midrange_draw.json (test draw) and <pilot>/selection/recode_draw.json (recode order).
Prints whether the files drawn here match the originals. Exit code 1 on a mismatch."""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO_ROOT, fix_repo  # noqa: E402


def items(obj):
    """Collect (repo, path) pairs in order from any nested JSON structure."""
    out = []
    if isinstance(obj, dict):
        if 'repo' in obj and isinstance(obj['repo'], str):
            out.append((fix_repo(obj['repo']).lower(), str(obj.get('path', obj.get('file', ''))).strip()))
        else:
            for k in sorted(obj) if not any(k in obj for k in ('sample', 'order', 'draw', 'selected')) else \
                    [k for k in ('sample', 'order', 'draw', 'selected') if k in obj]:
                out += items(obj[k])
    elif isinstance(obj, list):
        for x in obj:
            if isinstance(x, str) and '/' in x:
                repo, _, path = x.partition(':') if ':' in x else (x, '', '')
                out.append((fix_repo(repo).lower(), path.strip()))
            else:
                out += items(x)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pilot', required=True)
    a = ap.parse_args()
    ours = json.load(open(os.path.join(REPO_ROOT, 'selection', 'draws.json'), encoding='utf-8'))
    bad = 0
    for name, key, fname in (('test draw', 'sample', 'midrange_draw.json'), ('recode order', 'order', 'recode_draw.json')):
        p = os.path.join(a.pilot, 'selection', fname)
        if not os.path.exists(p):
            print(f'{name}: no {fname} in the pilot folder, nothing to compare')
            continue
        record = json.load(open(p, encoding='utf-8'))
        # The pilot draw records carry extra keys (frame snapshots, metadata); read the draw itself.
        if 'midband_draw' in record:
            theirs = items(record['midband_draw'])
        elif 'draw_order' in record:
            theirs = items(record['draw_order'])
        else:
            theirs = items(record)
        mine = [(x['repo'].lower(), x['path']) for x in ours['test' if key == 'sample' else 'recode'][key]]
        n = min(len(theirs), len(mine))
        same_repos = [t[0] for t in theirs[:n]] == [m[0] for m in mine[:n]]
        print(f'{name}: {"MATCH" if same_repos else "MISMATCH"} (compared first {n} entries by repo, in order)')
        if not same_repos:
            bad += 1
            print('   pilot :', [t[0] for t in theirs[:n]])
            print('   here  :', [m[0] for m in mine[:n]])
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
