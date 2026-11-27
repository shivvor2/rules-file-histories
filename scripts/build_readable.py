#!/usr/bin/env python3
"""Render sanitized histories as readable Markdown pages: readable/<owner>/<file-id>.md and readable/index.md.

Usage:  python scripts/build_readable.py            # files whose manifest row has a 'readable' path
        python scripts/build_readable.py --all      # every published history

Pure function of: histories/, manifest.csv, and (optionally) analysis/annotations/<owner>/<file-id>.yaml.
No model, no network, no clock. Same inputs give byte-identical pages.
"""
import argparse
import csv
import difflib
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml  # noqa: E402
from common import REPO_ROOT, parse_patch  # noqa: E402

FORMAT_VERSION = 5
LINE_START_SPECIAL = re.compile(r'^(\s*)(?:([#>\+\-=])|(\d+)([.)]))')
BOX = re.compile(r'[│├└┌┐┘┤┬┴┼─]')


def is_struct(l):
    """True for preformatted content: table rows and box-drawing file trees."""
    return bool(BOX.search(l)) or l.strip().startswith('|')
MAX_UNITS_PER_COMMIT = 80          # longer commits are cut, with a pointer to history.patch
CLASS_NAMES = {'R': 'conduct (how the agent should behave)', 'M': 'mixed', 'P': 'project (describes the codebase)'}

MD_SPECIAL = re.compile(r'([\\`*_\[\]|~])')
UNIT_START = re.compile(r'^\s*(#{1,6} |[-*+] |\d+[.)] |\||```|<!--|>)')
TOKEN = re.compile(r'\s+|[^\s]+')


def esc(text):
    """Escape text so GitHub renders it literally."""
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    text = MD_SPECIAL.sub(r'\\\1', text)
    return LINE_START_SPECIAL.sub(lambda m: m.group(1) + ('\\' + m.group(2) if m.group(2) else m.group(3) + '\\' + m.group(4)), text)


def units(lines):
    """Join hard-wrapped Markdown lines into logical units (paragraph, bullet, heading).
    Structured runs (table rows, box-drawing file trees) stay multi-line blocks so
    their line structure survives; prose is joined as before."""
    out, cur, struct, fence = [], None, [], False

    def flush_cur():
        nonlocal cur
        if cur is not None:
            out.append(cur)
            cur = None

    def flush_struct():
        nonlocal struct
        if struct:
            out.append('\n'.join(struct))
            struct = []

    for l in lines:
        s = l.rstrip()
        if fence:
            # inside a source-level code fence: accumulate the whole region as
            # one structured block; the closing delimiter ends it
            if s.strip().startswith('```'):
                flush_struct()
                fence = False
            else:
                struct.append(s)
            continue
        if s.strip().startswith('```'):
            # opening delimiter: start a structured block (delimiter itself is dropped)
            flush_struct()
            flush_cur()
            fence = True
            continue
        if not s.strip():
            flush_struct()
            flush_cur()
            continue
        if is_struct(s):
            flush_cur()
            struct.append(s)
            continue
        flush_struct()
        if UNIT_START.match(s) or cur is None or cur.lstrip().startswith(('#', '|')):
            flush_cur()
            cur = s
        else:
            cur += ' ' + s.strip()
    flush_struct()
    flush_cur()
    return [u for u in out if u.strip()]


def word_diff(old, new):
    """[(kind, text)] with kind in same/del/ins; short unchanged runs between edits are absorbed."""
    a, b = TOKEN.findall(old), TOKEN.findall(new)
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    segs = []
    for k, (tag, i1, i2, j1, j2) in enumerate(ops):
        ot, nt = ''.join(a[i1:i2]), ''.join(b[j1:j2])
        if tag == 'equal':
            words = [t for t in a[i1:i2] if t.strip()]
            segs.append(('chg' if (0 < k < len(ops) - 1 and len(words) <= 2) else 'same', ot, nt))
        else:
            segs.append(('chg', ot, nt))
    out, po, pn = [], '', ''
    for kind, ot, nt in segs + [('same', '', '')]:
        if kind == 'chg':
            po += ot
            pn += nt
            continue
        if po.strip() or pn.strip():
            if po.strip():
                out.append(('del', po.strip()))
            if pn.strip():
                out.append(('ins', pn.strip()))
            ot = ' ' + ot.lstrip() if ot.strip() else ot
        po = pn = ''
        if ot:
            out.append(('same', ot))
    return out


def pair(removed, added, threshold=0.4):
    """Pair removed/added units that are edits of each other, keeping order."""
    pairs, used, nxt = [], set(), 0
    for r in removed:
        best, bj = 0.0, None
        for j, ad in enumerate(added):
            if j in used:
                continue
            s = difflib.SequenceMatcher(None, r, ad, autojunk=False).ratio()
            if s > best:
                best, bj = s, j
        if bj is not None and best >= threshold:
            for j in range(nxt, bj):
                if j not in used:
                    pairs.append((None, added[j]))
                    used.add(j)
            pairs.append((r, added[bj]))
            used.add(bj)
            nxt = bj + 1
        else:
            pairs.append((r, None))
    for j, ad in enumerate(added):
        if j not in used:
            pairs.append((None, ad))
    return pairs


def block_lines(o, n):
    """Line-level diff of two structured blocks -> ['- old', '+ new', '  ctx'].
    Emitted raw inside a fenced diff block: no escaping, whitespace preserved."""
    a = o.split('\n') if o is not None else []
    b = n.split('\n') if n is not None else []
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ('delete', 'replace'):
            out += ['- ' + l for l in a[i1:i2]]
        if tag in ('insert', 'replace'):
            out += ['+ ' + l for l in b[j1:j2]]
        if tag == 'equal':
            out += ['  ' + l for l in a[i1:i2]]
    return out


def is_block_unit(t):
    return t is not None and ('\n' in t or is_struct(t))


def wrap_prose(t):
    """Wrap one logical prose unit for a diff fence without horizontal scrolling."""
    return textwrap.wrap(t, width=96, break_long_words=False,
                         break_on_hyphens=False) or ['']


def render_pair(o, n):
    if is_block_unit(o) or is_block_unit(n):
        return '~', None, block_lines(o, n)
    out = []
    if o is not None:
        out += ['- ' + w for w in wrap_prose(o)]
    if n is not None:
        out += ['+ ' + w for w in wrap_prose(n)]
    return '~', None, out


def commit_changes(c):
    """Yield (heading, [(mark, markdown)]) per hunk, working on the patch alone."""
    out = []
    for heading, lines in c.hunks:
        # split hunk into runs of changed lines separated by context
        runs, rem, add = [], [], []
        for l in lines + [' ']:
            if l.startswith('-'):
                rem.append(l[1:])
            elif l.startswith('+'):
                add.append(l[1:])
            else:
                if rem or add:
                    runs.append((rem, add))
                rem, add = [], []
        items = []
        for rem, add in runs:
            for o, n in pair(units(rem), units(add)):
                items.append(render_pair(o, n))
        if items:
            out.append((heading, items))
    return out


def load_annotations(owner, fid):
    p = os.path.join(REPO_ROOT, 'analysis', 'annotations', owner, fid + '.yaml')
    if not os.path.exists(p):
        return None
    return yaml.safe_load(open(p, encoding='utf-8')) or {}


def render(row):
    d = os.path.join(REPO_ROOT, row['history_dir'])
    commits = parse_patch(open(os.path.join(d, 'history.patch'), encoding='utf-8').read())
    repo, path, owner = row['repo'], row['path'], row['owner']
    ann = load_annotations(owner, row['file_id'])
    notes_by_sha = {}
    if ann:
        for n in ann.get('commit_notes', []) or []:
            notes_by_sha.setdefault(str(n['commit'])[:7], []).append(n['text'])
    up = '../..'
    hist_rel = f'{up}/{row["history_dir"]}'
    L = []
    L.append(f'# {esc(repo)} · `{path}`')
    L.append('')
    L.append(f'_Readable history, format v{FORMAT_VERSION}. Generated by `scripts/build_readable.py` from '
             f'[`history.patch`]({hist_rel}/history.patch). Do not edit by hand._')
    L.append('')
    authors = sorted({h[7:].strip() for c in commits for h in c.header if h.startswith('Author:')}, key=lambda x: (not x.startswith('Author '), x))
    meta = [
        ('Repository', f'[{esc(repo)}](https://github.com/{repo}) · file `{path}`'),
        ('Commits to this file', f'{len(commits)} ({commits[0].date[:10]} to {commits[-1].date[:10]})' if commits else '0'),
        ('Content type', CLASS_NAMES.get(row['content_class'], 'not classified')),
        ('Study role', {'deep_read': f'derivation set, rank {row["deep_read_rank"]}', 'test': f'test set, draw {row["test_draw_rank"]}'}.get(row['stage'], 'extracted history')),
        ('Authors', ', '.join(esc(a) for a in authors) or 'unknown'),
        ('Data', f'[`commits.tsv`]({hist_rel}/commits.tsv) · [`history.patch`]({hist_rel}/history.patch)'),
    ]
    L.append('| | |')
    L.append('|---|---|')
    for k, v in meta:
        L.append(f'| **{k}** | {v} |')
    L.append('')
    L.append('**How to read this page.** Commits run oldest first. Every change appears in a diff block: '
             'lines starting with `-` were removed (red) and lines starting with `+` were added (green). '
             'For an edited rule, the removed text appears first and the added text follows. Long prose '
             'paragraphs are wrapped so no horizontal scrolling is needed; hard-wrapped source lines are '
             'joined back into logical rules first. Tables, file trees and other preformatted content keep '
             'their original line structure. Indented lines are unchanged context. Text inside diff blocks '
             'is shown raw, so the rules file’s own Markdown symbols remain visible. '
             'People are shown as "Author N [tag]" (numbered by first appearance in this file; the tag is a hash of '
             'their email). Every commit ID links to the original commit on GitHub.')
    L.append('')
    if ann and ann.get('summary'):
        L.append('## Analyst notes')
        L.append('')
        L.append(str(ann['summary']).strip())
        L.append('')
    L.append('## Timeline')
    L.append('')
    L.append('| # | Date | Commit | Author | Title | Lines + / − |')
    L.append('|---:|---|---|---|---|---:|')
    for i, c in enumerate(commits, 1):
        author = next((h[7:].strip() for h in c.header if h.startswith('Author:')), '')
        L.append(f'| [{i}](#c{i}) | {c.date[:10]} | [`{c.sha[:7]}`](https://github.com/{repo}/commit/{c.sha}) | '
                 f'{esc(author)} | {esc(c.subject)[:140]} | +{c.added} / −{c.removed} |')
    L.append('')
    L.append('## Commits')
    for i, c in enumerate(commits, 1):
        author = next((h[7:].strip() for h in c.header if h.startswith('Author:')), '')
        L.append('')
        L.append(f'<a id="c{i}"></a>')
        L.append(f'### {i}. {esc(c.subject) or "(no title)"}')
        L.append('')
        L.append(f'[`{c.sha[:7]}`](https://github.com/{repo}/commit/{c.sha}) · {c.date} · {esc(author)} · +{c.added} / −{c.removed} lines')
        body = '\n'.join(c.message.splitlines()[1:]).strip()
        if body:
            L.append('')
            for bl in body.splitlines():
                L.append('> ' + esc(bl) if bl.strip() else '>')
        changes = commit_changes(c)
        shown = 0
        total = sum(len(items) for _, items in changes)
        if changes:
            L.append('')
        for heading, items in changes:
            if shown >= MAX_UNITS_PER_COMMIT:
                break
            if heading.startswith('#'):
                L.append(f'_In section: {esc(heading.lstrip("#").strip())}_')
                L.append('')
            if shown >= MAX_UNITS_PER_COMMIT:
                break
            fence = '~~~~diff' if any('```' in bl for _, _, block in items for bl in (block or [])) else '```diff'
            L.append(fence)
            first = True
            for mark, md, block in items:
                if shown >= MAX_UNITS_PER_COMMIT:
                    break
                if not first:
                    L.append('')
                L.extend(block)
                first = False
                shown += 1
            L.append(fence.split('d')[0])
            L.append('')
        if total > shown:
            L.append(f'_… {total - shown} more changed paragraphs not shown. See [`history.patch`]({hist_rel}/history.patch), commit `{c.sha[:7]}`._')
            L.append('')
        if not changes and not c.hunks:
            L.append('')
            L.append('_No line changes recorded for this file in this commit (for example a rename or mode change)._')
        for note in notes_by_sha.get(c.sha[:7], []):
            L.append('')
            L.append(f'> **Analyst note:** {str(note).strip()}')
    L.append('')
    return '\n'.join(re.sub(r'[ \t]+$', '', l) for l in L).rstrip('\n') + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    man = list(csv.DictReader(open(os.path.join(REPO_ROOT, 'manifest.csv'), encoding='utf-8')))
    targets = [r for r in man if r['history_dir'] and (a.all or r['readable'])]
    for r in targets:
        out = r['readable'] or os.path.join('readable', r['owner'], r['file_id'] + '.md')
        p = os.path.join(REPO_ROOT, out)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(render(r))
    # index
    sets = [('deep_read', 'Derivation set (codebook built from these)', 'deep_read_rank'),
            ('test', 'Test set (held out, seeded draw)', 'test_draw_rank')]
    L = ['# Readable histories', '',
         '_Generated by `scripts/build_readable.py`. Do not edit by hand._', '']
    for stage, title, rank in sets:
        rows = sorted([r for r in targets if r['stage'] == stage], key=lambda r: int(r[rank]))
        if not rows:
            continue
        L += [f'## {title}', '', '| # | Repository | File | Commits | Type |', '|---:|---|---|---:|---|']
        for r in rows:
            rel = (r['readable'] or os.path.join('readable', r['owner'], r['file_id'] + '.md'))[len('readable/'):]
            L.append(f'| {r[rank]} | {esc(r["repo"])} | [`{r["path"]}`]({rel}) | {r["n_commits"]} | {r["content_class"]} |')
        L.append('')
    others = [r for r in targets if r['stage'] not in ('deep_read', 'test')]
    if others:
        L += ['## Other extracted histories', '', '| Repository | File | Commits |', '|---|---|---:|']
        for r in sorted(others, key=lambda r: (r['repo'].lower(), r['path'])):
            rel = os.path.join(r['owner'], r['file_id'] + '.md')
            L.append(f'| {esc(r["repo"])} | [`{r["path"]}`]({rel}) | {r["n_commits"]} |')
        L.append('')
    with open(os.path.join(REPO_ROOT, 'readable', 'README.md'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(L))
    print(f'rendered {len(targets)} readable histories')


if __name__ == '__main__':
    main()
