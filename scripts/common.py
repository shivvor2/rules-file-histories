"""Shared helpers for the HSE524 rules-file history pipeline.

Everything here is deterministic: no randomness, no network, no clock.
"""
import hashlib
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --------------------------------------------------------------------------- IDs

def fix_repo(repo):
    """Some triage tables wrote 'owner_repo' instead of 'owner/repo'.
    GitHub owner names cannot contain '_', so the first '_' is the separator."""
    repo = repo.strip()
    if '/' in repo:
        return repo
    i = repo.find('_')
    return repo[:i] + '/' + repo[i + 1:] if i > 0 else repo


def path_slug(path):
    return path.strip('/').replace('/', '_')


def file_id(repo, path):
    """Stable, human-readable ID: '<repo>__<path with / -> _>'.
    Unique within an owner folder; collisions are checked in build_manifest."""
    owner, name = repo.split('/', 1)
    fid = f'{name}__{path_slug(path)}'
    if len(fid) > 100:
        # very deep paths: keep the start and the file name, plus a hash of the full path
        h = hashlib.sha256(path.encode('utf-8')).hexdigest()[:8]
        base = path.rstrip('/').rsplit('/', 1)[-1]
        fid = f'{fid[:100 - len(base) - 12]}~{h}~{base}'
    return fid


def history_dir(repo, path):
    owner, name = repo.split('/', 1)
    return os.path.join('histories', owner, name, file_id(repo, path))


def readable_path(repo, path):
    owner = repo.split('/', 1)[0]
    return os.path.join('readable', owner, file_id(repo, path) + '.md')


def norm_key(s):
    return re.sub(r'[^a-z0-9]+', '', s.lower())


# --------------------------------------------------------------------------- patches

COMMIT_SPLIT = re.compile(r'(?m)^commit (?=[0-9a-f]{40}\b)')
HUNK_RE = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@ ?(.*)$')


class Commit:
    __slots__ = ('sha', 'header', 'author_name', 'author_email', 'date', 'message', 'diff', 'hunks', 'paths')

    def __init__(self):
        self.sha = ''
        self.header = []
        self.author_name = ''
        self.author_email = ''
        self.date = ''
        self.message = ''
        self.diff = ''
        self.hunks = []   # list of (heading, [lines with +/-/space prefix])
        self.paths = []

    @property
    def subject(self):
        return self.message.splitlines()[0].strip() if self.message.strip() else ''

    @property
    def added(self):
        return sum(1 for _, ls in self.hunks for l in ls if l.startswith('+'))

    @property
    def removed(self):
        return sum(1 for _, ls in self.hunks for l in ls if l.startswith('-'))


def parse_patch(text):
    """Parse `git log -p` output (newest first). Returns commits oldest first."""
    commits = []
    for chunk in COMMIT_SPLIT.split(text)[1:]:
        c = Commit()
        first, _, rest = chunk.partition('\n')
        c.sha = first.split()[0]
        head, sep, diff = rest.partition('\ndiff --git ')
        if not sep and rest.startswith('diff --git '):
            head, diff = '', rest[len('diff --git '):]
        c.diff = ('diff --git ' + diff) if (sep or diff) else ''
        hdr, _, msg = head.partition('\n\n')
        for line in hdr.splitlines():
            if line.startswith('Author:'):
                m = re.match(r'Author:\s*(.*?)\s*<([^>]*)>\s*$', line)
                if m:
                    c.author_name, c.author_email = m.group(1), m.group(2)
                else:
                    c.author_name = line[7:].strip()
            elif line.startswith('Date:'):
                c.date = line[5:].strip()
            c.header.append(line)
        c.message = '\n'.join(l[4:] if l.startswith('    ') else l.strip() for l in msg.splitlines()).strip('\n')
        c.paths = re.findall(r'(?m)^diff --git a/(.*?) b/', c.diff)
        c.hunks = parse_hunks(c.diff)
        commits.append(c)
    commits.reverse()
    return commits


def parse_hunks(diff):
    hunks = []
    cur = None
    old_left = new_left = 0
    for line in diff.splitlines():
        if old_left <= 0 and new_left <= 0:
            m = HUNK_RE.match(line)
            if m:
                cur = (m.group(5).strip(), [])
                hunks.append(cur)
                old_left = int(m.group(2)) if m.group(2) is not None else 1
                new_left = int(m.group(4)) if m.group(4) is not None else 1
            continue
        if line.startswith('\\'):
            continue
        if line == '':
            line = ' '
        tag = line[0]
        if tag == ' ':
            old_left -= 1
            new_left -= 1
        elif tag == '-':
            old_left -= 1
        elif tag == '+':
            new_left -= 1
        else:
            continue
        cur[1].append(line)
    return hunks


def read_commit_list(path):
    """raw `<stem>.commits.txt`: one '%H|%ad|%s' line per commit (newest first)."""
    out = []
    with open(path, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line.strip():
                continue
            parts = line.split('|', 2)
            if len(parts) < 3 or not re.fullmatch(r'[0-9a-f]{40}', parts[0]):
                continue
            out.append(tuple(parts))
    return out


# --------------------------------------------------------------------------- identities

HASH_KEY = 'hse524-rules-file-histories:v1:'   # public and fixed, so anyone can re-run the pipeline

AI_PATTERN = re.compile(
    r'claude|anthropic|copilot|codex|openai|chatgpt|\bgpt|gemini|cursor(agent|-agent| agent|\b)|devin|jules|'
    r'aider|kimi|moonshot|deepseek|qwen|opencode|codeium|windsurf|amazon q|\bamp\b|sourcegraph|tabnine|'
    r'grok|mistral|llama|cline|roo ?code|kiro|augment|factory-droid|droid', re.I)
BOT_PATTERN = re.compile(r'\[bot\]|-bot\b|\bbot\b|-agent\b|github-actions|dependabot|renovate|actions@github\.com', re.I)
# A no-reply address on a tool's own domain (not GitHub's per-user no-reply) marks an automation account.
TOOL_NOREPLY = re.compile(r'^(no-?reply|bot|agent)[^@]*@(?!users\.noreply\.github\.com)', re.I)


def normalize_email(email):
    e = email.strip().lower()
    m = re.match(r'^(?:\d+\+)?([^@]+)@users\.noreply\.github\.com$', e)
    if m:
        return 'gh:' + m.group(1)
    return e


def identity_hash(key):
    return hashlib.sha256((HASH_KEY + key).encode('utf-8')).hexdigest()[:6]


def is_ai(name, email=''):
    return bool(AI_PATTERN.search(name or '')) or bool(re.search(r'@(anthropic|openai|google|cursor|github)\.com$|noreply@anthropic', (email or '').lower())) and bool(AI_PATTERN.search((name or '') + ' ' + (email or '')))


def is_bot(name, email=''):
    return bool(BOT_PATTERN.search(name or '') or BOT_PATTERN.search(email or '') or TOOL_NOREPLY.search(email or ''))
