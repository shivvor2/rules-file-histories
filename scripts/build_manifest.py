#!/usr/bin/env python3
"""Build manifest.csv (one row per triaged rules file) and selection/draws.json.

Usage:  python scripts/build_manifest.py --pilot /path/to/pilot

Inputs (from the private pilot folder; they contain unsanitized data and are not published):
  triage/*.tsv               triage tables written during collection (repo, path, commits, dates, class, ...)
  candidates_wave2.tsv       candidate list, wave 2 (repo<TAB>path)
  candidates.tsv             candidate list, wave 1, if present
  raw/<stem>.commits.txt     one '%H|%ad|%s' line per commit
  raw/<stem>.patch           `git log -p` of the rules file (written when a file had 3+ commits)
  pilot_deepdive_top30.tsv   original deep-read ranking
Inputs (from this repo):
  selection.yaml             human decisions: deep-read set, exclusions, draw rules

Outputs:
  manifest.csv, manifest_stems.csv, selection/draws.json, FUNNEL.md

Deterministic: same inputs -> byte-identical outputs.
"""
import argparse
import collections
import csv
import glob
import io
import json
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml  # noqa: E402
from common import REPO_ROOT, fix_repo, file_id, history_dir, readable_path, norm_key, read_commit_list  # noqa: E402

EIGHT_COL = 'repo path n_commits first_commit last_commit content_class evidence_quote patch_file'.split()


def tsv_rows(path):
    with open(path, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            line = line.rstrip('\n').rstrip('\r')
            if line.strip():
                yield line.split('\t')


def to_int(x):
    try:
        return int(str(x).strip())
    except ValueError:
        return None


class Row:
    def __init__(self, repo, path):
        self.repo, self.path = repo, path
        self.n = None
        self.first = self.last = ''
        self.cls = ''
        self.cls_seen = set()
        self.sources = set()
        self.stems = set()
        self.notes = []
        self.wave2 = False
        self.wave1 = False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pilot', required=True)
    ap.add_argument('--out', default=REPO_ROOT)
    a = ap.parse_args()
    P = a.pilot
    sel = yaml.safe_load(open(os.path.join(REPO_ROOT, 'selection.yaml'), encoding='utf-8'))

    rows = {}

    def get(repo, path):
        repo = fix_repo(repo)
        path = path.strip()
        k = (repo.lower(), path)
        if k not in rows:
            rows[k] = Row(repo, path)
        return rows[k]

    def add(repo, path, n, first, last, cls, patch, source):
        if repo.strip() in ('', 'repo') or not path.strip():
            return None
        r = get(repo, path)
        n = to_int(n)
        if n is not None:
            if r.n is not None and r.n != n:
                r.notes.append(f'commit count differs across tables ({r.n} vs {n}; kept the larger)')
                n = max(n, r.n)
            r.n = n
        if first and not r.first:
            r.first = first.strip()
        if last and (not r.last or last.strip() > r.last):
            r.last = last.strip()
        cls = (cls or '').strip()
        if cls in ('R', 'M', 'P'):
            r.cls_seen.add(cls)
            if not r.cls:
                r.cls = cls
        if patch and patch.strip() not in ('-', 'none', ''):
            r.stems.add(os.path.basename(patch.strip()).replace('.patch', ''))
        r.sources.add(source)
        return r

    # ---- 8-column triage tables (sorted for determinism)
    eight = sorted(glob.glob(os.path.join(P, 'triage', 'triage_c*.tsv')))
    eight += [os.path.join(P, 'triage', f) for f in ('c6_slice2.tsv', 'slice2_rows.tsv') if os.path.exists(os.path.join(P, 'triage', f))]
    c6_lines = {}
    for f in eight:
        for i, r in enumerate(tsv_rows(f), 1):
            r = (r + [''] * 8)[:8]
            row = add(r[0], r[1], r[2], r[3], r[4], r[5], r[7], os.path.basename(f))
            if os.path.basename(f) == 'triage_c6.tsv':
                c6_lines[i] = row
    # ---- c1 skeleton tables (stem, repo, path, n, first, last, patch) + class maps (stem, class, quote)
    c1_cls = {}
    for f in ('c1_map1.tsv', 'c1_map2.tsv'):
        fp = os.path.join(P, 'triage', f)
        if os.path.exists(fp):
            for r in tsv_rows(fp):
                c1_cls[r[0]] = r[1] if len(r) > 1 else ''
    c1_stems = {}
    for f in ('c1_skeleton.tsv', 'c1_w2_skeleton.tsv'):
        fp = os.path.join(P, 'triage', f)
        if os.path.exists(fp):
            for r in tsv_rows(fp):
                r = (r + [''] * 7)[:7]
                row = add(r[1], r[2], r[3], r[4], r[5], c1_cls.get(r[0], ''), '', f)
                if row is not None:
                    c1_stems['c1_' + r[0]] = row
    # ---- slice-2 numbering (c4_s2_NNN_* stems index kw.tsv)
    kw = {}
    fp = os.path.join(P, 'triage', 'kw.tsv')
    if os.path.exists(fp):
        for r in tsv_rows(fp):
            if to_int(r[0]) is not None and len(r) > 2:
                kw[int(r[0])] = get(r[1], r[2])
    # ---- candidate lists
    wave2 = []
    fp = os.path.join(P, 'candidates_wave2.tsv')
    if os.path.exists(fp):
        for r in tsv_rows(fp):
            if len(r) >= 2:
                wave2.append((fix_repo(r[0]), r[1].strip()))
    wave1 = []
    fp = os.path.join(P, 'candidates.tsv')
    if os.path.exists(fp):
        for r in tsv_rows(fp):
            if len(r) >= 2:
                wave1.append((fix_repo(r[0]), r[1].strip()))
    for repo, path in wave2:
        if (repo.lower(), path) in rows:
            rows[(repo.lower(), path)].wave2 = True
    for repo, path in wave1:
        if (repo.lower(), path) in rows:
            rows[(repo.lower(), path)].wave1 = True

    # ---- raw stems -> rows
    raw_dir = os.path.join(P, 'raw')
    stems = collections.defaultdict(set)
    for f in sorted(os.listdir(raw_dir)):
        m = re.match(r'(.*)\.(patch|commits\.txt)$', f)
        if m:
            stems[m.group(1)].add('patch' if m.group(2) == 'patch' else 'list')
    explicit = collections.defaultdict(set)
    for r in rows.values():
        for s in r.stems:
            explicit[s].add((r.repo.lower(), r.path))
    keys = collections.defaultdict(set)
    for k, r in rows.items():
        o, n = r.repo.split('/', 1) if '/' in r.repo else (r.repo, '')
        for v in (o + n, o + n + r.path, o + n + r.path.replace('/', '_')):
            keys[norm_key(v)].add(k)

    def patch_paths(stem):
        fp = os.path.join(raw_dir, stem + '.patch')
        if not os.path.exists(fp):
            return set()
        with open(fp, encoding='utf-8', errors='replace') as fh:
            out = set()
            for a_, b_ in re.findall(r'(?m)^diff --git a/(.*?) b/(.*)$', fh.read()):
                out.update((a_, b_))
            return out

    def raw_count(stem):
        n = 0
        if 'list' in stems[stem]:
            n = len(read_commit_list(os.path.join(raw_dir, stem + '.commits.txt')))
        if 'patch' in stems[stem]:
            with open(os.path.join(raw_dir, stem + '.patch'), encoding='utf-8', errors='replace') as fh:
                n = max(n, len(re.findall(r'(?m)^commit [0-9a-f]{40}', fh.read())))
        return n

    def narrow(stem, cands, how):
        cands = sorted(cands)
        if len(cands) <= 1:
            return cands, how
        pp = patch_paths(stem)
        if pp:
            c2 = [k for k in cands if k[1] in pp]
            if len(c2) == 1:
                return c2, how + '+patch-path'
        n = raw_count(stem)
        c2 = [k for k in cands if rows[k].n == n]
        if len(c2) == 1:
            return c2, how + '+commit-count'
        return cands, how

    stem_map = {}   # stem -> (key, how)
    unmapped = []
    for s in sorted(stems):
        cands, how = set(), ''
        if s in explicit:
            cands, how = explicit[s], 'explicit'
        elif s in c1_stems:
            r = c1_stems[s]; cands, how = {(r.repo.lower(), r.path)}, 'c1-skeleton'
        elif re.fullmatch(r'c6_r\d+', s) and int(s[4:]) - 180 in c6_lines and c6_lines[int(s[4:]) - 180] is not None:
            r = c6_lines[int(s[4:]) - 180]; cands, how = {(r.repo.lower(), r.path)}, 'c6-row'
        elif re.fullmatch(r'c6_w\d+', s) and 0 < int(s[4:]) <= len(wave2):
            repo, path = wave2[int(s[4:]) - 1]; cands, how = {(repo.lower(), path)}, 'wave2-line'
        elif re.match(r'c4_s2_(\d{3})_', s) and int(s[6:9]) in kw:
            r = kw[int(s[6:9])]; cands, how = {(r.repo.lower(), r.path)}, 'slice2-index'
        if not cands:
            body = re.sub(r'^c\d+(w\d+)?_(s2_(\d{3}_)?)?_?', '', s)
            body = re.sub(r'__p\d+$', '', body)
            cands, how = set(keys.get(norm_key(body), set())), 'name'
            if not cands:
                toks = [t for t in re.split(r'[_\-]+', body.lower()) if t]
                pat = re.compile('.*'.join(re.escape(norm_key(t)) for t in toks if norm_key(t)))
                cands = {k for k in rows if pat.search(norm_key(rows[k].repo + '/' + rows[k].path))}
                how = 'fuzzy-name'
        cands, how = narrow(s, cands, how)
        cands = [k for k in cands if k in rows]
        if len(cands) == 1:
            stem_map[s] = (cands[0], how)
        else:
            unmapped.append((s, len(cands), [f'{rows[k].repo}:{rows[k].path}' for k in sorted(cands)][:4]))

    by_row = collections.defaultdict(list)
    for s, (k, how) in stem_map.items():
        by_row[k].append((s, how))

    # ---- selection: deep-read set, exclusions, draws
    def key_of(spec):
        return (fix_repo(spec['repo']).lower(), spec['path'])

    deep = {}
    for i, spec in enumerate(sel['deep_read']['files'], 1):
        k = key_of(spec)
        if k not in rows:
            sys.exit(f'selection.yaml deep_read entry not in triage tables: {spec}')
        deep[k] = i
    excluded = {key_of(e): e['reason'] for e in sel.get('excluded_from_deep_read', [])}

    def frame(rule):
        out = []
        for k, r in rows.items():
            if r.cls in rule['classes'] and r.n is not None and rule['min_commits'] <= r.n <= rule['max_commits'] and k not in deep and k not in excluded:
                out.append(k)
        return sorted(out, key=lambda k: (rows[k].repo + '\t' + rows[k].path))

    draws = {}
    tdraw = sel['test_draw']
    tframe = frame(tdraw['frame'])
    tsample = random.Random(tdraw['seed']).sample(tframe, min(tdraw['k'], len(tframe)))
    draws['test'] = {'seed': tdraw['seed'], 'k': tdraw['k'], 'frame_size': len(tframe),
                     'frame_rule': tdraw['frame'], 'sorted_by': 'repo<TAB>path',
                     'sample': [{'repo': rows[k].repo, 'path': rows[k].path} for k in tsample]}
    rdraw = sel['recode_draw']
    rframe = sorted([k for k in deep if rows[k].repo + '\t' + rows[k].path not in
                     {fix_repo(x['repo']) + '\t' + x['path'] for x in rdraw.get('exclude', [])}],
                    key=lambda k: rows[k].repo + '\t' + rows[k].path)
    rorder = random.Random(rdraw['seed']).sample(rframe, len(rframe))
    draws['recode'] = {'seed': rdraw['seed'], 'frame_size': len(rframe), 'sorted_by': 'repo<TAB>path',
                       'note': rdraw.get('note', ''),
                       'order': [{'repo': rows[k].repo, 'path': rows[k].path} for k in rorder]}
    test = {k: i for i, k in enumerate(tsample, 1)}
    deep_cutoff = min(rows[k].n for k in deep)

    # ---- assemble manifest
    top30 = {}
    fp = os.path.join(P, 'pilot_deepdive_top30.tsv')
    if os.path.exists(fp):
        for r in tsv_rows(fp):
            if to_int(r[0]) is not None and len(r) > 2:
                top30[(fix_repo(r[1]).lower(), r[2].strip())] = int(r[0])

    ids_seen = collections.defaultdict(list)
    out_rows = []
    for k in sorted(rows, key=lambda k: (rows[k].repo.lower(), rows[k].path)):
        r = rows[k]
        sts = sorted(by_row.get(k, []))
        has_list = any('list' in stems[s] for s, _ in sts)
        has_patch = any('patch' in stems[s] for s, _ in sts)
        primary = ''
        if sts:
            primary = sorted(sts, key=lambda x: ('patch' not in stems[x[0]], -raw_count(x[0]), x[0]))[0][0]
        n_raw = raw_count(primary) if primary else ''
        if len(r.cls_seen) > 1:
            r.notes.append('class differs across tables: ' + '/'.join(sorted(r.cls_seen)))
        rich = r.n is not None and r.n >= 3
        stage = 'triaged'
        if rich:
            stage = 'rich'
        if rich and has_patch:
            stage = 'extracted'
        if k in test:
            stage = 'test'
        if k in deep:
            stage = 'deep_read'
        if rich and not has_patch:
            r.notes.append('3+ commits but no patch extracted' + (' (commit list only)' if has_list else ' (no raw data)'))
        if k in excluded:
            r.notes.append('excluded from deep-read: ' + excluded[k])
        if r.cls == 'P' and r.n is not None and r.n >= deep_cutoff and k not in deep:
            r.notes.append(f'project class: would rank inside the deep-read cutoff ({deep_cutoff}+ commits) but P files are excluded by design')
        fid = file_id(r.repo, r.path)
        ids_seen[(r.repo.split('/')[0].lower(), fid.lower())].append(k)
        published = has_patch and rich
        out_rows.append({
            'file_id': fid,
            'owner': r.repo.split('/', 1)[0],
            'repo': r.repo,
            'path': r.path,
            'in_candidates_wave1': int(r.wave1) if wave1 else '',
            'in_candidates_wave2': int(r.wave2),
            'n_commits': '' if r.n is None else r.n,
            'n_commits_raw': n_raw,
            'first_commit': r.first,
            'last_commit': r.last,
            'content_class': r.cls,
            'has_list': int(has_list),
            'has_patch': int(has_patch),
            'stage': stage,
            'top30_rank_original': top30.get(k, ''),
            'deep_read_rank': deep.get(k, ''),
            'test_draw_rank': test.get(k, ''),
            'history_dir': history_dir(r.repo, r.path) if published else '',
            'readable': readable_path(r.repo, r.path) if k in deep or k in test else '',
            'raw_stem': primary,
            'notes': '; '.join(sorted(set(r.notes))),
        })
    clashes = {k: v for k, v in ids_seen.items() if len(v) > 1}
    if clashes:
        sys.exit(f'file_id collision(s): {clashes}')

    cols = list(out_rows[0].keys())
    write_csv(os.path.join(a.out, 'manifest.csv'), cols, out_rows)
    stem_rows = [{'raw_stem': s, 'has_list': int('list' in stems[s]), 'has_patch': int('patch' in stems[s]),
                  'repo': rows[k].repo, 'path': rows[k].path, 'file_id': file_id(rows[k].repo, rows[k].path), 'matched_by': how}
                 for s, (k, how) in sorted(stem_map.items())]
    stem_rows += [{'raw_stem': s, 'has_list': int('list' in stems[s]), 'has_patch': int('patch' in stems[s]),
                   'repo': '', 'path': '', 'file_id': '', 'matched_by': f'UNRESOLVED ({n} candidates: {" | ".join(c)})'}
                  for s, n, c in unmapped]
    stem_rows.sort(key=lambda x: x['raw_stem'])
    write_csv(os.path.join(a.out, 'manifest_stems.csv'), list(stem_rows[0].keys()), stem_rows)
    os.makedirs(os.path.join(a.out, 'selection'), exist_ok=True)
    with open(os.path.join(a.out, 'selection', 'draws.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(draws, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
    write_funnel(os.path.join(a.out, 'FUNNEL.md'), out_rows, stems, stem_map, unmapped, wave1, wave2, tframe)
    print(f'{len(out_rows)} files; {len(stem_map)} raw stems mapped, {len(unmapped)} unresolved')


def write_csv(path, cols, data):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator='\n')
    w.writeheader()
    for d in data:
        w.writerow(d)
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(buf.getvalue())


def write_funnel(path, rows, stems, stem_map, unmapped, wave1, wave2, tframe):
    n = len(rows)
    rich = [r for r in rows if r['n_commits'] != '' and int(r['n_commits']) >= 3]
    cls = collections.Counter(r['content_class'] or '?' for r in rich)
    ext = [r for r in rich if r['has_patch']]
    rich_list_only = [r for r in rich if not r['has_patch'] and r['has_list']]
    rich_none = [r for r in rich if not r['has_patch'] and not r['has_list']]
    patches = sum(1 for s in stems if 'patch' in stems[s])
    lines = [
        '# Collection funnel',
        '',
        '_Generated by `scripts/build_manifest.py` from the private pilot folder. Do not edit by hand._',
        '',
        '| Step | Files | Rule |',
        '|---|---|---|',
        f'| Candidate list, wave 1 | {len(set(wave1)) if wave1 else "not in this build"} | GitHub code search (six file names) |',
        f'| Candidate list, wave 2 | {len(set(wave2))} | GitHub code search (six file names) |',
        f'| Triaged (unique repo + file) | {n} | Appears in at least one triage table |',
        f'| Rich | {len(rich)} | 3 or more commits touching the file |',
        f'| &nbsp;&nbsp;conduct (R) / mixed (M) / project (P) | {cls.get("R", 0)} / {cls.get("M", 0)} / {cls.get("P", 0)}' + (f' / unclassified {cls.get("?", 0)}' if cls.get('?') else '') + ' | Content type from triage |',
        f'| Extracted history (published in `histories/`) | {len(ext)} | Rich, with a full patch history |',
        f'| &nbsp;&nbsp;rich with commit list only | {len(rich_list_only)} | No patch was written |',
        f'| &nbsp;&nbsp;rich with no raw data | {len(rich_none)} | Not extracted |',
        f'| Deep-read (uniform reading pass) | {sum(1 for r in rows if r["stage"] == "deep_read")} | `selection.yaml` |',
        f'| Test set | {sum(1 for r in rows if r["stage"] == "test")} | Seeded draw from a frame of {len(tframe)} files (`selection/draws.json`) |',
        '',
        f'Raw files: {len(stems)} stems ({patches} with a patch). {len(stem_map)} mapped to a triaged file; {len(unmapped)} unresolved (listed in `manifest_stems.csv`).',
        '',
    ]
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines))


if __name__ == '__main__':
    main()
