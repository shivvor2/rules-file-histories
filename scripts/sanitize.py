#!/usr/bin/env python3
"""Sanitize raw patch histories into histories/<owner>/<repo>/<file-id>/.

Usage:  python scripts/sanitize.py --pilot /path/to/pilot

For every manifest row with a history_dir, reads raw/<raw_stem>.patch and writes:
  history.patch   the same `git log -p` text, newest commit first, with people replaced by labels
  commits.tsv     one row per commit, oldest first: sha, date, author, subject

Labels: people are numbered in order of first appearance in the file's history (oldest commit first),
as author or as a human co-author/sign-off trailer: "Author 1 [a1b2c3]". The bracketed tag is a hash of
the normalized email, so the same address gets the same tag in every repo. Bots and AI tools keep their
names. Email addresses of people are replaced by "[email]" everywhere, including inside rule text, and
their names and GitHub logins are replaced by their label.

Deterministic: no randomness, fixed public hash key (scripts/common.py).
"""
import argparse
import csv
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO_ROOT, COMMIT_SPLIT, identity_hash, is_ai, is_bot, normalize_email, parse_patch  # noqa: E402

EMAIL_RE = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+')
TRAILER_RE = re.compile(r'^(\s*)((?:co-authored-by|signed-off-by|reviewed-by|acked-by|tested-by|reported-by|helped-by|suggested-by|cc)\s*:\s*)(.*?)\s*(?:<([^>]*)>)?\s*$', re.I)
GENERIC_WORDS = {w.strip() for w in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generic_words.txt'), encoding='utf-8')
                 if w.strip() and not w.startswith('#')}
STOP_NAMES = {'root', 'admin', 'user', 'dev', 'developer', 'ubuntu', 'test', 'unknown', 'github', 'git', 'me', 'claude', 'codex', 'cursor'}


class People:
    def __init__(self, repo_owner, repo_name=''):
        self.parent = {}
        self.order = []          # node ids in first-seen order
        self.names = {}          # node -> set of names
        self.keys = {}           # node -> set of normalized emails
        self.owner = repo_owner.lower()
        self.repo_name = repo_name.lower()

    def _find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def _union(self, a, b):
        ra, rb = self._find(a), self._find(b)
        if ra != rb:
            # keep the earlier-seen root
            if self.order.index(ra) < self.order.index(rb):
                self.parent[rb] = ra
            else:
                self.parent[ra] = rb

    def _node(self, tag):
        if tag not in self.parent:
            self.parent[tag] = tag
            self.order.append(tag)
        return tag

    def see(self, name, email):
        name = (name or '').strip()
        key = normalize_email(email) if email else ''
        nodes = []
        if key:
            nodes.append(self._node('e:' + key))
        if name and name.lower() not in STOP_NAMES:
            nodes.append(self._node('n:' + name.casefold()))
        if not nodes:
            return
        for n in nodes[1:]:
            self._union(nodes[0], n)
        root = self._find(nodes[0])
        self.names.setdefault(root, set())
        self.keys.setdefault(root, set())
        if name:
            self.names[root].add(name)
        if key:
            self.keys[root].add(key)

    def finalize(self):
        """Assign labels in first-appearance order of each cluster."""
        clusters = {}
        for n in self.order:
            r = self._find(n)
            clusters.setdefault(r, []).append(n)
        self.label = {}
        self.cluster_names = {}
        self.cluster_keys = {}
        i = 0
        for n in self.order:
            r = self._find(n)
            if r in self.cluster_names:
                continue
            i += 1
            members = clusters[r]
            names, keys = set(), []
            for m in members:
                if m.startswith('e:'):
                    keys.append(m[2:])
            for m in members:
                for nm in self.names.get(m, ()):  # names recorded on the old roots
                    names.add(nm)
            for m in members:
                if m.startswith('n:'):
                    pass
            first_key = keys[0] if keys else ('name:' + sorted(names)[0].casefold() if names else f'anon{i}')
            self.label[r] = f'Author {i} [{identity_hash(first_key)}]'
            self.cluster_names[r] = names
            self.cluster_keys[r] = keys
        return self

    def label_for(self, name, email):
        key = normalize_email(email) if email else ''
        for tag in (('e:' + key) if key else None, ('n:' + (name or '').strip().casefold()) if name else None):
            if tag and tag in self.parent:
                return self.label[self._find(tag)]
        return None

    def scrub_terms(self):
        """(regex, label) pairs for names, email local parts and GitHub logins of people."""
        terms = {}
        for r, lab in self.label.items():
            vals = set(self.cluster_names.get(r, ()))
            for k in self.cluster_keys.get(r, ()):
                if k.startswith('gh:'):
                    vals.add(k[3:])
                elif '@' in k:
                    local = k.split('@', 1)[0]
                    if len(local) >= 5 and not re.fullmatch(r'\d+', local):
                        vals.add(local)
            for v in vals:
                v = v.strip()
                lv = v.lower()
                if len(v) < 4 or lv in STOP_NAMES or lv in GENERIC_WORDS:
                    continue
                if lv == self.owner or lv in self.owner or lv in self.repo_name:
                    continue   # the repo's own name is public and part of every link
                terms[v] = lab
        out = []
        for v in sorted(terms, key=lambda x: (-len(x), x)):
            flags = 0 if ' ' in v else re.I
            out.append((re.compile(r'(?<![\w/@.-])' + re.escape(v) + r'(?![\w@-])', flags), terms[v]))
        return out


def ai_or_bot(name, email):
    return is_bot(name, email) or is_ai(name, email)


def keep_email(email):
    e = email.lower()
    if re.search(r'@users\.noreply\.github\.com$', e):
        return bool(re.search(r'\[bot\]', e))
    return bool(re.search(r'\[bot\]|^(no-?reply|bot|agent)[^@]*@|-bot@|actions@github\.com$', e))


def sanitize_text(text, people, terms):
    text = EMAIL_RE.sub(lambda m: m.group(0) if keep_email(m.group(0)) else '[email]', text)
    for rx, lab in terms:
        text = rx.sub(lab, text)
    return text


def sanitize_patch(raw, repo):
    commits = parse_patch(raw)   # oldest first
    owner, name = repo.split('/', 1)
    people = People(owner, name)
    for c in commits:
        if c.author_name or c.author_email:
            if not ai_or_bot(c.author_name, c.author_email):
                people.see(c.author_name, c.author_email)
        for line in c.message.splitlines():
            m = TRAILER_RE.match(line)
            if m and not ai_or_bot(m.group(3), m.group(4) or ''):
                people.see(m.group(3), m.group(4) or '')
    people.finalize()
    terms = people.scrub_terms()

    chunks = COMMIT_SPLIT.split(raw)
    out = [sanitize_text(chunks[0], people, terms)] if chunks[0] else []
    for chunk in chunks[1:]:
        lines = chunk.split('\n')
        new = []
        in_header = True
        for i, line in enumerate(lines):
            if i == 0:
                new.append(line)
                continue
            if in_header and line == '':
                in_header = False
            if in_header and line.startswith('Author:'):
                m = re.match(r'Author:\s*(.*?)\s*<([^>]*)>\s*$', line)
                name, email = (m.group(1), m.group(2)) if m else (line[7:].strip(), '')
                if ai_or_bot(name, email):
                    new.append(f'Author: {name}')
                else:
                    new.append('Author: ' + (people.label_for(name, email) or 'Author ?'))
                continue
            m = TRAILER_RE.match(line)
            if m and not line.startswith(('+', '-', ' ' * 5)):
                name, email = m.group(3), m.group(4) or ''
                if ai_or_bot(name, email):
                    new.append(line if keep_email(email) or not email else f'{m.group(1)}{m.group(2)}{name}')
                else:
                    new.append(f'{m.group(1)}{m.group(2)}' + (people.label_for(name, email) or 'Author ?'))
                continue
            new.append(sanitize_text(line, people, terms))
        out.append('\n'.join(new))
    text = ''.join(out[:1]) + ''.join('commit ' + c for c in out[1:]) if chunks[0] else ''.join('commit ' + c for c in out)

    clean = parse_patch(text)
    rows = []
    for c in clean:
        rows.append({'sha': c.sha, 'date': c.date, 'author': c.author_name or (c.header[0][7:].strip() if c.header and c.header[0].startswith('Author:') else ''),
                     'subject': c.subject})
    # author field: header line text after 'Author:'
    for c, r in zip(clean, rows):
        for h in c.header:
            if h.startswith('Author:'):
                r['author'] = h[7:].strip()
    return text, rows, people


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pilot', required=True)
    ap.add_argument('--out', default=REPO_ROOT)
    a = ap.parse_args()
    man = list(csv.DictReader(open(os.path.join(a.out, 'manifest.csv'), encoding='utf-8')))
    n = 0
    for r in man:
        if not r['history_dir']:
            continue
        src = os.path.join(a.pilot, 'raw', r['raw_stem'] + '.patch')
        raw = open(src, encoding='utf-8', errors='replace').read()
        text, rows, _ = sanitize_patch(raw, r['repo'])
        d = os.path.join(a.out, r['history_dir'])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'history.patch'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text if text.endswith('\n') else text + '\n')
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=['sha', 'date', 'author', 'subject'], delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        for row in rows:
            w.writerow(row)
        with open(os.path.join(d, 'commits.tsv'), 'w', encoding='utf-8', newline='') as fh:
            fh.write(buf.getvalue())
        n += 1
    print(f'sanitized {n} histories')


if __name__ == '__main__':
    main()
